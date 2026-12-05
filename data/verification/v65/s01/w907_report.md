# Writer 907, batch s01 (5 December 2026)

## Myth 1: "Does ecstasy put holes in your brain?"

New answer `cl_mdma_holes_in_brain` (mdma, 14, draft, very low, mixed), 14 anchors, resting on: Roberts 2016 (the pooled
regional figures, its limits, and its statement on PDF p. 4 that the effect on serotonin axons cannot be measured in
living people, which is what answers "holes"); Jager 2007 (the one prospective fMRI study, no change after a mean of
2.0 pills); Halpern 2004 (differences on 9 of 40 measures in 11 people, from a subgroup split made after the data);
Halpern 2011 (pp. 783–784, that it does not repeat the pilot). It does not repeat the existing answers' PET, CSF or
cohort figures, and says nothing about where the "holes" story began: no paper read here says. Pooled figures marked
second-hand.

Patches (dry-run clean): `cl_mdma_sert_binding` (+6, the pooled analysis and its small-study signal);
`cl_mdma_minimal_polydrug` (+4, the 2004 pilot; single study → mixed, inconsistency down one);
`cl_mdma_memory` (+3, Jager as a qualifier for very low use). `cl_mdma_sert_prospective` got nothing: Jager measured
brain activity, not binding. `cl_mdma_neurotoxicity_contested` left for the editor, which may prefer to merge it with
the new answer.

## Myth 2: "Is today's weed much stronger than it used to be?"

`cl_can_potency_trends` patched (+7): ElSohly's yearly US means (THC 3.96% in 1995 to 11.84% in 2014), shares by THC
level, the fall in CBD, the ratio, the funder who also supplies the samples, and that these are police seizures. No
new answer needed.

## Abstracts against their own tables (tables win; said in the claims and cards)
- ElSohly: CBD "0.28% in 2001" is Table 2's 1995 value; "consistently risen" against falls in 1999 and 2014; 38,681
  analysed against 39,985 received.
- Roberts: 148 comparison participants against 168 in its Table 1 (editors' sum); 11 of 14 regions, though its insula
  is p = .06; "damage" in its highlights against its introduction.
- Halpern 2004: "deficits on many measures" is 9 of 40, and 3 of 40 with the adjustment the abstract says did not
  explain them.

`muller_2019` not cited (a copy of Roberts 2016). Four slim cards pass `check_card.py`. For the editor: the new answer
still needs adding to the myths list in `data/site/pages.json`.
