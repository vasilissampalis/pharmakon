# h31 editor's full read, group E, 18 December 2026

I read four answers in full against each paper's PMC full text (`v65-scratch/h31/text/<reference>/pmc.txt`): three from writer 1409 and one from writer 1410.
For each answer I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card.
I applied the fixes with `scripts/editor/apply_h31_E.py`, which writes nothing unless every replacement matches exactly once.

- No checked anchor's extracted text, page or locator was changed. Three new anchors were added (listed below).
- No answer quotes more than 15 words, and none has more than one quotation.
- No amount, dose, timing or how-to-take appears in any question, line or card. The bee study's concentrations stand only in the statement, as study conditions.
- No answer gives advice on a medicine or a pregnancy. The doctor-or-midwife sentence of the opioid answer stands only in its statement. No emergency steps are written.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_opi_pregnancy_school_skills (w1409; Trønnes 2022), 0.2.1 → 0.2.2

1. **Better-off families stated as a fact (statement, plain, population, grade note, rate line).** The paper says only that "generalizability may be limited to families
   that are above average in socioeconomic resources", with a "potential self-selection bias" (Discussion > Limitations ¶1; anchor 8). It also says 41% "of the
   pregnancies", not of invited women (Methods > Data Sources ¶2). Fixes: the statement now reads "women took part in 41% of the pregnancies invited, so, the authors write,
   the findings may apply mainly to families above average in resources". The plain and rate line now say "probably better off than average", and the grade note says "possibly healthier".
2. **Two limits that would hide a difference were missing, in an answer whose finding is "no difference".** The paper says misclassification "could have biased our
   results toward the null", and that exempted children (3% to 5% nationally) may have led to "underestimations in the associations" (Limitations ¶1; anchor 8).
   Fix: both were added to the statement's limits.
3. **Imprecision note: "lower bounds −0.16 to −0.17 SD" (minor).** In Table 2 the English lower bound is −0.13. Fix: "−0.13 to −0.17 SD".

Every figure stands, checked against Table 2 and Table 3: 64,256 children of 54,568 mothers; 1,483 exposed (2.3%); 731 and 62,042 in the reference groups; 90.5% codeine
with paracetamol; 937 of 1,483 (63.2%) in one span; every weighted β and interval in the statement and magnitude; −0.13 SD and an odds ratio of 1.3; the second-hand
hazard ratios 1.60 and 1.22 to 1.70. The short answer, but, how-points and both cards stand.

## cl_can_legal_sales_work_injuries (w1409; Li 2024b), 0.1.1 → 0.1.2

1. **Short answer and card 1 read the difference-in-differences estimate as one state against another.** They said injuries were "about 10% higher than in states without
   such laws", or that the states "had about 10% more" injuries. The model compares the change after a law with states and years without one, adjusting for state and year (Methods ¶2;
   Table note a). Fix: short answer: "after recreational cannabis shops opened, workplace injuries among 20- to 34-year-olds rose about 10%, set against states without such
   laws" (28 words). The card was reworded the same way.
2. **"Fewer workers' compensation claims" among older workers (minor).** The paper's words are a "decline in workers' compensation benefit receipt" (Discussion ¶1;
   anchor 5). Fix: "less receipt of workers' compensation benefits" in the statement, and "fewer older workers receiving injury compensation" in the plain and how[2].
3. **Imprecision note: "from about 1%" (minor).** e^0.006 − 1 is 0.6%. Fix: "from under 1%".

Every figure stands, checked against the Table: 632 state-years; 13 and 10 states; 12.9, 9.6, 8.4, 11.9 and 10.0% with their βs, intervals and P values; laws without sales
were not clearly linked in the full model and were linked in the partial one. Cannabis use was not measured, and the answer says so everywhere. The but, other how-points,
rate and card 2 stand.

## cl_gen_youth_programme_at_risk (w1409; Wiggins 2009), 0.1.3 → 0.1.4

1. **Grade note, risk of bias: wrong denominators at 18 months.** The note said "566 of 1,637", but only the first two yearly cohorts could take the 18-month follow-up.
   Table 2 gives 566 of the 1,333 who completed baseline in years 1 and 2, and 338 in the comparison group (Methods ¶3; anchors 2 and 13). Fix: the note now says so, as the statement already did.
2. **A harm the authors list was left out.** Young women in the programme more often reported temporary school exclusion at about 9 months: 97/294 (33%) against 31/211
   (15%), adjusted OR 3.65 (1.16 to 11.43). There was no difference at 18 months (Results ¶4; Table 5). The Discussion ¶1 counts it among the young women's
   adverse outcomes. Fix: added to the statement (new anchor 14).
3. **Limits: only the reasons that could make the programme look worse were given (minor).** The authors add that other limits "are likely to have biased the evaluation
   towards overestimating the benefits": sites that won their tenders, self-reports, and more questionnaires from those who spent longer in the programme (Strengths and weaknesses ¶3).
   Fix: added to the limits (new anchor 15).
