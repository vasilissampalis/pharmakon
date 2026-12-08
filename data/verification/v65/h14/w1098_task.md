# Writer 1098, batch h14 (the rest of the myth list; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h14/_common.md` (paths, files,
hand-over; N = 1098 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each; take page ids from the existing answer's entries in `data/site/questions.json` or the claims file names).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat. A paper that adds nothing the
answer lacks gets no anchor and one line of reason in your report.

## Myth 1: "Does smoking weed cause lung cancer?"
- Paper: Hashibe et al. 2006 (`hashibe_2006`; Cancer Epidemiology, Biomarkers & Prevention 15(10), 1829-1834; population-based case-control study in
  Los Angeles of lung and upper aerodigestive tract cancers; printed pages). Card: `data/study-cards/_incoming/cannabis/sc_hashibe_2006.json` (round-d
  reader 865: a lead; check what you use on the page). The site has `cl_can_smoked_cancer` (0.8.0, section 7: Zhang 2015 pooled analysis via
  Ghasemiesfe 2019, Callaghan 2013 Swedish conscripts, NASEM 2017; read it whole). PATCH it with Hashibe: who was studied (cases, controls, ages,
  where, how use was measured), the main result for lung cancer and for the other cancers by amount of use (odds ratios with intervals, from the tables'
  page pictures), the adjustment for tobacco, and the paper's own limits (recall, participation rates, few heavy users who never smoked tobacco). It was
  meant to replace Tashkin 2013's second-hand Los Angeles figures in the earlier held patch: if the current answer relays any such second-hand figure,
  say in your report. Keep the verdict honest both ways: no association found in a case-control study is not "safe".
  `myth_section`: `m-cannabis`; pages: `cannabis`.

## Myth 2: "What does smoking weed do to your lungs?"
- Paper: Tashkin 2013 (`tashkin_2013`; Annals ATS 10(3), 239-247; a single-author narrative review; printed pages). Card: `sc_tashkin_2013` in
  `data/study-cards/cannabis.json` (its own notes list figures that look misprinted and two sets of group sizes: use only what is internally consistent
  or checked against a table). The site has `cl_can_smoked_lungs` (0.4.1, section 7: NASEM 2017, Ghasemiesfe 2018, Pletcher 2012, Muheriwa-Matemba 2024,
  Vozoris 2022, Cousijn 2018; read it whole). PATCH it only with what Tashkin adds that the answer lacks (for example airway findings in bronchoscopy
  studies, the lung-function pattern, what is not found), each labelled as the review's second-hand account where it relays others' studies, with the
  study sizes; a review's view is a view, not a finding. Reader 870's verdicts on the old held patch
  (`data/verification/pdf-2026-12-03/round2/out_reader870.json`, tasks 1 to 12) name traps (Dunedin figures are for the dependent group only; the
  review's hedges "appear", "it seems likely").
  `myth_section`: `m-cannabis`; pages: `cannabis`.
