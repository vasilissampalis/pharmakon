#!/usr/bin/env python3
"""llm.py: the models the machine lane may use, and the count of what each call costs (docs/AUTOMATION.md).

The senior author: "no i don't want my claude plan to use tokens! we have to automate the ai!", "i want it to be free".
So the lane's readers, writer and checker are open models run by Cloudflare Workers AI, inside its free allowance:
10,000 "neurons" a day (read from Cloudflare's pricing page on 15 November 2026; over the allowance a free account's
calls fail, they are not charged). GitHub's own free models were retired on 30 July 2026 (its documentation says so).

    chat(model, messages, max_tokens)  ->  the model's words

  - One endpoint for every model: POST /accounts/{account}/ai/v1/chat/completions (Cloudflare's OpenAI-compatible form).
  - It needs CLOUDFLARE_API_TOKEN (Workers AI: Read and Edit) and CLOUDFLARE_ACCOUNT_ID, the repository's two secrets.
    No key and no answer is ever printed.
  - The ledger (data/auto/lane/usage.json): neurons spent today, by model. A call that would take the day past OUR_LIMIT
    is not made (Budget is raised): the lane stops for the day and goes on tomorrow. So the lane cannot cost money even
    on an account that would be charged.
  - A model's words are data. Nothing a model writes is ever run, and nothing it writes is published without passing the
    lane's gates (scripts/auto/lane.py).

A second free service, off until its key exists (the secret GROQ_API_KEY; the senior author's to decide): Groq. A model
named "groq:<its id>" is asked there (https://api.groq.com/openai/v1/chat/completions, the same form). Its free plan,
read on Groq's own page on 15 November 2026 (console.groq.com/docs/rate-limits): for each of openai/gpt-oss-120b,
openai/gpt-oss-20b and qwen/qwen3.8-27b, 30 requests and 8,000 tokens a minute, 1,000 requests and 200,000 tokens a day.
The ledger counts tokens for each of its models and a call that today's free tokens cannot hold is not made (Budget);
between calls it waits so that a minute never holds more than the plan allows. A free account is not charged.
"""
import sys, os, io, re, json, time, pathlib, datetime, calendar, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEDGER = ROOT / "data" / "auto" / "lane" / "usage.json"
API = "https://api.cloudflare.com/client/v4/accounts/{account}/ai/v1/chat/completions"
FREE_A_DAY = 10000      # Cloudflare's free allocation of neurons a day
OUR_LIMIT = 9000        # where the lane stops by itself. (18 November 2026, decision 31) For one day it was 6,000: sites 2.18 and 2.19 let the site's own
                        # server ask a model too, with a share of 3,500 of its own. Site 2.20 took the model out of the server (a fixed rule shows the
                        # papers' own words), so the lane is again the account's only user. On the free plan a used-up day ends in an error, never in a charge.
# neurons per million tokens, in and out (Cloudflare's pricing page, 15 November 2026); a model not listed is counted dear
PRICE = {"@cf/meta/llama-3.3-70b-instruct-fp8-fast": (26668, 204805), "@cf/meta/llama-3.1-8b-instruct-fp8-fast": (4119, 34868), "@cf/meta/llama-4-scout-17b-16e-instruct": (24545, 77273),
         "@cf/mistralai/mistral-small-3.1-24b-instruct": (31876, 50488), "@cf/google/gemma-3-12b-it": (31371, 50560), "@cf/google/gemma-4-26b-a4b-it": (9091, 27273),
         "@cf/qwen/qwen3-30b-a3b-fp8": (4625, 30475), "@cf/qwen/qwq-32b": (60000, 90909), "@cf/openai/gpt-oss-120b": (31818, 68182), "@cf/openai/gpt-oss-20b": (18182, 27273),
         "@cf/zai-org/glm-4.7-flash": (5500, 36400), "@cf/zai-org/glm-5.3-flash": (13636, 45455), "@cf/deepseek-ai/deepseek-v4.1-flash-1017": (27273, 109091),
         "@cf/ibm-granite/granite-4.0-h-micro": (1542, 10158), "@cf/nvidia/nemotron-3-120b-a12b": (45455, 136364)}
DEAR = (130000, 450000)
GROQ = "https://api.groq.com/openai/v1/chat/completions"
GROQ_FREE = {"openai/gpt-oss-120b": {"tpm": 8000, "tpd": 200000, "rpd": 1000}, "openai/gpt-oss-20b": {"tpm": 8000, "tpd": 200000, "rpd": 1000}, "qwen/qwen3.8-27b": {"tpm": 8000, "tpd": 200000, "rpd": 1000}}
GROQ_SHARE = 0.9        # of a day's free tokens, where we stop by ourselves
_minute = {}            # model -> [(when, tokens)] of the last minute


class Budget(Exception):
    """Today's free allowance is used up (or would be by this call)."""


class Unavailable(Exception):
    """No key, or the service cannot be used now."""


import threading
from contextlib import contextmanager
LOCK = threading.RLock()        # one writer of the count at a time (the lesson maker asks several models at once)
_call = threading.local()       # (20 November 2026) limits a caller sets for the calls of its own thread (quick)


@contextmanager
def quick(seconds):
    """Within it, a call this thread makes waits at most `seconds` for its answer, and a call that timed out, found the model busy or was refused
    for the minute is not tried again: Unavailable, so that another model takes the work. For the lane's readers (scripts/auto/lane.py, by_reader):
    on 20 November 2026 a reader that did not answer held its source for 80 seconds, and again, and questions ended with nothing read "for want of
    time" while other readers had room. Which model reads changes how much is found, never what is true."""
    was = getattr(_call, "s", None); _call.s = float(seconds)
    try: yield
    finally: _call.s = was


def _quick(): return getattr(_call, "s", None)

# ---------- a run's clock (19 November 2026) ----------
# The senior author, 18 November 2026, 23:42 Athens, of two questions he had sent: "the site is taking too long to answer my pending questions ... like 5 minutes
# pass and i don't have an answer ... it should be answered almost immediately". What the runs' own notes showed: one question took 34 minutes, because a slow
# free model read 21 sources one after another, each call waiting out its model's minute; another run sat on one step until GitHub stopped it after 40
# minutes; and every question sent meanwhile waited behind it. Nothing in this file knew how long a run had. Now it does: STOP_AT is the moment (time.time())
# after which no call is begun, waited for or tried again (Late is raised instead: the question is put down for this run and tried again in the next), and a
# call's own time limit never reaches past it. None: no clock (the exams, the trials, the lesson maker).
STOP_AT = None


class Late(Unavailable):
    """The time this run has for the question in hand is over: nothing more is asked or waited for."""


def time_left():
    """Seconds until STOP_AT (None where there is no clock)."""
    return None if STOP_AT is None else STOP_AT - time.time()


GIVE_WAY = None      # a question of the system's OWN that is being worked on: a function that says whether a run is waiting behind this one (a new question came). Asked every 25 seconds at most
_gave = [0.0, False]


def _in_time(wait=0.0, what="a model"):
    """Late, where a call that must first wait `wait` seconds could not begin with a few seconds of its own before STOP_AT; and where this run should
    give way to one that waits (GIVE_WAY): a person's new question is not kept waiting by one of the system's own."""
    if GIVE_WAY is not None:
        if time.time() - _gave[0] > 25:
            _gave[0] = time.time()
            try: _gave[1] = bool(GIVE_WAY())
            except Exception: _gave[1] = False
        if _gave[1]: raise Late("a run is waiting behind this one (a new question came): this question is left for the next run")
    if STOP_AT is not None and time.time() + max(0.0, wait) + 6 > STOP_AT:
        raise Late(f"the time for this question was over before {what} could be asked" + (f" (it would have waited {wait:.0f} seconds more for the room its free plan gives in a minute)" if wait >= 2 else ""))


def _capped(seconds):
    """A call's own time limit: never past STOP_AT."""
    return seconds if STOP_AT is None else max(5.0, min(float(seconds), STOP_AT - time.time()))


def _nap(seconds, real, what="a model"):
    """The wait before a call is tried again (real: a real call; a pretend one in a test never waits). Never past STOP_AT: Late instead."""
    if not real or seconds <= 0: return
    _in_time(seconds, what); time.sleep(seconds)


def _slot(key, gap, room, tokens, real=True):
    """When the next call of one model may begin. (19 November 2026) The lane reads its sources at once, so several calls of one model are asked for in
    the same second: each is given its own moment under the lock, `gap` seconds after the one before and, where the plan counts tokens a minute
    (room > 0), not before the minute has room for it. Returns (seconds to wait, the entry kept for this call: [when, tokens, what stood before])."""
    with LOCK:
        now = time.time(); before = _last_call.get(key, 0); start = max(now, before + gap) if real else now
        mine = _minute[key] = [e for e in _minute.get(key, []) if now - e[0] < 61]
        while real and room:
            inside = [e for e in mine if start - e[0] < 60]
            if not inside or sum(e[1] for e in inside) + tokens <= room: break
            start = min(e[0] for e in inside) + 61
        entry = [start, tokens, before]; mine.append(entry); _last_call[key] = start
        return max(0.0, start - now), entry


def _give_back(key, entry):
    """A moment that was kept for a call that is not made after all (the run's time was over): its room is free again."""
    with LOCK:
        entry[1] = 0
        if _last_call.get(key) == entry[0]: _last_call[key] = entry[2]


def today(): return datetime.datetime.now(datetime.timezone.utc).date().isoformat()   # the allowance resets at 00:00 UTC


def ledger():
    with LOCK:
        try: d = json.load(open(LEDGER, encoding="utf-8"))
        except (OSError, ValueError): d = {}
    if d.get("day") != today():        # a new day by UTC: Cloudflare's count begins again. What is counted by another clock is kept: Groq's allowance comes back over 24 hours, and each other service has its own day (svc_used: Google's begins at midnight Pacific time)
        # (27 November 2026) every paid service's month ("<svc>_pay") and its last read balance ("<svc>_credit") are kept too: until now only
        # Groq's was, so OpenRouter's month of spending was forgotten at each midnight by UTC (found the night after it was switched on, when the
        # ledger of 27 November held that day alone); its daily share and the credit it follows still held it within the credit bought.
        d = dict({"day": today(), "neurons": 0.0, "calls": 0, "by_model": {}}, **{k: d[k] for k in d if isinstance(d.get(k), dict) and (k in ("groq_rolling", "svc") or k.endswith("_pay") or k.endswith("_credit"))})
    return d


def spend(model, tokens_in, tokens_out, save=True):
    """Write one call into the ledger; returns the neurons it cost."""
    pi, po = PRICE.get(model, DEAR); n = tokens_in * pi / 1e6 + tokens_out * po / 1e6
    with LOCK:                                                               # (calls made at the same time: one writer of the count at a time)
        d = ledger(); d["neurons"] = round(d["neurons"] + n, 2); d["calls"] += 1
        m = d["by_model"].setdefault(model, {"calls": 0, "in": 0, "out": 0, "neurons": 0.0}); m["calls"] += 1; m["in"] += tokens_in; m["out"] += tokens_out; m["neurons"] = round(m["neurons"] + n, 2)
        if save:
            LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(d, open(LEDGER, "w", encoding="utf-8"), indent=1)
    return n


def left(): return max(0.0, OUR_LIMIT - ledger()["neurons"])


def rough_tokens(text): return int(len(text) / 3.6) + 8   # for the estimate before a call; the service's own count is used after it


# (29 November 2026, scripts/auto/see.py) A message may hold a picture: its content is then a list of parts, in the form OpenAI made common
# ([{"type": "text", "text": ...}, {"type": "image_url", "image_url": {"url": "data:image/webp;base64,..."}}]). Its words are its text parts; a
# picture is counted as PICTURE_TOKENS before the call (the service's own count is used after it).
PICTURE_TOKENS = 1300
def text_of(m):
    c = m.get("content")
    return c if isinstance(c, str) else " ".join(str(x.get("text") or "") for x in c or [] if isinstance(x, dict) and x.get("type") == "text")
def tokens_of(m):
    c = m.get("content")
    return rough_tokens(c) if isinstance(c, str) else rough_tokens(text_of(m)) + PICTURE_TOKENS * sum(1 for x in c or [] if isinstance(x, dict) and x.get("type") == "image_url")


