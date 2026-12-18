# Writer 1658, batch h36 (2026-12-18): report

## What each answer rests on
- **cl_kra_product_contamination** (patch, 0.1.3 to 0.2.0; m-everyday; page kratom): + Schwensohn et al. (2022), 8 anchors (CDC/FDA outbreak: 199 ill in 41 states, 54 in hospital, no deaths reported; kratom reported by 85 of 113; FDA Salmonella in 33 of 66 samples, cited by the paper; 13 recalls). + Rodda et al. (2026), 10 anchors (one death; MGM-15 in tablets labelled cat's claw). Status set to **replicated for the microbial finding only** (Prozialeck and Schwensohn, independent teams). The editor should judge this; the metals and the hidden opioid each rest on one source. Certainty stays very low. Plain rewritten to lead with the outbreak.
- **cl_gen_compulsory_treatment** (patch, 0.2.3 to 0.3.0; m-policy; pages general, heroin): + Cochran et al. (2024), 9 anchors. Rating and status unchanged (indirect: having a law, not receiving treatment; unadjusted). The heroin-page cards say "opioids such as heroin", because the paper counts deaths from any opioid.
- **cl_coc_honey_bees** (new, section 5; m-stories; page cocaine): Søvik et al. (2014), 12 anchors, very low (animal), single study. The dance finding is second-hand from the same group.

## Where the abstract or the text disagrees with the paper
- Schwensohn: the abstract gives 76 (74%) of 103 interviewed and onset from 11 January 2017. The Results give 85 (75%) of 113 and the case definition 1 January 2017. Results used.
- Cochran: the abstract says death *rates* rose more in states with a law. Tables 1–2 compare *slopes* (the yearly rise), so the answer says "rose faster". Table 3 labels the post-COVID row "2010–19". Table 4 lists Wisconsin twice. The notes.md lead ("were higher in 2020–2021") was corrected to "rose faster".
- Søvik: the sugar test is χ2 = 6.0268, p = 0.0141 in the text but 6.1013, p = 0.0135 in the Figure 3 legend. EV50 groups are labelled µM, but the amounts were in µg. The Methods say the vapour amount "did cause" motor effects, which apparently means "did not".

## Kept out
Kept out of every line and card: amounts, blood concentrations, the tablet count, Rodda's advice to clinicians and the naloxone line. The potency figure from mice is given only in the statement.

## Fix pass after checker 1668
- Kratom 0.2.2: status back to single study. The plain paragraph and a card no longer read all 199 cases as made ill by kratom (85 of 113 assessed reported kratom use). The seller's laboratory reports are named by their four compounds.
- Compulsory treatment 0.3.2: the causal caveat is worded as the paper gives it (about the COVID era). The plain paragraph and lines keep Taiwan's comparison group, give the veterans' shares drug-free (61 against 48 and 44 in 100), and say death rates. The heroin page and its cards are removed (the study counts all opioid deaths). New anchor: Back matter > Conflict of interest.
- Bees 0.2.1: the plain paragraph says the reward-like effects came only at very low amounts. One new card (more sensitive to shock) replaces the removed weak card. New anchors: Subjects (Macquarie University); random assignment in the foraging-rate test; how sugar responses were tested; the stinger reflex measure; no competing interests.
- Six new anchors in total, all ai-located; the anchor check is clean.
- validate.py's hard failures are all h36 cards still in _incoming (not merged), mine among them.
