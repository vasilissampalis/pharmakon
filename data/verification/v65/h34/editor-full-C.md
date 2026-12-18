# h34 editor's full read, group C, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h34/text/<reference>/pmc.txt`): three from writer 1555 and two
from writer 1556, and the part of the published answer `cl_ghb_alcohol_medicine` (`data/claims/ghb-gbl.json`) that writer 1556's patch added
(Guiraud et al., 2022: its anchors, the statement's new sentences, the plain, and its lines and cards). For each I checked the statement, plain,
magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h34_C.py`, which writes nothing unless every replacement matches exactly once.

- Three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read C)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The GHB lines, cards and plain no longer give the treatment
  length; the statement keeps it as the trial's condition (no amount, no schedule anywhere).
- Medicines: findings only (sodium oxybate), no advice to start or stop; the sponsor's role and the employed author stated plainly.
- Krokodil: the alarm word ("flesh-rotting") taken out of the plain. Second-hand figures stay marked in every answer.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_gen_georgia_street_testing (w1555; Otiashvili 2016), 0.2.1 → 0.2.2

1. **Statement: "about 1 in 20 men aged 15–64" with no basis.** The authors divide testing episodes by men: "60,000 testing episodes among 1.4 mil men aged 15–64"
   (Legal and ethical aspects ¶2; anchor 8). Fix: "(their division of about 60,000 testing episodes by 1.4 million men)".
2. **Statement: the stimulants' spread attributed to the authors' earlier report.** Only the buprenorphine suggestion is from it ("In our previous report we
   suggested ..."); the stimulants passing police tests is this paper's own statement (Drivers ¶1; anchor 10). Fix: scoped.
3. **A harm the paper names left out: infection risk.** "Switching to new drugs in Georgia was in many cases associated with increased risks for blood-borne
   infections", with group injecting and indirect sharing of containers, filters and syringes (New drugs – new harms ¶1). Fix: added to the statement and the
   plain (new anchor).
4. **A harm the paper names left out: criminalization.** Punitive measures "caused the harmful criminalization of thousands of otherwise law-abiding
   individuals" (Legal and ethical aspects ¶2). Fix: added to the statement (new anchor).
5. **Plain: "The authors found little or no effect".** A reading of descriptive trends, with no comparison group. Fix: "concluded there was".
6. **Short: "Authors estimate 1 in 20 men were tested in 2013, with little or no effect" read as a finding.** Fix: "Not in Georgia, a review concluded: police
   tested about 1 in 20 men in 2013, by its estimate, with little or no effect on problem drug use." (27 words.)
7. **General card "... yet this had little or no effect on problem drug use" (true).** The card asserted the authors' conclusion as fact. Fix: "and a review
   concluded this had little or no effect"; why: the review's years and sources.

Every figure stands against the Results, Table 1 and the Discussion (12-fold; 5-fold; 60,196; 5,269; 2:1; 40,000, 45,000, 49,000; 89% and 11%; 75% to 7%;
42% and 36%; 53% to 34%; 36% to 17%; 90% and 75%; 1,200 to 2,500; 1,600; 1 in 1,000). The but, how-points, rate and the other card stand.

## cl_opi_overdose_occupations (w1555; Harduar Morano 2018), 0.2.2 → 0.2.3

1. **Short and plain answered "Not" to a question the data cannot settle.** Death certificates "do not state whether decedents were employed at their usual
   job ..., another job, or unemployed at the time of death" (Discussion ¶4; anchor 5). Fix, short: "Most had a paid usual job: in a CDC study of 21 US
   states, about 72 in 100 people who died of overdose did, by our count." (27 words.) Plain: "This CDC study cannot say who was out of work when they died,
   but by their usual job most were workers."
2. **Plain: "The authors think injuries and pain at work ... may play a part".** The paper: the variation "leads to speculation" (Discussion ¶3). Fix: "speculate".
3. **Plain: "The data end in 2012, before fentanyl spread".** The note: "From 2013 to 2014, a large increase in illicitly manufactured fentanyl occurred"
   (Table 2 note; anchor 3). Fix: "before illegally made fentanyl surged in 2013 and 2014".

Every figure stands against the main text ¶1–5 and Tables 1 and 2 (21 states; 4,024,086; 57,810, 1.4%; 61.8%, 89.8%, 30.1%, 24.1%; 1.25 (1.23–1.28), 1.46,
1.21; 1.18, 1.16, 1.16, 1.11, 1.10; 1.10 (1.08–1.12), heroin 0.96 (0.91–1.01); 1.31; 0.59, 0.72, 0.74; 1.34, 1.39, 1.81; 1.24; 13,001 and 3,012, hence 41,797,
72.3%; 7,402, 12.8%; 52%–80%; 64.2%; one fourth; 9.6%). The statement, but, how-points, rate and all six cards stand (raw shares agree with the PMR cards:
construction 3.0% of deaths, nonpaid 1.5%).

## cl_opi_krokodil_spread (w1555; Hearne 2016, Otiashvili 2016), 0.2.2 → 0.2.3

1. **Plain: "Has krokodil, the 'flesh-rotting' drug, spread ...".** Alarm wording (the editor's rule for this round). Fix: taken out.
2. **Plain: harms "much worse than with black-market heroin" said of krokodil.** The review says this of home-produced drugs in general: "very severe in
   comparison to heroin or amphetamine acquired in black markets" (Abstract; anchor 0). Fix: "the review calls the harms of home-made drugs like it very
   severe compared with black-market heroin".
3. **Plain: "the harms are severe"; "People often reach doctors late".** Gathered from the literature; late presentation is "Reportedly" (Harms ¶3; anchor 6).
   Fix: "the harms reported are severe"; "People who inject it reportedly often reach doctors late".
4. **Statement: the frequent injecting given as a cause with its hedge dropped.** "is likely a function of the short half-life of the drug, dictating frequent
   injection" (Harms ¶1; anchor 7). Fix: "and, likely, to the frequent injecting".
5. **Plain and short: the scoping review "found it common".** A scoping review that does not appraise its sources describes. Fix: "describes it as common".

Every figure stands (2002/2003; early 2011; 1 June 2012; one confirmed US report; Bochum, Berlin, Frankfurt, Tromsø; 2010; 42% and 36%; 53% to 34%; 36% to 17%).
The but, how-points, rate and the three cards stand.

## cl_gen_recovery_workers (w1556; Goplerud 2017), 0.1.3 → 0.1.4

1. **Statement: "$91 lower" without the paper's own reading.** "Health care costs of workers in recovery are nearly identical with those of workers with no
   current or past substance use conditions" (Cost of Avoidable Health Care Use ¶2; anchor 8). Fix: "nearly identical, $91 lower".
2. **Limits: the comparisons carry no intervals or tests.** The text gives none for any group difference (9.5 against 10.5 days; 21% against 25%; 11% against 16%).
   Fix: added to the limits.
3. **General card "In that survey, most US adults aged 18 to 64 ..." (true).** "That" points to nothing on a card that stands alone. Fix: "In a large US survey,
   most adults aged 18 to 64 ...".

Every figure stands against Methods, Results and the cost section (25,201, 25,235, 27,030; 77,466; 7,988, 10.3%; 1.3%; 9.5, 10.5, 14.8, 29; 21%, 25%, 36%, 42%;
$91; fewer than 4 in 100, 3 in 100, 12%, 28%; 64%, 61%, 54%, 16%, 11%; 75%, 78%; 0.65, 0.51, 0.34; 0.81, 0.55, 0.77; 3.2, 2.8, 2.7; 10%, 27%, 35%). The
plain, short answer, but, how-points, rate and the other card stand.

## cl_coc_crack_pipes (w1556; Prangnell 2017), 0.1.2 → 0.1.3

1. **Statement and how[2]: a mix of pipe sources "did not go with fewer problems", with the unadjusted result left out.** Before adjustment it went with more
   problems: 1.23 (1.06–1.43), p = 0.006 (Table 2; anchor 5); the authors call the adjusted 1.17 "only marginally associated". Fix: added to the statement;
   how[2] "and before adjusting went with slightly more".
2. **Plain, but and rate: "followed the same people over time" / "the same 1,718 people".** VIDUS and ACCESS are open cohorts that enrolled people throughout
   (Methods ¶1–2; median 5 visits). Fix: "followed people in one city over time"; "1,718 people in one city".
3. **how[3]: "even in 2014 about 1 in 5 still reported one".** "One" read as a shared pipe. Fix: "a crack-related health problem" (20.7%, Results ¶2).

Every figure stands against the Results, Tables 1 and 2 (1,718; 11,034; 602, 35.0%; 41.8; 7.2% to 62.3%; 83.2% to 31.5%; 39.2% to 20.7%; 0.70, 0.82 (0.73–0.93);
1.17 (1.00–1.36) p = 0.051; 1.73, 1.53, 1.29, 1.31; 431, 0.74 (0.55–0.99); 100,000, 7 sites). The short answer, the other how-points and both cards stand.

## cl_ghb_alcohol_medicine, Guiraud 2022 part only (w1556's patch; data/claims/ghb-gbl.json), 0.3.2 → 0.3.3

1. **Statement: serious side effects "that the investigators linked to the medicine" included the placebo's drug toxicity.** The paper: "considered by the
   investigator to be related to study medication" (Safety ¶2; anchor 20). Fix: "linked to the study medication".
2. **A harm the trial reports left out.** Delirium tremens in 2 of 154 on sodium oxybate and none of 160 on placebo, both in the medication-free follow-up (days
   224 and 291), "None were considered to be serious or to be related to study medication" (Table 3, note c). Fix: added to the statement and the plain (new anchor).
3. **Plain, how[0], how[1] and three cards: the treatment length ("for six months", "for all six months", "over six months").** No schedule in lines or cards
   (this round's rule). Fix: "during treatment", "throughout treatment", "months after people stopped taking the medicine"; the statement keeps the 6 months as the
   trial's condition.
4. **Plain and but: the employed author not named.** "Roberto Cacciaglia is employed by Laboratorio Farmaceutico CT" (conflicts note; anchor 25), the sponsor
   that supplied the medicine. Fix: plain "and employs one of its authors"; but "and employs one author".
5. **Short: "314 adults ... averaged 28 to 43 more alcohol-free days".** The difference is between groups, not every adult's average. Fix: "No, it is also a medicine:
   in a 2022 trial of 314 adults dependent on alcohol, people on it had 28 to 43 more alcohol-free days than on a dummy." (30 words; no treatment length.)
6. **Two cards "In that trial ..." (ghb-gbl, false; alcohol, false).** "That" points to nothing on a card that stands alone. Fix: "In a 2022 trial (for alcohol
   dependence)". The alcohol card's why now reads "the authors report the effect was still there after treatment stopped" (Discussion ¶1; anchor 24).

Every figure stands against the Results, Tables 1 to 3 and the notes (320 and 314; 154 and 160; 182, 58.0%; 52% and 64%; 74% and 81%; 111.20, 68.15, 43.05
(17.61–68.49); 27.55 (2.47–52.63); 32.37 (6.45–58.28); 82.65 and 58.04; −16 to +130, 9 of 11, two; I² 60.8%; 73 against 40–50; 25.3% and 20.0%, p = 0.25; 15.6% and
10.6%; 77 and 46 days, p = 0.13; 29 and 32; 9 and 8; 6 and 6; 1991 and 1999; 21–75). The sponsor's role ("involved in the study design, data collection, data
analysis, and interpretation") and the medicines' supply by the sponsor are stated. The statement keeps no amount (the abstract's and Procedures' amounts are not
used). The rate, how[2], how[3] and the other two cards stand. Leone 2010's part was not re-read (unchanged this batch).

## New anchors

- `cl_gen_georgia_street_testing`: otiashvili_2016, Discussion > New drugs – new harms, 1st paragraph (blood-borne infection risk; group injecting with
  indirect sharing).
- `cl_gen_georgia_street_testing`: otiashvili_2016, Discussion > Legal and ethical aspects of massive street drug testing, 2nd paragraph (criminalization of
  thousands of law-abiding people).
- `cl_ghb_alcohol_medicine`: guiraud_2022, Table 3, row 'Delirium tremens' and note c (2 of 154 against 0 of 160, follow-up, judged neither serious nor related).

## Counts

27 problems in 6 answers: Georgia 7, overdose and jobs 3, krokodil 5, recovery workers 3, crack pipes 3, GHB medicine (Guiraud part) 6 (one problem can touch
several fields). Three new anchors; no checked anchor changed. No certainty, status or direction changed. Changed lines: 4 short answers (Georgia, overdose,
krokodil, GHB), 2 buts (crack, GHB), 1 rate (crack), 4 how-points (crack how[2], how[3]; GHB how[0], how[1]). Changed cards: 6 (Georgia general 1; recovery
general 1; GHB ghb-gbl 2, one of them its why only; GHB alcohol 2). Plain changed in all six answers except recovery workers.

Most serious: the GHB answer left out the two cases of delirium tremens after the medicine stopped and gave the treatment length in its lines and cards; the
overdose answer said "Not" to whether people who died were out of work, which death certificates cannot show; the Georgia answer left out two harms the paper
names (infection risk from group injecting, criminalization) and stated the authors' conclusion as a finding in its short answer and a card.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1555.json and v65_w1556.json with `--text /home/claude/v65-scratch/h34/text --all`: 39 and 25 anchors, 0 to fix;
  the new GHB anchor (cl_ghb_alcohol_medicine alone): 1 anchor, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 16 hard failures, all the known one ("cl_ghb_alcohol_medicine points to unknown study card sc_guiraud_2022"; the card sits in
  `_incoming` and is merged at publishing).
