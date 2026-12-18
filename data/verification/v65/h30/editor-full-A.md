# h30 editor's full read, group A, 18 December 2026

I read six answers in full against each paper's PMC full text (`v65-scratch/h30/text/<reference>/pmc.txt`). Three came from writer 1351 and three from writer 1352.
For each answer I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card. I applied the fixes with `scripts/editor/apply_h30_A.py`. That script writes nothing unless every replacement matches exactly once.

- No checked anchor's extracted text, page or locator was changed, and no new anchor was needed: every added fact is carried by an existing anchor.
- No answer quotes more than 15 words, and none has more than one quotation.
- No amount, dose, timing or how-to-take appears in any question, line or card. The label amounts of van Breemen's gummies are not used anywhere.
- No answer gives medical advice, and none writes emergency steps.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_psi_shop_edibles (w1351; van Breemen 2025), 0.1.2, unchanged

No problems found. I checked every figure against Results ¶1–3 and Tables 1 and 2:
- 12 products (11 gummies and 1 chocolate); 0 of 12 contained psilocybin, including gummy 7, whose label listed it.
- Muscarine and muscimol were found in no product.
- 7 gummies and the chocolate held ingredients their labels did not list (the editors' count of 8 of 12): caffeine in gummy 3, kava compounds in gummy 2,
  cannabis compounds in gummy 4, psilocin in gummies 6 and 11 and the chocolate, and synthetic tryptamines in gummies 8 and 9.
- No active ingredient was found in gummies 1, 5, 7 and 10.
- The CDC figures (180 emergency cases, 73 hospital stays and 3 deaths, in 34 states) are marked second-hand.

The answer keeps the paper's hedges and limits:
- "Suggesting" synthetic psilocin is given as the authors' reading.
- The synthetic tryptamines are of "unknown" toxicology, and the other ingredients carry "potential" risks.
- The limits are kept: a small number of products, one city, and no data on what happened to people who ate them.

The harm is stated plainly in the plain paragraph and a how-point. All four cards are carried by the answer.

## cl_gen_antidepressant_warnings_youth (w1351; Lu 2014), 0.1.2 → 0.1.3

1. **Short answer: 32 words (over 30).** Fix: "...and hospital-treated poisonings with mind-altering medicines, a stand-in for suicide attempts, rose 22 to 34%
   above trend." (30 words.)
2. **Statement and magnitude: the "second year" figures were not dated (minor).** The authors estimate them for one quarter: "in the second year after the
   warnings (that is, in the last quarter of 2006)" (Methods > Study design and statistical analysis ¶3; anchor 2). Their 2 and 4 per 100,000, and the 77 extra
   poisonings among 2.5 million young people, are quarterly figures. Fix: "(the authors' estimate for the last quarter of 2006)" in the statement, and
   "(last quarter of 2006)" in the magnitude.
3. **Plain: the hedge on the trials behind the warnings was dropped.** The statement and how[3] keep it, but the plain said only "about twice as often". The
   paper says the trials "were never designed to estimate the risk of suicidality" and that most events "involved suicidal ideation, not suicide attempts"
   (Introduction ¶2; anchor 9). Fix: "...though those trials were not designed to measure this and most such events were thoughts, not attempts."

Every figure stands, checked against Table 2:
- Antidepressant use: −30.97 (−33.0 to −28.96), −24.29 and −14.46%; −696, −1216 and −1621 dispensings per 100,000.
- Poisonings: 21.70 (4.94 to 38.45), 33.68 (26.93 to 40.43) and 5.19 (−6.51 to 16.89)%; 2, 4 and 0.52 per 100,000.
- By sex: adolescent males 104.30 and females 1.74%; young adult females 35.94 and males 33.84%.
- 77 extra poisonings (22 and 55); poisonings by any drug 13.9% (10.0 to 17.8).
- Suicide death rates as given; positive predictive value 79.7%; about 38% of attempts; relative risk 1.95 (1.28 to 2.98).

The answer keeps that this shows a link, not cause, as the paper's own limits do ("cannot be used to make inferences about patient level outcomes"). Suicide is
stated as a finding, with no method and no advice. The doctor sentence stands only in the statement's limits. The but, how-points, rate and both cards stand.

## cl_opi_appointment_time (w1351; Neprash & Barnett 2019), 0.1.2 → 0.1.3

1. **Short answer: "Not only." stated as a finding.** The paper says only that "these findings suggest" that prescribing varies by appointment timing
   (Abstract, Conclusions and Relevance). It also warns that the results "should not be interpreted causally", since pain severity was not observed and patients seen
   later may differ (Discussion > Limitations ¶1). Fix: "Perhaps not only." (29 words.)
2. **Statement: the authors' weighing of the effect's size was given only in part (minor).** The statement said "modest, small next to the wide differences"
   but left out that the authors call the 1.3-point difference "similar in magnitude to the 0.9% absolute reduction" in first opioid prescribing nationwide from 2012
   to 2017 (Discussion ¶1; anchor 6). Fix: "...modest but similar in size to the nationwide fall in first opioid prescribing from 2012 to 2017, and small
   next to...".

Every figure stands, checked against the Results text and Tables 1 to 3:
- Sample: 678,319 appointments, 642,262 patients (61.1% women), 5,603 doctors; opioids at 4.7% of appointments overall.
- By order (Table 2): 4.03 against 5.34%, 1.3 points, 33%; Medicare 4.43 against 5.94; commercial 3.10 against 4.20.
- By lateness (Table 3): 4.45 against 5.18%, 17%.
- Other treatments: anti-inflammatory painkillers 14.3 against 14.6 (P .12) and 14.3 against 14.4 (P .52); physiotherapy 6.8 against 6.7 (P .28) and 6.8 against 6.8 (P .98).
- Patients seen later (Table 1): 58.6 against 62.5% women; 30.1 against 37.2% with no long-term illness.
- 4,459 fewer prescriptions, marked as an estimate.

The authors' fatigue and rushing reading is marked as theirs. The but, how-points, rate and both cards stand.

## cl_mph_relative_age (w1352; Holland & Sayal 2019), 0.1.2 → 0.1.3

1. **Question: 13 words (over 12).** Fix: "Are the youngest in a class more often diagnosed with ADHD?" (11 words.)
2. **Plain: "the youngest were 27% more likely to get it" gave no comparison.** The pooled risk ratio compares the youngest with the oldest in the same school year (Results ¶6;
   Fig. 2 legend). Fix: "...27% more likely to get it than the oldest."
3. **Plain: "Teachers' ratings of ADHD signs showed the age pattern" generalised from two studies (minor).** Results ¶4: "For the three studies which included
   measures of ADHD symptoms, two showed evidence", from teachers' reports. Fix: "In two of the three studies that rated ADHD signs, teachers' ratings showed
   the age pattern...".

Every figure stands:
- 20 studies, 16 of 20 positive, 17 in the meta-analyses; 14 countries (the editors' count from Table 1).
- Pooled risk ratio 1.27 (1.19 to 1.35), I² 74%; heterogeneity 91%, 97%, 95%, 98% and 97%.
- Taiwan 1.61 and 1.75; Israel 1.17; Denmark 0.91 and 1.02; Germany 1.55 (0.51 to 2.95).

Germany is counted with the higher-prescribing countries, as the paper does. The authors' reading that immature children may be misdiagnosed is given as possible
and unproven, together with their statement that ADHD is a valid diagnosis. "A pattern in groups, not proof about any one child" is kept. The short answer, but,
how-points, rate and both cards stand.

## cl_gen_serotonin_theory (w1352; Moncrieff 2023, with the reply of Jauhar 2023), 0.1.2 → 0.1.3

1. **Statement, plain and how[2]: "many" of the reply's tryptophan studies "from one group".** The reply says "a number of these studies came from the same group"
   (jauhar_2023, "A depleted account of tryptophan depletion" ¶1; anchor 10). Fix: "a number of them from the same group" (statement), "a number of those
   studies came from the same research group" (plain), "a number came from the same group" (how[2]).
2. **Plain and how[0]: "the serotonin gene".** There is no single serotonin gene. Both studies are of the serotonin transporter (SERT) gene (Abstract; Results > SERT gene
   ¶2–3). Fix: "the serotonin transporter gene" (card 2 already said so).
3. **Plain: "A 2022 review" (minor).** The statement cites the 2023 volume, and the paper's text gives no year. Fix: "A review of 17 reviews and studies".
4. **Statement limits: no sentence on medicines.** The finder's notes and this round's rules ask that a medicine paper give no advice to start, stop or change a medicine.
   The answer already says the review does not test whether antidepressants work. Fix: "This answer gives no advice on starting, stopping or changing any
   medicine, which is a decision to make with a doctor." This stands in the statement only, never in a line or card.

Every figure stands:
- 17 studies (12 + 1 + 1 + 1 + 1 + 1); 5-HIAA in spinal fluid, 19 studies.
- Plasma serotonin: β −0.26 (−0.48 to −0.03); p 0.528; 663 + 1,806 = 2,469 in the table against n = 1,869 in the abstract, a mismatch the answer flags.
- Receptor and transporter-binding studies: largest n 561 and 1,845.
- Tryptophan depletion: 566, 75, 342 and 407 people.
- Transporter gene: 115,257 and 43,165 people; OR 1.000 (p 0.994) and 1.00 (0.95 to 1.05); 0.998 (p 0.919) and 1.05 (0.91 to 1.21).
- AMSTAR-2 quality: 11 of 17 reviews met fewer than half of the criteria; 80% of the public in the surveys the review cites.
- The reply: g −1.9 (−3.02 to −0.78) and −1.06; −0.45 (−0.66 to −0.23).

The review's modified GRADE ratings are given as its own. The reply is marked as an argument whose figures are second-hand, and the status "contested" stands. The short
answer, but, how[1], how[3], rate and both cards stand.

## cl_can_daily_vs_alcohol_age (w1352; Patrick 2025), 0.1.2 → 0.1.3

1. **Grade, risk of bias: "not to reverse which is larger" stated as fact.** The paper says only that people who use substances more often are more likely to drop
   out of the survey, and that the weights lessen the effect of drop-out (Limitations and conclusions ¶1). It does not test whether drop-out could change the comparison.
   Fix: "these would tend to make both figures lower; the paper does not test whether they could change which is larger, though the gaps at 19 to 30 and 55
   to 65 are wide."

Every figure stands:
- 2023 by age, cannabis against alcohol: 10.4 against 3.6%; 7.5 against 7.8%; 5.2 against 11.4%.
- Cannabis at 19 to 30: 5.9, 8.6 and 10.4%. Alcohol at 19 to 30: 5.5, 4.8 and 3.6%.
- Cannabis at 35 to 50: 2.8, 4.3 and 7.5%. Alcohol at 35 to 50: 9.5 to 7.6%.
- 4,810, 3,328 and 3,011 people in 2023.
- The paper's own mismatches (7.6 against 7.8%, and the reversed 2013 pair) are flagged in the statement.

The paper also gives 2.8 against 4.8% at 35 to 50 in 2013 (Comparing ¶2). That alcohol figure does not fit its 9.5% in 2018, and the answer does not use it.
"How often, not how much" is kept, and so are self-report and drop-out. The plain, lines and all four cards stand.

## New anchors

None. Every fix narrows or dates wording, or restores a hedge, that an existing anchor already carries: lu_2014 anchors 2 and 9, neprash_2019 anchor 6 and
jauhar_2023 anchor 10.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_psi_shop_edibles | 0 | none |
| cl_gen_antidepressant_warnings_youth | 3 (1 minor) | the plain dropped the hedge on the trials behind the warnings (not designed to measure this, mostly thoughts); the short answer was over 30 words |
| cl_opi_appointment_time | 2 (1 minor) | short answer "Not only." stated as a finding where the paper says "suggest" and "should not be interpreted causally" |
| cl_mph_relative_age | 3 (1 minor) | 27% given with no comparison in the plain; the question was over 12 words |
| cl_gen_serotonin_theory | 4 (1 minor) | "many" of the reply's studies from one group (the reply says "a number"); "the serotonin gene"; no sentence giving no advice on medicines |
| cl_can_daily_vs_alcohol_age | 1 | the grade note stated as fact that drop-out could not reverse the comparison |

That is 13 problems in 6 answers (4 of them minor). There are no new anchors and no change to any anchor. Five answers were bumped. Changed lines: 2 short answers (Lu,
Neprash), 1 question (Holland) and 2 how-points (serotonin). No card changed, and no answer changes its direction or certainty.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1351.json and v65_w1352.json with `--text /home/claude/v65-scratch/h30/text --all`: 61 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 0 hard failures.
