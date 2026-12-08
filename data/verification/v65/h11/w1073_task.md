# Writer 1073, batch h11 (rest of the myth list, batch 11; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h11/_common.md` (paths, files,
hand-over; N = 1073 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Can cannabis or CBD treat anxiety and depression?"
- Paper: Black et al. 2019 (`black_2019`; Lancet Psychiatry, systematic review and meta-analysis of cannabinoids for mental disorders; Crossref lists a
  2020 correction, see _common.md). The site has `cl_can_med_other_conditions` (anxiety and depression among others) and `cl_can_cbd_epilepsy`: read them.
  NEW `cl_can_mental_health_treatment` if Black carries what the present answer cannot (which disorders, how many trials and people, pharmaceutical THC
  or CBD vs whole plant, the effect estimates, certainty as GRADEd by the authors, adverse events), otherwise PATCH `cl_can_med_other_conditions`.
  Never advice to start, stop or change a treatment. `myth_section`: `m-cannabis`; pages: cannabis.
## Myth 2: "Is medical cannabis a strong painkiller for chronic pain?"
- Paper: Wang et al. 2021 (`wang_2021`; BMJ, medical cannabis or cannabinoids for chronic non-cancer and cancer-related pain, systematic review and
  meta-analysis of randomised trials). The site has `cl_can_med_chronic_pain`, `cl_can_nerve_pain_trial`: read them. PATCH `cl_can_med_chronic_pain`
  with what Wang adds (how many trials and people, the size of the pain change on its scale against the minimally important difference, how many in 100
  got an important improvement, certainty, side effects), each as the paper states it. `myth_section`: `m-cannabis`; pages: cannabis.
