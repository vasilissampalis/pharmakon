# h31 editor's full read, group C, 18 December 2026

I read six answers in full (writers 1405 and 1406) against each paper's PMC full text (`v65-scratch/h31/text/<reference>/pmc.txt`). For each I
checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card.
The fixes were applied by `scripts/editor/apply_h31_C.py`, which writes nothing unless every replacement matches exactly once.

- Three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read C)". One checked anchor's hedge was restored
  (walker_2018, anchor 6), and one checked anchor's count was written as the paper prints it (conner_2021, anchor 4: 93 742). No other anchor changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The cash and prize sums in the cash and lottery answers are
  study conditions in money, not drug amounts.
- No answer gives medical advice. The ADHD answer reports what was found and gives no advice to start or stop a medicine.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_coc_crack_sentences_deterrence (w1405; Walker 2018), 0.1.2 → 0.1.3

1. **Statement and anchor 6: a hedge dropped.** "The authors conclude ... that use moved alongside the laws". The paper says "Our findings suggest
   that drug use trends shifted alongside, rather than in direct response to" the laws (Discussion, 2nd paragraph). Fix: "and write that their
   findings suggest use moved alongside the laws". The same hedge was restored in anchor 6.
2. **Plain: "The authors conclude the sentences did not shape how many people used."** That says more than the paper. The paper finds "no evidence"
   of deterrence, and its own limits say it cannot rule out other explanations. The answer's grade reasoning also says this is not proof of no effect.
   Fix: "The authors found no sign that the harsher sentences deterred use."
3. **how[1]: powder cocaine called untargeted, and "fell too".** Powder cocaine was covered by the law. The old wording could be read as saying the law
   did not target it, and "too" implied that crack fell. Crack showed no clear fall (OR 0.72, SE 0.153; Table 2). Fix: "Afterwards, powder cocaine use
   fell, and so did misuse of prescription sedatives, which the law did not target; these changes did not clearly differ from crack's."
4. **how[3]: an adjusted odds ratio given as "more often".** The 2.59 is an adjusted odds ratio (Results, 2nd paragraph). Fix: "had higher odds than
   white people of reporting crack use".

Every figure stands, checked against Table 2 and the Results text: 21,296 and 130,574; 0.85, 0.83 and 0.84; 0.72 (0.153), 0.59 (0.080) and 0.42 (0.078);
Z-test P values 0.42, 0.05 and 0.13; 0.75 (0.167), 0.81 (0.074) and 1.00 (0.091); 1% and less than 0.05%; 2.59 (0.54) and 2.58. The editors' interval
0.47 to 1.09 is right. The short answer, but, rate and both cards stand.

## cl_mph_teen_stimulants_cocaine_meth (w1405; McCabe 2023), 0.1.1 → 0.1.2

1. **Question: answered beside the point.** "Do teenagers on ADHD stimulants grow up to use cocaine or meth?" Some do (6.25 in 100 treated teens
   reported past-year use). The study measured whether they were more likely to than classmates. Fix: "Do ADHD stimulants make teens more likely to
   use cocaine or meth?" (12 words). The short answer "Not clearly" now answers it.
2. **Statement and magnitude: the paper's own significance bar was missing.** The paper "only considers results at 2-sided α ≤ .001 as statistically
   significant" (Methods > Statistical Analysis, 1st paragraph). The statement gave the misuse result for past-year use (1.93, 1.19 to 3.13) beside the
   2.64 for starting use, as if both counted. Editors' calculation from the printed intervals: P is about .0004 for the 2.64 and about .008 for the
   1.93, so only the 2.64 meets the paper's bar. Fix: this is added to the statement and the magnitude (new anchor 7). The writer's report says it was stated,
   but it was not in the answer.
3. **Plain: "against about 4 in 100 of classmates" (minor).** The comparison group is classmates who had neither taken nor been prescribed stimulants
   (Table 3). Fix: the group is named.

Every figure stands, checked against Tables 2 and 3: 5,034; 55.3%; 10.2, 6.4, 3.8, 14.6 and 75.2%; 1.51 (0.63 to 3.67) and 1.06 (0.33 to 3.46);
6.25 and 4.19; 0.79 (0.40 to 1.54), 0.59 (0.22 to 1.59) and 1.00 (0.35 to 2.85); 19.81 and 3.53; 2.64 (1.54 to 4.55); 0.86 and 0.65 (0.22 to 1.93).
The authors' "potential protective effect" stays as their reading, which was not tested. The short answer, but, how-points, rate and all eight cards
stand. The misuse cards rest on the 2.64, which meets the paper's bar.

## cl_alc_rideshare_crashes_binges (w1405; Conner 2021, Burtch 2021), 0.2.0 → 0.2.1

