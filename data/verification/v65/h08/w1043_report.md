# Writer 1043, batch h08 (8 December 2026)

**Myth 1, "Does nicotine itself cause cancer?" - patch to `cl_nic_cancer` (0.3.3 to 0.4.0).** Villanti et al. (2026) is
about beliefs, as the lead suspected, so it is a patch, not a new answer. Added, labelled throughout as self-reported
belief with no cancer measured: in 2,526 US adults (online convenience panel, August 2022) randomized to one of ten
wordings, 36.1% gave the answer coded correct, 9.6% to 80.7% by wording; with the national-survey wording 45.3% agreed
that nicotine is the substance causing most of smoking's cancer, 43.8% disagreed, 10.9% did not know; "on its own"
raised the correct share from 21.6% to 33.3%; dropping "don't know" changed little. The authors' limits are carried
(44% correct in their sample against 22% nationally; coding of "correct" doubtful for the new items). Rating unchanged;
the grade reasoning says the belief figures are not part of it. `cl_nic_smoke_or_nicotine` read for context, unchanged.

**Myth 2, EVALI - patch to `cl_can_evali` (0.3.0 to 0.4.0).** Pray et al. (2020): eight linked Wisconsin patients, all
reporting daily illicit THC cartridges and all also daily nicotine vaping, none nicotine only; vitamin E acetate in 5
of 5 THC cartridges and 0 of 5 nicotine products tested; their four limits carried. Feldman et al. (2021): 16 animal
studies, no human study; heated vitamin E acetate injured mouse lungs in two of three inhalation experiments, the third
disagreeing. Correction followed through: the claim said none of its sources tested whether inhaling the additive
injures the lung; that now points to the animal work, labelled animal.

**Myth 3 - new `cl_nic_light_cigarettes` (section 9).** No existing claim covered "light"/filter ventilation. Song et
al. (2017) is a weight-of-evidence review, so the answer stays draft, calls its figures second-hand and does not adopt
the authors' causal step; they write that the evidence is not sufficient for causality.

**For the editor.** Song cited by PDF page. Its SEER calculation (32 400 excess adenocarcinoma cases, 2008-2012) sits
on PDF p. 13, not p. 12; anchor moved. Cards: `sc_villanti_2026`, `sc_song_2017`, `sc_pray_2020`, `sc_feldman_2021`.
Anchor check 21 anchors, 0 to fix (three fixed first: a ratio printed in Table 3 on p. 639; "81 382" spaced; the SEER
page). Patch dry-run clean, new claim schema-valid, cards pass `check_card.py`. No paper added nothing; no filter stop.
