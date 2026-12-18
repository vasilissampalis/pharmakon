# h32 editor's full read, group C, 18 December 2026

I read six answers in full (writers 1455 and 1456) against each paper's PMC full text (`v65-scratch/h32/text/<reference>/pmc.txt`). For each I
checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card.
The fixes were applied by `scripts/editor/apply_h32_C.py`, which writes nothing unless every replacement matches exactly once.

- Two new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read C)". No checked anchor's extracted text, page or locator was changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The opioid tablets of the Michigan script and the
  diazepam dose of the Brussels study stay out. The butts-per-litre figures of the fish study are study conditions for litter in water, kept
  to the statement and magnitude; the lines say only "a small amount".
- No answer gives medical advice.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_opi_new_doctor_turned_away (w1455; Lagisetty 2019), 0.1.1 → 0.1.2

1. **Statement and plain: the back pain was put into the first question.** The plain said callers posed as the child of a woman "who takes
   opioids for long-term back pain". The script asked only "is it okay if my mother takes opioids for pain?"; the back pain after an old car
   accident was described only "if the clinic requested more information" (Methods, 4th paragraph; anchor 0). The 79 refusals were given
   before that. Fix: the statement says the scenario simulated long-term treatment for chronic pain, and the back pain was described only to
   clinics that asked; the plain says "long-term pain".
2. **Plain and how[3]: "going without care for other illnesses" (minor).** The authors' worry is "reduced access to treatment for other medical
   and psychiatric comorbidities" (Discussion, 5th paragraph; anchor 7). Fix: "getting less care" (plain), "get less care" (how[3]).

Every figure stands, checked against the Results and the Table: 667, 219 (32.8%), 194 (88.6%); 94 and 100; 79 (40.7%), 81 (41.8%), 33 (17.0%)
and its 1, 4, 20, 7 and 1; odds ratios 2.99, 3.10, 0.92, 1.10 and 0.65 with their intervals; the second-hand 13% and "less than 10%". The short
answer, but, rate and both cards stand.

## cl_can_grows_wildlife (w1455; Bauer 2015, Gabriel 2015), 0.1.1 → 0.1.2

1. **Short answer and plain: the fishers placed in northern California.** The short said "Not as grown in northern California: poisons killed
   1 in 10 fishers". The fishers came from two populations: one in northern California and one in the southern Sierra Nevada (Gabriel, Methods >
   California Fisher Project areas, 1st paragraph); 6 of the 13 poisoned fishers were from the southern Sierras (Results > Poisoning, 3rd
   paragraph). Fix: short "Not as grown in California"; plain "Not the way it was grown in California's forests", with Bauer's four valleys "in
   the north of the state".
2. **Statement, plain and how[3]: the authors' judgement widened.** Bauer's abstract says "In the most impacted study watersheds, diminished
   streamflow is likely to have lethal or sub-lethal effects on" listed salmon and steelhead "and to cause further decline of sensitive amphibian
   species". The answer dropped "the most impacted", and the plain had the flows likely to "kill or harm ... sensitive amphibians". Fix: "in the
   most affected watersheds" (statement), "in the worst-hit valleys ... push sensitive amphibians further into decline" (plain), "in the worst-hit
   watersheds ... further reduce sensitive amphibians" (how[3]).
3. **Statement: the sentence on Bauer's correction rested on no anchor.** No anchor on the paper's text can carry it. I read the correction
   (PLoS One 2015;10(9):e0137935, PMC4559473): it corrects the equations of the Methods' hydrologic subsection and says "These errors do not
   affect the results". Fix: the sentence is taken out of the statement and the correction is named in the changelog.
4. **Statement: "a published range" (minor).** The 3.8 to 56.8 litres come from "both published and unpublished sources" (Methods > Plant
   Abundance and Water Use Estimates, 2nd paragraph; anchor 3). Fix: "near the middle of a range from published and unpublished sources".
5. **Changelog (note only).** The 0.1.1 fix-pass line of this answer and of cl_alc_closing_hours_violence lists the fixes for all three of
   writer 1455's answers. The history is not rewritten; my changelog line says so.

Every figure stands, checked against Tables 3 and 4 and the Results: 23,046 to 31,895 plants; 2–23%, 34–165%, 36–173%, 17% and >100% (9 of 38
years); over 50% in most years in two watersheds; under half and 6% for registered diversions; Gabriel's 167, 129, 90, 21, 13, 3 and 2; 11
anticoagulant deaths; 5.6% (SE 3.1) and 18.7% (SE 2.9); 79% (46 of 58) and 85% (86 of 101); odds ratios 2.75 and 2.56. The abstract's "57%
increase" is left out, as the writer reported. The but, rate and both cards stand.

