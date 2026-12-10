# Writer 1114, batch h17 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h17/_common.md` (paths, files,
hand-over; N = 1114 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Does weed make you more creative?"
- Papers: Kowal et al. 2015 (`kowal_2015`; Psychopharmacology; a randomized, double-blind, between-groups trial in regular cannabis users: a lower or a
  higher amount of vaporized THC against placebo, then divergent and convergent thinking tasks) and LaFrance & Cuttler 2017 (`lafrance_2017`;
  Consciousness and Cognition; sober cannabis users against non-users on self-rated and tested creativity, and whether personality, openness to
  experience, explains the difference). Say what each found (groups, sizes, which task changed and which way), and what it cannot show (Kowal: acute
  effects in regular users only, small groups; LaFrance: a cross-sectional comparison, not cause and effect). Amounts in the plain lines and cards: none
  ("a stronger amount" in words, if needed). Check `cl_can_*` for anything on creativity first (probably none).
  `myth_section`: `m-cannabis`; pages: `cannabis`.

## Myth 2: "Do psychedelics make you more creative?"
- Papers: Mason et al. 2021 (`mason_2021`; Translational Psychiatry; a double-blind, placebo-controlled, parallel-group trial of psilocybin in healthy
  people: creative thinking during the effects and seven days later, with brain imaging) and Wießner et al. 2022 (`wiener_2022`; Journal of
  Psychopharmacology; a randomized, double-blind, placebo-controlled crossover trial of LSD in 24 healthy volunteers with a battery of creativity tasks).
  The point people want: "more creative" splits into different things that moved in different directions (ideas rated as new or insightful vs ideas
  that are useful, task performance during vs after). Give each direction with its numbers as the papers report them; keep imaging findings to what the
  answer needs (a model's prediction is not a measurement). Limits: healthy volunteers, single sessions, one amount each (study conditions only).
  `cl_psi_microdosing` touches creativity: read it and do not repeat it. (Do not use or mention `cl_lsd_microdosing`: held.)
  `myth_section`: `m-psychedelics`; pages: `psilocybin`, `lsd`.

## Myth 3: "Is 1P-LSD a different drug from LSD?"
- Paper: Grumann et al. 2020 (`grumann_2020`; Drug Testing and Analysis; accepted manuscript, cite PDF pages; a small study in volunteers measuring
  1P-LSD and LSD in blood over time and the subjective effects). The myth: that 1P-LSD is its own, different (often "legal") drug. Say what the blood
  measurements show about 1P-LSD becoming LSD in the body, how many people took part, and what the effects ratings show, with the study's limits.
  The study gave it by two routes: never compare the routes for strength or speed in the lines or cards, and no amounts outside the anchors' study
  conditions. No statements about the law unless the paper itself states them (and then only as it states them). Check `cl_lsd_*` first.
  `myth_section`: `m-psychedelics`; pages: `lsd`.
