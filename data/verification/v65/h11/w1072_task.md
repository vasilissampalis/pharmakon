# Writer 1072, batch h11 (rest of the myth list, batch 11; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h11/_common.md` (paths, files,
hand-over; N = 1072 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Does smoking weed cause cancer?"
- Paper: Ghasemiesfe et al. 2019 (`ghasemiesfe_2019`; JAMA Network Open, systematic review and meta-analysis of marijuana use and head and neck, lung
  and testicular cancer, likely). The site has `cl_can_smoked_cancer` (pooled case-control) and `cl_can_cures_cancer`: read them. PATCH
  `cl_can_smoked_cancer` with what this adds (which cancers, how many studies, estimates with their intervals, certainty as the authors grade it, tobacco
  as a confounder). "No association found" is not "safe": keep each finding's limits. `myth_section`: `m-cannabis`; pages: cannabis.
## Myth 2: "Does weed cause schizophrenia?"
- Paper: Kuepper et al. 2011 (`kuepper_2011`; BMJ, continued cannabis use and risk of incidence and persistence of psychotic symptoms, 10-year cohort).
  The site has `cl_can_psychosis_causation`, `cl_can_psychosis_frequency`, `cl_can_psychosis_potency`, `cl_can_schizophrenia_trends`: read them. PATCH the
  one it belongs in (most likely `cl_can_psychosis_frequency` or `cl_can_psychosis_causation`): the cohort, what was measured (psychotic SYMPTOMS, not a
  diagnosis of schizophrenia: say so), the odds ratios with intervals, and what the design can and cannot say about cause. `myth_section`: `m-cannabis`;
  pages: cannabis.
## Myth 3: "Does weed make you lazy?"
- Paper: Lac & Luk 2018 (`lac_2018`; Prevention Science, testing the amotivational syndrome, likely a longitudinal study). The site has `cl_can_motivation`
  (already cites Pacheco-Colón 2018: do not re-cite it): read it. PATCH it with what Lac & Luk found (sample, design, direction over time, effect sizes,
  limits). `myth_section`: `m-cannabis`; pages: cannabis.
