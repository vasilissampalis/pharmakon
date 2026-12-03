"""warm.py: the official pages are READY before a question comes (site 2.34.4, decision 61).

The senior author, 3 December 2026, 18:19: "this is too slow it takes fucking minutes to get a fucking response ... it should be as fast as
the ai in google". Until now the site's server read each official page from its own site at the moment of a question, in under three seconds,
and kept it only at the one place of the network that had read it: from 1 to 3 December readers asked for a short answer at once 30 times and
got none, 15 of the 25 of 3 December for want of sources.

This script asks the site's own server (POST /api/warm) to have every drug's official pages in its store: the server reads a page it does not
hold (robots.txt first: a refusal is never gone around), keeps it for three weeks, and reads it again when it is older than five days. Nothing
is read here and no page's text comes here: only addresses are sent, the same ones the page shows as links (site/build.js, OFFICIAL), a few a
run, round and round by the clock (no state is kept), each body's own page about a drug before the pages on a part of the subject.

    python3 -I scripts/auto/warm.py [--max 18] [--base https://pharmakon.world]     every look of the Auto run (its first job)
    python3 -I scripts/auto/warm.py --make                                           writes the list (needs the whole repository and node)
    python3 -I scripts/auto/warm.py --selftest

The list: data/auto/official/warm-list.json (addresses only). A fault of the network is a note, never an error.
"""
import datetime, json, os, pathlib, subprocess, sys, tempfile, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIST = ROOT / "data" / "auto" / "official" / "warm-list.json"
TICK = 300                    # seconds between two looks of the Auto run: each look asks for the next addresses of the round
BATCH = 6                      # addresses in one asking (the server reads at most seven pages for one answer)
UA = "Pharmakon/2.5 (https://pharmakon.world; mailto:contact@pharmakon.world) scripts/auto/warm.py"


def order(official):
    """Every address of the list once: each body's own page about a drug first (main), then the pages on a part of the subject; https only."""
    mains, topics, seen = [], [], set()
    for key in sorted((official or {}).get("by") or {}):
        for row in official["by"][key]:
            if not (isinstance(row, list) and len(row) >= 4 and isinstance(row[1], str) and row[1].startswith("https://")) or row[1] in seen: continue
            seen.add(row[1]); (mains if row[3] else topics).append(row[1])
    return mains + topics


def step(urls, at, post, most):
    """One run: `most` addresses of the round from place `at`, BATCH at a time. Returns what the server said: asked, there, being read, askings not answered."""
    n = len(urls); had = pending = sent = fails = 0
    while urls and sent < min(most, n):
        batch = [urls[(at + sent + i) % n] for i in range(min(BATCH, min(most, n) - sent))]
        try: r = post(batch)
        except Exception: r = None
        if isinstance(r, dict) and r.get("ok") is True: had += int(r.get("had") or 0); pending += int(r.get("pending") or 0)
        else: fails += 1
        sent += len(batch)
        if fails >= 2: break                                    # the server does not answer now: the next look goes on
    return {"asked": sent, "there": had, "being_read": pending, "not_answered": fails}


def place(n, most, now=None):
    """Where this look begins in the round: by the clock, so that looks five minutes apart ask for neighbouring stretches and no state is kept."""
    return (int((time.time() if now is None else now) // TICK) * most) % n if n else 0


def official_list():
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "official.json")
        subprocess.run(["node", str(ROOT / "site" / "build.js"), "--official", f], check=True, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        return json.load(open(f, encoding="utf-8"))


def main(argv):
    if "--selftest" in argv: return selftest()
    if "--make" in argv:
        urls = order(official_list())
        try: old = json.load(open(LIST, encoding="utf-8")).get("urls")
        except Exception: old = None
        if urls and urls != old:
            json.dump({"_note": "Made by scripts/auto/warm.py --make from the list of official pages the site shows as links (site/build.js, OFFICIAL): each body's own page about a drug first, then pages on a part of the subject. Addresses only. The Auto run's every look asks the site's server to hold the next ones (decision 61).",
                       "made": datetime.date.today().isoformat(), "urls": urls}, open(LIST, "w", encoding="utf-8"), ensure_ascii=False, indent=0); open(LIST, "a", encoding="utf-8").write("\n")
        print(f"warm: the list holds {len(urls)} official pages" + ("" if urls != old else " (as before)")); return 0
    most = int(argv[argv.index("--max") + 1]) if "--max" in argv else 18
    base = (argv[argv.index("--base") + 1] if "--base" in argv else "https://pharmakon.world").rstrip("/")
    try: urls = [u for u in json.load(open(LIST, encoding="utf-8"))["urls"] if isinstance(u, str) and u.startswith("https://")]
    except Exception as e: print("warm: no list of official pages (" + type(e).__name__ + "): nothing asked"); return 0

    def post(batch):
        req = urllib.request.Request(base + "/api/warm", data=json.dumps({"off": batch}).encode(), headers={"content-type": "application/json", "user-agent": UA}, method="POST")
        with urllib.request.urlopen(req, timeout=25) as r: return json.loads(r.read().decode("utf-8", "replace"))

    at = place(len(urls), most); l = step(urls, at, post, most)
    print(f"warm: {l['asked']} official pages asked of the server (from {at} of {len(urls)}): {l['there']} there, {l['being_read']} being read now" + (f", {l['not_answered']} askings not answered" if l["not_answered"] else ""))
    return 0


def selftest():
    off = {"by": {"b": [["frank", "https://f/b", "", 1], ["x", "https://f/b-part", "Part", 0], ["bad", "http://insecure/x", "", 1]], "a": [["frank", "https://f/a", "", 1], ["dup", "https://f/b", "", 1], "junk"]}}
    urls = order(off); assert urls == ["https://f/a", "https://f/b", "https://f/b-part"], urls          # mains first, each once, https only
    asked = []
    def post(batch): asked.append(list(batch)); return {"ok": True, "had": 1, "pending": len(batch) - 1}
    l = step(urls, 0, post, 2); assert asked == [["https://f/a", "https://f/b"]] and l == {"asked": 2, "there": 1, "being_read": 1, "not_answered": 0}, (asked, l)
    step(urls, 2, post, 2); assert asked[-1] == ["https://f/b-part", "https://f/a"], asked            # round and round
    asked.clear(); step(urls, 1, post, 99); assert sum(len(b) for b in asked) == 3, asked             # never more than the whole list in one run
    def down(batch): raise OSError("down")
    assert step(urls, 1, down, 99) == {"asked": 3, "there": 0, "being_read": 0, "not_answered": 1}    # not answered: a note
    many = ["https://f/%d" % i for i in range(40)]; calls = []
    def down2(batch): calls.append(batch); return {"ok": False}
    l3 = step(many, 0, down2, 30); assert len(calls) == 2 and l3["not_answered"] == 2, (len(calls), l3)   # two askings not answered: the run stops
    assert step([], 0, post, 5)["asked"] == 0
    # by the clock: looks five minutes apart ask for neighbouring stretches, and a day goes round the whole list many times
    assert place(250, 18, 0) == 0 and place(250, 18, 300) == 18 and place(250, 18, 299) == 0 and place(250, 18, 300 * 14) == (14 * 18) % 250 and place(0, 18, 5) == 0
    assert len({(place(250, 18, t * 300) + i) % 250 for t in range(288) for i in range(18)}) == 250
    print("warm selftest: ok"); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
