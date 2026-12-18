#!/usr/bin/env python3
"""h32 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h32/editor-full-D.md
to the answers of writers 1457 and 1458 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h32"
DATE = "2026-12-18"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (path, {field: [(old, new)]}, changelog)
C = {
 "cl_benzo_empower_older_stop": (INC / "v65_w1457.json", {
   "statement": [("92 of 261 (35 in 100, editors' calculation) had stopped", "92 of 261 (35.2%) had stopped"),
                 ("Withdrawal symptoms during stopping were reported by 31 of 261 (11.9%).",
                  "Withdrawal symptoms were reported by 31 of all 261 (11.9%), a share of everyone who got the booklet, whether or not they stopped or cut down; the paper does not give the share among those who did.")],
   "plain": [("About 12 in 100 had withdrawal symptoms while stopping.",
              "About 12 in 100 of all 261 reported withdrawal symptoms; the study does not say how many of those who actually stopped had them.")]},
   "Editor's full read: the withdrawal figure (31 of 261) is a share of everyone who got the booklet, not of those who stopped, which the paper does not give (statement, plain, a how-point); the 35.2% is the paper's own figure, not an editors' calculation."),
 "cl_gen_immigrant_drug_deaths": (INC / "v65_w1457.json", {
   "statement": [("about 40 in 100 of all such assessments in Sweden in those years",
                  "about 40 in 100 of all people given this assessment in Sweden in those years")],
   "plain": [("died a drug-related death at well under half the rate", "died a drug-related death at under half the rate")]},
   "Editor's full read: the comparison group is named as people born in Sweden to Swedish-born parents, not all Swedish-born people (short answer, a how-point, two cards); the lower rate for Swedish-born people with a parent from outside the Nordic countries is said to appear only after adjustment, as their crude share was the same (a how-point; Table 2); the 40 in 100 is of people assessed, not of assessments; 'under half', not 'well under half' (plain)."),
 "cl_gen_anticholinergic_dementia": (INC / "v65_w1457.json", {},
   "Editor's full read: the short answer now says that a link was found and a cause is not shown, instead of 'Possibly', which answered the question beside the point; 'prescribed the most', as the paper measures total amount prescribed, not the number of prescriptions."),
 "cl_gen_welfare_payday_timing": (INC / "v65_w1458.json", {
   "plain": [("Not without harm, in the one trial that tested it.", "Not without harm, in one trial that tested it.")]},
   "Editor's full read: the plain no longer calls this the only trial of its kind (one paper's account is not a statement about all research); the short answer names the violence as reports of being robbed, threatened or attacked, not 'violence', which could read as violence done by participants."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1457_simple.json": {
  "cl_benzo_empower_older_stop": {
    "how": [(1, "About 12 in 100 had withdrawal symptoms while stopping.",
             "Of all 261, about 12 in 100 reported withdrawal symptoms; how many of those who actually stopped had them is not given.")]},
  "cl_gen_immigrant_drug_deaths": {
    "short": "Not for those born outside the Nordic countries. In a Swedish study, allowing for other differences, their drug-death rate was under half that of Swedish-born people with Swedish-born parents.",
    "how": [(0, "People born in Sweden with a parent from outside the Nordic countries also had under half the rate.",
             "People born in Sweden with a parent from outside the Nordic countries also had under half the rate, but only once the same differences were allowed for; before that, their share was the same, 2.5 in 100."),
            (1, "against 2.5 in 100 of Swedish-born people.", "against 2.5 in 100 of Swedish-born people with Swedish-born parents.")]},
  "cl_gen_anticholinergic_dementia": {
    "short": "Linked, yes; cause unproven. In England, people 55 and older prescribed the most strongly anticholinergic medicines had about 1.5 times the odds of dementia of people prescribed none."},
 },
 "w1458_simple.json": {
  "cl_gen_welfare_payday_timing": {
    "short": "Possibly, with a catch. In a Vancouver trial, own-day pay lowered the odds of payday rises in drug use, but one group was likelier to report robbery, threats or attacks."},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)})]
TF = {
 "w1457_simple.json": [
  ("general", "In a Swedish study of people with substance problems, those born outside the Nordic countries had a higher drug-death rate than Swedish-born people.",
   {"statement": ("a higher drug-death rate than Swedish-born people.", "a higher drug-death rate than Swedish-born people with Swedish-born parents.")}),
  ("general", "In a Swedish study of people with substance problems, before any adjustment, fewer of those born outside the Nordic countries died an alcohol-related death during the study than Swedish-born people.",
   {"statement": ("died an alcohol-related death during the study than Swedish-born people.", "died an alcohol-related death during the study than Swedish-born people with Swedish-born parents.")}),
 ],
}

out = {}
for cid, (p, fields, log) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
