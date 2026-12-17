# Writer 1172, batch h26: report (2026-12-17)

Three new answers, each from one open-access PMC full text; no existing answer covers these myths (searched all claims for
music, naltrexone, sources of opioids/friends/relatives/dealers, physicians and physician health programmes), so no patch.
Anchor check: 38 anchors, 0 to fix. Claims valid against the schema; three slim cards written (check_card clean).

- `cl_gen_music_opioids` (13 anchors, one quote; Mallik 2017): randomized double-blind crossover, 15 analysed of 21. Naltrexone
  dulled smile and frown muscle responses to favourite and neutral music and lowered pleasure ratings for favourite music
  (5.78 vs 6.33 of 10). Low (from high: risk of bias, imprecision). Leans on `cl_gen_runners_high` (same blocker, running), named in
  the statement only. **Paper's own inconsistencies, written into the statement:** Results 4th paragraph prints the smile-muscle
  mean for neutral music HIGHER under naltrexone (76.03 vs 58.76) though the text reports a reduction, and prints 58.76 twice; the
  Methods (Physiological dependent measures) say naltrexone "did significantly impact" baselines, the Results say no differences.
  Four of 21 left after adverse reactions to naltrexone (notes.md did not mention this).
- `cl_opi_youth_sources` (11 anchors; Hudgins 2019): NSDUH 2015-2016. Dealer or stranger: 6.5% of adolescents and 7.8% of young
  adults misusing prescription opioids; friends or relatives about half. Low (descriptive). Harm stated: overdose deaths at a record
  12.6 per 100,000 in 2017 (second-hand). **Paper's catches:** Methods say several sources could be chosen, yet each group's sources
  add to about 100%; Discussion gives 22% of adolescents from prescribers where Table 2 gives 23.1%. q worded "painkillers" because
  the data cover prescription opioids only.
- `cl_gen_physicians_recovery` (14 anchors; McLellan 2008): 631 of 802 (78.7%) licensed and working at five years; 19% of 647
  monitored had a positive test, 26% of those again; 87 revoked, 30 died (6 suicides). Low (descriptive; no comparison group).
  The 40-60% mainstream relapse figure is the authors' citation, marked second-hand and "not compared". One author directs a
  programme (stated).

Pages: music general + heroin; youth prescription-opioids; doctors general. No paper added nothing.

## Fix pass after checker 1184 (2026-12-17)

Corrected anchors and the two fixed lines kept as the checker wrote them. Not-found anchors kept; those whose extract spanned
non-neighbouring sections (music 2; physicians 1, 4, 10) narrowed to the paragraph their locate words sit in, the rest re-anchored:
6 new anchors (Mallik Procedure; Hudgins Discussion 2nd paragraph for 12.6 per 100,000; McLellan Discussion 6th paragraph for the
81% of the 647, Methods setting, Introduction on what the programmes do, response to positive tests). Hudgins anchor 6's locator
now names Table 2. Plain lines: "misuse or use disorder"; the 81 in 100 is of the 647. Removed heroin card replaced by one on the
four who left after naltrexone's side effects. Anchor check: 12 unchecked anchors, 0 to fix.

## Fix pass after the editor's reads (2026-12-17)

Music: t = 1.72 with p < 0.05 does not fit 15 people (about p = 0.054 one-tailed, editors' calculation); statement and magnitude now say
only the randomization test is significant as printed. Youth: the Discussion's 25% of young adults against the table's 26.1% named.
Physicians: the repeat-positive card names its group (126 among the 647). No new anchors (anchor 6 of the youth answer and anchor 6 of
the music answer already carry the figures).
