#!/usr/bin/env python3 -I
"""apply_reader818.py: cut a first-aid or home-test line to what its official anchors and papers carry (the sources rule of
29 November 2026), by reader 818's verdict. Only the ids named on the command line are changed (the editor decides which:
advice a person needs when unwell is not cut before an official source has been looked for, see BRIEF.md, reader 821).

    python3 -I scripts/editor/apply_reader818.py <id> [<id> ...]      ids as in out_reader818.json
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
P = ROOT / "data/site/stay-safer.json"
out = json.load(open(ROOT / "data/verification/sources-rule-2026-11-29/out_reader818.json", encoding="utf-8"))
verdict = {x["id"]: x for x in out["lines"]}
d = json.load(open(P, encoding="utf-8"))

def find(i):
    m = re.match(r"^stay-safer/(.+)\[(\d+)\]$", i)
    node = d
    for k in m.group(1).split("/"):
        node = node[k]
    return node[int(m.group(2))]

n = 0
for i in sys.argv[1:]:
    v = verdict[i]
    assert v["verdict"] == "partly" and v.get("line_now"), i
    line = find(i)
    was = line["line"]
    if was == v["line_now"]:
        continue
    line["line"] = v["line_now"]
    line["line_check"] = {"by": "AI reader 818 (second reader)", "on": "2026-11-29", "ok": True,
                          "note": "Cut on 29 November 2026 to what the official anchors and papers carry (the sources rule). Was: " + was}
    n += 1
    print(i, "\n  was:", was, "\n  now:", line["line"])
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(P, "a", encoding="utf-8").write("\n")
print(n, "lines cut")
