# Writer 1084, batch h12 (rest of the myth list, batch 12; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h12/_common.md` (paths, files,
hand-over; N = 1084 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Do people buy street buprenorphine (Suboxone) to get high?"
- Paper: Lofwall & Walsh 2014 (`lofwall_2014`; Journal of Addiction Medicine, review of buprenorphine diversion and misuse, likely). The site has
  `cl_bup_other_opioids`, `cl_bup_fentanyl_withdrawal`, `cl_bup_after_stopping`: read them. NEW answer, likely `cl_bup_street_use_reasons`: what the
  studies the review summarises found on why people use buprenorphine not prescribed to them (to treat withdrawal or self-treat vs to get high), in
  which samples and countries, with each figure marked second-hand (a review's report). Never how to use or get it. `myth_section`: `m-opioids`; pages:
  methadone-buprenorphine.
## Myth 2: "Is methadone or buprenorphine just swapping one addiction for another?"
- Papers: Santo et al. 2021 (`santo_2021`; JAMA Psychiatry, systematic review and meta-analysis of opioid agonist treatment and mortality) and Mattick
  et al. 2009 (`mattick_2009`; Cochrane review, methadone maintenance vs no opioid replacement). The site has `cl_opi_maintenance_works` and
  `cl_opi_treatment_mortality`: read them, and check whether either already cites these papers (search by ref id). PATCH the one each belongs in
  (mortality figures to `cl_opi_treatment_mortality`, treatment retention, heroin use and crime/mortality outcomes of the Cochrane review to
  `cl_opi_maintenance_works`), with rates or ratios and intervals and the certainty as graded. Name plainly that these medicines cause physical
  dependence (the "swap" people mean) where the papers say so, and what changes besides. `myth_section`: `m-opioids`; pages: methadone-buprenorphine,
  heroin.
