# h30 editor's full read, group D, 18 December 2026

I read six answers in full (writers 1357 and 1358) against each paper's PMC full text (`v65-scratch/h30/text/<reference>/pmc.txt`). For each I
checked the statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were
applied by `scripts/editor/apply_h30_D.py`, which writes nothing unless every replacement matches exactly once.

- No checked anchor's text or locator was changed. No new anchor was needed: each fix narrows a sentence to what an existing anchor carries, or is
  an editors' check on Table 2 (lowrie_2020).
- No quotation in any line or card, and none over 15 words anywhere.
- No amount, dose, blood alcohol figure or how-to-take appears in any question, line or card. Lowrie's wine and coffee amounts, and Fassa's
  cigarettes a day, stay in the statements only, as study conditions.
- Every short answer is at most 30 words, and every question at most 12.
- The pregnancy and baby answers give no instruction. Each now has its doctor-or-midwife sentence in the statement's limits only.

## cl_alc_sleepless_driving (w1357; Lowrie 2020), 0.3.0 → 0.3.1

1. **Statement and magnitude: "braking and lane-change reaction times together slowed by 0.63 seconds".** Table 2 shows 0.63 s is the *mean* of the two
   slowings: (464 + 795) / 2 ms after the sleepless night, and (88 + 143) / 2 ms after alcohol, giving 0.12. It is not their sum. Fix: "slowed on average
   by 0.63 ... and 0.12 seconds (editors' check: the mean of the two slowings in Table 2)". The magnitude now gives the same check.
2. **Statement, plain and card 4: "coffee changed no measured driving outcome" after alcohol.** The paper says "Coffee did not significantly alter
   alcohol-related driving impairment" (Results > Impact of alcohol intoxication, 1st paragraph). Fix: "did not significantly change any measured
   driving outcome"; plain: "made no clear difference to measured driving"; card: "made no significant difference to measured driving".
3. **Short and card 1: "alcohol just over the limit".** The limit was Scotland's drink-drive limit (Methods, 4th paragraph). A reader elsewhere would take
   "the limit" to mean their own. Fix: "just over Scotland's drink-drive limit" (short is 27 words).

Every figure stands: 30 (19 / 11), 21 (SD 1.56); 3.47 / 2.22; 0.33 / 0.62 / 0.54; 1667 / 2131 / 1755; 2785 / 3580 / 2928; 2.86 / 2.34 s; 9.03 /
10.16, P 0.01, d 0.21; 0.62 / 0.71, P 0.03; +0.87; 2.83 / 3.37; 6.07 / 1.97. The abstract's 0.5 / 0.3 is set aside for Table 2, and the answer says so. The text's
"not significant" against Table 2's P 0.03 is reported as such. The but, how-points, rate and cards 2 and 3 stand.

## cl_nic_green_tobacco_sickness (w1357; Fassa 2014), 0.2.1 → 0.2.2

1. **Statement: "which the authors link to tolerance to nicotine".** The paper says "may relate to the development of nicotine tolerance in smokers"
   (DISCUSSION, 6th paragraph). Fix: "the authors say the higher risk in non-smokers may relate to tolerance...".
2. **Statement: men smoking 1 to 9 cigarettes a day left out.** Table III gives them 8.2% (adjusted PR 2.47), about the same as non-smokers. Only men
   smoking 10 or more a day reported less (3.8%). Leaving them out made the finding read as "smoking protects". Fix: the 1-to-9 group is added
   (anchor 4 carries it).
3. **Plain: "said they had had green tobacco sickness".** Workers reported symptoms that the study counted as the sickness. They did not name it
   (METHODS > Data Collection, 6th paragraph). Fix: "reported the symptoms counted as green tobacco sickness".
4. **Plain: the harm missing.** The statement said the symptoms are "acute and intense, and result in having to take time off work" (DISCUSSION,
   1st paragraph), but the plain did not. Fix: that sentence is added to the plain.
5. **Short: no time span (minor).** "Reported sickness symptoms after harvesting" had no period, but the 7 in 100 is for the past month. Fix: "...reported symptoms of nicotine
   sickness from tobacco leaves in the past month" (30 words).
6. **how[0]: "describe green tobacco sickness as nicotine passing through the skin" (minor).** The paper calls it "acute nicotine poisoning
   caused by transdermal absorption" (INTRODUCTION, 2nd paragraph). Fix: "as poisoning by nicotine passing through the skin".
7. **Card 2: "those who wore protective clothes reported tobacco-leaf sickness less often" (false).** Women who always wore them did report it
   less often in Table IV (9.4% against 13.6%), but the difference was not significant (PR 0.73, 0.49 to 1.11). The paper's finding is "not associated"
   (RESULTS, 14th paragraph). So the literal sentence was not plainly false. Fix: "wearing protective clothes was linked with less tobacco-leaf sickness" (false).

Every figure stands: 2,469 (1,464 / 1,005), 912 farms, 1,100 / 3,852 invoices, 5.9%; 9.6 / 6.6 / 3.3% and 15.7 / 11.9 / 6.6%; 7.9 / 3.1%, PR 2.63
(1.50 to 4.63); 14.3 / 5.8%, PR 2.31 (1.42 to 3.75); 7.3 / 3.8%, PR 2.10 (1.12 to 3.95); PR 2.33 / 1.56; 16.4 / 8.8%, PR 1.48. The authors' warning
that smoking must not be used to prevent the sickness is kept. The but, the rate, how[1] to how[3] and card 1 stand.

## cl_nic_pregnancy_adhd (w1357; Thapar 2009, Langley 2012), 0.2.2 → 0.2.3

1. **Plain and grade reasoning: "cannot rule out a small effect in the womb".** Neither paper gives the size of a possible womb effect. Thapar
   says "we cannot be certain that there are no prenatal effects" (Discussion, 8th paragraph). Langley says "we cannot completely rule out intrauterine
   risk effects" on teacher-rated symptoms (DISCUSSION > Strengths and weaknesses, 3rd paragraph). Fix: "an effect in the womb".
2. **Plain: "a father's smoking ... went with about as many extra ADHD symptoms as a mother's, even when the mother did not smoke".** Where the
   mother did not smoke, the father's coefficient was 0.15 (Table 1), against 0.25 for mothers. The papers do not say these are level. Fix: "...as a
   mother's, and still went with more symptoms when the mother did not smoke".
3. **Plain: "when she was not, there was no link" (minor).** The paper reports "not related" at β = −.052, p > .10, with 9 exposed children. how[1] says "no clear link".
   Fix: "no clear link".
4. **Statement: passive smoking "(a small subsample, so low power)".** Langley writes only "we cannot rule out the possibility that our lack of
   findings was due to reduced statistical power" (DISCUSSION, 2nd paragraph). They also call the sample large even for that subsample (Strengths, 1st
   paragraph). Fix: "(in a subsample; the authors cannot rule out that this was due to low power)".
