# Writer 1092, batch h13: report (2026-12-08)

**Salvia: new answer `cl_sal_like_weed_addictive`.** It has 7 anchors from Butelman & Kreek 2015 (PDF pp. 1-4), a narrative mini-review. It stays draft, with its figures marked second-hand.
- The lead said salvia's effects are "often unpleasant or dysphoric". The paper says human lab volunteers, all experienced with hallucinogens, had "no robust dysphoria or aversion". Aversion comes from animal studies and synthetic kappa drugs.
- The review never mentions cannabis. The contrast with THC is labelled as coming from the site's own answers (`cl_scb_vs_cannabis`).
- The review gives no human data on dependence, so the answer says "insufficient evidence". It describes this as the review's silence.

**D.A.R.E.: patch to `cl_gen_dare`.** It adds 7 anchors from Ennett 1994.
- The 2004 review quoted an earlier "0.00 to 0.11" second-hand. That is now read directly. Effect sizes were checked against pictures of Figures 1 and 2.
- The text gives .75 where Figure 2 shows 0.76. Both values are given.
- Not independent: West's "Ennett 1994" assumed-zero entry is probably Ennett's Illinois study. The rating is unchanged.

**Harm ranking: patch to `cl_gen_harm_ranking`.** It adds 7 anchors from van Amsterdam 2015.
- The paper says 27 of 320 scores (6.4%) differed. 27 of 320 is actually 8.4%.
- Figure 2's bars read about 75, 51 and 47 (measured at 300 dpi). The text says 72, 55 and 50.
- The European weights add up to 100.2.
- The "21 EU states" include Norway, which is not in the EU.
- Only group-consensus scores were collected.

**Page numbering.** The van Amsterdam PDF is the online-first version, printed as pages 1–6. Anchors use the issue pages 655–660, page for page.

Every paper was used.

## Fix pass (checker 1095), patch_v65_w1092b.json
Restored (evidence_set, back to ai-located, from the page and page pictures):
- cl_gen_dare 8: Table 3, drug use in 5 of 8 studies.
- cl_gen_dare 11: the Figure 2 non-interactive labels.
- cl_gen_harm_ranking 40: Figure 2 bar readings, including harm to users.
- cl_gen_harm_ranking 41: p. 660 statements of no conflicts and no funding.
- cl_sal_like_weed_addictive 5: the review's list of human studies.

Followed through: the "may" hedges, species as each page states, "varied only the weights" reworded, and the "no study anywhere in the review" claims replaced. The "checked_by" field on restored anchors still names 1095; it cannot be deleted by patch.
