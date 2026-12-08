# Writer 1082, batch h12 (rest of the myth list, batch 12; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h12/_common.md` (paths, files,
hand-over; N = 1082 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Is Spice just legal weed?"
- Papers: Tait et al. 2016 (`tait_2016`; Clinical Toxicology, systematic review of adverse events of synthetic cannabinoids, likely) and Darke et al. 2020
  (`darke_2020`; Clinical Toxicology, characteristics and circumstances of synthetic cannabinoid-related deaths, likely Australia). The site has
  `cl_scb_vs_cannabis`, `cl_scb_hangover_vs_cannabis`, `cl_scb_zombie_outbreak`: read them. PATCH `cl_scb_vs_cannabis` (or the one it belongs in) with
  what these add: reported harms (kinds, how often, in whom, compared with cannabis where the papers compare), and deaths as counts with their
  circumstances as the paper describes them, with the limits of case series (no denominator: say so). No method of self-harm detail. `myth_section`:
  `m-everyday`; pages: synthetic-cannabinoids, cannabis.
## Myth 2: "Can touching fentanyl make you overdose?"
- Paper: Lynch et al. 2018 (`lynch_2018`; Prehospital Emergency Care, scene safety and fentanyl exposure for emergency responders, likely a position
  paper or review). The site has `cl_fent_touch` and `cl_fent_police_beliefs`: read them. PATCH `cl_fent_touch` with what Lynch adds (what kind of
  paper it is: if a position statement of professional bodies, say so and state its view as theirs; what it says of skin contact, airborne powder and
  real risk to responders). Do not repeat what the answer already says. `myth_section`: `m-stories`; pages: fentanyl-and-analogues.
## Myth 3: "Is codeine a weak, harmless opioid?"
- Paper: Gasche et al. 2004 (`gasche_2004`; NEJM, codeine intoxication associated with ultrarapid CYP2D6 metabolism, a case report). NEW answer, likely
  `cl_opi_codeine_ultrarapid`: one person, what happened, why (the body turns codeine into morphine; some people's genes make far more, faster), what
  else contributed as the paper states (other medicines, kidney function), and that one case shows it can happen, not how often. No amounts except as
  the paper's own study condition where unavoidable; never advice on taking codeine. `myth_section`: `m-opioids`; pages: prescription-opioids.