5. **Statement limits: the doctor-or-midwife sentence was missing.** The finding bears on a decision about smoking in pregnancy (this round's rule). Fix: "Where these
   findings bear on a decision about smoking in pregnancy, that decision is one to make with a doctor or midwife."
6. **Short: 31 words.** Fix: "family-based rather than caused" becomes "family-based, not caused" (30 words).

Every figure stands: 815 (584 / 231; 172 / 36 / 23; 395 / 189); 48 (6%); 13.1 / 10.0 (37 / 518), β .102; 9.8 / 11.7 (9 / 212), β −.052; β −.10;
2587 / 3070, 2806 / 3098 g; β .114 / .031; 8,324 / 5,719; 18 / 32%; β 0.25 / 0.21, 0.18 / 0.15, P 0.65; 0.15 (6,478); 1.68 / 1.00 teacher; OR 1.68 /
1.43, 119 (2.1%); −152.66 / −21.15. Both papers' authorship was checked (Thapar is an author of both). The birth-weight harm stands in the but,
a how-point and the plain. The but, the how-points, the rate and both cards stand.

## cl_opi_breastfeeding_newborn_withdrawal (w1358; Chu 2022), 0.3.1 → 0.3.2

1. **Statement: "The review gives no feeding instructions".** This is false. The review's Conclusion says breastfeeding, "optimally exclusive", is
   "recommended as the preferred feeding method" for these infants in a well-supported care setting (DISCUSSION > Conclusion, 1st paragraph). Fix: "This
   answer gives no feeding advice; any such decision is one to make with a doctor or midwife." The authors' recommendation is not repeated, by this
   round's rule of no instructions about a baby.
2. **Statement: the feeding difficulties and the mothers' barriers given as the paper's own findings (minor).** The paper cites other studies for them (DISCUSSION, 6th and 7th paragraphs;
   anchor 9). Fix: "writes, citing other studies, that ...".
3. **Short and plain: every result set on all 11 studies.** The short read "In 11 studies of 6,375 newborns ..., babies who were mostly breastfed
   were less often given withdrawal medicine and went home sooner". But medicine started was counted in five studies (Table 4) and length of stay in seven (Table 3).
   Fix, short: "In a review of 11 studies of newborns in opioid withdrawal, mostly breastfed babies were ..." (29 words). Plain: "(in the five studies
   that counted it, about 49 in 100, ...)".

