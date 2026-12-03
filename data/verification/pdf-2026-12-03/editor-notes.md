# Editor's notes for the myth papers (rounds `pdf-2026-12-03`, `-03b`, `-03c`): what to do at merge and install

Kept as the writers' and readers' reports come in, so that nothing they flagged is lost between checking and publishing.

## Round 2 (blind checks), by writer

| Writer | Answers | Round-2 readers |
|---|---|---|
| 848 | adrenochrome, cocaethylene (patch), benzodiazepine dependence, how alcohol kills | 867 (with the cards of readers 833, 834) |
| 849 | brain disease (contested), dopamine | 874 (anchors only) |
| 850 | Vietnam (patch), remission (patch), rats' choice, heroin and ordinary lives | 871, 872 (with the cards of readers 830, 835, 836) |
| 851 | 1980 letter, Halloween candy, scare campaigns, harm ranking (patch) | 869 (with the cards of readers 837, 838) |
| 853 | cannabis: IQ (patch), motivation (patch, now contested), brain size, thinking while high | 880 (anchors only) |
| 854 | schizophrenia trends, lungs, cancer (patches), legal cannabis and young people | 870 (with the cards of readers 839, 840) |
| 855 | psychedelics and mental health, bad trips (patches), trial blinding, ecstasy research | 873 (with the cards of reader 841) |
| 856 | flashbacks (patch), LSD in the body, LSD toxicity | 866 (with the cards of reader 842) |
| 857 | mushrooms addictive, mushroom harms, peyote, ayahuasca | 868 (with the cards of reader 843) |
| 858 | "crack babies", PCP and violence, meth on a night shift (asked as "Does meth help people get through a night shift?") | 879 (anchors only): STOPPED by an automatic filter before any PDF was opened; not retried (CLAUDE.md). The three answers stay staged and unpublished: no second reader has checked them |
| 859 | needle programmes, supervised sites and crime, naloxone and risk | 877, 878 (with the cards of readers 844, 845) |
| 860 | hangover cures, coffee and heart rhythm, nicotine and cancer, vapes for quitting (patch) | 875, 876 (with the cards of readers 846, 847) |

## Held for the senior author (Section 7: shown only in a version he approved, `data/verification/senior-gate.json`)

