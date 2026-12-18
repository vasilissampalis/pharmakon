# Writer 1357, batch h30: report (2026-12-18)

No existing answer covered these myths (searched data/claims for sleep loss and driving, green tobacco sickness, smoking in pregnancy and ADHD): three new answers, no patch.

## cl_alc_sleepless_driving (lowrie_2020; alcohol, section 6, m-everyday; pages alcohol, caffeine)
8 anchors. 30 students at Dundee, simulator, within-person: after 24 hours awake, worse than at just over the Scottish limit (score change 3.47 against 2.22; reaction slowing 0.63 s against 0.12 s). Alcohol at that level still worsened driving (stated plainly). Coffee after the sleepless night: combined score 9.03 to 10.16, while self-rated impairment fell. Grade very low, single-study. No amounts of alcohol or coffee in plain, lines or cards.
- Abstract against Table 2: abstract lane deviation "0.5 vs 0.3"; Table 2 gives 0.62 (sleepless) against 0.54 (alcohol), 0.33 rested. Table used. The abstract's 2.86 against 2.34 s are the means of Table 2's braking and lane-change times (editors' check).
- Text calls alcohol's braking impairment not significant; Table 2 gives P = 0.03. Both stated.

## cl_nic_green_tobacco_sickness (fassa_2014; nicotine, section 6, m-everyday; page nicotine)
10 anchors. Previous-month prevalence 6.6% men, 11.9% women; wet leaves PR 2.63 / 2.31; non-smoking men PR 2.10 against men smoking 10 or more a day (authors: smoking certainly should not be used to prevent it). Grade very low (unvalidated self-reported symptoms, overlap with heat illness and pesticide poisoning).
- notes.md said "1,100 farms, 2009 season": the paper sampled 1,100 invoices (2009 season); 2,469 workers on 912 farms took part, interviewed January to March 2011. Tables are headed "Brazil, 2013".
- Children: the paper included only people aged 18 or older and does not discuss children, so none are mentioned.

## cl_nic_pregnancy_adhd (thapar_2009, langley_2012; nicotine, section 9, m-everyday; page nicotine)
11 anchors. Thapar: ADHD link only in genetically related mother-child pairs (only 9 exposed unrelated children); birth weight lower in both. Langley: fathers' smoking linked about as strongly as mothers', also where mothers did not smoke; birth weight with mothers' only. Grade very low; replicated-same-team (Thapar co-authors both). Ekblad 2017 not mentioned; Langley's cited contrary study (Nomura) given as second-hand. No advice about pregnancy.
- Langley: ADHD assessed at 91 months (7.6 years) in Methods, "7.5 years" in Results.

Checks: anchor check 29/29 clean; schema valid; 4 slim cards pass check_card.py (warnings only: the references are not in data/references yet).

## Fix pass after checker 1367 (2026-12-18)
Corrections carried through every answer's statement, plain, magnitude and limits. Driving: "young adults" everywhere; French road studies removed; coffee now hedged with the authors' four reasons. Tobacco: the protective-clothing hedge ("may be similar" for nicotine) is in the statement; plain now matches the new question and short answer (7 in 100 non-smoking men); "10 or more cigarettes a day" in a line and card became "the heaviest-smoking group" (amount rule). Pregnancy: Nomura, "child aged 8" and how diagnoses were made removed; low-power caveat added; plain gives 5,719 children with ADHD ratings and "suggests" a direct effect.
New anchors (ai-located): lowrie Methods P4 (alcohol just above the Scottish limit, breathalyser); lowrie Abstract Results (2.86 against 2.34 s; abstract lane values against Table 2); thapar Discussion P1 (link not accounted for by measured confounds including parent ADHD).
Weak cards 2 and 6 replaced: alcohol, equal self-rated impairment against worse measured driving after the sleepless night (true); nicotine, protective clothes not linked with less sickness (false).
Checks: anchor check 3/3 new clean; schema valid; validate.py 0 hard failures.