Every figure stands, checked against Tables 2 to 4: 487 / 11 studies; 6,375 (2,529 / 3,846); 202 / 416, 223 / 340, RR 0.77 (0.66 to 0.90), I² 26%;
−0.43 (−0.68 to −0.17), 610 / 1,442, I² 64%; 28.6 / 46.7 days; −0.47 (−0.75 to −0.18), 2,261 / 3,518, I² 91%, −2.47 to 0.12; −0.27 (−0.56 to 0.02),
105 / 181, p .07; MacVicar 14 (11 / 3). The text's mislabelled "MD" and "RR" are reported as such. So are its naming of the individually significant studies
against Table 4, and its two quality statements that contradict each other. The withdrawal harm is plain. The but, the how-points, the rate and all six cards stand. The cards are on three pages,
and each holds one fact.

## cl_alc_bariatric_new_onset (w1358; Kenkre 2024), 0.3.1 → 0.3.2

1. **Statement, plain and how[3]: "17 to 60 in 100 had developed their problem only after it".** In the addiction-programme studies, 17% (Cuellar)
   is new alcohol use disorder. The 43.4% (Saules) and 60% (Wiedemann) are new substance use disorder, other drugs included (Results > Substance Misuse
   Programme Attendance, 2nd paragraph). The answer's question is about drinking. Fix: "their alcohol or other drug problem". The statement adds "(the
   higher figures count other drugs too)".

Every figure stands: 42 studies, 762,362, 3,669,656 person-years; 23 of 42; 0–7%; 0.54–7% (3), 3.8–8.5% (4), 2.9–26% (6); 7.2–20.8%; Bramming
3.7 / 0.8% at 5 years, 7.8 / 1.4% at 10; Kim 2.7 / 1.9%; IRR 2.12 (1.64 to 2.75), 2.3 (1.7 to 3.2); 2–6%; 151. One thing in the paper does not fit: its Results text
says none of the ICD studies reported new onset, while Table 4 and the Discussion give new-onset figures for Bramming and Kim. The answer uses Table 4 and
the Discussion, and adds no new claim. The authors' "potentially life-threatening complication" is given as theirs. The proposed blood-alcohol mechanism is marked as
not tested. Short, but, how[0] to how[2], rate and both cards stand.

## cl_meth_violence_victims (w1358; Macdonald 2026), 0.3.1 → 0.3.2

1. **Grade: rated up for a large effect, giving low certainty.** The answer rests on one cross-sectional survey of self-reported use and victimisation in the same year. The
   authors say it "cannot be regarded as establishing a causal relationship" and that reverse direction is possible (DISCUSSION, 4th paragraph). The
   lower limit for use every few months is 1.95. A large odds ratio from such a design does not meet the grounds for rating up. Fix: large effect 0, certainty
   very low. The statement ("Certainty: very low"), the reasoning and the rate ("Very low: ...") were changed to match.
2. **how[0] and card 2: "about 9 times higher" with no comparison.** Fix: "...than with no use that year" (Table 3: against no use in the past 12
   months).
3. **Plain: "about 8 in 100 people ... had been a victim" (minor).** This is a predicted probability from the adjusted model. The statement says so,
   but the plain did not. Fix: "an estimated 8 in 100".

Every figure stands, checked against Tables 1, 3 and 4: 16,126 / 15,234, 31,360, 18,805; 484 (1.33%; 0.71 / 0.62%); 424 (1.27%); aOR 5.94 (1.95 to
18.06), 9.04 (3.48 to 23.45); 10.77 / 13.28; 1.14 / 5.86 / 8.34%; 4.72 (−0.83 to 10.28), 7.20 (0.69 to 13.71); 13.49 / 9.48, P 0.646; 20.17 / 2.25%.
The excess-victims figure, given as 11,709 in one place and 13,989 in another, is left out. The perpetration studies are marked as second-hand and as not measured. The authors' remark that
the dose–response "lends credence" to a causal hypothesis is not used, and the answer states their own "cannot be regarded as establishing a
causal relationship". The short answer, the but, how[1] to how[3] and card 1 stand.

## Counts

- Answers read: 6. Problems found and fixed: 23 (sleepless driving 3, green tobacco sickness 7, pregnancy and ADHD 6, breastfeeding 3, bariatric 1,
  meth victims 3).
- The most serious: the breastfeeding answer said the review gives no feeding instructions, but its conclusion recommends breastfeeding. Next, the meth
  answer's certainty was raised to low for a large odds ratio from one cross-sectional survey.
- New anchors: none. Checked anchors changed: none.
- Checks: `v65_anchorcheck.py --all` on both files (72 anchors, 0 to fix); schema valid; `scripts/validate.py` 0 hard failures.
