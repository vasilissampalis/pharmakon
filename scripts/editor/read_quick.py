"""read_quick.py [--all] [--read DAY ID ...] [--hold ID WHY]: the short answers written ahead for the questions on our list
(data/auto/quick/quick.json; docs/AUTOMATION.md, decision 52), for the editor's reading. NOTHING of them is shown before the editor has
read it: the build shows an entry only with "read": a day, and never with "hold".
    (no argument)            prints every answer not yet read or held: our question, each sentence, its source and the source's own words
    --read 2026-11-29 ID...  marks these answers as read on that day (they are shown from the next build); with ALL in place of the IDs:
                             every answer printed in this call that is not held
    --hold ID "why"          holds one answer, with why (it is not shown; the next writing of it starts from nothing)
    --all                    prints the read and the held ones too
The editor reads each sentence against its source's own words and, where the words shown do not carry it, at the source itself."""
import json, sys
P = "data/auto/quick/quick.json"
try: doc = json.load(open(P, encoding="utf-8"))
except (OSError, ValueError): sys.exit("read_quick: nothing has been written ahead yet (" + P + " is not there)")
a = sys.argv[1:]; made = doc.get("made") or {}; changed = False
if "--hold" in a:
    i = a.index("--hold"); k, why = a[i + 1], a[i + 2]
    if k not in made: sys.exit("read_quick: no such answer: " + k)
    made[k]["hold"] = why.strip()[:300]; made[k].pop("read", None); changed = True
printed = []
if "--quiet" not in a:
    for k, e in made.items():
        if (e.get("read") or e.get("hold")) and "--all" not in a: continue
        printed.append(k); A = e.get("a") or {}; refs = A.get("refs") or []
        print("=" * 110); print(f"{k} | {e.get('q')} | {'complete' if A.get('complete') else 'a part of the question'} | made {e.get('on')}" + (f" | read {e['read']}" if e.get("read") else "") + (f" | HELD: {e['hold']}" if e.get("hold") else ""))
        for l in A.get("lines") or []:
            r = refs[l.get("r") or 0] if refs else {}
            if r.get("k") == "checked":   # (2.34) a checked answer of ours, with the papers under the part the sentence rests on: read the sentence against that answer
                print("  -", l.get("t")); print("      [checked answer " + str(r.get("id")) + ": " + str(r.get("q")) + " | " + "; ".join(f"{x.get('a')} {x.get('y') or ''} {x.get('u')}" for x in r.get("s") or []) + "]"); continue
            print("  -", l.get("t")); print("      [" + (r.get("chip") or " ".join(str(x) for x in (r.get("a"), r.get("y"), r.get("kind")) if x)) + " | " + (r.get("u") or ("https://doi.org/" + r["doi"] if r.get("doi") else "PMID " + str(r.get("pmid")))) + "]", l.get("q"))
if "--read" in a:
    i = a.index("--read"); day, ids = a[i + 1], [x for x in a[i + 2:] if not x.startswith("--")]
    if ids == ["ALL"]: ids = [k for k, e in made.items() if not e.get("hold") and not e.get("read")]
    for k in ids:
        if k not in made: sys.exit("read_quick: no such answer: " + k)
        if not made[k].get("hold"): made[k]["read"] = day; changed = True
if changed: json.dump(doc, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(P, "a", encoding="utf-8").write("\n")
n = lambda f: sum(1 for e in made.values() if f(e))
print(f"\n{len(printed)} printed; of {len(made)} written ahead: {n(lambda e: e.get('read') and not e.get('hold'))} read (shown), {n(lambda e: e.get('hold'))} held, {n(lambda e: not e.get('read') and not e.get('hold'))} wait for the editor; {len(doc.get('tried') or {})} could not be written")
