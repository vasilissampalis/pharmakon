# h27 editor's full read, group C, 17 December 2026

Five answers, each read in full against its paper's text (`v65-scratch/h27/text/<reference>/pmc.txt`): statement, plain, magnitude,
limits, grade reasoning, lines (q, short, but, how, how_src, rate) and myth-or-fact cards. Fixes applied by
`scripts/editor/apply_h27_C.py` (every replacement must match once, or nothing is written); cl_gen_bronze_age_hair untouched.
No amount, dose or how-to-take was found in any layer (the cigarettes-a-day and years-of-smoking figures of Rajpathak stay out;
"20 cigarettes a day" in the polonium answer names the review's exposure group, not guidance). No quotation over 15 words.

## cl_nic_polonium (w1206; Zagà 2011) — 0.2.0 → 0.2.1

1. **statement: two quotations in one answer, and one credited to the wrong source.** "a 1980 memo named calcium phosphate fertilisers as the
   main cause and called a switch to ammonium phosphate 'an expensive point'" and "'waking a sleeping giant'". Section 15, 3rd paragraph:
   the memo names the fertilisers; the manufacturers "knew about the studies conducted by Martell" on ammonium phosphate, and "this
   recommendation was considered to be" expensive, not said to be the memo's words. Fix: "…named calcium phosphate fertilisers as the main
   cause, that the manufacturers knew of studies on lowering the radioactivity with ammonium phosphate fertiliser instead, a change they
   judged expensive, and that…". One quotation ('waking a sleeping giant') remains.
2. **card 2 "Tar is the only thing in cigarette smoke that causes cancer." (false): the lines do not carry it.** The answer's own how[0] puts
   polonium on "the smoke particles that make up tar" (Section 8, 1st paragraph; Section 3, 1st paragraph: the particle part without water
   or nicotine is tar), and nothing in the lines names a carcinogen outside tar. Replaced by: "An ordinary cigarette filter stops most of the
   radioactive polonium in tobacco smoke." (false; why: filters cut it by less than 5 in 100 on average, a figure from a study the review
   cites; Section 9, 1st paragraph, anchor [3]).
3. **plain and how[1]: "ordinary filters stop/cut less than 5 in 100" (minor).** Hedge dropped: "reduce Po-210 activity on average by 4.6%"
   (Section 9, 1st paragraph). Fix: "on average" added to both.

Editors' calculation re-done and correct, still marked as ours in the statement, magnitude and anchor [5]: 300 × 0.034 mSv = 10.2 mSv
(about 10 mSv); 80 mSv / 0.034 = 2,353 and 90 mSv / 0.034 = 2,647 (about 2,350 to 2,650). "Yearly" for 0.08–0.09 Sv follows the review's
"equivalent to approximately 300 chest X-rays per year" (12.2, 2nd paragraph) and the abstract's "for a year"; left. Every other figure
stands (6 to 15 times; 4,000 / 60 / 11; 99%; 4.6%; 30% and 6 times; twice, a year after stopping; 4 × 10−4, nearly 5,000, 11.1 million;
85–90 of 100 and under 20%; 50–70%; 481 documents; 1960s; 1980). No change needed: the q ("Is tar the worst thing…?") cannot be answered
from a review that ranks nothing, but the short ("Not the whole story") and the statement say so honestly. Smoking's harms stay plain.

## cl_nic_quit_unaided (w1206; Chapman & MacKenzie 2010) — 0.2.0 → 0.2.1

1. **statement: "studies of whole populations found no lasting effect of nicotine replacement sales on how many people smoke".** A "not
   shown" made into "none": "have failed to show any significant, sustained impact on smoking prevalence" (Does Research into Assisted
   Cessation Apply…, 4th paragraph; anchor [6]), and of NRT "and other pharmacotherapies". Fix: "…failed to show a significant, lasting effect
   of nicotine replacement and other medicines on how many people smoke".
2. **statement and magnitude: three quotations in one answer** ('cold turkey', 'not at all difficult', 'fairly difficult'). Fix: cold
   turkey and fairly difficult unquoted; one quotation ('not at all difficult') kept.
3. **plain: "by two Australian public health researchers" (minor).** The text read gives no affiliation (only Australian funding and a
   consortium); no anchor carries it. Fix: "A 2010 article in a medical journal gathers earlier studies".
