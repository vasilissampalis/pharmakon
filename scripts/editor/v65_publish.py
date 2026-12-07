#!/usr/bin/env python3
"""v65_publish.py BATCH --writers N[,N] --claims id[,id] [--dry]

The site side of a v65 batch, after the checks are applied and the claims and cards merged (merge_cards.py, merge_claims.py):
for each named claim whose anchors are all checked by a second reader,
- its plain lines (w<N>_simple.json) go into data/site/simple.json with v = the claim's current version (the editor's
  `topic` and `myth_section` keys are not copied);
- its myth-or-fact cards go onto every page they are keyed by (already checked in the same pass, so straight onto the site,
  with v; a card with the same statement for the same claim is replaced);
- it is placed in data/site/questions.json on EVERY page of its `pages` under `topic` (made if missing), in people's words (`q`);
  where it already stands on a page, its wording there becomes `q`;
- it joins the page "Drug myths, tested" (data/site/pages.json, "myths") in the section `myth_section`.
A claim with an anchor still waiting is skipped and listed.
"""
import sys, json, glob, os, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v65_lib as L, sj

a = sys.argv[1:]
if "--writers" not in a or "--claims" not in a: sys.exit(__doc__)
batch = a[0]; writers = a[a.index("--writers") + 1].split(","); want = a[a.index("--claims") + 1].split(","); dry = "--dry" in a
os.chdir(L.ROOT)
D = pathlib.Path("data/verification/v65") / batch
C = {}
for f in glob.glob("data/claims/*.json"):
    for c in json.load(open(f, encoding="utf-8")): C[c["id"]] = c
S = sj.load()
QF = pathlib.Path("data/site/questions.json"); Q = json.load(open(QF, encoding="utf-8"))
PF = pathlib.Path("data/site/pages.json"); PT = PF.read_text(encoding="utf-8").split("\n")
done = []
for w in writers:
    W = json.load(open(D / f"w{w}_simple.json", encoding="utf-8"))
    for cid, e in W.get("claims", {}).items():
        if cid not in want: continue
        c = C.get(cid)
        if not c: print("!! not merged:", cid); continue
        wait = [i for i, x in enumerate(c["evidence"]) if x["anchor_status"] not in ("ai-checked", "senior-verified")]
        if wait: print("!! anchors still waiting:", cid, wait); continue
        line = {k: v for k, v in e.items() if k not in ("topic", "myth_section")}
        line["v"] = c["version"]
        S["claims"][cid] = {"v": c["version"], **{k: v for k, v in line.items() if k != "v"}}
        n_tf = 0
        for page, items in W.get("tf", {}).items():
            for it in items:
                if it["claim"] != cid: continue
                card = {"claim": cid, "statement": it["statement"], "answer": it["answer"], "v": c["version"], "why": it["why"]}
                lst = S["tf"].setdefault(page, [])
                j = next((k for k, x in enumerate(lst) if x.get("claim") == cid and x.get("statement") == it["statement"]), None)
                if j is None: lst.append(card)
                else: lst[j] = card
                n_tf += 1
        # on EVERY page the answer bears on (his words of 7 December 2026, 22:17: "everything must be there ... in whichever page of the
        # website that information is relevant"), not only the first; a question already placed gets the answer's current wording
        home = e["pages"][0]; topic = e.get("topic") or "Myths and facts"
        for page in e["pages"]:
            groups = Q.setdefault(page, [])
            had = [it for g in groups for it in g["items"] if it[0] == cid]
            for it in had: it[1] = e["q"]
            if not had:
                g = next((g for g in groups if g.get("topic") == topic), None)
                if not g: g = {"topic": topic, "items": []}; groups.append(g)
                g["items"].append([cid, e["q"]])
        sec = e.get("myth_section")
        if sec:   # pages.json keeps one section per line: that line is edited in place, the rest of the file untouched
            ln = next((i for i, x in enumerate(PT) if f'"id": "{sec}"' in x), None)
            if ln is None: print("!! no myths section", sec, "for", cid)
            elif f'"{cid}"' not in PT[ln]:
                PT[ln] = re.sub(r'("ids": \[[^\]]*)\]', lambda m: m.group(1) + f', "{cid}"]', PT[ln], count=1)
        done.append(f"{cid} v{c['version']}: lines, {n_tf} cards, {'+'.join(e['pages'])} / {topic}, myths {sec or '-'}")
print("\n".join(done) or "nothing published")
if not dry and done:
    sj.save(S)
    QF.write_text(json.dumps(Q, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    json.loads("\n".join(PT)); PF.write_text("\n".join(PT), encoding="utf-8")
