# h36 editor's full read, group C, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h36/text/<reference>/pmc.txt`): three from writer 1655 and two
from writer 1656, and, in `data/claims/mdma.json`, the part of cl_mdma_lasting_depression that writer 1656's patch added (Jones & Nock 2022,
`jones_2022c`). For each I checked the statement, population, exposure, plain, magnitude, limits, grade notes and reasoning, the lines (q, short,
but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h36_C.py`, which writes nothing unless every
replacement matches exactly once.

- One new anchor (below), `ai-located` by "AI reader (v65 editor's full read C)". No checked anchor's extracted text, page or locator changed.
- No answer has more than one quotation; none quotes more than 15 words.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. Jang's and Doukhi's amounts stay in the statements as study
  conditions only (Jang's touched amounts are not given there at all; "a larger amount touched").
- Suicide (Jones & Nock): stated plainly as the survey's items, no method, no amount. Medicines (methadone, tramadol, blood thinners, B12,
  immunotherapy): findings only, no advice. Case reports (Doukhi's two, Valladares's one) said as single cases.
- After the fixes every question is at most 12 words and every short answer at most 30 (two were 31 and 32); every answer keeps its cards.
- Checks: `v65_anchorcheck.py` on both claim files: 1 anchor (the new one), 0 to fix (quote exact). Schema (`schema/claim.schema.json`): 0 errors in
  v65_w1655.json, v65_w1656.json and mdma.json. `validate.py`: 92 hard failures, all the known kind (patched answers pointing to this batch's study
  cards still in `_incoming`: kratom 19, inhalants 12, cannabis sleep 12, mdma social 11, compulsory treatment 11, excited delirium 10, mdma
  depression 9, alcohol heart 8), merged at publishing.

## cl_opi_overdose_survivors_brain_hearing (w1655; Todaro 2023, Mokhtarinejad 2021), 0.1.1 → 0.1.2

1. **Statement lead: "Surviving an opioid overdose was linked with differences in the brain and in hearing".** The Tehran patients had an overdose of
   illicit drugs (urine: opioids only 60, stimulants only 19, both 16; Results ¶2), and the 15.8% against 2.3% and the odds ratio compare all of them
   with controls. Fix: "surviving an overdose of illicit drugs, mostly opioids, with hearing loss".
2. **Editors' note on methadone and tramadol (statement; how[1] "so the study cannot single them out"; methadone card's why).** The note said their
   share among people with hearing loss only mirrors their 60% share of the opioid-only group. The paper's own Table 3 does not bear that out: 11 of
   the 13 opioid-only patients with hearing loss had methadone or tramadol (about 85%). What holds is that the paper reports no test comparing them
   with other opioids (its subgroup test is opioids against other drugs; Results > Subgroup Analysis ¶1). Fix: statement "and the paper reports no test
   comparing them with other opioids (editors' note)"; how[1] "These two were also 36 of the 60 in that group, and the paper reports no test of them
   against other opioids"; card why likewise. The card's false verdict ("shows it harms hearing more than other opioids") stands on that.
3. **A harm the paper reports left out.** "The mean of pure tone threshold was statistically higher in the patient group than the control group in
   both ears", and speech reception thresholds and absent otoacoustic emissions were worse too (Results > Comparison ¶2; Table 1). Fix: added to the
   statement and magnitude (new anchor).
4. **The controls' difference in sex left out of the statement** (the grade note names it): 60:35 against 19:25, p = 0.027 (Table 1). Fix: "more often
   men (60 of 95 against 19 of 44)" (new anchor).
5. **prescription-opioids card: "people treated for an overdose of opioids such as methadone or tramadol".** The 21.7% is of those whose urine showed
   only opioids (Abstract; Results ¶2). Fix: "people treated for a drug overdose whose urine showed only opioids, such as methadone or tramadol".

Every figure stands against Todaro's Methods, Results (17, 32, 35, 14; 0.48 ± 0.05 against 0.51 ± 0.06; 0.021; F 4.43; p 0.041, 0.025, 0.082, 0.048;
1401 mm3; 1/17 against 11/32; 5/17 against 3/32) and Mokhtarinejad's Methods, Results and Tables 1 to 3 (106, 11, 95, 44; 85, 89.5%; 42, 44.2%; 60, 19,
16; 18, 18, 8, 16; 15.8%, 2.3%; 8.06, 14.48, 1.54 to 136.44; 21.7%, 5.3%, 6.3%; 10 of 15 both ears; one moderate). The q, short, but, how[0], how[2],
how[3], rate and the other five cards stand.

## cl_can_immunotherapy_interaction (w1655; Piper 2024), 0.1.1 → 0.1.2

1. **Statement "the two ... reports ... could largely not be verified"; short "most numbers could not be verified".** The recheck: "an appreciable subset
   of the statistics ... could not be verified" (Discussion ¶1); "these observational investigations, and especially the prospective, appear to contain
   gross inaccuracies" (Abstract). The 1 of 22 is the prospective report's corrected Table 1; the retrospective report had two misreported p-values and
   an unreported age gap. Fix: "many of the published numbers ... could not be verified ..., especially in the second (prospective) report"; short
   "many numbers could not be verified" (and cut to 30 words).
2. **Plain: "A warning that cannabis stops cancer immunotherapy from working rests mainly on two Israeli studies".** The studies reported a lower
   response rate (odds ratio 3.1) and shorter survival (Introduction ¶3); the paper does not say the warning rests mainly on them, only that they were
   widely cited, including by guidelines. Fix: "makes cancer immunotherapy work less well draws on two Israeli studies".
3. **Plain: "That means cannabis may have been a sign of sicker patients".** The authors' suggestion: "cannabis may simply be a proxy for a high-burden
   symptomatic disease" (Discussion ¶4). Fix: "The recheck's authors suggest cannabis use may have been a sign of sicker patients ...".
4. **A limit the authors name left out:** some analyses classed as unverified "may in fact have been misreported instead" through floor rounding
   (Discussion ¶9; anchor 10). Fix: added to the statement's limits.
5. **how[2] "4 could not be reproduced at all".** The paper: not "with the chi-square or Fisher's exact test ... nor with chi-square with Yates correction"
   (Results 3.3 ¶1). Fix: "with any of three tests".

Every figure stands against the Abstract, Introduction ¶3–4, Results 3.1–3.3 and Discussion ¶3–6, ¶9 (140, 102, 89, 51, 68, 34; 3.1; 6.4 and 28.5; 202,
124, 78; 5.7 years, p = 0.0021; 56.9% against 40.4%, p = 0.0609; 76.4% against 54.4%, 0.05178, 0.0307; 19% against 67%, 0.89, < 0.0001; 22, 1, 4.5%, 17, 4;
13/34 at 22.0% for 38.2%; 102 against 99). The q, but, how[0], how[1], how[3], rate and both cards stand.

## cl_coc_fingerprint_contact (w1655; Jang 2020), 0.1.1 → 0.1.2

1. **Magnitude: "After touching street cocaine: ... cocaine detected up to 48 hours after contact".** The 48-hour persistence comes from the cocaine
   hydrochloride powder (99% purity) experiments (Results > Persistence ¶1–2); the street cocaine prints were taken at once. Fix: placed with the pure
   powder.
2. **Short answer 32 words.** Fix: "Not from unwashed hands: in a UK lab study, three people who only touched cocaine had its breakdown product, often
   taken as a sign of use, in their fingerprints." (29)
3. **Card "Finding cocaine's breakdown product ... proves the person took cocaine" (false): why omits where the breakdown product came from.** The
   seized cocaine itself held "traces of benzoylecgonine" (Methods > Sample collection ¶2); a reader could take it as made in the body. Fix: "people
   who only touched street cocaine, which itself held traces of the breakdown product, had it in prints from unwashed hands".

Every figure stands against the Abstract, Results, Discussion ¶1–4 and Methods > Sample collection (41%; 3 donors; 28; 7 and 2; 3 to 48 hours; 12
days, 2 participants; 26 patients, 21 after washing; patients 8 and 25; 2 of 19, 89.5%; 95%, 90%, 100%, n = 86). The q, but, how-points, rate and
the other card stand.

## cl_n2o_blood_clots (w1656; Doukhi 2025, Valladares 2025), 0.1.1 → 0.1.2

1. **Harms the review reports left out of the plain (and nerve damage out of the statement).** Parenchymal damage in half, seizures in four, and "a few
   cases reported the association with previous or concomitant N₂O-induced myeloneuropathy" (Results > Literature Review ¶2; anchor 6); Case 1 had
   passing tingling in the arms while using (Case 1 ¶3; anchor 3). Fix: statement adds the myeloneuropathy and the tingling; plain adds "Half of those
   12 had damage to the brain tissue, four had seizures, and a few also had nerve damage from the gas."
2. **Plain: "mostly people around 21".** The paper: "mainly young adults, with a median age of 21 years (ranging from 16 to early 30 years of age)"
   (¶1). Fix: "mostly young adults aged 16 to about 30".
3. **Short: "12 mostly young people who used it regularly".** "Most patients reported chronic N₂O use" (¶1); Table 1 gives no habit for one. Fix: "12
   mostly young people, most using it regularly".
4. **Statement: "an academic centre's records in which 5% of people who used nitrous oxide had a clotting event".** The cited study analysed "medical
   records of N2O users at a large academic medical center" and "the prevalence ... was estimated to be 5%" (Introduction ¶2): a share of people in one
   centre's records, an estimate. Fix: "a study of one large academic medical centre's records of people who used nitrous oxide, in which the share with
   a clotting event was estimated at 5%".
5. **Statement: "such as bleeding or strokes".** The paper: "hemorrhagic infarctions or ischemic lesions". Fix: "bleeding or areas of tissue starved
   of blood".

Every figure stands against Doukhi's cases, Literature Review and Table 1 (26, 21; 97.1, 34.3, under 15; 12 days; February and August 2022; 76.7; 10,
12; median 21, 16 to early 30s; 9 of 12, median 65, 26 to 134, five with normal B12; 7 of 12; half; four; 9 months; 5%) and Valladares's case (31; one
year; four days; 134, 5–15; 142, 200–900; two days). The q, but, how-points, rate and both cards stand.

## cl_meth_heart_failure_recovery (w1656; Bhatia 2021), 0.1.1 → 0.1.2

1. **Statement: "emergency visits and hospital admissions stayed more common in those who stopped than in the controls".** The paper: "ED visits,
   hospital admissions and HF admissions remained more common among the methamphetamine cessation group when compared with controls" (Discussion ¶1).
   Fix: heart failure admissions added.
2. **Statement (preserved ejection fraction): "no difference in hospital visits in the main analysis".** "There were no significant differences in ED
   visits per year, hospital admissions per year or HF admissions per year ... in unadjusted analyses" (Results > HFpEF ¶4). Fix: "no significant
   difference in emergency visits or admissions".
3. **Statement: "three (37.5%) of those who stopped had a positive test in the second year".** 37.5% is not 3 of 14; the paper gives it beside "urine
   toxicology results at 24 months were available for 19 of them" (Results > HFrEF ¶3). Fix: "(given as 37.5%, so a share of those with later results;
   urine results at 24 months were available for 19 of the 28)".
4. **"Limits named by the authors" listed "who stopped was not random" (the authors do not say it) and left out two they do name:** "a high rate of
   recurrent methamphetamine use, which likely biased our results towards the null" and "Many methamphetamine users were likely enrolled during ED
   visits or hospitalisation" (Discussion ¶4; anchor 11). Fix: both added; "Who stopped was also not decided at random (editors' note)".
5. **how[0] "pumping strength rose about 11 points in those who stopped".** A mean (10.6 ± 13.1). Fix: "about 11 points on average".

Every figure stands against the Abstract, Methods, Results and Discussion (2005–2016; 28, 23; 51 against 60; 82.1%; 30.2% against 36.0%; 14 and 14;
+10.6 ± 13.1, p = 0.009; 10.8 ± 12.6; 78.6%, 73.9%, 14.3% (2), p < 0.01, with "n=18" as printed; medians 0.0 and 2.0, p = 0.039; 28, 13 and 15, 32;
26.7%, 7.7%, 12.5%, p = 0.316; one death each). The q, short, but, other how-points, rate and both cards stand.

## cl_mdma_lasting_depression (data/claims/mdma.json; the Jones & Nock 2022 addition only), 0.3.2 → 0.3.3

1. **Plain lead: "Does ecstasy leave people depressed or suicidal? Not in the largest study read here."** A no-harm verdict from one survey of lifetime
   use against past-month distress and past-year suicidal thinking; the authors: "we cannot assume causality" (Limitations ¶2). Fix: "In the largest
   study read here, people who had used it were not more likely to report serious distress or suicidal thoughts."
2. **Question "Does MDMA cause 'Suicide Tuesday' or lasting depression?" answered beside the point.** "Suicide Tuesday" is the low in the days after
   use; none of the three studies measured it (the survey asks lifetime use against the past month or year; Cambridge at least 3 weeks after last use).
   Fix: q "Does ecstasy cause lasting depression or suicidal thoughts?" (the myth list keeps its own wording).

Every figure of the addition stands against Jones & Nock's Method, Results and Table 3 (2008–2019; 484,732; 13 of 24; 0.89 (0.82, 0.96), 0.85 (0.78,
0.93), 0.82 (0.70, 0.96); psilocybin 0.80 (0.75, 0.87), 0.90 (0.82, 0.98); Hispanic 0.81 (0.65, 0.99), 0.61; Asian 0.34; Black 1.12 (0.91, 1.38); no MDMA
interval excluding 1 in Black, Indigenous, Asian or Multiracial adults); funding (Source Research Foundation) as the text gives it. The statement, short,
but, how-points, rate and the four cards stand.

## New anchor

- cl_opi_overdose_survivors_brain_hearing, mokhtarinejad_2021, "Results > Comparison Between Patients and Control Group, 1st and 2nd paragraphs;
  Table 1": patients more often men (60:35 against 19:25, p = 0.027); mean pure tone threshold higher in both ears (14.3 against 10.6, 14.1 against
  10.5), speech reception threshold too (13.6 against 11.4, 13.2 against 11.4); otoacoustic emissions absent in 69 (72.6%) patients on each side
  against 9 (33.3%) and 10 (37.0%) controls as printed. Role supports.

## Counts

25 problems in 6 answers: cl_opi_overdose_survivors_brain_hearing 5, cl_can_immunotherapy_interaction 5, cl_coc_fingerprint_contact 3,
cl_n2o_blood_clots 5, cl_meth_heart_failure_recovery 5, cl_mdma_lasting_depression 2. Fields changed: 4 statements, 3 plains, 2 magnitudes, 1 q,
3 shorts, 3 how-points, 3 cards. 1 new anchor. Most serious: the editors' note on methadone and tramadol, which the paper's own Table 3 contradicts;
and harms the papers report left out (worse hearing thresholds in both ears; brain tissue damage, seizures and nerve damage in the nitrous oxide
cases).
