# Writer 1072, batch h11: report (2026-12-08)

No new answers; three patches (`data/claims/_incoming/patch_v65_w1072.json`), 23 new anchors, three slim cards.

**cl_can_smoked_cancer** (myth: does smoking weed cause cancer?), 9 anchors from Ghasemiesfe et al. 2019 (PDF pp. 1–11). Rests on the review's
tables and figures: lung cancer has 8 studies, mixed, not pooled, graded insufficient. Head and neck and oral cancer show no pooled association with ever use.
Testicular germ cell tumours give 1.36 (1.03–1.81) after more than 10 years of use, low strength. Outcome, population and plain are widened from lung to cancer. Relation, certainty and status are unchanged.
It is still a section 7 draft held for the senior author, so the myth answer may wait on his gate.
The lung studies include Callaghan 2013 and Zhang 2015, which the claim already holds, so they are not independent.
Disagreements inside the paper:
- Table 2 grades head and neck cancer "low", with an association above 8 joint-years. The text, the abstract and the strength-of-evidence paragraph do not support this (not adopted).
- The text gives P = .09 for the head and neck estimate, while Figure 2 gives .20.
- Table 2's lung row cites reference 29 as the prospective study; it should be 25.
- The head and neck reference numbers differ between Figure 2 and the text.
- I² 48% is called "low".

**cl_can_psychosis_causation** (myth: does weed cause schizophrenia?), 7 anchors from Kuepper et al. 2011. The patch went here rather than
into psychosis_frequency, because the paper tests timing and the reverse direction, not frequency (frequency was not analysed). The outcome is broad
psychotic experiences, not a diagnosis, and the answer says so. The cohort is the EDSP cohort, already one of Moore 2007's seven, so this is not a replication.
Disagreements inside the paper:
- The abstract's incidence rates have no denominators and cannot be reconciled with Table 2 (not used).
- Table 1 gives 393 people using cannabis at T2; the text gives 392.
- Lines `q` changed to the myth's wording.

**cl_can_motivation** (myth: does weed make you lazy?), 7 anchors from Lac & Luk 2018. Read in full, it matches Pacheco-Colón's account. Its effects
are small (β −.08 and −.09). The figure of about a quarter point is the editors' reading of Figure 1, which is not in the text layer.

No automatic filter stopped any step. Every paper was used.

## Fix pass after check c1077 (2026-12-08): `patch_v65_w1072b.json`

**Changed**
- Motivation: the Figure 1 quarter point is taken out of the statement, plain, magnitude and debate box, so it is no longer re-anchored anywhere.
- Cancer plain: "most were young" is replaced by "follow-up may have been too short".
- Causation plain: "symptoms did not lead people to start" becomes "did not predict who started".
- The checker's lines, rate and myth-or-fact cards were already applied in `w1072_simple.json`; I checked that no line still carries a cut fact.

**Restored** (the cuts were "not in the packet", not wrong; these go to the whole-page re-check):
- ghasemiesfe_2019, PDF p. 8, Figure 3 weights (Daling 2009 60.9%). Checked on the page picture. The statement and grade reasoning use it.
- ghasemiesfe_2019, PDF pp. 6–7, Table 2 last rows (penile cancer to breast cancer, all insufficient). Checked on the page pictures. The statement names brain and breast cancer.
- ghasemiesfe_2019, PDF p. 10, rest of the Limitations paragraph (pooled estimates "a rough approximation"). The statement says this.
- kuepper_2011, PDF p. 6, Methodological issues (family history not available; broad outcome). The statement and debate box say both.
- kuepper_2011, PDF p. 7, funding and competing interests. The statement says both.
- lac_2018, p. 124, funding and conflicts. The statement says both.

**Not restored:** the Figure 2 P values (.09 heterogeneity, .20 overall). The claim text does not use them; they stay only in the card's reporting issues.

**Disagreements:** none.
