# h34 editor's full read, group E, 18 December 2026

I read both answers of writer 1559 in full against each paper's PMC full text (`v65-scratch/h34/text/<reference>/pmc.txt`). For each I checked
the statement, population, exposure, comparator, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card. The fixes were applied by `scripts/editor/apply_h34_E.py`, which writes nothing unless every replacement matches exactly once.

- Three new anchors (all Le Cornec, listed below), each `ai-located` by "AI reader (v65 editor's full read E)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words; neither has a quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card ("sub-dissociative" and "small starting amounts" stay in the statement only, as study conditions; "in half an hour" in the ketamine lines is when pain was measured, not when a drug was given).
- No medical advice: the ketamine answer reports a trial's findings only.
- After the fixes, both questions are 12 words and the short answers 28 and 24 words.
- Checks: anchor check 0 to fix; both claims valid against `schema/claim.schema.json`; `scripts/validate.py` 15 hard failures, all the known one (`cl_ghb_alcohol_medicine` → `sc_guiraud_2022`).

## cl_her_prison_jobs_taiwan (w1559; Lee 2020), 0.1.1 → 0.1.2

The Table 2 swap is real and already handled: from Table 1's counts the crude odds ratios are prison (596/1362)/(393/2013) = 2.24, compulsory
rehabilitation (6/9)/(393/2013) = 3.41 and observation 1.12 (editors' calculations, marked so in the statement, magnitude and anchor 7), while
Table 2 prints 3.41 (1.21–9.65) for prison and 2.24 (1.94–2.59) for the 15-person group. The same pattern (a narrow interval for at most 15
people, a very wide one for the prison group) stands in Table 4 and in Table 2's adjusted column for compulsory rehabilitation (1.87, 1.59–2.20).

1. **Statement: compulsory rehabilitation "as did" go with higher adjusted odds.** That rests on Table 2's adjusted row (1.87, 1.59–2.20), an interval impossible for 15 people (6 without a job salary; Table 1), in a table whose unadjusted rows are swapped. Fix: "the table also prints higher adjusted odds for compulsory rehabilitation, but that group had only 15 people ... and its printed interval is too narrow for so few (see below)".
2. **Statement and a card: observation and rehabilitation "went with" more joblessness, with no word that the raw gap was not clear.** Table 2: unadjusted 1.12 (0.99–1.28), P = .081 (which matches the counts); only the adjusted 1.31 (1.13–1.52) is clear. Fix: statement adds "though its unadjusted odds were not clearly higher (1.12, 0.99 to 1.28)" (anchor 7 carries it); the general card's why: "a gap that was clear only after allowing for other differences (odds 1.31 times as high)".
3. **Statement: 47.79% against 16.01% stated as before-sentence groups with no mark.** Table 1 labels those rows "at two years after index date"; reading them as employment before is the editors' (their totals 7,900 and 1,220 are Tables 3 and 4's groups; anchor 6). Fix: "by the editors' reading of a mislabelled Table 1 row (see below)".
4. **Plain: "In Taiwan's national records it went the other way."** After the myth "prison sets people straight", this overstates a finding about salaried jobs only. Fix: "On jobs, Taiwan's national records point the other way."

Every other figure stands against Background ¶4, Methods (Sample; National Health Insurance; Main outcome), Results ¶1 of each section, Tables 1 to 4,
Discussion ¶7 and the Conclusion (9,120; 2,406, 4,741, 15, 1,958; 596/1,958 30.44%, 393/2,406 16.33%, 853 17.99%, 6 of 15; 1.9 times, editors'; 2.30,
1.97–2.65; 1.31, 1.13–1.52; interaction P < 0.001; 7,900 and 1,220; 4.63, 1.22–17.57, "as printed"; 1.04, 0.68–1.60; men, older, divorced or widowed,
three or more records; mental illness and comorbidity not significant; the authors' unmeasured confounders and their call for other methods to show
cause; Taiwan Food and Drug Administration funding). The short answer, but, how-points, rate and the other three cards stand.

## cl_ket_ambulance_injury_pain (w1559; Le Cornec 2024), 0.1.1 → 0.1.2

