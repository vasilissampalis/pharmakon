#!/usr/bin/env python3
"""h32 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h32/editor-full-B.md
to the answers of writers 1453 and 1454 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h32"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"
W3 = INC / "v65_w1453.json"; W4 = INC / "v65_w1454.json"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_SIM = "PMC full text PMC8818598 (Journal of Cachexia, Sarcopenia and Muscle), all sections and Tables 1 to 4"
SRC_GRE = "PMC full text PMC1930156 (PLoS One), all sections and Tables 1 to 5"
SRC_CHO = "PMC full text PMC13071810 (Health Affairs Scholar), all sections and Table 1; figures and supplementary tables not read"

C = {
 "cl_can_cancer_cachexia_appetite": (W3, {
   "statement": [
    ("and four reported small gains in weight;", "and four reported small gains in weight and one a loss;"),
    ("the review judged, on very low evidence, that side effects were unlikely to be related to the cannabinoids, and could not conclude on deaths.",
     "the review's very low-quality evidence suggested that side effects were unlikely to be related to the cannabinoids and did not allow a conclusion on deaths; yet one trial reported more adverse events in the cannabinoid groups than in the placebo group, one non-randomized study reported withdrawals because of treatment-related effects, and in four non-randomized studies most patients reported side effects, though whether from the treatment is unclear.")],
   "plain": [("Three trials noted more deaths in the cannabis groups, but the numbers were too small to say what caused them.",
              "Three trials noted more deaths in the cannabis groups, but the numbers were small and the evidence too weak to draw a conclusion; one trial also reported more side effects on the cannabis medicines than on the dummy pill.")],
   "grade.reasoning": [("Status replicated: three of the four trials, from different countries and teams, found no appetite benefit over their comparison;",
                        "Status replicated: in two trials from different teams more patients reported improved appetite on the comparison than on cannabinoids, and the pooled placebo-controlled trials showed no difference;")]},
   [anchor("simon_2022", "Results > Secondary outcomes > Adverse events, 2nd and 4th paragraphs",
           "reported more AEs in the intervention compared with the control group",
           "Two RCTs showed no significant difference in the number or severity of adverse events and serious adverse events; the other two showed no significant effect, although one (Strasser 2006) reported more adverse events in the intervention than in the control group. Of the five non-randomized studies reporting on adverse events, one reported withdrawals due to treatment-related effects, and most patients in four reported side effects, although it is unclear whether those are related to the intervention; quality of evidence very low.",
           "qualifies", SRC_SIM)],
   "Editor's full read: harms the review reports added (one trial with more adverse events on cannabinoids, withdrawals for treatment-related effects in one non-randomized study, side effects in most patients in four, cause unclear; new anchor); the review's 'suggested' restored for side effects; one non-randomized study's weight loss stated beside the four gains; the status reasoning no longer gives a per-trial appetite result the text does not report.",
   {}),
 "cl_coc_brain_recovery": (W3, {
   "statement": [
    ("while working memory showed no change by group over time.",
     "while working memory showed no difference between the groups in how it changed (P = .27)."),
    ("Across the 29, thickening went with less cocaine used between the scans (r = −0.32, P = .047) and with better attention (r = 0.36, P = .044).",
     "Among the people who used cocaine (those with data), thickening went with less cocaine used between the scans (r = −0.32, P = .047) and with improved attention (r = 0.36, P = .044).")],
   "plain": [("their attention improved, but their working memory did not change;",
              "their attention improved, but their working memory did not clearly improve;")]},
   [], "Editor's full read: working memory 'did not clearly improve' (no group-by-time difference, P = .27), not 'did not change' (statement, plain, a how-point); the change correlations were among the people who used cocaine with data (28 and 23), not 'across the 29'.",
   {}),
 "cl_gen_diclofenac_vultures": (W3, {
   "statement": [
    ("died of kidney failure within a few days.",
     "died of kidney failure within a few days (oriental white-backed vultures and two other Gyps species; the long-billed and slender-billed vultures had not been tested, though Green et al. call them likely also susceptible)."),
    ("The best estimate was that diclofenac poisoning was the sole cause of the decline",
     "The model's best estimate was that diclofenac poisoning was the sole cause of the decline")]},
   [anchor("green_2007", "Introduction, 1st paragraph",
           "though no experiments have yet been performed on them to check this",
           "Because susceptibility to diclofenac poisoning is widespread within the genus Gyps, the two other threatened South Asian species, the long-billed and slender-billed vultures, are also likely to be susceptible, though no experiments had yet been performed on them to check this.",
           "qualifies", SRC_GRE)],
   "Editor's full read: the short answer no longer says the model explained the crash of all South Asia's vultures (it modelled the oriental white-backed vulture only) and says livestock, not cattle; the species tested in the earlier experiments named, and the two untested species marked as such (new anchor); 'the model's best estimate'.",
   {}),
 "cl_nic_vape_aerosol_metals": (W4, {
   "statement": [("funded by the State of Maryland's Cigarette Restitution Fund and by US public and charitable grants)",
                  "funded by the State of Maryland's Cigarette Restitution Fund, with fellowships and grants to authors from a Spanish foundation, the American Heart Association and the US National Institutes of Health)")],
   "plain": [("Lead harms the brain and nerves, and nickel and chromium can cause cancer when breathed in over time.",
              "Other research, the authors note, shows that lead harms the brain and nerves, and that nickel and chromium can cause cancer when breathed in over time.")]},
   [], "Editor's full read: the funders named as the paper lists them (one is a Spanish foundation, not a US one); the plain marks the health effects of lead, nickel and chromium as the authors' account of other research.",
   {}),
 "cl_gen_encampment_sweeps_housing": (W4, {
   "plain": [("and people who said their tent had been taken at an even lower rate.",
              "and people who said their tent had been taken, in a smaller group followed later, also left it at a lower rate.")]},
   [], "Editor's full read: the short answer names its comparison ('than others'); the plain no longer compares the two hazard ratios, which come from different samples and periods; a fentanyl card names what was reported (tent taken or made to move) and that the offers were what people reported.",
   {}),
 "cl_gen_pregnancy_drug_testing_race": (W4, {
   "statement": [
    ("In the United States, Black pregnant women and their newborns are drug-tested more often than white ones,",
     "In the United States, Black pregnant women and their newborns are more likely to be drug-tested than white ones,"),
    ("few studies, from different decades, settings and kinds of test, varied widely;",
     "few studies, from different decades, settings and kinds of test, varied widely, and some participants may overlap between pooled datasets;")],
   "plain": [
    ("Testing was not even: it differed by race.", "Not by recorded signs alone: testing differed by race."),
    ("were tested about four times as often as white newborns in the same position",
     "were about four times as likely to be tested as white newborns in the same position"),
    ("and Black babies' more often for cannabis only.", "and Black babies' more often for cannabis.")],
   "grade.risk_of_bias": [("Worded as who is tested more often,", "Worded as who is more likely to be tested,")],
   "grade.reasoning": [("that Black pregnant women and newborns are tested more often:", "that Black pregnant women and newborns are more likely to be tested:")]},
   [anchor("choi_2026", "Results > Meta-analysis results, 2nd paragraph",
           "although the possibility of residual overlap cannot be entirely excluded",
           "Sensitivity analyses excluding each dataset individually confirmed that the results remained robust, although the possibility of residual overlap between datasets cannot be entirely excluded.",
           "qualifies", SRC_CHO)],
   "Editor's full read: 'more likely to be tested', not 'tested more often' (a share of people tested; statement, plain, rate, grade notes); the plain said tested Black newborns were more often positive for cannabis 'only' (the 67.2% is any THC); the short answer answers the question asked (not by recorded signs alone) rather than only 'testing was not even'; possible overlap between pooled datasets added to the limits (new anchor); the funding anchor's locating words moved to the paper's funding paragraph, where the statement's funder stands.",
   {}),
}

LINES = {
 "w1453_simple.json": {
  "cl_coc_brain_recovery": {"how": [(0, "working memory did not change.", "working memory did not clearly improve.")]},
  "cl_gen_diclofenac_vultures": {
    "short": "Probably, for South Asia's vultures. A model found diclofenac in livestock carcasses enough to explain one species' crash; in India it fell to 0.15% of its 1992 numbers."},
 },
 "w1454_simple.json": {
  "cl_gen_encampment_sweeps_housing": {
    "short": "Not in this study. In Vancouver, unhoused people who use drugs and said city workers or police took their belongings or tent left homelessness at a lower rate than others."},
  "cl_gen_pregnancy_drug_testing_race": {
    "short": "Not by recorded signs alone. Black pregnant women and babies were about 2.6 times as likely to be tested as white ones; one hospital's gap remained after recorded risks.",
    "rate": [(None, "agree that Black mothers and babies are tested more often.", "agree that Black mothers and babies are more likely to be tested.")]},
 },
}

TF = {
 "w1454_simple.json": [
  ("fentanyl-and-analogues", "In a Vancouver study of unhoused people who use drugs, most using opioids such as fentanyl, city workers or police took tents with almost no offer of housing.",
   {"statement": ("city workers or police took tents with almost no offer of housing.",
                  "those who said city workers or police took their tent or made them move almost never said housing was offered."),
    "why": ("In nearly every report of a tent being taken away, no housing was offered at the time (119 of 121 reports).",
            "In nearly every report of a tent being taken or of being made to move, people said no housing was offered at the time (119 of 121 reports).")}),
 ],
}

out = {}
for cid, (p, fields, new, log, top) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for k, v in top.items():
        c[k] = v
    if cid == "cl_gen_pregnancy_drug_testing_race":
        a = c["evidence"][13]
        if a["reference"] != "choi_2026" or "K01DA063748" not in a["extracted"]: sys.exit("choi funding anchor not at index 13")
        a["locate"] = "supported by the National Institutes of Health (NIH) National Institute on Drug Abuse"
        a["located_by"] += f"; locating words moved to the funding paragraph by {WHO}, {DATE} (the earlier words were the abstract's sample-size sentence)"
    c["evidence"].extend(new)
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
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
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
