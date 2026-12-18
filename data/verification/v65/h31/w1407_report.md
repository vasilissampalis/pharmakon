# Writer 1407, batch h31: report

Three new answers, in `data/claims/_incoming/v65_w1407.json`; no existing answer covers these subjects (searched data/claims for mosquito, malaria, doping, WADA, antipsychotic prescribing), so no patch.

- `cl_alc_beer_mosquitoes` (alcohol, section 6, m-everyday, page alcohol): lefevre_2010, 9 anchors. 43 men in Burkina Faso randomly given local beer or water; mosquito flight in a Y-tube, not bites or infections. Grade starts high (randomized), down 1 indirectness and 1 imprecision: low. The amount of beer (stated in the paper) is left out.
- `cl_caf_doping_samples` (caffeine, section 10, m-everyday, page caffeine): aguilarnavarro_2019, 13 anchors. Urine concentrations and intakes left out. Low.
- `cl_gen_antipsychotics_no_psychosis` (general, section 10, m-stories, page general): marston_2014, 12 anchors. Doses and durations left out. Low.

Where the abstract and the paper's pages disagree:
- marston_2014: the abstract prints the deprivation IRR as 3.487 with an interval of 3.567 to 3.606; Table 1 and the Results text give 3.587. The table is used, and the statement says so.
- aguilarnavarro_2019: the abstract gives the 2015 median as 0.85, Results as 0.9 (rounding; no level is used in the answer). The abstract lists rowing and weightlifting among sports with a significant rise from 2004 to 2015; Results say their 2015 values differ from 2004 only. The statement follows Results. The lab changed its instrument settings in 2015 (Methods 2.1), which the paper does not discuss; this is noted in the limits as an editors' note.
- lefevre_2010: no disagreement. Without beer, the mosquitoes did not prefer human odour to outdoor air at all in this set-up. This limit is stated.

Checks: anchor check 34 anchors, 0 to fix; the three claims are valid against the schema; the three slim cards pass check_card.py. No papers were left unused. No automatic filter stopped any step.
