#!/usr/bin/env python3
"""Writer 1653 (h36): slim study cards for park_2025 and wunderli_2018."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
VER = lambda src: {"status": "first-pass", "first_pass_by": "AI reader 1653 (v65 writer)", "first_pass_on": "2026-12-18", "source_read": src}
park = {
 "id": "sc_park_2025", "substance": "methylphenidate", "reference": "park_2025", "design": "meta-analysis",
 "design_detail": "Systematic review and random-effects (REML) meta-analysis of randomised controlled trials of methylphenidate against placebo or standard therapy in brain diseases; PROSPERO CRD42024563826; 8 databases searched to 4 November 2024; analysed by outcome domain with disease subgroups.",
 "can_establish": "Pooled short-term effects of methylphenidate against placebo or standard therapy on cognition, motor function, daily activities, mood, fatigue and vital signs in trials in brain injury, stroke, Parkinson's, Alzheimer's, other dementias and multiple sclerosis.",
 "cannot_establish": "Whether the gains are large enough to matter to patients (not analysed), long-term benefit or safety (most follow-up under 2 months), effects in small subgroups (one multiple sclerosis trial), or which amount or length of treatment works.",
 "sample": {"n_total": 1369, "n_by_group": {"traumatic brain injury": 444, "stroke": 128, "Parkinson's disease": 149, "Alzheimer's disease": 584, "other dementias": 38, "multiple sclerosis": 26},
  "recruitment": "33 randomised trials found in 6 international and 2 Korean databases plus citation searches (Results, Study identification, 1st paragraph).",
  "inclusion_exclusion": "Randomised trials only; placebo or standard therapy comparator; trials with active comparators, open-label designs or insufficient data excluded.",
  "demographics": "Ages 10.7 to 78; brain-injury trials younger on average than the others (Discussion, 2nd paragraph).",
  "selection_effects": "Trials lacking usable statistics (10) or with active comparators (4) were excluded; Egger's test significant for depression and systolic blood pressure."},
 "exposure": {"measurement": "Methylphenidate as given in each trial.", "dose_frequency_duration_route": "Study conditions only: single doses to 30 weeks, varying widely between trials (Table 1).", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Placebo or standard therapy within each trial.", "unmeasured_premorbid": "Not applicable (randomised trials)."},
 "outcomes": {"instruments": "GCS, MMSE, attention and executive tests, Fugl-Meyer, UPDRS, freezing of gait, Barthel/FIM, quality-of-life scales, apathy and depression scales, fatigue scales, vital signs, weight, adverse events.",
  "operationalization": "Change from baseline; MD or SMD with 95% CI; the instrument used in at least two trials chosen per outcome; longest follow-up taken.",
  "n_outcomes_tested": 16, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Attention SMD 0.43 (0.03 to 0.84); daily activities SMD 0.71 (0.37 to 1.06); apathy SMD −0.60 (−0.95 to −0.26); depression SMD −0.50 (−0.94 to −0.05); Fugl-Meyer 0.66 (0.13 to 1.18); pulse MD 0.28 (0.10 to 0.47); others not significant (Table 2).", "preregistration": "registered"},
 "interpretation_gap": {"results_show": "Modest pooled gains in a few domains, varying by disease and between trials; no change in consciousness, global cognition, executive function, fatigue or quality of life; slight pulse rise.",
  "claimed": "The highlights say methylphenidate improves attention, motor function, apathy and depression and that its safety profile is favourable; the Discussion notes the motor gain is below the minimum important difference and that clinical relevance was not tested (Discussion, 5th and 9th paragraphs).", "gap_assessment": "minor"},
 "replication": {"status": "n/a", "where_it_stands": "Earlier reviews were limited to brain injury (Introduction, 3rd paragraph); this one covers several brain diseases."},
 "funding": {"funder": "Special Research Fund for Brain & Neuro Rehabilitation, 2024.", "declared_conflicts": "None declared."},
 "what_would_settle_it": "Larger, longer trials per disease with standardised protocols and outcomes judged against the minimum clinically important difference.",
 "risk_of_bias": {"instrument": "AMSTAR 2", "domains": [
   {"domain": "2. Protocol registered before the review (critical)", "judgment": "yes", "note": "PROSPERO CRD42024563826."},
   {"domain": "4. Comprehensive literature search (critical)", "judgment": "partial-yes", "note": "Eight databases, no language limit, citation searching; the full strategy is in a supplement not read."},
   {"domain": "7. List of excluded studies with justification (critical)", "judgment": "no-information", "note": "Reasons for 25 exclusions are counted in the text; a list is not in the text read."},
   {"domain": "9. Satisfactory risk-of-bias assessment of included studies (critical)", "judgment": "yes", "note": "RoB 2 by two reviewers: 9 low, 24 some concerns."},
   {"domain": "11. Appropriate statistical methods for meta-analysis (critical)", "judgment": "yes", "note": "Random-effects REML; heterogeneity reported, often high."},
   {"domain": "13. Risk of bias accounted for when interpreting results (critical)", "judgment": "no", "note": "Results are not analysed or discussed by risk of bias."},
   {"domain": "15. Publication bias investigated and discussed (critical)", "judgment": "yes", "note": "Funnel plots and Egger's test; significant for depression and systolic blood pressure, discussed."}],
  "overall": "low-confidence", "reasoning": "Registered and searched widely, but results are not weighed by the trials' risk of bias and heterogeneity is high; provisional, as the supplement was not read."},
 "key_findings": [
  {"finding": "33 trials, 1,369 participants: brain injury 14 trials, stroke 5, Parkinson's 4, Alzheimer's 7, other dementias 2, multiple sclerosis 1.", "page": "PMC HTML", "locator": "RESULTS > Study identification and characteristics, 1st and 2nd paragraphs"},
  {"finding": "Attention SMD 0.43 (0.03 to 0.84), significant only in brain injury (0.30, 0.06 to 0.54); consciousness, global cognition and executive function not significant.", "page": "PMC HTML", "locator": "RESULTS > Level of consciousness and cognition, 1st paragraph"},
  {"finding": "Daily activities SMD 0.71 (0.37 to 1.06) in Alzheimer's and stroke; apathy −0.60 in Alzheimer's; depression −0.50 in Parkinson's, stroke and brain injury; fatigue and quality of life not significant.", "page": "PMC HTML", "locator": "RESULTS > ADL and quality of life; Mood and fatigue"},
  {"finding": "Pulse MD 0.28 (0.10 to 0.47); blood pressure and weight not significant; mild stomach discomfort, insomnia, appetite suppression; no serious adverse events identified; single trials record stopping for delusions, hallucinations, irregular heartbeat, and more falls.", "page": "PMC HTML", "locator": "RESULTS > Side effects, 1st paragraph; Table 1"},
  {"finding": "Limits: no MCID analysis, high heterogeneity, small subgroups, most follow-up under 2 months, possible reporting bias for depression.", "page": "PMC HTML", "locator": "DISCUSSION, 9th paragraph"}],
 "reporting_issues": [{"issue": "The Fugl-Meyer effect is called an SMD in the Results text and an MD in Table 2 and the Discussion; attention I² is 82.89% in the text and 82.80% in Table 2; Table 2 labels the attention and executive rows without their Cognition category.", "page": "PMC HTML", "consequence": "Minor; the answer gives the value with both labels noted."}],
 "verification": VER("PMC full text PMC12438567 (all sections, Tables 1 and 2; figures and supplements not in the text).")}
wund = {
 "id": "sc_wunderli_2018", "substance": "mdma", "reference": "wunderli_2018", "design": "cross-sectional",
 "design_detail": "Cross-sectional comparison within the Zurich Cocaine Cognition Study: 38 people who mainly used MDMA (hair-verified) and 56 matched MDMA-naive controls on empathy tasks (MASC, MET), two money games (Distribution and Dictator Game) and, in subgroups, plasma oxytocin; regression of cognitive empathy on hair MDMA within the MDMA group.",
 "can_establish": "Whether recently abstinent people who mainly use MDMA differ from people who never used it in cognitive and emotional empathy and fairness on lab tasks, and whether more MDMA in hair goes with lower cognitive empathy among them.",
 "cannot_establish": "Whether MDMA causes either difference (one time point), daily social life, or effects in people who use many drugs.",
 "sample": {"n_total": 94, "n_by_group": {"MDMA group": 38, "controls": 56},
  "recruitment": "Online media and flyers in Zurich; telephone screening (Methods > Participants, 1st paragraph).",
  "inclusion_exclusion": "MDMA as main drug, confirmed by hair analysis above cocaine and amphetamine; abstinence under 6 months; psychiatric, neurological disease, opioid use and daily cannabis use excluded.",
  "demographics": "Mean age 25.8 and 25.9; about 47% women in each group (Table 1).",
  "selection_effects": "Self-selected volunteers; 15 of 53 recruited people who used MDMA excluded; 26 of 38 nearly stimulant-free, so not typical of people who use many drugs; about 75% of controls reported in earlier papers."},
 "exposure": {"measurement": "Interview plus 6-month hair analysis by mass spectrometry; urine screens at testing.", "polysubstance": "Some cocaine and amphetamine (12 above hair cutoffs); cannabis, alcohol and nicotine self-reported and entered in the regression.", "abstinence_at_testing": "At least 3 days without illegal drugs, 24 hours without alcohol, urine-checked; last MDMA use on average 25.1 days before."},
 "comparison": {"controls": "56 MDMA-naive adults with no regular illegal drug use.", "matching": "Age, sex, verbal IQ, education, depression scores, weekly cannabis use.", "unmeasured_premorbid": "Empathy before any MDMA use unknown; the MDMA group had more ADHD symptoms, impulsivity and novelty seeking."},
 "outcomes": {"instruments": "MASC (film), MET (pictures), Distribution and Dictator Games with real money, plasma oxytocin in 24 of the MDMA group and 9 controls.", "operationalization": "Cognitive empathy domain score from MASC and MET z-scores; emotional empathy sum; combined payoff to self.", "n_outcomes_tested": None, "multiplicity_correction": "Combined scores to limit testing; P < .01 for correlations."},
 "analysis": {"effect_sizes": "Cognitive empathy d = .62 (MASC .50, MET .39); emotional empathy no difference; payoff to self d = .41; fair split 53% against 25%; within the MDMA group hair MDMA β = -.324 on cognitive empathy.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Better cognitive empathy and fairer play in the MDMA group on average; within it, more hair MDMA with lower cognitive empathy.",
  "claimed": "The authors call people who mainly use MDMA socially high-performing and suggest predisposition; they also say severe long-term use seems toxic to cognitive empathy while calling causal readings speculative (Discussion, 4th to 6th paragraphs).", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted"},
 "funding": {"funder": "Swiss National Science Foundation.", "declared_conflicts": "None for this work; one author reported industry funding and fees for other projects."},
 "what_would_settle_it": "A longitudinal study measuring empathy before first use and over continued use.",
 "risk_of_bias": {"instrument": "ROBINS-E", "domains": [
   {"domain": "Confounding", "judgment": "high", "note": "Matched on several factors, but traits before use unknown; the MDMA group differs in ADHD symptoms, impulsivity, novelty seeking and past cannabis use."},
   {"domain": "Measurement of the exposure", "judgment": "low", "note": "Hair analysis over 6 months plus urine screens."},
   {"domain": "Selection of participants", "judgment": "some-concerns", "note": "Self-selected volunteers; restriction to people who mainly used MDMA."},
   {"domain": "Measurement of the outcome", "judgment": "low", "note": "Standard computerised tasks and incentivised games."}],
  "overall": "high", "reasoning": "Careful exposure measurement, but a small cross-sectional comparison that cannot separate predisposition from effects of use."},
 "key_findings": [
  {"finding": "Cognitive empathy better in the MDMA group (d = .62; MASC .50; MET .39); emotional empathy no difference.", "page": "PMC HTML", "locator": "Results > Social Cognition, 1st and 2nd paragraphs; Table 2"},
  {"finding": "Less self-serving in money games (d = .41); fair split chosen by 53% against 25%.", "page": "PMC HTML", "locator": "Results > Social Decision-Making, 1st paragraph"},
  {"finding": "Within the MDMA group, more hair MDMA predicted lower cognitive empathy (β = -.324), after allowing for other drugs.", "page": "PMC HTML", "locator": "Results > Regression Models, 2nd paragraph"},
  {"finding": "More ADHD symptoms (d = .66), impulsivity (d = .53) and novelty seeking (d = .57) in the MDMA group.", "page": "PMC HTML", "locator": "Results > Clinical Measures, 1st paragraph; Table 3"},
  {"finding": "Limits: self-reported alcohol, nicotine and cannabis; harm rests on a correlation; 26 nearly stimulant-free participants may not generalise.", "page": "PMC HTML", "locator": "Discussion, 5th paragraph"}],
 "reporting_issues": [{"issue": "The abstract gives β = -.34, t = -2.12 for hair MDMA on cognitive empathy; the Results give β = -.324, t = -2.13 (the figure legend r = -.34).", "page": "PMC HTML", "consequence": "Minor; the answer gives both."}],
 "verification": VER("PMC full text PMC5888715 (all sections, Tables 1 to 3; figures and supplements not in the text).")}
for c, folder in ((park, "methylphenidate"), (wund, "mdma")):
    p = ROOT / "data" / "study-cards" / "_incoming" / folder / f"{c['id']}.json"
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"); print("wrote", p)
