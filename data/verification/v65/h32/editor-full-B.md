# h32 editor's full read, group B, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h32/text/<reference>/pmc.txt`): three from writer 1453 and three
from writer 1454. For each I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and
every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h32_B.py`, which writes nothing unless every replacement matches exactly once.

- Three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". No checked anchor's extracted text was changed.
  One anchor's locating words were moved (choi_2026, funding; see the pregnancy-testing answer).
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The doses in Simon et al.'s tables and the puff counts
  in Olmedo et al. stay out of the lines.
- No answer gives medical advice, and none gives an instruction about a pregnancy or a baby.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_can_cancer_cachexia_appetite (w1453; Simon 2022), 0.2.1 → 0.2.2

1. **Statement and plain: harms the review reports were left out, and a hedge was dropped.** The statement said only that the review "judged" side effects
   unlikely to be related. The Discussion says the very low-quality evidence "suggested" this (¶9). The Results also report that one trial (Strasser 2006)
   had more adverse events in the intervention group. They report that one non-randomized study had withdrawals due to treatment-related effects, and that
   most patients in four non-randomized studies reported side effects, cause unclear (Adverse events ¶2 and ¶4).
   Fix: "suggested", and the three harms added on a new anchor. The plain also adds the trial with more side effects. Its line about the deaths now says
   the numbers were small and the evidence too weak to draw a conclusion, which is what the paper says, in place of "too small to say what caused them".
2. **Statement (minor): the weight results named four small gains and left out the one non-randomized study that reported a loss** (Weight ¶3; anchor 4).
   Fix: "and one a loss".
3. **Grade reasoning: "three of the four trials ... found no appetite benefit over their comparison".** The text does not give Turcott 2018's own appetite
   result (only the pooled estimate and a forest plot). Fix: two trials from different teams (Jatoi 2002, Strasser 2006) had more patients reporting
   improved appetite on the comparison, and the pooled placebo trials showed no difference.

Every figure stands, checked against the Results and Tables 1 to 3:
- 10 studies; 4 trials with 647 people; 6 non-randomized studies with 157 people.
- Appetite: 297 people, −0.02 (−0.51 to 0.46), P = 0.93, I² 63%, falling to 0% in the sensitivity analysis.
- Strasser: 60%, 75% and 72%, P = 0.068. Jatoi: 3/5 against 11/14, P = 0.02 and 0.009.
- Turcott: −1.4 against −1.09 kg, P = 0.724.
- Quality of life: 545 people, −0.25 (−0.43 to −0.07), P = 0.007, I² 0%.
- Durations of 18 days to 6 months; 84 protocol violations.

The short answer, but, how-points, rate and both cards stand.

## cl_coc_brain_recovery (w1453; Connolly 2013, Hirsiger 2019), 0.3.1 → 0.3.2

1. **Statement, plain and how[0]: working memory "did not change".** The paper found no group-by-time interaction for working memory (P = .27; Results >
   Longitudinal changes ¶2; anchor 11). It did not test whether working memory changed within the group that cut down. Fix: "did not clearly improve"
   (plain, how[0]). The statement now reads "showed no difference between the groups in how it changed (P = .27)".
2. **Statement (minor): "Across the 29".** The correlations of thickness change are r(26) and r(21) (Results > Associations ¶1 and ¶2), so 28 and 23
   people with data. Fix: "Among the people who used cocaine (those with data)", and "improved attention" in place of "better attention".

Every figure stands, checked against both papers' text and tables:
- Connolly: 43 and 43 people; abstinence 0.7 to 102 weeks (mean 31.25); education 12.3 against 14.6 years.
- Connolly: crossing points of 35.6 weeks (26.4 to 44.9) and 24.2 weeks; the "inflates correlations" caveat; 7 people with heroin dependence and 3 with
  alcohol dependence.
- Hirsiger: 29 and 38 people; 6 to 53 months (mean 19); 15 who cut down and 14 who did not; 4 who stopped.
- Hirsiger: P = .018, .009 and .022; .43 to .56; .15 to .39; .00003; r = −0.33, −0.35, −0.32 and 0.36.

Both of the authors' hedges stand: that the group which cut down still had a thinner cortex, and that the cross-sectional design cannot tell whether the
differences came before abstinence. The short answer, but, rate and both cards stand.

## cl_gen_diclofenac_vultures (w1453; Green 2007, Prakash 2012), 0.2.1 → 0.2.2

1. **Short answer: "A model found diclofenac in cattle carcasses enough to explain their crash".** Green et al. modelled the oriental white-backed vulture
   alone, and sampled carcasses of all domesticated hoofed animals, not only cattle (Materials and Methods > Sampling ¶1). Fix: "Probably, for South
   Asia's vultures. A model found diclofenac in livestock carcasses enough to explain one species' crash; in India it fell to 0.15% of its 1992
   numbers." (28 words.)
2. **Statement (minor): the experiments in captive birds were described as being on vultures in general.** The experiments, cited second-hand, used
   oriental white-backed, African white-backed and Eurasian griffon vultures. "No experiments have yet been performed" on the long-billed and
   slender-billed vultures (Introduction ¶1). Fix: these are named, on a new anchor.
3. **Statement (minor): "The best estimate was that diclofenac poisoning was the sole cause".** That is the model's estimate (Step 10 ¶2). Fix: "The
   model's best estimate".

Every figure stands, checked against Green's Steps 8 to 10 and Table 5, and Prakash's Results and Table 1:
- Green: 1,848 samples at 67 sites; 10% with measurable diclofenac.
- Green: an expected decline of 80 to 83% or 98 to 99% a year, against an observed 48% (34 to 62%); P < 0.021 and > 0.10; support above 84% and above 92%.
- Prakash: 0.15% and 2.29% of the 1992 index; 78% against 91% and 32% against 38%; 205, 52 and 68 birds in western Nepal; 36% of pharmacies (second-hand).

The second-hand framing, the partial ban, the shared authors and funders, and "not a rigorous measurement" are all kept. The question, but, how-points,
rate and both cards stand.

## cl_nic_vape_aerosol_metals (w1454; Olmedo 2018), 0.2.2 → 0.2.3

1. **Statement (minor): the funding was given as "US public and charitable grants".** One funder is the Alfonso Martín Escudero Foundation, which is
   Spanish (Acknowledgments; anchor 11). Fix: "with fellowships and grants to authors from a Spanish foundation, the American Heart Association and the
   US National Institutes of Health".
2. **Plain (minor): the health effects of lead, nickel and chromium were stated as findings.** The statement and how[2] mark them as the authors'
   account of other research (Discussion ¶10; anchor 9), but the plain did not. Fix: "Other research, the authors note, shows that ...".

Every figure stands, checked against Tables 1, 2, 3 and 8 and the text:
- Medians: 2.03/68.4/233, <0.5/8.38/55.4, 0.476/14.8/40.2 and 13.1/515/426.
- Ratios 25.4, 29.5, 8.43 and 6.78; all p < 0.008 except iron (0.41).
- Detections 53, 48, 36 and 17 of 56; arsenic in 6 refill liquids.
- Shares above limits: 57%, 48% (11%), 68/46% and 14/75%; 50 against about 200 puffs.

The one-day assumption, the method not validated against filters, the authors' comparison with smoking, and the fact that nobody's lungs, absorption or
illness were measured are all kept. The short answer, but, how-points, rate and both cards stand.

## cl_gen_encampment_sweeps_housing (w1454; Hayashi 2026, Zwick 2025), 0.2.2 → 0.2.3

1. **Short answer: a figure with no comparison.** It said people "left homelessness at a lower rate", without saying lower than whom. Fix: "Not in this
   study. In Vancouver, unhoused people who use drugs and said city workers or police took their belongings or tent left homelessness at a lower rate
   than others." (30 words.)
2. **Plain: "people who said their tent had been taken [left] at an even lower rate".** The two hazard ratios come from different samples and periods.
   The 0.07 is from 154 people followed from June 2023. The 0.35 is from 235 people followed from December 2021. Their intervals overlap (0.02 to 0.20;
   0.13 to 0.94; Results ¶5, Table 2). Fix: "and people who said their tent had been taken, in a smaller group followed later, also left it at a lower rate".
3. **Fentanyl card 1: "city workers or police took tents with almost no offer of housing".** The question asked counts a tent taken, or an attempt that
   made people pack up and leave, and the offers are what participants reported (Methods > Measures ¶2). Fix: "those who said city workers or police took
   their tent or made them move almost never said housing was offered". The why now reads "people said no housing was offered".

Every figure stands, checked against Hayashi's Results, Tables 1 and 2 and Discussion, and Zwick's Table 2 and text:
- Hayashi: 235 people, 1.2 years; 171 (72.8%), 59 (25.1%) and 128 (54.5%); 55.6 per 100 person-years; 89 of 127 (70.1%); 154, 50 and 62; 119 of 121.
- Hayashi: 0.35 (0.13 to 0.94), 0.07 (0.02 to 0.20), 0.25 and 0.21, 0.73 and 0.50.
- Zwick: 50.4, 53.1, 51.2 and 49.2; 2990, 1694, 3050 and 5014; $6,583,000, $6,820,000, $7,264,000 and $8,822,000; $237,000 (3.6%) and $109,000.
- Zwick's printed range for overdose deaths after a sweep, 16.4 (18.2 to 20.2), is correctly flagged and not used.

The rate, but, how-points and the other three cards stand. One more fault in Zwick's own text, noted but not used: it says total deaths "increased
by 0.2" under housing with a medication requirement, while Table 2 gives 51.2 against 50.4.

## cl_gen_pregnancy_drug_testing_race (w1454; Choi 2026, Schoneich 2023), 0.2.2 → 0.2.3

1. **Funding: the anchor's locating words were the abstract's sample-size sentence.** The checker therefore found no funder (the "Known" note). The PMC
   text has a funding section: "This work was supported by the National Institutes of Health (NIH) National Institute on Drug Abuse (NIDA) under a K-Award
   (K01DA063748)" (Back matter > Funding ¶1). Its anchor (index 13) already says exactly this. Fix: the funding sentence stays in the statement, and the
   anchor's `locate` now points at the funding paragraph ("supported by the National Institutes of Health (NIH) National Institute on Drug Abuse"). Its
   extracted text was not changed, and `located_by` records the move. The anchor check now finds it ("quote exact").
2. **Statement, plain, rate and grade notes: "tested more often" where the papers measured how many were tested.** The papers give a share of people
   tested: the risk ratio, and 7.3 against 1.9 in 100. Fix: "more likely to be (drug-)tested" in the statement's first sentence, the rate and two grade
   notes. The plain's "about four times as often" becomes "about four times as likely to be tested".
3. **Plain: "Black babies' [tests were] more often [positive] for cannabis only".** The 67.2% against 51.8% is any THC (Results ¶8). Only the overall
   43.2% is THC only. Fix: "more often for cannabis" (how[1] already said so).
4. **Short answer: answered beside the question.** The question asks whether testing happens only when there are signs. "Testing was not even" plus the
   crude pooled ratio does not answer it, because a crude ratio could reflect different risks. The direct answer is the Michigan gap, which remained after
   allowing for recorded diagnoses and prenatal test results. Fix: "Not by recorded signs alone. Black pregnant women and babies were about 2.6 times as
   likely to be tested as white ones; one hospital's gap remained after recorded risks." (29 words.) The plain's opening now says the same.
5. **Statement (minor): a limit the authors name was missing.** The sensitivity analyses could not entirely exclude "residual overlap" between pooled
   datasets (Results > Meta-analysis results ¶2). Fix: added to the limits, on a new anchor.

Every figure stands, checked against Choi's Results, Table 1 and Limitations, and Schoneich's Results and Table 2:
- Choi: 16 studies, 6 pooled, more than 50,000 people; 2.58 (2.03 to 3.29); prediction interval 1.11 to 6.01.
- Schoneich: 26,366 births; 1,237 (4.7%); 207/2,870 against 335/17,564.
- Schoneich: 2.4%, 32.2% and 76.8%; 2.72 and 1.31 (1.04 to 1.66).
- Schoneich: 153/693 against 29/308; 207/308 against 359/693; 471/1,090 (43.2%); 248/360 against 366/728.

The authors' reading of the gap as bias is kept as theirs, and the unrecorded reasons for testing are kept as a limit. The but, the how-points and all
four cards stand.

## New anchors

- `cl_can_cancer_cachexia_appetite`, simon_2022: Results > Secondary outcomes > Adverse events, 2nd and 4th paragraphs. Locate: "reported more AEs in the
  intervention compared with the control group". Content: more adverse events on the intervention in one trial; withdrawals for treatment-related
  effects in one non-randomized study; side effects in most patients in four, cause unclear. Qualifies.
- `cl_gen_diclofenac_vultures`, green_2007: Introduction, 1st paragraph. Locate: "though no experiments have yet been performed on them to check this".
  Content: the long-billed and slender-billed vultures are likely susceptible but untested. Qualifies.
- `cl_gen_pregnancy_drug_testing_race`, choi_2026: Results > Meta-analysis results, 2nd paragraph. Locate: "although the possibility of residual overlap
  cannot be entirely excluded". Content: possible residual overlap between pooled datasets. Qualifies.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_can_cancer_cachexia_appetite | 3 (1 minor) | harms the review reports left out (more adverse events in one trial; withdrawals; side effects in four studies) and "suggested" dropped |
| cl_coc_brain_recovery | 2 (1 minor) | working memory "did not change" where the paper found only no difference between groups |
| cl_gen_diclofenac_vultures | 3 (2 minor) | short answer: one species' modelled crash stated for South Asia's vultures in general |
| cl_nic_vape_aerosol_metals | 2 (both minor) | other research's health effects stated as findings in the plain |
| cl_gen_encampment_sweeps_housing | 3 | a cross-sample comparison of hazard ratios ("even lower"); a short answer with no comparison |
| cl_gen_pregnancy_drug_testing_race | 5 (1 minor) | the short answer missed the question; "cannabis only" for any THC; "more often" for more likely; the funding anchor pointed at the wrong sentence |

That is 18 problems in 6 answers (6 of them minor), with 3 new anchors and no change to any checked anchor's extracted text. No certainty, status or
direction changed.
- Changed lines: 3 short answers (vultures, sweeps, pregnancy testing), 1 how-point (cocaine how[0]) and 1 rate (pregnancy testing).
- Changed cards: 1 (sweeps, fentanyl card 1).

Checks:
- `scripts/editor/v65_anchorcheck.py` with `--all` and `--text /home/claude/v65-scratch/h32/text`: 46 anchors on v65_w1453.json and 42 on
  v65_w1454.json, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 15 hard failures, all of them the known one (cl_ghb_drink_spiking points to sc_dalaker_2024, a card in `_incoming`
  that is merged at publishing).
