# Writer 1100, batch h14 (the rest of the myth list; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h14/_common.md` (paths, files,
hand-over; N = 1100 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each; take page ids from the existing answer's entries in `data/site/questions.json` or the claims file names).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat. A paper that adds nothing the
answer lacks gets no anchor and one line of reason in your report.

## Myth 1: "Do supervised consumption sites bring crime to the neighbourhood?"
- Paper: Levengood et al. 2021 (`levengood_2021`; American Journal of Preventive Medicine 61(5), 738-749; systematic review of supervised injection
  facilities' outcomes; printed pages). Re-saved by him: the right file now. The site has `cl_opi_supervised_injection_crime` (now Vancouver and New York:
  Wood 2006, 2004; Chalfin 2023) and `cl_opi_supervised_injection`, `cl_opi_sis_deaths_inside`: read them. PATCH
  `cl_opi_supervised_injection_crime` with what the review found on crime and public disorder (how many studies, where, what they measured, what they
  found), its quality appraisal, and its limits (most studies from two sites, observational designs). If the review's crime studies are the same
  Vancouver and Sydney papers the answer already cites, say that they overlap (a review's count is not new evidence). Any part on other outcomes
  (overdose deaths, HIV, treatment uptake) goes to `cl_opi_supervised_injection` only where it adds what that answer lacks (patch it, myth_section
  `m-policy`).
  `myth_section`: `m-policy`; pages as the existing answer.

## Myth 2: "Is alcohol more harmful than heroin or crack?"
- Paper: Bonomo et al. 2019 (`bonomo_2019`; J Psychopharmacol 33(7), 759-768; the Australian drug harms ranking: an expert panel scored 22 drugs on
  harm criteria, multi-criteria decision analysis; printed pages) with its corrigendum (see _common.md: the cost of harms from others' drinking). The site
  has `cl_gen_harm_ranking` (Nutt 2010, van Amsterdam 2015 and others; read it whole). PATCH it with Australia: who scored (how many experts, from what
  fields, one day's workshop), the top-ranked drugs overall and for harm to users and to others (from the figure's page picture: say these are readings
  off a figure where they are), what the panel said about alcohol, and the method's limits (an expert panel's weighted judgement, not measured harm;
  weights chosen by the panel; the paper's own limits). A panel's scores are judgements: never write them as measured facts.
  `myth_section`: `m-policy`; pages as the existing answer.

## Myth 3: "Does naloxone make people take more risks with drugs?"
- Paper: Seal et al. 2005 (`seal_2005`; Journal of Urban Health 82(2), 303-311; pilot study in San Francisco: 24 people who inject drugs (12 pairs)
  trained in overdose response, CPR and naloxone, followed 6 months; printed pages). The site has `cl_opi_naloxone_risk_compensation` (Tse 2022;
  McClellan 2018; Winograd 2020) and `cl_opi_naloxone_programs`: read them. PATCH the risk-compensation answer with what Seal measured on drug use
  before and after (heroin use, other drugs), with the numbers from the tables' page pictures, and its limits (24 people, no comparison group,
  self-report, 6 months, a pilot). The overdose-response outcomes (witnessed overdoses, CPR, naloxone given, all survived) go to
  `cl_opi_naloxone_programs` only where they add what it lacks. Never any amount or how to give naloxone.
  `myth_section`: `m-policy`; pages as the existing answer.
