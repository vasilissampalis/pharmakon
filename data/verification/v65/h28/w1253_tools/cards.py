import json, pathlib
V = {"status": "first-pass", "first_pass_by": "AI reader 1253 (v65 writer)", "first_pass_on": "2026-12-18"}
cards = [
 ("nicotine", {
  "id": "sc_nielsen_2013", "substance": "nicotine", "reference": "nielsen_2013", "design": "case-control",
  "design_detail": "Population-based case-control study, western Washington State: 490 newly diagnosed idiopathic Parkinson's cases (1992-2008) and 644 frequency-matched controls; interview food-frequency questionnaire on adult eating of peppers, tomatoes, tomato juice and potatoes.",
  "can_establish": "Whether people with Parkinson's disease recalled eating nightshade foods less often than similar people without it.",
  "cannot_establish": "That these foods or their nicotine protect against Parkinson's, how much nicotine people took in, or whether early disease changed diets.",
  "sample": {"n_total": 1134, "n_by_group": {"cases": 490, "controls": 644}, "recruitment": "Group Health Cooperative (Puget Sound) and University of Washington Neurology Clinic cases; controls from Group Health enrollees (Methods > Study population).", "inclusion_exclusion": "Cases: at least 2 of 4 cardinal signs, enrolled within 4 years of diagnosis, MMSE 24 or more; no secondary parkinsonism. Controls: cognitively normal, no neurodegenerative disease, unrelated to cases.", "demographics": "93% and 92% non-Hispanic white; 63% and 64% men; mean age 65.6 and 68.0 (Results, 1st paragraph).", "selection_effects": "One health-maintenance organisation and one clinic in one US region; nearly all white."},
  "exposure": {"measurement": "Self-reported typical frequency in adulthood (modified Willett questionnaire, 71 items); nicotine weights from an earlier laboratory analysis.", "polysubstance": "Tobacco use (ever vs never) and caffeine adjusted for; second-hand smoke data for only 154 cases and 173 controls."},
  "comparison": {"controls": "Frequency-matched controls on sex, age, race/ethnicity, clinic and year of enrolment.", "unmeasured_premorbid": "Diet before disease onset at different life periods not assessed; prodromal changes (heartburn) could alter diet."},
  "outcomes": {"instruments": "Diagnosis by movement disorder specialists or consensus chart review.", "operationalization": "Newly diagnosed idiopathic Parkinson's disease.", "n_outcomes_tested": None, "multiplicity_correction": "None stated; several foods and weightings tested."},
  "analysis": {"effect_sizes": "Solanaceae combined RR 0.81 (0.65-1.01) per time per day, p trend 0.07; other vegetables 1.00 (0.92-1.10); nicotine-weighted p trend 0.004; peppers p trend 0.005; interactions p 0.15 or more (Abstract; Results, 2nd paragraph).", "covariates": "Age, sex, race/ethnicity, other vegetables, ever tobacco, caffeine.", "preregistration": "none"},
  "interpretation_gap": {"results_show": "An inverse link mainly for peppers and nicotine-weighted foods; the combined estimate's interval includes no difference.", "claimed": "Abstract: dietary nicotine or other constituents of tobacco and peppers may reduce Parkinson's risk; confirmation needed.", "gap_assessment": "minor"},
  "replication": {"status": "not-attempted"},
  "funding": {"funder": "NIEHS (Superfund Research Program P42ES004696; R01ES10750) (Acknowledgments).", "declared_conflicts": "All authors: NIH grants."},
  "what_would_settle_it": "A prospective cohort with diet measured before diagnosis, nicotine biomarkers, and replication in other populations.",
  "risk_of_bias": {"instrument": "ROBINS-E", "domains": [{"domain": "Exposure measurement", "judgment": "high", "note": "Recalled diet after diagnosis."}, {"domain": "Confounding", "judgment": "some-concerns", "note": "Adjusted for smoking, caffeine and other vegetables; second-hand smoke mostly unknown."}], "overall": "high", "reasoning": "Recall and possible reverse effects of early disease on diet."},
  "key_findings": [
   {"finding": "Nightshade foods combined: RR 0.81 (0.65-1.01) per time per day; other vegetables 1.00 (0.92-1.10).", "page": "PMC HTML", "locator": "Abstract, Results"},
   {"finding": "Nicotine-weighted trend p 0.004; peppers p 0.005; mainly in people who never used tobacco or smoked briefly, interactions not significant.", "page": "PMC HTML", "locator": "Results, 2nd paragraph"},
   {"finding": "Background (cited): peppers, tomatoes, potatoes and eggplants contain nicotine, absorbed in negligible amounts next to smoking.", "page": "PMC HTML", "locator": "Introduction, 2nd paragraph"},
   {"finding": "Limits: retrospective self-reported diet, possible effect of disease on diet, other pepper chemicals possible, replication needed.", "page": "PMC HTML", "locator": "Discussion, 2nd to 6th paragraphs"}],
  "verification": dict(V, source_read="PMC full text PMC4864980")}),
 ("prescription-opioids", {
  "id": "sc_hadland_2019", "substance": "prescription-opioids", "reference": "hadland_2019", "design": "cross-sectional",
  "design_detail": "Population-based county-level lagged analysis: Open Payments opioid marketing to doctors (Aug 2013-Dec 2015) linked to CDC prescription-opioid overdose deaths one year later (Aug 2014-Dec 2016) and CDC prescribing rates; negative binomial and Tobit models, mediation analysis.",
  "can_establish": "Whether US counties with more opioid marketing to doctors had more prescribing and prescription-opioid overdose deaths a year later.",
  "cannot_establish": "That marketing caused deaths, effects of any payment type such as meals, or anything about individual doctors or patients.",
  "sample": {"n_total": None, "recruitment": "All US counties; 2,208 counties receiving marketing; 9,398 county-years (Table 2 note).", "selection_effects": "Counties without marketing excluded from Table 1; prescribing data missing for 6-13% of counties (imputed in sensitivity analyses)."},
  "exposure": {"measurement": "Open Payments records: dollars, number of payments, number of doctors paid per 1,000 people; 2013 extrapolated from five months.", "polysubstance": "Death records often also involve heroin, fentanyl, alcohol, benzodiazepines or cocaine; not analysed."},
  "comparison": {"controls": "Counties with less marketing (per 1-SD).", "unmeasured_premorbid": "Earlier prescribing and death trends before 2013; reverse targeting of high-prescribing counties."},
  "outcomes": {"instruments": "CDC WONDER restricted mortality files; CDC retail prescribing rates.", "operationalization": "ICD-10 drug poisoning deaths of any intent involving T40.2-T40.4.", "n_outcomes_tested": 2, "multiplicity_correction": "None."},
  "analysis": {"effect_sizes": "Deaths per 1-SD: dollars aRR 1.09 (1.05-1.12), payments 1.18 (1.14-1.21), doctors 1.12 (1.08-1.16) (Table 2). Prescribing (corrected Table 3): 1.82, 11.08, 13.59. Mediated 3%, 11%, 26% (Table 4).", "covariates": "County sex, age, race/ethnicity, unemployment, income, poverty, education, Gini index, metropolitan status.", "preregistration": "none"},
  "interpretation_gap": {"results_show": "County-level associations of marketing with later deaths and prescribing.", "claimed": "Conclusions: marketing was associated with increased prescribing and, subsequently, with elevated mortality; policymakers might consider limits.", "gap_assessment": "minor"},
  "replication": {"status": "not-attempted"},
  "funding": {"funder": "Not stated in the PMC text read; PubMed lists NIH extramural support.", "declared_conflicts": "Not in the text read."},
  "what_would_settle_it": "Doctor- and patient-level data over longer periods, by payment type, with designs that rule out targeting of high-prescribing areas.",
  "risk_of_bias": {"instrument": "ROBINS-E", "domains": [{"domain": "Confounding and reverse causation", "judgment": "high", "note": "Ecological; targeting of high-burden counties not excluded despite the lag."}, {"domain": "Outcome measurement", "judgment": "some-concerns", "note": "Death codes cannot separate prescribed from illicit opioids."}], "overall": "high", "reasoning": "County-level associations with plausible reverse targeting."},
  "key_findings": [
   {"finding": "434 754 payments, $39.7 million, 67 507 doctors, 2208 counties.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
   {"finding": "Deaths per 1-SD rise: dollars 1.09, payments 1.18, doctors paid 1.12.", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 2"},
   {"finding": "Prescribing rose with marketing (corrected Table 3) and mediated 3%, 11%, 26% of the link.", "page": "PMC HTML", "locator": "Results, 4th and 5th paragraphs; Tables 3 and 4"},
   {"finding": "Limits: reverse causation not excluded, mixed-drug deaths, prescribed vs illicit not separable, short period.", "page": "PMC HTML", "locator": "Discussion > Limitations"}],
  "verification": dict(V, source_read="PMC full text PMC6484875; correction e191625 (PMC8177209) via PubMed")}),
 ("cocaine", {
  "id": "sc_ersche_2013", "substance": "cocaine", "reference": "ersche_2013", "design": "cross-sectional",
  "design_detail": "Cross-sectional case-control comparison, Cambridge UK: 35 cocaine-dependent men actively using vs 30 healthy men; food-frequency and eating questionnaires, DXA body composition, plasma leptin.",
  "can_establish": "How diet reports, eating behaviour and body composition differ between cocaine-dependent and non-using men at one time.",
  "cannot_establish": "That cocaine causes the fat changes, what happens when people stop, or anything about women.",
  "sample": {"n_total": 65, "n_by_group": {"cocaine": 35, "controls": 30}, "recruitment": "Local community: referrals from health professionals and probation officers, advertisements, word of mouth (Methods > Study sample).", "inclusion_exclusion": "Excluded psychosis, neurological illness or head injury, autoimmune or metabolic disorder, HIV.", "demographics": "Men only, age-matched; cocaine group lower verbal IQ and education.", "selection_effects": "Non-treatment-seeking men in one city; heavy co-dependence on other drugs."},
  "exposure": {"measurement": "DSM-IV-TR cocaine dependence; urine stimulant-positive in all but four.", "polysubstance": "Dependence on nicotine 91%, opiates 43%, alcohol 29%, cannabis 20%; smoking and medication as covariates; subgroups by opiate and alcohol dependence."},
  "comparison": {"controls": "30 men without personal or family psychiatric or substance history.", "matching": "Age.", "unmeasured_premorbid": "Diet and body composition before cocaine use unknown."},
  "outcomes": {"instruments": "EPIC food-frequency questionnaire (131 items), Three-Factor Eating Questionnaire, DXA scan, leptin assay.", "operationalization": "Nutrient intake, eating scales, fat mass indices.", "n_outcomes_tested": None, "multiplicity_correction": "Bonferroni for diet comparisons."},
  "analysis": {"effect_sizes": "Breakfast skipping 86% vs 20%; fat F1,61 = 19.8; carbohydrate 15.7; uncontrolled eating F1,63 = 11.6; fat to fat-free ratio t63 = 2.3, p = 0.026; BMI no difference; group means not in the text read.", "covariates": "Energy and alcohol intake; smoking status and medication.", "preregistration": "none"},
  "interpretation_gap": {"results_show": "More reported fat and carbohydrate intake, less body fat at the same BMI.", "claimed": "Discussion speaks of reductions in body weight and of weight gain on stopping, neither measured.", "gap_assessment": "substantial"},
  "replication": {"status": "not-attempted"},
  "funding": {"funder": "UK Medical Research Council (G0701497) (Financial disclosures).", "declared_conflicts": "None stated in the text read."},
  "what_would_settle_it": "Larger studies including women, objective intake measures, and following people before and after stopping cocaine.",
  "risk_of_bias": {"instrument": "ROBINS-E", "domains": [{"domain": "Measurement", "judgment": "high", "note": "Self-reported diet."}, {"domain": "Confounding", "judgment": "high", "note": "Groups differ in education, IQ and other drug dependence."}], "overall": "high", "reasoning": "Small cross-sectional comparison with self-reported diet."},
  "key_findings": [
   {"finding": "Cocaine group reported more fatty food and carbohydrate, skipped breakfast more (86% vs 20%), and less control over eating.", "page": "PMC HTML", "locator": "Results > Eating patterns, 1st to 3rd paragraphs"},
   {"finding": "BMI, waist-hip ratio and skinfolds did not differ; DXA showed less fat relative to fat-free mass, lean mass unchanged.", "page": "PMC HTML", "locator": "Results > Anthropometry, 1st paragraph"},
   {"finding": "None named weight loss or appetite as a reason to use; leptin lower, not significantly.", "page": "PMC HTML", "locator": "Results > Demographics and clinical characteristics"},
   {"finding": "Authors suggest disturbed fat regulation could lead to weight gain in recovery (not measured).", "page": "PMC HTML", "locator": "Discussion > Conclusion"}],
  "verification": dict(V, source_read="PMC full text PMC3863945")}),
]
for folder, c in cards:
    p = pathlib.Path("data/study-cards/_incoming") / folder / (c["id"] + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(p)
