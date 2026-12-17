# h28 editor's full read, group C, 18 December 2026

Six answers (writers 1255 and 1256), each read in full against its paper's full text (`v65-scratch/h28/text/<reference>/pmc.txt`):
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. Fixes applied by
`scripts/editor/apply_h28_C.py` (every replacement must match once, or nothing is written). No checked anchor's text or locator was
changed. No amount, dose or how-to-take in any line or card: coffee appears only as "a few cups" in words (notes.md allows it where the
finding needs it), the INCB's daily morphine figure appears nowhere, no newborn treatment schedule, no cigarettes a day. No quotation in
any line or card. The coffee answer states the suicide finding as a cohort link, with no method and no "protects"; its question is not
about suicide itself.

## cl_caf_coffee_suicide_link (w1255; Lucas 2014), 0.2.2 → 0.2.3

1. **q and short: "Is coffee bad for your mood?" answered "They measured suicide, not mood" (the most serious in this group).** The
   question was answered beside the point and the short answer led with a caveat, not the surprise. The finder's question (notes.md,
   myth 13) is "Is coffee bad for your mental health?"; checker 1265 rightly objected to answering it as if all mental health had been
   measured. Fix: q "Is coffee bad for your mental health?"; short "On the one thing measured, suicide: among 208,000 US health workers,
   those drinking a few cups of coffee a day died by suicide about half as often as near non-drinkers." (30 words); but adds "and
   measured suicide, not mood".
2. **plain led with the caveat (minor).** Reordered so the finding comes first and the "suicide only" scope second; nothing added.
3. **plain "people prone to anxiety or panic often avoid caffeine"; statement "people prone to panic" (minor).** Discussion, 6th
   paragraph: "persons with panic attacks and panic disorder often avoid caffeine" (anxiety is the authors' proposed alternative
   explanation, not who avoids caffeine). Fix: "people with panic attacks".

Every figure stands (43,599 / 73,820 / 91,005; 277 of 208,424; 47, 66, 164; 4.2, 5.3, 20.6; 0.55 (0.38–0.78); 0.47 (0.27–0.81);
P trend < 0.001; 0.75 (0.63–0.90); 0.54 (0.30–0.94); 0.63 (0.39–1.04), P trend 0.005; 0.77 (0.63–0.93); 1.9 to 2.8%). The authors'
cautions (no proof, residual confounding, mostly white health professionals, the Finnish J-shape second-hand, no advice to drink more)
are kept. How, rate and both cards stand.

## cl_opi_newborn_withdrawal_esc (w1255; Young 2023), 0.3.0 → 0.3.1

1. **card (methadone-buprenorphine and heroin pages): "Among babies whose results could be measured, … about six days less in
   hospital".** The qualifier belongs to the readiness measure (837 of 1,305 babies, Results > Primary outcome); the 7.8 against 14.0
   days is the length of stay, a secondary outcome (Results > Secondary and safety outcomes, 1st paragraph). Checker 1265 had removed
   it; it came back in the fix pass. Fix: "In a large US trial, babies cared for with the eat, sleep, console approach stayed in hospital
   about six days less on average than with usual care."
2. **plain and how[0]: "the family's care first" (minor).** Introduction, 3rd paragraph: non-drug interventions "as the first line of
   treatment and empowerment of families and caregivers". Fix: "puts calm surroundings, skin-to-skin contact and breastfeeding first and
   involves the family in care"; how[0] "with comfort first and the family involved in care".

Every figure stands (26 sites; 1,874 / 1,305 = 702 + 603; 837 (64%); 211 and 231; 8.2 against 14.9, 6.7 (4.7–8.8), 0.55 (0.46–0.65);
37% (262/702), 34% (206/603); 1,164 (89%), 6.4 (4.7–8.0); 7.8 against 14.0, 6.2 (4.6–7.7), 0.56; 52.0% against 19.5%, 32.5 points,
0.38 (0.30–0.47); 16.1% against 15.8%, 1.02 (0.71–1.47)). The limits (unmasked, stepped-wedge time trends, Covid-19, 3 months of
follow-up, 36 weeks or later) are kept. Short, but, rate and the other cards stand.

## cl_opi_world_morphine_gap (w1255; Clark 2022), 0.1.2 → 0.1.3

1. **plain: "they note the harm over-prescribing has done in the United States" (minor).** Introduction, 2nd paragraph: the authors cite
   other work, and their word is "over-consumption". Fix: "and, citing other work, they note the harm that over-consumption of opioids
   has done in the United States." (The statement already had it right.)

