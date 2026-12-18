# h33 editor's full read, group B, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h33/text/<reference>/pmc.txt`): three from writer 1503 and three
from writer 1504. For each I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and
every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h33_B.py`, which writes nothing unless every replacement matches exactly once.

- Eight new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". No checked anchor's extracted text was changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The THC and CBD amounts (Englund), the kratom amounts per day
  (Prozialeck), the methanol blood levels (Yip) and the opioid amounts (Salottolo, Volaski) stay in statements and study fields as study conditions only.
- No answer gives medical advice; the CDC report's advice to the public and to clinicians (Yip) is not repeated.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_gen_betel_nut_harms (w1503; Shao 2026), 0.1.1 → 0.1.2

1. **Statement: a harm the review reports was left out, and the possible benefit led.** It said whether betel nut brings on psychotic symptoms "is unclear",
   then that it may ease schizophrenia. The review says long-term, high-dose use may be associated with psychotic symptoms that resolve after stopping
   and recur on use, "indicating a clinically significant relationship"; large studies are lacking, and some earlier studies suggest possible
   benefit in some contexts (Nervous system and psychological effects ¶2; anchor 14). Fix: the psychotic symptoms stated first, with both hedges and the
   possible benefit after them.
2. **Statement: a harm left out.** The review states that use is positively correlated with depressive symptoms (same section, ¶3). Fix: added, on a new
   anchor.
3. **Statement (minor): a hedge dropped.** "Lime added to the chew makes the nut's compounds form reactive molecules"; the review says they "can form"
   them under alkaline conditions (Oral diseases ¶1; anchor 3). Fix: "can form".
4. **Statement (minor): a hedge dropped and a group widened.** Chronic kidney disease: chewing "may be one of the potential risk factors"; the
   protein-in-urine finding was in middle-aged men (Kidney diseases ¶1; anchor 9). Fix: both said.

Every figure stands (600 million; 23.9%; 15-20%; about 6%; about 50%, one source; 123-fold, 17.1 to 880.5; 1.629; 29% against 8%). The second-hand
framing, the missing search method and the animal and cell findings are kept. The short answer, but, how-points, rate and the card stand.

## cl_kra_product_contamination (w1503; Prozialeck 2020), 0.1.1 → 0.1.2

1. **Plain, how[0] and kratom card 1's why (minor): "the concentrated extract held no metals or germs" / "held neither".** It held no measurable metals
   (Results ¶4) and microbes below the assay's sensitivity, "<50 CFU/mL" (Results ¶2; Discussion ¶3). Fix: "no measurable metals or germs" / "no
   measurable amount of either".

Every figure stands (8 products, 2 samples each; 7 of 8 with measurable metals; 6 of 8 with microbes; 0 Salmonella; 13 opioids and 8
benzodiazepines screened, none at a level sufficient for a positive finding). The authors' lead estimate, the speculative sources of the metals, the
one maker following the trade guidelines and the "small number of products" limit are kept as theirs. The short answer, but, rate and both cards
otherwise stand.

## cl_alc_hand_sanitiser_methanol (w1503; Yip 2020), 0.1.1 → 0.1.2

1. **Statement, plain and but: "imported" products rested on no anchor.** Anchor 0 carries only that methanol is not an acceptable ingredient. The
   report's summary box says "some products imported into the United States have been found to contain methanol". Fix: a new anchor there.
2. **Alcohol card 1 (minor): "67 US hand sanitisers".** The FDA had identified 67 products containing methanol, being recalled in the United States
   (Discussion ¶4); the products named were imported. Fix: "67 hand sanitiser products".
3. **Short answer (minor): "4 had died by July".** The count is as of 8 July (main text ¶3). Fix: "by early July" (27 words).

Every figure stands against the text and the table: 62 records; 15 adults, mean age 43 (21 to 65), 13 men; all with metabolic acidosis; 6 seizures;
9 haemodialysis or continuous kidney replacement; 4 died, 4 still in hospital, 7 discharged (4 without sequelae, 3 with new visual impairment); the
illustrative case kept apart from the three. The limits (missed cases, unknown exposure) are kept. The question, but, how-points, rate and card 2 stand.

## cl_can_opioids_after_injury (w1504; Salottolo 2018, Volaski 2026), 0.3.0 → 0.3.1

1. **Statement: it named "its Discussion" as giving the longer opioid duration, and no anchor carried it.** The re-check narrowed anchor 14 to the
   abstract (the known note). Volaski's Discussion ¶1 says opioid use differed "with cannabis users experiencing a longer postoperative average". Fix:
   a new anchor there; the statement now names only what its anchors carry (Table 4 and the 4th Results paragraph in anchor 9, the abstract in anchor 14,
   the Discussion in the new anchor, the adjusted model in anchors 11 and 14).
2. **Statement (minor): "did not need less opioid painkiller".** Neither study measured need: one measured opioid given in hospital, the other weeks of
   prescription and peak daily amount. Fix: "were not given or prescribed less".
3. **how[3] (minor): "too small to rule out real differences".** The minimum detectable difference in delayed union was 11 to 18 percentage points
   (Results ¶3). Fix: "too small to rule out smaller differences".

Every figure stands, checked against Salottolo's Table 2 (7.57 against 5.65, 4.92 against 4.19; 5.59 against 6.10, P = 0.71; 5.28 against 6.00, P = 0.07),
Table 1 and limits, and Volaski's Tables 1, 3, 4 and 5 (4.51 against 4.08 weeks, P = 0.014; 0.68, 0.24 to 1.98, P = 0.484; 0.11, 0.04 to 0.34). The Results
paragraph that reverses Table 4 is stated and the table followed. The short answer, but, rate and all four cards stand.

## cl_can_cbd_no_shield (w1504; Englund 2023), 0.3.0 → 0.3.1

1. **Statement: "CAPE, a self-rated scale" rested on no anchor.** The re-check narrowed anchor 14 to the PANSS-P only. Fix: a new anchor on the CAPE-state
   method paragraph ("a self-rated scale").
2. **Statement and magnitude: "the other memory and attention tasks" (N-back) rested on no anchor.** The re-check took the N-back out of anchor 17, and
   anchor 6 names it in its locator but not its text. Fix: a new anchor on Results > Spatial N-Back (no difference from baseline or between ratios).
3. **Statement: a finding about the highest CBD ratio left out.** Of the people who dropped out at their first visit, "significantly more dropped out after
   receiving 3:1"; the authors judge a CBD effect unlikely as there was no dose response (Results > Participants ¶1; Discussion ¶2). Fix: added, with the
   authors' reading, on a new anchor.
4. **Statement: a harm left out.** Higher CBD ratios increased inhalation time and coughing, and longer inhalation went with lower blood cannabinoid levels
   at the higher ratios (Results > Inhalation and coughing ¶1; Discussion ¶3). This also qualifies "THC levels did not differ". Fix: added, on a new anchor.

Every figure stands (46 of 64; 18 drop-outs, 12 for unpleasant effects; d = 0.82, 0.50, 0.69, 0.60, 1.18, 1.39; PANSS response 12, 10, 15 and 10, P = 0.532;
alpha 0.008). The no-placebo limit, the completers' possible lower sensitivity, the second-hand earlier studies and the authors' low-THC reading are kept.
The short answer, but, how-points, rate and both cards stand.

## cl_opi_pseudoaddiction (w1504; Greene 2015), 0.1.2 → 0.1.3

1. **Statement (minor): the abstract's sentence was widened.** The abstract says the term justified opioid therapy "for non-terminal pain" in patients who
   may appear addicted (anchor 8). Fix: "for pain that is not terminal".

Every figure stands (224 articles: 134, 33, 31, 10 and 16; 0 tested; 206 accepted; 18: 12 for, 4 against, 2 social; 22 with support, 9 listing Purdue;
4 of 12 against 0 of 6). The abstract's "by 2014" and the text's November 2013 search agree on the same set; the answer uses the search date. The
second-hand claims and the authors' proposals are kept as theirs. The short answer, but, how-points, rate and all four cards stand.

## New anchors

- `cl_gen_betel_nut_harms`, shao_2026: Health hazards > Nervous system and psychological effects, 3rd paragraph. Locate: "betel nut use is positively
  correlated with depressive symptoms". Supports.
- `cl_alc_hand_sanitiser_methanol`, yip_2020: Summary box, 'What is already known about this topic?'. Locate: "some products imported into the United
  States have been found to contain methanol". Supports.
- `cl_can_opioids_after_injury`, volaski_2026: Discussion, 1st paragraph. Locate: "with cannabis users experiencing a longer postoperative average".
  Supports.
- `cl_can_cbd_no_shield`, englund_2023:
  - Methods > Psychological measures > CAPE-state, 1st paragraph. Locate: "The CAPE-state is a self-rated scale and was used to assess psychotic-like
    experiences". Qualifies.
  - Results > Cognitive effects > Spatial N-Back, 1st paragraph. Locate: "There were no significant differences between baseline and 0:1, or between
    CBD:THC ratios". Supports.
  - Results > Participants and demographics, 1st paragraph; Discussion, 2nd paragraph. Locate: "on their first visit significantly more dropped out after
    receiving 3:1". Qualifies.
  - Results > Physiological effects > Inhalation and coughing, 1st paragraph. Locate: "greater CBD:THC ratios increasing inhalation time and coughing in
    a dose responsive manner". Qualifies.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_gen_betel_nut_harms | 4 (2 minor) | psychotic symptoms with long-term heavy use left out and called "unclear"; depressive symptoms left out |
| cl_kra_product_contamination | 1 (minor) | "no metals or germs" for none measurable |
| cl_alc_hand_sanitiser_methanol | 3 (2 minor) | "imported" products with no anchor |
| cl_can_opioids_after_injury | 3 (2 minor) | the Discussion named in the statement with no anchor (after the re-check narrowed anchor 14) |
| cl_can_cbd_no_shield | 4 | first-visit drop-outs at the highest CBD ratio and more coughing at higher ratios left out; CAPE and N-back facts with no anchor |
| cl_opi_pseudoaddiction | 1 (minor) | "opioid therapy" for "opioid therapy for non-terminal pain" |

That is 16 problems in 6 answers (8 of them minor), with 8 new anchors and no change to any checked anchor's extracted text. No certainty, status or
direction changed.
- Changed lines: 1 short answer (sanitiser) and 2 how-points (kratom how[0], opioids how[3]).
- Changed cards: 2 (kratom card 1's why; alcohol card 1's statement).

Checks:
- `scripts/editor/v65_anchorcheck.py` with `--all` and `--text /home/claude/v65-scratch/h33/text`: 95 anchors on v65_w1503.json and v65_w1504.json, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 9 hard failures, all of them the known one (cl_gen_incarceration_overdose_deaths points to sc_kajeepeta_2021, a card
  in `_incoming` that is merged at publishing).
