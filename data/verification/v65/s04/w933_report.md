# Writer 933, batch s04: report (2026-12-06)

No new answers (`v65_w933.json` is `[]`). Two patches in `patch_v65_w933.json`. Dry-run: clean. Anchor check: 15 of 15 clean.

## "Does ketamine cause lasting memory damage?" goes into `cl_ket_frequent_use_cognition` (0.2.3 to 0.3.0)
- morgan_2014 is **not a review**, though the task called it one. It is a cross-sectional fMRI study: 11 people who used ketamine at least 3 times a week, tested 1.6 days after last use, against 15 people who used other drugs. It found worse place memory and spatial N-back scores and less hippocampal activation. Story recall and fluency did not differ. It adds to frequent use, not to what happens after stopping, so `cl_ket_cognition_after_stopping` is untouched. 8 anchors (PDF pages; page 1 is the article's first page, no cover).
- Where the paper disagrees with its own pages: the text and abstract say the groups were matched for schooling, but Table 1 gives 13.80 against 16.47 years (editors' t-test p ≈ 0.08). The Discussion says the groups did equally well on everything except spatial memory, but trail making A differed. The paper's causal title and conclusion are not adopted.

## "Does ketamine always wreck your bladder?" goes into `cl_ket_bladder` (0.3.1 to 0.4.0)
- pal_2013 contradicts the old statement that "no study compared": in an Erowid web survey, 1,083 people with ketamine use in the past 6 months (median 3 days, none daily) reported any urinary symptom about 30 times in 100. Among 15,290 people who had never used ketamine it was 24 in 100. The adjusted odds rose per day of use. The statement, plain text, grade notes and magnitude are rewritten to match. 5 anchors.
- The PDF is the in-press version (pages 1–6), cited as issue pp. 189–194.
- In Pal's Discussion the two numbers needed to harm are swapped (17 and 28) compared with its Results. The Results match Table 3.
- chen_2022 is a narrative review. 2 anchors: the rat findings, labelled as animal work, and its call to stop. Its claim that "most changes are reversible" cites refs 70–71. These are a rat study of uracil and a rabbit study of outlet obstruction, not ketamine. It also places Pal's sample in the US, and gives 30% and 49.5% without saying what they are shares of. Not used: its second-hand prevalence figures.

Slim cards: `sc_morgan_2014`, `sc_pal_2013`, `sc_chen_2022` (check_card passes).
