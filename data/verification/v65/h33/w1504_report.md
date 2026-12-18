# Writer 1504, batch h33 (18 December 2026): report

Three new answers, 36 anchors, four slim cards; anchor check clean (36 of 36 exact), schema valid, no patch.

- **cl_can_opioids_after_injury** (cannabis, section 12; m-cannabis; pages cannabis, prescription-opioids): salottolo_2018 (6 anchors), volaski_2026 (8). Very low, mixed. Neither study found fewer opioids with cannabis; crash study: about a third more opioid and higher pain (no other drug use); ankle study: longer prescriptions, no independent link after tobacco, sex and age.
- **cl_can_cbd_no_shield** (cannabis, section 6; m-cannabis; page cannabis): englund_2023 (12). Low, single-study. Leans on, does not repeat, cl_can_cbd_with_thc (Freeman 2019 review, Zamarripa 2023); the editor may want to add Englund to that answer's list of later trials by patch.
- **cl_opi_pseudoaddiction** (prescription-opioids, section 8; m-opioids; pages prescription-opioids, general): greene_2015 (10). Very low, describes, single-study.

Where the paper disagrees with itself (the table followed each time):
- Volaski, Results 4th paragraph says the cannabis group had the SHORTER opioid use (4.08 vs 4.51); Table 4, the abstract and the Discussion say longer. Text DCI for non-cannabis group 52.5% vs Table 1 52.2%; smoking CI printed 0.04-0.034 in text, 0.04–0.34 in Table 5. Volaski's adjusted smoking estimate ("89% shorter") is not used.
- Salottolo: chronic cannabis use 16 in text, 15 in Table 1; P = 0.70 (abstract) vs 0.71 (Table 2); chronic vs episodic among people using other drugs P = 0.008 (abstract) vs 0.01 (Results). Discussion uses causal wording ("results in"); the answer says "linked with".
- Englund: the social paranoia scale (SSPS) showed no rise with THC alone; the answer says so rather than claim THC caused "paranoia" on every scale (PANSS positive, which includes suspiciousness, did rise).
- Greene: abstract says "by 2014" for a search done in November 2013; the answer uses November 2013.

No paper added nothing. No automatic filter stopped a step. No amounts in any question, line or card.

## Fix pass after checker 1514 (18 December 2026)
- Dropped from statements: Salottolo's funding, Volaski's disclosure, Englund's funding and blood pressure.
- Before-and-after wording in place of cause words for THC against baseline; "did not differ significantly" in place of "did not change"; ankle-study link now "not clearly linked". Pseudoaddiction plain: "found no study that had tested it".
- Volaski: both versions stated; Table 4 (anchor 9) and the 4th Results paragraph, plus a new anchor for the abstract and Discussion.
- New anchors (9, all exact): cl_can_opioids_after_injury[14] Volaski Abstract + Discussion 1st paragraph (longer opioid use); cl_can_cbd_no_shield[12] Methods > Design (randomised, double-blind, site, wash-out); [13] Introduction 3rd paragraph (ratios chosen to be typical); [14] Methods > PANSS-P, CAPE-state, PSI (who rates); [15] Methods > VAS (feelings rated); [16] Results > Pleasurable responses; [17] Results > Digit span and Spatial N-Back; [18] Discussion 2nd paragraph (completers possibly less sensitive); cl_opi_pseudoaddiction[10] Introduction 2nd paragraph (1989 definition).
- Lines: the checker's fixes kept; pseudoaddiction "but" tightened; first cannabis card cut to 24 words. Removed card 10 replaced on page general: backers held a positive drug test not reliable proof of addiction (true).
- validate.py: the 6 hard failures are sc_kajeepeta_2021 (writer 1505's patch), none mine.
