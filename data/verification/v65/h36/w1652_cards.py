#!/usr/bin/env python3
"""Writer 1652, batch h36: slim study cards for mcgraw_2023 and erritzoe_2026 (run from the repo root with python3 -I)."""
import json, pathlib

D = "2026-12-18"
BY = "AI reader 1652 (v65 writer)"

mcgraw = {
    "id": "sc_mcgraw_2023",
    "substance": "cannabis",
    "reference": "mcgraw_2023",
    "design": "cross-sectional",
    "design_detail": "Secondary analysis of seven cycles of the US National Health and Nutrition Examination Survey (NHANES, 2005–2018): 7,254 adults with blood and urine metals measured by ICP-MS and drug-use answers, grouped by self-reported marijuana use in the past 30 days and tobacco use (self-report or serum cotinine above 10 ng/mL); survey-weighted gamma models with log link, adjusted for age, sex, race and ethnicity, education, eGFR and cycle.",
    "can_establish": "Whether US adults who report recent marijuana use without tobacco have different blood and urine metal levels from adults who use neither, after adjustment, at one point in time.",
    "cannot_establish": "Whether cannabis causes the higher levels, which products or ways of use (smoked, vaped, eaten) are involved, where the cannabis came from, or any effect on health: levels were measured once and illness was not.",
    "sample": {
        "n_total": 7254,
        "n_by_group": {"neither marijuana nor tobacco": 4666, "marijuana only": 358, "tobacco only": 1511, "both": 719},
        "recruitment": "NHANES, a stratified, clustered national sample of non-institutionalized US civilians; adults 18 or over with metals and drug-use data (Methods > Study Population; Exclusion Criteria).",
        "inclusion_exclusion": "Of 10,921 with metals and drug-use data, excluded for missing marijuana use (2,928), cotinine (337), urine arsenic (335), BMI (54), blood metals (9) or creatinine (4) (Methods > Exclusion Criteria).",
        "demographics": "Marijuana-only group mean age 34.9 against 40.0 in the reference group; 57.8% men against 44.7%; ever smoked cigarettes 40.2% against 22.6% (Table 1).",
        "selection_effects": "Self-reported illegal drug use may be under-reported, especially where use is criminalized and among groups historically targeted, which the authors suggest may explain the small marijuana-only group (Discussion, 7th paragraph).",
    },
    "exposure": {
        "measurement": "Self-reported ever and last use of marijuana or hashish; tobacco by self-report and serum cotinine (Methods > Marijuana and Tobacco Use Categorization).",
        "dose_frequency_duration_route": "Recency (past 7, 8–30, 31–365 days) and joints or pipes a day in sensitivity analyses; route and product not recorded.",
        "purity_known": False,
        "polysubstance": "Tobacco excluded from the marijuana-only group by self-report and cotinine; former cigarette smoking common (40.2%); other drugs not addressed.",
        "abstinence_at_testing": "Not applicable; recency of last use analysed.",
    },
    "comparison": {
        "controls": "Adults with no marijuana in the past 30 days and no tobacco (4,666); for recency, no marijuana for over a year (4,455).",
        "matching": "None; statistical adjustment only.",
        "unmeasured_premorbid": "Diet, occupation, housing and water sources not adjusted for, except seafood in a sensitivity analysis.",
        "controls_other_drug_use": "Tobacco via cotinine; former smoking examined by stratification.",
    },
    "outcomes": {
        "instruments": "Blood cadmium, lead, mercury, manganese, selenium; urinary metals corrected for creatinine; ICP-DRC-MS at CDC laboratories (Methods > Blood Metals; Urinary Metals).",
        "operationalization": "Adjusted differences in arithmetic mean levels against the reference group.",
        "n_outcomes_tested": 19,
        "multiplicity_correction": "None reported.",
    },
    "analysis": {
        "effect_sizes": "Marijuana-only against neither, adjusted, as printed: blood cadmium 1.22 (1.11–1.34), blood lead 1.27 (1.07–1.50), urine cadmium 1.18 (1.06–1.31), urine lead 1.21 (0.99–1.50; p=0.06); printed as μg differences although the log-link model and intervals around 1 suggest ratios (editors' reading).",
        "covariates": "Age, sex, race and ethnicity, education, eGFR, NHANES cycle; sensitivity analyses for cotinine, creatinine, former smoking and seafood.",
        "preregistration": "none",
    },
    "interpretation_gap": {
        "results_show": "Higher adjusted blood cadmium and lead and urine cadmium with recent marijuana-only use, higher with more recent use; unadjusted medians almost the same.",
        "claimed": "The abstract says the results suggest marijuana is a source of cadmium and lead exposure; the discussion calls it important and underrecognized.",
        "gap_assessment": "minor",
    },
    "replication": {"status": "not-attempted", "where_it_stands": "The authors cite one earlier NHANES analysis (Ngueta et al., 2020) linking lifetime marijuana use with cadmium; not read here."},
    "funding": {"funder": "US National Institutes of Health, NIEHS (P30ES9089; T32ES007322) (Acknowledgments).", "declared_conflicts": "The authors declare nothing to disclose."},
    "what_would_settle_it": "A cohort measuring metals in the cannabis products people actually use, their way of use and repeated blood and urine metals, with health outcomes over time.",
    "risk_of_bias": {
        "instrument": "ROBINS-E",
        "domains": [
            {"domain": "Bias due to confounding", "judgment": "high", "note": "Differences appear only after adjustment; age, former smoking and diet may remain."},
            {"domain": "Bias in measurement of the exposure", "judgment": "some-concerns", "note": "Self-reported illegal use; tobacco checked by cotinine."},
            {"domain": "Bias in measurement of the outcome", "judgment": "low", "note": "Laboratory metal measurements by CDC."},
        ],
        "overall": "high",
        "reasoning": "A large, well-measured national survey, but cross-sectional with self-reported exposure and adjustment-dependent results.",
    },
    "key_findings": [
        {"finding": "Adjusted, marijuana-only use against neither: blood cadmium 1.22, blood lead 1.27, urine cadmium 1.18 higher, urine lead 1.21 (p=0.06), as printed.", "page": "PMC HTML", "locator": "Results, 2nd paragraph"},
        {"finding": "Unadjusted, most metals were lower in the marijuana-only group; median blood cadmium 0.22 in both groups, blood lead 0.81 against 0.82.", "page": "PMC HTML", "locator": "Results, 1st paragraph; Table 2"},
        {"finding": "Use within the last 7 days: higher blood and urine cadmium and lead; levels lower as time since last use increased.", "page": "PMC HTML", "locator": "Results, 3rd paragraph"},
        {"finding": "Limits named: cross-sectional, small marijuana-only group, recall and social desirability bias, method of use not recorded.", "page": "PMC HTML", "locator": "Discussion, 7th paragraph"},
    ],
    "reporting_issues": [
        {"issue": "Estimates are printed as μg differences (for example 1.22 μg/L higher blood cadmium) though median blood cadmium is 0.22 μg/L and the intervals sit around 1, suggesting ratios.", "page": "PMC HTML", "consequence": "Read as ratios (editors' reading)."},
        {"issue": "The abstract gives the urine cadmium interval as 1.0 to 1.31 and the urine lead interval as −0.006 to 1.50; the Results give 1.06 to 1.31 and 0.99 to 1.50.", "page": "PMC HTML", "consequence": "The Results figures are used."},
        {"issue": "The Discussion says blood and urine lead were similar in the marijuana-only and tobacco-only groups, and also that the tobacco-only group had 26% higher blood lead; it gives urinary cadmium of 0.75 and 0.18 μg/g, which do not match Table 2's urine medians (0.24 and 0.13).", "page": "PMC HTML", "consequence": "The tobacco comparison is not used."},
    ],
    "verification": {"status": "first-pass", "first_pass_by": BY, "first_pass_on": D, "source_read": "PMC full text (PMC10467359), read in the prepared text; supplementary tables not read."},
}

