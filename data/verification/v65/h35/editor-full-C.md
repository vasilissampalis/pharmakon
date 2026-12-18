# h35 editor's full read, group C, 18 December 2026

I read four new answers in full against each paper's PMC full text (`v65-scratch/h35/text/<reference>/pmc.txt`): two from writer 1606 and two
from writer 1607, and the parts of two published answers that this batch's patches added: `cl_can_fentanyl_laced` (`data/claims/cannabis.json`,
Andersano et al., 2026, writer 1606) and `cl_n2o_nerve_damage` (`data/claims/nitrous-oxide.json`, Dawudi et al., 2024, writer 1607). For each I
checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The
fixes were applied by `scripts/editor/apply_h35_C.py`, which writes nothing unless every replacement matches exactly once.

- 20 problems in 6 answers; five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read C)". One checked anchor's
  extracted text changed, only to restore the authors' hedge (cl_n2o_nerve_damage, Dawudi, Discussion ¶9).
- `cl_n2o_nerve_damage` goes back from ai-anchored to metadata-verified until its new anchor is checked (the validator requires it).
- No answer quotes more than 15 words, and none has more than one quotation. No drug amount, dose, timing or how-to-take appears in any question,
  line or card. After the fixes every question is at most 12 words and every short answer at most 30.
- chiu_2023: the answer now says only what the documents and the paper show; our own multiplication (16 to 30 times) is gone from every field.

## cl_opi_pharmacy_chain_dispensing (w1606; Chiu 2023), 0.3.1 → 0.3.2

1. **Statement and magnitude: "about 16 to 30 times as much (editors' calculation, reading the range as per pharmacy)".** The paper: Jupiter was
   "distributing between 1.19 million to 2.21 million dosage units of oxycodone to six of its retail pharmacies" (Distribution center activities
   ¶3): it does not say whether the range is per pharmacy or for the six together, so the multiple is ours on a reading the paper does not state.
   Fix: "(the text does not say whether per pharmacy or for the six together)"; magnitude adds the paper's own per-store figure (at least 43 stores
   over 500,000 each) and the authors' words: the DEA's 2012 finding "had led to some individual store locations receiving the same quantities of
   oxycodone in a month than most stores received in a year" (Discussion ¶2; new anchor).
2. **Plain: "supplied six of its stores with about 16 to 30 times the oxycodone an average US pharmacy bought (our calculation)".** Same problem.
   Fix: the warehouse kept shipping large orders after the police chief's letters; the authors write that some stores got in a month what most
   stores got in a year; the suspension dated 2012.
3. **Short: "six Florida stores got about 16 to 30 times an average pharmacy's oxycodone (our calculation)".** Fix: "At Walgreens, lawsuit papers
   suggest not: pharmacists reported pressure to fill more opioids; in Florida, some stores got as much oxycodone in a month as most got in a year."
   (30 words.)

Every other figure stands against Methods, Results (Store-level ¶1–3, Table 1 and note; Management pressure ¶2–4; Distribution ¶1–4; Sponsorship
¶1) and Discussion ¶4 and ¶6 (630, 46,345, 21; 3, 10, 5, 4; 354, 300 miles, 1,500 miles; nearly 20%, over 97%; 8-fold; 2010–2018; 2010, 2013;
3 to 44; 16 letters, over 120 arrests; 75,300 to 145,300; 73,000; 1.19 to 2.21 million; 43, 500,000; 1406,000 as printed; 1997–2001; 2011,
2011–2012, 2020). The but, how-points, rate and the four cards stand.

## cl_gen_full_moon_overdose (w1606; Subramaniam 2025), 0.2.1 → 0.2.2

1. **Statement: admissions on full-moon days "were as common as the lunar calendar predicts".** 17.3 against 17.9 in 100, "closely align"
   (Patient demographics ¶1). Fix: "about as common".
2. **Limits: a limit the authors name left out.** "there was no information on other complications or adverse reactions (such as rhabdomyolysis
   ...)" (Strengths and limitations ¶1; anchor 10), beside the statement's "complications such as delirium did not differ". Fix: added.
3. **Short: "full-moon days had just their expected share".** Fix: "about their expected share" (30 words).