1. **Statement: a null result of the same study was left out.** The paper's second measure of rideshare use found nothing. "Poisson regression did
   not demonstrate a significant correlation between Google Trends searches" for Uber and Lyft and crash injuries. The authors say the
   search data "lacked statistical power" (Results > Google Trends Regression Results, 1st paragraph; Discussion, 2nd paragraph). Fix: this is added
   beside the Uber-volume finding (new anchor 16).
2. **Plain: "Partly, and not only that."** That opening reads as if Uber partly made nights safer. Neither study can show cause, and the answer's
   own last sentence says so. Fix: "The answer is mixed."
3. **Plain and short: "rose about 4%" with no unit.** Readers could take this as 4 percentage points. The rise was 0.71 percentage points, which the
   authors call "a 4% relative increase" (Results > Statistical Analysis, 1st paragraph; Table 2). Fix: the plain says "rose slightly ... (by 0.7
   percentage points, about 4% of its level)". The short answer says "rose slightly" (29 words). The how-point already said "a relative rise".
4. **Anchor 4: format only.** "93,742" is written "93 742", as the paper prints it, so that the number check finds it. The meaning does not change.

Every figure stands: 23 491; 0.26 to 0.21 an hour (−23.8%); IRR 0.33 (0.17 to 0.67); 866 to 529 (38.9%); 22.5 to 19.0 a day; 0.72 (0.70 to 0.74);
0.76 (0.71 to 0.80) in the Results against 0.76 (0.73 to 0.78) in the abstract, where the answer follows the Results; Burtch Table 2 (0.61, −1.10,
0.71, −0.12) and Table 3; and the means of 56.12 and 17.23%. The but, how-points, rate and both cards stand.

## cl_alc_bihar_ban (w1406; Chakrabarti 2024), 0.1.2 → 0.1.3

1. **Question and short answer.** "Do bans on alcohol never work?" is not how people ask, and its answer "Not always." was a double negative that
   reads as "they sometimes fail". Fix: q "Do alcohol bans ever actually work?". Short: "Partly, in one state. After Bihar, India, banned alcohol,
   men's reported weekly drinking fell from 15 to 8 in 100, unlike nearby states; wives reported less emotional and sexual violence." (30 words.)
   The plain's opening question was changed to match.
2. **how[1]: the falls in violence were given without their comparison.** The 4.8 and 5.5 points are differences-in-differences against the neighbouring
   states (Results > Intimate partner violence, 1st paragraph). Fix: "Compared with the neighbouring states, ... fell about 5 points more ... about 5.5
   points more".

Every figure stands, checked against Results ¶1 to 6 and the Discussion: 15.0 to 7.8% and 10.3 to 10.4%; −7.3 and −7.1 points; −5.6 and −5.5; +4.0
(p = 0.004, not significant in the triple-difference model); −4.8 and −5.5; −1.3 and −0.4; −1.0 and −2.5 (p = 0.017); 2.4, 1.8 and 2.1 million, marked as a
calculation; over 375 million US dollars. The harms the authors name, and their refusal to recommend bans, are kept in the statement, plain, but and a
how-point. The rate and both cards stand.

## cl_gen_cash_families_drink_drugs (w1406; Yoo 2022, Steedle 2026), 0.2.2 → 0.2.3

1. **Statement: the abstract's range of effect sizes, which the table contradicts.** "every difference was small and not statistically significant
   (effect sizes from −0.067 to +0.072)". Table 2, Panel A gives 0.127 for weekly alcohol spending in the pre-pandemic sample (1.174 dollars, SE 0.914;
   adjusted p 0.395). That is still small and not significant, but it lies outside the abstract's range. Fix: "−0.067 to +0.127 standard deviations in the
   paper's Table 2, where the abstract gives −0.067 to +0.072". The magnitude now gives the cell (new anchor 15).
2. **Question: "spend" answered beside the point.** Families in both groups did spend some money on alcohol and cigarettes (a base of 43.32 dollars a
   month). The myth, and the plain's own question, is that they "blow" cash handouts on drink and drugs. Fix: q "Do poor families blow cash handouts on drink,
   cigarettes and drugs?"
3. **Short: "reported no more drinking ... nor more spending".** The differences were small and not significant, and the authors say "null results are
   not evidence of no effects" (Discussion, 2nd paragraph). Fix: "did not report clearly more drinking, smoking or opioid use, or spending on alcohol or
   tobacco" (30 words).
4. **Grade reasoning: one certainty for two designs (minor).** "Moderate" is the trial's certainty. Alaska's interrupted time series is not
   randomised. Fix: the reasoning now says that the certainty given is the trial's, and that the Alaska finding on its own would start low.

