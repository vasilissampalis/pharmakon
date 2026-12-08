# Writer 1085, batch h12 (rest of the myth list, batch 12; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h12/_common.md` (paths, files,
hand-over; N = 1085 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Is quitting opioids without medication (detox or rehab alone) the safest way?"
- Papers: Larochelle et al. 2018 (`larochelle_2018`; Annals of Internal Medicine, medication for opioid use disorder after nonfatal overdose and
  mortality, Massachusetts) and Ravndal & Amundsen 2010 (`ravndal_2010`; Drug and Alcohol Dependence, mortality among drug users after discharge from
  inpatient treatment, Norway, likely). The site has `cl_bup_after_stopping`, `cl_opi_treatment_mortality`, `cl_opi_withdrawal_*`: read them. NEW
  answer, likely `cl_opi_detox_vs_medication_deaths`: who was followed, death rates with and without methadone or buprenorphine (hazard ratios with
  intervals), the risk in the weeks after leaving inpatient treatment as Ravndal reports it, and that these are observational (who chose treatment
  differs). Never advice to start or stop a medicine. `myth_section`: `m-opioids`; pages: methadone-buprenorphine, heroin.
## Myth 2: "Is kratom addictive?"
- Papers: Singh et al. 2014 (`singh_2014`; Drug and Alcohol Dependence, kratom dependence, withdrawal and craving in regular users in Malaysia) and Weiss
  & Douglas 2021 (`weiss_2021`; Journal of Addiction Medicine, treatment of kratom use disorder with buprenorphine-naloxone, likely a case series). The
  site has `cl_kra_addictive` (a review's view), `cl_kra_use_survey`, `cl_kra_traditional_use`: read them. PATCH `cl_kra_addictive` with what these
  add: Singh's sample, how dependence was measured and how many met it, withdrawal symptoms reported; Weiss's cases as cases (no denominator). Never
  treatment advice. `myth_section`: `m-opioids`; pages: kratom.