Every figure stands against the Abstract, Methods, Results (Patient demographics ¶1, Outcomes ¶1, Hospital mortality ¶1, other secondary outcomes
¶1) and Tables 1, 3 and 5 (25,577, 172, 795,169, 98% and 67%; 4,426, 17.3%, 864, 3.4%, 3.6% and 17.9% as five of 28, P = 0.68; 1.4%; 1.3%,
56/4,426, 268/21,151, P = 0.99; 1.10 (0.77–1.57), 1.19, 1.10, 1.13, 1.13 (0.67–1.91) in Table 3 against 1.12 in the text; 0.8 and 0.9%; 79.6
against 81.2%, P = 0.030). The full text carries no funding or competing-interest statement, as the answer says. The plain, but, how-points, rate
and both cards stand.

## cl_alc_witness_misinformation (w1607; Gawrylowicz 2017), 0.1.2 → 0.1.3

1. **Plain: the retrograde-facilitation explanation called "a reading they call tentative".** The paper calls tentative its reading that the effect
   is pharmacological rather than expectancy: "These are tentative conclusions and further research is needed to disentangle expectancy and
   pharmacological effects" (Discussion ¶3); the explanation itself is offered as "A potential explanation" (¶2). Fix: "that it was the alcohol
   itself, not expecting it, they call a tentative reading".
2. **Plain and rate: "real witnesses often drink more".** The paper: higher levels of intoxication "are more likely to be found in the real world"
   (Discussion ¶9). Fix, both: the authors note real witnesses are more likely to have higher alcohol levels.
3. **But: "earlier studies of drinking while seeing an event found worse or no different memory".** Second-hand, from the Introduction ¶1–2.
   Fix: "studies the paper cites, of drinking while seeing an event, found ...".
4. **Card (alcohol, false) why: "Earlier studies ... found worse or no different memory."** Same. Fix: "Studies the authors cite, ...".

Every figure stands against Method, Results and Tables 1 to 3 (83, 60 and 23, 18 to 58, 27.38; 28, 28, 27; 4 min 25 s; 330 words, five planted
items; .065%, .03 to .11%; .50, .30, .27 with their intervals; p = .002, .001, > .999; p = .035; p = .956, .267; testify p = .002 and .001;
confidence p = .562, .390; narrative A 2.14 against B 1.40, p = .002, interaction p = .441). The statement, short answer, how-points and the other
card stand.

## cl_meth_street_purity (w1607; Koncsol 2026), 0.1.2 → 0.1.3

1. **Statement and magnitude: the purity figures given without how they were computed.** Concentrations measured as base were converted to the
   hydrochloride salt, "any samples ≥ 85% mass fraction methamphetamine freebase were treated as pure and were imputed to be 100%", and samples
   below the limit of quantitation were imputed as 0.1% (Methods, Laboratory-based confirmatory analysis ¶3). Fix: added to the limits and the
   magnitude (new anchor).
2. **Plain: "In Los Angeles, mostly not."** Wider than the group measured (samples people chose to bring to one program). Fix: "In one Los Angeles
   drug checking program, mostly not."
3. **Short: 31 words.** Fix: "Mostly not, in Los Angeles drug checking: about 9 in 10 samples bought as meth that held it had nothing else detected.
   The surprise: meth turned up in other drugs." (30 words.)
4. **How-point: "Where measured, meth averaged about 15 to 18% ... in samples bought as fentanyl or heroin".** From 30 and 9 samples. Fix: "In the
   few samples measured, ...".

Every figure stands against the Abstract, highlights, Results, Tables 1 to 3 and the Discussion (2193; 652; 432, 4, 220; 441, 432, 9; 387, 89.6%;
cocaine 9, ephedrine 8, lidocaine 8, fentanyl 7, 1.6%; 208, 172 against 145; 78.2%, SD 24.0; 72% in the highlights; 62/733, 34/207, 19/136, 19/27,
7/17, 6/52, 6/158, 3/75; 17.5% of 30, 15.2% of 9, standard deviations swapped between text and Table 3; 81% and 7%). The but, the other how-points,
rate and all nine cards stand.

## cl_can_fentanyl_laced, Andersano 2026 part only (patch of w1606; data/claims/cannabis.json), 0.6.1 → 0.6.2

