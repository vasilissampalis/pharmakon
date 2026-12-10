import json, pathlib
R = pathlib.Path("/home/claude/pharmakon/data/study-cards/_incoming")
D = "2026-12-10"
BY = "AI reader 1149 (v65 writer)"

def ver(src):
    return {"status": "first-pass", "first_pass_by": BY, "first_pass_on": D, "source_read": src}

def robins(domains, overall, reasoning):
    return {"instrument": "ROBINS-E", "domains": [{"domain": d, "judgment": j, "note": n} for d, j, n in domains],
            "overall": overall, "reasoning": reasoning}

cards = {}
cards[("cross-cutting", "sc_white_2012")] = {
 "id": "sc_white_2012", "substance": "cross-cutting", "reference": "white_2012", "design": "prospective-cohort",
 "design_detail": "1970 British Cohort Study: IQ at 5 and 10 related to self-reported illegal drug use ever by 16 and in the past 12 months at 30, by thirds of IQ, men and women separately, with stepwise adjustment (pp. 767-769).",
 "can_establish": "Whether childhood IQ went with later self-reported drug use in this British generation, independent of measured social position and teenage distress.",
 "cannot_establish": "That IQ causes drug use, anything about drug problems, or use between 16 and 30 (not asked).",
 "sample": {"n_total": 7946, "n_by_group": {"men (IQ at 10)": 3818, "women (IQ at 10)": 4128},
  "recruitment": "All births in Great Britain, 5-11 April 1970 (16 571 enrolled), followed at 5, 10, 16, 26 and about 30 (p. 767).",
  "attrition": "68.1% (IQ at 5) and 69.7% (IQ at 10) of eligible cohort members included; 4986 to 7946 per comparison (pp. 767, 769).",
  "selection_effects": "People without drug data had slightly lower IQ (2.8 and 4.6 points) and more often manual-class parents; drug use at 16 did not predict taking part at 30 (p. 769)."},
 "exposure": {"measurement": "General ability score from four tests at 5 and from British Ability Scales at 10, scaled to mean 100, SD 15 (p. 768).",
  "polysubstance": "Polydrug use (three or more of cannabis, cocaine, amphetamines, ecstasy in the past year) analysed as its own outcome (p. 769)."},
 "comparison": {"controls": "Bottom third of IQ as reference.", "unmeasured_premorbid": "Personality, family drug use and peer factors not measured."},
 "outcomes": {"instruments": "Self-report questions on each drug, with a fictitious drug to detect false reports (p. 768).",
  "operationalization": "Ever use by 16; past-12-month use at 30 (p. 768).", "n_outcomes_tested": 7, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Odds ratios with 95% CIs by thirds of IQ (Tables 2-3, pp. 771-772).",
  "covariates": "Parents' social class (confounders); distress at 16, adult social class, income, education (intermediaries).", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Higher childhood IQ went with more self-reported cannabis use by 16 and more cannabis, cocaine and polydrug use at 30, more strongly in women.",
  "claimed": "The abstract and box say high childhood IQ may increase the risk of illegal drug use or of substance abuse (pp. 767, 773), causal and problem wording for an association with use.",
  "gap_assessment": "minor"},
 "replication": {"status": "replicated", "where_it_stands": "The same team found the same direction in the 1958 British cohort (White, Gale & Batty, 2012, card sc_white_2012b)."},
 "funding": {"funder": "British Heart Foundation, Cancer Research UK, ESRC, MRC, Welsh Assembly government, Wellcome Trust (p. 773).", "declared_conflicts": "None (p. 773)."},
 "what_would_settle_it": "Cohorts in other countries and generations with measures of drug problems as well as use, and of personality and peers.",
 "risk_of_bias": robins([
  ("Confounding", "some-concerns", "Parents' social class adjusted; personality and family factors not."),
  ("Selection", "some-concerns", "About 30% of eligible members not analysed, with slightly lower IQ."),
  ("Measurement of outcome", "some-concerns", "Self-reported use; fictitious-drug check."),
  ("Reporting", "some-concerns", "Table 3 repeats the men's values in two women's rows; abstract and methods define polydrug use differently.")],
  "some-concerns", "Slim card; used in cl_gen_iq_childhood."),
 "key_findings": [
  {"finding": "Top against bottom third of IQ at 10, fully adjusted: past-year cannabis at 30 men OR 2.25 (1.78-2.85), women 3.25 (2.41-4.40); cocaine men 2.34 (1.65-3.32), women 3.42 (2.03-5.76); polydrug men 1.99 (1.32-3.00), women 4.27 (2.11-8.68); cannabis by 16 men 3.07, women 4.62.", "page": "p. 772", "locator": "Table 3"},
  {"finding": "IQ at 5: past-year cannabis at 30 men 1.83 (1.46-2.29), women 2.25 (1.71-2.97).", "page": "p. 771", "locator": "Table 2"},
  {"finding": "Mean IQ at 10, past-year cannabis at 30 against none: men 104.65 against 99.04; women 105.73 against 98.10.", "page": "p. 770", "locator": "Table 1"}],
 "verification": ver("PDF PDFs/General/white_2012_jech_2011_200252.pdf (online-first version, all 8 pages, printed pages 767-774 as prep.json gives them); Tables 1-3 checked on the rendered page.")
}
cards[("cross-cutting", "sc_white_2012b")] = {
 "id": "sc_white_2012b", "substance": "cross-cutting", "reference": "white_2012b", "design": "prospective-cohort",
 "design_detail": "1958 National Child Development Study (brief communication): IQ at 11 related to self-reported lifetime illegal drug use at 42, per 1 SD, men and women separately, with stepwise adjustment (pp. 654-656).",
 "can_establish": "Whether childhood IQ went with having ever used illegal drugs by middle age in this British generation, independent of measured background.",
 "cannot_establish": "That IQ causes drug use, the timing or pattern of use, or drug problems (too rare to study).",
 "sample": {"n_total": 6713, "n_by_group": {"men": 3509, "women": 3204},
  "recruitment": "All births in England, Wales and Scotland in one week of March 1958 (17,416) (p. 654).",
  "attrition": "11,413 interviewed at 42; 6713 (58.8%) with complete data analysed (p. 655).",
  "selection_effects": "Analysed group's IQ 102.40 against 97.83 in those not included (p. 655)."},
 "exposure": {"measurement": "General ability test of 40 verbal and 40 nonverbal items at 11, scaled to mean 100, SD 15 (pp. 654-655).",
  "polysubstance": "Each drug and 'any' drug analysed separately."},
 "comparison": {"controls": "Per 1 SD (15 points) of IQ.", "unmeasured_premorbid": "Personality and peer factors not measured."},
 "outcomes": {"instruments": "Self-report at 42 with a fictitious drug (p. 655).",
  "operationalization": "Lifetime use of each drug; past-year use too rare (p. 655).", "n_outcomes_tested": 9, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Odds ratios per 1 SD with 95% CIs (Table 2, p. 656).",
  "covariates": "Birth weight, parental social class, material disadvantage, childhood anxiety and antisocial behaviour, adult social class, age left education, distress.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Higher IQ at 11 went with more lifetime use of cannabis, mushrooms, amyl nitrate and any drug in both sexes, LSD in men, cocaine and amphetamines in women.",
  "claimed": "The discussion says high childhood IQ may prompt behaviours potentially harmful to health (p. 656); the text prints some ORs and prevalences that differ from Table 2.",
  "gap_assessment": "minor"},
 "replication": {"status": "replicated", "where_it_stands": "Same direction in the 1970 British cohort by the same team (card sc_white_2012)."},
 "funding": {"funder": "Wellcome Trust fellowship (Batty), BBSRC, EPSRC, ESRC, MRC, British Heart Foundation, Cancer Research UK, Welsh Government (pp. 656-657).", "declared_conflicts": "None stated."},
 "what_would_settle_it": "Cohorts recording age at first use, patterns and problems, with personality and peer measures.",
 "risk_of_bias": robins([
  ("Confounding", "some-concerns", "Broad childhood and adult adjustment; personality not measured."),
  ("Selection", "some-concerns", "58.8% of those interviewed analysed; excluded had lower IQ."),
  ("Measurement of outcome", "some-concerns", "Self-reported lifetime use, recalled at 42.")],
  "some-concerns", "Slim card; used in cl_gen_iq_childhood."),
 "key_findings": [
  {"finding": "Per 1 SD of IQ at 11, fully adjusted, lifetime use by 42: men cannabis 1.28 (1.17-1.39), any 1.23 (1.13-1.34), mushrooms 1.26, amyl nitrate 1.19, LSD 1.28; women cannabis 1.30 (1.16-1.45), cocaine 1.66 (1.21-2.27), amphetamines 1.50 (1.22-1.83), amyl nitrate 1.79, mushrooms 1.52, any 1.30 (1.17-1.45).", "page": "p. 656", "locator": "Table 2"},
  {"finding": "Any drug ever by 42: men 1357 (38.7%), women 770 (24.0%); problem drug use 0.15%.", "page": "pp. 655-656", "locator": "Methods; Table 2"}],
 "verification": ver("PDF PDFs/General/white_2012_j_annepidem_2012_06_001.pdf (version of record, pp. 654-657, all 4 pages); Table 2 checked on the rendered page.")
}
cards[("methamphetamine", "sc_eze_2016")] = {
 "id": "sc_eze_2016", "substance": "methamphetamine", "reference": "eze_2016", "design": "prospective-cohort",
 "design_detail": "IDEAL cohort (US, 4 sites): caregiver-rated behaviour (CBCL) at 7.5 years in children exposed or not to methamphetamine before birth, with an early adversity index (birth to 3) tested as a mediator (PDF pp. 1-3).",
 "can_establish": "Whether exposed and matched unexposed children differed in caregiver-rated behaviour at 7.5, and how much of the link ran statistically through early adversity.",
 "cannot_establish": "That methamphetamine caused the differences (tobacco, alcohol, marijuana and poverty differ between groups), or outcomes after 7.5.",
 "sample": {"n_total": 290, "n_by_group": {"exposed": 146, "comparison": 144},
  "recruitment": "Mothers at delivery, 2002-2004, 7 hospitals in Los Angeles, Des Moines, Tulsa and Honolulu; 21% of eligible pairs consented (PDF p. 2).",
  "attrition": "290 of 412 (70.4%) analysed at 7.5; no differences from those not analysed except slightly smaller head circumference (PDF pp. 2-3).",
  "selection_effects": "Low consent; women who refused may have had more severe use."},
 "exposure": {"measurement": "Maternal self-report and/or meconium GC/MS (PDF pp. 1-2).",
  "polysubstance": "Exposed mothers used more tobacco (82.2% against 25.0%), alcohol and marijuana (Table II, PDF p. 3)."},
 "comparison": {"controls": "Matched within site on race, birth weight, insurance and maternal education (PDF p. 2).", "unmeasured_premorbid": "Maternal and family factors before pregnancy beyond those listed."},
 "outcomes": {"instruments": "Child Behavior Checklist 6-18, read to the caregiver (PDF p. 3).",
  "operationalization": "T scores for externalizing, internalizing and total; raw syndrome scores (PDF p. 3).", "n_outcomes_tested": 8, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "Means (SD) and regression coefficients; mediation by PROCESS (PDF pp. 3-4).",
  "covariates": "Sex, prenatal tobacco, alcohol and marijuana, study site.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Exposed children scored higher on externalizing (56.8 against 54.2), rule-breaking and aggression, not on internalizing or total problems; 34% of the externalizing link ran through early adversity; mediation not significant for rule-breaking or aggression.",
  "claimed": "The abstract says early adversity significantly mediated the relationship between exposure and behavioural problems (PDF p. 1), though the indirect effects for rule-breaking and aggression were not significant (PDF p. 3).",
  "gap_assessment": "minor"},
 "replication": {"status": "not-attempted", "where_it_stands": "Same cohort as the team's earlier reports at 3, 5 and 6.5 years, summarized in Smith et al. (2015), card sc_smith_2015."},
 "funding": {"funder": "NIDA R01DA014918; NIH/NCATS UCLA CTSI; NCRR (PDF p. 1).", "declared_conflicts": "None (PDF p. 1)."},
 "what_would_settle_it": "Independent cohorts with biological exposure measures, blinded outcome raters and fuller adjustment for co-exposures and postnatal care, followed into adolescence.",
 "risk_of_bias": robins([
  ("Confounding", "high", "Co-use of tobacco, alcohol and marijuana and poverty differ strongly between groups; partly adjusted."),
  ("Measurement of exposure", "some-concerns", "Mostly self-reported."),
  ("Measurement of outcome", "some-concerns", "Caregiver report; authors note possible reporting bias (PDF p. 5)."),
  ("Selection", "some-concerns", "21% consent; 70% retained.")],
  "high", "Slim card; used in cl_meth_prenatal_children."),
 "key_findings": [
  {"finding": "CBCL at 7.5, exposed against comparison: externalizing 56.8 (10.9) against 54.2 (9.4), rule-breaking 2.9 against 2.2, aggressive 8.4 against 6.6 (P < .05); internalizing 51.6 against 50.1, total 54.8 against 53.3 (not significant).", "page": "PDF p. 4", "locator": "Table IV"},
  {"finding": "Early adversity index 2.95 against 1.97; caregiver changes 52% against 6%; extreme poverty 38% against 25%; low social position 18% against 6%.", "page": "PDF p. 4", "locator": "Table III"},
  {"finding": "34% of the externalizing link mediated by early adversity (significant); direct effect not significant (B = 1.75); rule-breaking 26% and aggression 29%, not significant.", "page": "PDF p. 3", "locator": "Results"}],
 "verification": ver("PDF PDFs/Methamphetamine/eze_2016_j_jpeds_2015_11_070.pdf (article-in-press version, PDF pages 1-6); Tables III and IV checked on the rendered page.")
}
cards[("methamphetamine", "sc_smith_2015")] = {
 "id": "sc_smith_2015", "substance": "methamphetamine", "reference": "smith_2015", "design": "narrative-review",
 "design_detail": "Narrative review by the IDEAL team of all published IDEAL reports (US cohort of 204 exposed and 208 matched children, plus a New Zealand cohort of 223 dyads), birth to 7.5 years (PDF pp. 6-9).",
 "can_establish": "What the IDEAL reports found, as summarized by their authors.",
 "cannot_establish": "Anything beyond the team's own summaries: figures are second-hand and mostly without intervals.",
 "sample": {"n_total": 412, "n_by_group": {"US exposed": 204, "US comparison": 208},
  "recruitment": "US: mothers at delivery at four sites with elevated methamphetamine use; 3,705 (21%) of eligible pairs consented (PDF p. 6).",
  "attrition": "Retention over 70% at each visit (PDF p. 8).",
  "selection_effects": "Many declined; those refusing may have had more severe problems (PDF p. 16)."},
 "exposure": {"measurement": "Maternal self-report and/or meconium toxicology; heavy use 3 or more days a week (PDF p. 7).",
  "polysubstance": "Exposed mothers used alcohol, tobacco and marijuana more often (PDF p. 10)."},
 "comparison": {"controls": "Matched on race, birth weight category, maternal education, insurance (PDF p. 7).", "unmeasured_premorbid": "Not addressed in the review."},
 "outcomes": {"instruments": "As in each IDEAL report (medical records, growth, NNNS, Bayley, CBCL, continuous performance and Stroop-like tasks).",
  "operationalization": "Varied by report.", "n_outcomes_tested": None, "multiplicity_correction": "Not reported."},
 "analysis": {"effect_sizes": "Mostly narrative; some Cohen's d values (PDF pp. 13-16).", "preregistration": "none"},
 "interpretation_gap": {"results_show": "No differences in birth defects, maternal complications or withdrawal needing medicine; smaller birth size and shorter stature to 3; some behaviour, attention and inhibitory-control differences, several only with heavy exposure; home environment linked to behaviour independent of exposure.",
  "claimed": "The authors call the absence of differences in newborn health reassuring and stress early adversity and the caregiving environment (PDF pp. 17-18); they also read growth differences between the US and New Zealand as a policy effect, which the data cannot show.",
  "gap_assessment": "minor"},
 "replication": {"status": "n/a", "where_it_stands": "A summary of one cohort's reports; the 7.5-year report is read in full (card sc_eze_2016)."},
 "funding": {"funder": "NIDA grant 1RO1DA014948; NCRR grants (PDF p. 2).", "declared_conflicts": "Not stated in the manuscript read."},
 "what_would_settle_it": "Independent prospective cohorts of children exposed before birth, followed into adolescence with blinded outcome assessment.",
 "risk_of_bias": {"instrument": "none-applicable", "domains": [
  {"domain": "Review method", "judgment": "high", "note": "Narrative summary of the team's own reports, no search or appraisal method."},
  {"domain": "Source cohort", "judgment": "some-concerns", "note": "Matched prospective cohort; self-reported exposure, co-exposures and low consent."}],
  "overall": "high", "reasoning": "Slim card; used in cl_meth_prenatal_children for second-hand findings only."},
 "key_findings": [
  {"finding": "No differences in facial dysmorphism, skeletal or cardiac defects, respiratory problems or withdrawal needing medicine; more NICU admissions, poor suck, less breastfeeding.", "page": "PDF p. 11", "locator": "Newborn Medical Outcomes"},
  {"finding": "Exposed children shorter with smaller heads at birth despite matching; shorter through 3 but growing at the same rate.", "page": "PDF p. 12", "locator": "Childhood Growth Effects"},
  {"finding": "Anxious/depressed problems and emotional reactivity at 3 and 5, externalizing and ADHD symptoms at 5; no group differences at 3 in another sample of 290.", "page": "PDF p. 14", "locator": "Childhood Behaviors"},
  {"finding": "No effects at 3 on language, gross motor or mental development; responsive homes linked with fewer behaviour problems independent of exposure.", "page": "PDF p. 15", "locator": "Motor, Cognitive & Language Outcomes; Childhood Behaviors"},
  {"finding": "Heavy exposure: poorer inhibitory control at 66 months (d = 0.73, 0.55); effects on neurodevelopment primarily through early adversity.", "page": "PDF p. 16", "locator": "Executive Functioning"}],
 "verification": ver("PDF PDFs/Methamphetamine/smith_2015_j_ntt_2015_07_006.pdf (accepted author manuscript, 35 PDF pages; PDF pages 1-18 of text read, tables not used).")
}
for (folder, cid), c in cards.items():
    p = R / folder; p.mkdir(parents=True, exist_ok=True)
    json.dump(c, open(p / f"{cid}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(p / f"{cid}.json")
