# Writer 954, batch s06 — report (6 December 2026)

Three new answers, 24 anchors, no patches.

**cl_mix_cocaine_sober** (cocaine, section 6; pages cocaine, alcohol) rests on Farré et al. (1993), nine men,
double-blind 4 × 4 crossover, read as page pictures because the PDF text layer is OCR, and McCance-Katz et al. (1993),
six men, double-blind four-condition inpatient study. First-hand findings the existing answers do not hold: rated
drunkenness with both drugs not significantly different from alcohol alone (Table 1, p. 1366), only partial recovery of
reaction time with none on the arithmetic and Maddox-Wing tests, measured blood alcohol not lowered in any useful way
and not cleared faster, and the much larger heart-rate rise.

**cl_alc_foreign_language** (alcohol, section 5) and **cl_alc_violence** (alcohol, section 6) each rest on one paper
read in full (Renner et al., 2018; Duke et al., 2011).

**Anchor check**: 24 anchors, 0 to fix (first run flagged six, all degrees-of-freedom notations such as F(3,24) read as
numbers, plus three values the OCR mangles; reworded or re-paged). Schema validation: 0 errors. Four slim cards written
(`sc_farre_1993`, `sc_mccance-katz_1993`, `sc_renner_2018`, `sc_duke_2011`), all pass `check_card.py`.

**Where text layers disagree with the page**: Farré Table 3 prints cocaine Cmax 225.9 (text layer 226.3) and norcocaine
AUC 592.7 (text layer 5927); the cocaethylene peak is lost. Duke Table 5 prints the 0.75 and 1.0 g/kg combined z scores
as 0.47 and 0.77; the text layer gives them a minus sign, which the rising means and the positive linear trend rule out.
Page pictures used; noted in the anchors.

**For the editor**: `cl_mix_cocaine_alcohol_drunkenness` (interactions) answers the same myth second-hand through
Pennings et al. (2002), whose drunkenness figures come partly from Farré 1993. The new answer leans on it rather than
repeating it, but the two should be cross-linked, and that claim's "second-hand only" wording could now be patched,
which needs the editor as it would move its grade and verification status.

**Fix pass after checker 959**: checker statements applied and followed through plain, magnitude and grade notes
(no "only one study"/"largest"; non-significant results hedged; Farré blood-alcohol P value dropped as partly
unreadable). Duke Table 5 z scores cut from the answer (shock intensity and duration means used instead); the placebo
belief sentence restored in a new p. 39 anchor read from the page picture (ai-located, needs a whole-page re-check).
Duplicate alcohol-page cocaine cards replaced (rated drunkenness; cocaethylene). Anchor check clean, schema 0 errors.