- `cl_can_smoked_lungs` and `cl_can_smoked_cancer` (writer 854's patches): applying them takes his approved versions off the site until he
  approves the new ones. Hold; send him the new wording once checked. Hold the cancer patch also until Hashibe et al. (2006) is read
  (round `pdf-2026-12-03d`, reader 865): it should replace Tashkin's second-hand Los Angeles figures. Writer 854 notes his to-do page lists
  the cancer answer at 0.5.3 while the file is 0.5.2: check.
- `cl_nic_vapes_stopping` (writer 860's patch, 0.1.2 to 0.2.0): Section 7 and not in the gate: stays off until he approves.

## To mend at merge

- `cl_xc_flashbacks`: section 5 holds persisting perception changes, which belong in 9; its question may take the myth's wording ("Do
  flashbacks happen to everyone after LSD?"). (Writer 856.)
- The site's two existing recovery myth-or-fact items define recovery as "not counting as dependent for a year": right for the survey-wide
  figure, not for the figures by drug: reword when re-stamped. The Vietnam picture now shows 2, 7 and 12 in 100. (Writer 850.)
- Existing myth-or-fact items of patched claims still hold and only need their version raised: `cl_gen_harm_ranking` (0.7.0),
  `cl_xc_psychedelics_mental_health` (0.4.0), `cl_xc_difficult_how_common` (0.3.0). (Writers 851, 855.)
- `cl_nic_smoke_or_nicotine` repeats the report's 3,220 people followed; Murray et al. (2009) analysed 3,320: say whose figure it is, or
  correct. (Writer 860.)
  Editor, 3 December 23:50: the answer is Section 7 (approved version 0.2.0): a patch would take it off the site until he approves the
  new wording, so the mend ("75 lung cancers among 3,220 people followed, by the report's count; the study's own paper analysed 3,320") goes
  to him with the other Section 7 revisions; `cl_nic_cancer` already says it.
- `cl_opi_supervised_injection` gives the Vancouver opening as 21 September 2003; Wood et al. (2006) says 22 September: check the source of
  the 21st. (Writer 859.)
- New answers need their places in `data/site/questions.json` (topic on each page in `pages`), and the questions of revised answers whose
  `q` changed (writer 855: claim 26).
- Writers' page choices to confirm: `amphetamine` added to the dopamine answer (849); `ketamine` added and `mdma` kept for the trial-blinding
  answer though the review holds no MDMA trial (855); `general` added to the naloxone answer (859).
- The existing motivation myth-or-fact item (false, v0.3.1) now reads firmer than the contested claim: its why should mention the mixed review.
  `cl_can_teen_iq` anchor 28 (Curran 2016, Box 1) gives 72 teenagers in the heaviest-use group; Mokrysz's PDF gives 74 (Curran's PDF not on
  file). (Writer 853.)
- `cl_mix_cocaine_alcohol` could join the myths page (writer 848's suggestion; not a myth as worded).
- Hart et al. (2000b) anchors were removed on 12 November under the stopped-readings decision; its card is first-pass: not re-added
  (writer 848).

## Card points the writers found (for the round-2 adjudication)

- `sc_moss_2018`: the College's members reviewed the statement and the two boards approved it (the card says the membership approved it).
- `sc_frisher_2009`: the model figures are in the Introduction's 3rd paragraph (p. 124), not the 2nd.
- `sc_passie_2008`: the chromosome and birth-defect findings are in "Toxicological Data", 3rd paragraph (p. 297), not the 4th.
- `sc_dolder_2016`: "effects lasted up to 12 h, up to 16 h in some" is in the Discussion (PDF p. 14), not the Results.
- `sc_robins_1974`: misses that the paper's "more than two-thirds" contradicts its own Table 3 (65% and 61%).
- `sc_lopez_quintero_2011b`: misses a one-year offset between Figure 1 and the decade values in the text.
- `sc_cole_2014`: the essay calls its 97-person survey unpublished, not the pooled data on 72 people.
- `sc_mclellan_2000`: paragraph locators on pp. 1691 and 1693 are one off (numbers match).
- `sc_wodak_2006` leaves out the hepatitis C paragraph; `sc_tse_2022` leaves out the second Jones subgroup.
- `sc_frank_2001` says "largest" where p. 1616 says "oldest" cohort; `sc_mccarron_1981`'s count of described violent episodes is 202 or 204, not
  certain. (Writer 858.)

## Adjudication (brief: `round2/BRIEF-adjudication.md`), groups that share no claim or card file may run together

All second readers are done (879 stopped by a filter: writer 858's three answers stay unpublished). Started 3 December, 23:20 Athens:
856 (LSD: lsd files), then together 857 (psilocybin, mescaline, dmt-ayahuasca), 860 (alcohol, caffeine, nicotine, cocaine cards) and 854
(cannabis, mdma cards). Next, each when the groups sharing its files are done: 848 (general, benzodiazepines, alcohol, interactions; cards
cross-cutting, benzodiazepines, alcohol, interactions, pcp) after 860; 855 (lsd, psilocybin, mdma claims; cross-cutting and psilocybin cards)
after 856 and 857; 853 (cannabis) after 854; then one after another, because they share `general.json` and the cross-cutting cards: 850,
851, 849, 859. After each: install the plain lines and myth-or-fact items (`install_lines.py`, `install_quiz.py`), blind check
(`make_check.py`), apply, place new answers in `questions.json`, build, publish.

## Old myth-or-fact cards left out as out of date (editor, 3 December 23:50)

Re-stamped, every word still carried by the current lines: `cl_gen_release_deaths` (lines and three items, 0.2.4), one item each of
`cl_can_schizophrenia_trends`, `cl_fent_police_beliefs`, `cl_fent_touch`, `cl_xc_flashbacks`. Still left out, to rewrite through a blind check
if wanted: `cl_xc_flashbacks` "reliving the whole trip for hours" (its why says "mostly in the days after" and "no drug-free group", which the
lines no longer say) and its quiz on what a flashback was like; `cl_fent_police_beliefs` Indiana item (Indiana is not in the lines);
`cl_fent_touch` lab item (the seized drugs' lab result is not in the lines); `cl_opi_supervised_injection` quiz (12 and 5 in 100 not in the
lines); `cl_mdma_pill_content` quiz ("tests end around 2002"). Duplicates of newer items stay out: `cl_can_schizophrenia_trends`
"tenfold" true item, `cl_mdma_hyponatremia` (0.5.0), `cl_mix_opioid_tolerance_loss` (0.1.2). Multiple-choice items are not shown on the site
(only myth-or-fact cards are).

## A lesson of 4 December, 00:03 (editor)

The publish commit of site 2.36.1 took in writer 850's adjudicator's half-done change to `data/claims/general.json` (an editor's patch of
`cl_gen_adrenochrome` was made in the same file a few minutes earlier, and the adjudicator patched `cl_gen_remission` in between), so main
cited a card not merged yet and the publishing run stopped at the validator (nothing went live). Rule from now: while an adjudicator works,
the editor patches no claim file it may touch (general, cross-cutting cards, and its group's substances), or commits that file only after
checking with `git diff` at the moment of the commit that every changed claim is the editor's own.
