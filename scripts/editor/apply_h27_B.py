#!/usr/bin/env python3
"""h27 editor's full read, group B (17 December 2026): apply the fixes in data/verification/v65/h27/editor-full-B.md
to six answers (w1204: three; w1205: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h27"
DATE = "2026-12-17"; WHO = "AI reader (v65 editor's full read B)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog)
C = {
 "cl_gen_cash_homeless_temptation_goods": ("v65_w1204.json", {
   "statement": [("who had been homeless for less than 2 years, recruited from 22 shelters and selected for",
                  "who had been homeless for less than 2 years, screened in 22 shelters and selected for")],
   "plain": [("no strings attached, and 65 others got nothing.", "no strings attached, and 65 others got no cash.")]},
   [], "Editor's full read: 22 shelters named as where people were screened (those enrolled came from 21); the 65 others 'got no cash', not 'nothing' (19 of them had workshops and coaching)."),
 "cl_alc_managed_alcohol_housing": ("v65_w1204.json", {
   "statement": [("and staff described the program's goals as lessening the load on community services and a better quality of life,",
                  "and one staff member described the program's only goals as lessening the load on community services and a better quality of life,")],
   "plain": [("a place to live, meals and care, and serve them alcohol through the day, so they do not have to drink on the street or turn to things like hairspray or mouthwash.",
              "a place to live, meals and care, and regular servings of alcohol, meant to steady their drinking and to replace more dangerous drinks like hairspray or mouthwash.")]},
   [anchor("pauly_2016", "sc_pauly_2016", "Background, 1st paragraph",
           "to stabilize drinking patterns and to replace more hazardous nonbeverage alcohol",
           "The authors describe managed alcohol programs as providing beverage alcohol of known quality at regular intervals to stabilize drinking patterns and to replace more hazardous nonbeverage alcohol.",
           "supports", "PMC HTML full text, PMC4860766 (all sections, tables and notes; figures and supplements are not in the text and were not read)")],
   "Editor's full read: the plain gives the programme's purpose as the authors word it (to steady drinking and replace more dangerous drinks; new anchor, Background, 1st paragraph), not as an effect, and no longer says when alcohol is served; the goals and 'still progress' credited to one staff member."),
 "cl_gen_child_removal_overdose": ("v65_w1204.json", {
   "plain": [("A Vancouver study followed 696 mothers facing poverty, sex work or HIV from 2010 to 2018.",
              "A Vancouver study followed 696 mothers in sex work or living with HIV from 2010 to 2018."),
             ("had about one and a half times the odds of reporting a recent overdose,",
              "had about one and a half times the odds of reporting a recent overdose of mothers who had not,")]},
   [], "Editor's full read: the short answer and the plain name the comparison (mothers who had not had a child taken); the plain names the two cohorts (sex work, HIV) instead of 'facing poverty'."),
 "cl_ket_reduces_drug_pull": ("v65_w1205.json", {
   "statement": [("2 of 10 people who got ketamine first stayed off cocaine during follow-up,",
                  "2 of 10 people who got ketamine first stayed off cocaine during the two weeks of follow-up,")],
   "plain": [("had less urge to drink and enjoyed beer less 10 days later,", "had less urge to drink and enjoyed beer less a week later,"),
             ("In daily life the drop in cocaine use faded within days; 2 of 10 stayed off cocaine after ketamine, none after the comparison.",
              "In daily life, ketamine cut cocaine use more than the sedative at first, but after several days the two no longer differed; over two weeks, 2 of 10 stayed off cocaine after ketamine, none after the comparison.")]},
   [], "Editor's full read: in daily life it was ketamine's lead over midazolam that faded after several days, not the drop in use (plain, how and two cards); the drinking measures are a week after the infusion, not 10 days (plain, how and two cards); 'stayed off cocaine' given its two weeks."),
 "cl_gen_ibogaine_veterans": ("v65_w1205.json", {
   "statement": [("processing speed and executive function improved and no test got worse;",
                  "processing speed and executive function improved and, by the authors' reading, no area declined (reactions slowed slightly as accuracy rose, which they read as less impulsivity);")],
   "plain": [("Thinking tests improved or stayed the same.",
              "Thinking tests mostly improved; reactions got slightly slower but more accurate, which the authors read as less impulsive."),
             ("these were fit men who chose the treatment and expected it to help,",
              "these were fit men who chose the treatment and may have expected it to help,")]},
   [anchor("cherian_2024", "sc_cherian_2024", "Results > Exploratory outcomes, 3rd paragraph; Table 3, row 'CPT-3 reaction time'",
           "a weak but significant slowing of reaction time",
           "Sustained attention showed a significant improvement in accuracy (detection) at both time points (d = 0.86 to 1.05) and a weak but significant slowing of reaction time (d = 0.29 to 0.52), which the authors read as a prioritization of accuracy over speed and reduced impulsivity; Table 3 marks the slowing significant at one month (P = 0.008), not right after.",
           "qualifies", "PMC HTML full text, PMC10878970 (all sections, Tables 1 to 3; figures, extended data tables and the supplement are not in the text and were not read)")],
   "Editor's full read: 'no test got worse' and 'improved or stayed the same' replaced by the paper's slight slowing of reaction time with better accuracy, read by the authors as less impulsivity (new anchor, Results > Exploratory outcomes, 3rd paragraph); 'expected it to help' hedged ('may have'), as expectation was not measured."),
 "cl_aya_grief": ("v65_w1205.json", {
   "statement": [("grief did not change in those two months but fell after the retreat.",
                  "grief did not change between then and 15 days before it but fell after the retreat."),
                 ("one reported a lasting harm to mental health and one to social relationships at that point.",
                  "one reported a lasting harm to mental health, one to social relationships and one to spirituality at that point.")],
   "plain": [("Their grief scores fell by about a quarter in the two weeks after the retreat and were still about that low at a year",
              "Two weeks after the retreat their grief scores were about a quarter lower than before it, and still about that low at a year"),
             ("grief did not change in those two months but fell after it.",
              "grief did not change in the weeks before the retreat but fell after it.")]},
   [], "Editor's full read: the fall in grief is given from before to two weeks after the retreat, not 'in the two weeks after'; the 9-person subgroup's time span is the weeks before the retreat, not 'two months'; the lasting harm to spirituality at 12 months added; the rate line says most, not all, expected help."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how, or [(old, new)] for str fields
LINES = {
 "w1204_simple.json": {
  "cl_alc_managed_alcohol_housing": {"how": [(3, "and staff count it as progress even if someone still drinks hand sanitizer.",
                                             "and one staff member counts it as progress even if someone still drinks hand sanitizer.")]},
  "cl_gen_child_removal_overdose": {
    "short": "Not here. Of 696 Vancouver mothers in sex work or with HIV, those who had a child taken had about 1.5 times other mothers' odds of reporting a recent overdose."},
 },
 "w1205_simple.json": {
  "cl_ket_reduces_drug_pull": {"how": [
    (0, "wanted and enjoyed beer less and cut their drinking most over 10 days.",
        "wanted and enjoyed beer less a week later and cut their drinking most in that week."),
    (3, None, "In daily life, ketamine cut cocaine use more than the sedative at first, but not after several days. Over two weeks, two of ten stayed off cocaine after ketamine; none after the comparison.")]},
  "cl_gen_ibogaine_veterans": {"rate": [("of fit men who chose the treatment and expected it to help,",
                                         "of fit men who chose the treatment and may have expected it to help,")]},
  "cl_aya_grief": {
    "how": [(1, "Grief scores fell by about a quarter in the two weeks after and stayed about that low at a year",
                "Two weeks after, grief scores were about a quarter lower than before, and stayed about that low at a year"),
            (2, "grief did not change in those two months but fell after the retreat.",
                "grief did not change in the weeks before the retreat but fell after it.")],
    "rate": [("people who chose a retreat and hoped it would help,", "people who chose a retreat, most of whom expected it to help,")]},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim (all pages) whose field holds old;
# at least one card must match
TF = {
 "w1205_simple.json": [
  ("cl_ket_reduces_drug_pull", "why", "It was a lab test, and the drop in daily use faded within days.",
   "It was a lab test, and in daily life ketamine's edge over the comparison faded after several days."),
  ("cl_ket_reduces_drug_pull", "why", "Drinking fell most when ketamine followed recalling drinking memories, over 10 days.",
   "Drinking fell most in the week after, when ketamine followed recalling drinking memories."),
  ("cl_ket_reduces_drug_pull", "statement", "cut their drinking most over the next 10 days.", "cut their drinking most in the week after."),
  ("cl_ket_reduces_drug_pull", "why", "The drop in daily cocaine use faded within days. Two of ten stayed off cocaine after ketamine.",
   "Ketamine's edge over a comparison drug in daily cocaine use faded after several days. Two of ten stayed off cocaine over two weeks after ketamine."),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn in set(LINES) | set(TF):
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            elif f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for cid, f, o, n in TF.get(fn, []):
        hits = 0
        for page, items in d["tf"].items():
            for it in items:
                if it.get("claim") == cid and o in it[f]:
                    it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if not hits: sys.exit(f"tf {cid}.{f}: no card holds {o[:60]!r}")
        print("card", cid, f, hits)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
