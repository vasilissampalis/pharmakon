# Writer 1091, batch h13 (rest of the myth list, batch 13; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h13/_common.md` (paths, files,
hand-over; N = 1091 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each; take page ids from the existing answer's entries in `data/site/questions.json` or the claims file names).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Is kratom bad for your mental health, or does it help?"
- Papers: Swogger & Walsh 2018 (`swogger_2018`; Drug and Alcohol Dependence, systematic review of kratom use and mental health) and Yang, Müller & Singh
  2024 (`yang_2024`; systematic review and multilevel meta-analysis, cite PDF pages). The site has `cl_kra_use_survey`, `cl_kra_addictive`,
  `cl_kra_traditional_use`: read them. Likely a NEW answer (`cl_kra_mental_health`): what the reviews found on mood, anxiety and other mental health in
  people who use kratom (in which designs: surveys, self-report, case reports; how many studies and people), help as well as harm, with each finding's
  limits beside it (self-report, no comparison group, cross-sectional: say so). Where the meta-analysis pools, give the pooled figure with its
  interval and what it compares, from its table checked on the page picture. `myth_section`: `m-everyday`; pages: kratom.
## Myth 2: "Is kratom an opioid?"
- Papers: Kruegel et al. 2016 (`kruegel_2016`; JACS, synthetic and receptor-signalling study of the mitragyna alkaloids) and Kruegel et al. 2019
  (`kruegel_2019`; ACS Central Science, 7-hydroxymitragynine as an active metabolite of mitragynine). `cl_kra_addictive` cites Kruegel & Grundmann 2018:
  read it first and do not repeat it. NEW answer likely (`cl_kra_opioid`) or a patch where these only add to what it says: kratom's main alkaloid acts at
  opioid receptors in cell assays (which receptors, partial or full, the G-protein vs beta-arrestin finding as the paper states it), and in mice much of
  its pain-relieving effect comes from a metabolite made in the body (7-hydroxymitragynine), with what the paper says of its other effects in mice.
  Label every cell and animal finding as such; nothing stated as a human fact that these papers did not test in people. Say what "an opioid" means in
  plain words (acts on the same receptors as morphine) and that a chemical's receptor action alone does not tell how people experience it.
  `myth_section`: `m-everyday`; pages: kratom.
