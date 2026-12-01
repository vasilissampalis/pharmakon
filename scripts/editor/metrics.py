#!/usr/bin/env python3
"""metrics.py: the senior author's measures of whether the changes of decision 55 make Pharmakon better (1 December 2026; his words: "Please also track
the answer completion rate, average response time and cost per successful answer so we can evaluate whether these changes actually improve Pharmakon").

    python3 -I scripts/editor/metrics.py [--change 2026-12-02] [--days 7]    prints the measures and writes data/auto/metrics.json

Two parts, each before the change and after it (the same number of days on each side, or fewer after while the change is young):

1. The short answer written at once on the site (site/worker/_worker.js; its day counts, data/auto/instant/counts.json, read from the server's store by
   scripts/auto/fetch_questions.py --counts): how many were asked for, how many were given (the completion rate), how many of those came from what was kept at
   the edge, the average time of a reply and of a newly written answer, the money, and the money per answer given. The publishing's own check is not counted.
2. The background lane: the questions people sent (w_a..., data/auto/wanted-auto.json) apart from the lane's own list (found on forums and in searches):
   how many were answered and published (data/auto/answers/au_<id>.json, "published"), in how many days from the day a question came, after how many tries,
   and the money each kind spent (data/auto/lane/usage.json, openrouter_pay: visitors, list, exam), with the money per published answer.

Every figure is counted from the records; nothing is estimated. Where a record does not reach back far enough, the figure says so ("no record")."""
import sys, json, glob, datetime, pathlib, statistics

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "auto" / "metrics.json"


def rj(*p, default=None):
    try: return json.load(open(ROOT.joinpath(*p), encoding="utf-8"))
    except (OSError, ValueError): return default


def days_between(a, b):
    """Every day from a to b, both included, as ISO strings."""
    d, e, out = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b), []
    while d <= e: out.append(d.isoformat()); d += datetime.timedelta(days=1)
    return out


def instant(days, counts):
    """The short answers at once over the given days."""
    rows = [counts[d] for d in days if isinstance(counts.get(d), dict)]
    if not rows: return {"days_with_records": 0, "note": "no record (the server's counts begin with site 2.32)"}
    s = lambda k: sum(float(r.get(k) or 0) for r in rows)
    asked, answered, kept, usd = int(s("asked")), int(s("answered")), int(s("kept")), round(s("usd"), 6)
    fresh = answered - kept; none = {}
    for r in rows:
        for k, n in (r.get("none") or {}).items(): none[k] = none.get(k, 0) + int(n or 0)
    return {"days_with_records": len(rows), "asked": asked, "answered": answered, "rate": round(answered / asked, 3) if asked else None, "from_the_edge": kept,
            "avg_reply_s": round(s("ms") / asked / 1000, 2) if asked else None, "avg_new_answer_s": round(s("ms_a") / fresh / 1000, 2) if fresh > 0 else None,
            "usd": usd, "usd_per_answer": round(usd / answered, 5) if answered else None, "held_by_rule": int(s("held")), "none": dict(sorted(none.items(), key=lambda x: -x[1]))}


def lane(days, wanted, answers, pay):
    """The background lane over the given days: answers published in them, by kind, and the money each kind spent in them."""
    first, last = days[0], days[-1]
    added = {w["id"]: w.get("added") for w in wanted if isinstance(w, dict) and w.get("id")}
    people = lambda i: str(i).startswith("w_a")
    out = {}
    for kind, mine in (("people", people), ("list", lambda i: not people(i))):
        pub = [a for a in answers if a.get("status") == "published" and mine(str(a.get("id", ""))[3:]) and first <= str((a.get("made") or {}).get("on") or "") <= last]
        waits = [(datetime.date.fromisoformat(a["made"]["on"]) - datetime.date.fromisoformat(added[a["id"][3:]])).days for a in pub if added.get(a["id"][3:])]
        tries = [len(a.get("tries") or []) + 1 for a in pub]
        came = [i for i, d in added.items() if mine(i) and d and first <= d <= last]
        tried = [a for a in answers if mine(str(a.get("id", ""))[3:]) and any(first <= str(t.get("on") or (a.get("made") or {}).get("on") or "") <= last for t in (a.get("tries") or [{}]))]
        usd = round(sum(float(((pay.get("days") or {}).get(d) or {}).get("visitors" if kind == "people" else "list") or 0) for d in days), 6)
        have_money = any(d in (pay.get("days") or {}) for d in days)
        out[kind] = {"came": len(came), "published": len(pub), "days_to_publish_median": statistics.median(waits) if waits else None,
                     "tries_median": statistics.median(tries) if tries else None, "usd": usd if have_money else None,
                     "usd_per_published": (round(usd / len(pub), 4) if pub else None) if have_money else None}
        if kind == "people":   # of every question people sent so far, how many have a published answer now
            allp = [i for i in added if people(i)]; done = {a["id"][3:] for a in answers if a.get("status") == "published"}
            out[kind]["all_sent_so_far"] = len(allp); out[kind]["all_published_so_far"] = sum(1 for i in allp if i in done)
            out[kind]["completion_rate_so_far"] = round(out[kind]["all_published_so_far"] / len(allp), 3) if allp else None
    out["tests_usd"] = round(sum(float(((pay.get("days") or {}).get(d) or {}).get("exam") or 0) for d in days), 6)
    return out


