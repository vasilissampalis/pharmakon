# h34 editor's full read, group A, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h34/text/<reference>/pmc.txt`): three from writer 1551 and three
from writer 1552. For each I checked the statement, population, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how,
rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h34_A.py`, which writes nothing unless every replacement matches
exactly once.

- Five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words or holds more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card (the semaglutide short answer lost the study length, "9-week").
  Semaglutide: findings only, harms stated (weight loss risk, side effects), no advice to start or stop. Teen deaths (children's rules): no route,
  amount or how-to in any line or card; the routes of use and the self-harm share stay out of the answer.
- Heroin and ageing stays "not settled" (age mismatch; the Results and the Discussion contradict each other on it, both named).
- After the fixes, every question is at most 12 words and every short answer at most 30; every page holds two cards per answer.

## cl_alc_semaglutide_drinking (w1551; Hendershot 2025, Qeadan 2025), 0.1.2 → 0.1.3

1. **Statement and grade reasoning: semaglutide may reduce drinking "but not how often they drink".** The paper: "There was no evidence that semaglutide
   altered number of drinking vs abstinent days" (Results > Weekly Outcomes ¶1). Fix: "with no sign of a change in how often they drink".
2. **Statement, plain and a grade note: only 25 had laboratory results "because the others chose not to drink in it".** The paper gives refusals as one
   reason for missing data (Statistical Analyses ¶2), and only 42 of 48 completed visits through week 9 (Sample ¶1). Fix: "partly because some chose not to drink".
3. **Plain: the records study's rates given with no comparison.** Fix: "of those not prescribed one, after allowing for some differences" (Table 2; anchor 14).
4. **Short: "in a 9-week trial".** Study length taken out of the line ("in a small trial"); it stays in the but.
5. **how[0]: "drank less ... on semaglutide than on dummy injections"** read as the same people; and the 25 of 48 missing. Fix: "drank less on semaglutide
   than people on dummy injections; only 25 of the 48 had full results for this test".
6. **how[3]: "half the rate of recorded alcohol intoxications"** with no comparison. Fix: "of those not prescribed one, after adjusting".
7. **Opioid card "A trial has shown that Ozempic-type medicines prevent opioid overdoses" (false).** It judged all trials from the two studies read. Fix:
   "US health records showing fewer recorded overdoses prove that Ozempic-type medicines prevent opioid overdoses." (false); why: a link only, those
   prescribed older, mostly with diabetes, fewer earlier overdoses; the authors call for testing (Table 1; Discussion ¶1).

Every figure stands against Hendershot's Abstract, Results, Table and Discussion (48, 34, 39.9; 27, 20, 1; 25 = 12 + 13; −0.48, −0.46, −0.41, −0.39, 0.84, −0.27,
0.90, −0.10; 13 = 7 + 6; −5.05% and 0.18%) and Qeadan's Results, Tables 1 and 2 (503,747, 8,103, 1.6%; 817,309, 5,621, 0.7%; 0.60, 0.50; 15.62, 54.74, 67.65, 190.23;
0.49 to 0.70; 85.7/24.4, 7.1/15.7, 21.8/37.1). The but, rate and the alcohol cards stand.

## cl_ket_clinic_adverts (w1551; Crane, DiStefano & Moore 2023), 0.1.1 → 0.1.2

1. **Plain: researchers read "every web page".** Blogs were excluded (Methods ¶1). Fix: "every web page (blogs aside)".
2. **Plain and how[2]: ten did not say "that ketamine for mental health is (used) off-label".** The count is of advertisers that "did not disclose that
   their advertised services represent off-label use" (Results ¶2; Table 2). Fix: "their ketamine services were an off-label use".

Every figure stands against Table 1, Table 2 and the text (17, 26, 13, 9, 6; 17, 17, 14, 13; 7, 3, 9, 1, 10, 3/3; 41.1 printed). The statement, short, but, rate and cards stand.

## cl_lsd_resilience_job_loss (w1551; Korman 2024), 0.1.2 → 0.1.3

1. **Short: "among US adults out of work, those who had used LSD before had about 1.6 times the odds ... as those who hadn't".** No word that this is
   one survey (a link), and the comparison was garbled. Fix: "No sign of it: in a US survey of adults out of work, those who had used LSD before had
   higher odds of severe distress than those who hadn't." (29 words; the 1.6 stays in the how-point and statement.)

Every figure stands against the Methods, Tables 1 and 2 (15,854, 5,067,553; 520, 4.2%; 1,872, 10%; 1.727 SE 0.314 p .003; 1.558 SE 0.297 p .022, editors' 1.07 to
2.26 checked; 13,982; 0.175, 0.178). The second-hand earlier surveys are worded as the author's account; the author's "LSD does not confer" (Conclusions) is not used.

## cl_coc_river_shrimp (w1552; Miller et al. 2019), 0.2.2 → 0.2.3

1. **Statement, plain and how[2]: the authors' own proposal for how cocaine reaches UK rivers left out.** "it is proposed that the input of cocaine into
   surface waters in the UK is likely due to combined sewer overflow events or leakage from sewer misconnections and cesspit overflow" (Illicit drugs ¶1,
   from another study's London ratios). Fix: added to the statement; plain and how[2] "small sewage works along the rivers, sewer overflows and leaking
   sewers are possible routes" (new anchor).
2. **Statement: lidocaine "95" with the paper's own contradiction unsaid.** The abstract says cocaine and lidocaine were "present in all biota samples";
   the Conclusion gives 95%. Fix: "95 by the Conclusion, though the abstract says it too was in all samples" (new anchor).
3. **Cocaine card "That study showed that cocaine in the rivers harms the shrimp" (false).** "That" points to nothing on a card that stands alone. Fix:
   "An English study showed that cocaine in rivers harms river shrimp."
4. **Ketamine and benzodiazepine pages had one card each from this answer** (re-checks removed two). Two cards added from facts the statement carries:
   ketamine in the river water as well as in the creatures (Illicit drugs ¶2; Conclusion; anchors 2, 5), and 7 of the 10 compounds found most often
   linked with illicit drugs or drugs of misuse (Illicit drugs ¶4; anchor 6).

Every figure stands against the text and Conclusion (15 sites, 5 catchments, 66; 67, 56, 50; 100, 95, 88, 86, 76; 5.9 ± 4.3, 30.8; 6.9, 6.9, 6.8, 6.2, 4.2; ~90% and 35–37%;
22.5 and 205; 2.7, 1.5, 2.4; 55 days). No figure is read off a figure. The short, but, other how-points, rate and the other cards stand.

## cl_her_epigenetic_ageing (w1552; Jones et al. 2023), 0.2.2 → 0.2.3

1. **Statement and plain: the authors' own caveat on the comparison group left out.** "the control group may have medical conditions or DNAm
   age-accelerating exposures/experiences that were not assessed" (Discussion ¶3), the obvious reading of the controls' +5.19. Fix: added (new anchor).
2. **Plain: "opioids may not add to this kind of ageing"** drops the authors' condition "that smoking does not confer" (Discussion ¶4; anchor 5). Fix:
   "beyond what smoking does (both groups had similar numbers of smokers)".
3. **Statement: the authors' declared ties to drug companies not named** (Declaration of Competing Interest: salary support from BioXcel-supported
   studies and Merck grants; Dr Comer's research funding and consulting for many drug companies). Fix: "two authors declare research funding from,
   salary support from or consulting for drug companies" (new anchor).
4. **Question and plain: "Does years of heroin use".** Fix: "Do years of heroin use".
5. **Heroin card "a DNA ageing clock ran no faster in 64 people ... who had long used heroin" (true)** with no comparison. Fix: "... than in 32 who had not."
6. **Heroin card "That study settled that heroin does not make the body age faster" (false).** Fix: "A small New York DNA-clock study settled ...".

Every figure stands against the Abstract, Methods, Results and Discussion (64, 32; 48.1 ± 6.6, 36.3 ± 7.5; 18.1; +0.56 ± 9.5, +5.19 ± 9.1, t 2.29; r 0.14, 0.08, 0.02, −0.09;
0.39, −0.59; 110, 342, 4.63; >0.90). The short, but, how-points and rate stand; "not settled" kept.

## cl_fent_teen_overdose_deaths (w1552; Tanz et al. 2022, MMWR), 0.2.2 → 0.2.3

1. **Statement: how "illicitly made fentanyls" were counted left out.** "In the absence of sufficient evidence to classify fentanyl as illicit or
   prescription (16% of deaths involving fentanyl), fentanyl was classified as illicit" (footnote **). Fix: added to the limits (new anchor).
2. **Fentanyl card "Most young people in these US records ..." (false) and general card "... in these records, someone else was nearby" (true).**
   "These records" points to nothing on a card that stands alone. Fix: "In US records of overdose deaths of 10- to 19-year-olds from 2019 to 2021, most
   had a known history of using opioids." (why adds the authors' reading: recent starting or family and friends unaware, Discussion ¶4); "In US records of
   overdose deaths of 10- to 19-year-olds, someone else was nearby in 2 of 3 deaths."

Every figure stands against the text and Table (32, 47, 43; 1,808; 31, 51, 87; 21, 44, 78; 32.5, 68, 109%; 22, 62, 182%; 2,231; 69.0, 59.9; 91.3, 83.9, 58.9, 9.7, 24.6;
1,871; 60.4, 66.9, 67.8, 52.9, 22.4, 30.3; 24.5, 35.0, 14.1, 10.9, 3.3; ~41; second-hand 94% and 20%). Children's rules hold. The short, but, how-points, rate and other cards stand.

## New anchors

- miller_2019b, Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph: the authors propose cocaine reaches UK rivers through combined sewer overflows, misconnected sewers and cesspit overflow (qualifies).
- miller_2019b, Abstract, 1st paragraph: the abstract says cocaine and lidocaine were in all animal samples; the Conclusion gives lidocaine 95% (qualifies).
- jones_2023c, Discussion, 3rd paragraph: the control group may have had unassessed conditions or exposures that speed the clock (qualifies).
- jones_2023c, Back matter > Declaration of Competing Interest: two authors' declared ties to drug companies (qualifies).
- tanz_2022, Main text, footnote **: fentanyl counted as illicit where the evidence could not tell (16% of fentanyl deaths) (qualifies).

## Counts

23 problems in 6 answers: semaglutide 7, ketamine adverts 2, LSD 1, river shrimp 4, heroin ageing 6, teen deaths 2 (one problem can touch several fields).
Five new anchors; no checked anchor changed. No certainty, status or direction changed. Changed lines: 1 question (heroin); 2 short
answers (semaglutide, LSD); 4 how-points (semaglutide 2, ketamine 1, shrimp 1). Changed cards: 6 (opioids 1, cocaine 1, heroin 2, fentanyl 1, general 1);
2 cards added (ketamine, benzodiazepines; shrimp answer).

Most serious: the semaglutide answer's "but not how often they drink" for a non-significant result and its laboratory results said missing only
"because the others chose not to drink"; the river answer leaving out the authors' own proposed route for cocaine; the heroin answer leaving out the
authors' caveat that the comparison group may have had unmeasured age-accelerating conditions, and the smoking condition on their reading.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1551.json and v65_w1552.json with `--text /home/claude/v65-scratch/h34/text --all`: 73 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 15 hard failures, all the known one ("cl_ghb_alcohol_medicine points to unknown study card sc_guiraud_2022"; the card
  sits in `_incoming` and is merged at publishing).