## cl_alc_closing_hours_violence (w1455; Rossow 2012, Kypri 2011), 0.2.0 → 0.2.1

1. **Short answer: 31 words, and "No, the opposite" for an association.** Both studies are observational and the answer's own relation is
   "is-associated-with". Fix: "Not in these studies. In 18 Norwegian cities, each extra hour bars could stay open went with about 16 in 100 more
   police-recorded city-centre assaults on weekend nights." (28 words.)
2. **how[1]: the comparison read as a gap between places.** The how-point said earlier closing "went with about a third fewer night-time
   assaults than in a nearby nightlife area". That reads as if the city centre had a third fewer assaults than Hamilton. The city centre had
   about four times as many (99.0 and 67.7 a quarter, against 23.4 and 25.5). The 37% is the fall relative to Hamilton's change (Results > Test
   of primary hypothesis, 1st paragraph; Table 2). Fix: "night-time assaults there fell by about a third, while in a nearby nightlife area they
   stayed about level."
3. **Statement: the note on the Methods' reversed counts rested on no anchor.** The Methods say "extended (n = 10) or restricted (n = 3)"
   (Statistical analyses, 1st paragraph); the Results and Table 2 give 10 restricted, 3 extended and 5 both. The note is right. Fix: a new anchor
   carries it.
4. **Changelog (note only).** As in the answer above.

Every figure stands, checked against Tables 2 to 4 of Rossow and Table 2 of Kypri: 18 cities, 774 observations; 4.8 (2.60 to 6.99), 29.2, 16%
(9 to 24%), 22% and 13%; 6.22 and 5.53 with their intervals, 19–21% and 22–24%, t 0.25 and 0.14; 99.0 to 67.7, 0.66, 23.4 to 25.5, 1.02, 0.63
(0.49 to 0.81 in the table, 0.47 to 0.81 in the abstract), bootstrapped 0.40 to 0.99, 33 a quarter; 67%, 26%; 15 to 17.5; 27% to 12% and 21% to 20%.
Hamilton's voluntary take-up of "some" elements follows the Discussion (paragraphs 1 and 8); the Methods say "most elements" with doubts about
compliance, and anchor 7 carries both. The plain, but, other how-points, rate and both cards stand.

## cl_xc_dmn_ego_network (w1456; Girn 2026, Gattuso 2023), 0.2.2 → 0.2.3

1. **Statement and grade reasoning: "one author is shared".** Two authors of the 2023 review, Timmermann and Nutt, are also authors of the 2026
   analysis (author lists in `data/references/psychedelics.json`). Nutt is the review author who consults for psychedelic companies. Fix: the
   statement names both, as an editors' note from the reference records; the reasoning says "share two authors". The status (mixed) and certainty
   are unchanged.
2. **Statement: the review's own positive reading was left out.** The review writes that "there are clear associations" between reduced
   connectivity within the network, altered states of consciousness and therapeutic outcomes, before saying that the direction of causality is
   difficult to ascertain (Discussion > Synthesis of Data, 1st paragraph; anchor 15). The statement gave only the caution. Fix: both are given, as
   the review's reading.
3. **Mescaline card 2 taken off.** "A 2023 review of default mode network studies in humans included none on mescaline." That is what one
   review's search did not find, not a fact worth a reader's time. Checker 1472 also flagged it for making one review's silence into a
   statement about the research. The other mescaline card stands.

Every figure stands, checked against Table 1 and the text: 11 datasets; 267 in the text and 273 in Table 1, 560 connectomes and 519 analysed; DMT
n 15 in the text and 20 in Table 1; ayahuasca 9; Gattuso's 28 papers, 17, 8 and 4, and 2 of 28 with 60 or more. Girn's abstract says
"weak-to-moderate"; the short says "weak and uneven" of the default network, where the Discussion finds the effects "smaller and less reliable",
so this stands. The plain, but, how-points, rate and the other six cards stand.

## cl_alc_brain_recovery (w1456; Gonzalez 2026, Petit 2026), 0.3.1 → 0.3.2

1. **Statement: a smaller corpus callosum with more binges.** This is the known issue. The statement said more past-year binges "went with
   smaller volumes ... in 13 of 42 brain regions ...: 12 grey matter regions ... and the corpus callosum". It then hedged, because Table 2 prints a
   positive main coefficient (0.090) beside −0.005 over time. Anchor 18 no longer carries the Results-text claim. Fix: smaller volumes are stated
   for the 12 grey matter regions only, and the corpus callosum is "significantly linked", with the direction left unclear by the paper's own
   figures. The plain and how[0] say the same.
