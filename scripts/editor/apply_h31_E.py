#!/usr/bin/env python3
"""h31 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h31/editor-full-E.md
to the answers of writers 1409 and 1410, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h31"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_WIG = "PMC full text (PMC2714682; all sections, Tables 1 to 5 and notes)"
SRC_ARC = "PMC full text PMC6125916 (Proc R Soc B), all sections read as prepared text; figures and supplementary materials not available"

BEES_STMT = [
  ("Bees did not steer clear of the pesticide: at first colonies drank",
   "Bees did not learn to steer clear of the pesticide. At first colonies drank"),
  ("tagged regular foragers at first favoured untreated food (41.99% of their visits).",
   "tagged regular foragers at first favoured untreated food (41.99% of their visits), which the authors read as an initial aversion."),
  ("act like small amounts of nicotine or caffeine in nectar.",
   "act like small amounts of nicotine or caffeine in nectar; alternatively, bees might sense them with receptors elsewhere on the body, such as the antennae or feet."),
]

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog)
C = {
 "cl_opi_pregnancy_school_skills": ("v65_w1409.json", {
   "statement": [("41% of invited women joined the cohort, so families were above average in resources;",
                  "women took part in 41% of the pregnancies invited, so, the authors write, the findings may apply mainly to families above average in resources;"),
                 ("leftover confounding, for example by other medicines, cannot be ruled out;",
                  "leftover confounding, for example by other medicines, cannot be ruled out; misreported use could have biased the results towards no difference, and children exempted from the tests (3% to 5% nationally, in special education or language training) were left out, which may have led to underestimating the associations;")],
   "plain": [("and families were better off than average,", "and families were probably better off than average,")],
   "population": [("41% of invited women took part", "women took part in 41% of the pregnancies invited")],
   "grade.risk_of_bias": [("41% participation (healthier, better-off families)", "41% participation (possibly healthier, better-off families)")],
   "grade.imprecision": [("(lower bounds −0.16 to −0.17 SD)", "(lower bounds −0.13 to −0.17 SD)")]},
   [], "Editor's full read: the better-off families are the authors' 'may be limited to' (41% took part in the pregnancies invited), not a fact, in statement, plain, population, grade and rate line; two limits that would hide a difference added from anchor 8 (misreported use biasing towards no difference; exempted children possibly leading to underestimation); the imprecision note's lower bounds corrected (English −0.13)."),
 "cl_can_legal_sales_work_injuries": ("v65_w1409.json", {
   "statement": [("found fewer workers' compensation claims and fewer non-traumatic injuries among older workers",
                  "found less receipt of workers' compensation benefits and fewer non-traumatic injuries among older workers")],
   "plain": [("found fewer injury claims among older workers after such laws.",
              "found fewer older workers receiving injury compensation after such laws.")],
   "grade.imprecision": [("from about 1% to about 20% per 100 persons", "from under 1% to about 20% per 100 persons")]},
   [], "Editor's full read: the short answer and a card no longer read the difference-in-differences estimate as states with shops having 10% more injuries than other states (a rise set against states without such laws); 'claims' is now the paper's 'benefit receipt' among older workers (statement, plain, how-point); the imprecision note's lower bound is under 1%."),
 "cl_gen_youth_programme_at_risk": ("v65_w1409.json", {
   "statement": [("mostly among young women of the first cohort, and not clearly different at 18 months;",
                  "mostly among young women of the first cohort, and not clearly different at 18 months; young women in the programme also more often reported temporary school exclusion at about 9 months (33% against 15%; adjusted odds ratio 3.65, 1.16 to 11.43), with no clear difference overall or by sex at 18 months;"),
                 ("though the authors judge confounding would have to be large to explain them fully;",
                  "though the authors judge confounding would have to be large to explain them fully, and they add that other limits (programme sites chosen for stronger tenders, self-reports, more questionnaires from those who spent longer in the programme) were likely to make the programme look better, not worse;")],
   "grade.risk_of_bias": [("(566 of 1,637 and 338 of 1,087 answered at 18 months)",
                           "(the 18-month follow-up was open only to the first two yearly cohorts: 566 of the 1,333 programme young people who completed baseline in those years answered, and 338 comparison young people)")]},
   [anchor("wiggins_2009", "Results, 4th paragraph; Table 5, row 'Temporary school exclusion in previous 6 months' (first follow-up), young women columns",
           "those participating in the YPDP were significantly more likely to report temporary exclusion from school",
           "Among young women, programme participants were significantly more likely to report temporary exclusion from school at follow-up 1: 97/294 (33%) against 31/211 (15%), adjusted OR 3.65 (1.16 to 11.43). No differences overall or by sex in temporary exclusions at follow-up 2.",
           "supports", SRC_WIG),
    anchor("wiggins_2009", "Discussion > Strengths and weaknesses of the study, 3rd paragraph",
           "likely to have biased the evaluation towards overestimating the benefits of the YPDP",
           "The authors write that other limitations were likely to have biased the evaluation towards overestimating the programme's benefits: programme agencies had won their tenders and were likely to have better capacity; outcomes relied on self-reports; and questionnaire completion was greater among participants who spent longer on the programme.",
           "qualifies", SRC_WIG)],
   "Editor's full read: young women's higher temporary school exclusion at about 9 months, a harm the authors list, added (new anchor, Results ¶4 and Table 5); the authors' point that other limits would have flattered the programme added to the limits (new anchor, Strengths and weaknesses ¶3); the grade note's 18-month denominators corrected (566 of the 1,333 from the first two cohorts, not of 1,637); a cannabis card no longer ties the peer speculation to cannabis use."),
 "cl_nic_bees_neonicotinoids": ("v65_w1410.json", {
   "statement": BEES_STMT,
   "plain": [("More pesticide reached the colonies, which other studies link with harm to bees.",
              "More pesticide reached the colonies than random foraging would bring, and other studies link such pesticides with harm to bees.")]},
   [anchor("arce_2018", "Discussion, 3rd paragraph",
           "detect neonicotinoids using chemoreceptors on other parts of the body",
           "The authors write that both pre- and post-ingestive mechanisms may act together; while bumblebees cannot detect neonicotinoids with the sensilla of their mouthparts, the authors cannot rule out detection with chemoreceptors on other parts of the body, such as the antennae or tarsi.",
           "qualifies", SRC_ARC)],
   "Editor's full read: the statement no longer says bees 'did not steer clear' just before the foragers' initial preference for clean food (now: did not learn to steer clear; the authors' 'initial aversion'); the authors' other possible way of detecting the pesticide added (new anchor, Discussion ¶3); 'more pesticide reached the colonies' given its comparison (than random foraging); the rate line gives the grade's reason (no ranges in the text), not 'too few colonies'."),
}

# lines: file -> claim -> field -> whole new value (str) or [(old, new)] / for how [(index, old, new)]
LINES = {
 "w1409_simple.json": {
  "cl_opi_pregnancy_school_skills": {
    "rate": [("and families were better off than average.", "and families were probably better off than average.")]},
  "cl_can_legal_sales_work_injuries": {
    "short": "Not for younger workers in this US study: after recreational cannabis shops opened, workplace injuries among 20- to 34-year-olds rose about 10%, set against states without such laws.",
    "how": [(2, "found fewer injury claims among older workers after these laws;", "found fewer older workers receiving injury compensation after these laws;")]},
 },
 "w1410_simple.json": {
  "cl_nic_bees_neonicotinoids": {
    "statement": BEES_STMT,
    "how": [(3, "a bit like nicotine or caffeine in nectar.", "a bit like nicotine or caffeine in nectar, or that bees sense them some other way.")],
    "rate": "Very low: one experiment with 10 bumblebee colonies, and the paper's text gives no ranges for the size of the shift. It was in small enclosures, so bees in open fields may act differently, and it says nothing about people."},
 },
}

# cards: file -> list of (claim, field, old, new)
TF = {
 "w1409_simple.json": [
  ("cl_can_legal_sales_work_injuries", "statement",
   "In a US study, states that allowed recreational cannabis shops had about 10% more workplace injuries among workers aged 20 to 34 than states without such laws.",
   "In a US study, workplace injuries among workers aged 20 to 34 rose about 10% after states allowed recreational cannabis shops, set against states without such laws."),
  ("cl_gen_youth_programme_at_risk", "statement",
   "English study authors suggest a youth programme that grouped at-risk teens and did not cut their cannabis use may have put them among riskier peers.",
   "Authors of an English study suggest that a youth programme grouping teens judged at risk may have put them among riskier peers."),
  ("cl_gen_youth_programme_at_risk", "why",
   "They suggest this without testing it and call it speculation; they think the programme's sex education unlikely to be the cause.",
   "They offer it, without testing it, as a possible part of the programme's worse results, mainly more pregnancies among young women; they think its sex education unlikely to be the cause."),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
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
                    L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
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
