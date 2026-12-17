# Writer 1257, batch h28: report

Three new answers, each from one PMC full text (no existing answer covered them; cl_alc_low_volume_mortality and cl_alc_vessels_other are about death and genetic studies and are not repeated).

- **cl_alc_afib_drink_a_day** (csengeri_2021; 12 anchors; low; section 9; m-everyday; pages alcohol). Pooled cohort of 100,092 Europeans: HR 1.16 per drink a day for atrial fibrillation. Kept beside it, from the paper: in the group comparison, up to one drink a day did NOT differ significantly from never drinkers (the finder's note did not say this); lower drinking went with less heart failure (J-shaped, supplementary figure, text only). Types of drink "similar" rests on a supplementary table not read (text's statement only). Several authors declared beer-industry symposium fees and an alcohol-research foundation grant (stated).
- **cl_alc_creative_puzzles** (benedek_2017; 9 anchors; low; section 5; m-everyday; pages alcohol). RCT, 70 young adults: more Remote Associates solutions (p = 0.02, d = 0.59); no change in idea generation. The abstract says alcohol "impaired" executive control; the Results show only a borderline interaction (p = 0.05) with no group difference at either test: written as a tendency. The BAC SD printed as 0.08 (mean 0.026) looks like a typo; not used. The replication the authors claim (Jarosz 2012) was not read.
- **cl_gen_peers_overestimate** (rioufranca_2010; 9 anchors; very low; section 10; m-policy; pages general, alcohol, cannabis, nicotine). 731 Paris-area students, 2005-06: 84% overestimated smoking, 55% cannabis, 56% binge drinking, 37% alcohol. The "drinking" part of the myth holds: 69% drank in the past month (stated plainly). Campaign odds ratios have no unit in Table 4; written as "the more campaigns seen". Funder is a smoking-prevention association whose president decided on partial funding (the author tie is not anchored, so not stated).

No amounts in lines or cards. Checks: anchor check 30 anchors, 0 to fix; claims schema-valid; three slim cards pass check_card.py.

## Fix pass after checker 1267 (18 December 2026)
Applied all 6 corrected anchors and the line and card fixes. New anchors (ai-located):
- cl_alc_afib_drink_a_day [12] reference groups (Methods, 4th-5th para); [13] how AF and heart failure were identified (Methods, 6th para); [14] undetected AF, Europe only (Limitations, 3rd para).
- cl_alc_creative_puzzles [9] the abstract's "impaired executive control" against the Discussion's "tended to".
- cl_gen_peers_overestimate [9] self-report (Limitations, 5th para); [10] one class against the whole field (Limitations, 6th-7th para).
Text: AF plain without the stroke and heart-failure background and without amounts; heart failure as "lowest risk at low drinking"; short and but lines without amounts. Puzzles: "borderline", expectancy as the authors' reading. Peers: "Not everyone", absent students a possibility, campaigns self-reported, "more likely to overestimate". The ACTIF president-author tie is removed (card and report). Alcohol page: a new second card for the peers answer (drinkers more likely to overestimate peers' drinking), replacing the weak one.
