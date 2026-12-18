# Writer 1357, batch h30: report (2026-12-18)

No existing answer covered these myths: three new answers, no patch.

## cl_alc_sleepless_driving (lowrie_2020; alcohol, 6; pages alcohol, caffeine)
30 young adults in a simulator drove worse after 24 hours awake than just over the Scottish limit; alcohol still worsened driving; coffee did not help. Very low, single-study.
- Abstract lane deviation 0.5 against 0.3; Table 2 gives 0.62 against 0.54. Table used.
- Text calls alcohol's braking effect not significant; Table 2 gives P = 0.03.

## cl_nic_green_tobacco_sickness (fassa_2014; nicotine, 6; page nicotine)
6.6% of men, 11.9% of women reported symptoms in the past month; 7.3% of non-smoking men. Very low.
- notes.md said 1,100 farms: these were invoices (2009 season); 2,469 workers on 912 farms, interviewed in 2011.

## cl_nic_pregnancy_adhd (thapar_2009, langley_2012; nicotine, 9; page nicotine)
ADHD link only in genetically related pairs; fathers' smoking linked about as strongly as mothers'; birth weight lowered directly. Very low, replicated-same-team.
- Langley: ADHD at 7.6 years in Methods, 7.5 in Results.

## Fix pass after checker 1367
Corrections carried through. Driving: "young adults"; French road studies removed. Tobacco: clothing hedge in statement; plain matches the new question; "10 or more cigarettes a day" in a line and card became "the heaviest-smoking group" (amount rule). Pregnancy: Nomura, "aged 8" and diagnosis method removed; low-power caveat added; plain gives 5,719 children and "suggests".
New anchors (ai-located): lowrie Methods P4 (alcohol level, breathalyser); lowrie Abstract Results (2.86 against 2.34 s); thapar Discussion P1 (link not explained by measured confounds including parent ADHD).
Cards 2 and 6 replaced: alcohol, equal self-rated impairment against worse measured driving after no sleep (true); nicotine, protective clothes not linked with less sickness (false).
Checks: anchor check clean; schema valid; validate.py 0 hard failures.
