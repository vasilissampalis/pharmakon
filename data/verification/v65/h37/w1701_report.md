# Writer 1701, batch h37: report

**Myth 1, "Does a single ecstasy or magic mushroom trip hurt your memory?"**: a patch to `cl_mdma_memory` (0.3.2 to 0.4.0, minor),
`data/claims/_incoming/patch_v65_w1701.json`. The dry run is clean and not applied. It rests on bailey_2026 (PMC13743730, read in full) with 9 new anchors:
the sample, the task and its timing, the primary accuracy results, the exploratory both-group and 3-month analyses, the comparison with practice,
the EEG results and that they did not go with scores, the authors' suggestion about recreational confounds (marked as untested), the limits, and the funding.
Grade: unchanged at very low (the floor). The risk-of-bias note, the indirectness note and the reasoning now mention the study. Section m-stimulants, as the notes give it. Pages: mdma, psilocybin.
New slim card: `data/study-cards/_incoming/mdma/sc_bailey_2026.json` (check_card ok).

**Where the abstract or the notes go further than the paper**
- The abstract says "Both groups showed improved accuracy at 3-months". This is the post hoc of a both-group analysis (session main effect, with no
  group or interaction effect). It is not a test of each group, so the lines say "both groups together".
- The abstract and the notes say MDMA accuracy was "better". The group-by-session interaction was not significant (p = 0.621), so the gain did not differ
  significantly from the gain after psilocybin. The statement says so.
- Results > Behavioural data, 1st paragraph, gives t(28) = 2.567 with p = 0.005. By the editors' calculation, that t gives a two-sided p of about 0.016.
  It is still below 0.05, and the statement keeps the paper's figure. The editor may want to check it.
- The paper calls a session effect with ω²p = 0.027 "very large", which is small by its own thresholds. That wording is not used.
- Side effects were collected (a questionnaire) but this paper does not report them. The statement says "not reported in this paper".
- The 3-month test was done online at home, with 10 fewer people. This is named in the statement.

Every anchor check passed (9 anchors, 0 to fix). The patched claim is valid against the schema. Nothing was stopped by a filter.
