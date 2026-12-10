# Writer 1107, batch h16: report

Three new answers, 22 anchors, anchor check clean (0 to fix), schema valid, four slim cards written
(`sc_kennedy_2017b`, `sc_hirvonen_2012`, `sc_dsouza_2016` in cannabis; `sc_pope_2000` in cross-cutting, substance `general`).

**cl_can_sport_performance** (weed and sport) rests only on Kennedy (2017), a single-author review with no appraisal of its
15 included studies, so every figure is second-hand and the claim stays a draft and says so. Anchors cover the search and
15-study count (p. 825), the WADA grounds and the two angina studies (p. 826), the only two strength studies (p. 827),
the exhaustion studies (p. 828) and the review's own conclusions (p. 829). Its view that THC does not enhance performance
is given as the review's view, with the one reader-facing quote. Note for the editor: Table 1 and the text disagree on the
1968 Hollister sample (Table 1: 16 men, 12 receiving both; text: 17 men, 16 THC, 13 synhexal, 12 both); the text is used.

**cl_can_cb1_downregulation_abstinence** (daily weed and the brain) rests on both papers, read in full. No existing cannabis
answer covers CB1 receptors or tolerance measured this way, so it is new; it leans on the thinking-after-stopping answer
without repeating it. Two things are kept apart deliberately: "no longer statistically significant" in 8 to 10 men is not
recovery, and D'Souza's own conclusion says binding had not reached control levels at 28 days. Discrepancy anchored: the
D'Souza abstract gives 19 control subjects, the Results and Table 1 give 21 (21 used). No timing advice anywhere.

**cl_aas_roid_rage** rests on Pope et al. (2000), PDF pages, Tables 2, 3 and 4 read from page pictures. No amounts are given
anywhere, only "above the body's own levels". Table 4's pooled rate (5 of 109, 1.4% to 10.4%) is marked second-hand; the
three other trials were not read.

No filter stopped any step. No paper of mine added nothing.

## Fix pass after checker 1111 (10 December 2026)

All verdicts applied. Four new anchors replace detail the corrections cut, each re-read on its page
(`data/claims/_incoming/patch_v65_w1107b.json`, dry-run clean, applied): Kennedy p. 827 (the maximal-exercise study's
sample, printed on the page before the result); Hirvonen p. 647 (density cannot be told from affinity; residual THC
occupancy as a possible confound); Pope PDF p. 1 (the mania scale result, P = .002) and PDF p. 7 (Table 4's total row:
5 of 109, 95% CI 1.4% to 10.4%, now labelled second-hand in statement, magnitude and card).

Followed through: the CB1 answer no longer says the difference is gone anywhere (statement, plain and grade reasoning now
say no statistically detectable difference in the men rescanned, with the hippocampus not reversing and the second study's
within-person rises only trends); the sport answer's plain line no longer implies the review covers all the research, and
the asthma study's participant count is dropped; the steroids answer drops "irritable" and "less than people buy".
The Pope card's replication timeline no longer carries years that are not printed in Table 4.

One wording follow-through with no anchor (the grade reasoning of the CB1 answer) was applied as a separate patch that is
not kept in the repository; it stands in that claim's changelog (version 0.3.1).
