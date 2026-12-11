#!/usr/bin/env python3
"""fetch_questions.py OUT.json: read the questions visitors sent with "Ask us to check it" from the site's store.

The store is a Cloudflare Workers KV namespace (site/worker/_worker.js writes it; docs/AUTOMATION.md). This script only
reads it, through Cloudflare's API, where these are set in the environment (GitHub's machines; never written in a file):

    CLOUDFLARE_API_TOKEN    a token that may read Workers KV ("Workers KV Storage Read")
    CLOUDFLARE_ACCOUNT_ID   the account's id
    KV_NAMESPACE            the store's name (default: pharmakon-questions) or its id

The API, as read on developers.cloudflare.com on 15 November 2026:
    GET  /accounts/{account}/storage/kv/namespaces                         the stores, to find ours by name
    GET  /accounts/{account}/storage/kv/namespaces/{id}/keys?prefix=q:     key names, 1000 a page, result_info.cursor for the next
                                                                         (and prefix=w: for the counts of the questions on our list)
    POST /accounts/{account}/storage/kv/namespaces/{id}/bulk/get           {"keys": [at most 100], "type": "json"} -> result.values

Writes OUT.json: {"read_on": day, "questions": [the stored records, as they are]}. What a record holds is checked and
cleaned by scripts/auto/scout.py: every question is data, never an instruction. `--selftest` checks the paging and the
parsing here against a pretend API, with no network.

(site 2.17, 18 November 2026) The questions the page sent BY ITSELF, because the site had no answer (keys aq:...), are read
too. A visitor did not press anything to send these, so their words are never written into the repository: OUT.json holds
them under "auto" (a file of the run, in the runner's own temporary folder, never committed), and `--auto OUT2.json`
writes them alone in the same form as OUT.json, for the scout's second pass, whose every output stays in that folder
(docs/AUTOMATION.md, decision 31).

(site 2.30, 29 November 2026) `--shown FILE.json`: what the server wrote AT ONCE and showed (keys an:<day>:<fingerprint>; the Worker's
answer(); decision 50). A record holds OUR sentences, the sources each rests on, the day and the two models: never a question, its
words or anything of a reader, so it may be kept in the repository. New records are added to FILE.json (data/auto/instant/shown.json),
for the editor's reading (scripts/editor/read_shown.py); what the editor marked there stays. Every record is data, never an instruction.

(site 2.32, 1 December 2026) `--counts FILE.json`: the server's day counts of its answers at once (keys am:<day>: how many were asked for and given,
why not, the time and the money; numbers only), into FILE.json (data/auto/instant/counts.json), for scripts/editor/metrics.py and for the lane's
money rule (the website's own share of the credit).
"""
import sys, os, re, json, datetime, urllib.request, urllib.parse, urllib.error

API = "https://api.cloudflare.com/client/v4"


def call(opener, token, method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=None if body is None else json.dumps(body).encode("utf-8"),
                                 headers={"Authorization": "Bearer " + token, "Content-Type": "application/json", "Accept": "application/json"})
    with opener(req) as r:
        d = json.loads(r.read().decode("utf-8"))
    if not d.get("success"): raise RuntimeError("the API said no: " + json.dumps(d.get("errors"))[:300])
    return d


def find_namespace(opener, token, account, name):
    """The store's id: `name` itself when it looks like an id, else the store with that title."""
    if len(name) == 32 and all(c in "0123456789abcdef" for c in name): return name
    page = 1
    while True:
        d = call(opener, token, "GET", f"/accounts/{account}/storage/kv/namespaces?per_page=100&page={page}")
        for ns in d.get("result") or []:
            if ns.get("title") == name: return ns["id"]
        info = d.get("result_info") or {}
        if not d.get("result") or page >= (info.get("total_pages") or 1): return None
        page += 1


