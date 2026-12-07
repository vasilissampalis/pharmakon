# Writer 975, batch h01: report

New answers only (patch file is an empty list); 47 anchors, anchor check clean.
- `cl_kra_addictive` (kratom, section 8, 12 anchors, Kruegel & Grundmann 2018, PDF pages). Human reports (retold, no sizes), cell findings and animal findings (mostly injected) are marked apart; "at best hypothesize" a lower addictive potential is stated as a hypothesis. Death figures are second-hand and from 2017; later CDC data are left to `cl_kra_deaths`.
- `cl_kra_ban` (kratom, section 14, 10 anchors, Prozialeck et al. 2019, printed pages). Stated as the authors' view with their conflict statement (three report consulting for industry or its trade group; one author not mentioned). Law as of 2019. Predictions about a ban are marked as reasoning. Two rat studies it cites were not read.
- `cl_scb_vs_cannabis` (synthetic cannabinoids, section 6, 25 anchors, Castaneto et al. 2014, PDF pages). Binding, animal potency, product contents, small human studies and case-level harms, each with its kind of evidence. No amounts.

Disagreements with the papers' own pages:
- Castaneto abstract: "2-100 times more potent than THC"; text: 4 to 105 (two compounds, one rat study). Text used.
- Castaneto p. 24: JWH-018 and two metabolites bound CB1 "5-6 times" tighter than THC; its own numbers give about 1.9, 5.9 and 3.6 (editors' calculation).
- Castaneto abstract says "greater intensity", body "greater magnitude and duration"; the controlled studies as described name no cannabis comparison (editors' reading; Table 3 unreadable as text).
- Kruegel's "no death from kratom alone" predates the CDC counts in `cl_kra_deaths`; the answer says so.

No paper left without an anchor. Slim cards: `sc_kruegel_2018`, `sc_prozialeck_2019`, `sc_castaneto_2014` (all pass `check_card.py`). No filter stopped any step.