def clean(text):
    """A model's words without the thinking some models print first."""
    text = re.sub(r"<(think|thought|thinking)>.*?</\1>", "", text or "", flags=re.S)          # (Google's Gemma writes <thought>…</thought>: seen on 16 November 2026)
    for end in ("</think>", "</thought>", "</thinking>"):
        if end in text: text = text.split(end, 1)[1]
    if re.match(r"\s*<(?:think|thought|thinking)>", text): return ""                                # it was still thinking when its room ran out: it wrote nothing
    return text.strip()


# ---------- more services (16 November 2026) ----------
# The senior author, 21:11: "we have to make this as perfect as possible as claude to how Fable 5.2 would generate answers". The exam
# says the free models we have catch about half of what a careful reader catches, so stronger readers are tried: three services
# with a free plan (Mistral's free mode, Google AI Studio's free tier, OpenRouter's free models) and, only if he chooses to pay, a
# top model through its own interface. A model is named "service:its name" ("mistral:mistral-large-latest"). Nothing here is used
# by the lane until a model has sat the exam (exam_models.py) and data/auto/lane/models.json names it.
#   key: the name of the repository secret; gap: seconds between two calls (the free plans count calls a minute);
#   calls: calls in a day (UTC) where we stop by ourselves; paid: a service that costs money for every call.
# What may be sent to any of them: our own wording of a question and passages of public papers and official pages. Never a
# visitor's words (those go to Cloudflare alone).
SERVICES = {
    "mistral": {"url": "https://api.mistral.ai/v1/chat/completions", "models": "https://api.mistral.ai/v1/models", "key": "MISTRAL_API_KEY", "gap": 1.5, "calls": 1500, "json": True},
    "gemini": {"url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "models": "https://generativelanguage.googleapis.com/v1beta/openai/models", "key": "GEMINI_API_KEY", "gap": 7.0, "calls": 180, "json": True},
    "openrouter": {"url": "https://openrouter.ai/api/v1/chat/completions", "models": "https://openrouter.ai/api/v1/models", "key": "OPENROUTER_API_KEY", "gap": 3.5, "calls": 45, "json": False},
    # (19 November 2026; his words, 20:50: "we have to connect it to every platform ... so NOTHING NEVER UNSTOPPABLY runs out") SambaNova Cloud's free tier: it applies only to an
    # account with no payment method (its own page, docs.sambanova.ai, rate limits, read that evening): each model 20 calls a minute, 20 calls a day and 200,000 tokens a day.
    # Strong models (DeepSeek V3.1 and V3.2, gpt-oss-120b, Llama 3.3 70B, Gemma 4 31B): a few strong readings a day, like Google's strong models. Off until the key exists.
    "sambanova": {"url": "https://api.sambanova.ai/v1/chat/completions", "models": "https://api.sambanova.ai/v1/models", "key": "SAMBANOVA_API_KEY", "gap": 3.5, "calls": 18, "json": False},
    # (19 November 2026; his words, 20:50: "A model of our own on GitHub's machines, used when the free allowances run out ... yes it has to work like an LLM")
    # an open model run by the run itself (scripts/auto/local_llm.py starts it on the machine; LOCAL_LLM_KEY says it is up, LOCAL_LLM_PORTS which port serves
    # which model). Nothing leaves the machine, nothing is counted against anyone's allowance: its only limit is the machine's speed (timeout: a call may take minutes).
    "local": {"url": "http://127.0.0.1:8088/v1/chat/completions", "models": "http://127.0.0.1:8088/v1/models", "key": "LOCAL_LLM_KEY", "gap": 0.0, "calls": 1000000, "json": True, "timeout": 900},
    "claude": {"url": "https://api.anthropic.com/v1/messages", "models": "https://api.anthropic.com/v1/models", "key": "ANTHROPIC_API_KEY", "gap": 0.4, "calls": 4000, "paid": True},
}
PRICES = ROOT / "data" / "auto" / "lane" / "prices.json"      # what a paid model costs, as read from its maker's own page, and the most that may be spent in a day and in a month
FREE = ROOT / "data" / "auto" / "lane" / "free-limits.json"   # what each free plan allows each model (calls a minute, calls a day), as read on the service's own page
OF_A_DAY = 0.9                                                 # where we stop by ourselves: nine tenths of the calls a free plan allows a model in a day
_last_call = {}
_minute = {}                                                   # model -> [(when, tokens)] of this run's calls in the last minute (for a plan that counts tokens a minute)
_quirks = {}                                                   # model -> {"no_system", "no_json"}: what a model refused once in this run, so that it is not asked that way again


def local_url(name, what="url"):
    """The address of the server that runs one local model (LOCAL_LLM_PORTS: {"its name": port}; else the first server's)."""
    try: port = int((json.loads(os.environ.get("LOCAL_LLM_PORTS") or "{}") or {}).get(name) or 8088)
    except (ValueError, TypeError, AttributeError): port = 8088
    return f"http://127.0.0.1:{port}/v1/" + ("chat/completions" if what == "url" else "models")


def service_of(model):
    """("mistral", "mistral-large-latest") for "mistral:mistral-large-latest"; (None, model) for Cloudflare's and Groq's models."""
    svc, _, name = model.partition(":")
    return (svc, name) if svc in SERVICES and name else (None, model)


def day_of(svc, now=None):
    """The day a service counts its free calls by. Google counts a day from midnight Pacific time (its own page says so), the others by UTC."""
    if svc == "gemini":
        n = now or datetime.datetime.now(datetime.timezone.utc)
        try:
            import zoneinfo; return n.astimezone(zoneinfo.ZoneInfo("America/Los_Angeles")).date().isoformat()
        except Exception: return (n - datetime.timedelta(hours=8)).date().isoformat()
    return today() if now is None else now.date().isoformat()


def svc_used(svc, d=None):
    """What was used of a service: {"day", "calls", "in", "out", "usd", "month", "usd_month"} (a day as the service counts it: day_of; a month by UTC)."""
    u = dict(((d if d is not None else ledger()).get("svc") or {}).get(svc) or {})
    if u.get("day") != day_of(svc): u.update(day=day_of(svc), calls=0, usd=0.0, models={}, **{"in": 0, "out": 0})
    if u.get("month") != today()[:7]: u.update(month=today()[:7], usd_month=0.0)
    return u


def prices():
    try: return json.load(open(PRICES, encoding="utf-8"))
    except (OSError, ValueError): return {}


def usd_left(svc="claude"):
    """Dollars a paid service may still be asked for today (the smaller of what is left of the day's and of the month's limit in prices.json; 0 where no limit is written)."""
    p = prices(); u = svc_used(svc)
    return max(0.0, min(float(p.get("usd_a_day") or 0) - u["usd"], float(p.get("usd_a_month") or 0) - u["usd_month"]))


def free_limits():
    try: return json.load(open(FREE, encoding="utf-8"))
    except (OSError, ValueError): return {}


def limits_of(model):
    """What its free plan allows one model of a service: {"gap": seconds between two calls, "calls": calls in a day where we
    stop by ourselves, "tpm": tokens a minute or None}. From data/auto/lane/free-limits.json (the first pattern of the
    service's list that matches the model's name, else the service's "else"); where the file says nothing, the service's own
    cautious numbers above. (The senior author, 16 November 2026: Google gives its models very different free allowances, from
    20 calls a day to 14,400.)"""
    svc, name = service_of(model); S = SERVICES[svc]; f = free_limits().get(svc) or {}
    if svc == "openrouter":
        if not name.endswith(":free"): return {"gap": 0.5, "calls": 10 ** 6, "tpm": None}       # (26 November 2026) a paid model: money is its limit (pay_share), not calls
        P = pay("openrouter"); n = int(P.get("free_calls_a_day") or 0) if P.get("credits_bought") else 0
        if n: return {"gap": S["gap"], "calls": n, "tpm": None}
    row = next((r for r in f.get("models") or [] if isinstance(r, dict) and re.search(str(r.get("match") or "$^"), name)), None) or (f.get("else") if isinstance(f.get("else"), dict) else None)
    if not row: return {"gap": S["gap"], "calls": S["calls"], "tpm": None}
    rpm, rpd = float(row.get("rpm") or 60.0 / S["gap"]), float(row["rpd"] if isinstance(row.get("rpd"), (int, float)) else S["calls"] / OF_A_DAY)
    return {"gap": round(60.0 / max(rpm, 0.1) * 1.1, 2), "calls": int(rpd * OF_A_DAY), "tpm": (int(row["tpm"]) if row.get("tpm") else None)}


def calls_left(x):
    """Calls still open today: for a model of a service ("gemini:gemma-...": its own free allowance), or for a whole service by its name."""
    svc, name = service_of(x)
    if svc == "openrouter" or x == "openrouter":                       # (26 November 2026) only the free models count against the free day; a paid model is limited by money
        if svc and not name.endswith(":free"): return 10 ** 6 if pay_share(0.002, FOR in ("visitor", "exam"), svc="openrouter")[0] else 0   # (no money left today or this month: no team takes it)
        u = svc_used("openrouter"); free_used = int(u.get("calls") or 0) - sum(int(v or 0) for k, v in (u.get("models") or {}).items() if not str(k).endswith(":free"))
        return max(0, limits_of("openrouter:x:free")["calls"] - free_used)
    if svc: return max(0, min(limits_of(x)["calls"] - int((svc_used(svc).get("models") or {}).get(name) or 0), SERVICES[svc]["calls"] - svc_used(svc)["calls"] if not (free_limits().get(svc) or {}) else 10 ** 9))
    return max(0, SERVICES[x]["calls"] - svc_used(x)["calls"])


def calls_fit(by_model):
    """Can these calls ({a service's model: how many}) all still be made today? Each model against its own allowance; and where
    a service counts all its models together (no list of its own in free-limits.json: OpenRouter's free models), their sum."""
    by_svc = {}
    for m, n in by_model.items():
        if n > calls_left(m): return False
        svc = service_of(m)[0]
        if svc == "openrouter" and not m.endswith(":free"): continue        # (a paid model is not counted against the free day)
        by_svc[svc] = by_svc.get(svc, 0) + n
    return all(bool(free_limits().get(svc)) or n <= calls_left(svc) for svc, n in by_svc.items())


def never_paid(model):
    """Why a model may not be asked because it could cost money, or "" (the senior author, 16 November 2026: "Pharmakon must use
    only free API models, with no billing, paid subscriptions, credit purchases or unexpected charges"). This is code, not a
    setting: at OpenRouter only a model whose name ends in ":free" costs nothing, so no other is ever asked there."""
    svc, name = service_of(model)
    if svc == "openrouter" and not name.endswith(":free"):
        # (26 November 2026; the senior author, 18:26: "use OpenRouter as a paid backup ... a strict $10 monthly OpenRouter spending limit") a model that costs
        # money at OpenRouter is asked only while paying there is switched on (pay.json, openrouter.paid) and pay.json names its price ceiling
        P = pay("openrouter")
        if not P.get("paid"): return f"{name} costs money at OpenRouter, and paying there is switched off (data/auto/lane/pay.json, openrouter.paid): never asked"
        if not price_of("openrouter", name): return f"{name} costs money at OpenRouter and data/auto/lane/pay.json names no price ceiling for it: never asked"
    return ""


def cost(model, tokens_in, tokens_out):
    """Dollars for a call of a paid model, by data/auto/lane/prices.json ($ per million tokens: [in, out]); None when its price is not written there."""
    p = (prices().get("models") or {}).get(model)
    return None if not p else tokens_in * p[0] / 1e6 + tokens_out * p[1] / 1e6


def has(model):
    """Can this model be asked at all on this machine (is its service's key there)?"""
    svc, _ = service_of(model)
    if svc == "openrouter" and not model.endswith(":free") and not (pay("openrouter").get("lane") or TRYING): return False   # (26 November 2026) not for the lane's teams until "lane" is on: exams and trials first
    if svc: return bool((os.environ.get(SERVICES[svc]["key"]) or "").strip()) and not never_paid(model)
    return bool((os.environ.get("GROQ_API_KEY") or "").strip()) if model.startswith("groq:") else bool((os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip())


def chat_service(model, messages, max_tokens, opener=None, tries=3):
    """A call to one of SERVICES. Mistral, Google and OpenRouter take the same request (the form OpenAI made common); Claude's
    own interface takes the system text apart from the messages. A paid service is never asked beyond the limits written in
    data/auto/lane/prices.json, and never for a model whose price is not written there."""
    svc, name = service_of(model); S = SERVICES[svc]
    key = (os.environ.get(S["key"]) or "").strip()
    if not key: raise Unavailable(f"no key for {svc} (the repository secret {S['key']} is not set)")
    if never_paid(model): raise Unavailable(never_paid(model))
    lim = limits_of(model)
    if lim["calls"] <= 0: raise Unavailable(f"{name}: what {svc}'s free plan allows this model is not written in data/auto/lane/free-limits.json: not asked")
    if calls_left(model) <= 0: raise Budget(f"{svc}: today's calls for {name} are used ({lim['calls']} is where we stop)")
    est_in = sum(tokens_of(m) for m in messages)
    or_paid = svc == "openrouter" and not name.endswith(":free")
    if or_paid:                                                              # (26 November 2026) OpenRouter's paid backup: within the month's pot and today's share, at the ceiling price
        pr = price_of("openrouter", name)
        ok, why = pay_share(est_in * pr[0] / 1e6 + max_tokens * pr[1] / 1e6, FOR in ("visitor", "exam"), svc="openrouter")
        if not ok: raise Budget(why)
    if S.get("paid"):
        c = cost(model, est_in, max_tokens)
        if c is None: raise Unavailable(f"{model} costs money and its price is not in data/auto/lane/prices.json: not asked")
        if c > usd_left(svc): raise Budget(f"{svc}: the spending limit cannot hold this call (${svc_used(svc)['usd']:.2f} spent today, ${svc_used(svc)['usd_month']:.2f} this month)")
    if svc == "claude":
        system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
        body = {"model": name, "max_tokens": max_tokens, "temperature": 0, "messages": [{"role": m["role"], "content": m["content"]} for m in messages if m["role"] != "system"]}
        if system: body["system"] = system
        eff = EFFORT.get(name)                                              # an exam's or a trial's own choice: the model thinks before it answers
        if eff in ("low", "medium", "high"):
            budget = {"low": 1500, "medium": 4000, "high": 10000}[eff]; body.update(max_tokens=max_tokens + budget, thinking={"type": "enabled", "budget_tokens": budget}); body.pop("temperature")
        headers = {"x-api-key": key, "anthropic-version": "2023-06-01", "Content-Type": "application/json", "User-Agent": "pharmakon-lane/1 (+https://pharmakon.world)"}
    else:
        def common():
            q = _quirks.get(model, set()); ms = messages
            if "no_system" in q:                                             # the system text goes in front of the first thing the user says
                system = "\n\n".join(m["content"] for m in messages if m["role"] == "system"); ms = [dict(m) for m in messages if m["role"] != "system"]
                if system and ms and ms[0]["role"] == "user": ms[0]["content"] = system + "\n\n" + ms[0]["content"] if isinstance(ms[0]["content"], str) else [{"type": "text", "text": system}] + list(ms[0]["content"])
            b = {"model": name, "messages": ms, "max_tokens": max_tokens, "temperature": 0}
            if S.get("json") and "no_json" not in q and any("json" in text_of(m).lower() for m in messages): b["response_format"] = {"type": "json_object"}
            if EFFORT.get(name) in ("low", "medium", "high") and svc == "gemini": b["reasoning_effort"] = EFFORT[name]
            return b
        body = common()
        headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "pharmakon-lane/1 (+https://pharmakon.world)"}
        if svc == "openrouter": headers.update({"HTTP-Referer": "https://pharmakon.world", "X-Title": "Pharmakon"})
        if or_paid:                                                          # never above the ceiling, never a provider that keeps or trains on what is sent (openrouter.ai/docs: provider routing)
            P = pay("openrouter"); row = (P.get("models") or {}).get(name) or {}
            prov = dict(P.get("provider") or {}); prov.update(row.get("provider") or {}); prov["max_price"] = {"prompt": price_of("openrouter", name)[0], "completion": price_of("openrouter", name)[1]}
            prov.setdefault("data_collection", "deny"); body["provider"] = prov
            if row.get("reasoning"): body["reasoning"] = {"effort": EFFORT.get(name) or row["reasoning"]}
    op = opener or urllib.request.urlopen; last = None; k = -1; again = 0; busy = 0
    while k + 1 < tries:
        k += 1
        # (each model has its own calls a minute; a plan that counts tokens a minute: this run's own calls of the last minute are counted before the next is sent)
        wait, kept = _slot(model, lim["gap"], OF_A_DAY * lim["tpm"] if lim["tpm"] else 0, est_in + max_tokens, real=not opener)
        if not opener:
            try: _in_time(wait, name)
            except Late: _give_back(model, kept); raise
            if wait > 0: time.sleep(wait)
        try:
            few = not S.get("paid") and 0 < lim["calls"] <= 20                 # a model with a handful of free calls a day (Google's strong readers): each call is dear
            url = local_url(name) if svc == "local" else S["url"]
            limit = S["timeout"] if S.get("timeout") else 180 if S.get("paid") else (170 if STOP_AT is None else 80) if few else 80
            if _quick(): limit = min(limit, _quick())
            with op(urllib.request.Request(url, data=json.dumps(body).encode("utf-8"), headers=headers), timeout=_capped(limit)) as r: d = json.loads(r.read().decode("utf-8"))      # (a free service that does not answer in 80 seconds is busy: a run must not hang on it. 17 November 2026: a strong reader that thinks before it answers is given 170 seconds; Gemini 3.8 Flash did not answer six sentences in 80)
        except urllib.error.HTTPError as e:
            whole = e.read().decode("utf-8", "replace")[:6000] if hasattr(e, "read") else ""; detail = whole[:400]; last = f"{svc} answered {e.code}: {detail}"
            if e.code == 429 or (e.code == 529 and svc == "claude"):
                a_day = re.search(r"per[ _-]?day|daily|free-models-per-day", whole, re.I); a_minute = re.search(r"per[ _-]?(?:minute|second)|\bRPM\b|\bTPM\b", whole, re.I)
                if a_day or (not a_minute and re.search(r"quota|RESOURCE_EXHAUSTED|credit balance|insufficient|exceeded your current", whole, re.I)):
                    L = ledger(); used = svc_used(svc, L); used.setdefault("models", {})[name] = max(int(used["models"].get(name) or 0), lim["calls"]); L.setdefault("svc", {})[svc] = used      # the service's own word is believed: this model is done for today
                    LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)
                    raise Budget(f"{svc} says the allowance is used up: {detail[:160]}")
                ra = str((e.headers or {}).get("Retry-After") or "").strip(); rd = re.search(r'"retryDelay":\s*"(\d+(?:\.\d+)?)s?"', whole)
                secs = min(65, int(float(ra)) + 1) if re.fullmatch(r"\d+(?:\.\d+)?", ra) else min(65, int(float(rd.group(1))) + 1) if rd else 25
                if _quick(): raise Unavailable(last)                         # (another model takes the work: quick)
                if k + 1 < tries: _nap(secs, not opener, f"{name} again ({last[:120]})"); continue
            if _quick() and e.code in (500, 502, 503, 504): raise Unavailable(last)
            if e.code == 503 and not S.get("paid") and busy < 4 and re.search(r"high demand|overloaded|UNAVAILABLE|try again later", whole, re.I):     # a free model that many people are asking at once: waited out, up to about a minute in all
                busy += 1; _nap((6, 12, 20, 30)[busy - 1], not opener, f"{name} again ({last[:120]})"); k -= 1; continue
            if e.code in (500, 502, 503, 504) and k + 1 < tries: _nap(4 * (k + 1), not opener, f"{name} again ({last[:120]})"); continue
            if e.code in (400, 404, 422) and svc != "claude" and again < 2:      # some open models take no system text, or no JSON mode: asked once more without, and remembered for this run
                q = _quirks.setdefault(model, set()); new_q = None
                if "no_system" not in q and re.search(r"developer instruction|system (?:instruction|prompt|role|message)s?\b[^.]{0,60}\bnot (?:enabled|supported|allowed)|does not support system", whole, re.I): new_q = "no_system"
                elif "no_json" not in q and "response_format" in body and re.search(r"json mode|response_format|response[_ ]mime|json_object|structured output", whole, re.I): new_q = "no_json"
                if new_q: q.add(new_q); body = common(); again += 1; k -= 1; continue
            if e.code == 402 and or_paid: raise Budget(f"OpenRouter refused for want of credit or of the key's limit: {detail[:160]}")   # (26 November 2026) the account's own limit: the budget is at its end
            if e.code in (400, 401, 402, 403, 404, 413, 422): raise Unavailable(last)
            continue
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            last = f"{svc} could not be reached: {str(e)[:160]}"
            if isinstance(e, TimeoutError) or "timed out" in str(e).lower():      # (17 November 2026) the request was sent and the service was working on it: it counts it as a call, so we do; and a model with few calls a day is not asked the same thing again at once
                with LOCK:
                    L = ledger(); used = svc_used(svc, L); used["calls"] += 1; used.setdefault("models", {})[name] = int(used["models"].get(name) or 0) + 1; L.setdefault("svc", {})[svc] = used
                    LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)
                if few: break
            if _quick(): break
            if k + 1 < tries: _nap(4, not opener, f"{name} again ({last[:120]})"); continue
            break
        if svc == "claude":
            text = "".join(b.get("text", "") for b in d.get("content") or [] if b.get("type") == "text"); u = d.get("usage") or {}
            t_in, t_out, finish = int(u.get("input_tokens") or est_in), int(u.get("output_tokens") or rough_tokens(text)), d.get("stop_reason")
            reasoned = sum(len(b.get("thinking", "")) for b in d.get("content") or [] if b.get("type") == "thinking")
        else:
            ch = (d.get("choices") or [{}])[0]; msg = ch.get("message") or {}; text = msg.get("content") or ""; u = d.get("usage") or {}
            if isinstance(text, list): text = "".join(x.get("text", "") for x in text if isinstance(x, dict))
            t_in, t_out, finish = int(u.get("prompt_tokens") or est_in), int(u.get("completion_tokens") or rough_tokens(text)), ch.get("finish_reason")
            reasoned = len(msg.get("reasoning") or msg.get("reasoning_content") or "")
        with LOCK:                                                           # (the lesson maker asks several models at once: one writer of the count at a time)
            L = ledger(); used = svc_used(svc, L); used["calls"] += 1; used["in"] += t_in; used["out"] += t_out
            used.setdefault("models", {})[name] = int(used["models"].get(name) or 0) + 1
            c = cost(model, t_in, t_out) if S.get("paid") else 0.0
            used["usd"] = round(used["usd"] + (c or 0.0), 6); used["usd_month"] = round(used["usd_month"] + (c or 0.0), 6)
            L.setdefault("svc", {})[svc] = used
            LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)
            LAST.clear(); LAST.update({"finish": finish, "in": t_in, "out": t_out, "reasoned": reasoned, "wrote": len(text)})
        if or_paid:                                                          # what OpenRouter says the call cost (usage.cost, in every answer); else the ceiling price
            real = u.get("cost") if isinstance(u.get("cost"), (int, float)) else None
            pay_count(name, t_in, t_out, FOR == "visitor", svc="openrouter", usd=real); LAST["usd"] = real; LAST["provider"] = d.get("provider")
        return clean(text)
    raise Unavailable(last or f"{svc} gave no answer")


