# Writer 1651, batch h36: report (18 December 2026)

Built by `w1651_make.py`: one new answer (`data/claims/_incoming/v65_w1651.json`), one patch (`patch_v65_w1651.json`), lines and cards (`w1651_simple.json`), three slim cards (`sc_deen_2021`, `sc_rock_2026` in `general/`; `sc_bala_2014` in `alcohol/`).

- **cl_gen_psa_legal_highs_deaths** (general, s10, describes; m-policy; pages general, synthetic-cannabinoids, synthetic-cathinones, cocaine): deen_2021 (10 anchors), rock_2026 (9). Very low; replicated by the same team (shared authors Treble and Copeland, same register, overlapping years). No existing answer covered the ban.
- **cl_alc_heart_heavy_days** patch (bala_2014, 7 anchors; minor bump; lines replaced in full, m-everyday, page alcohol). Certainty and status unchanged; verification set back to metadata-verified.

Where the paper and the lead or abstract differ:
- deen_2021: "222.0% increase" is wrong arithmetic: 202 is 222% of 91, a rise of about 122% (the 8.0% for other deaths is computed correctly). Also 202/293 is 68.9%, not the printed 69.9%. The answer says "more than doubled" and gives the editors' calculation.
- deen_2021: the older age and the deprivation shift are called significant at p < 0.1, a looser bar; they stay out of the lines and cards. The authors' "reduced deaths among younger, more affluent people" rests on shares, not counts by area; said so.
- deen_2021: cocaine, MDMA and alprazolam deaths rose; the authors also name cheaper, purer cocaine. Both in the answer; added the cocaine page.
- rock_2026: the fall in new stimulants after China's 2015 law "somewhat coincides" with the UK Act; kept, so the answer does not say UK law did nothing at all.
- bala_2014: the lead says levels "returned to baseline by the next day": true of endotoxin (below baseline at 24 h), but bacterial DNA was still raised at 24 h. The "signs of inflammation" (cytokines) were measured only in a test tube with blood from 4 volunteers, not in the drinkers; said so. Values are only in figures, so no numbers beyond n and times.

Checks: anchor check 19 + 7 anchors, 0 to fix; claim and patched claim schema-valid; patch dry-run clean; cards pass check_card. No paper was left unused.
