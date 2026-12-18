# h30 editor's full read, group C, 18 December 2026

Six answers (writers 1355 and 1356), each read in full against its paper's PMC full text (`v65-scratch/h30/text/<reference>/pmc.txt`):
statement, plain, study fields, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. Fixes applied
by `scripts/editor/apply_h30_C.py` (every replacement must match once, or nothing is written). No checked anchor's extracted text was changed;
one new anchor. No amount, dose or how-to-take in any question, line or card; no quotation in any line or card. Medicines (reboxetine,
gabapentinoids, antidepressants): findings only, no advice; Stone's "weighed ... jointly by patients and their care providers" stays as the
authors' words in the statement. griffith_2024's erratum (Figure 3 P value, .69) touches nothing used.

## cl_benzo_fish_pollution (w1355; Brand 2024, Hellstrom 2016), 0.3.0 → 0.3.1

1. **statement: "In the newer, larger one" (minor).** Brand released 90 trout (plus 41 in the uptake check); Hellstrom used about 200 salmon
   in the laboratory and 200 in the stream (Methods > Laboratory study; Field-based migration assay). Brand calls itself "large" for its natural
   lake setting. Fix: "In the newer one, a field experiment in a natural river and lake system".
2. **statement: laboratory difference "gone by 60 to 70 hours" (minor).** Results > Downstream migration intensity: not significant in the last
   10 h (P = 0.53). Fix: "no longer clear at 60 to 70 hours".

Every figure stands (90; 30/30/30; 0.73, 0.82, 0.87 with 21/24/27 fish; 0.47, 0.76, 0.68 with 9/18/19 fish; 9 of 30 checked: the 18 fish
never detected anywhere are exactly those missed at the first receiver; 46.32/47.68/54.57 days; 3.81/3.63/3.26 km; 1.46/3.96/3.30 days;
71% and 39%; P < 0.01 and 0.014). The predation reading is the authors' surmise, kept apart from the three scenarios they cannot tell apart.
Short, but, how, rate and both cards stand.

## cl_can_covid_outcomes (w1355; Griffith 2024), 0.2.2 → 0.2.3

1. **short: "more often hospitalized and in intensive care".** The finding is the adjusted odds (ICU 1.27); the crude shares barely differ
   (6.8% against 6.5%, Table 1). Fix: "No sign of it. In 72,501 US COVID-19 patients, recorded cannabis use went with higher odds of hospital
   and intensive care admission, after allowances, and no clear difference in deaths." (30 words)
2. **statement and nicotine card 2 why: the odds of death "as high" in people who had quit as in people still smoking (a null comparison
   stated as equality).** Results > Comparing Current and Former Smoking: current against former, mortality OR 0.99 (0.86 to 1.14), P = .87
   (anchor 8). Fix: "no clear difference in the odds of death between people who still smoked and people who had quit (0.99, 0.86 to
   1.14)"; card why: "not clearly different from those of people still smoking".
3. **magnitude: stray ".;" (form only).** Fixed.

Every figure stands against Tables 1 and 2 (72,501; 7,060 (9.7%); 1.80, 1.27, 0.97 with intervals, P = .69; 5,749/81.4%, 182/2.6%,
45,257/69.2%, 2,535/3.9%; 1.72/1.22/1.37 and 1.27/1.25/1.42; 70.4%). The authors' "independent risk factor" is not taken over; detection
bias, crude yes-or-no measure and the care-seeking sample are kept. But, how, rate and the other three cards stand.

## cl_gen_antidepressant_response (w1355; Stone 2022), 0.2.2 → 0.2.3

1. **statement: functional unblinding given as a limit without the authors' counter-evidence (minor).** Discussion > Strengths and
   limitations, 3rd paragraph: the shifts or extra response modes expected if unblinding drove the effect "were not seen" (anchor 6).
   Fix: "..., though the authors report that the response patterns it would be expected to produce were not seen".

Every figure stands (232; 73,388; 41,790/47,243 and 20,376/24,150; 9.8, 8.0, 1.75 (1.63 to 1.86); 16, 8.9, 1.7; 24.5/9.6, OR 3.07;
12.2/21.5; 63.3/68.9; NNT 6.7 and 10.8; 1.1 to 2.5 points; 1.82 and 0.71). "About 15%" is the authors' reading from the model, so labelled;
the abstract's "12.2.%" is a print slip. "It does not show that antidepressants do not work" stays. Short, but, how, rate and both cards
stand (the rate line's "may have guessed" stays a limit, the authors' counter-point being in the statement).

## cl_gen_reboxetine_hidden_trials (w1356; Eyding 2010), 0.3.0 → 0.3.1

