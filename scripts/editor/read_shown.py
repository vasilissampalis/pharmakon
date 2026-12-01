"""read_shown.py [--all] [--read DAY] [--wrong KEY WHY]: what the server wrote at once and showed (data/auto/instant/shown.json; decision 50),
for the editor's reading. Prints each answer not yet read: its sentences, each with its source and that source's own words.
    --read 2026-11-30      marks everything printed as read on that day
    --wrong KEY "why"      marks one answer as wrong, with why (it then becomes a rule of the server's gates and a line of its tests: the editor's work)
    --all                  prints the read ones too
A record holds our sentences and their sources only; no question was ever kept."""
import json, sys
P = "data/auto/instant/shown.json"
try: doc = json.load(open(P, encoding="utf-8"))
except (OSError, ValueError): sys.exit("read_shown: nothing has been written at once yet (" + P + " is not there)")
a = sys.argv[1:]; shown = doc.get("shown") or {}; changed = False
if "--wrong" in a:
    k, why = a[a.index("--wrong") + 1], a[a.index("--wrong") + 2]
    if k not in shown: sys.exit("read_shown: no such answer: " + k)
    shown[k]["wrong"] = why.strip()[:300]; changed = True
printed = []
for k, r in shown.items():
    if r.get("read") and "--all" not in a: continue
    printed.append(k)
    print("=" * 100); print(k, "| complete" if r.get("complete") else "| a part of the question", "|", " + ".join(r.get("by") or []), "| read " + r["read"] if r.get("read") else "", "| WRONG: " + r["wrong"] if r.get("wrong") else "")
    for l in r.get("lines") or []:
        ref = (r.get("refs") or [{}])[l.get("r") or 0] if (r.get("refs") or []) else {}
        if ref.get("k") == "checked":   # (2.34) a checked answer of ours, with the papers under the part the sentence rests on: read the sentence against that answer
            print("  -", l.get("t")); print("      [checked answer " + str(ref.get("id")) + ": " + str(ref.get("q")) + " | " + "; ".join(f"{x.get('a')} {x.get('y') or ''} {x.get('u')}" for x in ref.get("s") or []) + "]"); continue
        print("  -", l.get("t")); print("      [" + (ref.get("chip") or " ".join(x for x in (ref.get("a"), ref.get("y")) if x)) + " | " + (ref.get("u") or ("https://doi.org/" + ref["doi"] if ref.get("doi") else "")) + "]", l.get("q"))
if "--read" in a:
    day = a[a.index("--read") + 1]
    for k in printed: shown[k].setdefault("read", day); changed = True
if changed: json.dump(doc, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(P, "a", encoding="utf-8").write("\n")
print(f"\n{len(printed)} printed of {len(shown)} kept; {sum(1 for r in shown.values() if r.get('wrong'))} marked wrong")
