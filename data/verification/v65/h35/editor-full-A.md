# h35 editor's full read, group A, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h35/text/<reference>/pmc.txt`): three from writer 1602 and two
from writer 1603. For each I checked the statement, population, exposure, plain, magnitude, limits, grade notes and reasoning, the lines (q, short,
but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h35_A.py`, which writes nothing unless every
replacement matches exactly once.

- Five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's extracted text, page or locator changed.
- No answer has more than one quotation; none quotes more than 15 words.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. Bot's and Doss's amounts stay out of every field but the
  study conditions; the ketamine statement's "9 days" and "5 months" are when symptoms began in cited case reports, in the statement only.
- Medicines (benzodiazepines and zolpidem, ketamine treatment): findings only, no advice to start, stop or change one; the authors' own advice
  (Bot: continue lorazepam; Zhang: screen every patient) stays out. Deaths (Friedman, Weaver): facts as the papers give them.
- After the fixes every question is at most 12 words and every short answer at most 30; every answer keeps its cards (none removed).

## cl_benzo_catatonia_awakening (w1602; Bot 2026, Zhang 2021), 0.1.2 → 0.1.3

1. **Statement: "In the 20 (sub)studies and single cases ..., the BFCRS fell by 11.50 points".** The pooled model covered only "studies with three or
   more cases, with a known SD" (Results > Meta-Analysis ¶2; anchor 4). Fix: "Of the 20 ..., the groups of three or more people with a known spread were pooled".
2. **A limit the authors name on the "very large" effect left out.** "The large within group effect sizes ... may partly be ascribed to the homogeneity
   of patient groups within the studies leading to small SD's" (Discussion > Lorazepam Is Effective ¶1). Fix: added beside d = −3.15 (new anchor).
3. **"US" for the brain-injury programme (statement, plain, population, how[2], card).** The paper names no country. Fix: "one rehabilitation programme / unit".
4. **"Hospital" for the catatonia studies (statement lead and closing, plain, exposure, short, card).** Bot never gives the setting; Zhang's programme is
   inpatient rehabilitation. Fix: "patients treated by doctors"; "Both papers report treatment given by doctors (the brain-injury trials in an inpatient
   rehabilitation programme); neither studied these medicines taken outside medical care"; short and card "In small studies of people treated for catatonia".
5. **Plain: "most did not respond, and some just became drowsy or fell asleep".** The paper gives no count of negative trials; non-responders "had
   equivocal or negative (i.e., went to sleep) responses" (Abstract). Fix: "the rest showed no change, or became drowsy or fell asleep".

Every figure stands against Bot's Results, Discussion and Tables 1 and 2 (53; 1983 to 2023; 19, 9, 24, 1; 3.5, 3 to 232; 16 studies, 9, 4, 2, 1; 77% and 53%,
unweighted; 20 (sub)studies, 1 to 37; −11.50, −14.11 to −8.89; d ≈ 3 and −3.15; I² 86.85%; Ungvari 1999, 18, 6 weeks each; 23%–45%) and Zhang's Results
(146: 11, 87, 48; 0/3, 0/4; 135, 95, 68 and 27, 40; 11/95 11.6%, 5/79 6.3%, 6/43 14.0%; 5/49 10.2%, 2/29 6.9%; 4/14 28.6%, 0/30, p = 0.007; 9/11; 4 of 11).
The q, but, how[0], how[1], how[3] and rate stand.

## cl_fent_deaths_fall_2024 (w1602; Friedman 2026), 0.1.2 → 0.1.3

1. **The reason the authors put first left out of the statement, plain and how-points.** "Simulation models have suggested that decreases in the at-risk
   population may be the single most important driver", reflecting awareness of fentanyl's risks and "extensive premature mortality not replaced by new
   individuals" (DISCUSSION ¶4; anchor 6 cites ¶4 to ¶7 but did not carry it). Fix: added to the statement's list of reasons from other research, the
   plain and how[3] (new anchor).
2. **Statement and two cards' why: deaths "had been falling since 2017 and 2016" (and fentanyl without stimulants "since 2022").** The paper: death
   rates "began to fall in 2017 and 2016" and "began to fall in 2022" (RESULTS ¶1). Fix: "began to fall in".
3. **heroin card "In 2024, US overdose deaths from heroin without fentanyl were still in decline" (true).** The authors' "appear to be in decline"
   (Abstract, Conclusions) dropped; no 2024 figure for heroin is given. Fix: "In US death records, the overdose death rate from heroin without fentanyl
   began to fall in 2016, years before the overall fall." (why keeps "appear to be declining").
4. **Plain: "Deaths from fentanyl taken together with stimulants".** Death records show both were involved, not that they were taken together
   ("deaths involving fentanyl together with stimulants", Abstract). Fix: "Deaths involving both fentanyl and stimulants".

Every figure stands against the Abstract and RESULTS ¶1–5 (1999–2024; 23.7, 24.4%; 31 193 to 19 673; 41 583 to 28 062; 18 142 to 18 907, 17.3% to 23.8%;
8.3% to 12.6%; 14.94, 35.99, 29.3%, 1.51; 50.8, 2.15, 12.78, 20.1%; 24.8, 1.04, 23.9%; 3.13, 3.24, 1.66; about 80 000). The q, short, but, how[0]–[2],
rate and the other eight cards stand.

## cl_can_worker_fatal_asthma (w1602; Weaver 2023), 0.1.1 → 0.1.2

1. **Statement, plain and card: "consistent with occupational asthma, likely triggered by cannabis allergy".** The report: "consistent with a diagnosis
   of occupational asthma" (Discussion ¶1) and "consistent with fatal asthma triggered by cannabis allergy", not tested (Limitations ¶1); "likely" is
   not its word. Fix: "consistent with occupational asthma, and with fatal asthma triggered by cannabis allergy".
2. **"Legal" cannabis industry (statement, card).** The report says "cannabis industry", "cannabis production"; not "legal". Fix: "cannabis industry";
   card "A cannabis production worker".
3. **Statement: the 2016 evaluation "had ruled out asthma".** It was spirometry "without a methacholine challenge (a bronchoprovocation test used to
   help diagnose asthma)" (Public Health Investigation ¶1). Fix: added (new anchor).
4. **Harms and risk factors the report names left out.** "Fatal asthma can occur even with disease that is considered mild"; her further risk factors:
   the emergency visit, oral glucocorticoids, more breathlessness and inhaler use without inhaled glucocorticoids, continued exposure, no provider with
   occupational-allergy expertise (Discussion ¶4). Fix: added to the statement (new anchor).
5. **Statement: "it shows that handling cannabis at work can cause occupational asthma"; plain "shows the risk is real".** One untested case; the
   authors conclude "work in cannabis production is a risk for occupational allergies" (Implications ¶1). Fix: "it supports the authors' conclusion
   that work in cannabis production is a risk for occupational allergies, not how often they happen"; plain "it points to a real risk".

Every figure stands against the Case Report, Public Health Investigation and Discussion (27; 20 May 2021; 3–4 months; 1 October; 9 November; 4 and 7
January 2022; 0.012 and 5 mg/m3; 27 and ≤90 EU/m3; one former and nine current, four; 7 cases; 13 of 31). The q, short, but, how-points, rate and the
other card stand.

## cl_ket_treatment_bladder (w1603; Kerr-Gaffney 2025), 0.1.1 → 0.1.2

1. **Statement and plain lead: the damage "has not shown up".** The authors: "Based on the limited data available, ketamine treatment does not appear
   to be associated with elevated risk" (Abstract); 14 people in one trial had repeated cystitis-range scores. Fix: "has not clearly shown up", with the
   authors' hedged conclusion.
2. **"Heavy use of street ketamine" (statement twice, plain).** The paper: "chronic recreational use" (Introduction ¶4); symptoms also in a small share
   of less frequent users (¶5). Fix: "long-term recreational use".
3. **Statement: after the esketamine trials, "the authors say a link between more ketamine and more such symptoms cannot be ruled out".** The paper ties
   the dose link to "the flexible-dose arm" and says "these differences were not significant" (Discussion ¶2). Fix: both stated as the authors place
   them; how[1] adds "a difference the authors call not significant".
4. **Harms the paper reports left out.** Wajs: "four patients had six serious TEAEs, none were deemed related"; Zaki: 1.3% kidney stones, 1.0% blood in
   the urine, 1.0% incontinence (Esketamine ¶1; anchor 5). Fix: added to the statement.
5. **Statement "too short for damage to appear"; plain "too short for damage to show".** The paper: "urological symptoms are unlikely to develop over
   this timeframe" in people starting treatment (Discussion ¶3). Fix: as the paper says it.
6. **Statement and plain: "many people now take ketamine at home".** The paper: many patients, especially in the US, receive it outside trial protocols;
   ketamine "is increasingly available for at-home use through telemedicine" (Discussion ¶4). Fix: worded so.
7. **A harm the paper cites left out.** "Severe urological symptoms have also been documented in patients prescribed ketamine for pain" (Introduction ¶5;
   anchor 12), in case reports after 9 days and 5 months, at higher doses than for depression (Discussion ¶3). Fix: added to the statement (second-hand)
   and the plain (new anchor for the case reports).
8. **Short, plain and card: "in most trials" / a card on all randomised trials.** The paper: "In most randomised trials" of this review (Discussion ¶2).
   Fix: "in most randomised trials"; card "A review found that in most randomised trials ...".
9. **Rate: "rated as well run".** The rating is risk of bias. Fix: "rated as unlikely to be biased", as in how[3].

Every figure stands against the Abstract, Results, Table 1 and Discussion (4 April 2024; 27; 24, 20, 2, 1; 15, 7, 5; 32.0 to 70.6; 0%–24.5%; 11, 7, 3;
4 (12.5%), 6 (17.1%), 13 (24.5%), 9 (17.0%); 6 (5.2%), 2 (1.7%), 1 (0.9%); 6 (8.3%), 1 (1.5%); 802, 136 (17.0%), 14 (1.7%), >18; 1148, 13.3%, 2.7%;
up to 47 doses; median 4 weeks; five, 0%–17%; 11; two; 15%; 1, 10, 4; 10 (83.3%), 2). The q, but, how[0], how[2], how[3] and the other card stand.

## cl_aya_memory (w1603; Doss 2025), 0.1.1 → 0.1.2

1. **Statement: "people's sense of how good their memory was did not change".** Metamemory is "the capacity to understand one's own memory"
   (Introduction ¶6), measured as how well confidence tracks accuracy (Data analysis ¶4). Fix: "how well people judged their own memory (metamemory)".
2. **Short: "24 church members with hundreds of ayahuasca ceremonies ... without more false memories".** Ceremonies ranged from 50 to 2700, more than 500
   on average (Participants ¶1; Abstract); false alarms did not differ significantly (Table 2). Fix: "24 church members, with over 500 ayahuasca
   ceremonies on average, ... without significantly more false memories." (30 words.)

Every figure stands against the Abstract, Methods, Table 2 and the Discussion (24, 14 men; >500; 14.2 years; 20 of 24; 24 h; ≈160 min; three scenes,
40 s; 72 trials; 0.66/0.72 p 0.023 d 0.50; 0.60/0.67 p 0.031 d 0.47; 0.44/0.54 p 0.003 d 0.68; 0.42/0.53 d 0.80; 0.39/0.33 p 0.272; 0.27/0.27; 0.06/0.05
p 0.780; 0.12/0.07 p 0.344; 0.29/0.49, 0.08 to 0.34; 1.27/1.20; p 0.081). The q, plain, but, how-points, rate and both cards stand.

## New anchors (5)

| Answer | Reference | Locator | Locate words |
|---|---|---|---|
| cl_benzo_catatonia_awakening | bot_2026 | Discussion > Lorazepam Is Effective in Treating Catatonia, 1st paragraph | may partly be ascribed to the homogeneity of patient groups within the studies |
| cl_fent_deaths_fall_2024 | friedman_2026 | DISCUSSION, 4th paragraph | decreases in the at-risk population may be the single most important driver |
| cl_can_worker_fatal_asthma | weaver_2023 | Public Health Investigation, 1st paragraph | without a methacholine challenge (a bronchoprovocation test used to help diagnose asthma) |
| cl_can_worker_fatal_asthma | weaver_2023 | Discussion, 4th paragraph | Fatal asthma can occur even with disease that is considered mild |
| cl_ket_treatment_bladder | kerrgaffney_2025 | Discussion, 3rd paragraph | have reported symptoms developing after as little as 9 days |

## Counts and checks

- Problems: 25 in five answers (Bot/Zhang 5, Friedman 4, Weaver 5, Kerr-Gaffney 9, Doss 2); cards changed 7 (benzodiazepines 2, heroin 2,
  prescription-opioids 1, cannabis 1, ketamine 1), none replaced or removed.
- Most serious: the ketamine answer left out harms the paper reports (serious events in the long trial, kidney stones, blood in the urine, severe
  symptoms in patients given ketamine for pain) and led with an unhedged "has not shown up"; the fentanyl answer left out the reason the authors put
  first for the fall (fewer people at risk, partly through many early deaths); the asthma answer firmed "consistent with" into "likely" and "can cause".
- `v65_anchorcheck.py` on both files with `--text /home/claude/v65-scratch/h35/text`: 0 to fix. Schema (`schema/claim.schema.json`): 0 errors on all five answers.
  `validate.py`: 33 hard failures, all from the three patched answers (cl_psi_smoking → sc_johnson_2026, cl_can_fentanyl_laced → sc_andersano_2026,
  cl_n2o_nerve_damage → sc_dawudi_2024, cards in _incoming merged at publishing; and cl_n2o_nerve_damage "ai-anchored but not every anchor is ai-checked",
  from that patch's new anchors). None comes from these five answers.
