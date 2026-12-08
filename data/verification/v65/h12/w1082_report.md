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

## Fix pass after checker 1088 (8 December 2026)

All 12 corrections followed through the statements, plain lines, lines and cards; nothing now says more than the
corrected anchors. Changes: the paediatric 15% is seizures of any kind, not generalized tonic-clonic (statement and
card `sc_tait_2016`); Darke's smoking sentence now gives both what the discussion says for all 55 cases and the 17
cases with a brand name recorded at the scene (statement, card `sc_darke_2020`); the plain line says the number of
people exposed is unknown, not that nobody knows how many people use these drugs (same change made to `but` and
`rate`); the airborne-fentanyl sentence keeps the authors' hedges, "where any is present ... would be expected to be a
dust" (statement, plain, card `sc_lynch_2018`); the codeine answer keeps the authors' hedges, the medicines "may have"
further reduced clearance and the glucuronide build-up is "likely" from the fall in kidney function (statement, plain,
lines). Cards: the two removed from the cannabis page replaced with two new ones (Spice's effects against cannabis;
THC and alcohol in the Australian deaths), and the removed fentanyl card replaced with one on opioids not being
exhaled, so every page has two.

**Anchors restored (all new, ai-located):** `cl_scb_vs_cannabis` 50 (tait_2016 p. 10, clinical implications and
long-term outcomes), 51 (darke_2020 p. 372, Table 2 All-cases column, re-anchored from the page rendered at 150 dpi in
place of the not-found anchor 48), 52 (darke_2020 p. 372, discussion: all cases smoked, no population-use data), 53
(darke_2020 p. 373, the four caveats); `cl_fent_touch` 25 (lynch_2018 p. 157, authors, affiliations, publisher, the
patch formulation, and the "small studies" wording), 26 (lynch_2018 pp. 158-159, why production data do not predict
prehospital risk, and that no published data on first responder safety exist);
`cl_opi_codeine_ultrarapid` 5 (gasche_2004 p. 2828, naloxone response, complete recovery two days later, and the
timing of the dextromethorphan test).

**Disagreements:** two, both small. (1) The instruction to say "smoked" only for the 17 branded cases: Darke's
discussion (p. 372, read on the rendered page) states plainly that in all cases the drug had been smoked, with no
evidence of liquid or powder forms; the answer now gives both, with the new anchor 52 behind it. (2) The instruction to
write "jumping from a building" rather than "a fall": the corrected anchor is right about the paper, but the answer
carries no method of self-harm, as the task requires, and says only that some deaths were attributed indirectly, among
them injuries including self-injury. Anchor 48 is left in place (nothing may be deleted); anchor 51 supersedes it and
the editor may drop it.

**Checks:** patch dry-run clean, applied; `v65_anchorcheck.py --all` on the claim file and patch b: 12 anchors, 0 to
fix; all four cards pass `check_card.py`; the new claim is valid against the schema.