2. **Statement: "falling faster over time" in all 13 regions.** The text gives the accelerated decline only for the superior frontal and
   rostral middle frontal regions (Results > Past year binge drinking episodes, 1st paragraph). Table 2 prints the interaction p as 0.003 and
   < 0.001 for those two, where the text says "< 0.001 for each". Fix: the statement gives faster decline for those two regions, as the text
   says; the magnitude gives both readings.
3. **Statement and magnitude: a count that the table contradicts.** By Table 2's likelihood ratio test column as printed, 13 grey matter regions
   are under the 0.0012 bar in the first model. Four of them are temporal (superior temporal, inferior temporal, banks of the superior temporal
   sulcus, fusiform) and two occipital (lateral occipital, and lingual at 0.001). The text counts 12, with two temporal and one occipital. In the
   within-person model the table also puts regions the text does not name under the bar (medial orbitofrontal, precentral, postcentral,
   precuneus, transverse temporal, inferior parietal). Fix: both are stated as the editors' reading, with the table's possible misalignment from
   the "Cingulate" row down (new anchor). The lines keep the text's count of 12 and "parts of the front of the brain", which are true as far as
   they go.
4. **Plain: "with yearly scans for up to ten years" (minor).** There was a baseline visit and nine yearly follow-ups, which is up to ten scans
   over nine years. Fix: "with up to ten yearly scans".

Every other figure stands, checked against Tables 1 and 2 and the text: 690, 454, 831; β −0.223 (0.018), −0.206 (0.026), −0.013 (< 0.001); 0.03
(0.02) with likelihood ratio test p < 0.001, exploratory; 19 with anomalies; Petit's 37 (21 men, 16 women, mean age 46, 35 smokers), day 19, 17
controls; t(36) 2.651, 3.343, 3.245, 2.399 with their FDR p values; the lobes and subregions; sex effects p 0.015 to 0.048, not surviving FDR.
The short answer, but, rate and both cards stand. The status stays "replicated" (two independent teams, same direction, different measures),
and the certainty stays very low.

## cl_nic_butts_fish (w1456; Slaughter 2011), 0.1.2, unchanged

No problem found. Every figure was checked against the abstract, the Results, Figures 1 and 2's legends and Table 1: LC50s of about 1
(1.1 and 0.97), 1.8 and 4.3, 5.1 and 13.5; 20 fish per concentration; 90% control survival; the order of toxicity; the people-smoked against
machine-smoked comparisons; the daphnid comparison and the 2002 hazard assessment, both marked second-hand. Butts per litre is a measure of
litter in water, not a drug amount. The lines say only "a small amount". The note that the correction (Tob Control 2011;20(6):418) could not
be read stays; the PMC abstract and Results give the same figures.

## New anchors

- cl_alc_closing_hours_violence [14], rossow_2012, "Methods > Statistical analyses, 1st paragraph; Results, 1st paragraph; Table 2": the
  Methods' "extended (n = 10) or restricted (n = 3)" against the Results' and Table 2's 10 restricted, 3 extended and 5 both (qualifies).
- cl_alc_brain_recovery [21], gonzalez_2026, "Table 2, column 'LRT (P value)' of both models, rows 'Superior frontal' to 'Pericalcarine'": the
  regions under the 0.0012 bar as printed in both models; the editors' count of 13 grey matter regions against the text's 12; possible
  misalignment from the 'Cingulate' row down (qualifies).

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_opi_new_doctor_turned_away | 2 (1 minor) | the back pain put into the first question, which said only "pain" |
| cl_can_grows_wildlife | 4 (1 minor), plus a changelog note | fishers from two California populations placed in northern California; the authors' "most impacted watersheds" dropped; the correction sentence had no anchor |
| cl_alc_closing_hours_violence | 3, plus a changelog note | a how-point read as a third fewer assaults than in the comparison area; a 31-word short answer stating cause |
| cl_xc_dmn_ego_network | 3 | two shared authors, not one; the review's "clear associations" left out; a trivia card |
| cl_alc_brain_recovery | 4 (1 minor) | a smaller corpus callosum stated where the table leaves the direction unclear; faster decline claimed for all 13 regions; the text's count of 12 regions, which the table contradicts |
| cl_nic_butts_fish | 0 | none |

That is 16 problems in 5 of the 6 answers (3 minor), plus one changelog note on two answers. There are 2 new anchors. No checked anchor was changed.
Five answers were bumped. Changed lines: 2 short answers (grows, closing hours) and 4 how-points (Lagisetty 3, grows 3, closing hours 1, brain
recovery 0). One card was taken off (the DMN mescaline card 2). No answer changes its direction, relation, status or certainty.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1455.json and v65_w1456.json with `--text /home/claude/v65-scratch/h32/text --all`: 100 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 15 hard failures, all of them the known one (cl_ghb_drink_spiking points to sc_dalaker_2024, a card in
  _incoming that is merged at publishing).
