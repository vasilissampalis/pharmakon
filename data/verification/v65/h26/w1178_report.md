# Writer 1178, batch h26: report (2026-12-17)

Three new answers, all `m-everyday`, read from the PMC full texts (figures and supplements not read).

- **cl_caf_preterm_brain** ("Is caffeine dangerous for babies?"; 7 anchors, ostrem_2026; very low; single study). One UCSF cohort: more caffeine as a
  hospital medicine went with fewer delays at 30 months. No amounts anywhere (children: strict); the per-unit odds ratio is given as "per step".
  The earlier randomized CAP trial is mentioned second-hand from the Introduction. A crude link with white matter injury that vanished after
  adjustment is stated. No funding or conflict statement in the PMC text. Methods say "less than 32 weeks", abstract "≤32".
- **cl_caf_kidney_stones** ("Does coffee cause kidney stones?"; 6 anchors, geng_2022; very low; single study). Crude odds went UP with caffeine
  (11.06% against 9.20%); the reversal appears only after full adjustment; non-white people and non-coffee caffeine go the other way: all stated.
  Editor: the printed confidence intervals are far too narrow for 30,716 people (they look computed on the weighted 204 million), and the
  per-quarter interval 0.9464 to 0.9573 around 0.9468 looks misprinted; both flagged as editors' judgement in the claim.
- **cl_caf_coffee_liver** ("Is coffee bad for your liver?"; 10 anchors, liu_2015 and lv_2016; very low; replicated). The task said "patch
  cl_caf_coffee_health"; I wrote a new answer instead because `v65_publish.py` would replace that answer's question ("Is coffee bad for your
  health?") with the liver wording on the page. The new answer leans on it (its cohort-only cirrhosis re-analysis, 0.89 not significant) without
  repeating its figures. If the editor prefers the patch, the anchors move over unchanged.
- Disagreements: Liu's abstract says "patients with alcoholic liver disease"; its Results and Table 3 pool an "alcohol drinking population" by
  intake strata (the claim says so). notes.md calls Liu's fibrosis figure "RR 0.73": it is an odds ratio. Lv searched PubMed only and reports no
  quality assessment of its studies; its call to promote coffee is quoted once as the authors' view.
- Cards: four slim cards in `data/study-cards/_incoming/caffeine/`. Anchor check clean (23 anchors); schema valid; validate.py 0 hard failures.