Every other figure stands: 1,000 mothers (400 and 600); 931, 597 and 930; 0.057 (0.118), −0.031 (0.025), 0.668 (0.705), −0.296 (1.204); 1.71 dollars on a
base of 43.32, under 1%; 18.11 dollars (6%); the marginal 1.544 (0.802), Westfall-Young adjusted p 0.103; 36 556 injuries and 43 170 deaths; −0.0002 and 0.0015
per 10 000. The police reports in Alaska are marked second-hand. The but, how-points, rate and all six cards stand.

## cl_alc_lottery_habits (w1406; Östling 2020), 0.2.2 → 0.2.3

1. **Plain and how[2]: "rule out all but very small effects".** The paper's intervals rule out "a coefficient greater than 0.05 SD units per $100 000
   won" (Results > Primary Outcome Estimates, 1st paragraph). For the largest prizes, more than ten times that sum, the bound is not "very small". Fix:
   "rule out more than small effects for each 100,000 dollars won".
2. **Short: "Not in Sweden."** The study was of Swedish lottery players, not of Sweden as a whole. Fix: "Not among Swedish players. Of 3,344 lottery
   players ..." (26 words).
3. **Nicotine card 2: it led with the expected finding, not the surprise.** The card said "those with higher ordinary incomes tended to smoke less",
   which a reader would guess. Fix: "In Swedish lottery players, a bigger win was not linked to smoking, though higher ordinary income went with smoking
   less." The answer is still true, and the why stands.

Every figure stands, checked against Tables 1 and 2 and the Results: 4,820, 3,344 (69%); age 48 and 60; 5 to 22 years, about 10 on average; −0.006
(−0.038 to 0.026), 0.003 (−0.027 to 0.033), 0.001, −0.007, 0.013 and −0.003; the bound of 0.05 SD; 500,000 dollars; 5996 dollars a year. The weak income
link with drinking, which reverses at the dependence cut-off, is kept. The but, other how-points, rate and the other three cards stand.

## New anchors

- cl_mph_teen_stimulants_cocaine_meth [7], mccabe_2023, "Methods > Statistical Analysis, 1st paragraph": the α ≤ .001 threshold, with the editors'
  calculation of P for 2.64 and 1.93 (qualifies).
- cl_alc_rideshare_crashes_binges [16], conner_2021, "Results > Google Trends Regression Results, 1st paragraph; Discussion, 2nd paragraph": no
  significant link between Google searches for Uber and Lyft and crash injuries; the search data lacked power (qualifies).
- cl_gen_cash_families_drink_drugs [15], yoo_2022, "Table 2, Panel A (pre-pandemic sample), column 'Alcohol (dollars)'; Abstract, Results": effect size
  0.127, not significant, against the abstract's −0.067 to +0.072 (qualifies).

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_coc_crack_sentences_deterrence | 4 | the plain said the sentences "did not shape" use, where the paper finds no evidence of deterrence; the authors' "suggest" was dropped |
| cl_mph_teen_stimulants_cocaine_meth | 3 (1 minor) | the paper's α ≤ .001 bar was missing, and by it the misuse result for past-year use (1.93) is not significant; the question was answered beside the point |
| cl_alc_rideshare_crashes_binges | 4 (1 format) | the study's null Google Trends result was left out; "rose about 4%" had no unit; the plain opened with "Partly" |
| cl_alc_bihar_ban | 2 | a double-negative question and short answer; the violence falls were given with no comparison |
| cl_gen_cash_families_drink_drugs | 4 (1 minor) | the abstract's range of effect sizes, which Table 2 contradicts (0.127); "no more" for non-significant small differences |
| cl_alc_lottery_habits | 3 | "rule out all but very small effects", where the paper's bound is per 100,000 dollars won |

That is 20 problems in 6 answers (2 minor, 1 format only). There are 3 new anchors. In checked anchors, one hedge was restored and one count reformatted.
All six answers were bumped. Changed lines: 3 questions (McCabe, Bihar, Yoo/Steedle), 4 short answers (Conner/Burtch,
Bihar, Yoo/Steedle, Östling) and 4 how-points (Walker 2, Bihar 1, Östling 1). One card changed (the Östling nicotine card). No answer changes its direction,
relation or certainty.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1405.json and v65_w1406.json with `--text /home/claude/v65-scratch/h31/text --all`: 73 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 20 hard failures, none in these answers. All 20 are in `cl_gen_drug_busts_overdoses` (reference kral_2025 and its
  study card not yet on file). That answer is another full-read group's uncommitted work in `data/claims/general.json` (writer 1401). These six answers have 0
  hard failures.
