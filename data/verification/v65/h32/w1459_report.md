# Writer 1459, batch h32: report

Three new answers from PMC full texts; none repeats an existing answer (the first leans on cl_gen_words_labels_stigma).

- **cl_gen_genetic_story_stigma** (general, section 11, m-addiction; pages general, prescription-opioids, methamphetamine). Siddiqui & Rutherford 2023, one randomized online experiment (MTurk, 2 x 126; country not stated). 9 anchors. No detectable effect of the articles on stigma; they barely moved belief in biology (p = 0.056; 0.50), a weak test. Correlations: "clear-cut category" belief went with stigma more strongly than biological belief. Grade: high, minus risk of bias and imprecision, low. single-study.
- **cl_coc_coca_deforestation** (cocaine, section 10, m-stimulants; page cocaine). Rivadeneyra et al. 2023, cross-sectional spatial regression of 1,060 municipalities. 11 anchors. National direct 0.164 SD, spillover 0.784; significant in regions B and C, not A (spillover only) or D. Laundering/airstrips kept as the authors' unmeasured idea; reverse causality named. Funding not stated. Low (association as worded), single-study.
- **cl_nic_pets_secondhand_smoke** (nicotine, section 9, m-everyday; page nicotine). Cerquetella et al. 2026, scoping review (PubMed only, no appraisal), figures second-hand. 9 anchors. 6 of 11 patient studies significant, 3 none; cotinine in pets; no e-cigarette study. Very low, status mixed.

## Paper against itself
- Cerquetella: text gives urothelial carcinoma 35.5% vs 15.5% by cotinine; Table 2 gives 18/51 (35.3%) vs 6/40 (15.0%): table used. Text gives p = 0.001 for Ki67 and number of household smokers; table r = 0.641, p = 0.018 (not used).
- Siddiqui: methamphetamine reliability sentence compares the "non-biological" subscale with itself (0.83 vs 0.77); the second should read biological.
- Rivadeneyra: Table 4 Region B W·PC1 SE 0.076 looks mistyped (not used).
- notes.md calls the Siddiqui sample "US adults"; the paper does not state a country (paid in Canadian dollars).

Checks: v65_anchorcheck 29 anchors, 0 to fix; claims valid against the schema; check_card 3 ok.

## Fix pass (checker 1469)
- Pets: the checker's corrections for n=24, 27 and 28 were applied one anchor late. Moved to their anchors (nulls, Discussion, limits); bladder and e-cigarette anchors restored, ai-located for a check. Funding and conflicts out of the statement.
- Coca: causal reading now from the Discussion; new anchors for ODC overflights, region names, eight model types.
- Genetic: plain says "did not detectably differ"; new meth card (biological belief, kinder views: false).