4. **Cannabis card 2 tied the peer speculation to cannabis use (minor).** The authors give the peer and labelling ideas as possible reasons for the "unexpected sexual health outcomes"
   (Meaning of the study ¶3–4), not for cannabis. Fix, statement: "Authors of an English study suggest that a youth programme grouping teens judged at risk may have put
   them among riskier peers." The why now says this is offered, untested, for the programme's worse results, mainly more pregnancies among young women.

Every figure stands, checked against Tables 2 to 5: 2,724 young people (1,637 and 1,087); 54 sites; 173 hours over 40 weeks; drunkenness 216/557 against 109/337 (1.07; weighted 1.20);
cannabis 88/556 against 38/338 (1.44; weighted 1.97); pregnancy 38/244 against 13/202 (2.68, 3.55, 5.48); young men 37/348 against 17/160 (0.86); sex before 16, 127/220 against
60/180 (2.53); expecting to be a parent, 131/390 against 66/278 (1.61); truancy 341/730 against 119/409 (2.13). The short answer, but, how-points, rate and the other five cards stand.

## cl_nic_bees_neonicotinoids (w1410; Arce 2018), 0.2.2 → 0.2.3

1. **Statement: "Bees did not steer clear of the pesticide:" was followed by evidence that they first did.** The tagged foragers favoured untreated food at first, which the
   authors read as "an initial aversion" (Results > Foraging visits ¶2; Discussion ¶1: bumblebees "avoid 2 ppb and 11 ppb thiamethoxam when first applied"). Fix: "Bees
   did not learn to steer clear of the pesticide." The authors' "initial aversion" was added after the 41.99% (in the claim and in the lines' copy of the statement).
2. **The study's "why" gave only one of the authors' two possibilities (minor).** The authors also "cannot rule out" detection by chemoreceptors elsewhere on the body, such as the
   antennae or feet (Discussion ¶3). Fix: added to the statement (new anchor 8) and to how[3] ("or that bees sense them some other way").
3. **Plain: "More pesticide reached the colonies" with no comparison.** The paper: "higher than would be expected if foraging had been random" (Discussion ¶4; anchor 6).
   Fix: "than random foraging would bring".
4. **Rate line: "too few to judge how big the shift is".** That is not the grade's reason. The grade lowers imprecision because the intervals sit in figures and supplements that were not read.
   The text's tests are clear (P < 0.001). Fix: "Very low: one experiment with 10 bumblebee colonies, and the paper's text gives no ranges for the size of the shift. ..." (40 words).

Every figure stands, checked against the Results: 10 colonies; 9,542 visits; 7.64, 7.53 and 6.39 ml at the start; 0.05, 0.45 and 0.34 ml a day; 8.49, 10.85 and 10.66 ml, which is 28% and 26%;
36.8, 35.49 and 27.9% to 28.49, 33.6 and 37.94%; foragers 41.99, 27.03 and 35.26% to 27.93, 37.46 and 36.11%. The short answer, but, other how-points and both cards stand.

## New anchors

- cl_gen_youth_programme_at_risk[14], wiggins_2009: Results, 4th paragraph; Table 5, row 'Temporary school exclusion in previous 6 months' (first follow-up), young women
  (young women's temporary exclusion 33% against 15%, adjusted OR 3.65; none at follow-up 2). Supports.
- cl_gen_youth_programme_at_risk[15], wiggins_2009: Discussion > Strengths and weaknesses of the study, 3rd paragraph (other limits likely to overestimate the
  programme's benefits). Qualifies.
- cl_nic_bees_neonicotinoids[8], arce_2018: Discussion, 3rd paragraph (detection by chemoreceptors on other parts of the body not ruled out). Qualifies.

All three are `ai-located`, located by "AI reader (v65 editor's full read E)", and need a second reader.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_opi_pregnancy_school_skills | 3 (1 minor) | two limits that would hide a difference (misreporting towards the null, exempted children) were missing from a "no difference" answer; "better-off families" was stated as a fact |
| cl_can_legal_sales_work_injuries | 3 (2 minor) | the short answer and a card read the difference-in-differences estimate as states with shops having 10% more injuries than other states |
| cl_gen_youth_programme_at_risk | 4 (2 minor) | the 18-month denominators in the grade note (566 of 1,637, where the right figure is 566 of 1,333); young women's higher school exclusion was left out |
| cl_nic_bees_neonicotinoids | 4 (1 minor) | the statement said bees "did not steer clear" just before reporting the foragers' initial aversion |

That is 14 problems in 4 answers (6 of them minor). There are 3 new anchors, and no change to any checked anchor. All four answers were bumped. Changed lines: 1 short answer (Li),
2 rate lines (Trønnes, Arce) and 2 how-points (Li, Arce). The bee lines' statement copy changed too. 2 cards changed (Li card 1; Wiggins cannabis card 2). No answer changes
its direction, relation or certainty.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1409.json and v65_w1410.json with `--text /home/claude/v65-scratch/h31/text --all`: 41 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all four answers.
- `python3 -I scripts/validate.py`: 20 hard failures, none of them in these answers. All 20 are cl_gen_drug_busts_overdoses citing kral_2025 and sc_kral_2025,
  another writer's answer whose reference and study card are not yet in the repository.
