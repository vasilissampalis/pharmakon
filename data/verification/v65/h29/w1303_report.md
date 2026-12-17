# Writer 1303, batch h29: report (2026-12-18)

## cl_opi_infections_pneumococcal (wiese_2018; prescription-opioids, section 9, m-opioids; page prescription-opioids)
9 anchors. Nested case-control study in Tennessee Medicaid: 25.2% of people with invasive pneumococcal disease were taking prescribed opioids, against 14.4% of controls; aOR 1.62 (1.36-1.92). Grade low, single study. Dose and potency comparisons are left out (no amounts). Case-fatality and animal findings are marked second-hand. The PMC text is the author manuscript with no tables; the PubMed abstract (PMID 29435555) gives the same figures.

## cl_opi_testosterone (devries_2020, coluzzi_2018; prescription-opioids, section 9, m-opioids; pages prescription-opioids, methadone-buprenorphine, heroin)
13 anchors. Low testosterone in 63% (55-70%) of 3,250 people on long-term opioids, 99.5% of them men; low cortisol in 15-24%. Grade low, replicated; relation `describes`.
- Coluzzi: the text gives 19 to 86%, but its own Table 2 runs to 100%. Both are given; the table wins.
- de Vries: the cortisol studies hold 205 people in the text and 207 in Table 1; the share of men is 58% in the text and 57.5% in the abstract.
- Coluzzi's writing help was funded by Kyowa Kirin (in the card).

## cl_lsd_microdosing_adhd (mueller_2025; lsd, section 12, m-psychedelics; page lsd)
7 anchors. Randomized trial of 53 adults: symptom scores fell 7.1 points with LSD and 8.9 with placebo (P = .80). There were more side effects with LSD, none serious, and 2 people stopped. Grade low. No amounts anywhere.
- The Basel share is given as 93% (Results), 94% (Table 1) and 95% (Limitations); the answer says "50 of 53".

## Checks
Anchor check 29/29 clean; schema valid; 4 cards pass check_card.py; no patch needed (no existing answer covers these myths).
For the editor: add the three answers to the myths list in `data/site/pages.json` and add reference entries.

## Fix pass after checker 1313 (2026-12-18)
All corrections are carried through. Pneumococcal: "case-control" (not "nested"); the question asks about a link; short line 29 words. Testosterone: the review is described by its search only; "two small studies"; the plain speaks of how common, not cause. LSD: the dose is called relatively high for microdosing; no gap implied; side effects and dropouts come first. Cards: 3 new (pneumonia and other forms; a third to all; hormone checks). Heroin keeps one card, because no second fact about heroin is carried.
New anchors: devries Discussion P3; coluzzi Methods P1-P2; mueller Methods > Study Design P1, Procedures P2-P3 with Study Medication P1, Discussion P8-P9.