def models_of(svc, opener=None):
    """The names of the models a service offers this key (its own list), or the reason it gave none. No key is ever returned."""
    S = SERVICES[svc]; key = (os.environ.get(S["key"]) or "").strip()
    if not key: return None, "no key"
    headers = {"x-api-key": key, "anthropic-version": "2023-06-01"} if svc == "claude" else {"Authorization": "Bearer " + key}
    try:
        with (opener or urllib.request.urlopen)(urllib.request.Request(S["models"], headers=dict(headers, **{"User-Agent": "pharmakon-lane/1 (+https://pharmakon.world)"})), timeout=60) as r: d = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e: return None, f"answered {e.code}"
    except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e: return None, "could not be reached: " + str(e)[:120]
    rows = d.get("data") if isinstance(d, dict) else d
    return sorted({str(x.get("id") or x.get("name") or "").replace("models/", "") for x in rows or [] if isinstance(x, dict)} - {""}), ""


def groq_level(name, d=None, now=None):
    """(tokens, calls) of one of Groq's models that count against its free plan right now, by our own count. Groq's day is
    not a calendar day: what was used comes back bit by bit over the next 24 hours (its refusals say "try again in 8m"),
    so the count drains at one day's allowance in 24 hours. (Until 16 November 2026 this file began every model anew at
    00:00 UTC; a batch just after midnight would have been promised tokens that Groq had not given back yet.)"""
    lim = GROQ_FREE.get(name); r = ((d if d is not None else ledger()).get("groq_rolling") or {}).get(name) or {}
    if not lim: return 0.0, 0.0
    dt = max(0.0, (now or time.time()) - float(r.get("at") or 0))
    return max(0.0, float(r.get("tokens") or 0) - lim["tpd"] * dt / 86400), max(0.0, float(r.get("calls") or 0) - lim["rpd"] * dt / 86400)


