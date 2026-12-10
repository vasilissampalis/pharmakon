# Writer 1116, batch h17 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h17/_common.md` (paths, files,
hand-over; N = 1116 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Is it dangerous to take mushrooms while on antidepressants?"
- Papers: Malcolm & Thomas 2022 (`malcolm_2022`; Psychopharmacology; a review of serotonin toxicity and serotonergic psychedelics combined with
  serotonergic medicines: mechanisms, case reports, which combinations carry which risk) and Becker et al. 2022 (`becker_2022`; Clinical Pharmacology
  & Therapeutics; a randomized, double-blind, placebo-controlled crossover trial in healthy people: psilocybin after two weeks of escitalopram or of
  placebo; effects, bad effects, heart and blood pressure, blood levels). A mixing question: risk facts only, as the papers give them (which
  combinations are of most concern and why, what the trial measured and found), never advice to take, stop, pause or time a medicine, and the safe
  line is "ask the doctor or pharmacist who prescribed it". Limits: Becker, healthy volunteers, one medicine, two weeks of it; Malcolm, a review
  (second-hand figures; say whose). Read `cl_mix_serotonin_toxicity`, `cl_psi_vs_escitalopram`, `cl_mdma_antidepressants`, `cl_mix_mdma_serotonergic`
  first: patch `cl_mix_serotonin_toxicity` if it already holds this question's answer, else a new answer (`cl_mix_*` in `data/claims/interactions.json`'s lane).
  `myth_section`: `m-psychedelics`; pages: `psilocybin`, `interactions` (and `lsd` only if the answer covers LSD as the papers do).

## Myth 2: "Does naloxone still help when 'tranq' (xylazine) is in the drugs?"
- Papers: Perrone et al. 2024 (`perrone_2024`; Annals of Emergency Medicine; the report of a US National Institute on Drug Abuse Clinical Trials Network
  meeting: what clinicians and experts advise for people exposed to opioids mixed with xylazine; an expert report, not a trial: say so) and Love et
  al. 2023 (`love_2023`; Clinical Toxicology; a prospective cohort in nine US emergency departments: adults treated for opioid overdose, with and
  without xylazine in their blood, and how their outcomes differed). The fact people need: what naloxone does and does not reverse here, and what the
  cohort found, with its limits (people who reached hospital alive; what was and was not measured). No amounts (of naloxone or any drug), no first-aid
  steps or signs to act on (the site's emergency text is the senior author's own): the papers' findings and the experts' view, labelled as such.
  Read `cl_fent_naloxone_works`, `cl_dc_xylazine_strips`, `cl_ket_horse_tranquilliser` first (lean on them, do not repeat them).
  `myth_section`: `m-opioids`; pages: `fentanyl-and-analogues`, `heroin`.

## Myth 3: "Does weed help PTSD?"
- Paper: Bonn-Miller et al. 2021 (`bonn-miller_2021`; PLOS ONE; a randomized crossover trial in US military veterans with PTSD: three smoked cannabis
  preparations against placebo, symptom change after three weeks). Say what changed in every group, what the comparison with placebo showed, and
  what it cannot show (sample, length, the crossover's second stage, the placebo group's own improvement). "No significant difference" is not "no
  effect" and not "it works". Amounts are study conditions only (none in the lines or cards). Read `cl_can_mental_health_treatment` and
  `cl_can_med_other_conditions` first: patch one if it already holds this, else a new answer.
  `myth_section`: `m-cannabis`; pages: `cannabis`.
