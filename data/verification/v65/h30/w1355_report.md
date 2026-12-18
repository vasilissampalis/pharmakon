# Writer 1355, batch h30 (2026-12-18): report

Three new answers, 29 anchors, all from the PMC full texts (`page: "PMC HTML"`). No existing answer covered these questions, so there are no patches.

- `cl_benzo_fish_pollution` (benzodiazepines, section 14, m-stories; pages: benzodiazepines). Rests on brand_2024 (9 anchors) and hellstrom_2016 (5). Low certainty (randomized animal experiments; down for indirectness and imprecision), replicated by the same team. The two studies changed migration in different ways: trout reached the lake less often, while salmon moved downstream faster. The answer says so and keeps the claim as "changed migration". Hellström's authors also suggest the effect might be used to help hatchery smolts migrate; this is stated next to their warning about ecological harm. Predation is given only as the authors' suggestion, which their design could not test.
- `cl_can_covid_outcomes` (cannabis, section 9, m-cannabis; pages: cannabis, nicotine). Rests on griffith_2024 (8 anchors). Very low certainty, single study. The answer also gives the crude death rate, which was lower in people using cannabis (2.6 against 3.9 in 100); after adjustment there was no difference.
- `cl_gen_antidepressant_response` (general, section 12, m-stories; pages: general). Rests on stone_2022 (7 anchors). Low certainty, single study. The "about 15 in 100" is given as the authors' estimate; the answer says plainly that the paper does not show antidepressants do not work. It gives no advice to start or stop a medicine.

Places where the paper disagrees with itself:
- griffith_2024: the Methods call the exposure "current" cannabis use, but the notes to Tables 1 and 2 say any use ever documented at diagnosis. The answer states both. Former smoking is 17 654 in the abstract and Table 1 but 17 645 in Results. Table 1's Jan-Jun 2021 row lists 1025 patients but 8430 hospitalized. Neither figure is used.
- griffith_2024 erratum (PMC11250403, read with the PubMed tools): it corrects only the P value for cannabis and death in Figure 3, to .69. The text and Table 2 already give .69, so nothing used changes.
- stone_2022: the abstract prints "12.2.%"; the Results figure (12.2%) is used.
- hellstrom_2016: group totals (100 per group in the lab and in the field) are the editors' sums from per-trial and per-release counts.

Every paper contributed. For the editor: `cl_nic_covid` (a UK smoking and COVID-19 study) could take griffith_2024's tobacco results (Table 2) as a second source; I did not make that patch.