4. **how[3]: "and most used no help" (minor).** The group is the unplanned quit attempters (6th paragraph, anchor [8]), not all. Fix: "and
   most unplanned quitters used no help."

Every figure stands (two-thirds to three-quarters; twice as numerous, 8.8%; over 90% of 37 million; 53 / 27 / about 20% (ours); 885, 662,
511, 467 = 91.4%, 44 = 8.6%, 91.3% in the later paragraph; 12/25, 3/29, 0/30, 84, p<0.001; 50–70%; 1995–2006; 47.5% against 23.6% with
the authors' selection-bias note; twice; GSK 2001–2002; NHMRC; not commissioned, externally peer reviewed). Short, but, rate and both
cards stand.

## cl_nic_roll_your_own (w1206; Marcilla 2014) — 0.3.0 → 0.3.1

1. **statement, magnitude, plain, short: carbon monoxide given per cigarette only; per gram of tobacco, the unit the answer uses for
   nicotine, 10 of 11 brands gave LESS than the reference** (Table 3: 16.9 to 27.6 mg/g against 27.9; brand H 32.1). A finding in
   roll-your-own's favour left out, and the short's "about as much" holds per cigarette only. Fix: statement adds "Per gram of tobacco
   smoked, though, 10 of the 11 brands gave less carbon monoxide than the reference (16.9 to 27.6 mg against 27.9; one brand 32.1;
   editors' count from Table 3)."; magnitude likewise; plain "about as much carbon monoxide per cigarette (less per gram of tobacco for most
   brands)"; short "Not by its smoke: in a Spanish lab, 11 roll-your-own tobaccos gave about as much carbon monoxide per cigarette as a
   standard research tobacco, and more nicotine past the filter." (29 words; the machine stays in the but). **New anchor [9].**
2. **card 1 "…gave less carbon monoxide and less nicotine than a standard research tobacco." (false), why "Carbon monoxide was about the
   same".** True per cigarette only (point 1). Replaced by: "In a Spanish lab test, smoke from roll-your-own tobacco carried less nicotine
   past the filter than a standard research tobacco." (false; why: all 11 brands carried more, about a tenth more to nearly twice as much per
   gram of tobacco; a machine did the smoking). Per cigarette all 11 are higher too (Table 4: 1.48 to 2.76 against 1.19).
3. **plain and how[2]: "the filters caught about three times as much of the tar chemicals" — than what?** (Particulate matter, 5th
   paragraph; Table 8: the ratio to 3R4F.) Fix: "…as from the standard one" / "…as with the standard tobacco".
4. **plain and how[3]: the authors' conclusion loses its comparison and its hedge** ("not less hazardous, against popular belief"); Conclusions,
   4th paragraph: "not less hazardous than the reference tobacco, which may be contrary to popular belief"; how[3] also put the fewer-additives
   belief into the conclusion (it is the Introduction's, 2nd paragraph). Fix, plain: "…not less hazardous than the standard tobacco, which
   may go against popular belief."; how[3]: "The authors conclude these tobaccos are not less hazardous than the research tobacco, and call the
   belief that fewer additives make them safer an error."

Every figure re-counted against Tables 2 to 5, 8 and 9 (CO 15.1 / 15.4 to 20.4 against 17.4; nicotine 2.09 to 3.60 against 1.90, 1.10 to
1.89 times; filter plus trap 9 of 11 higher; trap 7 higher, 4 lower; PAHs past the filter above 1 for D, F, G, H, I, J, K and below for A,
B, C, E, up to 3.99; aromatics 0.10 to 0.51 past the filter and above 1 in every filter; averages about 3 and 1.3; 26 of 31 gases lower;
4.66 to 6.98 against 6.73). But, how[0], how[1], rate and card 2 (PAHs) stand.

## cl_gen_27_club (w1207; Wolkewitz 2011) — 0.2.2 → 0.2.3

1. **card 1 (true): "death rates at 27 were no higher than at 25 or 32".** Literally false: 0.57 against 0.56 and 0.54 (Results, 4th
   paragraph; the abstract says "similar"). Fix: "…were about the same as at 25 or 32."
2. **short: "the death rate at 27 matched the rates at 25 and 32" (minor).** Same point. Fix: "…was about the same as at 25 and 32."
3. **statement limits: the 114 excluded musicians given without the authors' note on what they do to the death rate (minor).** Discussion >
   Limitations, 2nd paragraph: likely less famous, and if more likely to be alive, "our estimated musicians' death rate will be too high" —
   a hedge on the two-to-three-times finding. Fix: "…were left out (likely less famous; if they were more likely to be alive, the musicians'
   death rate is too high, the authors note);". **New anchor [8].**