def groq_left(name, now=None):
    """Tokens of Groq's free plan that one of its models can still take now, by our own count (we stop at GROQ_SHARE of it)."""
    lim = GROQ_FREE.get(name)
    if not lim: return 0
    if groq_paid():                                                            # (21 November 2026) on the paid plan, room is what the pot allows this question
        return int(lim["tpd"]) if (pay().get("prices") or {}).get(name) and pay_share(0.005, FOR == "visitor")[0] else 0
    tokens, calls = groq_level(name, now=now)
    return 0 if calls >= lim["rpd"] * GROQ_SHARE else max(0, int(lim["tpd"] * GROQ_SHARE - tokens))


def groq_count(name, used, calls=1, full=False):
    """Write a call at Groq into the ledger: the day's count (for the record) and the draining count (for what is left).
    full: Groq itself said the day's plan is used up, so the draining count is set to the whole allowance."""
    with LOCK:                                                               # (calls made at the same time: one writer of the count at a time)
        L = ledger(); now = time.time(); lim = GROQ_FREE[name]
        g = L.setdefault("groq", {}).setdefault(name, {"calls": 0, "tokens": 0}); g["calls"] += calls; g["tokens"] += used
        tokens, n = groq_level(name, L, now)
        L.setdefault("groq_rolling", {})[name] = {"at": round(now), "tokens": lim["tpd"] if full else round(tokens + used), "calls": round(n + calls, 2)}
        LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)


PAY = ROOT / "data" / "auto" / "lane" / "pay.json"   # (21 November 2026) Groq's paid plan: the month's pot, the visitors' floor, the prices (its _note says how)
FOR = "list"   # whose question a call serves: "visitor" (a question a person sent: it may spend from the pot at any hour) or "list" (what the lane answers by itself)


def pay(svc="groq"):
    """The paid settings of one service in data/auto/lane/pay.json: "groq" (its paid plan, switched off while Groq takes no upgrades) or "openrouter" (the paid
    backup, 26 November 2026: the senior author's "use OpenRouter as a paid backup", with a strict monthly limit)."""
    try: return json.load(open(PAY, encoding="utf-8")).get(svc) or {}
    except (OSError, ValueError, AttributeError): return {}


SVC_NAME = {"groq": "Groq", "openrouter": "OpenRouter"}
TRYING = False   # (26 November 2026) an exam or a trial is running (exam_models.py, trial.py): a paid OpenRouter model may then be asked although the lane's teams may not use it yet ("lane": false)


def price_of(svc, name):
    """[$ in, $ out] per million tokens that a paid call is budgeted at: Groq's price; at OpenRouter the ceiling the request carries (max_price), so that the real
    price is never higher than the budget (the real cost comes back with the answer and is what is counted)."""
    P = pay(svc)
    if svc == "openrouter": return list(((P.get("models") or {}).get(name) or {}).get("max") or []) or None
    return (P.get("prices") or {}).get(name)


def groq_paid(): return bool(pay().get("paid"))


def _pay_ledger(L, svc="groq"):
    g = L.get(svc + "_pay") if isinstance(L.get(svc + "_pay"), dict) else {}
    if g.get("month") != today()[:7]: g = {"month": today()[:7], "usd": 0.0, "days": dict(g.get("days") or {})}
    return g


CREDIT_EVERY = 3600   # (26 November 2026) OpenRouter's balance is read at most once an hour


def credit_left(svc="openrouter"):
    """(26 November 2026; the senior author, 19:48: the money "should be able to last the whole month") What the account at OpenRouter still holds, by
    its own count (GET /api/v1/credits: bought minus used), read at most once an hour, within the run's clock, and kept in the ledger; None where it is not
    known (the setting "follow_credit" off, no key, no answer yet). pay_share never plans on money the account does not hold, so that what is left is
    spread over the days left in the month, and a credit bought once is not spent before the month ends."""
    if svc != "openrouter" or not pay(svc).get("follow_credit"): return None
    c = ledger().get("openrouter_credit") or {}
    if time.time() - float(c.get("t") or 0) >= CREDIT_EVERY:
        key, got = (os.environ.get("OPENROUTER_API_KEY") or "").strip(), None
        if key and (time_left() is None or time_left() > 20):
            try:
                req = urllib.request.Request("https://openrouter.ai/api/v1/credits", headers={"Authorization": "Bearer " + key, "User-Agent": "pharmakon-lane/1 (+https://pharmakon.world)"})
                with urllib.request.urlopen(req, timeout=_capped(10)) as r: d = json.loads(r.read().decode("utf-8", "replace")).get("data") or {}
                got = round(float(d["total_credits"]) - float(d["total_usage"]), 6)
            except Exception: got = None
        with LOCK:
            L = ledger(); c = {"t": time.time(), "left": got if got is not None else c.get("left"), "read": got is not None, "on": today()}
            L["openrouter_credit"] = c; LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)
    v = c.get("left")
    return float(v) if v is not None else None


SITE_COUNTS = ROOT / "data" / "auto" / "instant" / "counts.json"   # (1 December 2026) the site's own server: what its answers at once cost each day (am:<day>)


def site_left(P):
    """(1 December 2026, decision 55) The website's own key draws on the same credit at OpenRouter as this lane: what it may still spend this month
    ("site_usd_a_month", $3, less what the server's own day counts say it spent: data/auto/instant/counts.json) is never this lane's. Where the counts
    are not known, the whole $3 is left to it."""
    cap = float(P.get("site_usd_a_month") or 0)
    if cap <= 0: return 0.0
    try: days = (json.load(open(SITE_COUNTS, encoding="utf-8")).get("days") or {})
    except (OSError, ValueError, AttributeError): days = {}
    ym = today()[:7]; spent = sum(float((v or {}).get("usd") or 0) + float((v or {}).get("jusd") or 0) for k, v in days.items() if str(k).startswith(ym) and isinstance(v, dict))   # (2.34.3) jusd: the papers list read by a model
    return max(0.0, cap - spent)


def pay_share(est=0.0, visitor=False, L=None, svc="groq"):
    """(May a call of about est dollars be paid for at Groq, why not). A person's question: while the month's pot holds it. The list: only within today's share of
    what is above the floor kept for visitors (the busiest of the last seven days' visitor spending, at least visitors_least_a_day, times margin, times the days left
    in the month), the share being that rest divided by the days left. data/auto/lane/pay.json."""
    P = pay(svc); g = _pay_ledger(L if L is not None else ledger(), svc); who = SVC_NAME.get(svc, svc)
    month, spent = float(P.get("usd_a_month") or 0), float(g.get("usd") or 0)
    cl = credit_left(svc)
    if cl is not None: cl = max(0.0, cl - site_left(P))      # (1 December 2026) what the website's own key may still spend this month is not this lane's
    if cl is not None and est > cl: return False, f"the credit at {who} is used up for this lane (${cl:.2f} left once the website's own share is kept)"
    d = datetime.date.fromisoformat(today()); days = g.get("days") or {}; td = days.get(today()) or {}
    # (1 December 2026; the senior author: "Prioritize user-submitted questions over automated forum questions ... Avoid wasting tokens and credits") Tests and
    # trials have a pot of their own inside the month's money ("exam_usd_a_month", or "exam_usd_by_month" for one month), so that they never take what the
    # questions people send need; people's questions and the lane's own list share the rest.
    ym = today()[:7]; exam_cap = (P.get("exam_usd_by_month") or {}).get(ym, P.get("exam_usd_a_month")); kinds = ("visitors", "list", "exam")
    if exam_cap is not None:
        exam_cap = float(exam_cap); exam_spent = sum(float(v.get("exam") or 0) for k, v in days.items() if k.startswith(ym))
        if FOR == "exam":
            if exam_spent + est > exam_cap: return False, f"this month's ${exam_cap:.2f} for tests at {who} is spent (${exam_spent:.2f} so far)"
            return True, ""
        month, spent, kinds = max(0.0, month - exam_cap), spent - exam_spent, ("visitors", "list")       # the questions' own money: the month's, less the tests' pot
        if cl is not None: cl = max(0.0, cl - max(0.0, exam_cap - exam_spent))                         # (and of the credit, what the tests may still spend is not theirs)
    if cl is not None: month = min(month, spent + cl)   # (26 November 2026) never plan on money the account does not hold: what is left is spread over the days left
    if spent + est > month: return False, f"this month's ${month:.2f} at {who} is spent (${spent:.2f} so far)"
    # (29 November 2026; the senior author: "is there a daily limit the key uses so as to not run out of monthly tokens?") EVERY call, a person's question and an
    # exam too, is held to today's share of what is left: what is left of the month's money (never more than the account holds) divided by the days left, today
    # included. A quiet day leaves more for the days after it; no day, however busy, can spend what the rest of the month needs. Until now a person's question was
    # paid for while the month's pot held it, so a busy week could have spent the month in days.
    left_days = calendar.monthrange(d.year, d.month)[1] - d.day + 1; today_spent = sum(float(td.get(k) or 0) for k in kinds)
    # and never more than twice an even day of the month ("busiest_day"): the credit does not renew by itself, so what a month leaves is not spent in its last days
    allow = min(max(0.0, month - (spent - today_spent)) / left_days, float(P.get("busiest_day") or 2.0) * month / calendar.monthrange(d.year, d.month)[1])
    if today_spent + est > allow: return False, f"today's share of the money at {who} is spent (${allow:.2f} today: what is left of this month's ${month:.2f} spread over the {left_days} days left, and never more than twice an even day)"
    if visitor: return True, ""
    # (1 December 2026) the lane's own list (questions found on forums) gets only what people's questions are not expected to need today: what they spent on an
    # average day of the last seven (at least visitors_least_a_day), times margin, less what they spent today already, is kept for them. Until now the floor was
    # the BUSIEST of the seven days, for every day left in the month: one busy day (29 November) left the list nothing for a week.
    need = max(sum(float((days.get((d - datetime.timedelta(i)).isoformat()) or {}).get("visitors", 0)) for i in range(1, 8)) / 7, float(P.get("visitors_least_a_day") or 0)) * float(P.get("margin") or 1.5)
    keep = max(0.0, need - float(td.get("visitors", 0)))
    share = max(0.0, allow - float(td.get("visitors", 0)) - keep)
    if P.get("even"): share = min(share, month / calendar.monthrange(d.year, d.month)[1])   # (26 November 2026, OpenRouter) never more than an even share of the month a day
    if float(td.get("list", 0)) + est > share: return False, f"today's share of the money at {who} for the lane's own questions is spent (${share:.2f} today: ${keep:.2f} more is kept for the questions people send)"
    return True, ""


def pay_count(name, t_in, t_out, visitor, svc="groq", usd=None):
    """Write a paid call into the ledger (the month's dollars, and each day's for visitors, for the list and for exams, forty days kept); returns its dollars.
    usd: what the service itself says the call cost (OpenRouter's usage.cost); else the budget price times the tokens."""
    pr = price_of(svc, name) or [0, 0]; c = float(usd) if usd is not None else t_in * pr[0] / 1e6 + t_out * pr[1] / 1e6
    with LOCK:
        L = ledger(); g = _pay_ledger(L, svc); g["usd"] = round(float(g.get("usd") or 0) + c, 6)
        dd = g["days"].setdefault(today(), {"visitors": 0.0, "list": 0.0}); k = "exam" if FOR == "exam" else "visitors" if visitor else "list"; dd[k] = round(float(dd.get(k) or 0) + c, 6)
        cut = (datetime.date.fromisoformat(today()) - datetime.timedelta(40)).isoformat(); g["days"] = {k2: v for k2, v in g["days"].items() if k2 >= cut}
        L[svc + "_pay"] = g; LEDGER.parent.mkdir(parents=True, exist_ok=True); json.dump(L, open(LEDGER, "w", encoding="utf-8"), indent=1)
    return c


