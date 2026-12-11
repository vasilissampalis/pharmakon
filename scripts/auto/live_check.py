#!/usr/bin/env python3
"""live_check.py [BASE]: what the site's own server answers on the live site, in a few plain lines.

Why: the editor's workspace cannot reach pharmakon.world, so it cannot see the server work. GitHub's machines can: the publishing
run asks the server after it has published and writes down what came back. Every line starts with "server:".
It holds no key and prints none. What it asks for is the editor's own fixed test (drugs and key words of ours), never a visitor's
words:

  1. GET  /api/ask      what the server can do: take questions, look research up, take questions the page sends by itself.
  2. POST /api/find     the published research on "kanna" and "anxiety": how many papers and how long it took, and for the first
                        papers their title and the words of their own that the server's rules took from their summaries (site
                        2.20: by fixed rule; no model takes part).
  3. POST /api/find     eleven more questions of ours, for the time each takes on the real site: how long, how long each of the
                        three searches took at Europe PMC, how many were asked again because they hung, whether the list was
                        given with a search still out; then the first question once more (Europe PMC's replies are kept for a
                        day: it should be quicker), and the middle and the slowest of them all.

  4. POST /api/answer   (site 2.32, decision 55) where the server holds its own key ("quick"), a short answer written at once on the live
                        site, for one question of ours (one of seven, by the day of the week, so that the writing itself is tried
                        every day and not only what was kept), and where nothing is written for it, for one more that the trial of
                        1 December answered: given or not, why not, the time, the sentences and their sources, and the first sentence. The server is told it is this check (x-pharmakon-check), so that it is not counted
                        among the readers' askings. It costs the website key a fraction of a cent a day.

Nothing here can fail a publishing: a server that does not answer is a line in the notes. Lines are printed as they come, so that a
check cut off by its time limit still leaves what it saw.
"""
import sys, re, json, time, pathlib, urllib.request, urllib.error

BASE = "https://pharmakon.world"
Q = {"names": ["kanna", "sceletium tortuosum"], "words": ["anxiety"]}
MORE = [("modafinil and memory", {"names": ["modafinil"], "words": ["memory"]}), ("MDMA and PTSD", {"names": ["mdma"], "words": ["ptsd"]}), ("caffeine and headaches", {"names": ["caffeine"], "words": ["headaches"]}),
        ("tianeptine and addiction", {"names": ["tianeptine"], "words": ["addiction|addictive"]}), ("what phenibut is", {"names": ["phenibut"], "words": [], "def": 1}),
        ("ketamine and depression", {"names": ["ketamine"], "words": ["depression"]}), ("cannabis and psychosis", {"names": ["cannabis"], "words": ["psychosis"]}), ("nicotine and attention", {"names": ["nicotine"], "words": ["attention|concentrate"]}),
        ("psilocybin and depression", {"names": ["psilocybin"], "words": ["depression"]}), ("cocaine and the heart", {"names": ["cocaine"], "words": ["cardiac|heart"]}), ("kratom and addiction", {"names": ["kratom"], "words": ["addiction|addictive"]})]


# (site 2.32) the questions of ours for a short answer at once: none of a kind the server never writes at once, each with an official page of the list
ANSWER_QS = [("can you get addicted to kratom, and is there withdrawal", ["kratom"], ["addiction|addicted", "withdrawal"], "https://www.nccih.nih.gov/health/kratom"),
             ("does cannabis cause cancer", ["cannabis"], ["cancer"], "https://www.talktofrank.com/drug/cannabis"),
             ("is pcp associated with violent behavior", ["phencyclidine"], ["violent", "behavior"], "https://www.talktofrank.com/drug/pcp"),
             ("is ketamine addictive", ["ketamine"], ["addiction|addictive"], "https://www.talktofrank.com/drug/ketamine"),
             ("what side effects does kratom have", ["kratom"], ["side", "effects"], "https://www.nccih.nih.gov/health/kratom"),
             ("can kava damage the liver", ["kava"], ["liver|hepatotoxicity"], "https://www.nccih.nih.gov/health/kava"),
             ("does cannabis cause psychosis", ["cannabis"], ["psychosis"], "https://www.talktofrank.com/drug/cannabis")]
