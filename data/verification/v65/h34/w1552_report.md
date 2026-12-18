# Writer 1552, batch h34: report

**cl_coc_river_shrimp** (myth 12, m-everyday; pages cocaine, ketamine, benzodiazepines): Miller et al. 2019 (9 anchors). Cocaine was in all 66 pooled samples of small river animals at 15 Suffolk sites. Most samples were Gammarus pulex, with mayfly larvae, water lice and caddis fly larvae at a few sites. The paper never says "rural", so the answer does not. The source is "unclear" in the paper's words; sewage works appear only as a possible route. Harm was only modelled (low for cocaine). Discrepancies:
- The abstract says lidocaine was in all biota samples, but the Conclusion gives 95%. The Conclusion is followed, and the card notes it.
- Cocaine in the water was below the measurable level at every site, yet the Conclusion lists it among compounds detected in every water sample. The answer says "detected but too low to measure".

Rated low, single study. The answer leans on cl_gen_river_pollution without repeating it.

**cl_her_epigenetic_ageing** (myth 3, m-opioids; heroin): Jones et al. 2023 (11 anchors). The answer says the question is not settled. The paper conflicts with itself: the Results report no significant demographic differences, but the Discussion says the controls were significantly younger (p < 0.0001). Mean ages are 48.1 vs 36.3. Table 1 is not in the PMC text. The telomere and early-death findings are second-hand, from studies the paper cites; the 2013 telomere study the notes mention was not read. Industry ties of two authors are stated. Rated very low.

**cl_fent_teen_overdose_deaths** (myth 6, m-opioids; fentanyl-and-analogues, general): Tanz et al. 2022 (10 anchors). The paper's own figure is +109% in median monthly deaths. The 94% rise and the fall in school drug use are cited from other reports and marked second-hand. "Stronger drugs, not more use" is the authors' suggestion. Routes, the self-harm history and no-pulse details are left out under the children's rules. There is no help line: that is the senior author's text. Rated low.

Checks: anchor check 30 of 30 clean; schema valid; the three slim cards pass check_card. Every paper was used. No filter stopped a step.

## Fix pass (checker 1562)
All corrections are carried through; the checker's fixed lines, cards and rate line are kept. There are three new anchors (ai-located):
- `miller_2019b`: Materials and methods > Sample collection, 1st paragraph (July 2018 and the animals sampled).
- `jones_2023c`: Results > Participants, 1st paragraph (the Results sentence on group differences, which conflicts with the Discussion).
- `tanz_2022`: footnote ††† (the definition of a potential bystander).

Dropped: "pooled", the spot-sampling limit, the competing interests, early death from natural causes, the 16% fentanyl classing and "point the other way".

Changed:
- The dry spell now says run-off was likely minimal.
- The heroin answer says "people of African ancestry", uses the authors' own hedge and says "some long-term illnesses".
- The teen answer dates the survey decline to 2019–2020 and says "no response was recorded".

New cards, each drawn from the statement's checked anchors:
- ketamine: likely the first report of ketamine in water animals;
- benzodiazepines: the model rated alprazolam's chance of an effect above cocaine's.

The heroin card statement was cut to 25 words.

validate.py: 13 hard failures, all `cl_ghb_alcohol_medicine` / `sc_guiraud_2022` (writer 1556's), none mine.