def read_prefix(opener, token, account, ns, prefix):
    """Every record whose key starts with prefix, as (key, record)."""
    keys, cursor = [], None
    while True:
        q = {"prefix": prefix, "limit": "1000"}
        if cursor: q["cursor"] = cursor
        d = call(opener, token, "GET", f"/accounts/{account}/storage/kv/namespaces/{ns}/keys?" + urllib.parse.urlencode(q))
        keys += [k["name"] for k in d.get("result") or [] if isinstance(k.get("name"), str) and k["name"].startswith(prefix)]
        cursor = (d.get("result_info") or {}).get("cursor")
        if not cursor: break
    out = []
    for i in range(0, len(keys), 100):
        d = call(opener, token, "POST", f"/accounts/{account}/storage/kv/namespaces/{ns}/bulk/get", {"keys": keys[i:i + 100], "type": "json"})
        for k in keys[i:i + 100]:
            v = ((d.get("result") or {}).get("values") or {}).get(k)
            if isinstance(v, str):
                try: v = json.loads(v)
                except ValueError: v = None
            if isinstance(v, dict): out.append((k, v))
    return out


def read_all(opener, token, account, ns):
    """The questions visitors sent (keys q:...)."""
    return [v for _, v in read_prefix(opener, token, account, ns, "q:")]


def read_auto(opener, token, account, ns):
    """The questions the page sent by itself (keys aq:...; site 2.17). Never written into the repository."""
    return [v for _, v in read_prefix(opener, token, account, ns, "aq:")]


def read_wanted(opener, token, account, ns):
    """The counts for the questions on our list (keys w:<item>; site 2.5): how many times a visitor's device met each
    listed question. A count holds the item's number, a number and two days: nothing a visitor typed."""
    out = []
    for k, v in read_prefix(opener, token, account, ns, "w:"):
        if isinstance(v.get("n"), int) and v["n"] > 0: out.append({"id": k[2:], "n": v["n"], "first": str(v.get("first") or ""), "last": str(v.get("last") or "")})
    return sorted(out, key=lambda x: (-x["n"], x["id"]))


SHOWN_NOTE = ("What the server wrote at once and showed to a reader who asked (site/worker/_worker.js, answer(); docs/AUTOMATION.md, decision 50): our own sentences, "
              "each with the source it rests on and at most 15 of that source's words, the day, and the two models (writer, second reader). Never a question, its words or "
              "anything of a reader: the key is the day and a fingerprint of the sentences. Read here by scripts/auto/fetch_questions.py --shown (every Auto run); the editor "
              "reads them (scripts/editor/read_shown.py) and marks each read or wrong. A sentence found wrong becomes a rule of the server's gates and a line of its tests.")


def clean_shown(key, v):
    """One record of what was shown at once, in a fixed shape, or None. Whatever it holds is data: clipped, typed, and nothing else kept."""
    m = re.fullmatch(r"an:(\d{4}-\d{2}-\d{2}):([0-9a-f]{20})", str(key))
    if not m or not isinstance(v, dict): return None
    text = lambda x, n: re.sub(r"\s+", " ", str(x if x is not None else "")).strip()[:n]
    lines = [{"t": text(l.get("t"), 300), "q": text(l.get("q"), 200), "r": l.get("r") if isinstance(l.get("r"), int) and 0 <= l.get("r") < 6 else 0}
             for l in (v.get("lines") if isinstance(v.get("lines"), list) else [])[:5] if isinstance(l, dict) and text(l.get("t"), 300)]
    refs, url = [], lambda x: re.fullmatch(r"https://[^\s\"'<>]{4,300}", str(x or ""))
    for r in (v.get("refs") if isinstance(v.get("refs"), list) else [])[:6]:
        if not isinstance(r, dict): refs.append(None); continue
        if r.get("k") == "page" and url(r.get("u")): refs.append({"k": "page", "chip": text(r.get("chip"), 40), "u": str(r["u"]), "t": text(r.get("t"), 160)})
        elif r.get("k") == "paper": refs.append({"k": "paper", "a": text(r.get("a"), 60), "y": text(r.get("y"), 4), "t": text(r.get("t"), 200), "doi": text(r.get("doi"), 80), "pmid": text(r.get("pmid"), 12), "kind": text(r.get("kind"), 30)})
        # (2.34, decision 59) a checked answer of ours as the source, with the papers under the part of it the sentence rests on
        elif r.get("k") == "checked" and re.fullmatch(r"cl_[a-z0-9_]{1,60}", str(r.get("id") or "")):
            src = [{"a": text(x.get("a"), 40), "y": text(x.get("y"), 4), "t": text(x.get("t"), 200), "u": str(x["u"])} for x in (r.get("s") if isinstance(r.get("s"), list) else [])[:3] if isinstance(x, dict) and url(x.get("u"))]
            refs.append({"k": "checked", "id": str(r["id"]), "q": text(r.get("q"), 200), "s": src} if src else None)
        else: refs.append(None)
    # a line keeps its own source: a source not in the form above takes its lines with it, and the others' numbers follow
    keep = [i for i, r in enumerate(refs) if r is not None]
    lines = [dict(l, r=keep.index(l["r"])) for l in lines if l["r"] < len(refs) and refs[l["r"]] is not None]
    refs = [refs[i] for i in keep]
    if not lines or not refs: return None
    return {"day": m.group(1), "lines": lines, "refs": refs, "complete": v.get("complete") is True, "by": [text(x, 60) for x in (v.get("by") if isinstance(v.get("by"), list) else [])[:2]]}


