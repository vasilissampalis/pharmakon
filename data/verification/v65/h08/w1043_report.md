# Writer 1043, batch h08 (8 December 2026)

**Myth 1, "Does nicotine itself cause cancer?" - patch to `cl_nic_cancer` (0.3.3 to 0.4.0).** Villanti et al. (2026) is
about beliefs, as the lead suspected, so it is a patch. Added as self-reported belief, no cancer measured: in 2,526 US adults (online convenience panel, August 2022) randomized to one of ten wordings, 36.1%
gave the answer coded correct, 9.6% to 80.7% by wording; with the national-survey wording 45.3% agreed that nicotine is
the substance causing most of smoking's cancer; "on its own" raised the correct share from 21.6% to 33.3%. The authors'
limits are carried. Rating unchanged, and the grade reasoning says these figures are not part of it.
`cl_nic_smoke_or_nicotine` read for context, unchanged.

**Myth 2, EVALI - patch to `cl_can_evali` (0.3.0 to 0.4.0).** Pray et al. (2020): eight linked Wisconsin patients, all reporting
daily illicit THC cartridges and all also daily nicotine vaping, none nicotine only; vitamin E acetate in 5
of 5 THC cartridges and 0 of 5 nicotine products tested; their four limits carried. Feldman et al. (2021): 16 animal
studies, no human study; heated vitamin E acetate injured mouse lungs in two of three inhalation experiments, the third
disagreeing. Correction followed through: the claim had said none of its sources tested whether inhaling the additive
injures the lung.

**Myth 3 - new `cl_nic_light_cigarettes` (section 9).** No claim covered filter ventilation. Song et al. (2017) is a
weight-of-evidence review, so the answer stays draft, calls its figures second-hand and does not adopt its authors'
causal step: they write the evidence is not sufficient for causality. Its SEER figure sits on PDF p. 13, not p. 12, so that anchor moved.

Cards: `sc_villanti_2026`, `sc_song_2017`, `sc_pray_2020`, `sc_feldman_2021`. Anchor check: 21 anchors, 0 to fix. No
paper added nothing; no filter stopped a step.

## Fix pass after checker 1048 (8 December 2026)

Every verdict applied and followed through statement, plain, magnitude, grade reasoning, lines and cards. Live answers
changed only by `data/claims/_incoming/patch_v65_w1043b.json` (applied): `cl_nic_cancer` 0.4.1 to 0.5.0 (the 116
respondents, 45.3%, are now "counted as incorrect", not "agreed"), `cl_can_evali` 0.5.0 to 0.6.0 (the review's
searches, not "no study", wherever silence was stated as a fact about all research). `cl_nic_light_cigarettes` 0.1.0
to 0.1.1 in `_incoming`: references 6 and 11, the figure caption on burning, "two" cigarettes dropped, the
inhalation-depth sentence and the ultralights latency removed from the anchors whose packets did not carry them, and
the same silence-as-fact wording corrected in statement, plain, magnitude and grade notes. Cards 2 and 4 stay removed;
two new ones replace them (gum and cancer counts; the breadth of the case definition), so each answer has two. Card 6's
correction is echoed in the `short` and `how` lines, which no longer say exposure "did not fall".

**restored** (for a whole-page re-check):
- `cl_can_evali`, Pray et al. (2020), p. 239, "However, no patients reported exclusive": no patient in the Wisconsin
  clusters reported using nicotine products only. New anchor in the patch file.
- `cl_nic_light_cigarettes`, Song et al. (2017), PDF pp. 9 and 12, "direct assessment of filter ventilation on risk has
  not been done": that direct assessment has not been done and is not feasible, and that the risk of the most
  ventilated "ultralights" cannot be assessed at this time. New anchor in the claim.

Anchor check after the fixes: 12 anchors, 0 to fix.
