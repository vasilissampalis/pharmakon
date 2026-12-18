#!/usr/bin/env python3
"""h30 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h30/editor-full-A.md
to the answers of writers 1351 and 1352, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h30"
DATE = "2026-12-18"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, changelog)
C = {
 "cl_gen_antidepressant_warnings_youth": ("v65_w1351.json", {
   "statement": [("In the second year after the warnings, antidepressant use was 31.0% lower",
                  "In the second year after the warnings (the authors' estimate for the last quarter of 2006), antidepressant use was 31.0% lower")],
   "magnitude": [("Second year after the warnings, against expected (Table 2):",
                  "Second year after the warnings (last quarter of 2006), against expected (Table 2):")],
   "plain": [("about twice as often as those on dummy pills, as the paper describes.",
              "about twice as often as those on dummy pills, as the paper describes, though those trials were not designed to measure this and most such events were thoughts, not attempts.")]},
   "Editor's full read: the second-year figures are dated as the authors estimate them (last quarter of 2006; anchor 2); the plain keeps the paper's hedge on the trials behind the warnings (not designed to measure suicidality, mostly thoughts; anchor 9); the short answer cut to 29 words."),
 "cl_opi_appointment_time": ("v65_w1351.json", {
   "statement": [("The authors call the effect modest, small next to the wide differences between doctors, hospitals and regions,",
                  "The authors call the 1.3-point difference modest but similar in size to the nationwide fall in first opioid prescribing from 2012 to 2017, and small next to the wide differences between doctors, hospitals and regions,")]},
   "Editor's full read: the authors' own weighing of the size is given whole (modest, but similar to the national fall from 2012 to 2017; anchor 6); the short answer is hedged ('Perhaps not only'), as the paper's 'these findings suggest' and its 'should not be interpreted causally' ask."),
 "cl_mph_relative_age": ("v65_w1352.json", {
   "plain": [("the youngest were 27% more likely to get it.",
              "the youngest were 27% more likely to get it than the oldest."),
             ("Teachers' ratings of ADHD signs showed the age pattern; parents' ratings showed it weakly or not at all.",
              "In two of the three studies that rated ADHD signs, teachers' ratings showed the age pattern; parents' ratings showed it weakly or not at all.")]},
   "Editor's full read: the plain names the comparison for the 27% (than the oldest) and says the teachers' ratings come from two of three studies; the question cut to 11 words."),
 "cl_gen_serotonin_theory": ("v65_w1352.json", {
   "statement": [("(8 samples, many from one group, wide intervals)",
                  "(8 samples, a number of them from the same group, wide intervals)"),
                 ("it presents no data on whether antidepressants help, so it does not show that they do not.",
                  "it presents no data on whether antidepressants help, so it does not show that they do not. This answer gives no advice on starting, stopping or changing any medicine, which is a decision to make with a doctor.")],
   "plain": [("A 2022 review of 17 reviews and studies", "A review of 17 reviews and studies"),
             ("The biggest studies of the serotonin gene,", "The biggest studies of the serotonin transporter gene,"),
             ("though many of those studies came from one research group.", "though a number of those studies came from the same research group.")]},
   "Editor's full read: 'a number of' studies from the same group, as the reply says, not 'many' (statement, plain, a how-point); the gene is the serotonin transporter gene, not 'the serotonin gene' (plain, a how-point); the plain's year dropped (the answer cites the 2023 volume); the statement's limits say it gives no advice on any medicine."),
 "cl_can_daily_vs_alcohol_age": ("v65_w1352.json", {
   "grade.risk_of_bias": [("these would tend to make both figures lower, not to reverse which is larger at 19 to 30 or 55 to 65.",
                           "these would tend to make both figures lower; the paper does not test whether they could change which is larger, though the gaps at 19 to 30 and 55 to 65 are wide.")]},
   "Editor's full read: the grade note no longer states as fact that drop-out could not reverse the comparison (the paper does not test this)."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1351_simple.json": {
  "cl_gen_antidepressant_warnings_youth": {
    "short": "Not as hoped. After the 2003 US warnings, young people took fewer antidepressants, and hospital-treated poisonings with mind-altering medicines, a stand-in for suicide attempts, rose 22 to 34% above trend."},
  "cl_opi_appointment_time": {
    "short": "Perhaps not only. In 678,319 US primary care visits for new pain, doctors prescribed opioids at 4.0% of their first three appointments, against 5.3% of the 19th to 21st."},
 },
 "w1352_simple.json": {
  "cl_mph_relative_age": {
    "q": "Are the youngest in a class more often diagnosed with ADHD?"},
  "cl_gen_serotonin_theory": {
    "how": [(0, "The two biggest studies of the serotonin gene,", "The two biggest studies of the serotonin transporter gene,"),
            (2, "though many came from one group.", "though a number came from the same group.")]},
 },
}

out = {}
for cid, (fn, fields, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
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

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
