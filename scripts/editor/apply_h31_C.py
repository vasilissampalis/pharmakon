#!/usr/bin/env python3
"""h31 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h31/editor-full-C.md
to the answers of writers 1405 and 1406, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h31"
DATE = "2026-12-18"
BY = "AI reader (v65 editor's full read C), from the PMC HTML full text"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

def anchor(ref, pmc, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": DATE,
            "source_read": f"PMC open-access full text, {pmc} (pmc.txt: every section and table; figures and supplements not in the text)"}

# claim id -> (file, {field: [(old, new)]}, [new anchors], changelog)
C = {
 "cl_coc_crack_sentences_deterrence": ("v65_w1405.json", {
   "statement": [("The authors conclude that the different sentences were not associated with different drug use and that use moved alongside the laws rather than in response to them;",
                  "The authors conclude that the different sentences were not associated with different drug use, and write that their findings suggest use moved alongside the laws rather than in response to them;")],
   "plain": [("The authors conclude the sentences did not shape how many people used.",
              "The authors found no sign that the harsher sentences deterred use.")],
   "evidence[6].extracted": [("that drug use trends shifted alongside rather than in direct response to the two laws",
                              "that their findings suggest drug use trends shifted alongside rather than in direct response to the two laws")]},
   [],
   "Editor's full read: the authors' 'suggest' restored (use moved alongside the laws; statement and anchor 6, Discussion 2nd paragraph); the plain no longer says the sentences 'did not shape' use (the paper finds no evidence of deterrence, not proof of no effect); a how-point no longer says powder cocaine was untargeted or that crack fell 'too'; the adjusted odds ratio for Black respondents worded as odds, not 'more often'."),
 "cl_mph_teen_stimulants_cocaine_meth": ("v65_w1405.json", {
   "statement": [("an adjusted odds ratio of 2.64 (1.54 to 4.55); for past-year use it was 1.93 (1.19 to 3.13).",
                  "an adjusted odds ratio of 2.64 (1.54 to 4.55); for past-year use it was 1.93 (1.19 to 3.13). The paper counts only results at a two-sided P of .001 or less as statistically significant: by the editors' calculation from the printed intervals, the 2.64 meets that bar (P about .0004) and the 1.93 does not (P about .008).")],
   "magnitude": [("Groups at baseline:",
                  "The paper's significance threshold is two-sided α ≤ .001 (editors' calculation from the intervals: P about .0004 for 2.64, about .008 for 1.93). Groups at baseline:")],
   "plain": [("against about 4 in 100 of classmates;",
              "against about 4 in 100 of classmates who had neither taken nor been prescribed them;")]},
   [anchor("mccabe_2023", "PMC10336617", "Methods > Statistical Analysis, 1st paragraph",
           "The analysis only considers results at 2-sided α ≤ .001 as statistically significant",
           "The analysis only considers results at 2-sided α ≤ .001 as statistically significant. Models were weighted to adjust for differential attrition at follow-ups; item missingness was handled by listwise deletion. Editors' calculation from the printed 95% intervals of Table 3: P about .0004 for the adjusted incidence odds ratio 2.64 (1.54-4.55) and about .008 for the adjusted prevalence odds ratio 1.93 (1.19-3.13) for prescription stimulant misuse only.",
           "qualifies")],
   "Editor's full read: the question asks 'more likely', as the study measured; the statement and magnitude give the paper's own significance bar (α ≤ .001), which the misuse result for starting use meets and the one for past-year use does not (editors' calculation; new anchor); the plain names the comparison group (classmates who had neither taken nor been prescribed stimulants)."),
 "cl_alc_rideshare_crashes_binges": ("v65_w1405.json", {
   "statement": [("more Uber rides went with fewer crash injuries (incident rate ratio 0.33, 95% CI 0.17 to 0.67, per 1000 indexed rides).",
                  "more Uber rides went with fewer crash injuries (incident rate ratio 0.33, 95% CI 0.17 to 0.67, per 1000 indexed rides), while a second measure of rideshare use, Google searches for Uber and Lyft, showed no significant link with crash injuries (the authors write that search data lacked statistical power).")],
   "plain": [("Partly, and not only that.", "The answer is mixed."),
             ("the share of people who said they binge drank rose by about 4% in densely populated cities,",
              "the share of people who said they binge drank rose slightly in densely populated cities (by 0.7 percentage points, about 4% of its level),")],
   "evidence[4].extracted": [("93,742 impaired-driving convictions analysed", "93 742 impaired-driving convictions analysed")]},
   [anchor("conner_2021", "PMC8190695", "Results > Google Trends Regression Results, 1st paragraph; Discussion, 2nd paragraph",
           "Poisson regression did not demonstrate a significant correlation between Google Trends searches",
           "Poisson regression did not demonstrate a significant correlation between Google Trends searches for Uber and Lyft and motor vehicle crash traumas. The authors write that while significant crash reductions at peak times were found with direct rideshare data, the search-volume data lacked statistical power.",
           "qualifies")],
   "Editor's full read: the statement adds that Google searches for Uber and Lyft, the study's second measure of rideshare use, showed no significant link with crash injuries (new anchor); the plain no longer opens with 'Partly' (neither study shows cause) and gives the binge-drinking rise as 0.7 points, about 4% of its level, not '4%'; the short answer says 'rose slightly'; anchor 4's count written as the paper prints it (93 742)."),
 "cl_alc_bihar_ban": ("v65_w1406.json", {
   "plain": [("Do alcohol bans never work?", "Do alcohol bans ever work?")]},
   [],
   "Editor's full read: the question in people's words ('Do alcohol bans ever actually work?') and a short answer that no longer answers a double negative ('Not always'); a how-point names the comparison for the falls in reported violence (than in the neighbouring states)."),
 "cl_gen_cash_families_drink_drugs": ("v65_w1406.json", {
   "statement": [("(effect sizes from −0.067 to +0.072 standard deviations)",
                  "(effect sizes from −0.067 to +0.127 standard deviations in the paper's Table 2, where the abstract gives −0.067 to +0.072)")],
   "magnitude": [("Combined alcohol and cigarette spending",
                  "Pre-pandemic sample alcohol spending +1.174 dollars a week (0.914), effect size 0.127, not significant. Combined alcohol and cigarette spending")],
   "grade.reasoning": [("Each finding rests on one study.",
                        "Each finding rests on one study; the certainty given is the trial's, and the Alaska finding, from an interrupted time series without randomisation, would on its own start low.")]},
   [anchor("yoo_2022", "PMC9070980", "Table 2, Panel A (pre-pandemic sample), column 'Alcohol (dollars)'; Abstract, Results",
           "Effect size | 0.036 | 0.047 | 0.021 | -0.067 | 0.002 | 0.127",
           "Table 2, Panel A (pre-pandemic sample, N = 595): family alcohol spending per week, cash-gift treatment effect 1.174 dollars (SE 0.914), effect size 0.127, unadjusted p 0.199, adjusted p 0.395, not significant. The abstract gives effect sizes ranging between -0.067 and +0.072 standard deviations.",
           "qualifies")],
   "Editor's full read: the range of effect sizes follows the paper's Table 2 (up to 0.127, pre-pandemic alcohol spending, not significant), not only the abstract's −0.067 to +0.072 (new anchor); the question says 'blow', as the myth does, and the short answer says 'not clearly more'; the grade reasoning says the certainty is the trial's and the Alaska finding alone would start low."),
 "cl_alc_lottery_habits": ("v65_w1406.json", {
   "plain": [("and the study was precise enough to rule out all but very small effects.",
              "and the study was precise enough to rule out more than small effects for each 100,000 dollars won.")]},
   [],
   "Editor's full read: the precision is stated per 100,000 dollars won, as the paper gives it (Results > Primary Outcome Estimates), in the plain and a how-point; the short answer speaks of Swedish players, not Sweden; a nicotine card leads with the finding about lottery money, not the expected income pattern."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1405_simple.json": {
  "cl_coc_crack_sentences_deterrence": {
    "how": [(1, "Afterwards, powder cocaine and prescription sedative misuse, which the law did not target, fell too; the three changes did not clearly differ from crack's.",
                "Afterwards, powder cocaine use fell, and so did misuse of prescription sedatives, which the law did not target; these changes did not clearly differ from crack's."),
            (3, "Black people in the survey reported crack more often;",
                "Black people in the survey had higher odds than white people of reporting crack use;")]},
  "cl_mph_teen_stimulants_cocaine_meth": {
    "q": "Do ADHD stimulants make teens more likely to use cocaine or meth?"},
  "cl_alc_rideshare_crashes_binges": {
    "short": "Mixed. In Houston, peak weekend-night crash injuries fell about a quarter after Uber arrived; across 113 US cities, reported binge drinking rose slightly in dense ones. Neither proves cause."},
 },
 "w1406_simple.json": {
  "cl_alc_bihar_ban": {
    "q": "Do alcohol bans ever actually work?",
    "short": "Partly, in one state. After Bihar, India, banned alcohol, men's reported weekly drinking fell from 15 to 8 in 100, unlike nearby states; wives reported less emotional and sexual violence.",
    "how": [(1, "Wives' reports of emotional violence from husbands fell about 5 points and of sexual violence about 5.5 points;",
                "Compared with the neighbouring states, wives' reports of emotional violence from husbands fell about 5 points more and of sexual violence about 5.5 points more;")]},
  "cl_gen_cash_families_drink_drugs": {
    "q": "Do poor families blow cash handouts on drink, cigarettes and drugs?",
    "short": "Not in this trial. Low-income mothers of newborns given 313 dollars more a month did not report clearly more drinking, smoking or opioid use, or spending on alcohol or tobacco."},
  "cl_alc_lottery_habits": {
    "short": "Not among Swedish players. Of 3,344 lottery players surveyed 5 to 22 years later, prize size was not linked to their reported smoking or risky drinking.",
    "how": [(2, "The study could rule out all but very small effects,",
                "The study could rule out more than small effects for each 100,000 dollars won,")]},
 },
}

# cards: file -> (page, claim, old statement) -> new statement
TF = {
 "w1406_simple.json": {
  ("nicotine", "cl_alc_lottery_habits", "In the same Swedish lottery players, those with higher ordinary incomes tended to smoke less."):
    "In Swedish lottery players, a bigger win was not linked to smoking, though higher ordinary income went with smoking less.",
 },
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("evidence["):
                i = int(f[9:f.index("]")]); e = c["evidence"][i]
                e["extracted"] = rep(e["extracted"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for a in new:
        if any(x["locate"] == a["locate"] for x in c["evidence"]): sys.exit(f"{cid}: anchor already present")
        c["evidence"].append(a)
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
    for (page, cid, old), newst in items.items():
        hits = [t for t in d["tf"][page] if t["claim"] == cid and t["statement"] == old]
        if len(hits) != 1: sys.exit(f"card {cid} on {page}: {len(hits)} matches")
        hits[0]["statement"] = newst

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
