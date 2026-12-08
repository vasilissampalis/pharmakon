# Writer 1079, batch h11b (follow-up to h11; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h11b/_common.md` (paths, files,
hand-over; N = 1079 there). Then this file. Date to write: 2026-12-08.

## Myth: "Is driving high safe, or safer than driving drunk?"
- Paper: Simmons et al. 2022 (`simmons_2022`; Addiction, systematic review and meta-analysis of the effects of cannabis and alcohol on driving
  performance and driver behaviour, mostly simulator and on-road experiments, likely). It is the only paper to read (brubacher_2019 is already in the answer).
- The answer published today is `cl_can_driving_crash_risk` (in data/claims: read it, and `cl_can_driving_skills`, `cl_mix_cannabis_alcohol_driving`,
  `cl_can_thc_impairment_duration`). PATCH `cl_can_driving_crash_risk` with what Simmons adds, if it fits that answer (how cannabis and alcohol each
  changed driving measures in experiments: which measures, effect sizes with intervals, the comparison with alcohol, together, and the limits:
  experiments are not crashes); if it belongs better in `cl_can_driving_skills` or `cl_mix_cannabis_alcohol_driving`, patch that one instead and say why.
  Keep the published answer's short line true; update lines and cards in w1079_simple.json for every answer you patch. `myth_section`: `m-cannabis`;
  pages: cannabis.