1. **Statement and plain: a finding the paper cites on the very question left out.** "This is consistent with a 2021 study in Connecticut that found
   fentanyl in illicit cannabis as a standalone case of unintentional contamination" (Detections ¶1). Without it the answer reads as if fentanyl had
   never been found in cannabis itself. Fix: added to the statement and the plain as second-hand (new anchor).
2. **Card (cocaine, false): "The cocaine found in seized cannabis ... was mostly added on purpose."** The origin of the cocaine is the authors'
   reading ("most likely arose from poorly cleaned preparation areas", Detections ¶2), not a finding, so the false verdict judged a reading as fact.
   Fix: "Researchers who found cocaine in seized cannabis from Arizona and California concluded that most of it was added on purpose." (false; the
   why stands.)

Every figure stands against the Abstract, Methods, Table 1, Detections ¶1–4, Table 2 and the Conclusion (21 November 2023 to 4 June 2024; 79 from 37
seizures, 39 from 24 inspections; 16 drugs; 25 of 118, 21.2%; cocaine 24, 20.3%; methamphetamine 4, 3.4%; MDMA 1, 0.9%; 1 USPIS, 2.6%, 24 MCSO,
27.8%; 3.38 to 12,000 ppm, median 133; 1.2% by weight; over two orders of magnitude; about 0.2%; recoveries 79.8, 77.5, 71.1%). The short answer,
but, how-points, rate and the other four cards stand.

## cl_n2o_nerve_damage, Dawudi 2024 part only (patch of w1607; data/claims/nitrous-oxide.json), 0.8.2 → 0.8.3

1. **A harm the paper reports left out.** Table 1: "Sphincter dysfunction | 33/176 (19%)". Fix: added to the statement ("trouble controlling bladder
   or bowel") and the plain ("about 1 in 5") (new anchor).
2. **Statement: "whose arrival on the market around 2018 the authors link to the rise".** The paper: the rise "dates back to around 2018, coinciding
   with the introduction of N2O carboys", whose ease of use "may have facilitated higher consumption, which could be another factor" (Discussion ¶9).
   Fix: "coincided with the rise and, the authors suggest, could be another factor in it"; anchor 29's extracted text restored to the same hedge.
3. **Plain: "about three times as common as Guillain–Barré syndrome".** The paper gives 7.48 against 2.47, not a multiple. Fix: "(our calculation)".
4. **Plain: "Hospitals across the Greater Paris area counted every adult they treated".** 78 of 81 units took part and reported their cases
   (Results ¶1). Fix: "(78 of 81 units asked) reported every adult they had treated".

Every figure stands against the Abstract, Methods, Results ¶1–6, Table 1 and Discussion ¶3, ¶6–9 (78 of 81; 181; 169, 95%; 143/178; 107, 60%;
169/178; 44, 66, 68; 42/128; 5/64; 168, 96%; 18/161; 23.1; 61/167, 37%, 8%; 127/177, 144/172; 91/127; 0.75, 0.66, 0.84, 3.77; 6.15, 0.35, 7.48,
2.47; 16.64, 20.34; 60, 109, 29 of 181; 12.4 million). The short answer, but, how-points, rate and both cards stand.

## New anchors

- cl_opi_pharmacy_chain_dispensing: chiu_2023, Discussion, 2nd paragraph (some stores received in a month what most received in a year).
- cl_meth_street_purity: koncsol_2026, Methods > Laboratory-based confirmatory analysis, 3rd paragraph (salt conversion; 85% base counted as pure; below the limit as 0.1%).
- cl_can_fentanyl_laced: andersano_2026, RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 1st paragraph (the 2021 Connecticut case, second-hand).
- cl_n2o_nerve_damage: dawudi_2024, Table 1, row 'Sphincter dysfunction' (33/176, 19%).
- (No new anchor for cl_gen_full_moon_overdose: the added limit stands in anchor 10; none for cl_alc_witness_misinformation.)

## Checks

- `python3 -I scripts/editor/v65_anchorcheck.py` on `v65_w1606.json` and `v65_w1607.json` with `--all` (70 anchors), and on the two published
  answers' new anchors: 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 35 hard failures, all the known ones (cl_can_fentanyl_laced, cl_n2o_nerve_damage and cl_psi_smoking point to
  sc_andersano_2026, sc_dawudi_2024 and sc_johnson_2026, cards in `_incoming` merged at publishing).
