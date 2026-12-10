# Writer 1106, batch h16 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h16/_common.md` (paths, files,
hand-over; N = 1106 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Does drug testing at work make workplaces safer?"
- Paper: Pidd & Roche 2014 (`pidd_2014`; Accident Analysis and Prevention; a systematic review of workplace drug testing and safety outcomes). How many
  studies, designs, which industries and countries, what they found on accidents and injuries, the quality appraisal, and the review's own conclusion with
  its hedges. "No good evidence that it works" is not "it does not work": keep the review's words. `cl_gen_school_drug_testing` exists: lean on it, do not repeat.
  `myth_section`: `m-policy`; pages: `general`.

## Myth 2: "Would you know if your drugs had fentanyl in them?"
- Papers: Amlani et al. 2015 (`amlani_2015`; Harm Reduction Journal; urine screens of people at a Vancouver supervised injection site compared with what they
  said they took) and Ciccarone et al. 2017 (`ciccarone_2017`; International Journal of Drug Policy; qualitative interviews on how people who use heroin
  perceive fentanyl in it). Amlani: how many tested positive for fentanyl, how many of those knew or suspected it, by what they reported using. Ciccarone:
  what people said about telling fentanyl apart by taste, colour, effect; it is qualitative: views, not measured accuracy. Check `cl_dc_fts_detects_fentanyl`,
  `cl_fent_fake_pills`, `cl_dc_*`: lean, do not repeat. The practical safety point in the papers (testing, not using alone) only as the papers state it.
  `myth_section`: `m-opioids`; pages: `fentanyl-and-analogues`, `heroin`, `drug-checking`.

## Myth 3: "Is weed being laced with fentanyl?"
- Papers: Hopwood et al. 2020 (`hopwood_2020`; J Am Pharm Assoc) and Le et al. 2023 (`le_2023`; Cureus): each a single case report. Say exactly that:
  two cases, what each reported (what was found, how it was confirmed or not: was the cannabis itself tested?), and that case reports cannot show how common
  it is. A third paper on this (Ashraf et al. 2024) was retracted and must not be cited or mentioned as evidence. If police or media claims are mentioned in
  the papers, they are the papers' background, not findings. Check `cl_fent_*` and `cl_can_*` for anything on this.
  `myth_section`: `m-cannabis`; pages: `cannabis`, `fentanyl-and-analogues`.
