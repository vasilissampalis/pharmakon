# Writer 1356, batch h30 (2026-12-18): report

Three new answers, no patches (no existing answer covers reboxetine's hidden trials, gabapentinoids for back pain, or long-term cannabis use and monitor-measured sleep; `cl_gen_gabapentinoids` is about non-medical use and dependence, `cl_can_sleep_lab` and `cl_can_sleep_stopping` about lab trials and stopping: the new answers lean on none of them).

- `cl_gen_reboxetine_hidden_trials` (general, section 12, m-stories; page general): Eyding et al. 2010 (PMC2954275), 10 anchors, one quotation (NICE's words as the paper quotes them, 9 words). Moderate, single study. The notes' "worse than SSRIs" and "up to 115%" hold; the overestimate is 99-115% against placebo and 19-23% against SSRIs (Results > Publication bias). The inpatient trial is n=52 in the text but 28+28 randomised in Table 2: not used as a number.
- `cl_gen_gabapentinoids_back_pain` (general, section 12, m-stories; page general): Shanthanna et al. 2017 (PMC5557428), 9 anchors. Very low (as the authors rate pain relief), single study. Table 2 (GRADE summary) disagrees with the text: its absolute side-effect figures (e.g. 223 and 850 more per 1,000) differ from the text's absolute increases (14%, 15%), and 850 more per 1,000 on a 180 per 1,000 risk is impossible; the text's figures (and NNH 6 to 8, as in the abstract) are used, and the statement says so. Table 2 also labels the gabapentin pain effect "SMD" where the text says MD on a 0-10 scale; the text is followed.
- `cl_can_sleep_midlife_actigraphy` (cannabis, section 9, m-cannabis; page cannabis): Vu et al. 2026 (PMC13653285), 7 anchors. Low, single study. Corrections to notes.md: the measure is the share of the sleep period spent asleep, not "time asleep in bed"; current users slept LONGER (0.33 h; odds of more than 8 hours 4.60), not less. "Three times the odds" is an odds ratio with a common outcome (75% overall had prolonged waking), so the lines use Table 1's unadjusted 92 in 100 against 68 in 100 instead of "three times as likely". Former users did not differ from never users as groups, though cumulative years still mattered among non-current users (Table 2): the lines do not say former users sleep normally.

Checks: anchor check 26 anchors, 0 to fix; schema valid; three slim cards pass `check_card.py`. Figures not read (not in the text).

## Fix pass after checker 1366 (2026-12-18)

The checker's corrections are carried through. New anchors (ai-located), all checked clean:
- Reboxetine:
  - serious adverse events (Further information on adverse events, 1st paragraph);
  - harms in published against all data (Publication bias, 3rd paragraph);
  - risk of bias (Risk of bias, 1st paragraph);
  - setting as effect modifier and the inpatient trial (remission and response, 3rd paragraph; Discussion, 1st paragraph);
  - possible SSRI underdosing and "conservative" (Discussion, 2nd paragraph);
  - double-blind randomised design (Abstract, eligibility).
- Gabapentinoids: trials of mainly leg pain or spinal stenosis excluded (Discussion, 3rd paragraph).

Changes to the text:
- Gabapentinoids:
  - The side effects are counted separately and their certainty is given in the statement and plain paragraph.
  - Pregabalin "caused" dizziness is now "was linked to" it.
  - The gabapentin interval is stated as including no difference.
- Cannabis:
  - "Increasingly perceived and promoted" as a sleep aid, as the checked anchor carries.
  - Cannabis-years are explained as days of use summed, not years.
  - Waking is given as total time awake.
  - Longer sleep is now compared with people who never used.
  - The authors' reading is marked as untested.
  - Residual confounding is kept in the plain paragraph.
- One cannabis card's "why" is reworded to match.
