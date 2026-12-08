# Writer 1091, batch h13: report (8 December 2026)

Two new answers, 26 anchors, anchor check clean, both valid against the schema. Four slim cards, one per paper, all
passing `check_card.py`.

**cl_kra_mental_health** (section 9) rests on Swogger & Walsh (2018) and Yang et al. (2024), both reviews of
cross-sectional self-report studies, so it stays `draft` and says every figure is second-hand. Yang's Tables 2, 3 and 5
and Figure 1 were checked on page pictures; Figure 1's counts are image-only, so they are an editors' note.

Disagreements found:
- Swogger p. 138: "about 3%" of the large US survey sought mental health care because of kratom; that survey
  (first-hand in `cl_kra_use_survey`) reports 21 of 7,893 (0.27%), or 51 (0.65%) for care of any kind.
- Swogger p. 138 repeats Singh (2014)'s "73% ... withdrawal symptoms for approximately one to three days"; the
  first-hand reading in `cl_kra_addictive` gives 1-3 days for 187 of 293 (64%).
- Swogger's search window: to July 2017 in the abstract, February 2017 in the Methods.
- Yang's abstract reports two significant adverse associations, then concludes there are none; its text describes the
  sex-ratio and age moderators opposite to the printed signs of the coefficients (Table 5).
- The reviews are not independent: Yang's 36 studies include Swogger's 13.

**cl_kra_opioid** (section 5) rests on Kruegel et al. (2016) and (2019). `cl_kra_addictive` retells the
34%/47% and beta-arrestin figures from the 2018 review; this answer gives them from the primary source and adds what
that review lacks: kappa and delta antagonism, binding affinities, the three inactive alkaloids, the human-versus-mouse
reversal, and the 7-hydroxymitragynine metabolite story. It does not repeat that answer's place-preference and
dependence material; Kruegel 2019's second-hand death figures were left out (`cl_kra_deaths` covers later records).

For the editor: both answers are new, so `data/site/questions.json` (kratom) and the myths list in `pages.json` need them.
