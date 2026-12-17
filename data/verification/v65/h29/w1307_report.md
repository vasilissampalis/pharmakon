# Writer 1307, batch h29: report (2026-12-18)

All three papers read in full from their PMC text (figures not read).

- **cl_psi_nature_connection** (new; psilocybin, section 5; m-psychedelics; pages psilocybin, lsd, dmt-ayahuasca): kettner_2019, 11 anchors. Leans on cl_psi_nature_politics (Lyons 2018) without repeating it. Very low, single study. The myth's "dropping out" was not measured: stated as such.
- **cl_meth_lung_arteries** (new; methamphetamine, section 9; m-stimulants; page methamphetamine): charoenpong_2023, 8 anchors. Very low, single study. The recognised link (World Symposium) is the introduction's background, marked second-hand.
- **cl_opi_naloxone_untrained** (new; heroin, section 11; m-opioids; pages heroin, prescription-opioids): doesimkins_2014, 8 anchors. Very low, single study. No emergency steps; the plain paragraph points to the site's emergency page.
- **Patch** `patch_v65_w1307.json` to cl_opi_naloxone_risk_compensation (bump minor, 3 anchors): Doe-Simkins' 325 repeat enrollers, with no rise in heroin days but a rise in benzodiazepine or barbiturate days (30% against 23%, p = 0.004), stated as a harm. It goes in a patch because the existing answer covers that question.

Where the paper disagrees with itself (all on PMC HTML):
- kettner_2019: the four-week mean is printed as 4.12 (3.2) and 4.28 (3.4). In the two-year model the four-week rise is only at trend level (p = 0.052), but the abstract calls it significant. The whole-sample model has 233 people and the "restricted" model 291. The abstract's "causal effect" goes beyond an uncontrolled design.
- charoenpong_2023: 35 of 1073 and 15 of 715 are printed as 0.03% and 0.02% (3.3% and 2.1%). CTD cardiomyopathy is 1.8% in Table 1 and 1.7% in the text. The discussion calls MA-PAH's walk distance and haemodynamics worse than IPAH, where the results find them similar or not significantly different. The abstract has men with a worse functional class, but the conclusion finds no sex differences (left out of the answer).
- doesimkins_2014: naloxone success is p = 0.69 in the abstract and 0.70 in Table 2. The abstract says "few differences" and the results say none significant.

Checks: anchor check 30 of 30 clean, claims valid against the schema, patch dry run clean, check_card ok for 3 slim cards.
