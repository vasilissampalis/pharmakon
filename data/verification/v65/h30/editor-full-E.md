# h30 editor's full read, group E, 18 December 2026

I read five answers in full (writers 1359 and 1360) against each paper's PMC full text (`v65-scratch/h30/text/<reference>/pmc.txt`). For each I checked the
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h30_E.py`, which writes nothing unless every replacement matches exactly once. No checked anchor's locator was changed; one checked
anchor's extracted text was changed only to put back the authors' hedge (smith_2025b [7]). No quotation over 15 words, and no answer has more than one. No
amount, dose, timing or how-to-take appears in any question, line or card (one timing, "every night", taken out of a how-point; see poppy seed tea). Every
short answer is at most 30 words, and every question at most 12.

## cl_gen_ssri_violence_young (w1359; Molero 2015), 0.2.2 → 0.2.3

1. **Statement: "any change to prescribing would have to weigh harms of poorly treated depression, such as suicide".** "Poorly treated depression" is the
   journal's editors' summary, not the authors. The authors write that changes "to the advice given to young persons" need careful thought, as the benefit
   from less violence "may be countered by increases in other adverse outcomes (such as more disability, rehospitalisation, or suicides)" (Discussion, 5th
   paragraph; anchor [9]). Fix: the paper's words.
2. **Short (32 words) and cards: the surprise not leading (minor).** The short ran over 30 words and led with the link. The paper: "no association ... was
   found for the majority of people who were prescribed these medications, including individuals aged 25 y and older" (Discussion, 5th paragraph). Fix:
   "Not for most people. Swedish records: no clear rise in violent crime convictions on SSRIs at 25 and over; at 15 to 24, a link, 1.4 times the off-medicine
   rate." (30 words). A third card added (false): "people aged 25 and over were clearly more often convicted ... on SSRI antidepressants than while off them"; carried by
   the statement (all three age bands' intervals include no difference).

Every figure stands, checked against Tables 1 to 3 and the text: 7,917,854 / 856,493 (10.8%); 8,377 (1.0%); 1.19 (1.08 to 1.32); 1.22; 1.22; 1.20; 2.66;
1.43 / 1.20 / 1.06 / 1.07; men 1.40, women 1.75, 1.67, 1.80; low / moderate / high 1.27 / 1.11 / 1.06; 1.18 (Poisson); in 15 to 24, 1.28, 1.22, 1.13, 1.29,
1.98; 996 / 608 / 356 / 197. The defined-daily-dose bands stay in the statement only as study conditions; no line or card holds them. The rise in accidents
and alcohol emergencies in the young is in the plain and a how-point. But, how, rate and the two cards stand.

## cl_alc_bats_flight (w1359; Orbach 2010), 0.2.2, unchanged

No problem found. Every figure stands: 3 / 7 / 35 / 19 / 11 / 31 (106, editors' sum); 5 / 15 / 12 / 5 / 14 (51, Figure 3 legend); F(1, 73) 0.115, p 0.736;
Wald 1.72 / 0.11 / 1.01 / 0.04 with their p; MANOVA F(3, 84) 1.17, p 0.325; species F(4, 73) 3.217, F(12, 223) 11.55, Fisher p < 0.001; no collisions. The
alcohol strength and blood alcohol readings stay out of every line and card ("meant to make them clearly drunk"). The authors' "suggest" and "at the
concentration we studied" are kept (as "one alcohol strength"); the saliva strips' subjectivity, the pooled species, the bats' full stomachs and the cited
harmed animals (second-hand) are kept. Short, but, how, rate and the card stand.

## cl_alc_spontaneous_combustion_history (w1359; Smith & Lock 2025), 0.1.3 → 0.1.4

1. **Statement, plain, how[3], card 2 and anchor [7]: the 'fat wick' explanation stated as fact, with an "outside" heat source.** The paper: "The idea is
   that if a 'heat source [chars] and crack[s] the skin' of an obese torso, it could lead to an escape of adipose tissue, which ignites and acts as a wick"
   (What is SHC?, 1st paragraph); it names no "outside" source. Fix: "the idea that a heat source that chars and cracks the skin could let body fat escape,
   catch fire and burn like a wick" (statement); "they cite forensic papers' idea that a heat source cracking the skin could let body fat burn like a wick"
   (plain, how[3]); hedge restored in anchor [7]'s extracted text.
2. **Plain: 11 of 21 doctors "included a section ... and tied it to drinking spirits".** Not all did: Macnish, one of them, had a chapter but was "very
   sceptical" (1820s, 6th paragraph; anchor [3]). Fix: "included a section on 'spontaneous human combustion' in their writing on alcohol".
3. **Card 2's why carried only "discredited" for a verdict about what doctors today accept.** The paper: "most doctors no longer believe in SHC"
   (Introduction, 3rd paragraph; anchor [9]). Fix: "The study's authors say most doctors no longer believe in it, and call its link with drinking discredited.
   For rare bodies burned through the middle, they cite a 'fat wick' idea from forensic papers."
4. **Card 1's why: "11 of the writings of 21 key doctors" (minor, garbled).** Fix: "the publications of 11 of 21 key doctors who wrote on alcohol in that
   century did".

Every figure stands: 11 of 21; 57 cases, 40 / 17; 10 novels, 9 male victims; Lair's 12 cases; 1804, 1823, 1827, 1839, 1850, 1852, 1870, 1888, 1892, 1894,
1901; 2011 and 2012 (second-hand). The authors' readings (Trotter "seems", Macnish "on our reading", the influence on early chemistry of alcohol) stay marked as
theirs. Short, but, how[0] to [2], rate and card 1's statement stand.

## cl_gen_mad_honey (w1360; Ullah 2018), 0.1.2 → 0.1.3

1. **Short and plain: "One kind can" (make you ill / poison you).** The paper names more than one: "There are two types of honey intoxication/poisoning",
   grayanotoxin (mad) honey and "tutin honey poisoning ... reported in New Zealand" (Introduction > Honey, 3rd paragraph), and it cites 8 deaths in 31
   patients in China after honey holding Tripterygium hypoglaucum toxins (anchor [11]). This answered the question narrower than the paper and left a reported
   harm (deaths) out of the plain. Fix, short: "Yes, more than one kind. 'Mad honey', from rhododendron flowers, is taken as a sex booster; in 1,199 reported
   poisonings, nearly 1 in 3 had a heart-signal block." (28 words). Plain: "Yes, more than one kind", and "It also cites honey poisonings from other plants:
   from tutin, a shrub toxin, in New Zealand, and a Chinese series in which 8 of 31 people died after eating honey holding another plant's toxins."
   Statement: tutin honey added. New anchor [15].
2. **Plain: "nearly 3 in 10" for AV block 370 of 1,199 (30.8%).** 30.8% is above 3 in 10. Fix: "about 3 in 10" (the short's "nearly 1 in 3" stands).
3. **Plain: "can be dangerous and easy to miss" (minor, a word softened).** The abstract: "life-threatening and hard to recognize" (anchor [12]). Fix:
   "life-threatening and hard to spot".
4. **Statement: "Kidney, liver and seizure effects were seen only in animal studies, with no report of them in people"**, while the same statement lists
   convulsions among patients' signs. The paper says both (Poisoning effects, 9th paragraph: "Excessive salivation and convulsions ... may also be presented
   by some patients"; 10th: animal convulsions and seizures, "there is no report of these effects in humans"). Fix: "Animal studies found kidney and liver
   damage, convulsions and seizures, which the authors state have not been reported in people, although elsewhere they list convulsions among the signs some
   patients show; the paper does not reconcile the two."
5. **Rate line (minor): no grade named**, unlike every other rate line. Fix: "Very low: one review ...".

Every figure stands, checked against Tables 4 and 5 and the text: 69 of 84 articles, 1,199 cases; 599 (49.9%), 237 (19.7%), 619 (51.6%), 426 / 451, 176,
136; 954 (79.5%), 46, 104 (8.7%), 53 / 138, 1, 370 (30.8%); 90%; 5 times; 40 to 60; 8 of 31 (25.8%); 401 BC, 67 BC; 24 hours. The amounts of honey and the
treatment doses the paper gives are in no field. But, how and the card stand.

## cl_opi_poppy_seed_tea (w1360; Haber 2019), 0.1.1 → 0.1.2

1. **Statement, plain and short: the tea "carries morphine".** The paper's content runs from "< 1" upward with the extraction method (Drug Concentrations,
   2nd paragraph) and its conclusion is "Unwashed poppy seeds may contain sufficient alkaloid residue to produce tea with a substantial morphine content"
   (Conclusions, 1st paragraph). Fix: "can carry morphine" in all three. New anchor [14].
2. **Plain: the baker's seizure listed among the tea's harms without the hedge the how-point has.** The paper: the seizure "appeared to physicians to be the
   result of a toxic encephalopathy" (Cases from the Literature, 4th paragraph). Fix: "(the paper does not show the tea caused the seizure)".
3. **Plain: the cited cases "could not stop" (minor).** Only the Australian woman is described as failing to stop; the others became dependent (escalating
   use, withdrawal). Fix: "and became dependent on it". The survey is marked "cited by the review".
4. **How[3]: "a baker who drank it every night" (timing in a line).** Fix: "a baker dependent on it".
5. **Short (minor):** kept at 30 words with "can carry" ("; 46% of 24 patients ..."). **Rate line (minor): no grade named.** Fix: "Very low: one case ...".

Every figure stands: 46% of 24, 5 of 24, 2 of 24; 42-year-old man, COWS 23 then 8; about a dozen articles; 82, 55 years, COWS 26; 43, 10 years; 26 and 22;
26-year-old baker; two men, about 170 beats a minute, intensive care, 72 h; 54-year-old woman. No amount of seeds, tea, morphine or medicine is in any field.
"Every person described as dependent had used opioids before" holds (the 82-year-old woman's opium; the others' heroin; the authors' patient's opioid use
disorder). But, how[0] to [2] and both cards stand.

## Counts

- Problems: 16 in 5 answers (Molero 2, Orbach 0, Smith & Lock 4, Ullah 5, Haber 5); 6 of them minor.
- Most serious: the mad honey answer said only one kind of honey poisons and left the reported deaths after another plant's honey out of the plain; the
  'fat wick' explanation and the poppy seed tea's morphine stated without the papers' hedges.
- New anchors (2, status ai-located, located by the v65 editor's full read E): ullah_2018 [15] (Introduction > Honey, 3rd paragraph, tutin honey);
  haber_2019 [14] (Conclusions, 1st paragraph, "may contain sufficient alkaloid residue").
- Anchor extracted text changed to restore a hedge: smith_2025b [7].
- Cards: one added (Molero, no clear link at 25 and over, false); two whys rewritten (Smith & Lock).
- Checks: `scripts/editor/v65_anchorcheck.py --all` on v65_w1359.json (37 anchors) and v65_w1360.json (31 anchors): 0 to fix. Schema
  (`schema/claim.schema.json`): 0 errors on all five. `python3 -I scripts/validate.py`: 0 hard failures.
