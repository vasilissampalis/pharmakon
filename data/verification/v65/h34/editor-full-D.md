# h34 editor's full read, group D, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h34/text/<reference>/pmc.txt`): three from writer 1557 and three
from writer 1558. For each I checked the statement, population, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how,
rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h34_D.py`, which writes nothing unless every replacement matches
exactly once.

- Three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read D)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words or more than once (kratom: 'improved kidney function'; none elsewhere in a statement).
- No amount, dose, timing or how-to-take appears in any question, line or card. Methylphenidate's and Keygan's amounts stay in the statements only, as study
  conditions; Keygan's "smaller first dose" outcome appears in lines and cards only as few people saying they would take the pills as usual or more.
- Buprenorphine and methylphenidate: findings only, no advice to start, stop or change a medicine. Kratom's lower albumin is stated plainly in the short
  answer, plain, a how-point and a card.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_bup_pharmacy_pickup (w1557; DiPaula & Cooke 2023; Syros et al. 2022), 0.1.2 → 0.1.3

1. **Statement, plain and but: the visited pharmacies "had not confirmed by phone".** The paper: "Visits were made to pharmacies that stated they did not
   have Suboxone available for pick-up" (Results > In-person visits ¶1). Fix: "had said by phone they did not have it" (statement, plain, but).
2. **Plain: staff named "order limits".** Order limits are from the introduction; the staff visited named "delays when ordering" and "tablets are in short
   supply" (same paragraph). Fix: "ordering delays and short supply".
3. **Plain: "the rest said they did not have it, would not say, or kept it for existing patients".** The 727 include 30 limited to existing patients or
   specific providers, and 10 unreachable (Results > Primary outcome ¶1). Fix: "...or certain prescribers, and 10 could not be reached". (minor)
4. **Statement: Florida hospital restrictions "most often to doctors of certain specialties".** The paper: "restriction to providers of certain specialties"
   (Syros, Results ¶3). Fix: "prescribers". (minor)

Every figure stands (1,053, 1,043, 326, 31%, 560, 127, 30, 10; OR 3.51, 0.51, 0.78 with intervals; 18, 11, 10, four; 378, 200, 76, 124, 68, 55%, 2 days,
IQR 1.25–3; 27, 43, 47%, p = 0.04; 41, 25%, p = 0.06; 48, 25, 22, 55%; 96 of 178). The short answer, how-points, rate and both cards stand.

## cl_kra_liver_long_term (w1557; La-up, Saengow & Aramrattana 2026), 0.1.2 → 0.1.3

1. **Statement and plain: the authors "put down" lower creatinine to lower body mass / weight.** The paper: "we propose that the observed lower serum creatinine
   is likely attributable to differences in body composition", inferring muscle from BMI (Discussion ¶4–5). Fix: "suggest it is likely due to lower body
   mass, from which they infer lower muscle mass without having measured it"; plain "think is likely due to lower body weight rather than better kidneys".
2. **Kratom card 1: liver enzyme tests "were similar to neighbours' tests" of people who used kratom "for years".** A non-significant adjusted difference
   (Table 3), and the comparison was all 285, 50 of them under 5 years. Fix: "did not clearly differ from neighbours' tests" ("for years" dropped).
3. **Kratom card 1 why: albumin "lower with 5+ years of use"** without its comparison. Fix: "than with under 5" (Table 4). (minor)

Every figure stands against Tables 1 to 7 and the Results (285, 296; 55.8, 55.7; 78.6, 29.7; 23.1, 25.2; 54.0, 13.2; 26.0, 7.8; 15.4, 3.7; 3.9, 1.0; adjusted
AST, ALT, ALP, bilirubin, albumin 3.71 vs 3.76, p = 0.055; creatinine 0.89 vs 0.99; eGFR 95.42 vs 91.55; Table 4 albumin 3.61 vs 3.82, total protein, bilirubin,
AST, ALT; Table 7 albumin 3.34 vs 3.48, reference 3.4–5.0). The lower albumin with longer use, more leaves and in women is stated plainly. The short answer,
but, how-points, rate and the kidney card stand.

## cl_amph_mph_adhd_relapse (w1557; Konstenius et al. 2014), 0.2.2 → 0.2.3

1. **Plain and how[3]: a harm the paper reports left out of the lines.** The methylphenidate group's pulse rose from 71.9 to 91.7 (p = 0.090; "heart rate from
   baseline showed a trend to increase", Results ¶11, Table 2); only the statement carried it. Fix: plain "and pulse tended to rise in the methylphenidate group,
   though not significantly"; how[3] "and pulse tended to rise (not significantly)".
2. **Statement: the authors' own cautions left out.** "Some individuals are sensitive to the cardiovascular effects of MPH" (Discussion ¶8) and "abuse and
   diversion of medication should always be a concern in SUD treatment" (Discussion ¶6). Fix: one sentence in the statement, worded as the authors' view, no
   advice; two new anchors.
3. **Statement: the abstract's retention figure differs from the Results.** The abstract gives "better retention to treatment (P = 0.032)", the Results P = 0.001
   (Results ¶6). Fix: noted beside the Figure 2 note; new anchor. (minor)

Every figure stands against Tables 1 to 3 and Results ¶1–12 (54, 27 per arm; 41 and 42; 89 and 93%; 20.6 and 18.3; 23 vs 16%, P = 0.047; 23 vs 14%, P = 0.019;
44 vs 29%, P = 0.032; 0.9, 0.6, P = 0.052; 51 vs 18 days; 29 vs 15 days; 17 of 26 vs 7 of 26; week 3, P = 0.047; 7/0, 6/2, 6/1, 6/2, 5/1; two and two dose
reductions; 71.9 to 91.7, P = 0.090; 29% vs 7.4%; 48%; 63% and 59% at the trial's maximum). The short answer, but, how[0]–[2], rate and all four cards stand.

## cl_meth_self_report_accuracy (w1558; Carter et al. 2023), 0.2.0 → 0.2.1

1. **Short answer: "said they had used in 96 of 100 weeks a saliva test found meth"** read as a broken sentence. Fix: "in 96 of 100 weeks when a saliva test
   found meth" ("treatment" dropped from "treatment trial" to keep 30 words). (minor)

Every figure stands against Tables 1 to 3 and the Results (139; 59%, 38, 23 days; 1,134 of 1,668; 894, 862, 32; 240, 87, 153; 949, 185; 96.4, 63.7/63.8, 90.8,
82.7, 76.8 and 82.7 adjusted; 79%; 99.7, 94.7, 81.6, 48.2; 24–72 hours). The authors' limits (weekly testing, shielding from consequences, not generalizable to
criminal justice settings) stand in the plain, but, a how-point and a card. The plain, how-points, rate and all four cards stand.

## cl_mdma_drug_alert_intentions (w1558; Keygan et al. 2025), 0.2.0 → 0.2.1

1. **Plain: "MDMA can cause serious harm, such as overheating, and sometimes death"** dropped the first half of the introduction's sentence: "While most people
   who use MDMA do not experience serious adverse effects, MDMA toxicity can result in..." (Introduction ¶1; anchor 12). Fix: "Most people who use MDMA have no
   serious problems, but MDMA poisoning can cause serious harm, such as overheating, and sometimes death."

Every figure stands against Tables 1 to 3, the abstract and the Data analysis (625; 441 and 184; 18 versions; 58.6%, 22, 67.5%; 45.4 vs 20.7%; 46.7 vs 69.0%;
RRR 3.28, 1.26, 2.62 with intervals; 54, 333, 238; 406; 2,146, 1,664, 685, 80, 241). No amount in any line or card; "smaller first dose" only as few saying
they would take the pills as usual or more. The short answer, but, how-points, rate and both cards stand.

## cl_gen_police_seizure_no_arrest (w1558; Hayashi et al. 2023), 0.2.0 → 0.2.1

1. **Statement, plain and general card 2: the 2006 policy stated as current** ("has since 2006 had a policy that limits", "Vancouver police have a policy").
   The paper (2023) can speak only for its time, and notes British Columbia's change from January 2023 (Discussion ¶6). Fix: "adopted in 2006 a policy that
   limited" / "a police policy adopted in 2006 limited" / "Vancouver police adopted a policy in 2006 of limiting".
2. **Short answer led with "Not shown: the study did not measure street supply"** before its finding. Fix: "In Vancouver (2009–2012), 68 in 100 people whose
   drugs police took without arrest said they got more straight away. The study did not measure street supply." (minor)

Every figure stands against Tables 1 to 3 and the Results (995, 1,696; 63, 6.3%; 68, 55, 80.9%; 42: 23, 11, 8; 41, 59.1%, 38.9%; 30.2 vs 18.3%; 71.4 vs 48.8%;
79.4 vs 56.9%; AOR 1.98, 4.93, 2.15, 1.98, 0.97 with intervals; 1,894, 214, 149; 67.8, 20.8, 5.4, 2.7, 2.7%; 7% to 3%, 4–5%, 5.6%; 0.85, 0.93; 36 and 35).
The but, how-points, rate and general card 1 stand.

## New anchors

- konstenius_2014, Discussion, 8th paragraph: long-term safety data lacking; some individuals sensitive to methylphenidate's cardiovascular effects (qualifies).
- konstenius_2014, Discussion, 6th paragraph: the long-acting form harder to inject or snort, but misuse and diversion always a concern (qualifies).
- konstenius_2014, Abstract, Findings: retention P = 0.032 in the abstract against P = 0.001 in the Results (qualifies).

## Counts

| Answer | Problems | Most serious |
|---|---|---|
| cl_bup_pharmacy_pickup | 4 (2 minor) | the visited pharmacies were ones that said they did not have it, not only ones that did not confirm |
| cl_kra_liver_long_term | 3 (1 minor) | the authors' "likely" dropped from their reading of the kidney markers |
| cl_amph_mph_adhd_relapse | 3 (1 minor) | the pulse trend, a harm the paper reports, left out of the lines |
| cl_meth_self_report_accuracy | 1 (minor) | the short answer's broken wording |
| cl_mdma_drug_alert_intentions | 1 | the plain's harm sentence without "most people have no serious adverse effects" |
| cl_gen_police_seizure_no_arrest | 2 (1 minor) | the 2006 police policy stated as current |

14 problems in 6 answers (6 minor). Three new anchors; no checked anchor changed. No certainty, status, direction or figure changed.

Changed lines: 2 short answers (meth wording; police order), 1 but line (buprenorphine), 1 how-point (methylphenidate how[3]). Changed cards: 2 (kratom 1;
police general 2).

Most serious: the methylphenidate lines, which answered "does a stimulant medicine make amphetamine dependence worse" without the pulse trend the paper reports;
then the buprenorphine visits, whose force depends on the pharmacies having said by phone that they did not have the medicine.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1557.json and v65_w1558.json with `--text /home/claude/v65-scratch/h34/text`: 3 new anchors, 0 to fix; with `--all`: 71 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 15 hard failures, all the known one (cl_ghb_alcohol_medicine points to sc_guiraud_2022, a card in _incoming merged at
  publishing). None comes from this read.