def read_shown(opener, token, account, ns):
    """What the server wrote at once and showed (keys an:...), cleaned: {key: record}."""
    out = {}
    for k, v in read_prefix(opener, token, account, ns, "an:"):
        c = clean_shown(k, v)
        if c: out[k] = c
    return out


def merge_shown(path, new):
    """New records into the kept file; a record already there stays as it is, with the editor's marks. Returns how many were added."""
    try: doc = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError): doc = {}
    shown = doc.get("shown") if isinstance(doc.get("shown"), dict) else {}
    added = [k for k in sorted(new) if k not in shown]
    for k in added: shown[k] = new[k]
    if added or not os.path.exists(path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        json.dump({"_note": SHOWN_NOTE, "shown": dict(sorted(shown.items()))}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(path, "a", encoding="utf-8").write("\n")
    return len(added)


COUNTS_NOTE = ("The site's own server, each day: how many short answers at once were asked for, given (and of those, given from the edge), why none was, the time and the money "
               "(site/worker/_worker.js, anCount, keys am:<day>; docs/AUTOMATION.md, decision 55). Numbers only: never a question or anything of a reader. Read here by "
               "scripts/auto/fetch_questions.py --counts (every Auto run); used by scripts/editor/metrics.py and by the background lane, which keeps the website's own share "
               "of the credit out of what it spends (scripts/auto/llm.py, site_left).")
COUNT_KEYS = ("asked", "answered", "kept", "held", "ms", "ms_a", "usd", "judged", "jusd", "pga", "pgg", "pgl", "pm")   # (2.34.3) judged, jusd: the papers list read by a model, and its money; (2.34.4) pga, pgg, pgl: official pages asked for, there, still being read; (2.38) pm: searches PubMed's own index answered in Europe PMC's place (decision 67 continued)


def clean_counts(key, v):
    """One day's counts, in a fixed shape, or None: numbers only, and the reasons as short words."""
    m = re.fullmatch(r"am:(\d{4}-\d{2}-\d{2})", str(key))
    if not m or not isinstance(v, dict): return None
    num = lambda x: x if isinstance(x, (int, float)) and not isinstance(x, bool) and 0 <= x < 1e9 else 0
    out = {k: num(v.get(k)) for k in COUNT_KEYS}; out["usd"] = round(float(out["usd"]), 6); out["jusd"] = round(float(out["jusd"]), 6)
    none = v.get("none") if isinstance(v.get("none"), dict) else {}
    out["none"] = {re.sub(r"[^a-z ']", "", str(k).lower())[:24]: num(n) for k, n in list(none.items())[:12] if re.sub(r"[^a-z ']", "", str(k).lower())[:24]}
    return m.group(1), out


def read_counts(opener, token, account, ns):
    """The server's day counts of its answers at once (keys am:...): {day: counts}."""
    out = {}
    for k, v in read_prefix(opener, token, account, ns, "am:"):
        c = clean_counts(k, v)
        if c: out[c[0]] = c[1]
    return out


def merge_counts(path, new):
    """The days read into the kept file: a day read again replaces what was kept of it (its counts only grow within the day); days the store no longer holds stay."""
    try: doc = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError): doc = {}
    days = doc.get("days") if isinstance(doc.get("days"), dict) else {}
    changed = [d for d in new if days.get(d) != new[d]]
    for d in changed: days[d] = new[d]
    if changed or not os.path.exists(path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        json.dump({"_note": COUNTS_NOTE, "days": dict(sorted(days.items()))}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(path, "a", encoding="utf-8").write("\n")
    return len(changed)


def selftest():
    """A pretend API with 1,250 questions on two pages of keys: the reader pages, batches by 100 and keeps what is a record."""
    store = {f"q:{i:05d}": {"q": f"question number {i} about a drug", "d": ["mdma"], "v": "2.4.0", "first": "2026-11-15", "last": "2026-11-15", "n": 1 + i % 3, "dn": 1} for i in range(1250)}
    store["q:bad"] = "not a record"; store["count:2026-11-15"] = "1250"; calls = []
    store["w:w_0027"] = {"n": 7, "dn": 2, "first": "2026-11-15", "last": "2026-11-16"}; store["w:w_0001"] = {"n": 2, "dn": 2, "first": "2026-11-16", "last": "2026-11-16"}; store["w:bad"] = {"n": "many"}
    store["aq:00001"] = {"q": "a question the page sent by itself", "d": [], "v": "2.17.0", "first": "2026-11-18", "last": "2026-11-18", "n": 1, "dn": 1, "a": 1}
    class Resp:
        def __init__(self, d): self.d = d
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return json.dumps(self.d).encode("utf-8")
    def opener(req):
        u = urllib.parse.urlparse(req.full_url); q = dict(urllib.parse.parse_qsl(u.query)); calls.append((req.get_method(), u.path))
        assert req.get_header("Authorization") == "Bearer T"
        if u.path.endswith("/storage/kv/namespaces"): return Resp({"success": True, "result": [{"id": "a" * 32, "title": "other"}, {"id": "b" * 32, "title": "pharmakon-questions"}], "result_info": {"total_pages": 1}})
        if u.path.endswith("/keys"):
            names = sorted(k for k in store if k.startswith(q.get("prefix", ""))); start = int(q.get("cursor") or 0); page = names[start:start + int(q["limit"])]
            nxt = start + len(page)
            return Resp({"success": True, "result": [{"name": k} for k in page], "result_info": {"count": len(page), "cursor": str(nxt) if nxt < len(names) else ""}})
        if u.path.endswith("/bulk/get"):
            body = json.loads(req.data.decode("utf-8")); assert len(body["keys"]) <= 100 and body["type"] == "json"
            return Resp({"success": True, "result": {"values": {k: store[k] for k in body["keys"]}}})
        raise AssertionError(u.path)
    ns = find_namespace(opener, "T", "ACC", "pharmakon-questions"); assert ns == "b" * 32, ns
    assert find_namespace(opener, "T", "ACC", "c" * 32) == "c" * 32 and find_namespace(opener, "T", "ACC", "missing") is None
    got = read_all(opener, "T", "ACC", ns)
    assert len(got) == 1250 and got[0]["q"] == "question number 0 about a drug", (len(got), got[:1])
    assert sum(1 for m, p in calls if p.endswith("/keys")) == 2 and sum(1 for m, p in calls if p.endswith("/bulk/get")) == 13, calls[-3:]
    w = read_wanted(opener, "T", "ACC", ns)
    assert w == [{"id": "w_0027", "n": 7, "first": "2026-11-15", "last": "2026-11-16"}, {"id": "w_0001", "n": 2, "first": "2026-11-16", "last": "2026-11-16"}], w
    a = read_auto(opener, "T", "ACC", ns)
    assert len(a) == 1 and a[0]["a"] == 1 and not any(x.get("a") for x in got), a      # kept apart: the questions people chose to send hold none of them
    # what the server wrote at once: our sentences and their sources only, whatever else a record may hold
    K = "an:2026-11-29:" + "0123456789abcdef0123"
    store[K] = {"day": "2026-11-29", "lines": [{"t": "No. There is  no evidence that LSD is addictive.", "q": "There is no evidence to suggest that LSD is addictive", "r": 0, "question": "x"}, "junk", {"t": ""}],
                "refs": [{"k": "page", "chip": "FRANK", "u": "https://www.talktofrank.com/drug/lsd", "t": "LSD | FRANK", "tier": 1}, {"k": "page", "u": "javascript:alert(1)"}, {"k": "paper", "a": "Passie", "y": "2008", "t": "A review", "doi": "10.1/x", "pmid": "1", "kind": "Review"}],
                "complete": True, "by": ["openai/gpt-6-luna", "anthropic/claude-haiku-5.5", "third"], "q": "a reader's question must never be here"}
    store["an:2026-11-29:short"] = {"lines": [{"t": "x"}], "refs": [{"k": "paper"}]}; store["an:2026-11-29:" + "f" * 20] = {"lines": [], "refs": []}
    sh = read_shown(opener, "T", "ACC", ns)
    assert list(sh) == [K] and sorted(sh[K]) == ["by", "complete", "day", "lines", "refs"] and sh[K]["lines"] == [{"t": "No. There is no evidence that LSD is addictive.", "q": "There is no evidence to suggest that LSD is addictive", "r": 0}], sh
    assert [r["k"] for r in sh[K]["refs"]] == ["page", "paper"] and sh[K]["refs"][0] == {"k": "page", "chip": "FRANK", "u": "https://www.talktofrank.com/drug/lsd", "t": "LSD | FRANK"} and sh[K]["by"] == ["openai/gpt-6-luna", "anthropic/claude-haiku-5.5"], sh
    assert "question" not in json.dumps(sh), sh
    # (2.34) a checked answer as the source: kept with its papers; a line whose source is not in a known form goes, and the other lines keep their own source
    ck = clean_shown("an:2026-12-01:" + "c" * 20, {"lines": [{"t": "Not clear.", "r": 1}, {"t": "Gone.", "r": 0}], "refs": [{"k": "page", "u": "javascript:alert(1)"}, {"k": "checked", "id": "cl_can_x", "q": "Q?", "s": [{"a": "Scott", "y": 2018, "t": "T", "u": "https://doi.org/10.1/x"}, {"a": "Bad", "u": "javascript:x"}]}]})
    assert ck and ck["refs"] == [{"k": "checked", "id": "cl_can_x", "q": "Q?", "s": [{"a": "Scott", "y": "2018", "t": "T", "u": "https://doi.org/10.1/x"}]}] and ck["lines"] == [{"t": "Not clear.", "q": "", "r": 0}], ck
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "instant", "shown.json")
        assert merge_shown(f, sh) == 1 and merge_shown(f, sh) == 0
        doc = json.load(open(f, encoding="utf-8")); doc["shown"][K]["read"] = "2026-11-30"; json.dump(doc, open(f, "w", encoding="utf-8"))
        again = dict(sh); again["an:2026-11-30:" + "a" * 20] = dict(sh[K], day="2026-11-30")
        assert merge_shown(f, again) == 1; doc = json.load(open(f, encoding="utf-8"))
        assert len(doc["shown"]) == 2 and doc["shown"][K]["read"] == "2026-11-30" and doc["_note"] == SHOWN_NOTE, doc      # the editor's mark stays
    # (2.32) the server's day counts: numbers only, whatever else a record holds
    store["am:2026-12-01"] = {"asked": 5, "answered": 2, "kept": 1, "none": {"gates": 2, "sources": 1, "<b>bad</b>": 1}, "ms": 20000, "ms_a": 9000, "usd": 0.0031, "q": "a question must never be here", "held": 1}
    store["am:junk"] = {"asked": 1}; store["am:2026-12-02"] = "not a record"
    co = read_counts(opener, "T", "ACC", ns)
    assert list(co) == ["2026-12-01"] and co["2026-12-01"]["asked"] == 5 and co["2026-12-01"]["usd"] == 0.0031 and co["2026-12-01"]["none"] == {"gates": 2, "sources": 1, "bbadb": 1} and "q" not in co["2026-12-01"], co
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "instant", "counts.json")
        assert merge_counts(f, co) == 1 and merge_counts(f, co) == 0
        co2 = {"2026-12-01": dict(co["2026-12-01"], asked=6)}; assert merge_counts(f, co2) == 1 and json.load(open(f))["days"]["2026-12-01"]["asked"] == 6 and json.load(open(f))["_note"] == COUNTS_NOTE
    print("fetch_questions selftest: ok (1,250 records over 2 pages of keys and 13 batches; a value that is not a record was left out; the list's counts read, the most asked first; "
          "the questions the page sent by itself are read apart; what the server wrote at once is read in a fixed shape, with no question in it, and the editor's marks stay)")


def main():
    if "--selftest" in sys.argv: return selftest()
    if len(sys.argv) < 2: sys.exit(__doc__)
    token, account = (os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip(), (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or "").strip()   # a secret pasted with a line break after it is the same secret
    if not token or not account: sys.exit("fetch_questions: CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID are not set (docs/AUTOMATION.md, the setup)")
    name = os.environ.get("KV_NAMESPACE") or "pharmakon-questions"
    try:
        ns = find_namespace(urllib.request.urlopen, token, account, name)
        if not ns: sys.exit(f"fetch_questions: no store named {name!r} in this account")
        qs = read_all(urllib.request.urlopen, token, account, ns); wanted = read_wanted(urllib.request.urlopen, token, account, ns)
        auto = read_auto(urllib.request.urlopen, token, account, ns)
    except (urllib.error.URLError, RuntimeError, ValueError) as e:
        sys.exit("fetch_questions: the store could not be read: " + str(e)[:300])
    day = datetime.date.today().isoformat()
    json.dump({"read_on": day, "questions": qs, "wanted": wanted, "auto": auto}, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if "--auto" in sys.argv:   # the same form, with the questions the page sent by itself alone: for the scout's second pass (a file of the run, never the repository)
        json.dump({"read_on": day, "questions": auto}, open(sys.argv[sys.argv.index("--auto") + 1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    said = ""
    if "--shown" in sys.argv:   # what the server wrote at once and showed: our sentences and their sources, for the editor's reading (a fault here never stops the run)
        try:
            shown = read_shown(urllib.request.urlopen, token, account, ns); added = merge_shown(sys.argv[sys.argv.index("--shown") + 1], shown)
            said = f", and {len(shown)} answers written at once in the store ({added} new for the editor's reading)"
        except (urllib.error.URLError, RuntimeError, ValueError, OSError) as e:
            said = ", and what was written at once could not be read this time (" + type(e).__name__ + ")"
    if "--counts" in sys.argv:   # (2.32) the server's day counts of its answers at once: numbers only (a fault here never stops the run)
        try:
            co = read_counts(urllib.request.urlopen, token, account, ns); n = merge_counts(sys.argv[sys.argv.index("--counts") + 1], co)
            said += f"; the server's counts of its answers at once for {len(co)} days ({n} changed)"
        except (urllib.error.URLError, RuntimeError, ValueError, OSError) as e:
            said += "; the server's counts could not be read this time (" + type(e).__name__ + ")"
    print(f"fetch_questions: {len(qs)} questions read, {len(auto)} that the page sent by itself, and counts for {len(wanted)} questions on our list{said}")


if __name__ == "__main__":
    main()
