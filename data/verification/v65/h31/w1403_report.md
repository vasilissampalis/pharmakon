# Writer 1403, batch h31 (2026-12-18): report

Three new answers, 37 anchors, all from PMC full texts (`page: "PMC HTML"`). No existing answer covered these myths (searched `data/claims/*.json`), so no patches. Four slim cards written.

- `cl_can_liverwort_perrottetinene` (cannabis, section 5, m-cannabis; pages: cannabis). chicca_2018, 10 anchors. Very low (animal and cell work starts low; down one for indirectness). Mice and cells only; "high" in people is only online anecdote; amounts in products uncertain; the authors' "abuse potential probably low" and "fewer side effects" kept as readings. Their note on prostaglandin blocking and kidney blood flow is from other research and stated so. No doses or plant content figures used.
- `cl_alc_insects_parasites` (alcohol, section 14, m-everyday; pages: alcohol). ostapchec_2025 (9 anchors), lynch_2017 (6). Very low (down one for imprecision). The bee result is odds of a share of food eaten, worded as "a bigger share", not "more often". The bee study had no alcohol-free group (editors' note in statement and lines). Lynch found no larval self-medication, contradicting an earlier study; stated. Leans on `cl_alc_flies_rejection` without repeating it. No alcohol strengths in lines or cards.
- `cl_gen_drug_induced_homicide` (general, section 14, m-policy; pages: general, fentanyl-and-analogues). carroll_2026, 12 anchors. Very low; relation insufficient-evidence. All figures from included studies marked second-hand.

Places where the paper or the lead disagree:
- carroll_2026: notes.md and the review's own synopsis say "friends and family"; Beletsky's row in Table 1 and the Results say "friends or romantic partners". I used the latter.
- carroll_2026: 47% of 263 cases were traditional dealers (about 124, editors' calculation), but the race breakdown covers 43 + 43 = 86; the review does not explain the gap. The answer says "the traditional-dealer cases the review describes".
- carroll_2026, Peterson row: Table 1 says "many" expected the laws to deter 911 calls; the Results text says "some". I used "some".
- lynch_2017: the "two-fold decrease" in wasp eggs is in the abstract only; Results give significance without the ratio.

Every paper contributed.

## Fix pass after checker 1413 (2026-12-18)

Checker corrections (anchors 21, 28, 35 and 37) carried through. Five new anchors (ai-located, PMC HTML):
- lynch_2017, Results > Effects of ethanol consumption during exposure to wasps, 4th paragraph: the doubled survival when alcohol was eaten 24 hours before exposure.
- lynch_2017, Fig 3 legend (text): 6–7 replicates of about 20 larvae.
- carroll_2026, Methods > Charting and summarizing review findings, 3rd paragraph: cross-sectional, so direction not determinable.
- carroll_2026, Results > Community-engaged review: People who have lost an adult family member, 1st paragraph: all women who had lost an adult child.
- carroll_2026, Conclusion, 1st paragraph and Abstract, Conclusions: evidence very poor but consistently negative.

Editor's points: the liverwort question and opening are now about a THC-like compound. The insect answer says insects, "about the same" total eaten, female flies, and that the 24-fold result is for one wasp species. The homicide answer says the retracted study measured overdose rates, limits the dealer cases to the 86 with a race breakdown and adds the news caveat in plain. Card 8 now names the 40 people who were receiving medication.

validate.py: its 20 hard failures are all `cl_gen_drug_busts_overdoses`, another writer's answer (kral_2025 reference and card not yet merged). None are mine.
