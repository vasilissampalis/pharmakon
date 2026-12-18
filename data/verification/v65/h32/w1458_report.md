# Writer 1458, batch h32: report

Three new answers; no existing answer covered the same ground (checked `data/claims/*.json`; the cash-transfer answers `cl_gen_cash_homeless_temptation_goods` and `cl_gen_cash_families_drink_drugs` are about how much money, not when it is paid, and are not repeated). No patch.

- `cl_alc_feet_vodka` (hansen_2010; 6 anchors; very low; m-everyday; pages alcohol). Three-author, open-label self-experiment, no control: plasma ethanol below the 2.2 mmol/L detection limit for three hours. Kept: below detection is not proof of zero; authors' untested idea that stronger drinks or diseased skin might allow uptake. Left out: the authors' joke implications (driving with boots full of vodka "safe", eyeball drinking rumour). Symptom values are only in a figure, not read.
- `cl_nic_video_game_marketing` (mcdaniel_2019; 14 anchors; low; m-policy; pages nicotine). Document case study (293 documents, 1980 to 2008). Kept as limits: no effect on smoking measured, no evidence of paid product placement, documents possibly incomplete. The harm (marketing causes youth smoking; direct-mail coupons linked with starting) is marked second-hand, from studies the authors cite.
- `cl_gen_welfare_payday_timing` (richardson_2021; 14 anchors; low; m-policy; pages general). RCT, 194 people: lower odds of payday rises in drug use (AOR 0.38 and 0.44) but more exposure to violence in the staggered group (AOR 2.71, 1.06 to 6.91). Kept: rises not eliminated; stopped early at 194 of 400 after an interim analysis; heavy withdrawal (26 completed the full intervention); self-report, unmasked participants; the authors' violence explanation untested; their statement that the results do not justify drug testing or cutting benefits.

Disagreements with notes.md: none of substance. Notes call the Richardson sample "small, six months, self-report" — confirmed; the PMC text has no tables (figures, tables and appendix not in pmc.txt), so all numbers are from running text.

Checks: anchor check 34 anchors, 0 to fix; claims schema-valid; three slim cards pass `check_card.py`.