Every figure stands (1,046; 899 = 86%; 71 = 7%; 21,750; 41 of 48; 1 August 2011; 3 of 522; 0.57, 0.56, 0.54; peak at 32; 7 degrees of
freedom; 624 = 60%; two to three times; 1985 to 1992; 114 = 10%; three of seven; no funding). The heroin-overdose explanation stays the
authors' untested possibility. Plain, but, how, rate and card 2 stand.

## cl_alc_centenarians_drink (w1207; Rajpathak 2011) — 0.1.2 → 0.1.3

1. **statement and how[2]: "More than a third of the long-lived credited family history or good genes" (minor).** The share is of the 293
   who answered the open question (Methods, 3rd paragraph; Results, 3rd paragraph; anchor [4]), not of the 477. Fix, statement: "Of the 293
   who answered an open question, more than a third…"; how[2]: "Of those who answered, more than a third thought…". (Card nicotine 2 already
   says "of those who answered".)
2. **plain: "the same share as other Americans of their generation" (minor).** The paper says "similar" (23.9 against 22.4; 12.1 against
   11.3), and the comparison group is white Americans aged 65 to 74 (Methods, 4th paragraph). Fix: "about the same share as white Americans
   of their generation"; how[0] "about 3,000 white Americans".

Every figure stands (477; 97.3; 95 to 109; 74.6%; 3,164; 52.7%; 1971 to 1974; 23.9 / 22.4, P = .77; 12.1 / 11.3, P = .80; 76.4 / 67.0,
P = .07; 59.6 / 74.5 and the paper's own "similar"; 43.1 / 57.2, P = .07; 47.0 / 44.1; 388, 336, 218; 14.7%; NIH). The genes idea stays
the authors' untested hypothesis; the healthier-lifestyle sentence stays. Short, but, rate and the other four cards stand.

## New anchors (both ai-located; v65_anchorcheck: locate found exact, numbers on the page)

- cl_nic_roll_your_own [9], marcilla_2014: "Results and discussion > Preliminary analysis, 6th paragraph; Table 3", locate "the results
  obtained for the yield of CO expressed as mg/g of smoked tobacco": Table 3's carbon monoxide per gram for 3R4F and the 11 brands;
  editors' count 10 of 11 below the reference, brand H above.
- cl_gen_27_club [8], wolkewitz_2011: "Discussion > Limitations, 2nd paragraph", locate "then our estimated musicians' death rate will be
  too high": the 114 excluded were likely less famous; if more likely alive, the musicians' death rate would be too high.

No checked anchor's text or locator was changed.

## Counts

| Answer | Problems | Most serious |
|---|---|---|
| cl_nic_polonium | 3 (1 minor) | card "Tar is the only thing that causes cancer": the lines put polonium on the tar particles, so they do not carry the verdict |
| cl_nic_quit_unaided | 4 (2 minor) | "found no lasting effect" for "failed to show any significant, sustained impact" |
| cl_nic_roll_your_own | 4 | carbon monoxide per gram (lower for 10 of 11 brands) left out; the CO card's "about the same" true per cigarette only |
| cl_gen_27_club | 3 (2 minor) | true card "no higher at 27" while 0.57 > 0.56 and 0.54 |
| cl_alc_centenarians_drink | 2 (both minor) | "more than a third" of the 293 who answered given as of all |

16 problems in 5 answers; 3 cards changed (polonium card 2 and roll-your-own card 1 replaced, 27 club card 1 reworded), 2 new anchors, no change of
direction or certainty. Checks: `v65_anchorcheck.py` on v65_w1206 and v65_w1207 with `--all`: 64 anchors, 0 to fix; schema
(`schema/claim.schema.json`): 0 errors; `python3 -I scripts/validate.py`: 0 hard failures.