1. **general card 1 why: "With all 13 trials counted, reboxetine was not clearly better than a dummy pill."** Only 8 of the 13 trials had a
   placebo arm (Results > Study selection, 4th paragraph: 3 placebo-controlled, 5 with both). Fix: "With all its trials against a dummy pill
   counted, published or not, reboxetine was not clearly better."
2. **population: "trials completed from 1990 to 2003" (minor).** Table 1 dates trial 014 only "Before 1996". Fix: "completed up to 2003".

Every figure stands (13; 4,098; 3,033 (74%); 1,946/2,256 (86%); 1,760/2,641 (67%); OR 1.17, I² 67.3%, 1.24, 0.80 and 0.80, 2.14, 2.21,
1.79; 99 to 115% and 19 to 23%; trial 043, 24 weeks). The abstract's "ineffective and potentially harmful" is not taken over; the outpatient
and inpatient split, the SSRI underdosing and "does not show that approved medicines in general do not work" are kept. Short, but, how,
rate and card 2 stand.

## cl_gen_gabapentinoids_back_pain (w1356; Shanthanna 2017), 0.2.2 → 0.2.3

1. **statement: the potential for misuse the authors name was left out (a harm).** Discussion, 3rd paragraph: "associated with significant
   adverse effects, cost [13], and potential for misuse [34, 49]"; Introduction, 1st paragraph: NHS advisory guidance on the risk of misuse.
   Fix: added as second-hand after "No deaths or hospital stays were reported"; new anchor [10].
2. **plain: "only eight small trials" (minor).** The largest, Baron et al., had 313 people (Table 3: 154 and 159). Fix: "only eight trials,
   most of them small and of different kinds".

Every figure stands (1,385; 8 included, 6 pooled; 185 and 332; 0.22 (−0.51 to 0.07); 0.42 (0.20 to 0.64); RR 1.99, 1.85, 3.34, 5.72, 2.70;
14/13/16/15/9% and NNH 7/8/6/6/11; 46% and 53%; 75%). The editors' note on Table 2's impossible "850 more per 1,000" is right (the text's
absolute increases are used). Short, but, how, rate and both cards stand.

## cl_can_sleep_midlife_actigraphy (w1356; Vu 2026), 0.1.2 → 0.1.3

1. **plain: "people rated their sleep the same whatever their weed use" (minor).** No association was found (Table 3, OR 1.01, 0.98 to
   1.04), which is not sameness. Fix: "people's ratings of their own sleep showed no link with their weed use".

Every figure stands against Tables 1 to 3 (5,115; 1,285 − 19 = 1,266; 891, 1,128, 753; 60.7, 63.3%; ORs 1.10, 1.04, 1.21, 1.01; 165/180
(91.7%), 96/141 (68.1%); 108 and 92; 0.33 h, −1.74, 2.14, 11.09 min; ORs 3.23 and 4.60). The authors' readings (people may not notice;
longer sleep taken for better) stay labelled as theirs; former use not differing from never use, and every stated limit, are kept. Short,
but, how, rate and both cards stand.

## New anchors (status ai-located, for the next check)

- cl_gen_gabapentinoids_back_pain [10]: shanthanna_2017, Discussion, 3rd paragraph; Introduction, 1st paragraph; locate "and potential for
  misuse": the authors, citing other sources, name significant adverse effects, cost and potential for misuse, and NHS advisory guidance on
  the risk of misuse of gabapentinoids (second-hand).

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_benzo_fish_pollution | 2 (both minor) | "the newer, larger one": Brand's trial was the smaller in fish |
| cl_can_covid_outcomes | 3 (1 form) | short answer: "more often in intensive care" for an adjusted odds ratio (crude 6.8% against 6.5%) |
| cl_gen_antidepressant_response | 1 (minor) | unblinding limit without the authors' counter-evidence |
| cl_gen_reboxetine_hidden_trials | 2 (1 minor) | card: "all 13 trials" where 8 compared with a dummy pill |
| cl_gen_gabapentinoids_back_pain | 2 (1 minor) | potential for misuse (a harm the paper names) left out |
| cl_can_sleep_midlife_actigraphy | 1 (minor) | "rated their sleep the same" for no association |

11 problems in 6 answers (6 minor, 1 form); 1 new anchor; no checked anchor changed; 6 answers bumped; 2 cards' why changed (nicotine,
general); 1 short answer changed (cannabis and COVID-19). No answer changes direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py --all` on v65_w1355.json (35 anchors) and v65_w1356.json (34 anchors): 0 to fix. Schema
(`schema/claim.schema.json`): 0 errors on all six. `python3 -I scripts/validate.py`: 0 hard failures.
