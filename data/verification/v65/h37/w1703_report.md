# Writer 1703, batch h37: report

**Myth 8, new answer `cl_gen_good_samaritan_arrest`** (general, section 11, myth section m-policy; pages general, heroin,
fentanyl-and-analogues; very low, single-study, is-associated-with). Rests on hamilton_2021 (11 anchors) and dicksongomez_2025
(11 anchors, one quotation of 7 words). No existing answer covers Good Samaritan laws as its subject. cl_opi_naloxone_risk_compensation
holds McClellan 2018 on these laws and deaths, and that is not repeated here. cl_gen_drug_induced_homicide is a separate topic.
- Hamilton: the abstract gives 3,109 counties and the methods give 3,190. For opioid deaths in year two, the confidence interval is 0.85-0.95
  in the abstract and 0.84-0.96 in the results. Both versions are stated. The PubMed abstract is the same as the manuscript's. Table 2 and the
  figures are not in the PMC text, so every figure comes from the running text. The harm is stated: opioid death rates were 5% higher in the
  year of enactment (1.05, 1.00-1.09). The result for laws without a naloxone law (2% of state-years) is reported with the authors' caution.
- Dickson-Gomez: the methods say only "a midwestern state", and the results name southeastern Wisconsin. The paper gives no counts and no
  interview dates. The claim that a third of police officers made arrests is second-hand and marked so.
- No line tells readers what to do at an overdose. The answer states the harm of delayed calls as the authors give it.

**Myth 15, patch to `cl_opi_naloxone_risk_compensation`** (0.8.2 to 0.9.0, minor bump; certainty very low and status replicated, both
unchanged). 12 anchors from elliott_2026. The lines are replaced in full under m-opioids. The answer was in m-policy on pages.json, so the
editor should move it. The page list is unchanged (heroin, fentanyl-and-analogues, general, prescription-opioids).
- The PMC text has no Table 1, Table 2, Figure 1 or Figure 2, so there are no effect sizes. The notes' line "fewer overdoses, not more" leaves
  something out: at the lowest levels of protection compared with none, risk behaviours and overdoses were higher. This is stated plainly,
  and the authors' "artefact" explanation is reported as their reading. The fall in risk behaviours was not significant in adjusted models
  above 84% protection. The paper calls itself exploratory and not preregistered.

Checks: anchor check 34 of 34 passed; the claim and the patched claim are schema-valid; the patch dry-run is clean; 3 slim cards pass
check_card. Every paper read added something. No automatic filter stopped a step.

**Fix pass after checker 1713 (18 December 2026).** Corrections carried through; checker's line, rate and card fixes kept as applied.
- `cl_gen_good_samaritan_arrest` 0.2.0 to 0.2.1. Three new anchors: hamilton_2021 Abstract, Methods (3,109 counties); hamilton_2021
  Abstract, Results (opioid deaths 0.90, 0.85-0.95, against states without these laws); dicksongomez_2025 Results > 1., 7th paragraph (a
  warrant as an exception). Statement: the laws without a naloxone law now give the authors' own note and explanation (no "read
  cautiously"); the controls say "major county characteristics and key policies"; the note on the text read was removed.
- `cl_opi_naloxone_risk_compensation` 0.10.0 to 0.10.1 (verification back to metadata-verified). Three new anchors from elliott_2026:
  Methods > Additional Time-varying Covariates, 1st paragraph (the overdose questions); Abstract, Results (race and ethnicity, not gender);
  Acknowledgments (exploratory, not preregistered). The statement is unchanged.
- The weak card on prescription-opioids was replaced by a new one: San Francisco pain patients given naloxone had 47% fewer opioid-related
  emergency visits, a link, with groups that differed from the start. There are no doctor or midwife lines, and no advice.
