# Writer 920, batch s02 (2026-12-06)

## Myth 1: heroin too strong (patch `cl_opi_overdose_too_much`, 0.1.3 to 0.2.0)
Nine new anchors. Darke et al. 1997 (PDF pages): 39 deaths v 82 living people with morphine; medians 0.35 v 0.09 mg/L, wide overlap; alcohol 51% v 1%. Darke et al. 1999: fortnightly purity explains 32% (mean), 25% (highest), 16% (range), 40% together; this is the review's "a third in Australia". Statement, plain, magnitude, population, comparator, grade notes updated. Rating and status unchanged (very low, mixed).
- Darke 1997: the abstract and Discussion say a third of the living were above *twice* the toxic level; the Results say above 0.16 mg/L, and 90% of the living were at or below 0.30 mg/L. Used the Results.

## Myth 2: experienced people (new `cl_opi_experienced_overdose`, section 6)
Rests on Darke et al. 1996b (7 anchors, one from Darke 1997: 53% ever overdosed).
- Page numbering: PDF page 1 is printed p. 405, not a cover. I renamed the scratch text files (pcover1 to p405 ... p410 to p411, the empty last page to pend8). The originals are kept in `s02/darke_1996b_orig_w920`. Checkers need the renamed folder.
- p. 408 prints OR 3.03 for 67% v 59%, which is not possible. Table 3 is headed n = 329, but only the 225 who had overdosed could answer (editors' count).

## Myth 3: Molly (new `cl_mdma_molly`, section 14)
A new answer, not a patch: `cl_mdma_pill_content` covers European tablets, and neither of its sources looks at the name.
- The task calls Saleemi "US seizures". They are samples people brought to DanceSafe's free on-site testing (colour reagents). The PDF is the OnlineFirst version, printed pp. 1–5, cited as pp. 1056–1060. The Figure 1a shares and the Figure 2 counts are editors' readings. Figure 2's percentages mix denominators.
- Palamar: the abstract and Table 2 give 29.2% for "those reporting no use". That is 14 of all 48; the Results give 14 of 34 (41.2%). Used 41.2%.

## Checks
Anchor check: 25 anchors, 0 to fix. Both claims pass the schema. The patch dry run is clean. All 5 slim cards pass check_card.
