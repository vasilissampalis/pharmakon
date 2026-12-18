# h35 editor's full read, group E, 18 December 2026

I read the three answers of writer 1610 (`data/claims/_incoming/v65_w1610.json`) in full against each paper's PMC full text
(`v65-scratch/h35/text/<reference>/pmc.txt`): statement, population, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but,
how, rate) and every myth-or-fact card (`w1610_simple.json`). The fixes were applied by `scripts/editor/apply_h35_E.py`, which writes nothing unless
every replacement matches exactly once.

- Two new anchors, each `ai-located` by "AI reader (v65 editor's full read E)". Two checked anchors' extracted text narrowed to the paper's words (a hedge
  restored; the group named); no page or locator changed.
- At most one quotation per answer ('kitchen'; none in Vigil; 'bad drug effect'), each under 15 words.
- No amount, dose, timing or how-to-take in any question, line or card (searched for µg, mg, ng/ml, hour); the LSD lines and plain no longer say an effect
  showed "only at the larger amount" (now "in only one of the two studies"). Amounts and test times stay in the LSD statement only, as study conditions.
- After the fixes every question is at most 12 words, every short answer at most 30 (28, 29, 27), and every answer has two cards.

## cl_meth_precursor_rules (Petruželka 2020), 0.2.1 → 0.2.2

1. **Statement: the author "concludes that the rules plausibly did not lower arrests or poisonings".** The paper says the opposite direction: "The general
   rate of methamphetamine arrests and nonfatal intoxications plausibly did not increase in relation to the introduction of regulation" (Conclusions ¶1;
   anchor 10). Fix: the author's words ("plausibly did not increase in relation to the rules"), with the rest of the conclusion.
2. **A harm the author names left out.** The shift to organised groups "imposes significant costs for the society" (Conclusions ¶1; anchor 10). Fix: added to
   the conclusion sentence.
3. **Statement: "their breaks came only in 2013 (arrests from February 2013 ...)"; magnitude "overall methamphetamine arrests, break 2013/2".** The overall arrest
   series "had second breakpoint in the 2nd month of 2013" (Results ¶3); its first break is not dated in the text (Table 1 not in the text), and "no change
   right after the rules" is the author's reading ("did not have an immediate impact", Discussion ¶2). Fix: "by the author's reading: in the years after the
   rules their breaks came only in 2013 (arrests from February 2013, the second break in that series, the first not dated in the text read; poisonings from
   November 2013, that series' only break)"; magnitude "second break".
4. **Statement: breaks "soon after 2009" listed "in the organised-crime series of foreign and Vietnamese nationals".** Those breaks are dated 2013/9 and 2013/1
   (Results ¶5); only their confidence intervals reach back to 2010/6 and 2009/6 (Discussion ¶3 and ¶5; anchors 5 and 7). Fix: "by the confidence intervals of
   breaks dated 2013 (September and January)".
5. **Statement: the shift "had been suggested earlier from official reports (the paper's reference 29)".** Reference 29 is the author's own earlier review
   (Petruželka; Introduction ¶6). Fix: "in the author's own earlier review".
6. **methamphetamine card why: "after a change in police priorities put drug markets among them".** Reads as the cause; the author "assume[s]" it (Discussion
   ¶2). Fix: "which the author links mainly to a change in police priorities that year."
7. **One card only.** Added (true): "In Czech police records, arrests of foreign nationals over meth and its chemicals rose soon after the country tightened rules
   on cold medicines used to make meth." Why: the author's reading of a shift to organised and foreign groups; arrests show who was caught, not the trade's
   size. Carried by the statement, how[2] and how[3] (anchors 4, 5, 7).

Every figure stands against Results ¶2–¶6 and Discussion ¶1–¶7 (2004–2016; 2009; 2013/11, 2012/12–2014/4; 2010/7; 2013/2, 2012/8–2013/5; 2009/6, 2013/1;
2010/3, 2012/12; 2009/5; 2013/9, 2013/1; 2008, 2010; 264 of 300). Arrests and poisonings are named as signs of the trade, never its size. The short answer,
but, how-points, rate and the first card's statement stand.

## cl_can_prosocial (Vigil 2022), 0.3.0 → 0.3.1

1. **A harm the paper's own table reports left out.** Table 2, row 'Aggression (overall score)': non-users 33.03, users 35.49, t = −2.08*, d = .35 (both sexes,
   before adjustment), beside the authors' reading of "no evidence of a countervailing increase in antisocial motivations in the overall sample" (Results ¶6).
   Fix: new anchor; added to the statement (with: in the analysis by sex the difference was found only in women) and to the plain.
2. **The authors' causal reading not named as theirs.** Results ¶6: the results "suggest a positive effect from cannabis use on prosociality" (anchor 10).
   Fix: added to the statement as their reading, not a measurement.
