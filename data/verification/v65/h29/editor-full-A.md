# h29 editor's full read, group A, 18 December 2026

I read six answers in full (writers 1301 and 1302) against each paper's PMC full text (`v65-scratch/h29/text/<reference>/pmc.txt`). For each I checked the
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied
by `scripts/editor/apply_h29_A.py`, which writes nothing unless every replacement matches exactly once. No checked anchor's locator was changed. One checked anchor's
extracted text was changed only to put back the authors' hedge (tookes_2012 [3]). No quotation over 15 words, and no answer has more than one. No amount, dose or
how-to-take appears in any line or card. The ketamine and paracetamol amounts stay in the statements only as study conditions. The plain's "ordinary dose" is gone (see below). No amount in any question.
Every short answer is at most 30 words, and every question at most 12.

## cl_ket_masked_anaesthesia (w1301; Lii 2023), 0.3.0 → 0.3.1

1. **Statement and grade (risk of bias): "the groups' different scores on the day of surgery", "day-0 scores differed somewhat".** The paper says
   "Pre-infusion baseline MADRS scores on day 0 did not differ between trial groups" (25.1 against 29.9; Results > OUTCOMES, 2nd paragraph).
   The sensitivity analysis adjusted for "a possible difference" (Results > SENSITIVITY ANALYSES). Fix: "allowing for a possible difference in the groups'
   scores on the day of surgery (25.1 against 29.9, which the authors report did not differ between the groups)". The grade note now reads "somewhat lower in the
   ketamine group (...; the authors report no difference between the groups)". New anchor [16].
2. **Plain: "so nobody could feel or see which one they got".** The anaesthetists' masking was not checked (Discussion, 10th paragraph). Fix: "so
   they could not feel or see which one they got".
3. **Plain: "in an extra check the researchers had not planned".** The paper calls it "an exploratory analysis" (Results > OUTCOMES, 3rd
   paragraph) and does not say it was unplanned. Fix: "in an extra, exploratory check".
4. **Plain: "expectations, and the care around treatment".** "The care around treatment" is the finder's lead (notes.md), not the paper. The paper
   says "extra-pharmacological effects" (Discussion, 2nd paragraph) and "non-pharmacological factors" (3rd). Fix: "and other effects besides the
   drug's own".
5. **Short: "40 depressed adults" (minor).** This breaks the person-first rule. Fix: "40 adults with depression", and "between them" dropped (29 words).
6. **Plain and how[3]: "existing heart disease" (minor).** The paper says "underlying cardiovascular comorbidities" (Discussion, 1st paragraph). Fix:
   "existing heart and blood-vessel disease".

Every figure stands: −5.82 (−13.3 to 1.64), p 0.13; −1.54 to 4.93; −6.25 to 7.89; −8.41 to 4.49; −13.3 to 2.74; 25.1 / 29.9; −12.4 / −14.7, 46 / 48%;
60 / 50%, 50 / 35%, 40%; 36.8%, kappa 0.33; 10.1 / 19.2 / 23.0 with n 16 / 10 / 12 in the text and 17 / 10 / 11 in the legend; OR 0.89; 1.9 / 4.0 days;
38 / 17 months; the death and the reoperation. The card "ketamine eased depression far more" (false) is carried: there was no detectable difference, and
its why keeps the trial's limit. Card 2, the but and the rate stand.

## cl_gen_needle_exchange_litter (w1301; Tookes 2012), 0.1.1 → 0.1.2

1. **Statement and anchor [3]: "The authors conclude that needle programmes ... do not increase the number left in public".** The paper says "These
   results suggest that NSPs are a significant means of collecting used syringes and do not increase..." (4. DISCUSSION, 1st paragraph). The abstract says "NSPs
   may help". Fix: "The authors read these results as suggesting that..." The hedge is restored in the anchor's extracted text too.

Every figure stands: 1,000 / 885 blocks; 2.4 million; 11 / 328, ×4; 44 / 371; 0.3 / 4.9; eight times; 602 / 448; 13% (8,474 / 64,259), 95% (9,845 /
10,379); 1% (718), 45% (4,689); 80% (53,143); 11 / 69%; 65 / 97%; AOR 34.2 (21.92 to 53.47); 5.0 (3.30 to 7.46); 83.8%. The cities' legal
differences, the different years and sampling methods, self-report, and "a link, not proof" are kept. The harm (65 in 100 people in San Francisco with some
improper disposal) is in the plain, a how-point and a card. Short, but, how, rate and all four cards stand.

