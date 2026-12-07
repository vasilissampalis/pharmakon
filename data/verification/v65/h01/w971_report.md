# Writer 971, batch h01: report

**New answers (2).**
- `cl_gen_toxicity_margin` (general, section 6), 9 anchors on Lachenmeier & Rehm 2015 (PDF pp. 1-7). Rests on the abstract bands, the ranking, the individual-against-population gap, and the authors' own limits (animal lethal doses, death from toxicity only, no interactions, no dependence or infection, "preliminary"). Their policy reading is labelled as opinion.
- `cl_can_smoked_vs_pills` (cannabis, section 5), 8 anchors on Hart et al. 2002 (pp. 407-414): 11 regular smokers, 3 days each way, ratings, after-stopping mood, tasks, food, and the authors' limits.

**Patches (2).**
- `cl_mix_cocaine_alcohol` 0.4.1 to 0.5.0: 10 anchors on Hart et al. 2000. The answer said no study gave cocaethylene on its own; this one did (6 people, into a vein). Statement, plain, magnitude, population, exposure, comparator, outcome, rating note and flag note follow. Rating and status unchanged.
- `cl_nic_vapes_exposure` 0.2.0 to 0.3.0: 7 anchors on Shahab et al. 2017 (PDF pp. 1-9), replacing the National Academies' second-hand "181 people" line with the primary figures. No vaping-to-quit content; the authors' advice to people who use both products is not used.

**Checks.** Anchor check: 17 and 17 anchors, 0 to fix, on both files. Claims valid against the schema. Patch dry run clean. Slim cards (lachenmeier_2015, hart_2002, shahab_2017) pass check_card.

**For the editor.**
- `cl_nic_vapes_exposure` is section 7 (senior-gate): its lines and cards should stay unshown until he approves.
- The earlier two Hart 2000 anchors on `cl_mix_cocaine_alcohol` were removed on 12 Nov under the stopped-readings decision. These ten are new and need a second reader; if that checker is stopped again, do not retry.
- Hart 2000's "cocaethylene alone is less toxic" is the authors' inference; no harm was measured. The answer says so.
- Hart 2002's "8 to 16 times the clinical dose" is kept only as a limit; amounts are labelled study conditions.
- Lachenmeier's population figures (">10,000") print as "10.000-fold" in the discussion; both forms are on the pages.
- Papers used with no anchor: none.
