#!/usr/bin/env python3
"""Writer 1706 (batch h37): builds data/claims/_incoming/patch_v65_w1706.json, the hofe_2024 patch to cl_benzo_dementia."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
SRC = "PMC full text PMC11218055 (open access), /home/claude/v65-scratch/h37/text/hofe_2024/pmc.txt, all sections and tables"


def a(locator, locate, extracted, role="supports"):
    return {"reference": "hofe_2024", "study_card": "sc_hofe_2024", "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": "AI reader 1706 (v65 writer), from the PDF", "located_on": "2026-12-18", "source_read": SRC}


anchors = [
    a("Methods > Study population, 1st paragraph",
      "we included participants aged 60 years or older who took part in the fourth visit",
      "Rotterdam Study, an ongoing prospective population-based cohort in Rotterdam begun in 1990. Included: people aged 60 or older at the fourth visit of RS-I (2002–2004), the second of RS-II (2004–2005) or the first of RS-III (2006–2008). Of 6258 eligible, 806 with cognitive impairment (MMSE under 26), 8 with missing pharmacy data and 1 who withdrew consent were excluded, leaving 5443. MRI sample: cognitively healthy (MMSE 26 or more) people over 45 scanned in 2005–2015; of 4956 eligible, 4836 had at least one scan passing quality control."),
    a("Methods > Use of benzodiazepines and Z-drugs, 1st paragraph",
      "Information on benzodiazepine use was available through pharmacy dispensing records from 1991 onwards",
      "Benzodiazepine use from pharmacy dispensing records, from 1991 for RS-I and from 1995 for RS-II and RS-III, up to study baseline (2002–2008): any filled prescription of anxiolytics (ATC N05BA) or sedative-hypnotics (N05CD); cumulative defined daily dose up to baseline; still using at baseline or stopped before. Z-drugs (N05CF) extracted the same way."),
    a("Methods > Dementia screening and surveillance, 1st paragraph",
      "reviewed by a consensus panel, led by a consultant neurologist, which applied standard criteria",
      "Screening at each centre visit with the MMSE and the Geriatric Mental Schedule, further examination (informant interview, CAMDEX) of those screening positive, and continuous linkage with general practitioners' and outpatient mental health records; suspected cases reviewed by a consensus panel led by a consultant neurologist applying DSM-III-R criteria. Follow-up to 1 January 2020, complete for 93.9% of potential person-years."),
    a("Methods > Statistical analyses, 1st and 2nd paragraphs",
      "additionally for smoking habits, alcohol use, total fat mass, eGFR, presence of symptoms of anxiety",
      "Ever use compared with never use; secondary analyses by former and current use, by cumulative dose split at the median, and anxiolytics against sedative-hypnotics. Cox models adjusted for age, sex, education and time since the start of pharmacy records (model 1), and also for smoking, alcohol, total fat mass, eGFR, symptoms of anxiety, sleep problems or depression, and diabetes, stroke, atrial fibrillation, heart failure, coronary heart disease, cancer and COPD (model 2). Sensitivity analyses: stratified by anxiety disorder, sleep problems and alcohol use, and benzodiazepine use as a time-varying exposure up to dementia diagnosis; oxazepam compared with diazepam; Z-drugs."),
    a("Results, 1st paragraph; Table 1; Abstract, Results",
      "2701 (49.6%) participants had used benzodiazepines at any time, of whom 1264",
      "2701 (49.6%) had used benzodiazepines at any time before baseline: 1264 (46.7%) exclusively anxiolytics, 533 (19.7%) sedative-hypnotics, 904 (33.5%) both; 368 (7.8%) had used Z-drugs. At baseline 345 (12.8%) participants were presently using. The abstract gives 2697 (49.5%) and 1263 (46.8%). Table 1: 57.4% women, mean age 70.6 (7.6). The 12.8% matches a share of those who had used them, not of all participants (editors' calculation: 345 of 2701 is 12.8%, of 5443 is 6.3%).",
      role="qualifies"),
    a("Results > Incident dementia, 1st paragraph",
      "In fully adjusted models, use of benzodiazepines was not associated with dementia risk",
      "During a mean follow-up of 11.2 years, 726 (13.3%) developed dementia. In fully adjusted models, benzodiazepine use was not associated with dementia risk (hazard ratio 1.06, 95% CI 0.90 to 1.25), irrespective of cumulative dose; estimates were similar for past users and those still using at baseline.",
      role="contradicts"),
    a("Results > Incident dementia, 2nd paragraph; Abstract, Results",
      "The highest risk estimates were observed for high cumulative dose of anxiolytics only",
      "Estimates were somewhat higher for ever use of anxiolytics than of sedative-hypnotics, neither statistically significant (abstract: 1.17, 0.96 to 1.41, against 0.92, 0.70 to 1.21). Anxiolytics, low cumulative dose 1.05 (0.83 to 1.33), high cumulative dose 1.33 (1.04 to 1.71). No dose-response association for sedative-hypnotics or for combined use. Oxazepam (short half-life) 1.01 (0.78 to 1.31), diazepam (long half-life) 1.06 (0.82 to 1.39)."),
    a("Results > Incident dementia, 3rd and 4th paragraphs",
      "Analyses including benzodiazepine use as time-varying exposure up till dementia diagnosis showed higher estimates",
      "Anxiety, poor sleep and depressive symptoms were more common in current users than in past and never users. Among 391 with high anxiety the estimate was 1.47 (0.78 to 2.79), against 1.05 (0.88 to 1.25) with low anxiety. Low alcohol 1.06 (0.88 to 1.28), high alcohol 1.08 (0.73 to 1.59). Use as a time-varying exposure up to diagnosis: 1.22 (1.04 to 1.43). Z-drugs, ever use, 1.24 (0.93 to 1.65), not significant.",
      role="qualifies"),
    a("Discussion, 2nd and 3rd paragraphs",
      "Stratification on indication revealed higher effect estimates among users with existing anxiety disorders",
      "The authors write that the absence of an association contradicts meta-analyses with pooled odds ratios of 1.33 to 1.78, which may have been influenced by reverse causation, confounding by indication and publication bias; they tried to reduce reverse causation by excluding people with cognitive impairment and counting use only up to baseline, and when use was counted up to diagnosis they indeed observed a positive association. Higher estimates in people with anxiety disorders suggest to them that confounding by indication might have influenced the anxiolytic result, though Z-drugs, typically prescribed for sleep, also showed raised estimates at high cumulative dose.",
      role="qualifies"),
    a("Results > Change in neuroimaging markers, 1st and 2nd paragraphs",
      "Use of benzodiazepines was associated with accelerated reduction in hippocampal volume during follow-up",
      "Among 4836 with MRI, any use was not associated with baseline brain volumes, but current use at baseline was associated with lower total brain, hippocampus, amygdala and thalamus volumes. 3099 (64.1%) had at least one follow-up scan. Use was associated with accelerated reduction in hippocampal volume, most in long-term follow-up (standardized change 0–3 years −0.018, −0.060 to 0.024; 3–10 years −0.117, −0.211 to −0.023), with a similar trend in the amygdala; no dose–response relationship, and estimates higher with former than current use; no significant associations with change in total brain, grey matter, white matter or thalamus.",
      role="qualifies"),
    a("Discussion, 4th and 5th paragraphs",
      "the exclusion of individuals with cognitive impairment at baseline reduced reversed causation, but it may",
      "The authors write that their results support current guidelines cautioning against long-term benzodiazepine prescription. Limits they name: excluding people with cognitive impairment may have led to selection bias and underestimation of adverse effects; attrition in dementia follow-up was 6%, but one third had no repeat MRI, which might have attenuated imaging associations; a 1.5 T scanner is less sensitive to subtle change than 3 T; several covariates were self-reported; DSM-III-R criteria may have led to some underdiagnosis of dementia without memory impairment; a predominantly White population.",
      role="qualifies"),
    a("Abstract, Background and Conclusions",
      "Benzodiazepines have well-established acute adverse effects on cognition, but long-term effects",
      "Background: benzodiazepines have well-established acute adverse effects on cognition, while long-term effects on neurodegeneration and dementia risk remain uncertain. Conclusion: in cognitively healthy adults, overall use was not associated with increased dementia risk, but potential class-dependent adverse effects and associations with subclinical markers of neurodegeneration may warrant further investigation.",
      role="qualifies"),
]

ROTT = (
    "In a population cohort in Rotterdam, the Netherlands (the Rotterdam Study; vom Hofe et al., 2024; funding not given in the text read), "
    "5,443 people aged 60 or over who scored 26 or more on a thinking test (the Mini-Mental State Examination) at visits in 2002–2008 (57.4% women, mean age 70.6) "
    "had their pharmacy records read from 1991 or 1995 up to that visit; 2,701 (49.6%) had filled a benzodiazepine at some time (the abstract gives 2,697, 49.5%), and 345 were still "
    "using one at the visit (printed as 12.8%, a share of those who had used them; 6.3% of all participants, editors' calculation). Over a mean of 11.2 years, 726 (13.3%) developed dementia, "
    "diagnosed by a consensus panel led by a neurologist after screening at every visit and linkage with medical records (follow-up 93.9% complete). Adjusted for age, sex, education, smoking, "
    "alcohol, body fat, kidney function, symptoms of anxiety, sleep problems and depression, and several illnesses, any use was not associated with dementia (hazard ratio 1.06, 95% CI 0.90 to 1.25), "
    "whatever the cumulative amount, with similar estimates for past users and those still using. Anti-anxiety benzodiazepines (anxiolytics) gave somewhat higher estimates than sleeping "
    "benzodiazepines (1.17, 0.96 to 1.41, against 0.92, 0.70 to 1.21, neither significant), and the highest cumulative amount of anxiolytics went with more dementia (1.33, 1.04 to 1.71; "
    "1.05, 0.83 to 1.33, at the lower amount); short-acting oxazepam (1.01) and long-acting diazepam (1.06) did not differ. Among 391 people with high anxiety the estimate was 1.47 "
    "(0.78 to 2.79), against 1.05 (0.88 to 1.25) with low anxiety, which the authors say suggests that confounding by the reason for prescribing might have influenced the anxiolytic result. "
    "Counting use up to the date of diagnosis, rather than only up to the first visit, gave 1.22 (1.04 to 1.43), the positive association the authors present as expected when prescriptions "
    "follow early dementia. Z-drugs, related sleeping pills, were not significantly associated with dementia (1.24, 0.93 to 1.65). On brain scans of 4,836 people (3,099 with at least one repeat "
    "scan), current use at the first visit went with smaller total brain, hippocampus, amygdala and thalamus volumes, and any use went with faster shrinking of the hippocampus, a memory area, "
    "over 3 to 10 years (standardized difference −0.117, −0.211 to −0.023) and a similar trend in the amygdala, with no rise with heavier use and larger estimates for former than current "
    "users; these are signs on scans, not illness. The authors conclude that use was not associated with increased dementia risk, note that benzodiazepines have well-established short-term "
    "effects on thinking, and write that their results support guidelines cautioning against long-term prescription. They name as limits that leaving out people with impaired thinking at the "
    "start may have led to underestimating harms, that a third had no repeat scan, that the 1.5-tesla scanner is less sensitive to subtle change, that several covariates were self-reported, "
    "that the diagnostic criteria may have missed some dementia without memory loss, and that the population was mostly White. "
)

PLAIN = (
    "Do Valium-type pills (benzodiazepines, such as diazepam or lorazepam) cause dementia? That has not been shown. In Rotterdam, 5,443 older people with normal scores on a thinking test "
    "were followed for about 11 years: those who had used these pills were diagnosed with dementia about as often as those who never had. Only the people with the largest total of the "
    "anti-anxiety types had a higher rate, about a third higher, and on repeated brain scans a memory area, the hippocampus, shrank somewhat faster in people who had used them, though not "
    "more with heavier use. Earlier studies of older people found somewhat more dementia among people who had used them: in a French study, 32 in 100 people who started them were diagnosed "
    "with dementia over up to 15 years, against 23 in 100 who did not; in Quebec, 50 in 100 people with Alzheimer's disease had filled prescriptions 5 to 10 years before, against 40 in 100 "
    "matched people without it. But people who are prescribed these pills more often have anxiety, depression, poor sleep, diabetes or heart disease, and anxiety, poor sleep and depression "
    "can be early signs of dementia itself. The more of these differences a study takes into account, the smaller the link: across all of Finland's 70,719 people diagnosed with Alzheimer's "
    "disease in 2005–2011, counting only prescriptions bought at least 5 years before, the odds were about 6% higher; in Manitoba, Canada, people who had used them showed no clear difference "
    "from people matched to them on hundreds of recorded details; and in a Seattle study that tested people every 2 years, those who had used the most were diagnosed about as often as those who "
    "had used none. These pills do have well-known short-term effects on thinking; lasting dementia is a separate question. None of these studies gave the pills at random, and none could "
    "measure everything, so a small effect is neither shown nor ruled out."
)

patch = [{
    "claim": "cl_benzo_dementia",
    "expect": {"version": "0.4.2"},
    "set": {"plain": PLAIN},
    "replace": [
        ["statement", "and people in Manitoba, Canada, followed from age 55, 65 or 75 until 2021)",
         "people in Manitoba, Canada, followed from age 55, 65 or 75 until 2021; and people aged 60 or over with normal thinking-test scores in Rotterdam, the Netherlands, followed from 2002–2008 until 2020)"],
        ["statement", "In their main adjusted analyses all five studies read find", "In their main adjusted analyses all six studies read find"],
        ["statement", "All five teams state that anxiety", ROTT + "All six teams state that anxiety"],
        ["statement", "none of the five studies assigned", "none of the six studies assigned"],
        ["population", "followed from age 55, 65 or 75 to March 2021",
         "followed from age 55, 65 or 75 to March 2021; (6) 5,443 people aged 60 or over in the Rotterdam Study, the Netherlands, with a Mini-Mental State Examination score of 26 or more at visits in 2002–2008 (57.4% women, mean age 70.6), followed to 1 January 2020, and 4,836 people over 45 with brain MRI in 2005–2015"],
        ["exposure", "(up to 14, over 14 to 90, over 90), in new starters",
         "(up to 14, over 14 to 90, over 90), in new starters; (6) benzodiazepines filled in pharmacy records from 1991 or 1995 up to the baseline visit (anxiolytics and sedative-hypnotics), any use, cumulative defined daily doses split at the median, and past or current use at baseline"],
        ["comparator", "and in 1-to-1 propensity-score-matched cohorts",
         "and in 1-to-1 propensity-score-matched cohorts; (6) people with no benzodiazepine fill in the pharmacy records up to baseline"],
        ["outcome", "(sensitivity 79%, specificity 99%)",
         "(sensitivity 79%, specificity 99%); (6) dementia by DSM-III-R criteria, decided by a consensus panel led by a neurologist after screening at each visit and record linkage, and brain volumes on repeated 1.5-tesla MRI"],
        ["magnitude", "HDPS-matched, more than 90 doses, adjusted 1.21 (0.89 to 1.64), 1.02 (0.86 to 1.22), 0.94 (0.84 to 1.06).",
         "HDPS-matched, more than 90 doses, adjusted 1.21 (0.89 to 1.64), 1.02 (0.86 to 1.22), 0.94 (0.84 to 1.06). vom Hofe et al. (2024), Rotterdam Study, fully adjusted Cox hazard ratios against never use: any use 1.06 (0.90 to 1.25); anxiolytics 1.17 (0.96 to 1.41) and sedative-hypnotics 0.92 (0.70 to 1.21) (abstract); anxiolytics, low cumulative dose 1.05 (0.83 to 1.33), high 1.33 (1.04 to 1.71); oxazepam 1.01 (0.78 to 1.31), diazepam 1.06 (0.82 to 1.39); high anxiety 1.47 (0.78 to 2.79), low anxiety 1.05 (0.88 to 1.25); low alcohol 1.06 (0.88 to 1.28), high alcohol 1.08 (0.73 to 1.59); use counted up to diagnosis 1.22 (1.04 to 1.43); Z-drugs 1.24 (0.93 to 1.65); dementia in 726/5,443 (13.3%) over a mean 11.2 years; change in standardized hippocampal volume with any use, 0–3 years −0.018 (−0.060 to 0.024), 3–10 years −0.117 (−0.211 to −0.023)."],
        ["grade.domains.risk_of_bias.note", "No further level down: these are the same kinds of problem already counted.",
         "The Rotterdam cohort (card sc_hofe_2024, ROBINS-E, some concerns) left out people with impaired thinking at the start, which its authors say may underestimate harms, and relied on self-reported covariates and DSM-III-R criteria. No further level down: these are the same kinds of problem already counted."],
        ["grade.domains.inconsistency.note", "with no association in matched cohorts.",
         "with no association in matched cohorts. The Rotterdam cohort adds no overall association (1.06, 0.90 to 1.25) with a higher estimate only at the highest amount of anxiolytics (1.33, 1.04 to 1.71)."],
        ["grade.domains.publication_bias.note", "Not assessable from two studies.",
         "Not assessable from six studies of different designs; the Rotterdam authors suggest publication bias may have skewed earlier meta-analyses towards positive associations (vom Hofe et al., 2024)."],
        ["grade.domains.dose_response.note", "and the French cohort measured no amount (Billioti de Gage et al., 2012).",
         "and the French cohort measured no amount (Billioti de Gage et al., 2012). In Rotterdam no gradient was seen overall or on scans; only the highest amount of anxiolytics was raised (vom Hofe et al., 2024)."],
        ["grade.reasoning", "Benzodiazepines are prescribed medicines: the answer reports what the studies found and gives no advice on taking, stopping or reducing them.",
         "Round v65 h37: a Rotterdam cohort with research diagnosis (vom Hofe et al., 2024) found no overall association (1.06, 0.90 to 1.25), a higher estimate only at the highest cumulative amount of anxiolytics (1.33), an association when use was counted up to diagnosis (1.22) that its authors present as expected from reverse causation, and faster hippocampal shrinkage on scans without a dose gradient; it shares the observational design and its limits, so certainty stays very low and status contested. Benzodiazepines are prescribed medicines: the answer reports what the studies found and gives no advice on taking, stopping or reducing them."],
        ["debate.evidence_yes", "(Tapiainen et al., 2018; Friesen et al., 2025).",
         "(Tapiainen et al., 2018; Friesen et al., 2025). In a Rotterdam cohort, the highest cumulative amount of anti-anxiety benzodiazepines went with more dementia (1.33, 1.04 to 1.71), and any use went with faster loss of hippocampal volume on repeated scans over 3 to 10 years, without a dose gradient (vom Hofe et al., 2024)."],
        ["debate.evidence_no", "which the authors read as confounding by diabetes, cardiovascular disease, depression and anxiety (Friesen et al., 2025).",
         "which the authors read as confounding by diabetes, cardiovascular disease, depression and anxiety (Friesen et al., 2025). In a Rotterdam cohort of 5,443 older people with normal thinking-test scores and research diagnosis, any use was not associated with dementia over a mean of 11.2 years (1.06, 0.90 to 1.25), whatever the amount; counting use up to diagnosis produced an association (1.22, 1.04 to 1.43), which the authors present as expected when prescriptions follow early dementia, and the higher estimate among people with high anxiety (1.47, 0.78 to 2.79) suggested to them confounding by the reason for prescribing (vom Hofe et al., 2024)."],
        ["debate.editors_reading", "but it does not show that there is no effect.",
         "but it does not show that there is no effect. A sixth study, a Rotterdam cohort with research diagnosis, found no overall association, a higher estimate only at the highest amount of anti-anxiety types, and faster hippocampal shrinkage on scans without a dose gradient (vom Hofe et al., 2024); it fits the same picture and does not change this reading."],
    ],
    "evidence_add": anchors,
    "bump": "minor",
    "change": "v65 writer 1706 (batch h37): added a Rotterdam population cohort with research diagnosis and repeated brain MRI (vom Hofe et al., 2024): no overall association (1.06), 1.33 at the highest amount of anxiolytics, faster hippocampal shrinkage without a dose gradient; statement, plain, magnitude, PICO, grade notes and debate updated; certainty unchanged (very low), status contested.",
}]

out = ROOT / "data" / "claims" / "_incoming" / "patch_v65_w1706.json"
json.dump(patch, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out)
