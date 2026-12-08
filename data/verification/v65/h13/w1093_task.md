# Writer 1093, batch h13 (rest of the myth list, batch 13; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h13/_common.md` (paths, files,
hand-over; N = 1093 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each; take page ids from the existing answer's entries in `data/site/questions.json` or the claims file names).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Do supervised consumption sites bring crime to the neighbourhood?"
- Paper: Chalfin, del Pozo & Mitre-Becerril 2023 (`chalfin_2023`; JAMA Network Open, overdose prevention centres, crime and disorder in New York City;
  PDF pages). (Levengood 2021 was mis-saved: not in this batch.) The site has `cl_opi_supervised_injection_crime` (Vancouver, Wood 2006, 2004) and
  `cl_opi_sis_deaths_inside`: read them. PATCH `cl_opi_supervised_injection_crime` with New York: the design (which comparison areas, which years), what
  changed in recorded crime, 911 calls and 311 complaints near the two centres compared with the comparison areas, and the paper's own limits (recorded
  crime only, two sites, police deployment). Check every figure on the table's page picture. Keep the statement's scope accurate (now two cities).
  `myth_section`: `m-policy`; pages as the existing answer.
## Myth 2: "Does naloxone make people take more risks with drugs?"
- Papers: McClellan et al. 2018 (`mcclellan_2018`; Addictive Behaviors, US state opioid overdose laws (naloxone access and Good Samaritan laws) and
  opioid use and overdose deaths; PDF pages: an author manuscript, look at page 1) and Winograd et al. 2020 (`winograd_2020b`; Substance Abuse, a scale of
  beliefs that naloxone makes things worse ("risk compensation beliefs"): who holds them, in a survey; check page 1 for the cover page). The site has
  `cl_opi_naloxone_risk_compensation` (Tse 2022 review), `cl_opi_naloxone_programs`, `cl_fent_naloxone_works`: read them. PATCH
  `cl_opi_naloxone_risk_compensation`: McClellan as state-level evidence on whether laws were followed by more self-reported opioid misuse and by
  fewer or more deaths (an association across states, not proof of cause: say so), Winograd as what people believe, which is not what people do (say
  so plainly: a belief survey measures beliefs). `myth_section`: `m-policy`; pages as the existing answer.