3. **Statement: "The groups did not differ on trust in peers, ..." for non-significant differences.** Fix: "showed no significant differences in".
4. **Statement: "More recent use went with ..."** The partial correlations were computed "among the entire sample" (Results ¶5). Fix: "Across the whole sample,";
   anchor 6's extracted narrowed to the paper's words ("among the entire sample").
5. **Statement and plain: "The study was funded by donors to ..."** The paper thanks "all the donors ... for making this research possible" (Acknowledgments;
   anchor 12). Fix: worded as the paper says.
6. **cannabis card "... rated themselves as more empathic than those without" (true).** Empathy is the weakest finding (raw difference not marked significant,
   Table 2; abstract p < .01 against Results p = .02). Fix: "rated themselves higher on helping and caring for others" (clear before and after adjustment:
   t = −2.00*, B = 2.77, p = .04); why "not that cannabis makes people kinder".

Every figure stands against Methods > Sample ¶1, Tables 1 to 3 and Results ¶2–¶6 (146; 18–25; 67, 46%; r = .96; 68, 78; 62%/63%; 18 ng/ml in the statement
only via the anchor; 2.77, .04, .34; 0.26, .02, .36; 1.88, .76; 1.25, .49; −1.23, .04, −.33; 3.81, .01; 1.47, .02; .65, .57; 1.75, .91; .18*, .27**, .38***,
.27**, −.24**; 1.13/1.34, −1.94). The q, short, but, how-points, rate and the second card stand.

## cl_lsd_reading_emotions (Dolder 2016), 0.2.1 → 0.2.2

1. **A harm the paper reports left out of the plain and lines.** "LSD produced small dose-dependent increases in 'bad drug effect' and 'fear'" (Results >
   Subjective Mood Effects ¶1; anchor 6). Fix: added to the plain and how[3].
2. **Statement: the fear rise without the paper's hedge.** Same paragraph: "There was a significant main effect of LSD on 'fear' but no significant effects in
   the individual studies." Fix: added to the statement; anchor 6's extracted narrowed to carry it.
3. **Plain "only at the larger amount"; how[2] "only in the study given more LSD".** A dose-response framing in lines read by everyone (no amounts or
   strengthening effects in lines). Fix: "in only one of the two studies" (the 200 µg group was the second study; Results > Empathy ¶1).
4. **The authors' therapeutic reading left out, and their caveat on cognitive empathy.** LSD effects "can be expected to reduce the perception of negative
   emotions and facilitate the therapeutic alliance" (Discussion ¶7); "the relevance of deficits in cognitive empathy for the therapeutic process is unclear"
   (Discussion ¶2). Fix: new anchor; added to the statement as their reading, not a finding.
5. **lsd card "In a lab study, ..."** Two studies pooled. Fix: "In two small lab studies,".

Every figure stands against Methods and Results (40; 24 and 16; 25–60, 25–51; 12/12, 8/8; 11 and 29; 7 days; 50% of peak; F 20.71, p<0.01 and p<0.05; F 7.36,
p 0.01; F 14.05 and 6.71, p<0.01 and p=0.01; 24.32, 10.47, p 0.08 and 0.1; F 16.87; F1,38 4.31; four paid; 0–10, 10–24, 24–72 h). No blinding check is reported
in the text. The q, short, but, rate and the second card stand.

## New anchors

- `cl_can_prosocial`: vigil_2022, Results, 1st paragraph; Table 2, row 'Aggression (overall score)' (33.03 against 35.49, t = −2.08*, d = .35, before adjustment).
- `cl_lsd_reading_emotions`: dolder_2016b, DISCUSSION, 7th paragraph; DISCUSSION, 2nd paragraph (the authors' therapeutic reading; cognitive-empathy deficits of
  unclear relevance).

## Counts

18 problems in 3 answers: meth precursor rules 7, cannabis prosocial 6, LSD emotions 5. Two new anchors; two checked anchors narrowed (Vigil 6: "among the entire
sample"; Dolder 6: fear significant only pooled). No certainty, status or direction of an answer changed. Changed lines: 2 how-points (LSD how[2], how[3]). Changed
cards: 3 (meth why; cannabis statement and why; LSD statement); 1 card added (meth). Plain changed in Vigil and Dolder.

Most serious: the meth answer turned the author's conclusion around ("did not lower" for the paper's "plausibly did not increase") and listed 2013 breaks as
changes "soon after 2009"; the cannabis answer left out the raw aggression difference in its own Table 2, which sits beside the authors' claim of no rise in
antisocial motives; the LSD plain and lines left out the rise in fear and bad drug effect.

Checks:
- `scripts/editor/v65_anchorcheck.py data/claims/_incoming/v65_w1610.json --text /home/claude/v65-scratch/h35/text --all`: 36 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all three answers.
- `python3 -I scripts/validate.py`: 33 hard failures, all the known ones (cl_can_fentanyl_laced → sc_andersano_2026, cl_n2o_nerve_damage → sc_dawudi_2024,
  cl_psi_smoking → sc_johnson_2026; cards in `_incoming`, merged at publishing).
