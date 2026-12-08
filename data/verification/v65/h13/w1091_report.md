# Writer 1091, batch h13: report (8 December 2026, with the fix pass)

Two new answers (`cl_kra_mental_health`, section 9; `cl_kra_opioid`, section 5), version 0.3.0, four slim cards.
Anchor check clean (30 anchors), schema valid, patch dry-run clean.

cl_kra_mental_health rests on Swogger & Walsh (2018) and Yang et al. (2024), reviews of cross-sectional self-report
studies, so it stays `draft`, every figure marked second-hand. cl_kra_opioid rests on Kruegel et al. (2016) and (2019),
first-hand, every finding labelled cells or mice; it leans on `cl_kra_addictive` without repeating it.

Disagreements in the papers: Swogger p. 138 gives "about 3%" for having sought mental health care because of kratom,
about ten times the survey's own figure (`cl_kra_use_survey`), and repeats "73%" for withdrawal of one to three days
where that survey gives about two in three (`cl_kra_addictive`); its search window differs between abstract and
Methods. Yang's abstract reports two significant adverse associations, then concludes there are
none, and its text describes the sex-ratio and age moderators opposite to the printed signs (Table 5). Yang's 36 studies
include Swogger's 13 (Figure 1, a picture: an editors' note inside anchor 7).

Fix pass (checker 1096): every corrected anchor text and line fix kept. `patch_v65_w1091b.json` is written AND APPLIED
to the staged claims file; do not apply it again. Restored: mental_health anchor 7 (study characteristics and the
2004-2023 window; page span back to PDF pp. 4-5, 8) and new anchors 13-14 (Swogger p. 139 declarations; Yang p. 18
conclusion and funding); opioid new anchors 13-14 (the three inactive alkaloids, p. 6756; Table 2 affinities, p. 6757,
from the page picture). Dropped as unsupported: "counted twice" and the second-hand self-administration sentence. Cross-checks
against other answers now sit in plain words in the limits. Kruegel 2019's full funder list, the American Kratom
Association included, is in the statement, the grade note and the card; `how` is back to four points, one carrying the
psychosis card.

For the editor: both answers are new, so `questions.json` (kratom) and the myths list in `pages.json` need them.