## cl_gen_paracetamol_positive_empathy (w1301; Mischkowski 2019), 0.1.1 → 0.1.2

1. **Statement: "no research has yet looked at paracetamol use and helpful, prosocial behaviour".** This makes all research silent. The paper says "no
   research on the relationship between acetaminophen usage and reduced prosocial behavior in the USA" (Discussion, 7th paragraph). Fix: "no
   research yet on paracetamol use and reduced helpful, prosocial behaviour in the USA".
2. **Plain: "an ordinary dose of paracetamol" (minor).** The paper does not call the dose ordinary, and the wording describes an amount. The phrase came from notes.md.
   Fix: "either paracetamol or a dummy drink".

Every figure stands: 114 (48 women, 18.8 years); 59 / 55; 1 hour; F 12.38 / 11.67 / 2.44 / 2.74 with their p and ηp²; PANAS 2.53 / 2.62, p 0.545,
1.27 / 1.27, p 0.933; 31.86 + 30.09% above chance, guessing changed nothing (Fs ≤ 0.43); 7 dropouts; 35 missing scenario 2. The limits are kept: the reuse of the
2016 Study 2 data, no neutral scenarios, and self-ratings. Short, but, how, rate and both cards stand.

## cl_opi_dentists_us_england (w1302; Suda 2019), 0.1.2 → 0.1.3

1. **Statement: "US dentists prescribed hydrocodone, codeine (23.2%), oxycodone, tramadol and ... long-acting opioids, none of which English dentists
   prescribed".** Table 2 counts England's 28,082 dihydrocodeine prescriptions in its codeine row. So "none of which" contradicts the table for codeine. Fix: "English
   dentists prescribed no hydrocodone, oxycodone, tramadol or long-acting opioid (Table 2 counts their dihydrocodeine under codeine)".

Every figure stands, checked against Tables 1 and 2: 11,440,198 / 28,082; 22.3 / 0.6%, 37 times, 21.7 (13.8 to 32.1); 35.4 (25.2 to 48.7) / 0.5 (0.03
to 3.7); 58.2 (44.9 to 75.0) / 1.2 (0.2 to 5.6); 62.3 / 23.2 / 9.1 / 4.8%; 1,044,611; 0.06%, 6,425; 85%; 0.1%; about 1 in 11 is the editors' rounding.
The similar oral health and the analgesic trials are second-hand, and the answer says so. The authors' "excessive" is marked as their inference. Short,
but, how, rate and both cards stand.

## cl_opi_er_doctor_long_term (w1302; Barnett 2017), 0.1.3 → 0.1.4

1. **Statement and how[3]: similar repeat visits read "as no sign that low-intensity prescribers left pain untreated" / "a sign ... that their
   pain was not left untreated".** The authors checked revisits "for possible evidence of undertreated pain" (RESULTS, 5th paragraph). They
   read the result only as "this suggests that increased opioid prescribing did not prevent revisits" (DISCUSSION, 3rd paragraph). They do not say that the low prescribers' patients had their pain treated. Fix,
   statement: "The authors looked at repeat emergency visits as possible evidence of pain left untreated: ... similar ..., which they read as
   suggesting that more opioid prescribing did not prevent return visits". how[3]: "..., which the authors checked as a possible sign of pain left
   untreated". New anchor [12].
2. **Plain: "saw whichever doctor was on shift".** This states the authors' assumption as a fact. The paper says "patients are unlikely to choose an emergency department
   physician" (opening section, 3rd paragraph), and the plain says so two sentences later. Fix: "saw an emergency doctor".
3. **Plain: the reported harms left out.** Opioid-related hospital encounters (9.96 against 9.73%) and falls or fractures (4.56 against 4.28%) were
   higher among high prescribers' patients. The differences were small and not significant in some sensitivity analyses (RESULTS, 5th and 6th paragraphs; DISCUSSION, 5th).
   The statement gave them, but the plain did not. Fix: "Patients of high prescribers had slightly more hospital visits linked to opioids, or to falls or
   fractures, in the following year: small differences that did not hold in every check."

