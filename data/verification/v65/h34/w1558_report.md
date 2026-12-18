# Writer 1558, batch h34: report (2026-12-18)

Three new answers, all from PMC full text; no existing answer covered these questions (searched `data/claims/*.json`), so no patch.

- `cl_meth_self_report_accuracy` (methamphetamine, s12; m-stimulants; pages methamphetamine, general): carter_2023, 12 anchors. Very low (exploratory secondary analysis of one trial, starts low; indirectness −1: weekly testing known, no penalty). Single-study.
- `cl_mdma_drug_alert_intentions` (mdma, s11; m-policy; pages mdma): keygan_2025, 13 anchors. Low (randomised, starts high; risk of bias −1 for drop-off and post-randomisation exclusions; indirectness −1, intentions in an imagined scenario). The reduced-first-amount category is never named in lines or cards: only "not take them" and "take them as usual".
- `cl_gen_police_seizure_no_arrest` (general, s10; m-policy; pages general, fentanyl-and-analogues): hayashi_2023, 11 anchors. Very low (cohort, self-report). The 68% is from 2009–2012 and is said so everywhere; overdose and opioid-use differences are unadjusted and worded as links. Fentanyl cards rest on Table 1's daily unregulated-opioid row (heroin, fentanyl or "down", Methods > Measures).

Where the paper's own text and tables disagree:
- carter_2023: specificity 63.7% in text and abstract, 63.8% in Table 1; Table 2 prints 73.9–91.5 for the GEE NPV, the text and abstract 66.8–86.8 (the statement uses the text).
- keygan_2025: per-arm shares for "take as usual or more" (7.9% and 10.3%) are editors' calculations from the abstract's shares and arm sizes; they agree with Table 2's count of 54.
- notes.md says carter's "self-report picked up 96%" of positive weeks: correct (sensitivity); its "test agreed 91%" is the PPV.

Checks: anchor check 36 anchors, 0 to fix; claims valid against the schema; three slim cards pass `check_card.py`. Every quote field is empty (no quotation shown). No automatic filter stopped any step.

## Fix pass after checker 1568 (2026-12-18)
- Trims carried through: the test's device and laboratory, both funding lists, the alert's mistaken description and "no external funding" are gone from the statements. Nothing was re-anchored, because the answers do not need them.
- Meth: the authors' "likely" is kept for the test-window explanation; "criminal justice settings" replaces "police or courts" in the statement and plain paragraph.
- MDMA: the plain paragraph now says "as usual or more" and "no significant difference".
- Police seizure: the policy is described as limiting enforcement; "the study did not measure the drug supply on the street" is added to the statement and plain paragraph; the design is named as the paper names it, "three prospective cohort studies"; the opioid figure stays unadjusted. The fentanyl-and-analogues page and its cards are removed.
- Cards: one new meth-page card (false: test-negative weeks after reported use mostly mean exaggeration; the authors think it likely that most come from the 1-to-3-day test window). Two of the checker's fixed cards were trimmed to 25 words, with their meaning unchanged.
- Checks: anchor check 36 of 36 clean; schema valid; validate.py has no failures in these files (its 15 hard failures are all cl_ghb_alcohol_medicine/sc_guiraud_2022).
