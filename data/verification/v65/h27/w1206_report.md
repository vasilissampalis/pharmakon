# Writer 1206, batch h27: report (2026-12-17)

Three new answers, all on the nicotine page, read from the PMC full texts (figures not in the text, none read). No existing answer covers
polonium, unaided quitting or roll-your-own tobacco (grep of data/claims); no patch.

- **cl_nic_polonium** ("Is tar the worst thing in cigarette smoke?"; m-everyday; 11 anchors, zaga_2011; very low; single study). A narrative
  review, all figures second-hand and modelled. Verdict "not the whole story": the paper never ranks polonium against tar, and it says alpha
  radiation alone does not cause the steep rise in risk; both kept. Editor: the review's own X-ray comparison does not add up (0.08 to 0.09 Sv
  against 300 X-rays of 0.034 mSv, which is about 10 mSv; 0.08 Sv would be about 2,350 X-rays): stated as editors' calculation in the claim and
  in the lines. The abstract's "4 lung cancers per 10000 smokers" is per year in section 12.2. One quote: "waking a sleeping giant" (from an
  earlier study the review cites). Leans on cl_nic_smoke_or_nicotine by reference only.
- **cl_nic_quit_unaided** ("Do you need patches, pills or a programme to quit smoking?"; m-addiction; 12 anchors, chapman_2010; very low;
  single study). A Policy Forum essay with its own paper count; the two-thirds to three-quarters figure is second-hand. The paper gives 91.4%
  and, later, 91.3% for the same share. The 47.5% against 23.6% success comparison is given with the authors' own selection-bias caveat; the
  but-line and a card keep that aids still work (cl_nic_nrt). One author's GlaxoSmithKline consortium funding is stated.
- **cl_nic_roll_your_own** ("Is roll-your-own tobacco more natural and less harmful?"; m-everyday; 9 anchors, marcilla_2014; very low; single
  study). Disagreements with the abstract and notes.md: Table 4 shows nicotine past the filter higher for all 11 brands (abstract: "most");
  Table 3 prints 15.1 mg CO for brand C, the text and abstract give 15.4 as the lowest; the "three times" is chemical families caught in the
  filter, not what passes it (about 1.3 there, aromatics lower for all, PAHs higher for 7 of 11, editors' count from Table 9). The comparator is a
  research reference tobacco in the same unventilated tubes, not commercial cigarettes. No mg of nicotine in the lines or cards.

Slim cards: sc_zaga_2011, sc_chapman_2010, sc_marcilla_2014 (data/study-cards/_incoming/nicotine/). Anchor check clean (32 anchors); schema
valid; validate.py 0 hard failures.

## Fix pass (checker 1220), 2026-12-17

Checker's three corrected anchors and fixed lines/cards were already applied by the editor; followed through into statement, plain and
magnitude: fertilisers as what most cited authors stress; documents named as Philip Morris's; radiation alone does not cause the steep rise
(review's wording); X-ray mismatch kept as editors' calculation; nicotine replacement's real-life hedge and "without help" including taxes,
smoking rules and campaigns; aromatics lower only past the filter (higher in filters); "about three times" as an average; per-nicotine
comparison covering filter and trap. Card 3's why now names nicotine replacement with the hedge. Weak cards replaced: quit card on the
1980s British ex-smokers (false: "very difficult"); roll-your-own card on PAHs past the filter (7 of 11). No new anchors. Versions:
polonium 0.2.0, quit 0.2.0, roll-your-own 0.3.0. Anchor check clean (32), schema valid, validate.py 0 hard failures.
