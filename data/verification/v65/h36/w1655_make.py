#!/usr/bin/env python3
"""Writer 1655, batch h36: builds v65_w1655.json (claims), slim cards and w1655_simple.json. Run: python3 -I <this file>."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DATE = "2026-12-18"
WR = "AI reader 1655 (v65 writer)"
PMCID = {"todaro_2023": "PMC10626561", "mokhtarinejad_2021": "PMC8271270", "piper_2024": "PMC11011043", "jang_2020": "PMC7005170"}


def A(ref, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": WR + ", from the PMC full text", "located_on": DATE,
            "source_read": f"PMC full text {PMCID[ref]} (open access; all sections, tables and notes in the PMC record)"}


def G(rob, imp, reasoning, rob_note, imp_note, ind_note="Rated as worded: the answer names the groups studied.", inc_note="Each finding rests on one study."):
    return {"starting_level": "low",
            "domains": {"risk_of_bias": {"levels": rob, "note": rob_note},
                        "inconsistency": {"levels": 0, "note": inc_note},
                        "indirectness": {"levels": 0, "note": ind_note},
                        "imprecision": {"levels": imp, "note": imp_note},
                        "publication_bias": {"levels": 0, "note": "Not assessable for so few studies."},
                        "large_effect": {"levels": 0, "note": "Not applied."},
                        "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
            "certainty": "very-low", "reasoning": reasoning}


def V():
    return {"status": "draft", "drafted_by": WR, "drafted_on": DATE}


# ---------------------------------------------------------------- Myth 1: harm after a survived overdose
c1 = {
 "id": "cl_opi_overdose_survivors_brain_hearing",
 "substance": "heroin",
 "section": 9,
 "statement": (
  "Surviving an opioid overdose was linked with differences in the brain and in hearing in two small cross-sectional studies, "
  "neither of which can show that the overdose caused them. In 49 people with opioid use disorder scanned once by MRI as part of "
  "other research at the University of Pennsylvania (35; aged 18 to 60, with daily heroin or prescription opioid use) and at the "
  "US National Institutes of Health (14) (Todaro et al., 2023, Addiction Biology), the 17 who reported at least one past opioid "
  "overdose (defined as one that needed someone's intervention to recover, including intentional suicide attempts; asked by "
  "interview, with no detail of number, timing or severity) had a smaller hippocampus, the brain region central to memory and "
  "especially sensitive to lack of oxygen, than the 32 who reported none, after accounting for head size, age, sex and scanner "
  "(unadjusted means 0.48 against 0.51; p = 0.041). Looked at side by side, the difference was statistically clear on the left "
  "(p = 0.025) but not on the right (p = 0.082); a voxel-by-voxel search found one cluster of lower volume in the left "
  "hippocampus; and allowing for alcohol, cannabis and stimulant use disorders gave similar results. The two groups did not "
  "differ significantly in age, years of opioid use, smoking or reasoning and vocabulary scores; the overdose group had current "
  "cannabis use disorder less often (1 of 17 against 11 of 32) and alcohol use disorder more often, a difference that was not "
  "statistically clear. The authors write that the difference could be attributed to a prior overdose, consistent with case "
  "reports of acute hippocampal injury after fentanyl overdose and with more than 20 reported cases of sudden memory loss "
  "(amnestic syndrome) attributed to opioid-induced hippocampal injury in the United States and France (second-hand, from the "
  "paper's introduction). Limits the authors name: no memory or other neuropsychological tests, so what the difference means in "
  "daily life is unknown; a small sample; other drugs and contaminants not examined; correlational findings; and recruitment "
  "before fentanyl largely replaced heroin, so that, in their view, effects in people who use fentanyl could be larger (not "
  "measured). In a hospital in Tehran, Iran (Loghman-Hakim, August 2016 to October 2017; Mokhtarinejad et al., 2021, Medical "
  "Journal of the Islamic Republic of Iran; a pilot study), hearing tests of 95 people aged 15 to 55 treated for an overdose of "
  "illicit drugs (urine positive; 89.5% had taken the drugs by mouth; 44.2% on purpose; people who were drowsy, exposed to noise "
  "or taking medicines known to harm hearing were left out) found sensorineural hearing loss (in the inner ear or its nerve) in "
  "15.8% (15 people), against 2.3% (1 of 44) of healthy outpatients without ear disease; odds 14.48 times higher after "
  "adjusting for age, sex and smoking (95% CI 1.54 to 136.44, so very imprecise). Hearing loss was found in 21.7% of those "
  "whose urine showed only opioids (60 people, mostly methadone and tramadol, also opium), 5.3% with only stimulants and 6.3% "
  "with both; of the 15 with hearing loss, 10 had it in both ears, all but one had mild loss, and no one had noticed a hearing "
  "problem. The patients were younger (28.9 against 37.0 years) and smoked far more often (64.2% against 9.1%) than the "
  "controls. The paper does not say how long after the overdose hearing was tested, no one's hearing was known from before the "
  "overdose, amounts taken were not studied because the information was not reliable, and the authors call for longitudinal "
  "studies and larger samples. Certainty: very low. Status: single-study (each finding rests on one study)."),
 "population": ("49 adults with opioid use disorder at two US research centres (17 with and 32 without a self-reported past opioid "
  "overdose); and 95 people aged 15 to 55 treated for an overdose of illicit drugs at one Tehran hospital in 2016 to 2017, "
  "with 44 healthy outpatients as controls"),
 "exposure": "A survived opioid overdose (self-reported, US study); an overdose of illicit drugs treated in hospital, mostly opioids such as methadone and tramadol (Tehran study)",
 "comparator": "People with opioid use disorder who reported no overdose; healthy outpatients without ear disease",
 "outcome": "Hippocampal grey matter volume on one MRI scan; sensorineural hearing loss on pure tone audiometry",
 "relation": "is-associated-with",
 "magnitude": ("Todaro 2023: mean bilateral hippocampal volume 0.48 ± 0.05 against 0.51 ± 0.06 (unadjusted), adjusted difference "
  "0.021 ± 0.010, F(1,43) = 4.43, p = 0.041, partial eta squared 0.09; left 0.49 against 0.51, p = 0.025; right p = 0.082; "
  "allowing for other substance use disorders p = 0.048; left-hippocampus cluster 1401 mm3. Mokhtarinejad 2021: hearing loss "
  "15.8% (15/95) against 2.3% (1/44); odds ratio 8.06 (1.03 to 63.12) unadjusted, 14.48 (1.54 to 136.44; the abstract prints "
  "1.53) adjusted for age, sex and smoking; 21.7% with only opioids, 5.3% only stimulants, 6.3% both; 14 of 15 cases mild (editors' count)."),
 "evidence": [
  A("todaro_2023", "Abstract", "comparing hippocampal volume in opioid use disorder (OUD) patients who had experienced",
    "Hippocampal volume compared in people with opioid use disorder who had experienced an opioid overdose (N = 17) and those who had not (N = 32); voxel-based morphometry showed lower hippocampal volume in the overdose group, evident on post hoc analysis in the left but not the right hippocampus. The authors say the findings strengthen the evidence that hippocampal injury is associated with non-fatal opioid overdose, hypothesised to underlie overdose-related amnestic syndrome."),
  A("todaro_2023", "Methods > Participants, 1st paragraph", "Study participants comprised two cohorts of individuals with OUD that underwent a structural MRI",
    "Two cohorts scanned as part of other imaging research: 35 at the University of Pennsylvania (18 to 60 years old, DSM-IV-TR opioid dependence, self-reported daily heroin or prescription opioid use for more than 2 weeks in the past 3 months, free of chronic psychiatric disorders) and 14 at the National Institutes of Health (18 to 80 years old, lifetime moderate or severe opioid use disorder, no head trauma with loss of consciousness)."),
  A("todaro_2023", "Methods > Assessments, 1st paragraph", "ODs were defined as opioid ODs that required intervention by someone to recover",
    "Overdose history came from the Addiction Severity Index question on how many times the person had overdosed; overdoses were defined as opioid overdoses that required intervention by someone to recover, not simply sleeping it off, and included intentional suicide attempts; the overdose group reported 1 or more, the other group none."),
  A("todaro_2023", "Results > Hippocampal volume, 1st and 2nd paragraphs", "the OD group had a significantly lower hippocampal volume than the NOD group",
    "Bilateral hippocampal volume lower in the overdose group: unadjusted mean 0.48 ± 0.05 against 0.51 ± 0.06, adjusted difference 0.021 ± 0.010, F(1,43) = 4.43, p = 0.041, partial eta squared 0.09. Exploratory post hoc: left 0.49 ± 0.05 against 0.51 ± 0.06, p = 0.025; right 0.48 ± 0.05 against 0.51 ± 0.06, p = 0.082, not significant. Controlling for alcohol, cannabis or stimulant use disorder gave similar results (p = 0.048). Voxel-wise analysis found one cluster of lower volume in the left hippocampus (1401 mm3)."),
  A("todaro_2023", "Results > Demographics and clinical characteristics, 1st paragraph", "No significant differences were observed between the OD and NOD cohorts for sex",
    "No significant differences between the groups in sex, race, age, body mass index, years of education, cigarette smoking, WASI scores, ASI drug scores, years of opioid use or days since last opioid use; the overdose group had current cannabis use disorder less often (1/17 against 11/32, p = 0.027) and a trend towards more current alcohol use disorder (5/17 against 3/32, p = 0.071).", "qualifies"),
  A("todaro_2023", "Discussion, 1st paragraph", "association between fentanyl overdose and acute hippocampal injury with diffusion-weighted imaging",
    "No difference was found in the effect of age on hippocampal volume between the groups; the authors write that the results suggest the differences could be attributed to a prior overdose, consistent with earlier case reports and series showing an association between fentanyl overdose and acute hippocampal injury."),
  A("todaro_2023", "Introduction, 2nd paragraph", "over 20 cases of an amnestic syndrome attributable to opioid-induced acute hippocampal injury",
    "Second-hand, from the introduction: the hippocampus is especially vulnerable to lack of oxygen; over 20 cases of an amnestic syndrome attributable to opioid-induced acute hippocampal injury have been reported in the United States and France; few studies have systematically compared brain structure in people with opioid use disorder with and without a past overdose."),
  A("todaro_2023", "Discussion, 4th paragraph", "First, it lacks details about the number, timing, and clinical severity of past ODs",
    "Limits named by the authors: no details of the number, timing and severity of past overdoses; no neuropsychological data; a relatively small sample; polysubstance use and contaminants not investigated; the relationships are correlational.", "qualifies"),
  A("todaro_2023", "Discussion, 5th paragraph", "recruited prior to the nearly complete replacement of heroin by fentanyl",
    "The cohorts were recruited before the nearly complete replacement of heroin by fentanyl in the drug supply; the authors write that their report may be conservative and that more pronounced effects would be expected in cohorts who use fentanyl (an expectation, not measured).", "qualifies"),
  A("mokhtarinejad_2021", "Methods, 1st to 3rd paragraphs", "This cross-sectional pilot study was conducted from August 2016 to October 2017",
    "Cross-sectional pilot study at Loghman-Hakim hospital, Tehran, August 2016 to October 2017: 106 patients with an overdose of illicit drugs, aged 15 to 55, selected consecutively; excluded were people with congenital hearing loss, head or neck trauma, noise exposure, family history of hearing loss or known ototoxic medicines in the past 3 months, and drowsy patients; all had a positive urine drug screen; 11 were excluded (cooperation, ear wax, middle ear problems), leaving 95; 44 healthy outpatients without ear disease or ototoxic drugs were controls; hearing tested by pure tone audiometry, speech audiometry and otoacoustic emissions."),
  A("mokhtarinejad_2021", "Results, 1st to 3rd paragraphs", "Most of the patients (n = 85, 89.5%) consumed drugs orally",
    "95 patients (60 men, 35 women); 85 (89.5%) took the drugs orally; 42 (44.2%) took them intentionally and the rest accidentally; 23 (24.2%) had a history of chronic drug use. Urine showed only opioids in 60 (63.2%), only stimulants in 19 (20%) and both in 16 (16.8%); the opioids were methadone (18, 30%), tramadol (18, 30%), opium (8, 13.3%) and others (16, 26.7%)."),
  A("mokhtarinejad_2021", "Results > Comparison Between Patients and Control Group, 1st and 2nd paragraphs; Table 1; Table 2 with its note",
    "SNHL was found in 15.8% of the patients (n=15), compared with 2.3%",
    "Sensorineural hearing loss in 15.8% of patients (n = 15) against 2.3% of controls (one person). Patients were younger (28.9 ± 10.2 against 37.0 ± 8.9 years) and smoked more (64.2% against 9.1%). Odds ratio 8.06 (95% CI 1.03 to 63.12, p = 0.047) unadjusted and 14.48 (1.54 to 136.44, p = 0.019) adjusted for age, sex and smoking (Table 2; the abstract prints the lower limit as 1.53)."),
  A("mokhtarinejad_2021", "Abstract (Results and Conclusion)", "The frequency of hearing loss was 21.7% in opioid users, 5.3% in stimulant",
    "Hearing loss in 21.7% of people who had taken opioids, 5.3% of those who had taken stimulants and 6.3% of those who had taken both; the authors conclude that an overdose of illicit drugs can potentially affect hearing, that methadone and tramadol in particular have been found to affect it, and that longitudinal studies are needed."),
  A("mokhtarinejad_2021", "Results > Characteristics of Patients With Hearing Loss, 1st paragraph; Table 3", "The severity of SNHL, except in 1 patient with moderate SNHL, was mild",
    "Of the 15 people with hearing loss, 12 were men and 3 women, aged 17 to 54; 10 had it in both ears; all but 1 (moderate) had mild loss; 4 had a history of chronic opioid use. Table 3 lists methadone and tramadol most often among their drugs."),
  A("mokhtarinejad_2021", "Discussion, 1st paragraph", "subjective hearing problems were not observed in the patients",
    "The authors note the wide confidence interval of the adjusted risk, which should be confirmed with more participants; the hearing loss was mild except in one patient and subjective hearing problems were not observed; methadone and tramadol were the most common drugs among people with hearing loss.", "qualifies"),
  A("mokhtarinejad_2021", "Discussion > Strength, Limitation, and Recommendation, 1st paragraph", "First, one limitation was small sample size",
    "Hearing was screened in patients without any hearing symptoms; named limits: small sample size; the amounts of drugs taken were not investigated because the patients' information was not reliable.", "qualifies"),
 ],
 "grade": G(1, 1,
   "Observational evidence starts low; rated down once for risk of bias (one-time comparisons, self-reported overdoses, controls that differ in age and smoking, no measures from before the overdose) and once for imprecision; very low is the floor. The answer says the differences are linked with a survived overdose, never that the overdose caused them.",
   "Both studies are cross-sectional: differences may predate the overdose; overdoses self-reported without detail (US); hearing controls older, more often women and rarely smokers, and hearing never known from before (Tehran).",
   "Small samples: 17 against 32 with p = 0.041; the adjusted hearing odds ratio has an interval of 1.54 to 136.44 resting on one hearing loss among 44 controls.",
   inc_note="Two studies of different outcomes; each finding rests on one study."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": DATE, "change": "New answer drafted from the PMC full texts of Todaro et al. (2023) and Mokhtarinejad et al. (2021) by the v65 writer (batch h36)."}],
 "verification": V(),
 "plain": (
  "Surviving an opioid overdose may not be the end of the harm. In a US study, 49 people with opioid use disorder had brain "
  "scans: the 17 who said they had survived an overdose had, on average, a smaller hippocampus, the part of the brain central "
  "to memory, than the 32 who had not, a difference clearest on the left side. In a hospital in Tehran, Iran, hearing tests "
  "found hearing loss of the inner ear or its nerve in 15.8% of 95 people treated for a drug overdose, against 2.3% of 44 "
  "healthy people; it was 21.7% among those whose urine showed only opioids, mostly methadone and tramadol. Almost all of it "
  "was mild, and no one had noticed it. Both studies are small and looked only once, so they cannot show that the overdose "
  "caused these differences: the brain differences may have been there before, and no one's hearing was known from before "
  "the overdose. The brain study had no memory tests, so what its finding means for daily life is not known."),
}

# ---------------------------------------------------------------- Myth 2: cannabis and cancer immunotherapy
c2 = {
 "id": "cl_can_immunotherapy_interaction",
 "substance": "cannabis",
 "section": 14,
 "statement": (
  "Whether cannabis makes cancer immunotherapy work less well has not been shown: the two Israeli observational reports behind "
  "the warning could largely not be verified when their published numbers were rechecked, and their cannabis and comparison "
  "groups differed at the start (Piper et al., 2024, Cancers; funded by the Geisinger Academic Clinical Research Center; no "
  "conflict-of-interest statement in the PMC text read). The two reports (second-hand, as the recheck describes them): a "
  "retrospective study of 89 patients given the immunotherapy nivolumab and 51 given nivolumab and cannabis, in which cannabis "
  "was associated with a lower response rate (odds ratio 3.1), and a prospective study of 68 patients on immunotherapy and 34 on "
  "immunotherapy and cannabis, with median overall survival of 6.4 months among cannabis users against 28.5 months among "
  "non-users; together cited 202 times, including by clinical practice guidelines. The recheck, prompted by anonymous PubPeer "
  "comments, found: in the retrospective report, patients using cannabis were 5.7 years younger (p = 0.0021), a difference not "
  "reported as significant, and smoked tobacco more often (56.9% against 40.4%; p = 0.0609, not quite significant); in the "
  "prospective report, 67% of patients using cannabis already had cancer in the liver against 19% of the others, reported with "
  "p = 0.89 but significant on recalculation (p < 0.0001), and more of them received immunotherapy as second-line or later "
  "treatment (76.4% against 54.4%; reported as not significant, recalculated p = 0.0307), while the report gave no information "
  "on tobacco smoking. Of the 22 p-values in the prospective report's corrected table, only 1 (4.5%) could be verified with the "
  "test the methods named; 17 matched a different test (chi-square with Yates correction) and 4 could not be reproduced with "
  "any of three tests; percentages were miscalculated (for example 13 of 34 printed as 22.0% instead of 38.2%). The authors "
  "suggest that cannabis use may simply be a marker of more advanced, symptomatic disease; they say they are not suggesting "
  "anyone did anything nefarious; and they cite a later study (second-hand) in which, among people with advanced non-small-cell "
  "lung cancer given pembrolizumab, cannabis (102 people, against 99) did not significantly change survival, and THC did not "
  "change the benefit of a similar immunotherapy in a mouse model of bowel cancer. Limits: only published numbers could be "
  "rechecked, because the raw data were not available (a request to the corresponding author was not answered); the reports "
  "covered few cancer types; and the authors say an effect is mechanistically plausible, since cannabis could suppress the "
  "immune system, and that larger prospective studies accounting for confounders such as tobacco smoking may be warranted. "
  "The recheck does not show that cannabis is harmless with immunotherapy. Certainty: very low. Status: contested."),
 "population": "Cancer patients treated with immune checkpoint immunotherapy in two Israeli observational studies (140 and 102 patients), as rechecked from their published reports",
 "exposure": "Cannabis use during immunotherapy",
 "comparator": "Patients on immunotherapy not using cannabis",
 "outcome": "Response to immunotherapy and survival (as reported by the original studies); whether the reported statistics and group comparisons could be verified",
 "relation": "insufficient-evidence",
 "magnitude": ("Original reports (second-hand): odds ratio 3.1 for lower response with cannabis (140 patients); median overall survival "
  "6.4 against 28.5 months (102 patients). Recheck: 1 of 22 p-values verified (4.5%), 17 matched Yates' test, 4 unreproducible; age "
  "gap 5.7 years (p = 0.0021); smoking 56.9% against 40.4% (p = 0.0609); liver metastasis 67% against 19% (reported p = 0.89, "
  "recalculated p < 0.0001); second-line or later 76.4% against 54.4% (reported p = 0.05178, recalculated p = 0.0307)."),
 "evidence": [
  A("piper_2024", "Abstract", "The corrected prospective report contained 22 p-values, but only one (4.5%) could be verified",
    "A retrospective (N = 140) and a prospective (N = 102) observational Israeli study by Bar-Sela and colleagues, about cannabis potentially adversely affecting response to immunotherapy, have together been cited 202 times, including by clinical practice guidelines. Of 22 p-values in the corrected prospective report only one (4.5%) could be verified; cannabis users were significantly younger, not reported in the retrospective report; percentages were miscalculated (13/34 reported as 22.0% instead of 38.2%). The authors say a harmful interaction is mechanistically plausible but the reports should be viewed cautiously, and larger prospective studies accounting for confounds such as greater nicotine smoking among cannabis users may be warranted."),
  A("piper_2024", "1. Introduction, 3rd paragraph", "The median overall survival was 6.4 months among cannabis users versus 28.5 months",
    "Second-hand description of the original reports: the retrospective one compared 89 patients given nivolumab with 51 given nivolumab and cannabis, cannabis being associated with a decreased response rate (odds ratio 3.1), and was cited 124 times including by two clinical practice guidelines; the prospective one compared 68 immunotherapy patients with 34 also taking cannabis, median overall survival 6.4 against 28.5 months (p < 0.001), cited 78 times; anonymous PubPeer postings raised problems with both."),
  A("piper_2024", "1. Introduction, 4th paragraph", "The prospective study [9] did not contain any information on smoking tobacco",
    "Observational studies with self-selected participants may have important confounds; many studies report that people who use marijuana more often have used nicotine; smoking causes many cancers; the prospective study gave no information on tobacco smoking or whether the groups were similar on it."),
  A("piper_2024", "3. Results > 3.1, 2nd paragraph", "the members of the immunotherapy + cannabis group were 5.7 years (significantly) younger",
    "Retrospective report: although not reported as significant, the immunotherapy and cannabis group was 5.7 years younger (t(138) = 3.137, p = 0.0021); smoking was more frequent in that group (56.9% against 40.4%), not quite significant (p = 0.0609)."),
  A("piper_2024", "3. Results > 3.2, 1st and 2nd paragraphs", "However, reanalysis revealed that this baseline difference was significant (p < 0.0001",
    "Prospective report: immunotherapy as first-line against second-line or later was reported as non-significant (p = 0.05178) but recalculated as chi-square p = 0.0307; cannabis users (76.4%) were more likely than non-users (54.4%) to receive it as second-line or later. Liver metastasis, 19% in the immunotherapy group against 67% in the immunotherapy and cannabis group, was reported with p = 0.89, but the baseline difference was significant on reanalysis (p < 0.0001 for all three tests)."),
  A("piper_2024", "3. Results > 3.3, 1st and 2nd paragraphs", "Of the 22 p-values reported from 2 × 2 analyses, 4 (18.2%) could not",
    "Corrected Table 1 of the prospective report: of 22 p-values, 4 (18.2%) could not be replicated with chi-square, Fisher's exact test or chi-square with Yates correction; 17 corresponded to Yates, a different statistic from that listed in the methods; overall 4.5% verified. Three percentage errors among cannabis users: 13/34 reported as 22.0% (calculated 38.2%), 13/34 reported as 34.1% (38.2%), 8/34 reported as 13.2% (23.5%); 19 rounding errors."),
  A("piper_2024", "4. Discussion, 4th paragraph", "cannabis may simply be a proxy for a high-burden symptomatic disease",
    "The authors suggest the age gap could reflect less prescribing of cannabis to older patients, or that cannabis users had more aggressive or advanced cancer; as they were much more likely to have liver metastasis at baseline, cannabis may simply be a proxy for high-burden symptomatic disease. An email to the corresponding author requesting the original data was not answered.", "qualifies"),
  A("piper_2024", "4. Discussion, 5th paragraph", "cannabis did not significantly impact the survivability following pembrolizumab",
    "Second-hand: a later report found that THC did not affect the benefit of anti-PD-L1 antibody treatment in a mouse colorectal model, and that among patients with advanced non-small-cell lung cancer, those using cannabis (N = 102, younger and more often with brain metastasis) did not differ significantly in survival after pembrolizumab from those not using it (N = 99)."),
  A("piper_2024", "4. Discussion, 6th paragraph", "involved a limited number of cancer types, which should not be considered universally applicable",
    "The two studies involved a limited number of cancer types and should not be considered universally applicable to cancer immunotherapy; the authors caution against dismissing potential benefits of cannabinoids on the basis of possibly unverifiable statistics.", "qualifies"),
  A("piper_2024", "4. Discussion, 3rd paragraph", "we are not suggesting that anyone has engaged in anything nefarious",
    "The authors state that despite the many differences from the earlier reports they are not suggesting anyone did anything nefarious, and commend the reports for addressing a timely topic.", "qualifies"),
  A("piper_2024", "4. Discussion, 9th paragraph", "only a subset of the originally reported findings could be assessed for veracity",
    "Limit named by the authors: only a subset of the original findings could be assessed because the full raw data were unavailable; some results classed as unverified may have been misreported through floor rounding instead.", "qualifies"),
 ],
 "grade": G(1, 0,
   "Observational evidence starts low; rated down once for risk of bias (the original studies' groups differed at the start and their figures could largely not be verified): very low. The answer says the interaction is not shown, not that it is absent.",
   "The original studies are observational with unbalanced groups (age, liver metastasis, line of treatment, smoking unknown) and largely unverifiable statistics; the recheck used published numbers only.",
   "Not rated down further: very low is the floor.",
   ind_note="Rated as worded: few cancer types and two Israeli centres' reports, as the answer says.",
   inc_note="The later lung cancer study (second-hand) points the other way; not rated down further since very low is the floor."),
 "status": "contested",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": DATE, "change": "New answer drafted from the PMC full text of Piper et al. (2024) by the v65 writer (batch h36)."}],
 "verification": V(),
 "plain": (
  "A warning that cannabis stops cancer immunotherapy from working rests mainly on two Israeli studies, of 140 and 102 "
  "patients, cited more than 200 times, including by medical guidelines. When another team rechecked their published "
  "numbers in 2024, much did not add up. In one table, only 1 of 22 test results could be confirmed with the test the study "
  "said it used, and some percentages were wrong. The groups also differed from the start: in the first study the patients "
  "using cannabis were almost six years younger, and in the second, two in three of them already had cancer in the liver, "
  "against about one in five of the others. That means cannabis may have been a sign of sicker patients rather than the cause "
  "of worse results. A later study the recheck cites found no clear effect of cannabis on survival in people with lung cancer "
  "on immunotherapy. None of this proves cannabis is safe with immunotherapy: an effect is possible in theory, the raw data "
  "were not available, and the authors call for larger, better-matched studies."),
}

# ---------------------------------------------------------------- Myth 3: cocaine in a fingerprint
c3 = {
 "id": "cl_coc_fingerprint_contact",
 "substance": "cocaine",
 "section": 3,
 "statement": (
  "Cocaine and its main breakdown product, benzoylecgonine (BZE), often taken as a sign that cocaine was used, can be found in "
  "the fingerprints of people who only touched cocaine, in one small UK laboratory study (Jang et al., 2020, Scientific "
  "Reports; University of Surrey, with Forensic Science Ireland; funded by an EPSRC equipment grant and Intelligent "
  "Fingerprinting Limited; fingerprints analysed by paper spray mass spectrometry). Three people who did not use drugs touched "
  "seized street cocaine (41% pure, with traces of BZE and other substances): BZE was found in their fingerprints taken from "
  "unwashed hands; after hand washing BZE was no longer found, while cocaine still was in two of the three. In 28 people who "
  "did not use drugs and had no planned contact, cocaine was found in 7 and BZE in 2 fingerprint samples from unwashed hands, "
  "and neither after hand washing. In three people who touched pure cocaine powder and went about their day, cocaine stayed in "
  "their fingerprints for up to 48 hours and was not found later (up to 12 days in two people); a larger amount touched or "
  "washing hands before the print did not significantly change that window. Among 26 patients of a drug rehabilitation clinic "
  "who said they had used cocaine in the past 24 hours, cocaine in a fingerprint could not tell use from contact even after "
  "hand washing; two whose saliva (oral fluid) test was negative for cocaine had cocaine and BZE in fingerprints from unwashed "
  "hands, and after washing BZE was gone while cocaine remained. With hands washed first, BZE was found only in people whose "
  "saliva test was positive for cocaine: a test counting BZE in at least one of two fingerprints gave accuracy 95%, sensitivity "
  "90% and specificity 100% (n = 86 as printed; 2 of 19 people with a positive saliva test had no BZE-positive fingerprint, "
  "89.5% detected). The authors conclude that cocaine or BZE in a fingerprint from unwashed hands, such as a fingermark left at a "
  "crime scene, shows either use or recent contact (within about 48 hours), not that a person took cocaine. Limits: very small "
  "numbers from one team; for safety only small amounts were touched, so how long larger amounts persist is unknown; the amount "
  "of sweat in a fingerprint was not controlled; only fingerprint tests by this method were studied, not urine, blood or hair "
  "tests. Certainty: very low. Status: single-study."),
 "population": "Adults in the UK: 28 people who did not use drugs; 3 who touched street cocaine and 3 who touched pure cocaine powder (none of them people who used drugs); 26 patients at a drug rehabilitation clinic who reported cocaine use in the past 24 hours",
 "exposure": "Touching cocaine without taking it",
 "comparator": "Using cocaine (patients with a positive saliva test); people with no planned contact",
 "outcome": "Cocaine and benzoylecgonine detected in fingerprints, before and after hand washing",
 "relation": "describes",
 "magnitude": ("No planned contact (28 people): cocaine in 7 and BZE in 2 unwashed fingerprint samples, none after washing. After "
  "touching cocaine: BZE in unwashed prints of 3 of 3; cocaine detected up to 48 hours. With washed hands, BZE test: accuracy "
  "95%, sensitivity 90%, specificity 100% (n = 86); 17 of 19 saliva-positive patients detected (89.5%)."),
 "evidence": [
  A("jang_2020", "Abstract", "cocaine and its primary metabolite, benzoylecgonine, can be detected in fingerprints of non-drug users",
    "A commonly held belief is that detecting drug metabolites in fingerprints can confirm a drug was ingested; the study shows cocaine and benzoylecgonine in the fingerprints of people who did not use drugs after contact with cocaine, cocaine persisting above environmental levels for up to 48 hours. If hands were washed before the fingerprint, BZE was detected only after cocaine was taken; a test based on BZE in at least one of two fingerprints had accuracy 95%, sensitivity 90% and specificity 100% (n = 86)."),
  A("jang_2020", "Results > Fingerprint samples donated directly following contact with street cocaine, 1st paragraph; Methods > Sample collection, 2nd paragraph",
    "the detection of a drug metabolite in a fingerprint provided from unwashed hands does not",
    "Three donors who did not use drugs touched 2 mg of cocaine seized by Irish police (purity 41%, with traces of benzoylecgonine, ecgonine methyl ester, caffeine, lignocaine and levamisole). BZE was detected in their fingerprints from unwashed hands; the authors note that they and others had hypothesised that a metabolite confirms use, and that these results show it does not necessarily come from use. After hand washing, cocaine was still found in the prints of Donors 1 and 3, but BZE no longer."),
  A("jang_2020", "Results > Fingerprint samples donated from non-drug users, 1st paragraph; Methods > Sample collection, 1st paragraph",
    "Prior to handwashing, cocaine and BZE were detected in 7 and 2 fingerprint samples",
    "Fingerprints from 28 people who did not use drugs, at the University of Surrey: before hand washing cocaine was detected in 7 and BZE in 2 fingerprint samples, none containing both; after hand washing (soap and water, then gloves for 10 minutes) neither was detected in any sample."),
  A("jang_2020", "Results > Persistence of cocaine on the fingertips, 1st and 2nd paragraphs; Methods > Sample collection, 3rd paragraph",
    "Neither increased cocaine dose nor handwashing prior to donation of a sample had a significant",
    "Three donors who did not use drugs touched cocaine hydrochloride powder (99% purity) and gave fingerprints at 3 to 48 hours while carrying out their usual daily activities, hand washes not controlled; two gave prints up to 12 days. Cocaine was not observed to persist longer than 48 hours; BZE was not detected in any of these prints. Neither a larger amount touched nor hand washing before the sample significantly changed the time window in which cocaine was found."),
  A("jang_2020", "Results > Patient fingerprint samples, 1st and 2nd paragraphs; Methods > Sample collection, 5th paragraph",
    "no clear distinction between ingestion and contact can be made on the basis of cocaine",
    "Fingerprints from 26 patients at a drug rehabilitation clinic who reported cocaine use within the last 24 hours (21 also gave prints after hand washing): cocaine was at levels above environmental, but cocaine alone could not distinguish use from contact, even after hand washing. Patients 8 and 25, whose oral fluid tested negative for cocaine, had cocaine and BZE in fingerprints before hand washing; after washing cocaine was still detected but BZE no longer."),
  A("jang_2020", "Discussion, 3rd paragraph", "Provided hands were washed prior to giving a sample, BZE was ONLY observed",
    "With hands washed first, BZE was observed only in fingerprints of people whose oral fluid was positive for cocaine; it was not found after washing even immediately after contact with street cocaine, nor in people who did not use drugs or patients with a negative oral fluid test. Of 19 patients with oral fluid positive for BZE, 2 had no positive fingerprint (detection rate 89.5%); a test needing at least 1 of 2 fingerprints positive gave accuracy 95%, sensitivity 90%, specificity 100% (n = 86)."),
  A("jang_2020", "Discussion, 1st paragraph", "does not necessarily indicate it has been ingested, it does show either ingestion",
    "Cocaine in a fingerprint shows either use of cocaine or recent contact with it; more than 48 hours after contact it was no longer detected by this method; BZE from unwashed hands likewise shows either use or recent handling, so cocaine or BZE in a fingermark can be forensically significant but does not show that a person consumed cocaine."),
  A("jang_2020", "Discussion, 2nd and 4th paragraphs", "for health and safety reasons, the dose of cocaine that could be touched was limited",
    "Limits named by the authors: for health and safety the amount touched was limited to 2 mg, so how long larger amounts persist could not be tested; the sample volume of a fingerprint is unknown and the amount of sweat was not controlled or accounted for, causing variability and limiting quantitative results.", "qualifies"),
  A("jang_2020", "Acknowledgments", "funding from the EPSRC strategic equipment grant EP/P001440/1 and Intelligent Fingerprinting Limited",
    "Funding acknowledged from an EPSRC strategic equipment grant and Intelligent Fingerprinting Limited; Forensic Science Ireland facilitated the contact experiments.", "qualifies"),
 ],
 "grade": G(1, 0,
   "Laboratory and clinic samples, not randomised: starts low; rated down once for risk of bias (three people per contact experiment, one team, uncontrolled sweat, part company funding): very low. The answer describes what was detected; it does not say how often fingerprint tests are used or wrong.",
   "Very small numbers (three donors per contact experiment, 26 patients), one team, uncontrolled sweat, a co-funder named Intelligent Fingerprinting Limited; the 100% specificity rests on few samples.",
   "Not rated down further: very low is the floor.",
   ind_note="Rated as worded: fingerprint tests by one method, not urine, blood or hair tests."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": DATE, "change": "New answer drafted from the PMC full text of Jang et al. (2020) by the v65 writer (batch h36)."}],
 "verification": V(),
 "plain": (
  "When the body breaks cocaine down, it makes a substance called benzoylecgonine, and finding it has often been taken as a "
  "sign that someone used cocaine, not just touched it. In a small UK laboratory study, three people who had never used "
  "cocaine touched street cocaine, and both cocaine and benzoylecgonine showed up in their fingerprints (the street "
  "cocaine itself held traces of it). Among 28 people who did not use drugs at all, a few fingerprint samples held one or "
  "the other before they washed their hands. Cocaine stayed on the fingertips of people who had touched it for up to 48 "
  "hours, even when they washed their hands before giving the print. Only when hands were washed first did benzoylecgonine "
  "show up solely in people who had used cocaine, so a carefully taken fingerprint test could tell touching from using in "
  "this study. A print from unwashed hands, like a fingermark left somewhere, shows use or recent contact, not which. The "
  "study was very small, only small amounts were touched, and it says nothing about urine, blood or hair tests."),
}

claims = [c1, c2, c3]
out = ROOT / "data/claims/_incoming/v65_w1655.json"
out.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, funding, settle, rob, findings):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison,
            "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap, "replication": {"status": "not-attempted"},
            "funding": funding, "what_would_settle_it": settle, "risk_of_bias": rob,
            "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in findings],
            "verification": {"status": "first-pass", "first_pass_by": WR, "first_pass_on": DATE,
                             "source_read": f"PMC full text {PMCID[ref]} (open access; all sections, tables and notes)."}}

cards = {
 "heroin/sc_todaro_2023.json": card("todaro_2023", "heroin", "cross-sectional",
   "One-time structural MRI (voxel-based morphometry) of 49 people with opioid use disorder from two US research cohorts (University of Pennsylvania, 35; NIH, 14), compared by self-reported past opioid overdose.",
   "Whether hippocampal volume differs between people with opioid use disorder with and without a reported past overdose.",
   "Whether the overdose caused the difference (no scan before it); what it means for memory (no tests); effects of fentanyl.",
   {"n_total": 49, "recruitment": "Participants of other imaging studies at two centres (Methods > Participants).",
    "selection_effects": "Research volunteers in good physical health; 17 with and 32 without a reported overdose."},
   {"measurement": "Addiction Severity Index question on number of overdoses; overdose needing someone's intervention, suicide attempts included.",
    "polysubstance": "Alcohol, cannabis and stimulant use disorders recorded and adjusted for in a further analysis."},
   {"controls": "People with opioid use disorder reporting no overdose.", "unmeasured_premorbid": "Brain structure before any overdose; number, timing and severity of overdoses."},
   {"instruments": "3 T T1-weighted MRI, SPM12/CAT12 voxel-based morphometry, Neuromorphometrics hippocampal region.",
    "operationalization": "Mean grey matter volume in the bilateral hippocampal region; left and right post hoc; voxel-wise search within the hippocampus.",
    "n_outcomes_tested": 4, "multiplicity_correction": "Family-wise correction for the voxel-wise search only."},
   {"effect_sizes": "0.48 against 0.51, adjusted difference 0.021, p = 0.041, partial eta squared 0.09; left p = 0.025; right p = 0.082.",
    "covariates": "Total intracranial volume, age, sex, cohort/scanner.", "preregistration": "unknown"},
   {"results_show": "Smaller hippocampal volume in people reporting a past overdose, clearest on the left.",
    "claimed": "Differences could be attributed to a prior overdose; consistent with hypoxic injury.", "gap_assessment": "minor"},
   {"funder": "Commonwealth of Pennsylvania CURE grant, Brain & Behavior Research Foundation, US National Institutes of Health grants and NIAAA intramural support.",
    "declared_conflicts": "One author (Kranzler) lists advisory, consulting and research ties to pharmaceutical companies and a patent on genotype-guided opioid dosing; others none."},
   "Brain scans and memory tests of people with opioid use disorder repeated before and after an overdose, compared with people who did not overdose.",
   {"instrument": "ROBINS-E", "domains": [
     {"domain": "Bias due to confounding", "judgment": "some-concerns", "note": "Pre-existing brain differences and other drug use cannot be excluded."},
     {"domain": "Bias in measurement of the exposure", "judgment": "some-concerns", "note": "Overdose self-reported without detail."}],
    "overall": "some-concerns", "reasoning": "Small cross-sectional comparison with self-reported exposure."},
   [("Hippocampal volume lower in 17 people with a past overdose than in 32 without (p = 0.041); left p = 0.025, right p = 0.082.", "Results > Hippocampal volume, 1st paragraph"),
    ("Overdose defined as needing someone's intervention to recover, suicide attempts included; self-reported.", "Methods > Assessments, 1st paragraph"),
    ("Limits: no detail of overdoses, no neuropsychological tests, small sample, correlational.", "Discussion, 4th paragraph")]),
 "heroin/sc_mokhtarinejad_2021.json": card("mokhtarinejad_2021", "heroin", "cross-sectional",
   "Cross-sectional pilot study at Loghman-Hakim hospital, Tehran (2016 to 2017): hearing tests in 95 people treated for an overdose of illicit drugs and 44 healthy outpatients.",
   "Whether hearing loss is more common among people treated for a drug overdose than among healthy outpatients at one hospital.",
   "Whether the overdose caused the hearing loss (no earlier hearing test); whether it lasts; how common it is elsewhere.",
   {"n_total": 139, "recruitment": "106 consecutive overdose patients aged 15 to 55, 11 excluded; controls from outpatients (Methods).",
    "selection_effects": "Drowsy, noise-exposed or ototoxic-medicine patients excluded; controls older, more often women and rarely smokers."},
   {"measurement": "Overdose with a positive urine drug screen; drugs grouped as opioids, stimulants or both.",
    "polysubstance": "Opioids with stimulants in 16 patients; alcohol in 9."},
   {"controls": "44 healthy outpatients without ear disease or ototoxic drugs.", "unmeasured_premorbid": "Hearing before the overdose; amounts taken."},
   {"instruments": "Pure tone audiometry, speech audiometry, distortion product otoacoustic emissions, tympanometry.",
    "operationalization": "Sensorineural hearing loss: BIAP mean threshold above 20 dB.", "n_outcomes_tested": 4,
    "multiplicity_correction": "None reported."},
   {"effect_sizes": "15.8% against 2.3%; adjusted odds ratio 14.48 (1.54 to 136.44).", "covariates": "Age, sex, smoking.", "preregistration": "unknown"},
   {"results_show": "More hearing loss, almost all mild and unnoticed, among overdose patients, especially opioid overdoses.",
    "claimed": "Illicit drug overdose can potentially affect hearing, especially methadone and tramadol; longitudinal studies needed.",
    "gap_assessment": "minor"},
   {"funder": "Shahid Beheshti University of Medical Sciences.", "declared_conflicts": "None declared."},
   "Hearing tests repeated over time in people after an overdose, with a hearing test from before where possible and matched controls.",
   {"instrument": "ROBINS-E", "domains": [
     {"domain": "Bias due to confounding", "judgment": "high", "note": "Controls differ in age, sex and smoking; adjustment with one control case."},
     {"domain": "Bias in selection of participants into the study", "judgment": "some-concerns", "note": "One hospital; controls chosen from outpatients."}],
    "overall": "high", "reasoning": "Small pilot with unmatched controls and no earlier hearing data."},
   [("Hearing loss in 15.8% of 95 overdose patients against 2.3% of 44 controls; adjusted odds ratio 14.48 (1.54 to 136.44).", "Results > Comparison Between Patients and Control Group; Tables 1 and 2"),
    ("21.7% with only opioids, 5.3% only stimulants, 6.3% both.", "Abstract"),
    ("All but one case mild; no subjective hearing problems.", "Results > Characteristics of Patients With Hearing Loss; Discussion, 1st paragraph")]),
 "cannabis/sc_piper_2024.json": card("piper_2024", "cannabis", "narrative-review",
   "Statistical recheck of the published tables of two Israeli observational studies (Taha 2019; Bar-Sela 2020 and its 2022 correction) on cannabis and immunotherapy, without raw data.",
   "Whether the published statistics of the two studies can be reproduced and whether their groups were comparable at baseline.",
   "Whether cannabis does or does not change the effect of immunotherapy.",
   {"n_total": 242, "recruitment": "Patients of the two original studies (140 and 102), not recruited by this team.",
    "selection_effects": "Published reports only; raw data unavailable."},
   {"measurement": "Cannabis use as defined by the original studies.", "polysubstance": "Tobacco smoking reported in one study only."},
   {"controls": "Original studies' non-cannabis groups.", "unmeasured_premorbid": "Disease burden, smoking."},
   {"instruments": "Chi-square, Fisher's exact and Yates tests, t-test, percentage checks (GraphPad Prism, Excel).",
    "operationalization": "Verified, misreported or unverified p-values.", "n_outcomes_tested": 30,
    "multiplicity_correction": "Not applicable."},
   {"effect_sizes": "1 of 22 p-values verified; age gap 5.7 years (p = 0.0021); liver metastasis 67% against 19% (p < 0.0001).",
    "covariates": "None.", "preregistration": "none"},
   {"results_show": "Many published statistics could not be verified; groups differed at baseline.",
    "claimed": "The reports should be viewed cautiously; larger, matched studies may be warranted.", "gap_assessment": "none"},
   {"funder": "Geisinger Academic Clinical Research Center.", "declared_conflicts": "No conflict-of-interest statement in the PMC text read."},
   "A large prospective study of patients on immunotherapy, matched or adjusted for age, cancer spread, line of treatment and tobacco smoking.",
   {"instrument": "none-applicable", "domains": [
     {"domain": "Basis of the claims", "judgment": "some-concerns", "note": "Published numbers only, no raw data."}],
    "overall": "some-concerns", "reasoning": "A transparent recheck limited to published tables."},
   [("Only 1 of 22 p-values in the corrected table verified; 17 matched Yates; 4 unreproducible.", "3. Results > 3.3"),
    ("Cannabis group 5.7 years younger (p = 0.0021) in the retrospective study.", "3. Results > 3.1, 2nd paragraph"),
    ("Liver metastasis 67% against 19%, reported p = 0.89, recalculated p < 0.0001.", "3. Results > 3.2, 2nd paragraph")]),
 "cocaine/sc_jang_2020.json": card("jang_2020", "cocaine", "test-accuracy",
   "UK laboratory study (University of Surrey): cocaine and benzoylecgonine in fingerprints after touching cocaine, over time, and in clinic patients, by paper spray mass spectrometry.",
   "Whether touching cocaine leaves cocaine and benzoylecgonine in fingerprints, for how long, and whether hand washing lets a fingerprint test tell use from contact.",
   "How often fingerprint tests mislead in practice; results for larger amounts; urine, blood or hair tests.",
   {"n_total": 60, "recruitment": "28 people who did not use drugs at the University of Surrey, 3 + 3 contact donors, 26 clinic patients (Methods > Sample collection); 60 is the editors' sum, overlap between groups not stated.",
    "selection_effects": "Tiny convenience samples."},
   {"measurement": "Planned contact with street cocaine or pure cocaine powder; reported recent use and oral fluid test in patients.",
    "polysubstance": "Not considered."},
   {"controls": "People who did not use drugs; patients with negative oral fluid tests.", "unmeasured_premorbid": "Amount of sweat in a fingerprint."},
   {"instruments": "Paper spray high-resolution mass spectrometry; Quantisal oral fluid test confirmed by LC-MS/MS.",
    "operationalization": "Detection of cocaine and BZE per fingerprint, before and after hand washing.", "n_outcomes_tested": 2,
    "multiplicity_correction": "Not applicable."},
   {"effect_sizes": "BZE test with washed hands: accuracy 95%, sensitivity 90%, specificity 100% (n = 86).",
    "covariates": "None.", "preregistration": "unknown"},
   {"results_show": "Contact alone puts cocaine and BZE in unwashed fingerprints; with washed hands BZE appeared only after use.",
    "claimed": "Fingermarks show use or recent contact; BZE after hand washing can tell contact from use.", "gap_assessment": "minor"},
   {"funder": "EPSRC strategic equipment grant and Intelligent Fingerprinting Limited (Acknowledgments).",
    "declared_conflicts": "No competing-interests statement found in the PMC text read."},
   "A larger study with many donors, larger amounts touched and blinded testing against a reference test.",
   {"instrument": "QUADAS-2", "domains": [
     {"domain": "Patient selection", "judgment": "high", "note": "Tiny convenience samples."},
     {"domain": "Reference standard", "judgment": "unclear", "note": "Oral fluid test and reported use."}],
    "overall": "high", "reasoning": "Very small samples, one team, part industry funding."},
   [("BZE found in unwashed fingerprints of 3 people who only touched street cocaine; gone after washing.", "Results > street cocaine, 1st paragraph"),
    ("Cocaine persisted up to 48 hours after touching; hand washing before the print did not change this.", "Results > Persistence, 1st and 2nd paragraphs"),
    ("With washed hands, BZE test accuracy 95%, sensitivity 90%, specificity 100% (n = 86).", "Discussion, 3rd paragraph")]),
}
for rel, c in cards.items():
    p = ROOT / "data/study-cards/_incoming" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
T = "Myths and facts"
simple = {"claims": {
 "cl_opi_overdose_survivors_brain_hearing": {
  "q": "Once someone survives an overdose, is the harm over?",
  "pages": ["heroin", "prescription-opioids", "fentanyl-and-analogues", "methadone-buprenorphine"],
  "short": "Maybe not: in a US study of 49 people with opioid use disorder, the 17 who had survived an overdose had a smaller memory hub (hippocampus) than the rest.",
  "but": "Both studies took one snapshot: the brain difference may have been there before the overdose, and no one's hearing was known from before it.",
  "how": [
   "In a Tehran hospital, 15.8% of 95 people treated for a drug overdose had hearing loss in the inner ear or its nerve, against 2.3% of 44 healthy people.",
   "It was 21.7% among those whose urine showed only opioids; methadone and tramadol were the drugs most often found in people with hearing loss, almost all of it mild and unnoticed.",
   "Case reports describe sudden memory loss after opioid overdose, including fentanyl; the 49 people scanned, who used heroin or other opioids, were recruited before fentanyl largely replaced heroin.",
   "The brain study had no memory tests and no detail of how many overdoses or how severe, so what the difference means in daily life is unknown."],
  "how_src": [["mokhtarinejad_2021"], ["mokhtarinejad_2021"], ["todaro_2023"], ["todaro_2023"]],
  "rate": "Very low: two small studies, of 49 and 139 people, that looked once and compared groups, so they cannot show the overdose caused the differences.",
  "topic": T, "myth_section": "m-opioids"},
 "cl_can_immunotherapy_interaction": {
  "q": "Does cannabis stop cancer immunotherapy from working?",
  "pages": ["cannabis"],
  "short": "Not shown: a recheck of the two Israeli studies behind this warning, of 140 and 102 cancer patients, could confirm only 1 of 22 test results in one table.",
  "but": "This does not clear cannabis: the authors say an effect is possible in theory and call for larger studies of well-matched patients.",
  "how": [
   "In the first study, patients using cannabis were 5.7 years younger, a clear gap the study did not report; the second gave no data on tobacco smoking.",
   "In the second, 67% of patients using cannabis already had cancer in the liver, against 19% of the others: a large gap that was reported as not significant.",
   "Of the 22 results in that table, 17 matched a different test from the one the study named, and 4 could not be reproduced at all.",
   "A later study the recheck cites, of people with advanced lung cancer, found no clear difference in survival on immunotherapy between 102 using cannabis and 99 not."],
  "how_src": [["piper_2024"], ["piper_2024"], ["piper_2024"], ["piper_2024"]],
  "rate": "Very low: the original studies were not randomised and their groups differed from the start, and the recheck could test only the published numbers, not the raw data.",
  "topic": T, "myth_section": "m-cannabis"},
 "cl_coc_fingerprint_contact": {
  "q": "Does cocaine on your fingertips prove you took it?",
  "pages": ["cocaine"],
  "short": "Not from unwashed hands: in a UK lab study, three people who had only touched cocaine carried it and its breakdown product, thought to prove use, in their fingerprints.",
  "but": "With hands washed first, the breakdown product showed up only in people who had used cocaine, so in this study a careful test could tell touching from use.",
  "how": [
   "After touching cocaine, people still had it in their fingerprints for up to 48 hours, and washing hands just before the print did not shorten that.",
   "Among 28 people who did not use drugs, 7 fingerprint samples held cocaine and 2 its breakdown product before washing; none did after.",
   "Two clinic patients whose saliva test was negative for cocaine had both in their unwashed prints; after washing, only cocaine remained.",
   "Numbers were tiny, only small amounts were touched for safety, and Intelligent Fingerprinting Limited helped fund the work."],
  "how_src": [["jang_2020"], ["jang_2020"], ["jang_2020"], ["jang_2020"]],
  "rate": "Very low: one small lab study by one team, with three people touching cocaine in each test and 26 clinic patients; urine, blood and hair tests were not studied.",
  "topic": T, "myth_section": "m-policy"},
},
 "tf": {
  "heroin": [
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "In a US brain-scan study of people who used heroin or other opioids, overdose survivors had a smaller hippocampus, the brain's memory hub.", "answer": True,
    "why": "The 17 survivors had a smaller hippocampus than the 32 who had not overdosed. The scans were taken once, so the difference may have come first."},
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "A US brain-scan study found that people who survived an overdose of heroin or other opioids had memory tests showing damage.", "answer": False,
    "why": "The study had no memory tests. It found a smaller hippocampus on scans, and what that means in daily life is unknown."}],
  "prescription-opioids": [
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "In a Tehran hospital, about one in five people treated for an overdose of opioids such as methadone or tramadol had hearing loss.", "answer": True,
    "why": "21.7% of those whose urine showed only opioids had hearing loss of the inner ear or its nerve. Almost all of it was mild."},
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "People treated for a drug overdose in a Tehran hospital had hearing loss no more often than healthy people.", "answer": False,
    "why": "15.8% of 95 people had hearing loss, against 2.3% of 44 healthy people. No one's hearing was known from before the overdose."}],
  "fentanyl-and-analogues": [
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "Case reports describe sudden memory loss after opioid overdose, including fentanyl.", "answer": True,
    "why": "A US brain-scan study cites such case reports. Its own 49 people were recruited before fentanyl largely replaced heroin."},
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "The US brain-scan study linking past overdoses with a smaller memory hub was done in people using mostly fentanyl.", "answer": False,
    "why": "Its people had used heroin or other opioids and were recruited before fentanyl largely replaced heroin."}],
  "methadone-buprenorphine": [
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "In a Tehran hospital study of drug overdoses, methadone and tramadol were the drugs most often found in people with hearing loss.", "answer": True,
    "why": "Among people whose urine showed only opioids, 21.7% had hearing loss. Almost all of it was mild, and the study cannot show the drugs caused it."},
   {"claim": "cl_opi_overdose_survivors_brain_hearing", "statement": "People found with hearing loss after an overdose of drugs such as methadone in a Tehran hospital had noticed it themselves.", "answer": False,
    "why": "No one had noticed it; tests found it, and almost all of it was mild."}],
  "cannabis": [
   {"claim": "cl_can_immunotherapy_interaction", "statement": "A recheck of an Israeli study linking cannabis with worse cancer immunotherapy could confirm only 1 of 22 test results in one table.", "answer": True,
    "why": "17 matched a different test from the one named, and 4 could not be reproduced at all. The recheck had only the published numbers."},
   {"claim": "cl_can_immunotherapy_interaction", "statement": "In the Israeli studies behind the cannabis and immunotherapy warning, patients using cannabis were otherwise like those who were not.", "answer": False,
    "why": "In one they were 5.7 years younger; in the other, 67% already had cancer in the liver against 19% of the others."}],
  "cocaine": [
   {"claim": "cl_coc_fingerprint_contact", "statement": "Finding cocaine's breakdown product in a fingerprint from unwashed hands proves the person took cocaine.", "answer": False,
    "why": "In a UK lab study, people who only touched street cocaine carried it in their prints. With washed hands, it showed up only in people who had used cocaine."},
   {"claim": "cl_coc_fingerprint_contact", "statement": "In a UK lab study, cocaine stayed in the fingerprints of people who only touched it for up to 48 hours.", "answer": True,
    "why": "Washing hands just before the print did not shorten that. The study was tiny, and only small amounts were touched."}],
 }}
(ROOT / "data/verification/v65/h36/w1655_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

for cid, e in simple["claims"].items():
    print(cid, "short", len(e["short"].split()), "q", len(e["q"].split()), "rate", len(e["rate"].split()))
for pg, cs in simple["tf"].items():
    for c in cs:
        print(pg, len(c["statement"].split()), len(c["why"].split()))
