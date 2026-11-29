#!/usr/bin/env python3 -I
"""apply_reader820.py: put back the home-test and first-aid lines that were left out on 29 November 2026 (the sources rule), each with the
official anchors reader 819 found and reader 820 confirmed at the source, in the wording those anchors carry.

The editor's decisions (29 November 2026), on reader 820's notes "for the editor":
- put back, in reader 820's wording, every line it called ok, EXCEPT where the line would say under "Home tests" what only a forensic
  laboratory's internal procedure says (ketamine: the DC laboratory's Janovsky test, another test than the line named; psilocybin, two lines:
  the DC procedure alone carries them; amphetamine: a manual for laboratories, with a test no quote calls a home test), the second cannabis
  line (a general sentence about home kits, nothing about cannabis), and 2C-B (one table cell read by position: the table itself is looked at first);
- the DC laboratory's procedure is used for no line (it is the document that contradicts the EU agency on cocaine): a line carried without it stands without it;
- cocaine: the first sentence only (cobalt thiocyanate, blue). "Marquis gives no colour" stays out while two official sources disagree;
- MDMA's third line: "In Europe" in front, as the EU agency's page is about European drug checking services.
    python3 -I scripts/editor/apply_reader820.py [--dry]
"""
import json, re, sys
from pathlib import Path
from urllib.parse import urlsplit
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data/verification/sources-rule-2026-11-29"
P = ROOT / "data/site/stay-safer.json"
r19 = {x["id"]: x for x in json.load(open(D / "out_reader819.json", encoding="utf-8"))["lines"]}
r20 = json.load(open(D / "out_reader820.json", encoding="utf-8"))
checks = {}
for a in r20["anchors"]: checks.setdefault(a["id"], {})[(a["url"], a["quote"])] = a
SS = "stay-safer/"
OUT = {SS + "tests/drugs/ketamine[0]": "a forensic laboratory's own procedure, and another test than the line named",
       SS + "tests/drugs/psilocybin[0]": "only the DC laboratory's procedure carries it",
       SS + "tests/drugs/psilocybin[1]": "it speaks of the line before it, which stays out",
       SS + "tests/drugs/amphetamine[0]": "a manual for laboratories; no quote calls Chen's test a home test",
       SS + "tests/drugs/cannabis[1]": "a general sentence about home kits: nothing in it is about cannabis",
       SS + "tests/drugs/2c-x[0]": "one table cell read by position: the table itself is looked at first"}
LINE = {SS + "tests/drugs/cocaine[0]": "A cobalt thiocyanate colour test turns blue with cocaine.",
        SS + "tests/drugs/mdma[2]": "In Europe, synthetic cathinones are among the most common unexpected drugs found in samples sold as MDMA."}
ONLY = {SS + "tests/drugs/cocaine[0]": "cobalt thiocyanate"}     # of its anchors, the one whose quote holds these words
NOT_HOSTS = {"dfs.dc.gov"}
d = json.load(open(P, encoding="utf-8"))

def find(i):
    m = re.match(r"^stay-safer/(.+)\[(\d+)\]$", i); node = d
    for k in m.group(1).split("/"): node = node[k]
    return node[int(m.group(2))]

back = 0
for l in r20["lines"]:
    i = l["id"]
    if i in OUT: print("stays out:", i, "(" + OUT[i] + ")"); continue
    if not l.get("ok") and i not in LINE: print("stays out:", i, "(no official source confirmed)"); continue
    new = []
    for a in r19[i].get("anchors") or []:
        c = checks.get(i, {}).get((a.get("url"), a.get("quote")))
        if not c or c["check"] != "confirmed" or urlsplit(a["url"]).hostname in NOT_HOSTS: continue
        if i in ONLY and ONLY[i] not in a["quote"]: continue
        new.append({"publisher": a["publisher"], "title": a["title"], "url": a["url"], "where": a.get("where") or "", "quote": a["quote"], "read_on": a.get("read_on") or "2026-11-29", "via": a.get("read_how") or "WebFetch",
                    "check": "confirmed", "checked_by": "AI reader 820 (second reader)", "checked_on": "2026-11-29"})
    if not new: print("stays out:", i, "(no anchor left)"); continue
    line = find(i); was = line["line"]; now = LINE.get(i) or l.get("line") or was
    have = {(a.get("url"), a.get("quote")) for a in line.get("anchors") or []}
    line["anchors"] = (line.get("anchors") or []) + [a for a in new if (a["url"], a["quote"]) not in have]
    line["line"] = now
    line["line_check"] = {"by": "AI reader 820 (second reader)", "on": "2026-11-29", "ok": True,
                          "note": ("Put back on 29 November 2026 with official anchors (first reader 819, second reader 820; the sources rule)" + ("" if was == now else ", in the wording they carry. Was: " + was) + (". The editor kept the first sentence only: two official sources disagree about the Marquis test and cocaine" if "cocaine[0]" in i else ""))}
    back += 1
    print("back:", i, "|", len(new), "anchor(s) |", now)
if "--dry" not in sys.argv:
    json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(P, "a", encoding="utf-8").write("\n")
print(back, "lines put back")
