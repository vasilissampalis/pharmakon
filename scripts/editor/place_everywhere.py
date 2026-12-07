#!/usr/bin/env python3
"""place_everywhere.py [--dry]: every answer with plain lines stands as a question on EVERY page its lines name.

His words of 7 December 2026, 22:17: "they should not only appear on myth or fact questions or pharmakon insight but the actual
site too. everything must be there ... in whichever page of the website that information is relevant". The plain lines
(data/site/simple.json, claims.<id>.pages) say which pages an answer bears on; data/site/questions.json lists the questions
each page shows. Until 7 December v65_publish placed a question on its first page only. This adds it on every other named page,
under the topic it already has elsewhere (else "Myths and facts"), in the wording of its lines (q). Nothing is removed and no
answer's text changes. Prints what it adds; --dry writes nothing.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
QF, SF = ROOT / "data/site/questions.json", ROOT / "data/site/simple.json"
Q = json.load(open(QF, encoding="utf-8")); S = json.load(open(SF, encoding="utf-8"))
pages_known = set(k for k in Q if k != "_note")
added = []
for cid, e in (S.get("claims") or {}).items():
    q = e.get("q"); pages = e.get("pages") or []
    if not q or not pages: continue
    topic = next((g["topic"] for p in pages if p in Q for g in Q[p] if any(it[0] == cid for it in g["items"])), "Myths and facts")
    for p in pages:
        groups = Q.setdefault(p, [])
        if any(it[0] == cid for g in groups for it in g["items"]): continue
        g = next((g for g in groups if g.get("topic") == topic), None)
        if not g: g = {"topic": topic, "items": []}; groups.append(g)
        g["items"].append([cid, q]); added.append(f"{p}: {cid} ({topic})" + ("" if p in pages_known else "  [new page key]"))
print("\n".join(added) or "nothing to add"); print(len(added), "placed")
if "--dry" not in sys.argv and added:
    QF.write_text(json.dumps(Q, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
