# Writer 1082, batch h12 (8 December 2026): report

**Myth 1, "Is Spice just legal weed?"** — patched `cl_scb_vs_cannabis` (0.2.2 → 0.3.0) with Tait et al. (2016) and Darke
et al. (2020), both read from their PDFs. Six anchors from Tait (pp. 1, 1–2, 2, 3, 9, 10): the search and what it
included (106 reports, 37 conference abstracts, about 4,000 cases, at least 26 deaths), the usual presentation and the
severe minority, the deaths with how each was attributed, and the review's own limits. Five from Darke (pp. 368, 370,
371, 372, 373): 55 Australian coronial deaths, their circumstances, pathology and toxicology, and the limits. Status
raised to replicated for the kinds of harm reported (the Australian series is separate data; the two reviews overlap in
the case literature and are not counted as independent of each other). Certainty stays very low: neither paper has a
denominator of people who used. No method of self-harm is carried into the answer; Tait's treatment guidance is not used.

**Myth 2, "Can touching fentanyl make you overdose?"** — patched `cl_fent_touch` (0.5.0 → 0.6.0) with five anchors from
Lynch, Suyama and Guyette (2018), pp. 157–161. **It is not a position statement of professional bodies**, as the task's
lead suggested it might be: it is a recommendations article by three University of Pittsburgh emergency physicians,
resting on pharmacokinetic data, limited occupational literature and their own experience. It says the ACMT/AACT
statement was written concurrently and separately and reached similar conclusions, so it is not counted as independent
confirmation of it. Its protective-equipment and patient-care recommendations are not used (guidance).

**Myth 3, "Is codeine a weak, harmless opioid?"** — new answer `cl_opi_codeine_ultrarapid` (section 6,
prescription-opioids), five anchors from Gasche et al. (2004), pp. 2827–2830. No milligram amounts carried over.

**Cards:** none existed for any of the four papers; slim first-pass cards written for all four.

**Disagreements and notes for the editor:** Darke's abstract and methods give 2000–2017 while its stated aim says
2001–2017 (p. 369); the first case is 2011, so nothing turns on it. Darke spells the compound class
"indazolecarboxemides" throughout (indazolecarboxamides); the answer says so. Darke's Table 1 gives accidental drug
toxicity as 47.3% (26) in total, of which the abstract lists only the two parts (38.2% and 9.1%); both are given.
Tait's abstract "at least 26 deaths" matches its text (22 USA, maximum 27, plus 3 Europe and 1 Japan).

**Checks:** patch dry-run clean; new claim valid against the schema; all four cards pass `check_card.py`;
`v65_anchorcheck.py` on both files: 21 anchors, 0 to fix. Lines carry two myth-or-fact cards per page (four for the
Spice answer, which stands on two pages).
