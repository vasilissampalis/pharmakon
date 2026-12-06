# Writer 962, batch w01: report (2026-12-06)

## What each answer rests on
- **cl_can_couples_violence (new, 8 anchors)**: Smith et al. 2014, pp. 734–741, Tables 1–3 read row by row in the layout text. Fully adjusted rate ratios per SD of use: 0.95, 0.94, 0.92. Wives' own use 1.03 (not significant). Exception for wives already aggressive before marriage: 1.39.
- **cl_gen_drugs_aggression (new, 9 anchors, 1 quote)**: Hoaken & Stewart 2003 only, a narrative review with no stated search. Every figure is second-hand. It stays draft. Alcohol gets one line and points to cl_alc_violence; the three-ways material is not repeated.
- **cl_can_vs_alc_brain (new, 5 anchors)**: Thayer et al. 2017 (accepted manuscript, PDF pages). Drinking scores and recent cannabis days were tested in the same models.
- **cl_can_brain_size (patch, 2 new anchors, minor bump)**: the Thayer cannabis null is added. Status goes from single-study to replicated-same-team. Certainty stays very low.

## Where card, abstract or text disagree with the pages
- Smith, Table 2: the "Time" row prints 0.88 (3.48, 3.67), an impossible interval. Not used.
- Smith: the title and Discussion call the link "protective". The design is observational, so the answer says "went with less".
- Thayer, PDF p. 13: "did not indicate any regions of negative association between WM integrity and heavy alcohol use" reads as if it covers everyone. It refers to adolescents only. Adults showed large white-matter associations (p. 10, Table 3).
- Thayer and Weiland 2015 share four authors and the same recruitment. Thayer does not say whether Weiland's participants are among those pooled, so the two are not counted as independent (editors' note in both answers).
- Hoaken cites "Gerra et al., 2001" for both the methadone and the MDMA findings. These may be two papers. Not checked.

## For the editor
- Status replicated-same-team on cl_can_brain_size, given the possible sample overlap.
- I wrote a new answer for the alcohol comparison instead of putting it into the patch.
- Sections: couples 9, aggression 6.

## Papers that added nothing
None.

## Fix pass after checker 966 (2026-12-06)
- Applied every correction through the statement, plain text, grade reasoning, lines and cards. The couples answer no longer says "either spouse"/"either partner": wives' use showed no clear link with their own aggression.
- cl_can_brain_size is single-study again, as the editor ruled. The possible overlap with Weiland's sample is stated in the limits. Verification goes to draft until the restored anchors are checked.
- Replaced the 6 removed cards. Each answer now has two cards on each page.

**Restored (unchecked):**
- cl_can_couples_violence: Smith p. 736, Table 1 row (0.23/0.81, 0.41/1.09) plus the recoding to times per month.
- cl_can_couples_violence: Smith pp. 740–741, use at most once a week, the authors' limits and their call for replication.
- cl_gen_drugs_aggression: Hoaken p. 1535, where the authors introduce the review as a "discussion". That nothing describes a search method is my editors' note from reading pp. 1533–1547.
- cl_can_brain_size: Thayer PDF p. 1 (author list), PDF p. 5 (pooled design; subsamples reported before) and PDF p. 14 (the authors' limits).

**Disagreements:** none with the checker.

**For the editor:** validate.py fails cl_can_brain_size only because it points to the unmerged card sc_thayer_2017. The card is in _incoming/cannabis and needs merging.