The P = .14 for the faster fall in pain (difference 0.02, 95% CI 0.01 to 0.04; Secondary Outcomes ¶1) is given in the statement and anchor 4 as
printed, with both numbers and the note that they do not match; no line or card uses it.

1. **A harm the paper reports left out: lowered consciousness.** Table 3: decreased consciousness (Glasgow score 13 or less) 8 of 120 (6.7%) with ketamine against 3 of 113 (2.7%), risk difference 4.0 (−1.4 to 9.5); vomiting 6 against 5; hypertension 5 against 1; none clear. Fix: added to the statement, with "Side effects did not rise after the first 30 minutes ... (5 of 40, 9 of 49)" (Adverse Events ¶1). Two new anchors.
2. **Statement: emergence phenomena "the table counts unpleasant mood, agitation and hallucinations under this heading".** Table 3 note b: "Includes symptoms such as dysphoria, agitation, and hallucinations". Fix: "which, the table's note says, include symptoms such as unpleasant mood, agitation and hallucinations".
3. **Statement: at 15 minutes "pulse and blood pressure rose slightly with ketamine and fell with morphine".** Within ketamine, pulse 0.85 (−1.3 to 3.0) and systolic 3.2 (−1.1 to 7.4) are not clear rises; within morphine, diastolic −1.0 (−4.5 to 2.5) is not a clear fall (Table 2). Fix: "had changed little or risen slightly with ketamine and changed little or fallen slightly with morphine, so they were higher with ketamine".
4. **Statement, plain and how[3]: "follow-up ended on arrival in hospital" / "people were followed only until they reached hospital".** Methods > Outcomes ¶1: "Follow-up ended 24 hours after the last administration of ketamine or morphine"; adverse events were documented "until arrival at the receiving ED" (Adverse Events ¶1); the authors' limitations call follow-up limited to the out-of-hospital period. Fix: statement: "side effects were recorded only until arrival in hospital (the authors call follow-up limited to the time before hospital, though the methods say it ended 24 hours after the last administration of the study drug)"; plain and how[3]: "side effects were recorded only until people reached hospital". New anchor.
5. **Plain: "None was severe".** The paper: no patient had "a severe adverse event requiring withdrawal from the study" (Adverse Events ¶1; anchor 6). Fix: "None led anyone to leave the study, and none needed treatment."
6. **how[1]: "with morphine, sickness".** Nausea (12 of 113, 10.6%); "sickness" reads as illness. Fix: "feeling sick (about 11 in 100)". (minor)

Every other figure stands against the Abstract, Methods (Study Design, Patient Population, Statistical Analysis), Results (Baseline, Primary, Secondary,
Adverse Events), Tables 1 to 3 and Discussion ¶4 and Limitations (251, 128/123, 109/105; median 51; −3.7 and −3.8, 0.1, −0.7 to 0.9; −3.6 and −3.8, 0.2,
−0.5 to 0.9; margin 1.3; 5 of 120 and 4 of 113, P = .80; 49 of 120 and 19 of 113, 24.0, 12.8 to 35.2; 24 of 120 and 1 of 113; 21 of 120 and 5 of 113;
12 of 113 and 8 of 120; 6.5, 4.6, 3.4, −0.2 against −0.02; 45 and 60 minutes not significant; the animal study behind "low addiction liability").
The short answer, but, rate and the three cards stand. One note left as is: Table 1 gives an age range from 16 though eligibility was 18 or older; the
answer says "adults" as the paper does.

## New anchors

- cl_ket_ambulance_injury_pain [10]: Table 3, rows 'Vomiting', 'Decreased consciousness (GCS score ≤13)' and 'Hypertension' (qualifies).
- cl_ket_ambulance_injury_pain [11]: Results > Adverse Events Analysis, 1st paragraph: adverse events recorded until arrival at the emergency department; no rise after 30 minutes, 5 of 40 against 9 of 49, P = .56 (qualifies).
- cl_ket_ambulance_injury_pain [12]: Methods > Outcomes, 1st paragraph: follow-up ended 24 hours after the last administration of either drug (qualifies).

## Counts

Two answers read; 10 problems (Lee 4, Le Cornec 6); two answers changed; lines changed: 2 how-points (Le Cornec); cards changed: 1 (Lee, why); cards
removed: 0; new anchors: 3.
