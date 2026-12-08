# Writer 1071, batch h11 (2026-12-08)

## Myth 1, dentists: NEW `cl_n2o_dentist_vs_recreational` (18 anchors)
Rests on Tshagharyan 2025 (Frankfurt, 20 patients) and Chiew 2022 (Sydney, 22 patients). Both are hospital case series of people harmed after repeated recreational use. Neither has any medical (dental) exposure, so the answer says the dental comparison is not tested. It is a new answer rather than a patch, because `cl_n2o_nerve_damage` is already very long. The new answer points to it.
- Tshagharyan: the abstract's "wheelchair-bound" is missing from the results, so it is not used. The cases by year come from Fig. 1 and are labelled the editors' reading. The Discussion's "85% ≥ 400 g/day" counts only the 14 patients with a known amount. No amounts are used.
- Chiew: page 1 shows "Accepted Article" (the accepted manuscript), so it is cited by PDF page. Its "little risk" line is cited from Winstock & Ferris 2020 and is given as a view only.

## Myth 2, deaths: NEW `cl_n2o_deaths` (12 anchors)
Rests on Wagner 1992 (five deaths). I also used Chiew 2022's coroners' data (36 Australian deaths, 2010–2019), which goes beyond the task's lead: **editor, please confirm.** The self-harm deaths are given as a count only, with no method. **Flag:** the lines name "20 … self-harm".

Wagner's inconsistencies:
- The title says "asphyxial deaths", but Case 4 died of blunt injuries.
- The Discussion says 9% oxygen, the Results 10%. The answer uses 10%.
- The abstract and the introduction disagree on the gas source of 20 earlier deaths. Not used.

Wagner's five deaths may overlap with Garakani's 29 in `cl_n2o_harms_beyond_nerves`.

## Checks
- Cards `sc_tshagharyan_2025`, `sc_chiew_2022`, `sc_wagner_1992`: check_card, 0 failing.
- Anchor check: 30 anchors, 0 to fix. Schema: valid.
- No patch file. No automatic filter stopped any step.