# where the day's question gets nothing written (the gates are strict, and most questions get nothing), one more that the trial of 1 December answered,
# so that the notes show whether an answer can reach a reader at all
ANSWER_AGAIN = (4, 1)


def ask(opener, base, path, body=None, extra=None):
    req = urllib.request.Request(base + path, method="POST" if body is not None else "GET", data=None if body is None else json.dumps(body).encode("utf-8"),
                                 headers=dict({"content-type": "application/json", "accept": "application/json", "origin": base, "user-agent": "pharmakon.world publishing run (contact@pharmakon.world)"}, **(extra or {})))
    with opener(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def how(f, took):
    """One question's time, in words: the reply's time, each search's time at Europe PMC, askings repeated, a search still out."""
    ms = f.get("ms") if isinstance(f.get("ms"), list) else []
    parts = [f"{took:.1f} s"]
    won, own = (f.get("won") if isinstance(f.get("won"), list) else []), (f.get("own") if isinstance(f.get("own"), list) else [])
    nth = lambda i: "" if i >= len(won) or not won[i] else (" by its second asking" if won[i] == 1 else " by its third asking") + (f" in {own[i] / 1000:.1f} s" if i < len(own) and own[i] is not None else "")
    if ms: parts.append("searches " + ", ".join("not back" if m is None else f"{m / 1000:.1f} s" + nth(i) for i, m in enumerate(ms[:3])))
    if f.get("again"): parts.append(f"{f.get('again')} asked again")
    if f.get("kept"): parts.append(f"{f.get('kept')} from what was kept")
    if f.get("more"): parts.append("given without the most cited, more to come")
    return "; ".join(parts)


def start_line(d):
    """(site 2.21.3) Does a new question start the system's work at once? Only where the senior author has given the server its key (GH_RUN_TOKEN); and what
    GitHub said to the last start, so that a key that has run out is SEEN in the publishing's notes and not found out weeks later."""
    if d.get("start") is not True: return "server: a new question starts the work at once: no (no key on the server: the work starts when GitHub's own clock does)"
    s = d.get("started") or {}; what, since = str(s.get("what") or "")[:40], str(s.get("since") or "")[:16].replace("T", " ")
    if not what: return "server: a new question starts the work at once: yes, the key is there (no new question has come since: GitHub has not been asked yet)"
    if what == "asked": return f"server: a new question starts the work at once: yes (GitHub said yes to the last start; so since {since} UTC)"
    return f"server: a new question starts the work at once: THE KEY IS THERE AND GITHUB DID NOT TAKE IT AT THE LAST START ({what}; so since {since} UTC): the senior author's to renew (401: the key has run out or was taken away; 403 or 404: it may not start this repository's workflows)"


def newest_listed():
    """The number of the newest question on the system's own list (data/auto/wanted-auto.json), to ask the server about; "" where there is none."""
    try: items = json.load(open(pathlib.Path(__file__).resolve().parents[2] / "data" / "auto" / "wanted-auto.json", encoding="utf-8")).get("items") or []
    except (OSError, ValueError): items = []
    return next((str(w.get("id")) for w in reversed(items) if isinstance(w, dict) and re.fullmatch(r"w_[a-z0-9_]{1,40}", str(w.get("id") or ""))), "")


def live_line(opener, base, d, wid=None):
    """(site 2.23) Does the server say what our system is doing for a sent question? It reads one small file from the repository (data/auto/live.json): where
    GitHub does not give it to the server, a reader who waits sees nothing new, and that must be SEEN in the publishing's notes."""
    head = "server: says what our system is doing for a sent question: "
    if d.get("live") is not True: return head + "no (this server does not have that yet)"
    wid = wid if wid is not None else newest_listed()
    if not wid: return head + "not asked (no question is on the system's own list)"
    try: j = ask(opener, base, "/api/asked?w=" + wid)
    except Exception as e: return head + "/api/asked did not answer (" + type(e).__name__ + ")"
    if j.get("off") is True: return head + "NO: IT COULD NOT READ THE STATE FILE (data/auto/live.json of the repository: GitHub did not give it to the server)"
    it = (j.get("w") or {}).get(wid)
    return head + f"yes (the state file of {str(j.get('at') or '')[:19].replace('T', ' ')} UTC; {wid}: " + (str(it.get("st"))[:12] + (", with its answer" if it.get("ans") else "") if isinstance(it, dict) else "not in it") + ")"


def answer_line(opener, base, d, day=None):
    """(site 2.32) A short answer at once on the live site, for today's question of ours, and where nothing is written, for one more that the trial answered:
    the lines to print; none where the server holds no key of its own."""
    if d.get("quick") is not True: return []
    i = (day if day is not None else time.gmtime().tm_wday) % len(ANSWER_QS)
    first = one_answer(opener, base, ANSWER_QS[i])
    if "NOTHING WRITTEN" not in first and "did not answer" not in first: return [first]
    return [first, one_answer(opener, base, ANSWER_QS[ANSWER_AGAIN[0] if i != ANSWER_AGAIN[0] else ANSWER_AGAIN[1]], again=True)]


def fresh_line(opener, base, d, day=None):
    """(site 2.34.4, decision 61) What a reader with a NEW question gets on the live site: one of our questions, asked so that no kept answer is given (the server
    is told "publishing fresh": it writes now, keeps nothing and counts nothing), with how many official pages were in its store. From 1 to 3 December readers
    asked 30 times and got nothing, and no check showed it: the check above is mostly given what was kept."""
    if d.get("quick") is not True: return []
    return [one_answer(opener, base, ANSWER_QS[((day if day is not None else time.gmtime().tm_wday) + 3) % len(ANSWER_QS)], fresh=True)]


def own_line(opener, base, d, day=None):
    """(site 2.35, decision 62) What official pages say at once on the live site, in their own words (POST /api/own: fixed rules, no model): one of our
    questions, the number of quotes, the time, and the first quote with its page."""
    if d.get("own") is not True: return []
    q, names, words, off = ANSWER_QS[((day if day is not None else time.gmtime().tm_wday) + 3) % len(ANSWER_QS)]
    head, t0 = "server: what official pages say at once, in their own words (" + q + "): ", time.time()
    try: j = ask(opener, base, "/api/own", {"q": q, "names": names, "words": words, "off": [off]}, {"x-pharmakon-check": "publishing"})
    except Exception as e: return [head + "/api/own did not answer (" + type(e).__name__ + ")"]
    own = [x for x in (j.get("own") if isinstance(j, dict) and isinstance(j.get("own"), list) else []) if isinstance(x, dict) and isinstance(x.get("q"), str)]
    took = time.time() - t0
    if not own: return [head + f"NOTHING in {took:.1f} s" + (" (a page still being read)" if isinstance(j, dict) and j.get("more") else "")]
    return [head + f"{len(own)} quote" + ("s" if len(own) != 1 else "") + f" in {took:.1f} s: \u201C" + own[0]["q"][:160] + "\u201D (" + str(own[0].get("chip", ""))[:40] + ")"]


def one_answer(opener, base, item, again=False, fresh=False):
    q, names, words, off = item
    head = ("server: a short answer WRITTEN NOW, as for a reader's new question (" + q + "): ") if fresh else "server: a short answer at once, for " + ("one more " if again else "") + "a question of ours (" + q + "): "
    t0 = time.time()
    try: j = ask(opener, base, "/api/answer", {"q": q, "names": names, "words": words, "off": [off]}, {"x-pharmakon-check": "publishing fresh" if fresh else "publishing"})
    except Exception as e: return head + "/api/answer did not answer (" + type(e).__name__ + ")"
    took, a = time.time() - t0, (j.get("a") if isinstance(j, dict) else None)
    pg = j.get("pg") if isinstance(j, dict) and isinstance(j.get("pg"), list) and len(j["pg"]) == 3 else None      # (2.34.4) official pages: asked for, in the store, still being read
    if fresh and pg: head += f"official pages: {pg[1]} of {pg[0]} there" + (f", {pg[2]} still being read" if pg[2] else "") + "; "
    if isinstance(a, dict) and isinstance(a.get("lines"), list) and a["lines"] and isinstance(a["lines"][0], dict):
        refs = [r for r in (a.get("refs") if isinstance(a.get("refs"), list) else []) if isinstance(r, dict)]
        pages = sum(1 for r in refs if r.get("k") == "page"); papers = len(refs) - pages
        src = " and ".join(x for x in ((f"{pages} official page" + ("s" if pages != 1 else "")) if pages else "", (f"the summar{'ies' if papers != 1 else 'y'} of {papers} paper" + ("s" if papers != 1 else "")) if papers else "") if x) or "no source"
        return (head + f"given in {took:.1f} s" + (" (from what was kept)" if j.get("kept") else " (written now)") + f"; {len(a['lines'])} sentence" + ("s" if len(a["lines"]) != 1 else "") + f" from {src}"
                + ("; it answers a part of the question" if a.get("complete") is False else "") + ": \u201C" + str(a["lines"][0].get("t"))[:200] + "\u201D")
    why = str(((j.get("none") or j.get("error")) if isinstance(j, dict) else "") or "")[:40] or "no reason given"
    told = str(j.get("why") or "")[:120] if isinstance(j, dict) else ""      # (2.32.1) the server tells its own check why: the model's fault, or the money's
    return head + f"NOTHING WRITTEN in {took:.1f} s ({why}" + ("; the key's own limit, or this month's even share so far, is spent" if why == "money" and not told else "") + (": " + told if told else "") + ")"

class Out(list):
    """The lines, each printed the moment it is there where emit is given (a check cut off by its time limit still leaves what it saw)."""
    def __init__(self, emit=None): super().__init__(); self.emit = emit
    def append(self, s):
        super().append(s)
        if self.emit: self.emit(s)


def lines(opener=urllib.request.urlopen, base=BASE, emit=None):
    out, yes = Out(emit), lambda d, k: "yes" if d.get(k) is True else "no"
    try:
        d = ask(opener, base, "/api/ask?run=1")
        out.append(f"server: takes questions {yes(d, 'ok')}; looks research up {yes(d, 'find')}; takes questions the page sends by itself {yes(d, 'auto')}; has its own PubMed key {yes(d, 'pmkey')}; writes a short answer at once {yes(d, 'quick')}"
                   + ("" if d.get("quick") is True else " (no key of its own on the server: docs/AUTOMATION.md, decision 50)"))
    except Exception as e:
        out.append("server: /api/ask did not answer (" + type(e).__name__ + ")"); return out
    for al in answer_line(opener, base, d): out.append(al)
    starts = start_line(d)
    times, still = [], 0
    try:
        t0 = time.time(); f = ask(opener, base, "/api/find", Q); took = time.time() - t0; ps = f.get("papers") or []; times.append(took); still += 1 if f.get("more") else 0
        out.append(f"server: research on kanna and anxiety: {len(ps)} papers in {how(f, took)}; {sum(1 for p in ps if p.get('q'))} with words of their own")
        for i, p in enumerate(ps[:4], 1):
            about = " (in animals or cells)" if p.get("an") == 1 else " (its summary covers animals or cells too)" if p.get("an") == 2 else ""
            out.append(f"server: paper {i}: {str(p.get('t'))[:100]} ({p.get('kind')}, {p.get('y')}) | " + ("its own words: " + str(p.get("q"))[:200] + about if p.get("q") else "no words"))
    except Exception as e:
        out.append("server: /api/find did not answer (" + type(e).__name__ + ")"); return out
    for name, q in MORE:
        try:
            t0 = time.time(); f = ask(opener, base, "/api/find", q); took = time.time() - t0; ps = f.get("papers") or []; times.append(took); still += 1 if f.get("more") else 0
            first = next((p for p in ps if p.get("q")), None)
            out.append(f"server: {name}: {len(ps)} papers in {how(f, took)}; {sum(1 for p in ps if p.get('q'))} with words" + (": \u201C" + str(first.get("q"))[:160] + "\u201D" if first else ""))
        except Exception as e:
            out.append(f"server: {name}: no answer (" + type(e).__name__ + ")")
    try:
        t0 = time.time(); f = ask(opener, base, "/api/find", Q); again = time.time() - t0
        out.append(f"server: kanna and anxiety once more: {len(f.get('papers') or [])} papers in {how(f, again)}")
    except Exception as e:
        out.append("server: kanna and anxiety once more: no answer (" + type(e).__name__ + ")")
    if times:
        s = sorted(times); out.append(f"server: {len(s)} questions nobody asked before: the middle one took {s[len(s) // 2]:.1f} s, three in four under {s[(len(s) * 3) // 4]:.1f} s, the slowest {s[-1]:.1f} s; {still} given without the most cited")
    out.append(starts)
    out.append(live_line(opener, base, d))
    for fl in fresh_line(opener, base, d): out.append(fl)
    for ol in own_line(opener, base, d): out.append(ol)
    return out


def selftest():
    class R:
        def __init__(self, d): self.d = d
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return json.dumps(self.d).encode("utf-8")
    seen = []
    def opener(req, timeout=0):
        seen.append((req.get_method(), req.full_url, req.get_header("Origin"), req.data))
        if "/api/asked" in req.full_url: return R({"ok": True, "at": "2026-11-19T01:02:03+00:00", "q": {}, "w": {req.full_url.split("w=")[1]: {"id": "x", "st": "answered", "ans": {"q": "Q?"}}}})
        if "/api/ask" in req.full_url: return R({"ok": True, "find": True, "auto": True, "quick": False, "live": True, "start": True, "started": {"what": "asked", "since": "2026-11-18T19:02:11.000Z"}})
        body = json.loads(req.data)
        if body.get("names") == ["mdma"]: return R({"ok": True, "more": 1, "ms": [None, 210, 480], "again": 2, "won": [None, 0, 1], "own": [None, 210, 130], "kept": 0, "papers": [{"t": "A trial", "kind": "Trial", "y": "2021", "q": "\u2026MDMA-assisted therapy is highly efficacious\u2026"}]})
        return R({"ok": True, "ms": [300, 200, 250], "again": 0, "won": [0, 0, 0], "own": [300, 200, 250], "kept": 0, "papers": [{"t": "A Chewable Cure", "kind": "Review", "y": "2021", "q": "\u2026the plant reduced anxiety", "an": 1}, {"t": "Another", "kind": "Study", "y": "2019"}]})
    L = lines(opener, "https://x.test")
    assert L[0] == "server: takes questions yes; looks research up yes; takes questions the page sends by itself yes; has its own PubMed key no; writes a short answer at once no (no key of its own on the server: docs/AUTOMATION.md, decision 50)", L[0]
    assert L[1].startswith("server: research on kanna and anxiety: 2 papers in 0.0 s; searches 0.3 s, 0.2 s, 0.2 s; 1 with words of their own"), L[1]
    assert L[2] == "server: paper 1: A Chewable Cure (Review, 2021) | its own words: \u2026the plant reduced anxiety (in animals or cells)" and L[3] == "server: paper 2: Another (Study, 2019) | no words", L
    assert L[5] == "server: MDMA and PTSD: 1 papers in 0.0 s; searches not back, 0.2 s, 0.5 s by its second asking in 0.1 s; 2 asked again; given without the most cited, more to come; 1 with words: \u201C\u2026MDMA-assisted therapy is highly efficacious\u2026\u201D", L[5]
    assert L[15].startswith("server: kanna and anxiety once more: 2 papers in ") and L[16] == "server: 12 questions nobody asked before: the middle one took 0.0 s, three in four under 0.0 s, the slowest 0.0 s; 1 given without the most cited", L[15:]
    assert L[17] == "server: a new question starts the work at once: yes (GitHub said yes to the last start; so since 2026-11-18 19:02 UTC)" and seen[0][1].endswith("/api/ask?run=1"), L[17]
    assert start_line({"ok": True}).endswith("no (no key on the server: the work starts when GitHub's own clock does)") and "has not been asked yet" in start_line({"start": True}) and "DID NOT TAKE IT AT THE LAST START (refused 401;" in start_line({"start": True, "started": {"what": "refused 401", "since": "2026-11-19T08:00:00Z"}})
    assert all(x.startswith("server:") for x in L) and len(L) == 19 and seen[0][0] == "GET" and seen[1][0] == "POST" and seen[1][2] == "https://x.test" and json.loads(seen[1][3]) == Q and len(seen) == (15 if newest_listed() else 14)
    assert live_line(opener, "https://x.test", {"live": True}, "w_a0001") == "server: says what our system is doing for a sent question: yes (the state file of 2026-11-19 01:02:03 UTC; w_a0001: answered, with its answer)" and seen[-1][1].endswith("/api/asked?w=w_a0001")
    assert live_line(opener, "https://x.test", {}, "w_a0001").endswith("no (this server does not have that yet)") and "COULD NOT READ THE STATE FILE" in live_line(lambda req, timeout=0: R({"ok": True, "off": True}), "https://x.test", {"live": True}, "w_a0001")
    assert live_line(lambda req, timeout=0: R({"ok": True, "at": "x", "w": {}}), "https://x.test", {"live": True}, "w_a0001").endswith("w_a0001: not in it)")
    old = lines(lambda req, timeout=0: R({"ok": True, "find": True, "auto": True, "quick": True, "papers": []}), "https://x.test")
    assert old[0].endswith("; writes a short answer at once yes"), old      # (since site 2.30, decision 50: the server's own key switches it on)
    assert old[1].startswith("server: a short answer at once, for a question of ours (") and "NOTHING WRITTEN" in old[1] and "(no reason given)" in old[1] and old[2].startswith("server: a short answer at once, for one more a question of ours (") and "0 papers" in old[3], old
    sent = []
    def an(req, timeout=0):
        sent.append((req.full_url, req.get_header("X-pharmakon-check"), json.loads(req.data) if req.data else None))
        return R({"ok": True, "kept": 1, "a": {"lines": [{"t": "Kratom can lead to dependence.", "r": 0, "q": "x"}, {"t": "Two.", "r": 1}], "refs": [{"k": "page", "chip": "NCCIH (US)", "u": "https://www.nccih.nih.gov/health/kratom"}, {"k": "paper", "t": "A review"}], "complete": False, "fp": "0" * 20}})
    got = answer_line(an, "https://x.test", {"quick": True}, day=0)
    assert got == ["server: a short answer at once, for a question of ours (can you get addicted to kratom, and is there withdrawal): given in 0.0 s (from what was kept); 2 sentences from 1 official page and the summary of 1 paper; it answers a part of the question: \u201CKratom can lead to dependence.\u201D"], got
    assert sent[0][0] == "https://x.test/api/answer" and sent[0][1] == "publishing" and sent[0][2] == {"q": "can you get addicted to kratom, and is there withdrawal", "names": ["kratom"], "words": ["addiction|addicted", "withdrawal"], "off": ["https://www.nccih.nih.gov/health/kratom"]}, sent
    assert "(does cannabis cause cancer)" in answer_line(an, "https://x.test", {"quick": True}, day=8)[0] and answer_line(an, "https://x.test", {"quick": False}) == []
    two = answer_line(lambda req, timeout=0: R({"ok": True, "none": "money"}), "https://x.test", {"quick": True}, day=0)
    assert len(two) == 2 and two[0].endswith("NOTHING WRITTEN in 0.0 s (money; the key's own limit, or this month's even share so far, is spent)") and "(what side effects does kratom have)" in two[1], two
    assert "(does cannabis cause cancer)" in answer_line(lambda req, timeout=0: R({"ok": True, "none": "gates"}), "https://x.test", {"quick": True}, day=4)[1]
    sent.clear(); fr = fresh_line(lambda req, timeout=0: (sent.append(req.get_header("X-pharmakon-check")), R({"ok": True, "none": "sources", "more": 1, "pg": [1, 0, 1], "ms": 3100}))[1], "https://x.test", {"quick": True}, day=0)
    assert fr == ["server: a short answer WRITTEN NOW, as for a reader's new question (is ketamine addictive): official pages: 0 of 1 there, 1 still being read; NOTHING WRITTEN in 0.0 s (sources)"] and sent == ["publishing fresh"] and fresh_line(an, "https://x.test", {}) == [], (fr, sent)
    printed = []; lines(an, "https://x.test", emit=printed.append); assert printed and printed[0].startswith("server: takes questions"), printed
    def down(req, timeout=0): raise urllib.error.URLError("no route")
    assert lines(down, "https://x.test") == ["server: /api/ask did not answer (URLError)"]
    print("live_check selftest: ok (what the server can do; the research found with each paper's own words; the time of twelve questions with each search's time, askings repeated and searches still out; a server that says it asks a model is named; a server that does not answer is one line)")


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    else:
        lines(base=(sys.argv[1] if len(sys.argv) > 1 else BASE), emit=lambda l: print(l, flush=True))
