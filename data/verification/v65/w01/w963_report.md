# Writer 963, batch w01: report

**Myth 1, new `cl_coc_controlled_use`** (10 anchors): Cohen & Sas 1994, all 24 pages. Where the paper disagrees with itself: on p. 87, 45 of 64 not using in the past 4 weeks is printed as 75% (it is 70%; 75% would be 45 of 60). The level changes there (4 higher + 29 same + 27 lower) add to 60, while Table 16 totals 63. The abstract says sustained high-level use is rare, the text gives about 4% (p. 73), and Table 6 gives 2.6% in the last 3 months. The representativeness check covered demographics only (stated in the answer).

**Myth 2, patch `cl_opi_controlled_use`** (4 new anchors, bump minor): `anon_1976`. Page 37 shows the authors are **Norman E. Zinberg and Richard C. Jacobson**. The reference record's author field ("American Psychiatric Association Publishing", from Crossref) is wrong and needs correcting. Case series: 54 people, five case histories, no other figures. Its abstract says "large numbers" of people use this way, but nothing in the paper counts them. Status left at single-study for the editor to judge. Lines: `q` set to this myth's wording (it was "Can people use heroin and keep ordinary lives?").

**Myth 3, new `cl_coc_recovery_without_treatment`** (6 anchors), not a patch: Toneatto et al. 1999 gives no recovery rate. `cl_gen_remission`'s line that no source counted untreated recovery for drugs other than alcohol still holds. The paper does not report its corroboration step (only 20% and 8% named a collateral).

**Myth 4, new `cl_gen_stop_by_thirties`** (6 anchors), not a patch: Chen & Kandel 1995 is about use, not disorders. Tables 1–2 were checked on the rendered page. The text's "about 10% of marijuana users" stopping between 1984 and 1990 is 13.3% (men) and 9.4% (women) in the tables. Certainty is low, not very low (a weighted cohort with good retention): editor to judge.

No paper added nothing. No filter stopped any step.

## Fix pass after checker 967

Every correction is now carried through the statement, plain text, magnitude, lines and cards. I replaced the four cards that were removed.

Restored (new anchors, unchecked):
- `cl_coc_controlled_use`, p. 93, footnotes 1–2. These carry two facts: later referrals were allowed into "deviant circles", and the authors' word "junkies" means heavy opiate use. Anchor 0 now cites p. 72 only.
- `cl_coc_recovery_without_treatment`, p. 266, Discussion. This carries the authors' "of some concern" about the 56% who drank and smoked cannabis more. Anchor 5 now cites p. 265 only.
- `cl_opi_controlled_use`, p. 38, Case 5. The checker's packet cut off the cough syrup with glutethimide.

Other changes:
- `cl_coc_controlled_use`: I use Table 6 (7 of 268, 2.6%), and the statement and magnitude now say the text's "about 4%" does not match it. Anchor 2 now also cites p. 76, for the Table 6 figures the checker added. The plain text now starts "Often", and "just as likely" is now "about as likely (24 against 27–28)".
- `cl_gen_stop_by_thirties`: "still using near-daily" is now "still using", and in the plain text and `but` line the smoking figure is now about half.

Disagreement:
- In the corrected Case 2 anchor of `cl_opi_controlled_use`, I left out the morphine dose (15 mg, 4 times a day). The rule on doses applies, and the answer does not use the dose.
