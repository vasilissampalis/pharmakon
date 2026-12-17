# Writer 1251, batch h28: report (2026-12-18)

## cl_nic_few_a_day (hackshaw_2018; nicotine, section 9, m-everyday; page nicotine)
7 anchors. Meta-analysis of 141 cohorts: one cigarette a day carries 46% (men) / 31% (women) of the excess heart-disease risk of 20 a day (53% / 38% adjusted); stroke 41% / 34% (64% / 36% adjusted); about 5% expected if linear. Grade moderate (low, up one for dose-response), replicated. Cutting-down figures (Results > Heterogeneity and bias, P3) are second-hand, marked so.
- Correction k5035 (BMJ 2018;363:k5035): PubMed holds no abstract or text for it (PMID 30487298), so all headline figures are the abstract's as PubMed holds it (identical in pmc.txt) and Table 2, which repeats the adjusted ones. The cut-down figures come from outside the abstract; drop them if k5035 turns out to touch them.
- Inside the paper, participant totals disagree: Table 1 (CHD men 2.31 million, 57 152 events) and Discussion > Strengths (about 3.07 million, more than 75 000 cases). Not used.

## cl_nic_covid (clift_2022; nicotine, section 9, m-everyday; page nicotine)
6 anchors. UK Biobank, 421,469 people: admission OR 1.80; death OR 5.91 (10–19 a day) and 6.11 (20+), 1–9 a day not clear; MR agrees. Grade low, single study. Stated plainly: current smoking was not linked with confirmed infection (OR 1.00), and weighted for testing, heavy smoking went with fewer confirmed infections (OR 0.55).
- Abstract against text: MR heaviness admission 5.08 (2.04–12.66) against 5.09 (2.04–12.67); death upper limit 39.72 against 39.73. The text values are used.
- The admission interval as printed (1.80, 1.26 to 2.29) is lopsided on the log scale, maybe a misprint; used as printed.

## cl_alc_beer_goggles (maynard_2016, harvey_2024; alcohol, section 5, m-everyday; page alcohol)
7 anchors. Two pub studies: no link between breath alcohol and attractiveness ratings of photos; Harvey finds poorer symmetry detection. Grade very low, status mixed. The 16-study meta-analysis is second-hand (cited in Harvey).
- Maynard Table 2, time of testing, landscapes adjusted: B −0.170 lies outside its CI (−0.061 to +0.026), probably a misprint; not used.
- Harvey Discussion P6 calls the breath alcohol histogram Figure 3; it is Figure 4. Not used.

Checks: anchor check 20/20 clean; schema valid; 4 slim cards pass check_card.py. No patch; no existing answer covered these myths.

## Fix pass after checker 1261 (2026-12-18)
All 11 corrections carried through statement, plain, magnitude, limits, lines and cards. Cutting down: 4.2% to 7.2% of heavy smokers cut down, by at least half in two cohorts and to a lower band in the third. COVID-19: the heaviness analysis covered 114,080 people who had ever smoked; the infection result now reads "not clearly linked"; the genetic part is described as White British only. Beer goggles: landscapes (P = 0.050) and same-sex faces are kept as slightly lower ratings; dropped the closing-time result, the tablet and the funding sentence. Hackshaw: dropped "generally healthy".
New anchors: hackshaw Discussion P6 (second-hand smoke among never smokers); clift Methods > Study design P2 (England, 1 January to 18 August 2020); clift Discussion P6 (selective testing); maynard METHODS > Materials P1 (40 faces, 20 landscapes, 7-point scale); maynard DISCUSSION P1 (same-sex caution); harvey Method > Materials P2 (photographs); harvey Introduction P2 (second-hand meta-analysis, 16 studies, n = 1811).
