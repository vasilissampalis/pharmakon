# Writer 1148, batch h22: report (2026-12-10)

## Myth 1: "Did legal medical weed cut painkiller prescriptions?" (new answer `cl_can_medical_laws_opioid_prescriptions`)
Rests on Bradford et al. 2018 (7 anchors, PDF pp. 1–6; slim card `sc_bradford_2018`). Leans on `cl_can_medical_laws_overdoses` by name only (overdoses are a separate question); no figure of it repeated.
- Abstract vs table: the abstract says patients filled fewer doses in states with any law, and the Key Points (PDF p. 2) print a 2.11 million decrease; Table 1 (PDF p. 4) gives 2.211 million, P = .06, not significant. The table is followed; the answer says the all-laws gap could be chance.
- Methods (PDF p. 3): "9 states" implemented a law but 6 are named; "27 states" had none but 30 are listed. Not used.
- Relation "is-associated-with", very low, single study. Pre-trend test is in a supplement not read.

## Myth 2: "Did legal weed cause more road deaths?" (patch to `cl_can_legal_road_deaths`, 0.5.0 to 0.6.0)
Adds Santaella-Tenorio et al. 2017 (7 anchors, pp. 337–342; slim card `sc_santaella_tenorio_2017`). Medical and recreational laws are kept apart in every sentence. Hansen and Aydelotte anchors untouched.
- The PDF is the online-ahead-of-print version paginated e1–e7; cited as pp. 336–342 per prep.json.
- The 26.3% lower rate in law states is between states across the whole period, not an effect of the laws: the statement says so.
- One "aged 24 to 44" typo (p. 338).
- For the editor: relation left "does-not-detectably-change" (worded for "more road deaths"; recreational verdict unchanged). The medical-law result is reported as an association beside it, and the reasoning says why. Status and certainty are unchanged. If the editor prefers, medical laws could become their own answer.

Lines: full lines for both answers, plus 2 new cards each (cannabis; prescription-opioids for myth 1).

## Fix pass after checker 1151
- Road answer: new patch `patch_v65_w1148b.json` (dry-run clean, for the editor to apply). Relation is now "is-associated-with". "Did not test" is now "which the study cannot confirm". Plain's 25-to-44 sentence follows the checker's how line. A new anchor on Table 2's printed rows (p. 341, page picture checked) restores the 19 states, the 2/7/7/3 summary, Rhode Island and Connecticut, and the state-level limitation.
- New answer: the opening question of plain now matches the checker's question line (0.1.2).
- Cards: the checker's line fixes are kept. One new card each replaces the two removed (cannabis: road deaths after medical laws; prescription-opioids: home growing), so each page has two per answer.
