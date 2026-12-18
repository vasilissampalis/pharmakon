# h30 editor's full read, group B, 18 December 2026

I read six answers in full (writers 1353 and 1354) against each paper's PMC full text (`v65-scratch/h30/text/<reference>/pmc.txt`). For each I checked the
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h30_B.py`, which writes nothing unless every replacement matches exactly once. No checked anchor's locator or extracted text was changed.
No quotation is over 15 words, and no answer has more than one. No amount, dose or how-to-take appears in any question, line or card (the rat study's and
Study 329's amounts stay out of the statements too). No line or card names a suicide method. No line gives advice on any medicine. Every short answer is at most 30 words,
and every question at most 12.

## cl_opi_setting_drug_choice (w1353; De Luca 2019), 0.1.3 → 0.1.4

1. **Plain: "This difference by place was statistically significant (P = 0.02)" (minor).** The sentence follows the counts of rats with each preference. The paper's P = 0.02
   is the main effect of setting on the cocaine preference ratio, the share of cocaine infusions (Results > Drug choice, 1st paragraph). The individual
   classification has no such test. Fix: "Rats away from home also chose cocaine for a larger share of their choices than rats at home, a statistically significant
   difference (P = 0.02)."
2. **Rate: "a setting effect only just significant" (minor).** P = 0.02 is not "only just" significant; it was the growth over sessions that only approached
   significance (P = 0.056). Fix: "a place effect that was modest in statistical terms" (the grade note's imprecision reason).

Every figure stands: 72 / 56 rats, 11 + 5 excluded; 26 / 30; 12 / 14 / 14 / 16; 12 sessions, 3 days, seven sessions; F 12.074, p 0.014 and 0.02 in training; F 5.718,
P 0.02, η² 0.099; P 0.056; P 0.18; P 0.825; r² 0.002 to 0.12, P 0.20 to 0.87; 80.4%, 60.0 / 16.7%, 57.7 / 23.1%. The human studies are marked second-hand. Short, but,
how and all four cards stand.

## cl_gen_police_drug_experts (w1353; Kane 2013), 0.1.3 → 0.1.4

1. **Statement: "police officials asked for the research behind the evaluation named no other".** The paper says the TAP medical expert "did not name specific validating
   research" (Results and discussion > Study selection, 1st paragraph). They named none, not just no others. Fix: "named none".
2. **Plain, how[0] and a card (general page): Compton's drivers "already arrested for drugs" / "arrested for suspected drug use".** They were arrested "for driving impaired
   by what non-DRE officers recognized to be drugs" (Accuracies, 3rd paragraph). This was a driving arrest, not one for drug use or possession. Fix: "arrested for
   suspected drugged driving" in all three. The plain's "famous" 94% becomes "headline" (the paper's "highlighted").
3. **how[3] and a card (cocaine page): "officers identified 91 in 100 drivers who had PCP, but only 19 in 100 who had cocaine".** These sensitivities come from Compton's
   sample of drivers already arrested and tested only when officers said "drugs". Endnote b calls such figures upper bounds. A card about "most drivers who had cocaine" in general
   would be wider than the group measured. Fix: "In one study of drivers already arrested, ..." and "Among drivers already arrested and tested, ...". The false verdict
   stands.
4. **Plain: "... not that officers are always wrong, and it did not judge newer studies"; grade (indirectness): "the later peer-reviewed studies it mentions".** The paper
   says only "Peer reviewed studies of LEDA-like testing have also been reported" (Background > Law enforcement drug assessment, 3rd paragraph). It does not say they are newer
   or later. The sentence was also garbled. Fix: "...; that does not mean officers are always wrong, and the review did not judge other peer-reviewed studies of
   similar testing". The grade note is changed to match.

Every figure stands: 173, 94% / 94%, coin toss 86.5 / 81; 83.5% (404 of 484), 43%; 434 / 682, 64%, up to 80% (an upper bound); 26 exceptions; 91 / 19%; 53% (52% in Appendix 1);
19%; about a quarter of cannabis findings; Table 1's answers. The author's competing interest and the single reviewer are kept. Short, but, rate and the other three
cards stand.

## cl_gen_paroxetine_teens (w1353; Le Noury 2015), 0.1.3 → 0.1.4

1. **Statement: "neither ... improved depression more than placebo" (minor).** The paper says "not statistically or clinically significantly different from placebo"
   (Abstract, Results). Paroxetine's fall was 10.7 against 9.1. Fix: "improved depression significantly more than placebo".
2. **Plain: "it was widely cited".** The paper says the article "has been influential in the literature supporting the use of antidepressants in adolescents"
   (Introduction, 2nd paragraph). It gives no citation count. Fix: "it was influential".
3. **Plain: "other ways of coding them would give somewhat different numbers" (minor).** The paper says "This would result in different figures" (Results > Harms > Coding
   and representation, 5th paragraph). "Somewhat" softens it. Fix: "different numbers".
4. **Plain: "teenagers with serious suicidal plans or past attempts were left out"; statement: "an overdose attempt in the past".** Box 1 excludes "Suicidal ideation with a
   definite plan, suicide attempt during current depressive episode, or history of suicide attempt by drug overdose". So not all past attempts were excluded. Fix in the plain:
   "a definite suicide plan, a suicide attempt during their current depression, or certain earlier attempts" (no method in a reader-facing line). Fix in the statement:
   "a past suicide attempt by overdose" (the exclusion criterion as the paper gives it).
5. **Rate: "two reanalysts had been paid in court cases against the maker".** The competing interests note says DH "has been and is an expert witness for plaintiffs". It
   gives no payment for him. JJ "has been paid by" a law firm for document analysis in a class action. Fix: "two reanalysts have worked for people taking legal action
   against the maker".

Every figure stands, checked against Tables 2, 6, 8 and 10: 275, 12 centres (10 US, 2 Canada), 1994–1997; HAM-D −10.7 / −9.0 / −9.1, P 0.20; 66.7 / 58.5 / 55.2%, P 0.27;
4-point threshold; 1.6 (editors'); 11 / 4 / 2 of 93 / 95 / 87, 5 / 3 / 1 in the article; serious adverse events 11 / 5 / 2; cardiac withdrawals 1 / 15 / 2; taper psychiatric
events 15 of 19, 2 of 32, 1 of 9; 34% (93/275), at least 1000 pages missing. "Harms counted, not tested" and the dependence reading as the authors' are kept. Short, but,
how and both cards stand.

## cl_opi_women_pain_relief (w1354; Guzikevits 2024), 0.1.1 → 0.1.2

1. **Short: the question asks about "the same pain", and the short answered with the unadjusted overall figure (38 against 47 in 100).** Women's recorded pain scores
   were slightly lower, and complaints differed. The paper gives the gap at each pain level (Results > Study 1., 2nd paragraph). Fix: "Not in these hospitals. In Israeli
   emergency department records, women reporting severe pain left with a painkiller prescription less often than men: 50 against 59 in 100." (27 words). The plain keeps the overall
   figures, and the but keeps the adjusted gap.
2. **how[0]: "The gap showed at mild, moderate and severe pain" (minor).** This is true only in Israel. In the US the mild-pain gap was not significant (Results > Study 2.,
   P = 0.441). Fix: "In Israel, the gap showed ...".

Every figure stands: 17,576 / 4,275; 54% female, 749 physicians; 38 / 47%, 20 / 27, 33 / 41, 50 / 59, 35 / 46%; opioid 19 / 25% (14 / 19, 29 / 34, 9 / 12 n.s.); non-opioid
18 / 21% (19 / 24 at severe pain, others n.s.); 6.64 / 6.81; b −0.092, −0.035, −0.034, interaction P 0.737; editors' about 9 and about 3 in 100; 37 / 41%; 4.87 / 4.42 h,
about 27 minutes (abstract 30); US 26 / 31%, 20 / 28, 30 / 35, 16 / 19 (P 0.441), scores 6.91 / 6.81 (P 0.206); vignette 109, 96% nurses, 72.00 / 80.37, P 0.051. "A gap, not its cause",
the authors' reading as an argument, and the other explanations they list are all kept. But, rate and all four cards stand.

## cl_nic_smoking_mental_illness_direction (w1354; Wootton 2020), 0.1.1 → 0.1.2

1. **Statement and plain: "The authors conclude the link is due at least in part to smoking itself".** The abstract says "These findings suggest that the association ... is
   due, at least in part, to a causal effect of smoking" (Abstract, Conclusions). The hedge had been dropped. Fix: "The authors write that the findings suggest ..." (statement) and "The
   authors say the findings suggest ..." (plain). New anchor [13].
2. **Statement, plain and how[0]: "the link the other way was weaker" / "It ran the other way more weakly".** The forward estimates are odds ratios for the conditions. The reverse
   estimates are betas on smoking measures. The paper does not compare their sizes. It grades the evidence: "strong evidence" for smoking as a risk factor, "some evidence"
   for depression on smoking, "evidence was mixed for schizophrenia" (Abstract, Results). Fix: "the evidence for a link the other way was weaker" (statement), "The evidence
   the other way round was weaker" (plain), "Evidence for the other direction was weaker" (how[0]). New anchor [14].

Every figure stands, checked against Tables 1 and 2: 462,690, 126 variants; 1,232,091, 378 variants; 36,989 / 113,075; 130,664 / 330,470; OR 2.27 (1.67–3.08), 1.99 (1.71–2.32),
1.53 (1.35–1.74), 1.54 (1.44–1.64); weighted mode 1.71 (0.69–4.23), MR Egger 1.09 (0.62–1.92); β 0.091, 0.083, 0.022, 0.010; earlier depression study N 18,759; about 5% took part.
The withdrawal-relief idea is marked untested. Short, but, rate and both cards stand. The card "a clearer link from schizophrenia to smoking" (false) is about evidence and is carried.

## cl_opi_heroin_starting_age (w1354; Caulkins & Giri 2026), 0.1.2 → 0.1.3

1. **Plain: "the average age at first use stayed under 25 until 2010" (minor).** The paper says "mostly below 25 years until 2010" (Results, 4th paragraph). Fix: "stayed mostly
   under 25".
2. **Plain and but: "the surveys miss many of the people whose use became most serious"; "which under-count heroin use".** The paper says such people "may be particularly
   under-represented", and that the levels "are likely to be underestimates, and by a considerable margin" (Discussion, 1st paragraph). Fix, plain: "heroin use is likely
   under-reported by a wide margin, and people whose use became most serious may be especially under-counted". Fix, but: "which likely under-count heroin use and may
   especially miss people whose use became most serious".

Every figure stands: 38 surveys, 1979–2023, 1,708,720; nearly 0 / 10% (2012) / about 40% (2020–2021); mostly under 25 until 2010, around 38 by 2020; 15–24; peak 1972, about
half, 1978–1994, +75%, +85% (2006–2009), per capita 55% / 65%; about a third / half / 80%. "Fit", not cause, the authors' "never more than suggestive", and "exploratory"
are kept. Short, rate and all four cards stand.

## New anchors (status ai-located, for the next check)

- cl_nic_smoking_mental_illness_direction [13]: wootton_2020, Abstract, Conclusions. Locate words: "These findings suggest that the association between smoking,
  schizophrenia and depression is due". The authors' hedged conclusion: the association is due, at least in part, to a causal effect of smoking.
- cl_nic_smoking_mental_illness_direction [14]: wootton_2020, Abstract, Results. Locate words: "We found some evidence that genetic liability to depression increases
  smoking". The abstract grades the evidence: strong for smoking as a risk factor for both conditions; some for depression on smoking; mixed for schizophrenia, very weak
  for its effect on starting to smoke.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_opi_setting_drug_choice | 2 (2 minor) | P = 0.02 placed after the counts of rats, which it does not test |
| cl_gen_police_drug_experts | 4 | PCP and cocaine "identified" figures given for all drivers, when they come from drivers already arrested |
| cl_gen_paroxetine_teens | 5 (2 minor) | the rate line says two reanalysts were paid in court cases, when the paper says only one was paid |
| cl_opi_women_pain_relief | 2 (1 minor) | the short answers "the same pain" with the unadjusted overall figure |
| cl_nic_smoking_mental_illness_direction | 2 | the authors' "suggest" made "conclude"; effect sizes on different scales called weaker |
| cl_opi_heroin_starting_age | 2 (1 minor) | the authors' "may be particularly under-represented" made "miss many" |

That is 17 problems in 6 answers (6 minor). The most serious overall are the dropped hedge in Wootton's conclusion and the short answer in Guzikevits, which answered beside the question.
There are 2 new anchors. No checked anchor was changed, and all 6 answers were bumped. 2 cards were changed (cl_gen_police_drug_experts: general and cocaine pages) and 1 short answer
(cl_opi_women_pain_relief). No answer needs a change of direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py` on v65_w1353.json and v65_w1354.json with `--text /home/claude/v65-scratch/h30/text` found 2 new anchors, 0 to fix (quote exact).
With `--all` it checked 85 anchors, 0 to fix. Schema (`schema/claim.schema.json`): 0 errors on all six. `python3 -I scripts/validate.py`: 0 hard failures.