def chat_groq(model, messages, max_tokens, opener=None, tries=3):
    name = model[5:]; token = (os.environ.get("GROQ_API_KEY") or "").strip()
    if not token: raise Unavailable("no key for Groq (the secret GROQ_API_KEY is not set)")
    lim = GROQ_FREE.get(name)
    if not lim: raise Unavailable(f"{name} is not on the list of Groq's free models that this file knows")
    est = sum(rough_tokens(m["content"]) for m in messages) + max_tokens
    if est > lim["tpm"]: raise Unavailable(f"this call is larger than Groq's free plan allows in a minute ({est} of {lim['tpm']} tokens)")
    paid = groq_paid()
    if paid:                                                                   # (21 November 2026) the paid plan: the pot and its shares, not the free day's tokens
        pr = (pay().get("prices") or {}).get(name)
        if not pr: raise Unavailable(f"{name} costs money at Groq and its price is not in data/auto/lane/pay.json: not asked")
        ok, why = pay_share(max(0, est - max_tokens) * pr[0] / 1e6 + max_tokens * pr[1] / 1e6, FOR == "visitor")
        if not ok: raise Budget(why)
    elif est > groq_left(name): raise Budget(f"today's free tokens at Groq cannot hold this call for {name}")
    wait, kept = _slot(name, 2.2, lim["tpm"], est, real=opener is None)                  # wait for the minute to have room (and never more than 30 calls in one)
    if opener is None:
        try: _in_time(wait, name)
        except Late: _give_back(name, kept); raise
        if wait > 0: time.sleep(wait)
    body = {"model": name, "messages": messages, "max_completion_tokens": max_tokens, "temperature": 0}
    # how each model reasons at Groq (console.groq.com/docs/reasoning, read 16 November 2026): gpt-oss takes reasoning_effort low, medium or high and
    # returns its reasoning apart from its answer (reasoning_format is not for it); qwen3.8-27b does not reason unless an effort is set, and with
    # reasoning_format "hidden" its answer comes without its reasoning. The larger gpt-oss writes and checks (medium); the smaller only reads (low).
    # (Until 16 November 2026, 19:40 this line asked "20b" in name, which "gpt-oss-120b" also holds: the larger model wrote plans and checked with LOW
    # effort in lanes 7 to 9 and in its first exam. EFFORT: an exam's or a trial's own choice for a model.)
    if name.startswith("openai/gpt-oss"): body["reasoning_effort"] = EFFORT.get(name) or ("low" if name.endswith("gpt-oss-20b") else "medium")
    elif name.startswith("qwen/qwen3"):                                # Groq's free plan gives it 1,000 output tokens a minute (its refusal of 16 November 2026: "output tokens per minute (OTPM): Limit 1000"): it answers without reasoning first, and never more than 900 tokens
        body["reasoning_effort"] = "none"; body["max_completion_tokens"] = max_tokens if paid else min(max_tokens, 900)   # (21 November 2026) the paid plan does not cut a draft at 900 (the "wrong form" of a cut reply)
    op = opener or urllib.request.urlopen
    for k in range(tries):
        req = urllib.request.Request(GROQ, data=json.dumps(body).encode("utf-8"), method="POST", headers={"Authorization": "Bearer " + token, "Content-Type": "application/json", "User-Agent": "Pharmakon (https://pharmakon.world; mailto:contact@pharmakon.world)"})
        try:
            with op(req, timeout=_capped(min(180, _quick() or 180))) as r: d = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = ""
            try: detail = e.read().decode("utf-8", "replace")[:300]
            except Exception: pass
            if e.code == 429 and re.search(r"per day|TPD|RPD|daily", detail, re.I):
                groq_count(name, 0, 0, full=True)                        # our count was too low: Groq's own word is taken, and the next team is chosen without this model
                raise Budget("Groq says today's free plan is used up for " + name)
            if e.code in (429, 500, 502, 503, 504) and k + 1 < tries and not _quick(): _nap(20 * (k + 1), opener is None, f"{name} again (Groq answered {e.code})"); continue
            raise Unavailable(f"Groq answered {e.code}" + (": " + re.sub(r"\s+", " ", detail) if detail else ""))
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            if k + 1 < tries and not _quick(): _nap(3, opener is None, f"{name} again (Groq could not be reached)"); continue
            raise Unavailable("Groq could not be reached: " + str(e)[:200])
        text = ((d.get("choices") or [{}])[0].get("message") or {}).get("content") or ""; u = d.get("usage") or {}
        used = int(u.get("total_tokens") or (int(u.get("prompt_tokens") or est - max_tokens) + int(u.get("completion_tokens") or rough_tokens(text))))
        groq_count(name, used)
        if paid: pay_count(name, int(u.get("prompt_tokens") or max(0, est - max_tokens)), int(u.get("completion_tokens") or rough_tokens(text)), FOR == "visitor")
        with LOCK: kept[1] = used                                           # what the call really took stands in the minute's count, not the estimate
        return clean(text)
    raise Unavailable("Groq gave no answer")


EFFORT = {}   # {"openai/gpt-oss-120b": "high"}: how hard one of Groq's reasoning models is asked to think, where a run sets it (an exam, a trial); otherwise as chat_groq says
LAST = {}   # about the last answer: why it ended, the service's token counts, how long the model reasoned before it wrote (for the trials; never an answer's words)