erritzoe = {
    "id": "sc_erritzoe_2026",
    "substance": "dmt-ayahuasca",
    "reference": "erritzoe_2026",
    "design": "rct",
    "design_detail": "Phase IIa, two-stage trial (part B of a larger study) at UK sites: stage 1 randomized 1:1, double-blind, placebo-controlled single intravenous DMT fumarate infusion with psychological support; stage 2 open-label DMT for all two weeks later; follow-up to 3 months with an exploratory 6-month visit.",
    "can_establish": "Whether one supported DMT session lowers clinician-rated depression more than a placebo session two weeks later in 34 adults with moderate to severe depression, and its short-term side effects.",
    "cannot_establish": "Whether the effect is from the drug rather than expectation (blinding not checked), whether it lasts beyond two weeks against a comparison, how it compares with other treatments, or its effect without therapy or outside a clinic.",
    "sample": {
        "n_total": 34,
        "n_by_group": {"placebo then DMT": 17, "DMT then DMT": 17},
        "recruitment": "Trial-site databases, social media and other sources; most referred themselves (Methods > Participants).",
        "inclusion_exclusion": "Adults with moderate-to-severe major depression and at least two unsuccessful earlier treatments; excluded psychosis in self or family, serious suicide attempts, psychedelic use in 6 months (Methods > Participants).",
        "demographics": "Mean age 32.8; 29.4% women; 88.2% white; depression 10.5 years on average (Results > Patient disposition).",
        "attrition": "Two withdrew; 4 declined a second dose; 9 of 34 dropped out of later assessments (Discussion, 2nd paragraph).",
        "selection_effects": "Self-referred, paid volunteers; few ethnic minorities.",
    },
    "exposure": {
        "measurement": "Pharmaceutical DMT fumarate (SPL026) supplied by the sponsor, analysed for stability and purity.",
        "dose_frequency_duration_route": "Study conditions only: one or two intravenous infusions over 10 minutes, two weeks apart (Methods > Trial design).",
        "purity_known": True,
        "polysubstance": "Antidepressants stopped at least 14 days before dosing in 8 participants.",
        "abstinence_at_testing": "Not applicable.",
    },
    "comparison": {
        "controls": "Placebo infusion with the same support in stage 1; no comparison in stage 2.",
        "matching": "Randomized; groups described as comparable (Table 1).",
        "unmeasured_premorbid": "Not applicable (randomized), though groups were small.",
        "controls_other_drug_use": "Not applicable.",
    },
    "outcomes": {
        "instruments": "MADRS by independent blinded raters (primary); BDI-II, STAI-T; adverse events; Beck Scale for Suicidal Ideation.",
        "operationalization": "Change in MADRS from baseline to day 14; response at least 50% fall; remission MADRS 10 or less.",
        "n_outcomes_tested": None,
        "multiplicity_correction": "None reported; one primary outcome.",
        "assessor_blinding": "Raters unaware of group; participants and investigators likely able to tell DMT from placebo (Methods > Trial design).",
    },
    "analysis": {
        "effect_sizes": "MADRS change at 2 weeks: −7.35 (95% CI −13.62 to −1.08; P = 0.023; d = 0.82); response 35% against 12% and remission 29% against 12%, intervals including no difference.",
        "preregistration": "registered",
        "preregistration_detail": "NCT04673383; ISRCTN63465876.",
        "power": "28 to 36 participants for 80–90% power to detect a 12.5-point difference; the observed difference was smaller.",
    },
    "interpretation_gap": {
        "results_show": "A greater fall in depression scores with DMT than placebo at 1 and 2 weeks in 34 people; open-label scores stayed lower to 3 months; common mild side effects.",
        "claimed": "The abstract calls the reduction sustained up to 3 months and the treatment well tolerated and safe; the sustained effect rests on an open-label phase without a comparison group, and the authors call that phase hypothesis-generating.",
        "gap_assessment": "minor",
    },
    "replication": {"status": "not-attempted", "where_it_stands": "The authors cite smaller open-label DMT studies in depression; this is the first placebo-controlled trial of DMT in major depression among the studies they cite."},
    "funding": {"funder": "Small Pharma (now Cybin UK), the sponsor, which designed and supported the trial, supplied the DMT, reviewed the data, ran post hoc analyses and had overall responsibility for its initiation, management, financing and quality; Hammersmith Medicines Research supervised its execution (Methods > Trial oversight; Acknowledgments).", "declared_conflicts": "The competing-interests statement is not in the PMC text read."},
    "what_would_settle_it": "Larger, independent trials with an active placebo, checks of blinding and expectancy, longer controlled follow-up and comparison with existing treatments.",
    "risk_of_bias": {
        "instrument": "RoB 2",
        "domains": [
            {"domain": "Randomization process", "judgment": "low", "note": "Independent statistician's 1:1 schedule."},
            {"domain": "Deviations from intended interventions", "judgment": "some-concerns", "note": "DMT's effects likely revealed the allocation; blinding not checked."},
            {"domain": "Missing outcome data", "judgment": "low", "note": "Stage 1 nearly complete; later attrition affects only the open-label phase."},
            {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Blinded raters, but participants who could tell their group report the symptoms rated."},
            {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Registered, but the sponsor ran post hoc analyses."},
        ],
        "overall": "some-concerns",
        "reasoning": "A properly randomized small trial whose blinding was likely broken and not assessed, run by the drug's maker.",
    },
    "key_findings": [
        {"finding": "MADRS change at 2 weeks: −7.35 points against placebo (95% CI −13.62 to −1.08; P = 0.023).", "page": "PMC HTML", "locator": "Results > Primary outcome, 1st paragraph"},
        {"finding": "Response at 2 weeks 35% against 12% and remission 29% against 12%, neither difference statistically clear.", "page": "PMC HTML", "locator": "Results > Secondary outcomes, 2nd paragraph"},
        {"finding": "25 of 34 (73.5%) had treatment-related adverse events, mostly mild; infusion site pain, nausea, anxiety; no serious adverse events.", "page": "PMC HTML", "locator": "Results > Safety; Table 3"},
        {"finding": "Limits named: blinding and expectancy not assessed; sample not diverse; open-label phase hypothesis-generating.", "page": "PMC HTML", "locator": "Discussion, 6th paragraph"},
    ],
    "reporting_issues": [
        {"issue": "Table 1 gives baseline MADRS 26.3 for the placebo-first group and 25.5 for the DMT group; Table 2 gives 25.5 and 26.3.", "page": "PMC HTML", "consequence": "Minor; Table 2's figures are used with its changes."},
        {"issue": "The text gives 10.5 years of depression on average; Table 1 gives 10.4.", "page": "PMC HTML", "consequence": "Minor."},
    ],
    "verification": {"status": "first-pass", "first_pass_by": BY, "first_pass_on": D, "source_read": "PMC full text (PMC12920121), read in the prepared text; supplementary results not read."},
}

for c, folder in ((mcgraw, "cannabis"), (erritzoe, "dmt-ayahuasca")):
    p = pathlib.Path("data/study-cards/_incoming") / folder / (c["id"] + ".json")
    p.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(p)
