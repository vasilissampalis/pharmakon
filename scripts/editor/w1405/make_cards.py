"""Writer 1405 (v65, h31): writes the four slim study cards. Run: python3 -I scripts/editor/w1405/make_cards.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
V = lambda src: {"status": "first-pass", "first_pass_by": "AI reader 1405 (v65 writer)", "first_pass_on": "2026-12-18", "source_read": src}
def robe(doms, overall, reasoning):
    return {"instrument": "ROBINS-E", "domains": [{"domain": d, "judgment": j, "note": n} for d, j, n in doms], "overall": overall, "reasoning": reasoning}
D = ["Confounding", "Measurement of the exposure", "Selection of participants", "Post-exposure interventions", "Missing data", "Measurement of the outcome", "Selection of the reported result"]
cards = {}
cards["cocaine/sc_walker_2018"] = {
 "id": "sc_walker_2018", "substance": "cocaine", "reference": "walker_2018", "design": "cross-sectional",
 "design_detail": "Repeated cross-sectional US household surveys (NSDUH 1985, 1988, 1990 and 2009, 2012, 2013) analysed as a natural experiment around the Anti-Drug Abuse Act of 1986 and the Fair Sentencing Act of 2010, with prescription sedative and tranquilizer misuse as a negative control; weighted logistic regressions compared by Z-tests.",
 "can_establish": "Whether self-reported past-year crack use in the US household population changed differently from powder cocaine use and an untargeted drug after harsher crack sentences and after their easing.",
 "cannot_establish": "What caused the changes in use, effects on people in prison or other institutions, or effects on the same people over time.",
 "sample": {"n_total": 151870, "n_by_group": {"ADAA cohort (1985, 1988, 1990)": 21296, "FSA cohort (2009, 2012, 2013)": 130574},
  "recruitment": "Registry/community: nationally representative household survey (NSDUH), response rates 77% to 88% (Methods > Sample, 1st paragraph).",
  "selection_effects": "Non-institutionalized civilians only, so people in prison are missing; people reporting past-year prescription opioid misuse or heroin use were excluded."},
 "exposure": {"measurement": "Survey year before or after each federal sentencing law (policy exposure, not individual).", "polysubstance": "Adjusted for past-year alcohol, tobacco and marijuana use; people reporting past-year opioid misuse or heroin excluded."},
 "comparison": {"controls": "Pre-law survey year; powder cocaine and prescription sedative or tranquilizer misuse as comparison outcomes.", "unmeasured_premorbid": "Price, supply, purity, campaigns and state laws not measured."},
 "outcomes": {"instruments": "Self-reported past-year use in the NSDUH interview.", "operationalization": "Past-year crack or freebase use (1985 built from any past-year cocaine plus lifetime freebase); powder cocaine without base; prescription sedative or tranquilizer misuse.", "n_outcomes_tested": 3, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Table 2: crack 0.72 (SE 0.153), powder 0.59 (0.080), prescription 0.42 (0.078) after the 1986 law; 0.75 (0.167), 0.81 (0.074), 1.00 (0.091) after the 2010 law; Z-tests P = 0.42, 0.05, 0.13.", "covariates": "Age, race, sex, marital status, education, income, past-year alcohol, tobacco and marijuana use.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "No differential decline in crack use relative to powder cocaine or an untargeted drug after the 1986 law, and no rise after the 2010 law.", "claimed": "Abstract and Conclusions: mandatory minimum sentencing may not be an effective deterrent; the authors state they do not identify what did drive use.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted"},
 "funding": {"funder": "No external funding (Acknowledgments).", "declared_conflicts": "Not stated in the text read."},
 "what_would_settle_it": "Comparisons across places or countries that changed drug sentences at different times, with measured supply and price, and data that include people in prison.",
 "risk_of_bias": robe([(D[0], "high", "National trends in supply, price and campaigns not measured; one negative control only."), (D[1], "low", "Policy dates are known."), (D[2], "some-concerns", "Households only; people in prison excluded."), (D[3], "low", "Not applicable."), (D[4], "some-concerns", "Respondents with missing covariates dropped; numbers not reported."), (D[5], "some-concerns", "Self-reported use; 1985 crack measure built indirectly."), (D[6], "low", "All three drugs and both laws reported.")], "high", "A useful test of the pattern deterrence predicts, but repeated before-and-after surveys cannot separate the laws from other national changes, and crack use was rare, so its estimates are wide."),
 "key_findings": [
  {"finding": "After the 1986 law, crack use showed no significant change (0.72, SE 0.153) while powder cocaine (0.59) and untargeted prescription drug misuse (0.42) fell; the declines did not differ significantly.", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 2"},
  {"finding": "After the 2010 law, crack use did not change (0.75), powder fell (0.81) and prescription misuse did not change (1.00).", "page": "PMC HTML", "locator": "Results, 4th paragraph; Table 2"},
  {"finding": "Black respondents were more likely to report crack use (2.59; 2.58) and less likely to report powder or prescription misuse.", "page": "PMC HTML", "locator": "Results, 2nd paragraph"}],
 "verification": V("PMC open-access full text, PMC6267913 (pmc.txt, all sections and tables)")}
cards["methylphenidate/sc_mccabe_2023"] = {
 "id": "sc_mccabe_2023", "substance": "methylphenidate", "reference": "mccabe_2023", "design": "prospective-cohort",
 "design_detail": "Monitoring the Future multicohort national panel: US 12th graders (baseline 2005-2017) followed with three surveys to ages 23-24; GEE logistic models of past-year cocaine or methamphetamine use and initiation by baseline stimulant therapy and misuse.",
 "can_establish": "Whether teenagers who reported ADHD stimulant treatment or stimulant misuse at about 18 differed from classmates in later self-reported cocaine or methamphetamine use.",
 "cannot_establish": "Whether treatment protects or harms (no untreated teenagers with ADHD, no severity, dose or adherence), or anything about youths not in school.",
 "sample": {"n_total": 5034, "n_by_group": {"stimulant therapy only": 294, "therapy and misuse": 176, "misuse only": 671, "neither": 3459},
  "recruitment": "Community/school: national samples of 12th graders in public and private schools (Methods, 1st paragraph).",
  "attrition": "Weighted retention 55.3%; weights adjust for attrition.",
  "selection_effects": "Students who dropped out or were home-schooled are not sampled; attrition may be selective."},
 "exposure": {"measurement": "Self-report at baseline: ever taken a prescription stimulant for ADHD under a physician's supervision; misuse without a physician's orders.", "polysubstance": "Baseline cigarette, binge drinking, marijuana, prescription opioid misuse, cocaine and methamphetamine use adjusted for."},
 "comparison": {"controls": "Classmates reporting neither therapy nor misuse (Table 3); all never treated with misuse adjusted (Table 2).", "unmeasured_premorbid": "ADHD diagnosis and severity, dose, adherence, non-drug therapy, peers with access to drugs."},
 "outcomes": {"instruments": "Self-reported number of occasions of cocaine and methamphetamine use.", "operationalization": "Past-year use (prevalence) and new use among those with none by baseline (incidence) at 19-24.", "n_outcomes_tested": 6, "multiplicity_correction": "Significance threshold set at two-sided alpha .001."},
 "analysis": {"effect_sizes": "Therapy only vs neither: AOR 1.51 (0.63-3.67) prevalence, 1.06 (0.33-3.46) incidence; misuse only: 1.93 (1.19-3.13) and 2.64 (1.54-4.55) (Table 3).", "covariates": "Sex, race and ethnicity, parents' education, urbanicity, region, cohort year, grades, baseline substance use, nonstimulant therapy, discontinued therapy.", "preregistration": "unknown"},
 "interpretation_gap": {"results_show": "No detectable difference for treated teenagers; higher odds after misuse.", "claimed": "Conclusions: no difference from controls, which suggested a potential protective effect; misuse a strong signal.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted"},
 "funding": {"funder": "Not given in the text read (funding section not in pmc.txt).", "declared_conflicts": "Not given in the text read."},
 "what_would_settle_it": "Cohorts that follow teenagers diagnosed with ADHD, treated and untreated, with severity, dose and adherence measured, into adulthood.",
 "risk_of_bias": robe([(D[0], "high", "Who is treated is not addressed; comparison group lacks ADHD status."), (D[1], "some-concerns", "Self-reported ever-treatment, measured once."), (D[2], "some-concerns", "In-school students only."), (D[3], "some-concerns", "Treatment after baseline not followed."), (D[4], "high", "Weighted retention 55.3%."), (D[5], "some-concerns", "Self-reported drug use; under-reporting likely."), (D[6], "low", "Prevalence and incidence, adjusted and unadjusted, all reported.")], "high", "A large national cohort, but self-report, heavy attrition and no untreated ADHD group limit it to showing no detectable difference from classmates."),
 "key_findings": [
  {"finding": "Teenagers with stimulant therapy for ADHD did not differ significantly from never-treated or untreated-and-not-misusing classmates in later cocaine or methamphetamine use or initiation.", "page": "PMC HTML", "locator": "Results, 2nd and 3rd paragraphs; Tables 2 and 3"},
  {"finding": "Misuse only: weighted incidence 19.81% vs 3.53%; adjusted odds ratio 2.64 (1.54-4.55) for starting cocaine or methamphetamine.", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 3"}],
 "verification": V("PMC open-access full text, PMC10336617 (pmc.txt, all sections and tables; supplement not read)")}
cards["alcohol/sc_conner_2021"] = {
 "id": "sc_conner_2021", "substance": "alcohol", "reference": "conner_2021", "design": "retrospective-cohort",
 "design_detail": "Houston time series 2007-2019 of crash traumas at the two level 1 trauma centres and county impaired-driving convictions, modelled against Uber's hourly ride volume (from 2014) and Google search volume with Poisson regression.",
 "can_establish": "Whether crash traumas and convictions in one city changed after Uber arrived and moved with Uber ride volume.",
 "cannot_establish": "That Uber caused the changes, or what happened in other cities or at lower-level trauma centres.",
 "sample": {"n_total": 23491, "n_by_group": {"crash traumas 2007-2013": 15157, "crash traumas 2014-2019": 8334, "impaired-driving convictions": 93742},
  "recruitment": "Registry: hospital trauma registries and District Attorney records (Methods).",
  "selection_effects": "Level 1 centres only; convictions depend on policing and prosecution."},
 "exposure": {"measurement": "Uber rides per hour, indexed and thresholded by Uber; Google Trends monthly search volume.", "polysubstance": "Not applicable; alcohol involvement not measured per patient."},
 "comparator_note": "",
 "comparison": {"controls": "Years before Uber (2007-2013).", "unmeasured_premorbid": "Other changes over the years (policing, road safety, economy) not modelled beyond year, month, weekday, day or night and miles driven."},
 "outcomes": {"instruments": "Trauma registry records; conviction records.", "operationalization": "Hourly crash traumas; daily impaired-driving convictions (guilty pleas, convictions, probation).", "n_outcomes_tested": 2, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Uber volume IRR 0.33 (0.17-0.67) per 1000 indexed rides for crash traumas; convictions not directly linked with Uber volume; yearly trend 0.76 (0.71-0.80).", "covariates": "Year, month, weekday, day or night, log vehicle miles traveled; alcohol sales for convictions.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Fewer peak-hour crash traumas after Uber and with more Uber rides; convictions fell over time but not with Uber volume.", "claimed": "Abstract: rideshare use associated with a significant, geographically linked reduction in convictions (0.76, 0.73-0.78); conclusion that rideshares may be an effective means of reducing impaired driving.", "gap_assessment": "minor"},
 "replication": {"status": "mixed"},
 "funding": {"funder": "Not given in the text read.", "declared_conflicts": "Not given in the text read."},
 "what_would_settle_it": "Multi-city designs with ride volume, alcohol involvement per crash and staggered entry.",
 "risk_of_bias": robe([(D[0], "high", "Single-city time trends; other changes not measured."), (D[1], "some-concerns", "Ride volume indexed with an undisclosed threshold; no Lyft data."), (D[2], "some-concerns", "Level 1 centres only."), (D[3], "low", "Not applicable."), (D[4], "low", "Registry data; 2019 convictions excluded as pending."), (D[5], "some-concerns", "Convictions reflect enforcement as well as driving."), (D[6], "some-concerns", "Abstract and Results differ on convictions.")], "high", "Large registry counts, but a single-city before-and-after design that cannot separate Uber from other changes."),
 "key_findings": [
  {"finding": "Peak-hour crash traumas fell 23.8% (0.26 to 0.21 per hour) after Uber; Uber volume IRR 0.33 (0.17-0.67).", "page": "PMC HTML", "locator": "Results > Trauma Data, 1st paragraph; Results > Uber Regression Results, 1st paragraph"},
  {"finding": "Uber volume did not directly affect conviction rates; convictions fell 22.5 to 19.0 per day.", "page": "PMC HTML", "locator": "Results > Impaired Driving Data, 1st paragraph; Results > Uber Regression Results, 2nd paragraph"}],
 "verification": V("PMC open-access full text, PMC8190695 (pmc.txt, all sections and the Table; supplement not read)")}
del cards["alcohol/sc_conner_2021"]["comparator_note"]
cards["alcohol/sc_burtch_2021"] = {
 "id": "sc_burtch_2021", "substance": "alcohol", "reference": "burtch_2021", "design": "cross-sectional",
 "design_detail": "Difference-in-differences on yearly BRFSS area-level counts in 113 US metropolitan areas, 2010-2016, using Uber's staggered entry; fixed-effects Poisson regression split by population density.",
 "can_establish": "Whether the share of survey respondents reporting any or binge drinking changed after Uber entered an area, relative to areas not yet entered.",
 "cannot_establish": "Changes in the same people, why drinking changed, or effects in areas outside the survey's sampling rules.",
 "sample": {"n_total": None, "n_by_group": {"metropolitan areas": 113},
  "recruitment": "Registry/community: CDC BRFSS Selected Metropolitan Area Risk Trends counts (Methods > Data).",
  "selection_effects": "Only areas meeting BRFSS sampling criteria, mostly larger and denser."},
 "exposure": {"measurement": "Uber entry year from press releases and Uber's website.", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Areas Uber had not yet entered (staggered rollout), with area and year fixed effects.", "unmeasured_premorbid": "Time-varying local changes timed with entry."},
 "outcomes": {"instruments": "BRFSS self-reported drinking.", "operationalization": "Any drinking in the prior 30 days; binge drinking (past week in the Methods, prior 30 days in the Table 1 note).", "n_outcomes_tested": 2, "multiplicity_correction": "Bonferroni (one-tailed threshold 0.025)."},
 "analysis": {"effect_sizes": "Binge drinking, high density +0.71 points (0.13 to 1.29), about 4% relative; low density -0.12 (-1.31 to 1.07); any drinking not significant (Table 2).", "covariates": "Area and year fixed effects; respondent counts as exposure.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "No change in any drinking; a small rise in binge drinking in denser areas, not significantly different from less dense areas.", "claimed": "Conclusions: ride-hailing associated with an increase in binge drinking; health messaging should emphasize binge drinking. Abstract misprints the low-density any-drinking figure.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted"},
 "funding": {"funder": "Not given in the text read.", "declared_conflicts": "None declared (Conflicts of Interest note)."},
 "what_would_settle_it": "Individual-level panels of drinking before and after ride-hailing arrives, in many places.",
 "risk_of_bias": robe([(D[0], "some-concerns", "Staggered rollout and flat pre-trends, but time-varying confounding possible."), (D[1], "low", "Entry dates public."), (D[2], "some-concerns", "Areas meeting BRFSS criteria only."), (D[3], "low", "Not applicable."), (D[4], "some-concerns", "Areas enter and leave the sample."), (D[5], "some-concerns", "Self-reported drinking; inconsistent binge window."), (D[6], "some-concerns", "Density split chosen by the authors; abstract misprint.")], "some-concerns", "A reasonable natural-experiment design on area counts; the binge finding is small and only just passes the authors' corrected threshold."),
 "key_findings": [
  {"finding": "Binge drinking rose 0.71 percentage points (0.13 to 1.29), about 4% relative, in high-density areas after Uber entry; any drinking did not change significantly.", "page": "PMC HTML", "locator": "Results > Statistical Analysis, 1st paragraph; Table 2"},
  {"finding": "The binge result held with two other density measures (Table 3) and showed no pre-entry trend.", "page": "PMC HTML", "locator": "Results > Robustness and Sensitivity Results, 1st and 2nd paragraphs"}],
 "verification": V("PMC open-access full text, PMC7875688 (pmc.txt, all sections and tables; appendix not read)")}
for k, c in cards.items():
    p = ROOT / "data/study-cards/_incoming" / (k + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(p)