def chat(model, messages, max_tokens=700, opener=None, tries=3, extra=None):
    """The model's answer to messages ([{"role", "content"}]). Raises Budget before a call that today's allowance cannot
    hold, Unavailable when there is no key or the service refuses. extra: more fields for the request (a trial's)."""
    if model.startswith("groq:"): return chat_groq(model, messages, max_tokens, opener, tries)
    if service_of(model)[0]: return chat_service(model, messages, max_tokens, opener, tries)
    token, account = (os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip(), (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or "").strip()   # a secret pasted with a line break after it is the same secret
    if not token or not account: raise Unavailable("no key (the repository's two secrets are not set)")
    if not re.fullmatch(r"[0-9a-fA-F]{32}", account) and account != "ACC": raise Unavailable("the account number in the secret CLOUDFLARE_ACCOUNT_ID is not a Cloudflare account ID (32 letters a-f and digits)")
    pi, po = PRICE.get(model, DEAR); est_in = sum(tokens_of(m) for m in messages)
    if est_in * pi / 1e6 + max_tokens * po / 1e6 > left(): raise Budget(f"today's free allowance cannot hold this call ({ledger()['neurons']:.0f} of {OUR_LIMIT} neurons used)")
    body = json.dumps(dict({"model": model, "messages": messages, "max_tokens": max_tokens, "temperature": 0}, **(extra or {}))).encode("utf-8")
    opener = opener or urllib.request.urlopen; real = opener is urllib.request.urlopen
    for k in range(tries):
        if real: _in_time(0, model.split("/")[-1])
        req = urllib.request.Request(API.format(account=account), data=body, method="POST", headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
        try:
            with opener(req, timeout=_capped(min(180, _quick() or 180))) as r: d = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            detail = ""
            try: detail = e.read().decode("utf-8", "replace")[:300]
            except Exception: pass
            if e.code == 429 and re.search(r"allocation|quota|neurons|daily", detail, re.I): raise Budget("Cloudflare says today's free allowance is used up")
            if e.code in (429, 500, 502, 503, 504) and k + 1 < tries and not _quick(): _nap(4 * (k + 1), real, f"{model.split('/')[-1]} again (the service answered {e.code})"); continue
            raise Unavailable(f"the model service answered {e.code}" + (": " + re.sub(r"\s+", " ", detail) if detail else ""))
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            if k + 1 < tries and not _quick(): _nap(3, real, f"{model.split('/')[-1]} again (the service could not be reached)"); continue
            raise Unavailable("the model service could not be reached: " + str(e)[:200])
        ch = (d.get("choices") or [{}])[0].get("message") or {}
        text = ch.get("content") or ""
        if isinstance(text, list): text = "".join(p.get("text", "") for p in text if isinstance(p, dict))
        u = d.get("usage") or {}
        spend(model, int(u.get("prompt_tokens") or est_in), int(u.get("completion_tokens") or rough_tokens(text)))
        LAST.clear(); LAST.update({"finish": (d.get("choices") or [{}])[0].get("finish_reason"), "in": u.get("prompt_tokens"), "out": u.get("completion_tokens"),
                                   "reasoned": len(str(ch.get("reasoning_content") or ch.get("reasoning") or "")), "wrote": len(text or "")})
        return clean(text)
    raise Unavailable("the model service gave no answer")


def as_json(text):
    """The JSON object in a model's words, or None. Takes the outermost braces; mends a trailing comma."""
    if not text: return None
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b <= a: return None
    raw = text[a:b + 1]
    for cand in (raw, re.sub(r",\s*([}\]])", r"\1", raw)):
        try:
            v = json.loads(cand)
            return v if isinstance(v, dict) else None
        except ValueError: continue
    return None


def pay_selftest():
    """(21 November 2026) Groq's paid plan: a person's question spends from the month's pot at any hour; the list only within today's share above the visitors' floor;
    a busy day for visitors slows the list at once; the last day spends what is left; the month's pot is never passed; off unless switched on."""
    import tempfile
    global PAY, LEDGER, today
    keep_pay, keep_led, keep_today = PAY, LEDGER, today
    tmp = pathlib.Path(tempfile.mkdtemp()); PAY = tmp / "pay.json"; LEDGER = tmp / "usage.json"
    try:
        assert not groq_paid(), "no file: not paid"
        json.dump({"groq": {"paid": True, "usd_a_month": 10, "margin": 1.5, "visitors_least_a_day": 0.2, "prices": {"m": [1.0, 2.0]}}}, open(PAY, "w"))
        assert groq_paid()
        today = lambda: "2026-11-01"                                          # the first day of a month of 30 days
        assert pay_share(0.01, False)[0], "the list may spend on the first day"
        # (1 December 2026) kept for people's questions: an average day of theirs (at least 0.2) x 1.5 = 0.30 of today's share (10/30 = 0.333): the list may spend 0.033
        ok, why = pay_share(0.04, False); assert not ok and "share" in why, why
        assert pay_share(0.03, False)[0], "0.033 a day is the list's share"
        assert pay_share(0.04, True)[0], "a person's question is not kept to the list's share"
        pay_count("m", 30000, 0, False); assert not pay_share(0.01, False)[0], "the day's share spent: the list waits"
        assert pay_share(0.3, True)[0] and not pay_share(0.5, True)[0], "a person still may, within today's share of what is left ($10 over 30 days: $0.33 a day, $0.03 of it spent)"
        today = lambda: "2026-11-02"; assert pay_share(0.01, False)[0], "a new day: a new share"
        L = ledger(); L["openrouter_pay"] = {"month": "2026-11", "usd": 0.41, "days": {"2026-11-01": {"visitors": 0.0, "list": 0.41}}}; L["openrouter_credit"] = {"t": 1, "left": 9.5}; L["day"] = "2026-11-01"; json.dump(L, open(LEDGER, "w"))
        L2 = ledger(); assert L2["day"] == "2026-11-02" and abs(L2["openrouter_pay"]["usd"] - 0.41) < 1e-9 and L2["openrouter_credit"]["left"] == 9.5, "a new day keeps every paid service's month and its credit (27 November 2026)"
        L2.pop("openrouter_pay"); L2.pop("openrouter_credit"); json.dump(L2, open(LEDGER, "w"))
        pay_count("m", 1000000, 0, True); assert abs(_pay_ledger(ledger())["days"]["2026-11-02"]["visitors"] - 1.0) < 1e-9
        assert not pay_share(0.01, False)[0], "a busy day for visitors (1.00) raises the floor past the pot: the list stops at once"
        today = lambda: "2026-11-09"; assert pay_share(0.1, False)[0], "a week later: the busy day is one of seven in the average, and the list is not left with nothing (until 1 December 2026 the busiest day counted for every day left)"
        today = lambda: "2026-11-30"                                          # the last day; the busy day is more than a week ago
        assert pay_share(0.35, False)[0] and not pay_share(0.4, False)[0], "the last day: what is above one day's floor (0.30) of today's share (0.67) may be spent"
        L = ledger(); g = _pay_ledger(L); g["usd"] = 9.99; L["groq_pay"] = g; json.dump(L, open(LEDGER, "w"))
        assert not pay_share(0.02, True)[0] and pay_share(0.005, True)[0], "the month's pot is never passed, not even for a person"
        today = lambda: "2026-12-01"; assert pay_share(0.02, True)[0] and _pay_ledger(ledger())["usd"] == 0.0, "a new month: a new pot"
        L = ledger(); g = _pay_ledger(L); g["days"] = {"2026-12-01": {"visitors": 0.3, "list": 0.0, "exam": 0.02}}; g["usd"] = 0.32; L["groq_pay"] = g; json.dump(L, open(LEDGER, "w"))
        assert not pay_share(0.01, True)[0], "a busy day for people's questions stops at today's share ($10 over 31 days: $0.32), an exam's spending counted with it"
        today = lambda: "2026-12-02"; assert pay_share(0.3, True)[0], "the next day: what was not spent is spread over the days left ($9.68 over 30 days)"
        today = lambda: "2026-12-30"; L = ledger(); g = _pay_ledger(L); g["days"] = {}; g["usd"] = 1.0; L["groq_pay"] = g; json.dump(L, open(LEDGER, "w"))
        assert pay_share(0.6, True)[0] and not pay_share(0.7, True)[0], "a quiet month's last days: $9 left over 2 days, but never more than twice an even day ($0.65)"
        json.dump({"groq": {"paid": False}}, open(PAY, "w")); assert not groq_paid()
    finally:
        PAY, LEDGER, today = keep_pay, keep_led, keep_today


def or_selftest():
    """(26 November 2026) OpenRouter's paid backup: off unless switched on; never a model without a price ceiling; the lane's teams only once "lane" is on (exams
    and trials before); the ceiling and "no data collection" go with every request; the real cost is counted; the month's pot and the day's share hold; a refusal
    for want of credit ends the budget; the free models' day is 45 calls, 900 once credit was bought, and paid calls do not count against it."""
    import tempfile
    global PAY, LEDGER, today, TRYING, FOR
    keep = (PAY, LEDGER, today, TRYING, FOR); had = os.environ.get("OPENROUTER_API_KEY")
    tmp = pathlib.Path(tempfile.mkdtemp()); PAY = tmp / "pay.json"; LEDGER = tmp / "usage.json"; os.environ["OPENROUTER_API_KEY"] = "O"
    M = "openrouter:openai/gpt-oss-120b"
    def setp(**kw):
        base = {"paid": False, "lane": False, "usd_a_month": 9.5, "margin": 1.5, "visitors_least_a_day": 0.1, "credits_bought": False, "free_calls_a_day": 900,
                "provider": {"data_collection": "deny", "sort": "throughput"}, "models": {"openai/gpt-oss-120b": {"max": [0.1, 0.5], "reasoning": "medium"}}}
        base.update(kw); json.dump({"groq": {"paid": False}, "openrouter": base}, open(PAY, "w"))
    sent = []
    def op(req, timeout=0, cost=0.0012, code=200):
        sent.append(json.loads(req.data.decode("utf-8")))
        if code != 200: raise urllib.error.HTTPError(req.full_url, code, "x", {}, __import__("io").BytesIO(b'{"error": {"message": "Insufficient credits"}}'))
        class R:
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def read(s): return json.dumps({"provider": "Crusoe", "choices": [{"message": {"content": "{\"ok\": true}"}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 1000, "completion_tokens": 100, "cost": cost}}).encode()
        return R()
    try:
        today = lambda: "2026-12-01"
        setp(); assert never_paid(M) and not has(M), "off: never asked"
        setp(paid=True, models={}); assert "ceiling" in never_paid(M), "no ceiling: never asked"
        setp(paid=True); assert not never_paid(M) and not has(M), "paid on, lane off: not for the teams"
        TRYING = True; assert has(M), "an exam may ask it"; TRYING = False
        setp(paid=True, lane=True); assert has(M)
        FOR = "list"; out = chat(M, [{"role": "user", "content": "answer in json"}], 200, op)
        b = sent[-1]; assert b["provider"]["max_price"] == {"prompt": 0.1, "completion": 0.5} and b["provider"]["data_collection"] == "deny" and b["reasoning"] == {"effort": "medium"}, b
        g = _pay_ledger(ledger(), "openrouter"); assert abs(g["usd"] - 0.0012) < 1e-9 and abs(g["days"]["2026-12-01"]["list"] - 0.0012) < 1e-9, g
        assert calls_left("openrouter:x/y:free") == SERVICES["openrouter"]["calls"], "a paid call does not count against the free day"
        setp(paid=True, lane=True, credits_bought=True); assert limits_of("openrouter:x/y:free")["calls"] == 900, "credit bought: 900 free calls a day"
        L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 9.49; L["openrouter_pay"] = g; json.dump(L, open(LEDGER, "w"))
        try: chat(M, [{"role": "user", "content": "x"}], 200, op); raise AssertionError("past the month's pot")
        except Budget: pass
        assert calls_left(M) == 0 and not calls_fit({M: 1}), "no money left: no team takes it"
        L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 0.0; g["days"] = {}; L["openrouter_pay"] = g; json.dump(L, open(LEDGER, "w"))
        try: chat(M, [{"role": "user", "content": "x"}], 200, lambda req, timeout=0: op(req, timeout, code=402)); raise AssertionError("402 must end the budget")
        except Budget: pass
        today = lambda: "2026-12-30"; L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 0.30; g["days"] = {"2026-12-30": {"visitors": 0.0, "list": 0.30}}; L["openrouter_pay"] = g; json.dump(L, open(LEDGER, "w"))
        setp(paid=True, lane=True); assert pay_share(0.01, svc="openrouter")[0], "the month's last days: what is left may go"
        setp(paid=True, lane=True, even=True); assert not pay_share(0.01, svc="openrouter")[0] and pay_share(0.001, svc="openrouter")[0], "even: never more than the month's pot over its days, a day"
        assert pay_share(0.01, True, svc="openrouter")[0], "a person's question is not held to the day's share"
        today = lambda: "2026-12-20"; L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 1.0; g["days"] = {"2026-12-20": {"visitors": 0.0, "list": 0.0}}; L["openrouter_pay"] = g
        L["openrouter_credit"] = {"t": time.time(), "left": 3.0, "read": True}; json.dump(L, open(LEDGER, "w"))
        setp(paid=True, lane=True, even=True); assert pay_share(0.3, svc="openrouter")[0], "without following the credit: the even share ($0.31) holds"
        setp(paid=True, lane=True, even=True, follow_credit=True); assert not pay_share(0.3, svc="openrouter")[0] and pay_share(0.05, svc="openrouter")[0], "the $3 left, less what is kept for visitors, is spread over the 12 days left"
        assert not pay_share(3.5, True, svc="openrouter")[0] and not pay_share(0.3, True, svc="openrouter")[0] and pay_share(0.2, True, svc="openrouter")[0], "a person's question: never more than today's share of what the account holds ($3 over the 12 days left: $0.25 a day)"
        L = ledger(); L.pop("openrouter_credit", None); json.dump(L, open(LEDGER, "w"))
        today = lambda: "2026-12-01"; L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 0.0; g["days"] = {}; L["openrouter_pay"] = g; json.dump(L, open(LEDGER, "w"))
        FOR = "exam"; chat(M, [{"role": "user", "content": "x"}], 200, op); assert "exam" in _pay_ledger(ledger(), "openrouter")["days"]["2026-12-01"], "an exam's spending is its own"
        setp(paid=True, lane=True, exam_usd_a_month=0.5); L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 0.45; g["days"] = {"2026-12-01": {"visitors": 0.0, "list": 0.0, "exam": 0.45}}; L["openrouter_pay"] = g; json.dump(L, open(LEDGER, "w"))
        FOR = "exam"; assert pay_share(0.04, svc="openrouter")[0] and not pay_share(0.1, svc="openrouter")[0], "tests have a pot of their own ($0.50 a month)"
        FOR = "visitor"; assert pay_share(0.25, True, svc="openrouter")[0], "and it takes nothing of what people's questions may spend today ($9.00 over 31 days)"
        setp(paid=True, lane=True, exam_usd_a_month=0.5, exam_usd_by_month={"2026-12": 1.5}); FOR = "exam"; assert pay_share(0.5, svc="openrouter")[0], "one month's trials may have a pot of their own"
        # (1 December 2026) the website's own key: its $3 for the month, less what it spent, is kept out of the credit this lane plans on
        global SITE_COUNTS
        was_counts = SITE_COUNTS; SITE_COUNTS = pathlib.Path(tempfile.mkdtemp()) / "counts.json"
        try:
            L = ledger(); g = _pay_ledger(L, "openrouter"); g["usd"] = 0.0; g["days"] = {"2026-12-01": {"visitors": 0.0, "list": 0.0}}; L["openrouter_pay"] = g; L["openrouter_credit"] = {"t": time.time(), "left": 3.4, "read": True}; json.dump(L, open(LEDGER, "w"))
            setp(paid=True, lane=True, follow_credit=True, site_usd_a_month=3.0); FOR = "visitor"
            assert not pay_share(0.5, True, svc="openrouter")[0] and pay_share(0.01, True, svc="openrouter")[0], "credit $3.40, of which the website's $3 is kept: $0.40 is this lane's, over the month"
            json.dump({"days": {"2026-12-01": {"usd": 2.5}, "2026-11-30": {"usd": 9.0}}}, open(SITE_COUNTS, "w"))
            assert abs(site_left(pay("openrouter")) - 0.5) < 1e-9, "what the website spent this month is taken off its share; last month's is not"
            assert pay_share(0.05, True, svc="openrouter")[0], "with the website's share mostly spent, more of the credit is this lane's"
            setp(paid=True, lane=True, follow_credit=True); assert site_left(pay("openrouter")) == 0.0, "no share named: nothing kept"
        finally:
            SITE_COUNTS = was_counts; L = ledger(); L.pop("openrouter_credit", None); json.dump(L, open(LEDGER, "w"))
        setp(paid=False, lane=True); assert never_paid(M) and not has(M), "the switch back off stops it at once"
    finally:
        PAY, LEDGER, today, TRYING, FOR = keep
        if had is None: os.environ.pop("OPENROUTER_API_KEY", None)
        else: os.environ["OPENROUTER_API_KEY"] = had


def selftest():
    import tempfile
    global LEDGER
    keep = LEDGER; LEDGER = pathlib.Path(tempfile.mkdtemp()) / "usage.json"
    os.environ["CLOUDFLARE_API_TOKEN"] = "T\n"; os.environ["CLOUDFLARE_ACCOUNT_ID"] = "ACC\n\n"; seen = []   # pasted with line breaks after them, as it happened
    class Resp:
        def __init__(self, d): self.d = d
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return json.dumps(self.d).encode()
    def opener(req, timeout=0):
        seen.append(req); b = json.loads(req.data.decode())
        assert req.full_url.endswith("/accounts/ACC/ai/v1/chat/completions") and req.get_header("Authorization") == "Bearer T" and b["temperature"] == 0
        return Resp({"choices": [{"message": {"content": "<think>hm</think>{\"ok\": true,}"}}], "usage": {"prompt_tokens": 1000, "completion_tokens": 100}})
    out = chat("@cf/qwen/qwen3-30b-a3b-fp8", [{"role": "user", "content": "x" * 400}], 200, opener)
    assert out == '{"ok": true,}' and as_json(out) == {"ok": True}, out
    d = ledger(); assert d["calls"] == 1 and abs(d["neurons"] - (1000 * 4625 + 100 * 30475) / 1e6) < 0.01, d
    spend("@cf/qwen/qwen3-30b-a3b-fp8", 0, 0); spend("unknown/model", 60000, 0)        # an unlisted model is counted dear: 7,800 neurons
    try: chat("@cf/meta/llama-3.3-70b-instruct-fp8-fast", [{"role": "user", "content": "y" * 4000}], 8000, opener); raise AssertionError("no Budget")
    except Budget: pass
    assert len(seen) == 1                                                             # the call that would pass the limit was never sent
    del os.environ["CLOUDFLARE_API_TOKEN"]
    try: chat("m", [{"role": "user", "content": "x"}], 10, opener); raise AssertionError("no Unavailable")
    except Unavailable: pass
    assert as_json("no json here") is None and as_json('before {"a": [1, 2,], "b": "}"} after') == {"a": [1, 2], "b": "}"}
    # the second service: off without its key; with it, the same form, tokens counted for each model, a call the day cannot hold is not sent
    had = os.environ.pop("GROQ_API_KEY", None)                       # (on the machine that has the key, this test must still see what happens without it)
    assert not has("groq:openai/gpt-oss-120b")
    try: chat("groq:openai/gpt-oss-120b", [{"role": "user", "content": "x"}], 10, opener); raise AssertionError("no Unavailable")
    except Unavailable: pass
    os.environ["GROQ_API_KEY"] = "G\n"; sent = []
    def gopener(req, timeout=0):
        b = json.loads(req.data.decode()); sent.append(b)
        assert req.full_url == GROQ and req.get_header("Authorization") == "Bearer G" and b["model"] in ("openai/gpt-oss-120b", "openai/gpt-oss-20b") and b["reasoning_effort"] == ("low" if b["model"].endswith("-20b") else EFFORT.get(b["model"], "medium"))
        return Resp({"choices": [{"message": {"content": "{\"ok\": 1}"}}], "usage": {"total_tokens": 1200}})
    assert has("groq:openai/gpt-oss-120b") and chat("groq:openai/gpt-oss-120b", [{"role": "user", "content": "x" * 400}], 200, gopener) == '{"ok": 1}'
    assert ledger()["groq"]["openai/gpt-oss-120b"] == {"calls": 1, "tokens": 1200} and 180000 - 1200 <= groq_left("openai/gpt-oss-120b") <= 180000 - 1195
    # Groq's day drains: half a day later half a day's allowance has come back, and midnight changes nothing
    later = time.time() + 43200
    assert groq_left("openai/gpt-oss-120b", now=later) == 180000 and groq_level("openai/gpt-oss-120b", now=later) == (0.0, 0.0)
    L = ledger(); L["groq_rolling"]["openai/gpt-oss-120b"] = {"at": round(time.time()), "tokens": 150000, "calls": 100}; L["day"] = "2001-01-01"; json.dump(L, open(LEDGER, "w"))
    assert "groq" not in ledger() and 29990 <= groq_left("openai/gpt-oss-120b") <= 30010 and 129000 <= groq_left("openai/gpt-oss-120b", now=later) <= 131000
    L = ledger(); L["groq_rolling"]["openai/gpt-oss-120b"]["tokens"] = 179900; json.dump(L, open(LEDGER, "w"))
    for m, err in (("groq:openai/gpt-oss-120b", Budget), ("groq:some/other-model", Unavailable)):
        try: chat(m, [{"role": "user", "content": "x" * 400}], 200, gopener); raise AssertionError("no " + err.__name__)
        except err: pass
    try: chat("groq:qwen/qwen3.8-27b", [{"role": "user", "content": "x" * 40000}], 200, gopener); raise AssertionError("a call larger than a minute allows was sent")
    except Unavailable: pass
    assert len(sent) == 1
    # the smaller model reads with little effort, the larger with medium unless a run says otherwise; Groq's own "used up for the day" is believed
    chat("groq:openai/gpt-oss-20b", [{"role": "user", "content": "x"}], 50, gopener); EFFORT["openai/gpt-oss-120b"] = "high"
    L = ledger(); L["groq_rolling"]["openai/gpt-oss-120b"]["tokens"] = 1000; json.dump(L, open(LEDGER, "w"))
    chat("groq:openai/gpt-oss-120b", [{"role": "user", "content": "x"}], 50, gopener); assert sent[-1]["reasoning_effort"] == "high" and sent[-2]["reasoning_effort"] == "low"; EFFORT.clear()
    def full(req, timeout=0): raise urllib.error.HTTPError(GROQ, 429, "Too Many Requests", {}, io.BytesIO(b'{"error": {"message": "Rate limit reached on tokens per day (TPD): Limit 200000, Used 199000. Please try again in 8m"}}'))
    try: chat("groq:openai/gpt-oss-120b", [{"role": "user", "content": "x"}], 50, full); raise AssertionError("no Budget")
    except Budget: pass
    assert groq_left("openai/gpt-oss-120b") == 0 and groq_left("openai/gpt-oss-120b", now=time.time() + 6 * 3600) > 29000
    del os.environ["GROQ_API_KEY"]
    # ---- more services: each is off without its key; a call is counted; the common form and Claude's own form; a paid model is never asked without its price and its limit
    global PRICES
    assert not has("mistral:mistral-large-latest") and service_of("mistral:mistral-large-latest") == ("mistral", "mistral-large-latest") and service_of("@cf/openai/gpt-oss-120b") == (None, "@cf/openai/gpt-oss-120b") and service_of("groq:x/y")[0] is None
    try: chat("mistral:mistral-large-latest", [{"role": "user", "content": "x"}], 50, lambda *a, **k: (_ for _ in ()).throw(AssertionError("called without a key"))); raise AssertionError("no Unavailable")
    except Unavailable: pass
    os.environ["MISTRAL_API_KEY"] = "M\n"; os.environ["OPENROUTER_API_KEY"] = "O"; os.environ["ANTHROPIC_API_KEY"] = "A"; seen = []
    def sopener(req, timeout=0):
        b = json.loads(req.data.decode("utf-8")); seen.append((req.full_url, dict(req.header_items()), b))
        if "anthropic" in req.full_url: return Resp({"content": [{"type": "thinking", "thinking": "hm"}, {"type": "text", "text": '{"ok": true}'}], "usage": {"input_tokens": 1000, "output_tokens": 200}, "stop_reason": "end_turn"})
        return Resp({"choices": [{"message": {"content": '{"ok": true}'}, "finish_reason": "stop"}], "usage": {"prompt_tokens": 900, "completion_tokens": 100}})
    assert has("mistral:mistral-large-latest") and as_json(chat("mistral:mistral-large-latest", [{"role": "system", "content": "JSON only"}, {"role": "user", "content": "x"}], 50, sopener)) == {"ok": True}
    u, h, b = seen[-1]; assert u == SERVICES["mistral"]["url"] and h["Authorization"] == "Bearer M" and b["model"] == "mistral-large-latest" and b["response_format"] == {"type": "json_object"} and b["messages"][0]["role"] == "system"
    assert svc_used("mistral")["calls"] == 1 and svc_used("mistral")["in"] == 900 and calls_left("mistral") == SERVICES["mistral"]["calls"] - 1 and svc_used("mistral")["usd"] == 0
    chat("openrouter:nvidia/some-model:free", [{"role": "user", "content": "answer in json"}], 50, sopener)
    u, h, b = seen[-1]; assert u == SERVICES["openrouter"]["url"] and b["model"] == "nvidia/some-model:free" and "response_format" not in b and h.get("X-title") == "Pharmakon"
    L = ledger(); L["svc"]["openrouter"]["calls"] = limits_of("openrouter:nvidia/some-model:free")["calls"]; json.dump(L, open(LEDGER, "w"))   # (26 November 2026) the free day as pay.json makes it: 45 calls, 900 once credit was bought
    try: chat("openrouter:nvidia/some-model:free", [{"role": "user", "content": "x"}], 50, sopener); raise AssertionError("a call beyond the day's calls")
    except Budget: pass
    PRICES = pathlib.Path(tempfile.mkdtemp()) / "prices.json"
    try: chat("claude:claude-haiku-5-5", [{"role": "user", "content": "x"}], 50, sopener); raise AssertionError("a paid model asked without its price")
    except Unavailable as e: assert "price" in str(e)
    json.dump({"usd_a_day": 0.5, "usd_a_month": 20, "models": {"claude:claude-haiku-5-5": [0.10, 0.50], "claude:claude-sonnet-5-5": [2, 10]}}, open(PRICES, "w"))
    n = len(seen); assert as_json(chat("claude:claude-haiku-5-5", [{"role": "system", "content": "JSON only"}, {"role": "user", "content": "x"}], 50, sopener)) == {"ok": True}
    u, h, b = seen[-1]; assert u == SERVICES["claude"]["url"] and h["X-api-key"] == "A" and h["Anthropic-version"] == "2023-06-01" and b["system"] == "JSON only" and [m["role"] for m in b["messages"]] == ["user"] and b["max_tokens"] == 50
    assert abs(svc_used("claude")["usd"] - (1000 * 0.10 + 200 * 0.50) / 1e6) < 1e-9 and abs(usd_left("claude") - (0.5 - 0.0002)) < 1e-6 and LAST["reasoned"] == 2
    L = ledger(); L["svc"]["claude"]["usd"] = 0.4999; json.dump(L, open(LEDGER, "w"))
    try: chat("claude:claude-sonnet-5-5", [{"role": "user", "content": "x" * 4000}], 900, sopener); raise AssertionError("a call beyond the day's spending limit")
    except Budget as e: assert "spending limit" in str(e)
    assert len(seen) == n + 1
    def quota(req, timeout=0): raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {}, io.BytesIO(b'{"error": {"message": "You exceeded your current quota: free tier requests per day"}}'))
    try: chat("mistral:mistral-large-latest", [{"role": "user", "content": "x"}], 50, quota); raise AssertionError("no Budget")
    except Budget: pass
    names, why = models_of("mistral", lambda req, timeout=0: Resp({"data": [{"id": "mistral-large-latest"}, {"id": "mistral-small-latest"}]})); assert names == ["mistral-large-latest", "mistral-small-latest"] and why == ""
    assert clean("<thought>* TASK: add a word</thought>{\"a\": 1}") == '{"a": 1}' and clean("<thought>still thinking when the room ran out") == "" and clean("<think>x</think> ok") == "ok"
    # a new day by UTC does not wipe what another clock counts: Google's day is still running at 00:06 UTC
    L = ledger(); L["day"] = "2000-01-01"; L.setdefault("svc", {})["gemini"] = {"day": day_of("gemini"), "calls": 7, "usd": 0.0, "models": {"gemini-4-hydrogen": 7}, "in": 0, "out": 0}; json.dump(L, open(LEDGER, "w"))
    assert ledger()["neurons"] == 0 and svc_used("gemini")["models"] == {"gemini-4-hydrogen": 7}
    L = ledger(); L["svc"].pop("gemini"); json.dump(L, open(LEDGER, "w"))
    # ---- at OpenRouter a model that is not marked free is never asked unless paying there is switched on AND pay.json names its price ceiling (26 November 2026;
    # or_selftest checks the paid backup itself): a model with no ceiling is refused before anything is sent, whatever the switch says
    n = len(seen)
    try: chat("openrouter:openai/some-paid-model", [{"role": "user", "content": "x"}], 50, sopener); raise AssertionError("a model that costs money was asked at OpenRouter")
    except Unavailable as e: assert "never asked" in str(e) and len(seen) == n
    assert never_paid("openrouter:x/y") and not never_paid("openrouter:x/y:free") and not never_paid("gemini:gemma-4-31b-it") and not has("openrouter:x/y") and has("openrouter:x/y:free")
    assert not calls_fit({"openrouter:a/b:free": 1}) and calls_fit({"mistral:mistral-medium-latest": 100, "mistral:mistral-small-latest": 100}) and not calls_fit({"mistral:mistral-medium-latest": 1000, "mistral:mistral-small-latest": 600})   # (OpenRouter's day was used up above; a service that counts all its models together: their sum)
    assert calls_left("mistral:mistral-large-latest") == 0 and not calls_fit({"mistral:mistral-large-latest": 1})          # (the service itself said this model's day was used up, just above: believed)
    # ---- each model of a service has its own free allowance, read from a file: its calls a day (we stop at nine tenths), its calls a minute
    global FREE
    keep_free = FREE; FREE = pathlib.Path(tempfile.mkdtemp()) / "free-limits.json"
    json.dump({"gemini": {"models": [{"match": "^gemma-4-", "rpm": 30, "rpd": 14400}, {"match": "flash-lite", "rpm": 15, "rpd": 500, "tpm": 250000}], "else": {"rpm": 5, "rpd": 20}}}, open(FREE, "w"))
    os.environ["GEMINI_API_KEY"] = "G"
    assert limits_of("gemini:gemma-4-31b-it") == {"gap": 2.2, "calls": 12960, "tpm": None} and limits_of("gemini:gemini-3.5-flash-lite")["calls"] == 450 and limits_of("gemini:gemini-4-hydrogen") == {"gap": 13.2, "calls": 18, "tpm": None}
    assert limits_of("mistral:mistral-large-latest") == {"gap": SERVICES["mistral"]["gap"], "calls": SERVICES["mistral"]["calls"], "tpm": None}          # a service the file says nothing of keeps its own cautious numbers
    chat("gemini:gemini-4-hydrogen", [{"role": "user", "content": "x"}], 50, sopener)
    assert calls_left("gemini:gemini-4-hydrogen") == 17 and calls_left("gemini:gemma-4-31b-it") == 12960 and seen[-1][2]["model"] == "gemini-4-hydrogen"
    assert calls_fit({"gemini:gemma-4-31b-it": 9000, "gemini:gemma-4-26b-it": 9000, "gemini:gemini-4-hydrogen": 17}) and not calls_fit({"gemini:gemini-4-hydrogen": 18})          # each of Google's models has its own day
    L = ledger(); L["svc"]["gemini"]["models"]["gemini-4-hydrogen"] = 18; json.dump(L, open(LEDGER, "w"))
    try: chat("gemini:gemini-4-hydrogen", [{"role": "user", "content": "x"}], 50, sopener); raise AssertionError("a call beyond one model's day")
    except Budget: pass
    chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, sopener)                                    # another model of the same service has its own day
    # Google's own refusals: "a minute" is waited out and asked again; "a day" ends that model's day by our count too
    state = {"n": 0}
    def minute_then_ok(req, timeout=0):
        state["n"] += 1
        if state["n"] == 1: raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {}, io.BytesIO(b'{"error": {"code": 429, "message": "You exceeded your current quota", "status": "RESOURCE_EXHAUSTED", "details": [{"quotaId": "GenerateRequestsPerMinutePerProjectPerModel-FreeTier"}, {"retryDelay": "34s"}]}}'))
        return sopener(req)
    assert as_json(chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, minute_then_ok)) == {"ok": True} and state["n"] == 2
    state["n"] = 0; seen = []
    def hangs(req, timeout=0): state["n"] += 1; seen.append(timeout); raise TimeoutError("The read operation timed out")
    with quick(25):                                                          # (a reader that does not answer: one call, its own short limit, then another model)
        try: chat("gemini:gemini-3.1-flash-lite", [{"role": "user", "content": "x"}], 50, hangs); raise AssertionError("no Unavailable")
        except Unavailable: pass
    assert state["n"] == 1 and seen[0] <= 25 and _quick() is None, (state, seen)
    state["n"] = 0
    with quick(25): assert as_json(chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, sopener)) == {"ok": True}
    def day(req, timeout=0): raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {}, io.BytesIO(b'{"error": {"code": 429, "status": "RESOURCE_EXHAUSTED", "details": [{"quotaId": "GenerateRequestsPerDayPerProjectPerModel-FreeTier"}]}}'))
    try: chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, day); raise AssertionError("no Budget")
    except Budget: pass
    assert calls_left("gemini:gemma-4-31b-it") == 0 and calls_left("gemini:gemini-3.5-flash-lite") == 450
    # Google's day begins at midnight Pacific time: at 03:00 UTC it is still yesterday there; a model in high demand is waited for, four times, before the usual tries
    assert day_of("gemini", datetime.datetime(2026, 11, 17, 3, 0, tzinfo=datetime.timezone.utc)) == "2026-11-16" and day_of("gemini", datetime.datetime(2026, 11, 17, 9, 0, tzinfo=datetime.timezone.utc)) == "2026-11-17" and day_of("mistral", datetime.datetime(2026, 11, 17, 3, 0, tzinfo=datetime.timezone.utc)) == "2026-11-17"
    # a call that timed out was sent: it is counted; a model with few calls a day is not asked again at once, another is, and each is given its time
    L = ledger(); L["svc"]["gemini"]["models"] = {}; json.dump(L, open(LEDGER, "w")); slow = {"n": 0, "t": []}
    def too_slow(req, timeout=0): slow["n"] += 1; slow["t"].append(timeout); raise TimeoutError("The read operation timed out")
    try: chat("gemini:gemini-4-hydrogen", [{"role": "user", "content": "x"}], 50, too_slow); raise AssertionError("no Unavailable")
    except Unavailable as e: assert "timed out" in str(e)
    assert slow == {"n": 1, "t": [170]} and svc_used("gemini")["models"] == {"gemini-4-hydrogen": 1} and calls_left("gemini:gemini-4-hydrogen") == 17, (slow, svc_used("gemini")["models"])
    try: chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, too_slow); raise AssertionError("no Unavailable")
    except Unavailable: pass
    assert slow["n"] == 4 and slow["t"][1:] == [80, 80, 80] and svc_used("gemini")["models"]["gemma-4-31b-it"] == 3, slow
    L = ledger(); L["svc"]["gemini"]["models"] = {}; json.dump(L, open(LEDGER, "w")); hits = {"n": 0}
    def crowded(req, timeout=0):
        hits["n"] += 1
        if hits["n"] <= 5: raise urllib.error.HTTPError(req.full_url, 503, "Service Unavailable", {}, io.BytesIO(b'{"error": {"code": 503, "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.", "status": "UNAVAILABLE"}}'))
        return sopener(req)
    assert as_json(chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 50, crowded)) == {"ok": True} and hits["n"] == 6
    # a model whose free allowance was not read is not asked; a model that takes no system text or no JSON mode is asked once more without, and not asked that way again
    json.dump({"gemini": {"models": [{"match": "^gemma-4-", "rpm": 30, "rpd": 14400}], "else": {"rpm": 1, "rpd": 0}}}, open(FREE, "w"))
    try: chat("gemini:gemini-2.5-pro", [{"role": "user", "content": "x"}], 50, sopener); raise AssertionError("a model with no allowance written was asked")
    except Unavailable as e: assert "free-limits.json" in str(e)
    L = ledger(); L["svc"]["gemini"]["models"] = {}; json.dump(L, open(LEDGER, "w")); bodies = []
    def picky(req, timeout=0):
        b = json.loads(req.data.decode("utf-8")); bodies.append(b)
        if any(m["role"] == "system" for m in b["messages"]): raise urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, io.BytesIO(b'{"error": {"code": 400, "message": "Developer instruction is not enabled for models/gemma-4-26b-a4b-it"}}'))
        if "response_format" in b: raise urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, io.BytesIO(b'{"error": {"code": 400, "message": "JSON mode is not enabled for models/gemma-4-26b-a4b-it"}}'))
        return sopener(req)
    ms = [{"role": "system", "content": "JSON only"}, {"role": "user", "content": "the question"}]
    assert as_json(chat("gemini:gemma-4-26b-a4b-it", ms, 50, picky)) == {"ok": True} and len(bodies) == 3 and bodies[-1]["messages"] == [{"role": "user", "content": "JSON only\n\nthe question"}] and "response_format" not in bodies[-1]
    chat("gemini:gemma-4-26b-a4b-it", ms, 50, picky); assert len(bodies) == 4 and ms[0]["role"] == "system"          # the second call is asked the way that worked, at once; the caller's own messages are untouched
    _quirks.clear()
    # ---- a run's clock (19 November 2026) ----
    # calls of one model asked for at the same moment each get their own: the gap between calls, and the minute's tokens
    global STOP_AT
    _last_call.pop("m1", None); _minute.pop("m1", None)
    w1, e1 = _slot("m1", 4.0, 0, 100); w2, e2 = _slot("m1", 4.0, 0, 100); w3, e3 = _slot("m1", 4.0, 0, 100)
    assert w1 == 0 and 3.9 < w2 <= 4.0 and 7.9 < w3 <= 8.0, (w1, w2, w3)
    _give_back("m1", e3); w4, _ = _slot("m1", 4.0, 0, 100); assert 7.9 < w4 <= 8.0, w4                    # a moment given back is free again
    _last_call.pop("m2", None); _minute.pop("m2", None)
    a1, _ = _slot("m2", 1.0, 10000, 6000); a2, _ = _slot("m2", 1.0, 10000, 6000); a3, _ = _slot("m2", 1.0, 10000, 3000)
    assert a1 == 0 and 60 < a2 <= 61.1 and a2 < a3 <= a2 + 1.1, (a1, a2, a3)                                # 6,000 + 6,000 do not fit one minute of 10,000: the second waits for the first to be a minute old; the third fits beside the second
    assert _slot("m3", 4.0, 10000, 6000, real=False)[0] == 0 and _slot("m3", 4.0, 10000, 6000, real=False)[0] == 0        # a pretend call never waits
    # the clock: past STOP_AT nothing is asked (Late, which the lane takes as "tried again in the next run"); before it, a call's own limit ends with it
    asked = []
    def net(req, timeout=0): asked.append(timeout); return Resp({"choices": [{"message": {"content": "fine"}}], "usage": {"prompt_tokens": 10, "completion_tokens": 2}})
    keep_open = urllib.request.urlopen; urllib.request.urlopen = net; os.environ["GEMINI_API_KEY"] = "K2"; had2 = os.environ.get("GROQ_API_KEY"); os.environ["GROQ_API_KEY"] = "G2"
    had_cf = {k: os.environ.get(k) for k in ("CLOUDFLARE_API_TOKEN", "CLOUDFLARE_ACCOUNT_ID")}; os.environ["CLOUDFLARE_API_TOKEN"] = "T"; os.environ["CLOUDFLARE_ACCOUNT_ID"] = "ACC"
    L = ledger(); L.update(neurons=0.0, groq_rolling={}); L.setdefault("svc", {}).pop("gemini", None); json.dump(L, open(LEDGER, "w"))
    json.dump({"gemini": {"models": [{"match": "^gemma-4-", "rpm": 600, "rpd": 14400}]}}, open(FREE, "w"))
    try:
        for mdl in ("@cf/meta/llama-4-scout-17b-16e-instruct", "gemini:gemma-4-31b-it", "groq:openai/gpt-oss-20b"):
            _last_call.clear(); _minute.clear(); n0 = len(asked)
            STOP_AT = time.time() + 3
            try: chat(mdl, [{"role": "user", "content": "x"}], 50); raise AssertionError("a call was begun with three seconds left: " + mdl)
            except Late as e: assert "the time for this question was over" in str(e) and len(asked) == n0, (mdl, str(e))
            STOP_AT = time.time() + 40
            assert chat(mdl, [{"role": "user", "content": "x"}], 50) == "fine" and len(asked) == n0 + 1 and 5 <= asked[-1] <= 40, (mdl, asked[-1:])
            STOP_AT = None
            assert chat(mdl, [{"role": "user", "content": "x"}], 50) == "fine" and asked[-1] >= 80, (mdl, asked[-1:])          # no clock: the call's own limit
        assert issubclass(Late, Unavailable) and time_left() is None
        # a model that must wait out its minute past the clock is not waited for: Late at once, and the moment it had been given is free again
        _last_call.clear(); _minute.clear(); json.dump({"gemini": {"models": [{"match": "^gemma-4-", "rpm": 600, "rpd": 14400, "tpm": 1000}]}}, open(FREE, "w"))
        chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 600); STOP_AT = time.time() + 30; t0 = time.time()
        try: chat("gemini:gemma-4-31b-it", [{"role": "user", "content": "x"}], 600); raise AssertionError("a call that had to wait a minute was waited for with thirty seconds left")
        except Late as e: assert time.time() - t0 < 2 and "would have waited" in str(e), str(e)
        assert sum(e[1] for e in _minute["gemini:gemma-4-31b-it"]) < 1000
    finally:
        STOP_AT = None; urllib.request.urlopen = keep_open; _last_call.clear(); _minute.clear()
        if had2: os.environ["GROQ_API_KEY"] = had2
        else: del os.environ["GROQ_API_KEY"]
        for k, v in had_cf.items():
            if v is None: os.environ.pop(k, None)
            else: os.environ[k] = v
    FREE = keep_free; del os.environ["GEMINI_API_KEY"]
    for k in ("MISTRAL_API_KEY", "OPENROUTER_API_KEY", "ANTHROPIC_API_KEY"): del os.environ[k]
    if had: os.environ["GROQ_API_KEY"] = had
    pay_selftest()
    or_selftest()
    LEDGER = keep
    print("llm selftest: ok (one call counted in neurons by the service's own token counts; a call the day's allowance cannot hold is not sent; no key, no call; the second service is off without its key and counted by tokens with it; calls made at once each get their own moment; past a run's clock nothing is asked or waited for)")


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    elif "--spend" in sys.argv:   # (18 November 2026) what another program used of the same free day, written into the ledger: [{"model", "in", "out"}] (scripts/auto/instant_trial.mjs)
        try: rows = json.load(open(sys.argv[sys.argv.index("--spend") + 1], encoding="utf-8"))
        except (OSError, ValueError, IndexError): rows = []
        for r in rows if isinstance(rows, list) else []:
            if isinstance(r, dict) and str(r.get("model") or "") in PRICE and (int(r.get("in") or 0) or int(r.get("out") or 0)):
                print(f"llm: {spend(str(r['model']), int(r.get('in') or 0), int(r.get('out') or 0)):.1f} neurons written into the ledger for {r['model']}")
        print(f"llm: today {ledger()['neurons']:.0f} of {OUR_LIMIT} neurons")
    else: print(json.dumps(ledger(), indent=1))
