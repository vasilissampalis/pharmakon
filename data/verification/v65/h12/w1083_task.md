# Writer 1083, batch h12 (rest of the myth list, batch 12; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h12/_common.md` (paths, files,
hand-over; N = 1083 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "If a doctor prescribed it, can you still overdose on it?"
- Paper: Bohnert et al. 2011 (`bohnert_2011`; JAMA, association between opioid prescribing patterns and opioid overdose-related deaths, US Veterans
  Health Administration, likely). The site has `cl_opi_stopping_painkillers_overdose`, `cl_opi_pain_addiction_rates`, `cl_opi_after_surgery`: read them.
  NEW answer, likely `cl_opi_prescribed_overdose`: who was studied, how many died of overdose, how risk related to the prescribed daily amount and to
  how the prescription was taken (as needed vs regular) as the paper defines it, hazard ratios with intervals. Name dose bands only as the study's
  highest and lowest (common rule); an association in records, not proof of cause; never advice to change a medicine. `myth_section`: `m-opioids`;
  pages: prescription-opioids.
## Myth 2: "Are opioids the strongest choice for long-term pain?"
- Papers: Krebs et al. 2018 (`krebs_2018`; JAMA, SPACE randomized trial, opioid vs non-opioid medicines for chronic back or hip/knee osteoarthritis
  pain over 12 months) and Busse et al. 2018 (`busse_2018`; JAMA, systematic review and meta-analysis of opioids for chronic non-cancer pain). The site
  has `cl_opi_pain_addiction_rates` (addiction, not pain relief): read it. NEW answer, likely `cl_opi_long_term_pain_relief`: Krebs's groups, outcomes,
  differences with intervals and side effects; Busse's pooled differences against placebo and against other treatments, with the size the authors
  call important and the certainty they grade. "No better than" is not "useless": keep each finding's limits and who was and was not studied.
  `myth_section`: `m-opioids`; pages: prescription-opioids.
