#!/usr/bin/env python3
"""v65_anchorcheck.py FILE [FILE ...] --text TEXTDIR [--all] [--json OUT]

The lean pipeline's mechanical anchor check (decision 65), zero tokens. FILE: staged claims (a JSON list of claims) or a
claim_patch.py patch file (its evidence_add anchors). For every anchor not yet checked by a second reader (or every anchor
with --all):
- `locate` (the locating words; not shown on the site) present, at most 15 words, and found on the page(s) the anchor cites (exact, or near: 85% of its words in order);
- every number of `extracted` (before "editors'") on those pages (the rule of scripts/check_anchor_numbers.py);
- the cited page has text prepared (v65_prep.py).
Exit 1 when anything fails; the writer fixes and runs it again. --json writes the per-anchor results (used by v65_packets.py).
"""
import sys, json, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v65_lib as L

a = sys.argv[1:]
if "--text" not in a: sys.exit(__doc__)
textdir = a[a.index("--text") + 1]
outj = a[a.index("--json") + 1] if "--json" in a else None
files = [x for i, x in enumerate(a) if not x.startswith("--") and a[i - 1] not in ("--text", "--json")]
every = "--all" in a


def anchors_of(path):
    d = json.load(open(path, encoding="utf-8"))
    if d and isinstance(d, list) and "evidence" in d[0]:
        for c in d:
            for i, e in enumerate(c["evidence"]):
                yield c["id"], i, e
    else:  # a patch file: new anchors are appended after the claim's existing ones; index -1 means "new, not yet placed"
        for p in d:
            for j, e in enumerate(p.get("evidence_add", [])):
                yield p["claim"], f"new{j}", e


res, bad = [], 0
for f in files:
    for cid, i, e in anchors_of(f):
        if not every and e.get("anchor_status") in ("ai-checked", "senior-verified"): continue
        r = {"file": f, "claim": cid, "index": i, "reference": e["reference"], "page": e.get("page", ""), "problems": []}
        q = (e.get("locate") or e.get("quote") or "").strip()   # the locating words (decision 65); an older anchor's quote
        pages = L.page_texts(textdir, e["reference"], e.get("page", ""))
        if not pages:
            r["problems"].append(f"no page text for {e['reference']} {e.get('page')} (prepared? page numbering 'p. N' or 'PDF p. N'?)")
        if not q:
            r["problems"].append("no locate (the exact words on the page)")
        elif len(q.split()) > 15:
            r["problems"].append(f"locate of {len(q.split())} words (at most 15)")
        if q and pages:
            found = None
            for n, t, lt in pages:
                for txt in (t, lt):
                    m = L.find_quote(q, txt)
                    if m[0] == "exact" or (m[0] == "near" and not found):
                        found = (m[0], n)
                    if found and found[0] == "exact": break
                if found and found[0] == "exact": break
            r["quote"] = found[0] if found else "missing"
            if found: r["quote_page"] = found[1]
            if not found: r["problems"].append("quote not found on the cited page(s)")
        if pages:
            hay = " ".join(t + " " + lt for _, t, lt in pages)
            miss = L.missing_numbers(e.get("extracted", ""), hay)
            if miss: r["problems"].append("numbers not on the cited page(s): " + ", ".join(miss))
        bad += bool(r["problems"])
        res.append(r)
        flag = "OK  " if not r["problems"] else "FIX "
        if r["problems"] or "--quiet" not in a:
            print(f"{flag}{cid}[{i}] {e['reference']} {e.get('page', '')}: " + ("; ".join(r["problems"]) or f"quote {r.get('quote')}"))
print(f"\n{len(res)} anchors, {bad} to fix")
if outj: pathlib.Path(outj).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(1 if bad else 0)
