#!/usr/bin/env python3
"""Writer 1602, batch h35: slim study cards for bot_2026, zhang_2021, friedman_2026, weaver_2023."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D, W = "2026-12-18", "AI reader 1602 (v65 writer)"


def card(sub, ref, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, funding, settle, rob, kf, src):
    c = {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
         "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison,
         "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap, "replication": {"status": "not-attempted"},
         "funding": funding, "what_would_settle_it": settle, "risk_of_bias": rob,
         "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in kf],
         "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": src}}
    p = ROOT / "data/study-cards/_incoming" / sub / f"sc_{ref}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(p)


card("benzodiazepines", "bot_2026", "meta-analysis",
     "Systematic review (PROSPERO CRD42023405682) of 53 studies of benzodiazepines (mostly lorazepam; also zolpidem) for catatonia, with a targeted within-group meta-analysis of BFCRS change in 20 (sub)studies or single cases and a dose meta-regression.",
     "How much catatonia symptoms changed after benzodiazepine treatment in published, mostly uncontrolled studies.",
     "Whether the medicine caused the change (no control groups; a placebo effect cannot be excluded), or the right amount.",
     {"n_total": None, "recruitment": "PubMed, Embase, APA PsycInfo and Cochrane Central, searched March 2023 and February 2024; case series of 3 or more, cohorts and trials.",
      "selection_effects": "English and Dutch only; the most severe cases may have gone early to ECT or died; possible publication bias."},
     {"measurement": "Benzodiazepine given in hospital, by mouth, injection or vein; amounts extracted but not used here.", "polysubstance": "Not applicable."},
     {"controls": "None in all but one randomized crossover trial; within-group before-and-after change.", "unmeasured_premorbid": "Underlying psychiatric or bodily illness, baseline severity and treatment length not accounted for."},
     {"instruments": "Bush Francis Catatonia Rating Scale where reported; otherwise symptoms or diagnostic criteria.",
      "operationalization": "Remission: total resolution or BFCRS below 3; response: any partial reduction, where studies gave no definition.",
      "n_outcomes_tested": 2, "multiplicity_correction": "Not applicable."},
     {"effect_sizes": "Unweighted response 77%, remission 53% (55% in the abstract); BFCRS −11.50 (95% CI −14.11 to −8.89), d about 3 (abstract −11.88, d −3.15); I² 86.85%.", "preregistration": "registered-with-deviations"},
     {"results_show": "Large within-group falls in catatonia scores after benzodiazepines in uncontrolled studies.",
      "claimed": "Benzodiazepines are highly effective for catatonia.", "gap_assessment": "substantial"},
     {"funder": "Dutch Brain Foundation (Hersenstichting), no role in the study.", "declared_conflicts": "None declared."},
     "Randomized controlled trials of benzodiazepines in acute catatonia with standard outcome measures.",
     {"instrument": "AMSTAR 2", "domains": [
         {"domain": "2. Protocol registered before the review (critical)", "judgment": "yes", "note": "PROSPERO; GRADE planned but replaced by OCEBM levels, disclosed."},
         {"domain": "4. Comprehensive literature search (critical)", "judgment": "partial-yes", "note": "Four databases, no limits, but English and Dutch only."},
         {"domain": "5. Study selection in duplicate", "judgment": "yes", "note": "Two researchers, a third for conflicts."},
         {"domain": "9. Risk of bias assessed (critical)", "judgment": "partial-yes", "note": "OCEBM levels only, which the authors call a broad categorisation."},
         {"domain": "11. Appropriate meta-analysis methods (critical)", "judgment": "no", "note": "Pooled within-group change with assumed correlations and imputed SDs; heterogeneity high."},
         {"domain": "13. Risk of bias considered in interpreting results (critical)", "judgment": "yes", "note": "Limits and placebo effect discussed."},
         {"domain": "15. Publication bias investigated (critical)", "judgment": "yes", "note": "Funnel plot asymmetric."}],
      "overall": "critically-low", "reasoning": "Uncontrolled primary studies pooled as within-group change, with a critical item not met."},
     [("53 studies 1983-2023: 19 case series, 9 retrospective, 24 prospective open-label, 1 RCT; median 3.5 cases.", "Results > Characteristics of Included Studies, 1st paragraph"),
      ("Unweighted response 77%, remission 53% (abstract 55%).", "Results > Overall Effect, 1st paragraph"),
      ("BFCRS −11.50 points (−14.11 to −8.89), d about 3; I² 86.85%; possible publication bias.", "Results > Meta-Analysis, 2nd and 3rd paragraphs"),
      ("The one RCT (Ungvari 1999, long-lasting catatonia) found no significant effect.", "Discussion > Optimal Dosing Regimen..., 3rd paragraph"),
      ("No control groups; placebo effect cannot be excluded; severe cases may be missing.", "Discussion > Strengths and Limitations, 3rd and 4th paragraphs"),
      ("23%-45% did not respond sufficiently.", "Discussion > Future Research, 2nd paragraph")],
     "PMC HTML full text, PMC13327237 (all sections and Tables 1 and 2; figures and supporting information not read)")

card("benzodiazepines", "zhang_2021", "case-series",
     "Retrospective review of the records of 146 people in one US inpatient rehabilitation programme for disorders of consciousness, 2014-2018, and their zolpidem and lorazepam trials; no comparison group.",
     "How often trials of zolpidem or lorazepam were followed by a clear rise in arousal or function in one programme.",
     "Whether the medicines caused the gains (open-label, no controls, natural recovery), or results elsewhere.",
     {"n_total": 146, "recruitment": "All admissions to one specialised programme, 1 January 2014 to 31 October 2018.",
      "selection_effects": "Medicine and timing chosen by physicians' impression; 40 of 135 had no trial."},
     {"measurement": "Single trials of zolpidem or lorazepam, often repeated; amounts not used here.", "polysubstance": "Other medicines (amantadine) held steady where possible."},
     {"controls": "None; responders against non-responders.", "unmeasured_premorbid": "Injury severity, infections and other medical problems."},
     {"instruments": "Care team's observation in two therapy sessions; CRS-R not on all trial days.",
      "operationalization": "Positive: more aroused and/or significant functional gain leading to daily use; negative: drowsier or asleep.",
      "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
     {"effect_sizes": "Positive 11/95 (11.6%); zolpidem 5/79, lorazepam 6/43; anoxic injury lorazepam 4/14 against zolpidem 0/30 (p = 0.007).", "preregistration": "none"},
     {"results_show": "A minority of trials were followed by clear gains, differing by type of injury.",
      "claimed": "Type of injury may guide use; the authors advocate screening all such patients with these medicines.", "gap_assessment": "substantial"},
     {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
     "A large prospective study, then randomized blinded trials in patients defined by type of injury.",
     {"instrument": "none-applicable", "domains": [
         {"domain": "Selection", "judgment": "high", "note": "Trials given by physicians' choice."},
         {"domain": "Outcome measurement", "judgment": "high", "note": "Open-label, narrative judgement by the care team."},
         {"domain": "Confounding", "judgment": "high", "note": "Natural recovery and therapy gains."}],
      "overall": "high", "reasoning": "One facility's uncontrolled, unblinded records."},
     [("146 people: 87 traumatic, 48 anoxic, 11 stroke; stroke 0/3 zolpidem, 0/4 lorazepam.", "3. Results > 3.1, 1st paragraph"),
      ("Positive 11.6% (11/95); zolpidem 6.3% (5/79); lorazepam 14.0% (6/43); no adverse effects or events reported.", "3. Results > 3.1, 1st paragraph"),
      ("Traumatic: zolpidem 10.2%, lorazepam 6.9%; anoxic: lorazepam 28.6%, zolpidem 0% (p = 0.007).", "3. Results > 3.1, 2nd paragraph"),
      ("9 of 11 responders later stopped the medicine, mostly no longer needing it.", "3. Results > 3.2, 1st paragraph"),
      ("Negative response: drowsier or fell asleep; mostly open-label.", "2. Materials and Methods, 1st paragraph"),
      ("Limits: one facility, retrospective, open-label, subjective judgement, selection, natural recovery.", "4. Discussion > 4.2. Limitations")],
     "PMC HTML full text, PMC8226545 (all sections; Tables 1 to 4 not in the text)")

card("fentanyl-and-analogues", "friedman_2026", "registry",
     "Population-based descriptive analysis of all registered US overdose deaths, 1999-2024, from CDC WONDER, by substance involvement and race and ethnicity.",
     "How US overdose deaths and crude death rates changed from 2023 to 2024, by substance and group.",
     "Why deaths fell (not tested); final 2024 figures (provisional).",
     {"n_total": None, "recruitment": "All registered US deaths with an overdose underlying cause (CDC WONDER).",
      "selection_effects": "Multiracial people excluded from 2018; race coding limits, especially for American Indian and Alaska Native people."},
     {"measurement": "ICD-10 multiple-cause codes for the substances involved.", "polysubstance": "Fentanyl co-involvement separated out for each substance."},
     {"controls": "Earlier years.", "unmeasured_premorbid": "Not applicable."},
     {"instruments": "Death certificates.", "operationalization": "Overdose deaths and crude rates per 100 000.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
     {"effect_sizes": "National rate 23.7 per 100 000, down 24.4%; fentanyl without stimulants 31 193 to 19 673; with stimulants 41 583 to 28 062; stimulants without fentanyl 18 142 to 18 907.", "preregistration": "none"},
     {"results_show": "A sharp fall in 2024, mainly in fentanyl-involved deaths, with stimulant-only and xylazine shares rising and racial gaps narrowing slightly.",
      "claimed": "All four waves appear to be declining; large racial gaps remain.", "gap_assessment": "none"},
     {"funder": "US Centers for Disease Control and Prevention; National Institute on Drug Abuse.", "declared_conflicts": "One author reports fees from government and other bodies; one from a company, outside the work."},
     "Final 2024 and later years' records, and studies testing the causes of the fall.",
     {"instrument": "JBI-prevalence", "domains": [
         {"domain": "Sample frame appropriate", "judgment": "yes", "note": "All registered US deaths."},
         {"domain": "Valid methods to identify the condition", "judgment": "partial-yes", "note": "Death certificate codes; 2024 provisional."},
         {"domain": "Condition measured reliably", "judgment": "partial-yes", "note": "Race coding limits stated."}],
      "overall": "low", "reasoning": "National death records; provisional final year and race coding are the stated limits."},
     [("Rate 23.7 per 100 000 in 2024, down 24.4%; Black −29.3% (1.51 times national); American Indian and Alaska Native 50.8 (2.15 times, −20.1%).", "RESULTS, 3rd paragraph"),
      ("Fentanyl-involved deaths fell; stimulants without fentanyl rose to 23.8% of deaths.", "RESULTS, 2nd paragraph"),
      ("Wave 4 fell for the first time; xylazine in 8.3% to 12.6% of fentanyl deaths.", "RESULTS, 1st paragraph"),
      ("Causes not tested; possible drivers listed.", "DISCUSSION, 4th to 7th paragraphs"),
      ("Limits: provisional 2024 data; race categories; not pre-registered.", "DISCUSSION > Limitations; METHODS, 3rd paragraph")],
     "PMC HTML full text, PMC13486926 (journal version; all sections; figures not in the text)")

card("cannabis", "weaver_2023", "case-report",
     "CDC MMWR report of an OSHA inspection and state public health investigation of one cannabis production worker's fatal occupational asthma, with coworker interviews and air sampling.",
     "That fatal occupational asthma can occur in cannabis production and how exposure happened at one facility.",
     "How common it is, or anything about using cannabis; the cannabis allergy was not confirmed by tests.",
     {"n_total": 1, "recruitment": "One fatality investigated by OSHA; 10 coworkers interviewed.",
      "selection_effects": "A single case chosen because of the death."},
     {"measurement": "Job history, coworker accounts and air samples after a HEPA vacuum was fitted.", "polysubstance": "Past cigarette and cannabis smoking noted in 2016 records."},
     {"controls": "None.", "unmeasured_premorbid": "Earlier chronic cough (2016), asthma excluded then."},
     {"instruments": "Medical records, interviews, personal air sampling.", "operationalization": "Work-related symptoms; occupational asthma judged from history and timing.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
     {"effect_sizes": "One death; 4 of 10 coworkers with work-related breathing or skin symptoms.", "preregistration": "none"},
     {"results_show": "One worker's course consistent with fatal occupational asthma from cannabis dust.",
      "claimed": "Work in cannabis production is a risk for occupational allergies.", "gap_assessment": "minor"},
     {"funder": "Not stated; authors from CDC/NIOSH, OSHA and others.", "declared_conflicts": "Fellowship and agency support reported by some authors."},
     "Studies of how common occupational allergy is among cannabis workers, with allergen measurement and allergy testing.",
     {"instrument": "none-applicable", "domains": [
         {"domain": "Case confirmation", "judgment": "high", "note": "No skin or IgE tests; no autopsy."},
         {"domain": "Exposure assessment", "judgment": "some-concerns", "note": "Air sampled after controls were changed; allergen not measured."}],
      "overall": "high", "reasoning": "A single case reconstructed after death."},
     [("27-year-old woman, no previous asthma history (mother), symptoms after 3-4 months at work.", "Case Report, 1st paragraph"),
      ("Grinding and prerolls; vacuum without HEPA, visible dust escaped.", "Case Report, 2nd paragraph"),
      ("Fatal asthma attack at work, January 2022.", "Case Report, 4th paragraph"),
      ("4 of 10 coworkers with symptoms; dust and endotoxin below limits after HEPA.", "Public Health Investigation, 2nd paragraph"),
      ("2016 evaluation excluded asthma; cough put down to cigarette and marijuana smoking, reflux, rhinitis.", "Public Health Investigation, 1st paragraph"),
      ("Not confirmed by skin or IgE tests; allergen not measured.", "Discussion > Limitations")],
     "PMC HTML full text, PMC10684356 (all sections, the Box and notes)")
