# Writer 943, batch s05 (2026-12-06)

## Answers
- **cl_gen_school_drug_testing** (Yamaguchi 2003): cross-sectional, worded "not associated"; very low. The paper prints no model estimates. Page 161 says the controlled models were run only if an effect was significant; p. 163 says the nulls held after controls. Table 4 prints SDs too large for a proportion; the means are used.
- **cl_gen_sniffer_dogs_accuracy** (Lit 2011): 225 false alerts, 123 of 144 searches. The paper says "double-blind", but the experimenter who knew the conditions was in the room (p. 390).
- **cl_can_secondhand_test** patch (Berthet 2016), every figure second-hand. Where Table 2 disagrees with Cone 2015 (the 50 ng/mL positive; the THC-COOH maxima), the primary paper wins. Search end: August (p. 101) against December 2015 (p. 98).

## Fix pass after checker 949
- cl_can_secondhand_test, 0.5.0 to 0.6.0 (`patch_v65_w943_fix.json`). Status set back to **single study**: only Cone 2015 was read, and the review's studies are second-hand group means. In the plain text, "found the same" is now "agreed that urine results above the usual limits took extreme exposure", plus the 20 ng/mL caveat. "Two of them in a car" and "Dutch" are dropped. The statement now says outright that everything from the review is second-hand. The grade's inconsistency note and status reasoning are rewritten.
- cl_gen_sniffer_dogs_accuracy, to 0.3.0: the human-over-dog result and the cueing explanation now carry the authors' "suggests".
- Lines: version numbers updated; topic and myth_section put back on the cards the editor replaced.

## Restored (unchecked, anchor_status ai-located)
- yamaguchi_2003 p. 163: Table 5, other drugs, any testing, .55 against .54 (read on the layout text).
- lit_2011 pp. 392–393: no video; 12 searches with four or five alerts; detection of present scent not tested.
- berthet_2016 p. 98: mostly abstinent volunteers in a chamber; December 2015.
- berthet_2016 p. 107: Cone 1986–87 conditions and plasma; Rohrich coffee shop; Cone 2015 blood; Toennes 2 ng/mL; long-term exposure unclear.
- berthet_2016 p. 109: three volunteers with breathing apparatus; THC in hair is outside contamination despite washing; damaged hair.
- berthet_2016 p. 110: funding and conflicts.
