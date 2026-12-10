# Writer 1117, batch h17 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h17/_common.md` (paths, files,
hand-over; N = 1117 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Can ibogaine cure addiction?"
- Papers: Köck et al. 2022 (`kock_2022`; Journal of Substance Abuse Treatment; a systematic review of clinical data on ibogaine and noribogaine: 24
  studies, what kinds, what they report on withdrawal, craving and use, and the adverse events and deaths), Koenig & Hilber 2015 (`koenig_2015`;
  Molecules; a review of ibogaine and the heart: heart rhythm changes, case reports of deaths, and the cell and animal work on why) and Noller et al.
  2018 (`noller_2018`; American Journal of Drug and Alcohol Abuse; an observational study of 14 people treated with ibogaine for opioid dependence in
  New Zealand, followed for 12 months; no control group). "Cure" is the myth: give what the studies found and how strong it is (no controlled trial
  in the review? say what the review says), and the heart risk as plainly as the hopes, with second-hand figures marked as the reviews' and cell or
  animal findings labelled. No amounts, no "how to". Ibogaine has no page: `data/claims/general.json`'s lane, substance `general`, id `cl_ibo_*`.
  `myth_section`: `m-psychedelics`; pages: `general`, `heroin` (Noller's people were dependent on opioids; add another drug page only if the answer
  serves its readers).

## Myth 2: "Do kratom colours (red, green, white) really differ?"
- Paper: Todd et al. 2020 (`todd_2020`; Scientific Reports; lab tests of 50 commercial kratom products bought in the US: their alkaloid content and two
  chemical types, DNA checks, opioid receptor binding and liver enzyme inhibition in lab assays). The editor found no comparison by colour in the
  main text (only that the products' chemistry varied and that labels did not reflect it); check this yourself. If the paper carries no colour
  comparison, write the answer only on what it does carry (products differ in ways the label does not tell), saying plainly that the colours were not
  compared in it; if that does not answer the question honestly, write no answer and say why in your report (its supporting Table S1 is not in
  hand: name it in the report if the answer needs it). Lab findings stay lab findings (not effects in people). Read the `cl_kra_*` answers first.
  `myth_section`: `m-opioids`; pages: `kratom`.

## Myth 3: "Do weed shops bring crime to the neighbourhood?"
- Paper: Kepple & Freisthler 2012 (`kepple_2012`; Journal of Studies on Alcohol and Drugs; an ecological, cross-sectional study of 95 census tracts in
  Sacramento in 2009: density of medical cannabis dispensaries and violent and property crime rates, with neighbourhood factors accounted for). Say
  what was and was not associated, before and after the neighbourhood factors, and the limits (one city, one year, medical dispensaries, police
  records, areas not people, a snapshot). "No link found" is not "shops lower crime" or "never any crime". `cl_opi_supervised_injection_crime` asks the
  same of another place: lean on its form, do not repeat it.
  `myth_section`: `m-policy`; pages: `cannabis`.