def main(argv):
    change = argv[argv.index("--change") + 1] if "--change" in argv else "2026-12-02"
    n = int(argv[argv.index("--days") + 1]) if "--days" in argv else 7
    today = datetime.date.today().isoformat()
    c = datetime.date.fromisoformat(change)
    before = days_between((c - datetime.timedelta(days=n)).isoformat(), (c - datetime.timedelta(days=1)).isoformat())
    after = days_between(change, min(today, (c + datetime.timedelta(days=n - 1)).isoformat())) if today >= change else []
    counts = (rj("data", "auto", "instant", "counts.json", default={}) or {}).get("days") or {}
    wanted = (rj("data", "auto", "wanted-auto.json", default={}) or {}).get("items") or []
    answers = [x for x in (rj(pathlib.Path(f).relative_to(ROOT)) for f in sorted(glob.glob(str(ROOT / "data" / "auto" / "answers" / "au_*.json")))) if isinstance(x, dict)]
    pay = (rj("data", "auto", "lane", "usage.json", default={}) or {}).get("openrouter_pay") or {}
    res = {"_note": "scripts/editor/metrics.py (decision 55): the measures before and after the change, counted from the records; nothing estimated.", "made": today, "change": change,
           "before": {"days": [before[0], before[-1]], "instant": instant(before, counts), "lane": lane(before, wanted, answers, pay)}}
    if after: res["after"] = {"days": [after[0], after[-1]], "instant": instant(after, counts), "lane": lane(after, wanted, answers, pay)}
    OUT.parent.mkdir(parents=True, exist_ok=True); json.dump(res, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(OUT, "a").write("\n")
    for side in ("before", "after"):
        if side not in res: print(f"{side}: the change is not live yet"); continue
        r = res[side]; i = r["instant"]; p = r["lane"]["people"]; li = r["lane"]["list"]
        print(f"{side} ({r['days'][0]} to {r['days'][1]}):")
        print("  short answers at once: " + ("no record" if not i.get("days_with_records") else f"{i['answered']} given of {i['asked']} asked ({(i['rate'] or 0) * 100:.0f}%), {i['from_the_edge']} from the edge; reply {i['avg_reply_s']} s on average, a new answer {i['avg_new_answer_s']} s; ${i['usd']:.4f}, ${i['usd_per_answer'] or 0:.4f} an answer; none: {i['none']}"))
        print(f"  questions people sent: {p['came']} came, {p['published']} published (median {p['days_to_publish_median']} days, {p['tries_median']} tries); ${p['usd'] if p['usd'] is not None else 'no record'} spent, ${p['usd_per_published'] if p['usd_per_published'] is not None else '-'} a published answer; of all sent so far {p['all_published_so_far']} of {p['all_sent_so_far']} published ({(p['completion_rate_so_far'] or 0) * 100:.0f}%)")
        print(f"  the lane's own list: {li['published']} published; ${li['usd'] if li['usd'] is not None else 'no record'} spent, ${li['usd_per_published'] if li['usd_per_published'] is not None else '-'} a published answer; tests ${r['lane']['tests_usd']:.4f}")


if __name__ == "__main__":
    main(sys.argv[1:])
