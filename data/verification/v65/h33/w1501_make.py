#!/usr/bin/env python3
"""Writer 1501, batch h33: builds v65_w1501.json (claims), w1501_simple.json (lines) and four slim cards.
Run: python3 -I data/verification/v65/h33/w1501_make.py (from the repository root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1501 (v65 writer), from the PDF"
SRC = "PMC full text (PubMed Central HTML, fetched by scripts/editor/v65_pmc.py into the h33 scratch folder), read in full"


def A(ref, locator, locate, extracted, role="supports", quote=None, page="PMC HTML"):
    a = {"reference": ref, "study_card": "sc_" + ref, "page": page, "locator": locator, "locate": locate,
         "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
         "source_read": SRC}
    if quote: a["quote"] = quote
    return a


def V(n):
    return {"status": "draft", "drafted_by": "AI reader 1501 (v65 writer)", "drafted_on": D}


# ---------------------------------------------------------------- claim 1: brain growth in people
c1 = {
 "id": "cl_xc_brain_growth_people",
 "substance": "psilocybin",
 "section": 5,
 "statement": (
  "In people, the growth of brain connections that animal studies report after psychedelics and ketamine has not shown up "
  "clearly in the two kinds of measurement read here. A pre-registered systematic review and meta-analysis of 29 human studies "
  "(826 people; Calder et al., 2025, Molecular Psychiatry; funded by the University of Fribourg) pooled 104 comparisons of blood "
  "levels of brain-derived neurotrophic factor (BDNF), a growth protein widely used as a marker of neuroplasticity, after ketamine "
  "(17 studies), LSD (7), psilocybin (3), ayahuasca (2), MDMA (2) and esketamine, DMT, mescaline, rapastinel and scopolamine "
  "(1 each), against placebo and/or the level before the drug, in healthy volunteers (14 studies) and in patients, mostly with "
  "depression (16 studies). The combined effect was close to zero and not significant (standardized mean difference 0.024, "
  "p = 0.64; 0.02, 95% CI −0.08 to 0.13 in Table 2), with low heterogeneity (I² 22.64%) and no sign of publication bias, and "
  "there was no significant effect for ketamine (0.03, p = 0.65), the classic psychedelics together (0.048, p = 0.62), LSD "
  "(0.01, p = 0.93) or psilocybin (0.007, p = 0.97), nor in plasma or serum alone, nor in healthy people or people with "
  "depression alone. Studies with a placebo control and a baseline measurement, fewer missing values or a low risk-of-bias rating "
  "reported smaller effects, and among ketamine studies randomized parallel trials reported smaller effects than open-label "
  "ones; later measurements showed minimally larger effects (0.0005 per hour, p = 0.038). Most studies measured BDNF within "
  "48 hours (25 of 29), and responders and non-responders to treatment were not analysed separately, so slower changes, or "
  "changes only in people whose depression improves, are not ruled out. The authors offer two explanations: blood BDNF may not "
  "be a valid or reliable marker of quick changes in the brain (platelets hold 100 to 1000 times more BDNF than brain tissue, "
  "and in rodents ketamine raised plasma BDNF without raising brain BDNF), or the effects seen in animals may not occur in "
  "humans, or not to the same degree; brain imaging studies of ketamine that they cite are mixed (second-hand). In a separate "
  "open-label, single-arm brain-scan (PET) study in Denmark (Johansen et al., 2026, Translational Psychiatry; funders include "
  "Innovation Fund Denmark, Rigshospitalet, the Swedish Research Council, the Lundbeck Foundation and COMPASS Pathways, which the "
  "paper says had no other relation to the study), 15 healthy volunteers were scanned for SV2A, a protein of nerve endings used "
  "as a measure of synaptic density, before and one week after one dose of psilocybin given with psychological support. In the "
  "12 with complete data there was no statistically significant increase (mean change 2.3% in the frontal cortex, one-sided "
  "p = 0.29, and 3.0% in the hippocampus, p = 0.33; a second measure in all 15 showed almost none), and the study was stopped "
  "for futility at its planned interim analysis. In exploratory analyses, the 10 people dosed in a calm room with music reported "
  "more intense mystical-type experiences and more positive lasting effects three months later than the 5 dosed inside an MRI "
  "scanner, and the change in synaptic density differed by setting in the frontal cortex (difference 3.0 mL/cm³, 95% CI 0.4 to "
  "5.5; p = 0.03) but not clearly in the hippocampus (p = 0.09); in the room group alone, the rise of 5 to 6% had intervals that "
  "included no change (frontal cortex 1.1 mL/cm³, −0.5 to 2.7). The authors call the setting differences preliminary and "
  "hypothesis-generating: 9 of the 12 people with complete scans were in the room group, leaving 3 in the scanner group "
  "(editors' calculation from Table 1), there was no placebo group, and other studies found lower SV2A at a second scan, which "
  "may have hidden part of an increase. Psilocybin was well tolerated; one person was briefly anxious. Neither paper shows that "
  "these drugs leave the brain unchanged: healthy people may respond less than people with depression, few studies measured "
  "later than two days, and animal and cell findings stand (see the answer on psilocybin and brain cells in mice). "
  "Certainty: very low. Status: replicated."),
 "plain": (
  "Do psychedelics and ketamine make people's brains grow new connections? In animals they seem to. In people, the clearest "
  "tests so far have not shown it. A 2025 review pooled 29 studies of 826 people who took ketamine, LSD, psilocybin, ayahuasca, "
  "MDMA or similar drugs and found that BDNF, a blood marker used as a sign of brain growth, did not go up; the better-run "
  "studies found the smallest changes. A 2026 Danish study scanned the brains of 15 healthy people before and a week after one "
  "dose of psilocybin and found no clear rise overall in a marker of brain connections. People given psilocybin in a calm room "
  "with music reported stronger mystical experiences, and their scans changed somewhat more than those of people dosed inside a "
  "scanner, but only a few people were compared and the authors call this preliminary. The blood marker may be a poor window on "
  "the brain, and changes may come later or only in people with depression, so this does not show that the drugs leave the "
  "brain unchanged."),
 "population": ("Adults in 29 human studies with a comparison (placebo and/or the level before the drug), 826 people: healthy "
  "volunteers (14 studies) and patients with depression, bipolar depression, anxiety disorders or OCD (16 studies); and 15 "
  "healthy volunteers in Denmark (12 with complete scan data)"),
 "exposure": ("A single dose or, in six ketamine or rapastinel studies, repeated doses of ketamine, esketamine, LSD, psilocybin, "
  "ayahuasca, DMT, MDMA, mescaline, rapastinel or scopolamine given in research settings; in the PET study, one dose of "
  "psilocybin with psychological support, in a calm room with music or inside an MRI scanner"),
 "comparator": "Placebo and/or each person's own level before the drug; in the PET study, the same person's scan before the dose (no placebo group)",
 "outcome": ("Blood (plasma or serum) BDNF, mostly within 48 hours; brain SV2A density (a marker of synapses) in the frontal "
  "cortex and hippocampus one week after the dose"),
 "relation": "does-not-detectably-change",
 "magnitude": (
  "Calder et al. (2025): all drugs SMD 0.024, p = 0.64 (Table 2: 0.02, −0.08 to 0.13), I² 22.64%, Egger p = 0.15; ketamine "
  "0.03 (p = 0.65); classic psychedelics 0.048 (p = 0.62); LSD 0.01 (p = 0.93); psilocybin 0.007 (p = 0.97); timing 0.0005 per "
  "hour (p = 0.038); placebo and baseline against baseline only −0.31 (p = 0.031); missing values 0.77 (p = 0.029); high against "
  "low risk of bias 0.26 (p = 0.017). Johansen et al. (2026), n = 12: VT change 0.3 mL/cm³ (2.3%, one-sided p = 0.29) frontal "
  "cortex, 0.3 mL/cm³ (3.0%, p = 0.33) hippocampus; n = 15, BPND change −0.01 and 0.01; setting difference 3.0 mL/cm³ (0.4 to "
  "5.5, p = 0.03) frontal and 1.9 (−0.3 to 3.9, p = 0.09) hippocampus; room group 1.1 (−0.5 to 2.7) and 0.8 (−0.5 to 2.1); "
  "mysticality βMR −28 (p perm = 0.02); positive persisting effects βMR −33 (p perm = 0.01)."),
 "evidence": [
  A("calder_2025", "Abstract, Methods",
    "This analysis was pre-registered (PROSPERO ID: CRD42022333096) and funded by the University of Fribourg",
    "Pre-registered systematic review and meta-analysis (PROSPERO CRD42022333096), funded by the University of Fribourg; PubMed, "
    "Web of Science and PsycINFO searched for the effects of all available psychoplastogens on blood (peripheral) BDNF in humans, "
    "including ketamine, esketamine, LSD, psilocybin, ayahuasca, DMT, MDMA, scopolamine and rapastinel; risk of bias assessed with "
    "Cochrane tools; moderators analysed with meta-regressions and mixed effects models."),
  A("calder_2025", "Results › Included studies, 1st paragraph; Table 1, row 'Total'",
    "A total of 104 effect sizes from these 29 studies were included",
    "13,094 records after removal of duplicates; 1170 were clinical studies giving a psychoplastogen to adult humans; 29 studies "
    "measured BDNF after the drug, compared it with a control condition and had data available; 104 effect sizes from these 29 "
    "studies were pooled. Table 1 gives a total of 826 people analysed."),
  A("calder_2025", "Results › Included studies, 2nd paragraph",
    "The majority of these studies administered ketamine (N = 17), though some also used LSD",
    "Studies by drug: ketamine 17, LSD 7, psilocybin 3, ayahuasca 2, MDMA 2, and 1 each for esketamine, DMT, mescaline, rapastinel "
    "and scopolamine; six studies measured BDNF after repeated infusions (ketamine 5, rapastinel 1). Fourteen studies involved "
    "healthy people and 16 patient groups (depression 12, bipolar depression 3, anxiety disorders 2, OCD 1). Most studies "
    "measured BDNF in the first 48 h (25); a few ketamine studies measured it 7 to 26 days later (6)."),
  A("calder_2025", "Results › Effects of psychoplastogens on BDNF, 1st paragraph; Table 2, row 'All psychoplastogens'",
    "The combined effect size across all psychoplastogens was not significant (SMD = 0.024",
    "Combined effect across all psychoplastogens not significant: SMD 0.024, p = 0.64 (Table 2: 0.02, 95% CI –0.08 to 0.13); "
    "heterogeneity relatively low (I2 = 22.64%); no evidence of publication bias (p = 0.15). No significant effect for plasma or "
    "serum alone, nor for healthy people or people with depression alone. Later BDNF measurements went with minimally larger "
    "effects (SMD 0.0005, p = 0.038). Studies comparing change from baseline between drug and placebo reported lower effects than "
    "studies with a baseline measurement only (SMD -0.31, p = 0.031); studies with more missing data reported greater effects "
    "(0.77, p = 0.029), and studies rated at high risk of bias greater effects than those rated low (0.26, p = 0.017)."),
  A("calder_2025", "Results › Effects of psychoplastogens on BDNF, 2nd paragraph",
    "For ketamine, the overall effect size was not significant (SMD = 0.03, p = 0.65",
    "Ketamine: overall SMD 0.03, p = 0.65, not significant; no effect in plasma or serum, healthy people or people with "
    "depression. Randomized parallel-design trials reported significantly smaller effects than non-randomized open-label trials "
    "(SMD –0.26, p = 0.03), and trials at high risk of bias significantly larger effects than those at low risk (0.32, p = 0.04)."),
  A("calder_2025", "Results › Effects of psychoplastogens on BDNF, 3rd paragraph",
    "Classic psychedelics, when analyzed together, also had no significant effect on BDNF",
    "Classic psychedelics together: no significant effect on BDNF (SMD 0.048, p = 0.62), and none in plasma or serum alone; "
    "individually, LSD (SMD 0.01, p = 0.93) and psilocybin (SMD 0.007, p = 0.97) also showed no significant effect."),
  A("calder_2025", "Introduction, 3rd paragraph",
    "Increases in BDNF expression in the brain have been observed in rodents",
    "Animal background: increases in brain BDNF expression have been seen in rodents after ketamine, LSD, psilocin, MDMA and "
    "other psychoplastogens; many human studies have used blood BDNF as a simple marker of neuroplasticity.", role="qualifies"),
  A("calder_2025", "Discussion, 5th paragraph",
    "it is possible that peripheral BDNF levels are not valid or reliable markers",
    "The authors propose two explanations for the absence of an effect: blood BDNF may not be a valid or reliable marker of "
    "short-term changes in brain BDNF, or the pro-neuroplastic effects seen in animals may not occur in humans, or not to the "
    "same degree.", role="qualifies"),
  A("calder_2025", "Discussion › Reliability and validity of peripheral BDNF as a marker of drug-induced neuroplasticity, 2nd paragraph",
    "platelets contain 100-1000-fold more BDNF than brain tissue",
    "How much blood BDNF comes from the brain is unclear and may be low: BDNF crosses the blood-brain barrier poorly, blood BDNF "
    "also comes from other organs and is mostly stored in platelets, which contain 100 to 1000 times more BDNF than brain tissue; "
    "several human studies found no overall correlation between spinal-fluid and blood BDNF; in rodents, ketamine rapidly raised "
    "plasma BDNF without a matching rise in brain BDNF (animal finding).", role="qualifies"),
  A("calder_2025", "Discussion › Limitations, 1st paragraph",
    "this meta-analysis did not differentiate between treatment responders and non-responders",
    "Limits stated: sample handling and assay reliability vary and were often not reported; little variation in dose and age; "
    "most studies measured BDNF less than 48 h after the drug, while an earlier meta-analysis suggests blood BDNF changes in "
    "people may show only over several weeks; few studies with repeated ketamine infusions (fewer than 7); responders and "
    "non-responders were not separated, so effects may unfold more slowly or be specific to people whose depression responded; "
    "some patient groups were too small to analyse.", role="qualifies"),
  A("calder_2025", "Discussion › How can we measure psychoplastogen-induced neuroplasticity in humans?, 2nd paragraph",
    "Like with BDNF, however, some studies also find no change or even volume decreases",
    "Second-hand, as the authors cite them: ketamine may cause neuronal growth in some brain regions, particularly the "
    "hippocampus, but some studies find no change or even volume decreases; a study of SV2A after ketamine found no change in any "
    "healthy or patient group overall, though patients with lower SV2A at the start showed a significant increase in two "
    "frontal regions.", role="qualifies"),
  A("johansen_2026", "Methods › Study design and psilocybin intervention, 1st paragraph; Abstract",
    "The study was designed as an open label, group-sequential single arm intervention study",
    "Open-label, group-sequential, single-arm study in 15 healthy volunteers; power analysis: n = 15 to detect a 5% increase "
    "with power 0.8 (one-sided paired t-test, 0.05); a single interim analysis planned at n = 12 with complete data, allowing a "
    "stop for efficacy or futility. Baseline MRI and [11C]UCB-J PET of SV2A about one week before one oral dose of psilocybin, "
    "and follow-up scans one week after the session, in the frontal cortex and hippocampus."),
  A("johansen_2026", "Methods › Study design and psilocybin intervention, 2nd and 3rd paragraphs",
    "The psilocybin sessions took place in either an MRI scanner with a series",
    "Sessions took place either inside an MRI scanner during a series of functional MRI tasks (participants 1–5; 4 men, 1 woman) "
    "or in a designated intervention room with a curated music playlist (participants 6–15; 6 men, 4 women). Structured "
    "psychological support: preparation, support during dosing and an integration session by two facilitators; no formal "
    "psychotherapy."),
  A("johansen_2026", "Results › Effects of psilocybin on cerebral SV2A levels, 1st and 2nd paragraphs",
    "showed no statistically significant increase in VT following the psilocybin intervention",
    "Interim analysis, 12 participants with complete arterial blood data: no statistically significant increase; conditional "
    "power 24% with the hypothesized effect and 2% with the observed effect, below the pre-registered futility threshold of 50%, "
    "so the study was stopped for futility. Mean difference (SD) 0.3 (2.6) mL/cm3, one-sided p = 0.29, 2.3% in the frontal "
    "cortex; 0.3 (2.0) mL/cm3, p = 0.33, 3.0% in the hippocampus. A second measure (BPND) in all 15: −0.01 (0.35), p = 0.54, "
    "0.03% frontal cortex; 0.01 (0.28), p = 0.44, 1.01% hippocampus."),
  A("johansen_2026", "Results › Exploratory analyses, 1st and 2nd paragraphs",
    "reported significantly lower intensity of mysticality",
    "Exploratory: people dosed in the MR scanner reported significantly lower intensity of mystical-type experience (βMR = −28, "
    "permutation p = 0.02) and lower positive persisting effects three months later (βMR = −33, permutation p = 0.01); "
    "negative persisting effects did not differ significantly (permutation p = 0.29). These are self-reported questionnaires."),
  A("johansen_2026", "Results › Exploratory analyses, 3rd paragraph; Table 1, row 'Intervention room (n, %)'",
    "For participants in the intervention room, VTs increased from baseline to 1-week follow-up",
    "Exploratory: the session environment had an effect on the change in SV2A binding in the frontal cortex (p = 0.03) and the "
    "hippocampus (p = 0.09); difference between settings 3.0 mL/cm3 (95% CI 0.4 to 5.5) frontal and 1.9 mL/cm3 (−0.3 to 3.9) "
    "hippocampus. In the intervention room, binding rose by 1.1 mL/cm3 (95% CI −0.5 to 2.7) frontal and 0.8 mL/cm3 (−0.5 to 2.1) "
    "hippocampus, a 5–6% increase. Table 1: of the 12 with complete PET data, 9 (75%) were in the intervention room; of the full "
    "15, 10 (66%). Editors' calculation: 3 people in the scanner group had complete PET data."),
  A("johansen_2026", "Discussion, 1st paragraph",
    "observed differences in SV2A changes should be considered preliminary and hypothesis-generating rather than conclusive",
    "The overall increase in SV2A one week after psilocybin was not statistically significant; the room group showed a 5–6% "
    "increase in the frontal cortex and hippocampus, the scanner group did not; given the small sample and limited power, "
    "particularly in the MR subgroup, the authors say the setting differences are preliminary and hypothesis-generating.",
    role="qualifies", quote="preliminary and hypothesis-generating rather than conclusive"),
  A("johansen_2026", "Discussion, 6th paragraph",
    "We conducted the study in healthy individuals who may exhibit less pronounced",
    "The study was in healthy people, who may show smaller effects; people with major depressive disorder show lower SV2A, so "
    "psilocybin may have stronger effects in clinical groups (the authors' suggestion, untested here).", role="qualifies"),
  A("johansen_2026", "Discussion, 8th paragraph",
    "in the absence of a placebo arm, we may have underestimated the effect",
    "No placebo arm; two other SV2A studies in healthy people found lower values at a second scan (VT −1 to −8%, BPND −5 to "
    "−14%), so the effect may have been underestimated; thresholds for the exploratory analyses were not pre-specified; "
    "uncertainty in the latent-variable scores was not accounted for, which may underestimate p-values.", role="qualifies"),
  A("johansen_2026", "Results › Sample description and psychedelic effects, 2nd paragraph",
    "One participant in the intervention room briefly experienced anxiety as the drug",
    "Psilocybin sessions were generally well tolerated in both settings; one participant in the intervention room briefly "
    "experienced anxiety as the effects began and responded to psychological support; no other adverse effects related to the "
    "intervention.", role="qualifies"),
  A("johansen_2026", "Funding notes (back matter)",
    "COMPASS Pathways PLC who had no other relation to the study",
    "Funders listed: Innovation Fund Denmark, Rigshospitalet, the Swedish Research Council, the Lundbeck Foundation, and "
    "COMPASS Pathways PLC, which the paper says had no other relation to the study.", role="qualifies"),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": {"levels": 0, "note": "Calder et al. found that studies with more missing data, high risk of bias or no placebo reported larger BDNF effects, so the biases point towards finding a rise, not hiding one. The PET study had no placebo group, and the lower values often seen at a second scan may have hidden part of an increase; this is stated, not rated down twice with indirectness."},
   "inconsistency": {"levels": 0, "note": "Low heterogeneity in the meta-analysis (I² 22.64%); the PET study's overall result agrees. Its exploratory difference by setting is reported, not pooled."},
   "indirectness": {"levels": 1, "note": "The question is about new connections in the brain; blood BDNF is an uncertain marker of brain BDNF (platelets hold far more BDNF than brain tissue), most studies measured within 48 hours, and SV2A density was measured once, a week after one dose, in healthy people only."},
   "imprecision": {"levels": 0, "note": "The pooled interval (−0.08 to 0.13) excludes a moderate rise in blood BDNF; the PET study is small (12 with complete data, stopped for futility), which the claim states."},
   "publication_bias": {"levels": 0, "note": "Egger p = 0.15 and a search designed to find studies reporting no change in BDNF."},
   "large_effect": {"levels": 0}, "dose_response": {"levels": 0, "note": "Dose did not moderate the BDNF result (little variation in dose)."},
   "plausible_confounding": {"levels": 0}},
  "certainty": "very-low",
  "reasoning": "Starts low because the meta-analysis pools randomized crossover and parallel trials with open-label studies whose only control is the level before the drug, and the PET study is single-arm. Rated down once for indirectness (an uncertain blood marker and one short-term scan marker in healthy people, for a question about brain connections): very low. Worded as no detectable change in these markers, not as no change in the brain. Status replicated: 29 studies by many teams found no rise in blood BDNF, and an independent team's PET study found no significant overall rise in synaptic density."},
 "status": "replicated",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h33 (AI reader 1501, v65 writer), from Calder et al. (2025) and Johansen et al. (2026), both read in full from PMC."}],
 "verification": V(1),
}

# ---------------------------------------------------------------- claim 2: alcohol and COVID-19, Iran
c2 = {
 "id": "cl_alc_covid_methanol_iran",
 "substance": "alcohol",
 "section": 6,
 "statement": (
  "In Iran early in the COVID-19 pandemic, a rumour that drinking alcohol prevents or cures the disease was followed by a wave of "
  "deadly methanol poisoning, as a brief report in the journal Alcohol describes from official Iranian figures and news reports "
  "(Aghababaeian et al., 2020; no funding statement; the authors declare no conflicts of interest), so its figures are "
  "second-hand. After rumours spread, including on social media, encouraging people to drink or gargle alcohol to prevent or "
  "cure COVID-19, every Iranian province reported methanol poisoning between 7 March and 8 April 2020, and 26 of 31 provinces "
  "reported deaths. By 8 April, official reports from the National Emergency Organization, the Forensic Medicine Organization "
  "and the Ministry of Health and Medical Education showed more than 3,000 people poisoned by methanol, 1,066 of them in hospital "
  "and 73 in intensive care, and 728 deaths: 471 directly linked to drinking illicit alcohol, most likely methanol (422 men, "
  "49 women), and 257 still under investigation. Those who died were 14 to 78 years old, and Tehran province recorded the most "
  "deaths (192). In the same months of 2019, 66 people died of methanol poisoning, an elevenfold rise. By the same date Iran had "
  "reported 3,993 deaths from COVID-19, as the World Health Organization counted them. In some provinces, the paper says, "
  "methanol poisoning killed more people than COVID-19: in Fars province, 12.6% of people with methanol poisoning died against "
  "2.7% of people with COVID-19, though the authors note that poisoning kills sooner after diagnosis, so the gap might narrow "
  "with longer follow-up. Alcoholic drinks are banned in Iran, so people could get only smuggled or illegally homemade drinks "
  "from the black market, where methanol is added because it is cheap. The authors name three causes: little public knowledge "
  "about COVID-19 and the kinds of alcohol, bootleggers bleaching coloured methanol and selling it as ethanol, and rumours on "
  "social media. Citing the World Health Organization, they state that drinking alcohol will not prevent infection with the new "
  "coronavirus and that methanol taken by mouth goes with severe poisoning, blindness and death. They add that fear of arrest "
  "when going to hospital might have made things worse, and that the official investigation might yet find causes other than "
  "the rumours. The counts are early and, the authors say, alcohol poisoning in Iran is underreported because of strict "
  "policies, lack of transparency and stigma. Certainty: very low. Status: single-study."),
 "plain": (
  "Can drinking alcohol protect you from COVID-19? No: citing the World Health Organization, the report says drinking alcohol "
  "does not prevent infection, and in Iran the belief turned deadly. Early in 2020 a rumour spread that drinking alcohol could "
  "prevent or cure COVID-19. Alcoholic drinks are banned in Iran, so people bought them on the black market, and many of those "
  "drinks held methanol, a poisonous alcohol. In one month, official reports counted more than 3,000 people poisoned, over "
  "1,000 in hospital and 728 deaths, 471 of them already linked to the illegal drinks. That was about eleven times the deaths "
  "from methanol in the same months a year earlier. In one province a bigger share of people poisoned by methanol died than of "
  "people with COVID-19, though poisoning kills faster. These are early official counts gathered in a short report, and the "
  "authors say such poisoning often goes unreported in Iran."),
 "population": "People in all provinces of Iran who drank illicit alcoholic drinks, 7 March to 8 April 2020 (official counts of poisoning cases and deaths; deaths aged 14 to 78)",
 "exposure": "Drinking illicit, smuggled or homemade alcoholic drinks containing methanol, after rumours that alcohol prevents or cures COVID-19",
 "comparator": "Deaths from methanol poisoning in the same months of 2019; in Fars province, the share of people with COVID-19 who died",
 "outcome": "Methanol poisoning cases, hospital and intensive-care admissions, and deaths, as official reports counted them",
 "relation": "describes",
 "magnitude": ("More than 3,000 poisoned; 1,066 in hospital; 73 in intensive care; 728 deaths (471 directly linked to illicit "
  "alcohol, 257 under investigation) against 66 in March and April 2019 (elevenfold); Tehran 192 deaths; Fars province case "
  "fatality 12.6% (methanol) against 2.7% (COVID-19); Iran COVID-19 deaths by 8 April 2020: 3,993."),
 "evidence": [
  A("aghababaeian_2020", "Brief report, 5th paragraph",
    "more than 3000 people had been poisoned by methanol, of whom 1066 were hospitalized",
    "From March 7 to April 8, 2020, all Iranian provinces reported methanol poisoning, and 26 of 31 provinces reported deaths. As "
    "of April 8, official reports (National Emergency Organization, Forensic Medicine Organization, Ministry of Health and "
    "Medical Education) showed more than 3000 people poisoned, 1066 hospitalized, 73 in intensive care units and 728 dead; 471 "
    "deaths were directly linked to drinking illicit alcohol, most likely methanol (422 male, 49 female); 257 still under "
    "investigation (205 male, 52 female). The deceased were 14 to 78 years old; Tehran province recorded the most deaths (192). "
    "Cases and deaths were based on histories, symptoms, blood and toxicology tests and autopsies. In the same period of 2019 "
    "(March and April) methanol deaths totalled 66: an 11 fold increase."),
  A("aghababaeian_2020", "Brief report, 4th paragraph",
    "people can only access smuggled or illegally homemade alcoholic beverages",
    "In Iran the first COVID-19 cases were reported on February 19, 2020; by April 8 Iran had reported 64,586 confirmed cases "
    "and 3,993 deaths (WHO figures). Some people began drinking alcohol, knowing that alcohol is used to clean hands and "
    "surfaces. Alcoholic drinks are banned in Iran, so only smuggled or illegally homemade drinks from the black market are "
    "available; methanol poisoning had occurred in earlier years, but this time it followed rumours and misinformation linking "
    "alcohol with preventing or treating COVID-19, as the Iranian Legal Medicine Organization reported."),
  A("aghababaeian_2020", "Brief report, 6th and 7th paragraphs",
    "the fatality rate from methanol poisoning reached 12.6%",
    "In some provinces total deaths from methanol poisoning exceeded those from COVID-19; in Fars province the fatality rate "
    "from methanol poisoning reached 12.6% against 2.7% from COVID-19. Death from alcohol poisoning comes sooner after diagnosis "
    "than death from COVID-19, so with longer follow-up the difference might be narrower."),
  A("aghababaeian_2020", "Brief report, 8th paragraph",
    "some alcohol bootleggers add bleach to methanol to make it colorless",
    "Three main factors named: lack of public awareness about preventing and treating COVID-19 and about kinds of alcohol; "
    "methanol sold as ethanol (manufacturers must colour methanol, but some bootleggers bleach it colourless and sell it as "
    "ethanol); and rumours and misinformation on social media encouraging people to drink or gargle alcohol to prevent or cure "
    "the virus."),
  A("aghababaeian_2020", "Brief report, 9th paragraph, points b, c, i and k",
    "Alcohol intake will not prevent infection by the novel coronavirus; however, it is associated",
    "Citing the World Health Organization: methanol drunk is associated with severe intoxication, blindness and death; alcohol "
    "intake will not prevent infection by the new coronavirus and carries a risk of methanol poisoning. The fear of being "
    "arrested when going to hospital might have worsened the situation (hospitals have no policy of reporting people who drink). "
    "The Forensic Medicine Organization and the Ministry of Health were still investigating, and the findings might show reasons "
    "other than the rumours.", role="qualifies"),
  A("aghababaeian_2020", "Limitation, 1st paragraph; Conflict of interest",
    "This is due to underreporting, strict policies, lack of transparency, and stigma",
    "Stated limitation: not enough information exists about alcohol poisoning and its burden in Iran, because of "
    "underreporting, strict policies, lack of transparency and stigma about drinking. The authors declare no conflicts of "
    "interest.", role="qualifies"),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": {"levels": 1, "note": "A brief report of official counts and news reports, second-hand and early (one month); how deaths were attributed to illicit alcohol and to the rumours is not shown, 257 deaths were still under investigation, and the authors say alcohol poisoning in Iran is underreported."},
   "inconsistency": {"levels": 0, "note": "One report."},
   "indirectness": {"levels": 0, "note": "Counts of poisoning and deaths in Iran in the period described, worded as such; that alcohol does not prevent infection is stated as the report's citation of the World Health Organization."},
   "imprecision": {"levels": 0, "note": "Counts, not estimates."},
   "publication_bias": {"levels": 0},
   "large_effect": {"levels": 0, "note": "Descriptive claims are not upgraded."}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
  "certainty": "very-low",
  "reasoning": "A descriptive claim from one brief report that relays official Iranian figures: starts low, rated down once for risk of bias (second-hand, early counts, attribution not shown, underreporting): very low. It describes what happened after the rumour; it does not test whether alcohol protects against COVID-19, which rests on the report's citation of the World Health Organization."},
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h33 (AI reader 1501, v65 writer), from Aghababaeian et al. (2020), read in full from PMC; figures second-hand from official reports."}],
 "verification": V(2),
}

# ---------------------------------------------------------------- claim 3: IQOS biomarkers
c3 = {
 "id": "cl_nic_heated_tobacco_biomarkers",
 "substance": "nicotine",
 "section": 9,
 "statement": (
  "In Philip Morris International's (PMI's) own studies, submitted to the US Food and Drug Administration (FDA) to market its "
  "heated tobacco product IQOS with reduced-risk claims, adults who smoked and were switched to IQOS did not show detectably "
  "better markers of potential harm in the body after 90 days than those who kept smoking cigarettes, in a re-analysis of the "
  "company's published application by one author, a tobacco-control researcher (Glantz, 2018, Tobacco Control; funded by the US "
  "National Cancer Institute and the FDA Center for Tobacco Products, which the paper says played no role; no competing "
  "interests declared). The two studies, one in Japan and one in the USA, randomly assigned people who smoked to IQOS, their own "
  "cigarettes or stopping smoking, open-label, held them 5 days in a clinic and then followed them in daily life to day 90, when "
  "dual use could occur; the results analysed are those of people who kept to their assigned product without major protocol "
  "deviations, a group PMI chose to show the largest reduction achievable. In the US study (47 using IQOS and 32 smoking, fewer "
  "for some measures), 23 of 24 markers of potential harm, covering inflammation, oxidative stress, cholesterol and "
  "triglycerides, blood pressure and lung function, showed no statistically significant difference; the one that did (soluble "
  "ICAM-1, 10.59% lower, 95% CI 4.03 to 16.71) is about the one false positive expected by chance among 24 tests. In the "
  "Japanese study (70 and 41), 4 of 13 markers were better with IQOS by the Results text and the intervals in Table 1 (white "
  "cell count, soluble ICAM-1, 8-epi-PGF2α and HDL cholesterol), so 9 of 13 showed no detectable difference; the abstract says "
  "10 of 13 and the table's summary row counts 3 (the text and the intervals win). The author judges these differences not "
  "strong enough to conclude reduced risk, and notes that PMI's application stressed the direction of changes without the usual "
  "statistical tests. No difference detected is not proof of no difference: with groups this small many intervals are wide (for "
  "example C-reactive protein 16.23% lower, −21.69 to 42.33, in the US study) and fit a real improvement as well as none; the "
  "markers are signs in the body, not disease; 90 days is far too short for cancer, which the studies did not include; and the "
  "paper does not show how the people who stopped smoking compared, so it cannot tell whether a change from quitting would "
  "itself have been detectable in these studies (editors' note). The author also reports, from PMI's own measurements of the "
  "aerosol (second-hand), that while many toxicants were lower in IQOS aerosol than in a reference cigarette's smoke, 56 others "
  "were higher, 22 more than twice as high and 7 more than ten times higher, and that IQOS heats tobacco to 350 °C. On 25 "
  "January 2018, the FDA's Tobacco Products Scientific Advisory Committee voted that PMI had not shown its reduced-risk claims "
  "to be backed by scientific evidence. Certainty: very low. Status: single-study."),
 "plain": (
  "Is heated tobacco like IQOS much safer than smoking? Its maker says it gives off fewer toxic chemicals, but the company's "
  "own studies did not show clearly healthier bodies. Philip Morris International asked the US regulator to let it sell IQOS "
  "as less risky and sent its studies, in which people who smoked were switched to IQOS or kept smoking for three months. A "
  "tobacco-control researcher went through the results: in the American study, 23 of 24 markers of harm in the body, such as "
  "inflammation, cholesterol, blood pressure and lung function, did not differ clearly between the two groups, and the one that "
  "did could be chance; in the Japanese study, 4 of 13 were better with IQOS. The groups were small, so real differences could "
  "have been missed, and three months of body markers cannot show whether IQOS causes less disease over years. What these data "
  "show is that fewer toxins did not turn into clearly measurable benefits in these studies."),
 "population": "Adults who smoked, in two PMI studies (Japan and USA), analysed if they kept to their assigned product: US 47 IQOS and 32 cigarettes; Japan 70 and 41",
 "exposure": "Switching to the IQOS heated tobacco product (menthol) for 90 days, 5 days in a clinic and then in daily life",
 "comparator": "Continuing to smoke their usual cigarettes",
 "outcome": "24 (USA) and 13 (Japan) biomarkers of potential harm at day 90: inflammation, oxidative stress, cholesterol and triglycerides, blood pressure, lung function",
 "relation": "does-not-detectably-change",
 "magnitude": ("USA: 1 of 24 markers significantly different (soluble ICAM-1 10.59% lower, 4.03 to 16.71), 1.2 expected by "
  "chance; e.g. C-reactive protein 16.23% lower (−21.69 to 42.33), systolic blood pressure −0.7 mm Hg (−4.5 to 3.1). Japan: 4 "
  "of 13 by text and intervals (white cell count −0.57 GI/L, −1.04 to −0.10; soluble ICAM-1 8.72% lower, 2.05 to 14.94; "
  "8-epi-PGF2α 12.71% lower, 2.55 to 21.81; HDL cholesterol +4.53 mg/dL, 1.17 to 7.88), 0.65 expected by chance; abstract 10 "
  "of 13 not different, table summary 3 improved."),
 "evidence": [
  A("glantz_2018", "Introduction, 3rd paragraph",
    "PMI submitted an application to the FDA in December 2016",
    "To market IQOS with reduced-risk claims (a 'modified risk tobacco product'), PMI submitted an application to the FDA in "
    "December 2016, mostly made public by the FDA; it compares 24 biomarkers of potential harm in human smokers, including "
    "measures of inflammation, oxidative stress, cholesterol and triglycerides, blood pressure and lung function."),
  A("glantz_2018", "Methods, 2nd paragraph",
    "randomised, controlled, open-label, three-arm parallel group studies",
    "Two PMI studies (Japan and USA): randomised, controlled, open-label, three-arm parallel-group studies; people who smoked were "
    "randomised to IQOS (menthol), continued smoking their own brand or abstinence; 5-day confinement with directed product use, "
    "then an ambulatory phase to day 90 (±3) designed to reflect near real-world use, in which dual use with cigarettes or other "
    "tobacco products could occur."),
  A("glantz_2018", "Methods, 3rd paragraph",
    "This sample was designed to assess the maximum exposure reduction achievable",
    "The analysed sample was people adherent to their assigned product and without major protocol deviations, designed to assess "
    "the maximum exposure reduction achievable (PMI's 'optimal effect') in people using IQOS exclusively or predominantly, not "
    "the effect in the full population with mixed or no use.", role="qualifies"),
  A("glantz_2018", "Results, 1st paragraph; Table 1, USA column and rows 'Summary' and 'Sample sizes'",
    "there is no statistically detectable difference between IQOS and conventional cigarettes for 23",
    "USA: no statistically detectable difference between IQOS and conventional cigarettes for 23 of the 24 biomarkers (their 95% "
    "CIs include zero); at 5%, 1.2 false positives are expected among 24 tests; the one positive result was soluble ICAM-1 "
    "(10.59% lower, 4.03 to 16.71). Examples: C-reactive protein 16.23% lower (−21.69 to 42.33); systolic blood pressure −0.7 mm "
    "Hg (−4.5 to 3.1). Sample sizes: IQOS 47 (45 for some measures), conventional cigarettes 32 (30 for lung measures), smoking "
    "abstinence 9."),
  A("glantz_2018", "Abstract, Results; Results, 2nd paragraph; Table 1, Japan column and rows 'Summary' and 'Sample sizes'",
    "There were significant improvements in 4/13 of these biomarkers",
    "Japan: significant improvements in 4 of 13 biomarkers (Results text): white cell count −0.57 GI/L (−1.04 to −0.10), "
    "prostaglandin F2 alpha 12.71% lower (2.55 to 21.81), soluble ICAM-1 8.72% lower (2.05 to 14.94), HDL cholesterol 4.53 mg/dL "
    "higher (1.17 to 7.88); 0.65 positive tests expected by chance. The abstract says no significant differences in 10 of 13, "
    "and the table's summary row gives 3 significantly improved; the four intervals above exclude zero. Sample sizes: IQOS 70, "
    "conventional cigarettes 41, smoking abstinence 37."),
  A("glantz_2018", "Discussion, 2nd and 3rd paragraphs",
    "These results are not strong enough to warrant drawing a conclusion of reduced risk",
    "The author writes that PMI's application did not discuss conventional statistical tests and emphasised the direction of "
    "changes; that the Japanese results (4 of 13 different, about one expected by chance) are not strong enough to conclude "
    "reduced risk; and that the conclusion takes PMI's results at face value.", role="qualifies"),
  A("glantz_2018", "Discussion, 4th and 5th paragraphs",
    "it heats it to 350°C (660°F), which is still hot enough to cause pyrolysis",
    "IQOS heats the tobacco stick to 350°C (660°F) without setting it on fire; the clinical studies did not include cancer, "
    "which takes longer to appear, and lower carcinogen levels per puff may not give proportionately lower cancer risk.",
    role="qualifies"),
  A("glantz_2018", "Discussion, 9th paragraph",
    "56 others were higher in IQOS emissions and 22 were more than twice as high",
    "Citing PMI's own measurements of IQOS mainstream aerosol against the smoke of 3R4F reference cigarettes (second-hand): many "
    "toxicants were lower in IQOS aerosol, but 56 others were higher, 22 more than twice as high and 7 more than an order of "
    "magnitude higher.", role="qualifies"),
  A("glantz_2018", "Discussion, 11th paragraph",
    "Tobacco Products Scientific Advisory Committee voted that PMI had failed to demonstrate",
    "On 25 January 2018, based in part on this paper's information submitted as a public comment, the FDA's Tobacco Products "
    "Scientific Advisory Committee voted that PMI had failed to demonstrate that its proposed reduced-risk claims were supported "
    "by scientific evidence."),
  A("glantz_2018", "Notes: Contributors, Funding, Disclaimer, Competing interests",
    "This work was supported by the US National Cancer Institute and Food and Drug Administration",
    "Sole author; funded by the US National Cancer Institute and the FDA Center for Tobacco Products (P50 CA180890), which played "
    "no role in the study; no competing interests declared; externally peer reviewed.", role="qualifies"),
 ],
 "grade": {
  "starting_level": "high",
  "domains": {
   "risk_of_bias": {"levels": 1, "note": "Open-label studies run by the manufacturer, analysed only in people who kept to their assigned product (a per-protocol group chosen to show the largest effect); the figures come from the company's application as summarised by one author."},
   "inconsistency": {"levels": 0, "note": "The Japanese study found a few more differences (4 of 13) than the US one (1 of 24); both are close to what chance would give and the author reads them the same way."},
   "indirectness": {"levels": 1, "note": "Biomarkers of potential harm over 90 days, not heart disease, lung disease or cancer."},
   "imprecision": {"levels": 1, "note": "Small groups (47 against 32 in the USA) and wide intervals compatible with a real improvement on several markers as well as with none; the paper does not show whether quitting itself was detectable at this size."},
   "publication_bias": {"levels": 0, "note": "The results come from a regulatory application made public, not from selected publications."},
   "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
  "certainty": "very-low",
  "reasoning": "Randomized studies start high; rated down for risk of bias (manufacturer-run, open-label, per-protocol), indirectness (short-term biomarkers, not disease) and imprecision (small groups, wide intervals): very low. Worded as no detectable difference in these markers, never as equal harm: the studies could not show that IQOS is safer, and they could not show that it is not."},
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h33 (AI reader 1501, v65 writer), from Glantz (2018), read in full from PMC."}],
 "verification": V(3),
}

claims = [c1, c2, c3]
(ROOT / "data/claims/_incoming/v65_w1501.json").write_text(json.dumps(claims, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
S = {"claims": {
 "cl_xc_brain_growth_people": {
  "q": "Do psychedelics and ketamine make your brain grow new connections?",
  "topic": "Myths and facts", "myth_section": "m-psychedelics",
  "pages": ["psilocybin", "lsd", "dmt-ayahuasca", "ketamine", "mdma"],
  "short": "Not clearly, in people. Across 29 studies of 826 people, ketamine, LSD, psilocybin and others did not raise BDNF, a blood marker of brain growth.",
  "but": "The blood marker may be a poor window on the brain, and changes may come later or only in people whose depression lifts. Animal studies do find new connections.",
  "how": [
   "The better-run studies, with a placebo and fewer missing results, found the smallest changes in the marker.",
   "In a Danish study, brain scans of 12 healthy people a week after one psilocybin dose showed no significant rise in a marker of connections.",
   "People dosed in a calm room with music said their experience was more mystical, and their scans changed somewhat more than those dosed inside a scanner.",
   "That study had no placebo group and only 3 scanner people with full scans; the authors call the setting finding preliminary."],
  "how_src": [["calder_2025"], ["johansen_2026"], ["johansen_2026"], ["johansen_2026"]],
  "rate": "Many studies agree the blood marker does not rise, and one brain-scan study found no clear overall change. But the marker may miss brain changes, the scan study was tiny, and few studies looked past two days."},
 "cl_alc_covid_methanol_iran": {
  "q": "Can drinking alcohol protect you from COVID-19?",
  "topic": "Myths and facts", "myth_section": "m-stories",
  "pages": ["alcohol"],
  "short": "No. In Iran in early 2020, after a rumour that alcohol prevents COVID-19, bootleg drinks with methanol poisoned over 3,000 people in a month, official reports say.",
  "but": "These are early official counts in a short report; the authors say alcohol poisoning in Iran is underreported, and the investigation might find causes besides the rumour.",
  "how": [
   "By 8 April 2020, 728 people had died: 471 deaths were directly linked to illegal alcohol, most likely methanol, and 257 were still being investigated.",
   "That was about 11 times the 66 methanol deaths in the same months of 2019.",
   "In Fars province, 12.6 in 100 people poisoned by methanol died, against 2.7 in 100 people with COVID-19; poisoning kills faster, so the gap may narrow.",
   "Citing the World Health Organization, the authors say alcohol does not prevent infection, and drinking methanol can cause blindness and death."],
  "how_src": [["aghababaeian_2020"], ["aghababaeian_2020"], ["aghababaeian_2020"], ["aghababaeian_2020"]],
  "rate": "One short report built on official Iranian figures and news, early in the outbreak. It does not check the counts itself, and the authors say such poisonings go underreported."},
 "cl_nic_heated_tobacco_biomarkers": {
  "q": "Is heated tobacco like IQOS much safer than smoking?",
  "topic": "Myths and facts", "myth_section": "m-everyday",
  "pages": ["nicotine"],
  "short": "Not shown. In the maker's own US study, people switched to IQOS for three months differed clearly from smokers on just 1 of 24 markers of harm.",
  "but": "The groups were small, so real differences could be missed, and three months of body markers cannot show whether IQOS causes less disease over years.",
  "how": [
   "The markers covered inflammation, cholesterol, blood pressure and lung function; one difference in 24 is about what chance alone would give.",
   "In the maker's Japanese study, 4 of 13 markers were better with IQOS; the researcher judged this too weak to show lower risk.",
   "IQOS gives off less of many toxins, but by the company's own tests 56 others were higher than in a cigarette's smoke.",
   "Only people who kept to their product were analysed, and the re-analysis is by one tobacco-control researcher."],
  "how_src": [["glantz_2018"], ["glantz_2018"], ["glantz_2018"], ["glantz_2018"]],
  "rate": "Randomized studies, but run by the company, small, short and analysed only in people who kept to their product. Body markers are not disease, and finding no difference does not prove there is none."},
},
 "tf": {
  "psilocybin": [
   {"claim": "cl_xc_brain_growth_people", "statement": "In a Danish brain-scan study, one dose of psilocybin did not significantly raise a marker of brain connections a week later in healthy people.", "answer": True,
    "why": "In the 12 people with full scans, the average change was small and not significant, and the study was stopped early. It had no placebo group."},
   {"claim": "cl_xc_brain_growth_people", "statement": "Studies in people have shown that psilocybin makes the brain grow new connections.", "answer": False,
    "why": "The human tests read here did not show it: no rise in a blood growth marker across studies, and no significant overall rise in a brain-scan marker. Mouse studies do find new connections."}],
  "lsd": [
   {"claim": "cl_xc_brain_growth_people", "statement": "Across seven human studies, LSD showed no clear rise in BDNF, a blood marker used as a sign of brain growth.", "answer": True,
    "why": "A 2025 review pooled these studies and found a change close to zero. The authors say the blood marker may be a poor window on the brain."},
   {"claim": "cl_xc_brain_growth_people", "statement": "Blood tests in people confirm that LSD and other psychedelics make the brain grow, as animal studies suggest.", "answer": False,
    "why": "A review of 29 human studies found no clear rise in the blood marker used for this. The marker may be poor, or animal results may not carry over."}],
  "dmt-ayahuasca": [
   {"claim": "cl_xc_brain_growth_people", "statement": "When human studies of ayahuasca, DMT and other psychedelics were pooled, a blood marker of brain growth showed no clear rise.", "answer": True,
    "why": "A 2025 review pooled 29 studies, including two of ayahuasca and one of DMT; the combined change was close to zero."},
   {"claim": "cl_xc_brain_growth_people", "statement": "Human studies show that ayahuasca makes the brain grow new connections.", "answer": False,
    "why": "The studies read here do not show it: ayahuasca and DMT were among 29 studies in which a blood growth marker did not clearly rise."}],
  "ketamine": [
   {"claim": "cl_xc_brain_growth_people", "statement": "Across 17 human studies, ketamine did not clearly raise BDNF, a blood marker often used as a sign of brain growth.", "answer": True,
    "why": "The pooled change was close to zero, in healthy people and in people with depression. Most studies measured within two days, so slower changes are not ruled out."},
   {"claim": "cl_xc_brain_growth_people", "statement": "Randomized ketamine trials found bigger rises in a blood marker of brain growth than open-label studies did.", "answer": False,
    "why": "It was the other way round: randomized parallel trials found smaller changes than open-label studies. The better-run studies found the least."}],
  "mdma": [
   {"claim": "cl_xc_brain_growth_people", "statement": "In human studies of MDMA, ketamine and psychedelics pooled together, BDNF, a blood marker of brain growth, showed no clear rise.", "answer": True,
    "why": "A 2025 review pooled 29 studies, two of them with MDMA; the combined change was close to zero. MDMA was not analysed on its own."},
   {"claim": "cl_xc_brain_growth_people", "statement": "Blood tests in people show the same brain-growth signal after MDMA and psychedelics that animal studies find.", "answer": False,
    "why": "In animals these drugs raise brain BDNF, but pooled human blood tests showed no clear rise. The marker may be poor, or animal effects may not carry over."}],
  "alcohol": [
   {"claim": "cl_alc_covid_methanol_iran", "statement": "In Iran in early 2020, deaths from methanol poisoning were about 11 times higher than in the same months a year before.", "answer": True,
    "why": "Official figures in a short report counted 728 deaths, against 66 in March and April 2019. The report links the rise to a rumour that alcohol fights COVID-19."},
   {"claim": "cl_alc_covid_methanol_iran", "statement": "Drinking alcohol helps protect you from catching COVID-19.", "answer": False,
    "why": "Citing the World Health Organization, the report says alcohol does not prevent infection. In Iran, the belief was followed by more than 3,000 methanol poisonings."}],
  "nicotine": [
   {"claim": "cl_nic_heated_tobacco_biomarkers", "statement": "In the maker's own US study, people switched to IQOS showed clearly better markers of harm than smokers on most measures.", "answer": False,
    "why": "Only 1 of 24 markers differed clearly, about what chance alone would give. The groups were small, so real differences could be missed."},
   {"claim": "cl_nic_heated_tobacco_biomarkers", "statement": "Heated tobacco like IQOS gives off less of some toxins, but this did not show up as clearly healthier bodies over three months.", "answer": True,
    "why": "In the company's own studies most markers of harm did not differ clearly from those of people who kept smoking. Three months of markers cannot show long-term disease risk."}],
 }}
(ROOT / "data/verification/v65/h33/w1501_simple.json").write_text(json.dumps(S, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- slim cards
FP = {"status": "first-pass", "first_pass_by": "AI reader 1501 (v65 writer)", "first_pass_on": D,
      "source_read": "PMC full text (HTML), read in full; figures not available as text"}


def card(**k):
    c = {"id": "sc_" + k["reference"]}
    c.update(k)
    c["verification"] = dict(FP)
    return c


cards = {
 "psilocybin/sc_calder_2025.json": card(
  reference="calder_2025", substance="psilocybin", design="meta-analysis",
  design_detail="Pre-registered (PROSPERO CRD42022333096) systematic review and mixed-effects meta-analysis of 29 human studies (104 effect sizes) of blood BDNF after psychoplastogens (ketamine, esketamine, LSD, psilocybin, ayahuasca, DMT, MDMA, mescaline, rapastinel, scopolamine), with subgroup analyses and meta-regressions.",
  can_establish="Whether blood BDNF, as measured in published human studies with a placebo or baseline comparison, rises after these drugs.",
  cannot_establish="Whether the drugs change BDNF or connections in the human brain itself, or slower changes beyond the first days, or effects only in people who respond to treatment.",
  sample={"n_total": 826, "recruitment": "29 published studies found in PubMed, Web of Science and PsycINFO (searched 2022, updated June 2023): 14 in healthy volunteers, 16 in patient groups.", "selection_effects": "English-language, peer-reviewed, adult studies with a comparison; most measured within 48 h; few with repeated doses."},
  exposure={"measurement": "Drug given in each study; single dose in most, repeated ketamine or rapastinel infusions in six.", "polysubstance": "Studies combining the drug with another drug or brain stimulation in all arms excluded; ongoing psychiatric medicines allowed."},
  comparison={"controls": "Placebo relative to baseline (strongest), placebo alone, or baseline only.", "unmeasured_premorbid": "Not applicable (pooled trials); BDNF covariates (sleep, exercise, smoking, sample handling) mostly not reported."},
  outcomes={"instruments": "Blood BDNF in plasma or serum by immunoassays (13 total BDNF, 10 mature BDNF, of 23 with information).", "operationalization": "Change in blood BDNF as Hedges' g.", "n_outcomes_tested": 1, "multiplicity_correction": "None reported for the many subgroup analyses and meta-regressions."},
  analysis={"effect_sizes": "All drugs SMD 0.024, p = 0.64 (−0.08 to 0.13); ketamine 0.03, p = 0.65; classic psychedelics 0.048, p = 0.62; LSD 0.01; psilocybin 0.007.", "preregistration": "registered", "preregistration_detail": "PROSPERO CRD42022333096."},
  interpretation_gap={"results_show": "No detectable rise in blood BDNF after any of these drugs; better-controlled studies show smaller effects.", "claimed": "The authors say blood BDNF may be an unsuitable marker or animal findings may not translate, and that it gives no discernible evidence of increased neuroplasticity in humans (Conclusion).", "gap_assessment": "none"},
  replication={"status": "n/a", "where_it_stands": "It could not replicate an earlier meta-analysis reporting a rise after classic psychedelics, which used only the largest effect per study."},
  funding={"funder": "University of Fribourg.", "declared_conflicts": "Not given in the PMC text read."},
  what_would_settle_it="Placebo-controlled human studies measuring brain changes directly (synaptic-density PET, imaging, stimulation-based plasticity measures) at several time points, in healthy people and patients.",
  risk_of_bias={"instrument": "AMSTAR 2", "domains": [
   {"domain": "Protocol registered before the review", "judgment": "yes", "note": "PROSPERO."},
   {"domain": "Risk of bias of included studies assessed", "judgment": "yes", "note": "Cochrane RoB tools and ROBINS-I, two reviewers."},
   {"domain": "Risk of bias considered in the meta-analysis", "judgment": "yes", "note": "Meta-regression on risk-of-bias rating."},
   {"domain": "Publication bias investigated", "judgment": "yes", "note": "Egger p = 0.15."},
   {"domain": "List of excluded studies with reasons", "judgment": "no-information", "note": "Supplement not read."}],
   "overall": "moderate-confidence", "reasoning": "Pre-registered, careful search for null results, two reviewers, bias assessed and modelled; the excluded-studies list and supplement were not read, so the rating is provisional."},
  key_findings=[
   {"finding": "29 studies, 104 effect sizes, 826 people; ketamine 17, LSD 7, psilocybin 3, ayahuasca 2, MDMA 2.", "page": "PMC HTML", "locator": "Results › Included studies, 1st and 2nd paragraphs; Table 1"},
   {"finding": "Combined SMD 0.024 (p = 0.64), I² 22.64%; no effect for ketamine, classic psychedelics, LSD or psilocybin.", "page": "PMC HTML", "locator": "Results › Effects of psychoplastogens on BDNF, 1st to 3rd paragraphs; Table 2"}]),
 "psilocybin/sc_johansen_2026.json": card(
  reference="johansen_2026", substance="psilocybin", design="human-laboratory",
  design_detail="Open-label, group-sequential, single-arm study (NCT03289949): [11C]UCB-J PET of SV2A in frontal cortex and hippocampus before and one week after one psilocybin session with psychological support, in an MRI scanner (5) or a calm room with music (10); stopped for futility at the interim analysis (n = 12).",
  can_establish="Whether synaptic density measured by SV2A PET rises detectably one week after one psilocybin session in healthy volunteers.",
  cannot_establish="Effects without a placebo comparison, in patients, at other times, or reliable differences between settings (exploratory, 3 people in the scanner group with complete data).",
  sample={"n_total": 15, "n_by_group": {"MRI scanner session": 5, "intervention room session": 10, "complete PET data": 12}, "recruitment": "Healthy volunteers from a local database of people interested in psilocybin studies, Denmark.", "selection_effects": "Healthy, screened volunteers interested in psilocybin; 10 of 15 had used cannabis."},
  exposure={"measurement": "One oral dose of psilocybin given by the study, with preparation, support and integration.", "polysubstance": "Lifetime use reported (cannabis 10/15, mushrooms 4/15, cocaine 2/15, MDMA 1/15); not analysed."},
  comparison={"controls": "Each person's own baseline scan; no placebo group.", "unmeasured_premorbid": "Not applicable (within-person); setting groups not randomized (participants 1–5 scanner, 6–15 room)."},
  outcomes={"instruments": "[11C]UCB-J PET (VT with arterial input; BPND); MEQ30, 5D-ASC, Persisting Effects Questionnaire.", "operationalization": "Change in SV2A binding from baseline to one week.", "n_outcomes_tested": 4, "multiplicity_correction": "Group-sequential threshold 0.028 for the primary test; none pre-specified for exploratory analyses."},
  analysis={"effect_sizes": "VT +2.3% frontal (p one-sided 0.29), +3.0% hippocampus (0.33); setting difference 3.0 mL/cm3 (0.4 to 5.5) frontal.", "preregistration": "registered", "preregistration_detail": "ClinicalTrials.gov NCT03289949; aspredicted.org 93092."},
  interpretation_gap={"results_show": "No significant overall rise; exploratory setting differences in a very small scanner group.", "claimed": "Abstract and title stress that the setting modulates psilocybin's neuroplastic effects; the Discussion calls the setting differences preliminary and hypothesis-generating.", "gap_assessment": "minor"},
  replication={"status": "not-attempted", "where_it_stands": "First human SV2A PET study after psilocybin; a ketamine SV2A study found no overall change (cited)."},
  funding={"funder": "Innovation Fund Denmark, Rigshospitalet, Swedish Research Council, Lundbeck Foundation, COMPASS Pathways PLC (no other relation to the study, per the paper).", "declared_conflicts": "Not given in the PMC text read."},
  what_would_settle_it="A larger placebo-controlled PET study with randomized settings, in healthy people and patients with depression, with scans at more than one time.",
  risk_of_bias={"instrument": "ROBINS-I", "domains": [
   {"domain": "Bias due to confounding", "judgment": "serious", "note": "No placebo; test-retest decline in SV2A can bias towards no change; setting groups were consecutive, not randomized."},
   {"domain": "Bias due to missing data", "judgment": "moderate", "note": "3 of 15 lacked complete arterial data for the primary measure."},
   {"domain": "Bias in selection of the reported result", "judgment": "moderate", "note": "Primary pre-registered; setting analyses exploratory."}],
   "overall": "serious", "reasoning": "A small single-arm study with a pre-registered primary test; the overall null is informative within its limits, the setting differences are not."},
  key_findings=[
   {"finding": "No significant rise in SV2A one week after psilocybin (n = 12; stopped for futility).", "page": "PMC HTML", "locator": "Results › Effects of psilocybin on cerebral SV2A levels, 1st and 2nd paragraphs"},
   {"finding": "Exploratory: room group more mystical experience and positive persisting effects; setting difference in frontal SV2A change (p = 0.03).", "page": "PMC HTML", "locator": "Results › Exploratory analyses, 1st to 3rd paragraphs"}]),
 "alcohol/sc_aghababaeian_2020.json": card(
  reference="aghababaeian_2020", substance="alcohol", design="case-series",
  design_detail="Brief report describing the methanol poisoning outbreak in Iran, 7 March to 8 April 2020, from official reports and news sources, with the authors' account of causes and lessons.",
  can_establish="The scale of methanol poisoning reported officially in Iran early in the COVID-19 pandemic and the circumstances the authors describe.",
  cannot_establish="Exact counts or causes (figures second-hand and early; attribution to rumours not shown), or anything about whether alcohol affects COVID-19.",
  sample={"n_total": None, "recruitment": "Official national counts (National Emergency Organization, Forensic Medicine Organization, Ministry of Health) and news reports.", "selection_effects": "Underreporting likely (stigma, prohibition, fear of arrest), as the authors say."},
  exposure={"measurement": "Drinking illicit alcoholic drinks, per official case reports (histories, symptoms, toxicology, autopsies).", "polysubstance": "Not reported."},
  comparison={"controls": "Methanol deaths in March and April 2019 (66); COVID-19 case fatality in Fars province.", "unmeasured_premorbid": "Not applicable."},
  outcomes={"instruments": "Official counts of poisoning, hospital and ICU admissions and deaths.", "operationalization": "Deaths directly linked to illicit alcohol, most likely methanol; others under investigation.", "n_outcomes_tested": None, "multiplicity_correction": "Not applicable."},
  analysis={"effect_sizes": "More than 3000 poisoned, 1066 hospitalized, 73 ICU, 728 deaths (471 linked, 257 under investigation); 11-fold rise in deaths.", "preregistration": "none"},
  interpretation_gap={"results_show": "A large, official count of methanol poisoning after rumours that alcohol fights COVID-19.", "claimed": "The authors attribute the outbreak to rumours, black-market methanol and low awareness, while noting the investigation may find other reasons (point k).", "gap_assessment": "minor"},
  replication={"status": "n/a"},
  funding={"funder": "No funding statement in the PMC text.", "declared_conflicts": "None declared."},
  what_would_settle_it="Full official or peer-reviewed epidemiological analyses of the outbreak with verified case definitions and follow-up.",
  risk_of_bias={"instrument": "none-applicable", "domains": [
   {"domain": "Sources and their verification", "judgment": "high", "note": "Official figures and news reports relayed, not checked."},
   {"domain": "Completeness", "judgment": "some-concerns", "note": "Early counts; underreporting acknowledged."}],
   "overall": "high", "reasoning": "A short descriptive report of second-hand figures; good for the scale of the event, not for exact numbers or causes."},
  key_findings=[
   {"finding": "More than 3000 poisoned, 1066 hospitalized, 73 ICU, 728 deaths (471 directly linked), versus 66 deaths in March–April 2019.", "page": "PMC HTML", "locator": "Brief report, 5th paragraph"},
   {"finding": "Fars province: 12.6% case fatality from methanol against 2.7% from COVID-19.", "page": "PMC HTML", "locator": "Brief report, 6th paragraph"}]),
 "nicotine/sc_glantz_2018.json": card(
  reference="glantz_2018", substance="nicotine", design="rct",
  design_detail="Secondary analysis, by one author, of two manufacturer-run randomized, open-label, three-arm studies (Japan, USA) in PMI's modified-risk application to the FDA: IQOS against continued smoking (and abstinence) for 90 days, per-protocol adherent sample, 24 (USA) and 13 (Japan) biomarkers of potential harm.",
  can_establish="Whether switching to IQOS produced detectable differences in short-term biomarkers of potential harm against continued smoking in these studies.",
  cannot_establish="Effects on disease, long-term risk, or equivalence (small samples cannot exclude real differences); the full-population effect with dual use.",
  sample={"n_total": 248, "n_by_group": {"USA IQOS": 47, "USA cigarettes": 32, "USA abstinence": 9, "Japan IQOS": 70, "Japan cigarettes": 41, "Japan abstinence": 37}, "recruitment": "Adults who smoked, enrolled by PMI (details in the application).", "selection_effects": "Per-protocol: only adherent people without major deviations (editors' sum of the sample sizes)."},
  exposure={"measurement": "Assigned product: IQOS (menthol) or own cigarettes, 5 days confined then ambulatory to day 90.", "polysubstance": "Dual use possible in the ambulatory phase; not reported."},
  comparison={"controls": "Continued smoking of own cigarettes (randomized).", "unmeasured_premorbid": "Not applicable (randomized), but per-protocol selection may unbalance groups."},
  outcomes={"instruments": "Blood and urine biomarkers, blood pressure, lung function tests.", "operationalization": "Difference IQOS vs cigarettes at day 90, ANCOVA adjusted for baseline, sex and cigarettes a day.", "n_outcomes_tested": 37, "multiplicity_correction": "None; the author compares significant results with the number expected by chance."},
  analysis={"effect_sizes": "USA 1 of 24 significant (sICAM-1 10.59% lower, 4.03 to 16.71); Japan 4 of 13 by text and intervals (summary row says 3).", "preregistration": "registered", "preregistration_detail": "Both trials registered on ClinicalTrials.gov (per the paper)."},
  interpretation_gap={"results_show": "Almost no detectable differences in the US study, a few in Japan, in small per-protocol samples.", "claimed": "Title: IQOS 'not detectably different'; the conclusion that PMI's data fail to show consistently lower risk fits the data, while equivalence is not shown.", "gap_assessment": "minor"},
  replication={"status": "not-attempted", "where_it_stands": "In 2018 the author found no other published human comparison of these biomarkers; PMI announced a larger study without detailed results."},
  funding={"funder": "US National Cancer Institute and FDA Center for Tobacco Products (P50 CA180890), no role in the study.", "declared_conflicts": "None declared.", "affiliations_note": "Sole author, a tobacco-control researcher; the underlying studies were run by the manufacturer."},
  what_would_settle_it="Large, long, independent randomized or cohort studies of people switching completely to heated tobacco, with disease outcomes and pre-specified equivalence margins.",
  risk_of_bias={"instrument": "RoB 2", "domains": [
   {"domain": "Randomization process", "judgment": "some-concerns", "note": "Randomized, but details only in the application."},
   {"domain": "Deviations from intended interventions", "judgment": "high", "note": "Per-protocol adherent sample; open-label."},
   {"domain": "Missing outcome data", "judgment": "some-concerns", "note": "Exclusions for non-adherence not quantified here."},
   {"domain": "Measurement of the outcome", "judgment": "low", "note": "Objective laboratory and physiological measures."},
   {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Figures taken from the manufacturer's application."}],
   "overall": "high", "reasoning": "Manufacturer-run, open-label, per-protocol, small; objective biomarkers."},
  key_findings=[
   {"finding": "USA: no detectable difference in 23 of 24 biomarkers (IQOS 47, cigarettes 32).", "page": "PMC HTML", "locator": "Results, 1st paragraph; Table 1"},
   {"finding": "Japan: 4 of 13 biomarkers better with IQOS by the text and intervals; the abstract says 10 of 13 not different, the summary row 3 improved.", "page": "PMC HTML", "locator": "Results, 2nd paragraph; Table 1; Abstract"}],
  reporting_issues=[{"issue": "Japan: the Results text and Table 1's intervals give 4 of 13 significant, the table's summary row 3, and the abstract 10 of 13 not different.", "page": "PMC HTML", "consequence": "Minor; the answer uses 4 of 13 and notes the disagreement."}]),
}
for rel, c in cards.items():
    p = ROOT / "data/study-cards/_incoming" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("written")