Every figure stands, checked against Tables 1 and 2 (176 to 187 countries; 86 / 846 / 753 / 800 / 701%; 28/176, 43/181, 42/186, 53/186,
57/187; 84% → 70%; 1.75 million and 56%; 13% → 19%; 19 / 6 / 20 / 294% and 104% in 2017 among 153 countries reporting both; 81% → 85%
of the world estimate with 16% of the population; 9,672 → 13,219 kg need and 20,795 → 255,012 kg estimates, about 12-fold and 37%,
editors' calculation). The formula's daily amount appears nowhere. Short, but, how, rate and both cards stand.

## cl_nic_quit_after_lung_cancer (w1256; Parsons 2010), 0.1.3 → 0.1.4

1. **plain: "These studies say no." (minor).** The authors: "no causal inferences can be made" (Strengths and limitations, 2nd
   paragraph) and "preliminary evidence" (Abstract, Conclusions). Fix: "These studies suggest not."
2. **plain: "about 70 in 100 people aged 65 who quit" with no cancer type (minor).** The 70 against 33 is early non-small cell lung
   cancer (Results > Contribution of cardiovascular and respiratory mortality, 1st paragraph); small cell gave 63 against 29. Fix: "aged
   65 with early non-small cell lung cancer".
3. **card 1 why: "A 2010 review of 10 studies found about two to three times the risk" (minor).** The death figures come from the
   studies that measured all-cause mortality (four non-small cell; small cell pooled separately), not all 10. Fix: "A 2010 review found
   about two to three times the risk in the studies that counted deaths, after other differences were allowed for."

Every figure stands (10 studies, 61 to 611 patients; 2.94 (1.15–7.54); 19% unadjusted, not significant; 1.86 (1.01–3.41); 2.29
(0.50–10.58); 1.86 (1.33–2.59), 1.18 (1.03–1.36); 4.31 (1.09–16.98); 1.26 (1.06–1.50); 33/70 and 29/63; 93/95; quality 5 to 9 of 11;
6% to 83%). The model is stated as a model throughout; competing interests kept. Short, but, how, rate and card 2 stand.

## cl_can_arrests_use (w1256; Mian 2022), 0.2.2 → 0.2.3

1. **plain and how[1]: the risk link "vanished when the two states that legalised in 2012 were left out" (minor).** Methods > Analytic
   strategy and Results, 3rd paragraph: only Colorado's and Washington's 2013 data were omitted (N = 590). Fix, plain: "when 2013, the
   year after Colorado and Washington legalised, was left out for those two states"; how[1]: "when the two states that legalised in 2012
   had their next year left out".

Every figure stands, checked against Tables 1 to 3 (49 states, 592 and 590 state-years; 2.17, 0.00 to 5.63; 11.42; 1.58; −0.25 (−0.52
to 0.05); −0.02 (−0.08 to 0.05); −0.85 (−1.6 to −0.09); 0.80 (−0.16 to 1.8) printed significant; −2.94 table, −2.79 text; −1.34; 0.25;
0.54; 0.85; −0.09; −0.01; 0.41; 0.70). The authors' "more discreet use" is kept as their suggestion. Short, but, rate and the card stand.

## cl_can_legal_youth_arrests (w1256; Gunadi 2022), 0.1.3 → 0.1.4

1. **plain "Black and White adults' arrests fell by similar percentages, with no detectable difference between them"; how[1] "the tests
   found no clear difference between them".** Read quickly, both say Black and White adults are arrested alike; the paper's point is
   that equal percentage falls left the disparity unchanged (Abstract; Conclusions), and the disparity itself was large: in the year
   before legalising, mean adult possession arrest rates per 1,000 were 5.49 (Black) against 1.35 (White) where there had been no
   decriminalisation, and 3.14 against 0.90 where there had (Table 1). A real harm the paper reports was left out. Fix: statement adds
   these figures (about 4 and 3.5 times, editors' calculation) and the authors' conclusion; plain "so the gap between them did not
   detectably narrow: in the year before legalising, Black adults' possession arrest rates were about 3.5 to 4 times White adults'";
   how[1] "so the gap did not clearly narrow; Black adults had been arrested at about 3.5 to 4 times White adults' rate". New anchor [9].

Every other figure stands (31 = 9 + 22 states; 4 and 5; 76.3% (69.9–81.2); 40.0% (19.8–55.1); −31.6%, P = .10, −0.85 to 0.078;
−17.3%, P = .08, −0.39 to 0.021; editors' −57% to +8% and −32% to +2% checked; P < .001 adults against youths; 77.9 / 74.6 and 35.0 /
41.1, P = .05 and .12). Short, but, how[0], how[2], rate and both cards stand (card 2's "much smaller share … false" is carried).

## New anchors (status ai-located, for the next check)

- cl_can_legal_youth_arrests [9]: gunadi_2022, Table 1, rows 'Among adults', 'Black' and 'White' (RCL states, year before
  legalization); Discussion, 3rd paragraph; Conclusions, 1st paragraph; locate "RCL might not provide additional benefits in terms of
  reducing racial disparities": the Black and White adult arrest rates before legalisation and the authors' conclusion on the disparity.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_caf_coffee_suicide_link | 3 (2 minor) | question about mood answered "they measured suicide, not mood" (beside the point, surprise not first) |
| cl_opi_newborn_withdrawal_esc | 2 (1 minor) | hospital-stay card limited to "babies whose results could be measured" (that was the readiness measure) |
| cl_opi_world_morphine_gap | 1 (minor) | US harm given as the authors' finding, and as "over-prescribing" |
| cl_nic_quit_after_lung_cancer | 3 (all minor) | "These studies say no" without the no-causal-inference hedge |
| cl_can_arrests_use | 1 (minor) | "the two states were left out": only their 2013 data were |
| cl_can_legal_youth_arrests | 1 | the Black-White arrest gap (about 3.5 to 4 times) left out; "no difference between them" could mislead |

11 problems in 6 answers (8 minor); 1 new anchor; 6 answers bumped; 3 cards changed (two newborn-stay cards, one lung-cancer card);
1 question and 1 short answer changed (coffee). No answer needs a change of direction or certainty; no amount or dose anywhere.

Checks: `scripts/editor/v65_anchorcheck.py` on v65_w1255.json and v65_w1256.json: new anchors 1, 0 to fix (locate exact); with `--all`
67 anchors, 0 to fix. Schema (`schema/claim.schema.json`): 0 errors. `python3 -I scripts/validate.py`: 0 hard failures.
