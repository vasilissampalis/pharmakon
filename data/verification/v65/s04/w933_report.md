# Writer 933, batch s04: report (2026-12-06)

No new answers (`v65_w933.json` is `[]`). Two patches; dry run clean; anchor check 15 of 15 clean.

## Lasting memory damage: `cl_ket_frequent_use_cognition` (0.2.3 to 0.3.0)
- morgan_2014 is not a review, as the task said, but a cross-sectional fMRI study: 11 people who used ketamine at least 3 times a week, tested 1.6 days after last use, against 15 who used other drugs. It found worse place memory and spatial N-back scores and less hippocampal activation; story recall and fluency did not differ. It adds to frequent use, not to after stopping, so `cl_ket_cognition_after_stopping` is untouched. 8 anchors; PDF page 1 is the article's first page (no cover).
- The paper against its own pages: the text says the groups were matched for schooling, but Table 1 gives 13.80 against 16.47 years (editors' p ≈ 0.08). The Discussion says only spatial memory differed, but trail making A differed too. Its causal title is not adopted.

## Bladder: `cl_ket_bladder` (0.3.1 to 0.4.0)
- pal_2013 removes "no study compared". In an Erowid web survey, any urinary symptom: about 30 in 100 people with ketamine use in the past 6 months (median 3 days, none daily), against 24 in 100 who had never used it; the odds rise per day of use. Statement, plain, grade notes and magnitude rewritten. 5 anchors. The PDF is the in-press version (pages 1–6), cited as pp. 189–194. The Discussion swaps the two numbers needed to harm; the Results match Table 3.
- chen_2022, a narrative review: 2 anchors (rat findings labelled animal; stopping called the treatment). Its "most changes reversible" cites refs 70–71, a rat uracil study and a rabbit outlet-obstruction study, not ketamine. It places Pal's sample in the US and gives 30% and 49.5% without saying in whom: not used.

Slim cards: sc_morgan_2014, sc_pal_2013, sc_chen_2022 (check_card passes).

## Fix pass (checker 938), patch_v65_w933_fix.json
- Restored, unchecked: cl_ket_frequent_use_cognition, anchor 21, PDF p. 5 (analysis without covariates, backing "none adjusted for").
- Dropped from claim and cards: urine checks, Table 2 counts and alcohol days, Pal's "more than 80% under 10 days", the infection/neoplasia limit (now "other possible confounders"), Chen's oxidative stress, the ref 48 note.
- Fixed a run-on in the cognition grade note. Added a bladder card to replace the one the checker removed.