Every figure stands: 215,678 / 161,951; P 0.87 over 300 groups; 7.3 / 24.1%, 3.3; 1.51 / 1.16%; 1.31 (1.24 to 1.39), 1.30 (1.23 to 1.37); 1.10, 1.19;
NNH 48 if causal; 9.96 / 9.73%, 1.03 (1.00 to 1.05); 4.56 / 4.28%, 1.07 (1.03 to 1.11); 180 days, first 30 excluded; 7-day attribution. "Long-term
prescriptions, not addiction" and "a link, not proof" are kept. Short, but, rate and both cards stand.

## cl_gen_overdose_deaths_race (w1302; Han 2022), 0.1.3 → 0.1.4

1. **Grade (risk of bias): "(which, if anything, tends to undercount their deaths)".** The paper gives no direction for the misclassification: it says only "may be
   misclassified, especially for American Indian or Alaska Native people" (Discussion, 1st paragraph). Fix: the parenthesis is removed.
2. **Plain, how[3] and the card on the fentanyl page: "white men had the highest rate in 2018" at 15 to 34 (minor).** The Table gives 22.1 against 20.5 for
   American Indian or Alaska Native men, with no interval for 2018. In 2021 that group's interval is wide (35.5 to 48.4). The paper itself does not rank the 2018 rates. Fix:
   "just ahead of Native American men" in all three.

Every figure stands, checked against the Table: 61.2 (59.4 to 62.9), 60.0 (52.8 to 67.2), 40.7, 26.2, 5.0; 43.3 (41.8 to 44.8), 28.0; 30.6 / 26.6 in 2018;
12.6 / 9.4 / 9.5; 22.9 (18.4 to 27.4) / 6.6; 15 to 34: 22.1 / 20.5 / 11.0 (2018), 42.0 (35.5 to 48.4) / 29.0 / 25.5, fentanyl 30.2; women 23.5 / 11.8 /
11.2 and 34.8 / 19.7 / 21.1; men above women in every group. The editors' ratios (1.50, 1.47, 1.55, 2.0, 1.45, about 3.5) are correct. "Rates, not numbers of deaths",
provisional 2021 data and misclassification are in the but. Short, rate and the other four cards stand.

## New anchors (status ai-located, for the next check)

- cl_ket_masked_anaesthesia [16]: lii_2023, Results > OUTCOMES, 2nd paragraph. Locate words: "Pre-infusion baseline MADRS scores on day 0 did not differ between
  trial groups". Day-0 scores did not differ between the groups, as the authors report (25.1, SD 8.3, against 29.9, SD 7.0).
- cl_opi_er_doctor_long_term [12]: barnett_2017, RESULTS, 5th paragraph. Locate words: "Assessment of rates of short-term emergency department revisits for
  possible evidence of undertreated pain". Revisits were assessed as possible evidence of undertreated pain: 14- and 30-day revisits with the same
  diagnosis were similar (P>0.07).

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_ket_masked_anaesthesia | 6 (2 minor) | day-0 scores called "different" (the paper: did not differ); the finder's "care around treatment" given as the authors' reading |
| cl_gen_needle_exchange_litter | 1 | the authors' "suggest" made "conclude" |
| cl_gen_paracetamol_positive_empathy | 2 (1 minor) | "no research" on paracetamol and prosocial behaviour, where the paper says "in the USA" |
| cl_opi_dentists_us_england | 1 | "none of which" English dentists prescribed, codeine included, against Table 2 |
| cl_opi_er_doctor_long_term | 3 | equal revisits made "a sign that pain was not left untreated" (the authors: only that more prescribing did not prevent revisits) |
| cl_gen_overdose_deaths_race | 2 (1 minor) | the grade gives misclassification a direction the paper does not |

That is 15 problems in 6 answers (4 minor). 2 new anchors, 1 anchor's hedge restored, and all 6 answers bumped. 1 card changed (cl_gen_overdose_deaths_race, fentanyl page) and 1
short answer changed (cl_ket_masked_anaesthesia). No answer needs a change of direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py` on v65_w1301.json and v65_w1302.json with `--text /home/claude/v65-scratch/h29/text` found 1 new anchor in each,
0 to fix (quote exact). With `--all`, 40 + 30 anchors, 0 to fix. Schema (`schema/claim.schema.json`): 0 errors on all six. `python3 -I scripts/validate.py`:
10 hard failures, none in these answers. All 10 are `cl_opi_naloxone_risk_compensation` citing `doesimkins_2014`, whose reference and card were not yet
written: that is another writer's work in progress in `data/claims/heroin.json`.
