# Writer 907, batch s01 (5 December 2026)

## Myth 1: "Does ecstasy put holes in your brain?"

New answer `cl_mdma_holes_in_brain` (mdma, section 14, draft, very low, mixed), 14 anchors. It rests on: Roberts 2016
(the pooled regional figures, its own limits, and its statement on PDF p. 4 that the effect on serotonin axons cannot be
measured in living people, which is what answers "holes"); Jager 2007 (the one prospective fMRI study, no change after a
mean of 2.0 pills); Halpern 2004 (heavy-use differences on 9 of 40 measures, from a subgroup split made after the data);
Halpern 2011 (its own Discussion, pp. 783–784, that the larger study does not repeat the pilot). It does not repeat the
existing answers' PET percentages, CSF or cohort figures, and it says nothing about where the "holes" story came from:
no paper read here says. The pooled figures are marked second-hand.

Patches (`patch_v65_w907.json`, dry-run clean):
- `cl_mdma_sert_binding` (+6): the pooled seven-study analysis, its exclusions and small-study signal.
- `cl_mdma_minimal_polydrug` (+4): the 2004 pilot added; status single study → mixed, inconsistency down one level.
- `cl_mdma_memory` (+3): Jager 2007 as a qualifier for very low use.
`cl_mdma_sert_prospective` got nothing: Jager measured brain activity, not transporter binding, and de Win already
carries the prospective scan. `cl_mdma_neurotoxicity_contested` left for the editor: the new answer covers the same
ground in people's words; the editor may prefer to merge them.

## Myth 2: "Is today's weed much stronger than it used to be?"

Patch to `cl_can_potency_trends` (+7 anchors): ElSohly 2016's yearly US means (THC 3.96% in 1995 to 11.84% in 2014),
the shares by THC level, the fall in CBD, the ratio, the funder who also supplies the samples, and that these are
police seizures. No new answer: the patched answer carries the myth.

## Where a paper's own pages disagree with its abstract
- ElSohly: the abstract's CBD "approximately 0.28% in 2001" is Table 2's 1995 value (2001 is 0.55%); "consistently
  risen" against falls in 1999 and 2014; ratio 14 in the abstract, ~15 in the Results; 38,681 received and analysed in
  the abstract, 39,985 received in the Methods. The tables win and the patch says so.
- Roberts: the abstract's 148 comparison participants against 168 in its Table 1 (editors' sum); 11 of 14 regions
  significant, though the insula is p = .06 in its own text and table; "damage from ecstasy" in its highlights against
  its introduction. Flagged in the claim and the card.
- Halpern 2004: the abstract's "significant deficits on many measures" is 9 of 40 (age and sex) and 3 of 40 with the
  family-background adjustment the abstract says did not explain them.

## Other notes
- `muller_2019` not cited (the file is a copy of Roberts 2016).
- Four slim cards written and passing `check_card.py`: sc_halpern_2004, sc_jager_2007, sc_roberts_2016 (mdma),
  sc_elsohly_2016 (cannabis).
- For the editor: the new answer still needs adding to the myths list in `data/site/pages.json`.
