#!/usr/bin/env python3 -I
"""apply_reader822.py: the 25 first-aid and home-test lines whose official anchors carried only a part (reader 818), with the official
anchors reader 821 found and reader 822 checked at the source (29 November 2026, the sources rule).

The editor's decisions on reader 822's verdicts:
- a line 822 calls ok stands in the wording 822 gives (its own, or reader 821's: "lie down if it is safe" for "sit or lie down";
  no caffeine where no official page names it for that drug; "somewhere quiet and safe" for "somewhere comfortable");
- "Move somewhere quiet and sit down" (opioids) is cut to "Move somewhere quiet.": no official page says to sit;
- "Don't take more" STAYS in the six lines where reader 822 would cut it. It rests on Ireland's health service, which says on its page
  for each of these drugs that a person can "stop if you get an effect you did not expect or do not want". Reader 822 marked that
  anchor "partly", because the page says it within its advice to start with a small amount; the editor reads it as carrying the line
  for a person who feels unwell, which is an effect they do not want. The anchor is kept as "partly", with this said beside it;
- an anchor that is another publisher's text (MedlinePlus: A.D.A.M.) is not added.
    python3 -I scripts/editor/apply_reader822.py [--dry]
"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/verification/sources-rule-2026-11-29"
P = ROOT / "data/site/stay-safer.json"
r21 = json.load(open(D / "out_reader821.json", encoding="utf-8")); r22 = json.load(open(D / "out_reader822.json", encoding="utf-8"))
l21 = {x["id"]: x for x in r21["lines"]}; check = {a["n"]: a for a in r22["anchors"]}
S = "stay-safer/signs/"
KEEP_MORE = {S + "Opioids/self[1]": None, S + "Stimulants/self[5]": None, S + "Entactogens/self[5]": None, S + "Dissociatives/self[5]": None, S + "Classic psychedelics/self[5]": None,
             S + "Inhalants/self[4]": "821"}     # None: the line as it was; "821": reader 821's wording (no caffeine)
EDITOR = ("The editor kept “Don’t take more”: Ireland's health service says on its page for this kind of drug that a person can “stop if you get an effect you did not expect or do not want”; "
          "reader 822 marked that anchor partly, because the page says it within its advice to start with a small amount")
d = json.load(open(P, encoding="utf-8"))

def find(i):
    m = re.match(r"^stay-safer/(.+)\[(\d+)\]$", i); node = d
    for k in m.group(1).split("/"): node = node[k]
    return node[int(m.group(2))]

changed = added = 0
for l in r22["lines"]:
    i = l["id"]; line = find(i); was = line["line"]
    now = (was if KEEP_MORE[i] is None else l21[i]["line_now"]) if i in KEEP_MORE else l["line"]
    have = {(a.get("url"), a.get("quote")) for a in line.get("anchors") or []}
    for n, a in enumerate(r21["anchors"]):
        c = check.get(n)
        if i not in (a.get("serves") or []) or not c or c["check"] not in ("confirmed", "partly") or (a["url"], a["quote"]) in have: continue
        x = {"publisher": a["publisher"], "title": a["title"], "url": a["url"], "where": a.get("where") or "", "quote": a["quote"], "read_on": a.get("read_on") or "2026-11-29", "via": a.get("read_how") or "WebFetch",
             "check": c["check"], "checked_by": "AI reader 822 (second reader)", "checked_on": "2026-11-29"}
        if c["check"] == "partly": x["check_note"] = str(c.get("note") or "")[:400]
        line.setdefault("anchors", []).append(x); have.add((a["url"], a["quote"])); added += 1
    note = "Read again on 29 November 2026 against official sources only (the sources rule; readers 818, 821 and 822)" + ("" if now == was else ". Was: " + was) + (". " + EDITOR if i in KEEP_MORE else "")
    line["line"] = now; line["line_check"] = {"by": "AI reader 822 (second reader)" + ("; the editor" if i in KEEP_MORE else ""), "on": "2026-11-29", "ok": True, "note": note}
    if now != was: changed += 1; print("now:", i.replace("stay-safer/", ""), "|", now)
if "--dry" not in sys.argv:
    json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(P, "a", encoding="utf-8").write("\n")
print(len(r22["lines"]), "lines read again;", changed, "reworded;", added, "official anchors added")
