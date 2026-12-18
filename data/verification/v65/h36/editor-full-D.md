# h36 editor's full read, group D, 18 December 2026

I read four new answers in full against each paper's PMC full text (`v65-scratch/h36/text/<reference>/pmc.txt`): three from writer 1657 and one
from writer 1658, and the parts writer 1658's patches added this batch to cl_kra_product_contamination (Schwensohn 2022, Rodda 2026; anchors 14 to
31, the new statement sentences, plain, lines and cards) and cl_gen_compulsory_treatment (Cochran 2024; anchors 13 to 22, the new statement
sentences, plain, lines and cards). For each I checked the statement, population, exposure, comparator, plain, magnitude, limits, grade notes and
reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h36_D.py`, which writes
nothing unless every replacement matches exactly once.

- 26 problems in 6 answers; five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read D)". No checked anchor changed.
- No question, line or card names an amount, dose, timing, route or how-to-take. End-of-life opioids: the cut-off and the median amount stay only in the
  statement as the study's conditions; the authors' recommendation to continue opioids for pain is not reported (advice). The bee answer's how-point no
  longer speaks of "very low amounts". The Rodda death: the number of tablets taken and the blood levels appear nowhere.
- Medicines (methadone, buprenorphine, naltrexone, morphine): findings only, no advice to start, stop or change one.
- At most one quotation per answer, none over 15 words. Every question is at most 12 words and every short answer at most 30 (27, 27, 28, 29, 29, 29).
- The prescription-opioids page keeps two cards for cl_opi_end_of_life_survival: the one rejected at the re-check (clinic visits) is replaced by a card
  on the authors' own caution about the morphine-only finding, carried by the statement and how[2].
- Checks: `v65_anchorcheck.py --all` on both claim files, 64 anchors, 0 to fix; the patched parts of kratom.json and general.json (30 anchors of
  Schwensohn, Rodda and Cochran, with `--all`), 0 to fix. Schema (`schema/claim.schema.json`, Draft 2020-12): 0 errors on the four new answers and
  the two patched ones. `validate.py`: 94 hard failures, all the known ones (patched answers pointing to this batch's study cards still in _incoming:
  sc_bala_2014, sc_cochran_2024, sc_fritz_2024, sc_jones_2022c, sc_rodda_2026, sc_schwensohn_2022, sc_tucci_2017, sc_walsh_2023, sc_wunderli_2018, sc_xu_2025).

## cl_opi_rehab_medication_access (w1657; Carroll 2024), 0.1.1 → 0.1.2

1. **Statement, plain: the faith-based finding without the authors' own caution.** "OAT was widely unavailable among non-faith-based providers in our sample as well", two of the 16 providers allowing OAT are faith-based, and the barrier is "not faith-orientation, per se, but a specific kind of faith-based programming" (Discussion ¶2). Fix: new anchor; added to the statement and plain, and to the heroin card's why.
2. **Statement limits, plain, but: "early 2023".** Calls ran "between February and May 2023" (Methods > Data collection ¶1). Fix: "February to May 2023" (statement), "between February and May 2023" (plain), "in 2023" (but).
3. **Statement: two quotations ('secret shopper' and 'will kill you').** Fix: "a so-called secret shopper study", unquoted.
4. **Short: "Often not." with no place before the figures.** One state only. Fix: "Often not in North Carolina: ... and staff at half spoke against them." (27 words).
5. **how[3]: "say rehab has not been shown to do better".** Better than what is not said; the paper: "no evidence that residential treatment produces better outcomes for persons with OUD" (Discussion ¶4). Fix: "say there is no evidence that residential rehab gives better results for opioid addiction".
6. **heroin card "faith-based services allowed methadone or buprenorphine less often than others" (true).** A share of services, not how often. Fix: "a smaller share of faith-based services than of others allowed ..."; why adds "most services that were not faith-based barred them too".

Every figure stands against the Abstract, Methods, Results and Discussion (321, 192, 12, 117, 28, 89, 5, 94; 10, 10, 2, 72, 6, 66; 7 10.6%, 9 13.6%, 1, 49 74.2%; 11 16.7%, 5 and 6;
33 50.0%; 8 12.1%, 15, 8 12.1%, 35 53%; 33 50.0%, 11 16.7%, 2; 28 42.4%, 20 30.3%; 41.9/8.6 p 0.002, 36.1/10.0 p 0.020, 6.1/42.4 p 0.001, 5.3/50.0 p < 0.001, 5.0/32.6 p 0.026;
75% 15 / 39.1% 18; cluster 21, 100%, 0%, 100%, 95%, 76%; nearly 60%). The q, rate and the other three cards stand.

## cl_scb_school_vapes (w1657; Cozier 2025), 0.1.2 → 0.1.3

1. **Question and short answered beside the point.** The q asked what makes pupils collapse; the study tested seized vapes and linked no collapse to any (Discussion > Limitations ¶1; the but says so). Fix: q "Is it weed in the vapes teachers take off pupils at school?"; short "Rarely: of 512 vapes and liquids seized at 27 English schools, 1 in 100 held THC, weed's main drug, and 17 in 100 synthetic cannabinoids ('spice'-type drugs)." (27 words).
2. **Statement: synthetic cannabinoids "found far more often than THC".** Counts of samples (89 and 6 of 512). Fix: "found in far more of the samples than THC".
3. **Statement: the portable detector's accuracy "in samples of known content".** It was tuned on the R1 and R2 samples and its accuracy measured on the same samples ("Using sample sets from R1 and R2 for calibration ... This gave an accuracy of 95% for R1 and R2 samples", Methods > Portable sampling method ¶2; anchor 3). Fix: "on the laboratory-tested samples it was tuned with".
4. **Limits: the paper's correlation statistics left unquestioned.** The paper calls r = 0.30 (P = 0.015) and r = 0.27 (P = 0.007) "weak/no correlation" (Results > Correlation of school demographics ¶1), so its P values are hard to read. (Editor's own check, not in any field: r = 0.65 in 11 schools gives P near 0.03, not 0.003.) Fix: new anchor; added to the limits and the imprecision note.
5. **Plain: "a laboratory tested them".** The third region was tested at a police station with the portable device (Methods > Sample acquisition ¶2). Fix: "in a laboratory for two of the three regions and with a portable detector for the third".
6. **cannabis card "THC from cannabis turned up more often than synthetic cannabinoids" (false).** How many, not how often. Fix: "Of the vapes seized at 27 English schools, more held THC from cannabis than synthetic cannabinoids."

Every figure stands against the Abstract, Methods, Tables 1 and 3 and the Results (27; 13, 9, 5; September 2023 to June 2024; 48/42/2/3, 94%, 95%, 95%; 156/272/84/512, 119/251/84/454; 35 22.4%, 40 14.7%
(text 14.8%), 14 16.7%, 89 17.4%; 6 1.2%; 21 of 27 77.8%; six synthetic cannabinoids, THC, heroin; 81 of 89 91.0%, 81/170 47.6%, 8/343 2.3%; r 0.65 P 0.003, 11 schools 4/5/2; 50, 16 32%, 2 4%; 30-fold).
The text's 85 samples for R3 against Table 3's 84 is the paper's own slip; the answer uses Table 3. The but, how-points, rate and the other three cards stand.

## cl_opi_end_of_life_survival (w1657; Sathornviriyapong 2016), 0.1.2 → 0.1.3

1. **Statement: the morphine-only finding with only one of the authors' two readings.** Besides confounding by need, the authors write it "is consistent with the results from previous studies that showed the effects of morphine on cancer progression/recurrence and survival", explored in "preclinical models" and "poorly understood", and call for a "well-designed study" (Discussion ¶2). A harm the paper raises, left out. Fix: new anchor; added to the statement.
2. **Statement: "the authors explain these by people in better condition living long enough".** Their explanation covers the clinic and home visits and the admissions only; chemotherapy and radiotherapy they call "consistent with previous reports" (Discussion ¶4; anchor 6). Fix: the explanation named for the visits and admissions.
3. **Plain: "could leave pain poorly relieved".** The paper: "insufficient symptom palliation" (Discussion ¶1; anchor 9). Fix: "symptoms".
4. **Only one prescription-opioids card left (the re-check rejected the clinic-visit card).** Fix: added "In a Bangkok study, the authors concluded that more morphine shortens the lives of people with advanced cancer." (false; why: in an extra analysis of 118 people on morphine alone, the 5 given more all died, but the authors say they may have been sicker and call it too early to conclude), carried by the statement and how[2].

Not changed, noted: the abstract and conclusion say different doses "are not associated with shortened survival"; the answer keeps the wider reading the
data allow (no significant difference, interval to 69% higher risk, unadjusted, floor effect), which the authors' own limits support. Every figure stands
against the Abstract, Methods, Results, Tables 3 to 5 and the Limitations (406, 89, 317; 63, 19–95; 48.9%; 11%; 6.43 IQR 0.53–27.36; 13 4.1%, 72 22.7%, 49 15.5%; 33 days, 1–995; 228 71.9%;
HR 1.14 0.77–1.69 p 0.52; 47/31 days; 170 69.7%, 58 79.5%; 0.27, 0.11; 0.32 0.24–0.43; 0.75 0.57–0.99; 0.32 0.22–0.46; 0.53 0.36–0.78; 2.03 1.54–2.67; 118; 4.08/4.09 1.89–8.78; 4.13 1.83–9.31;
82 72.57%, 5 100). The q, short, but, how-points, rate and the first card stand.

## cl_coc_honey_bees (w1658; Søvik 2014), 0.2.2 → 0.2.3

1. **Statement: "Harnessed bees given cocaine more often extended their proboscis".** It is the share of bees responding (Figure 3 legend: "Proportion of bees responding"; Results > sucrose responsiveness ¶1). Fix: "More of the harnessed bees given cocaine extended their proboscis".
2. **Short and plain: bees "preferred the place where they got it" / "chose that place more often".** All bees had more rewarded visits to that tunnel and "we expected all bees to develop a weak preference for the green tunnel"; the test measured whether cocaine changed "the magnitude of the preference" (Methods > foraging preferences ¶5). Fix: short "... more than dummy-treated bees" (29 words); plain "preferred that place more strongly than bees given a dummy treatment".
3. **cocaine card "honey bees given cocaine came to prefer the place where they received it" (true).** Same. Fix: "... given cocaine at a feeder came to prefer that place more strongly than bees given a dummy treatment."
4. **how[3]: "the reward-like effects here showed only at very low amounts".** An amount in a line. Fix: the clause taken out (it stays in the statement and plain as the authors' reasoning, with no number).

Every figure stands against the Methods, Results and Discussion (60 bees, five trials; U 2185, p 0.0038, r −0.25; t70 5.0710 p 0.00003 d 0.9905; t70 −0.2087 p 0.8353 d 0.0399; χ2 6.0268 p 0.0141 d 0.6331
(legend 6.1013, 0.0135); χ2 14.089 df 4 p 0.0070; F4,40 5.4 p 0.0015; EV50 2.1–3.5 against 5.3). The q, but, how[0–2], rate and the shock card stand.

## cl_kra_product_contamination (writer 1658's patch; Schwensohn 2022, Rodda 2026), 0.2.2 → 0.2.3 (data/claims/kratom.json)

1. **Statement: "infection with one of six outbreak strains of Salmonella".** Six serotypes, each with its outbreak strain(s) by PFGE pattern ("outbreak strains of Salmonella serotypes I 4,[5],12:b:-, Heidelberg, Javiana, Okatie, Thompson or Weltevreden", Methods > Outbreak detection ¶3). Fix: "an outbreak strain of one of six types of Salmonella".
2. **Statement, plain, how[1]: the report's safety fact left out.** "Because these compounds act on μ-opioid receptors, naloxone is expected to reverse overdose" (Preliminary Conclusions and Actions ¶3). Fix: new anchor; added to the statement, plain and how[1] ("The report says naloxone is expected to reverse an overdose of it.").
3. **Short: "7 of 8 shop products tested near Chicago held metals".** The Chicago answer says "measurable metals". Fix: "held measurable metals" (29 words).
4. **kratom card "Tablets sold under the name of a different herb cannot hold an opioid made from kratom." (false).** A belief nobody holds, worded as an impossibility. Fix: "In San Francisco in 2026, tablets sold as cat's claw, a different herb, held a lab-made opioid derived from kratom that was not on the label." (true; why: a man died after taking them, his death certified as toxic effects of kratom alkaloids; the seller marketed them as lab tested; one case).

Every figure of the patch stands against the Schwensohn Abstract, Methods, Results and Discussion (199, 41; 83/59/28/17/6/6; <1–75, median 38; 92/191 48%; 54, no deaths; January 1 / 11, 2017 to May 8, 2018;
8/11 73%; 113, 85 75%; 76/103 74%; 46, 14, 1; 52%; 14 February 2018; 21 serotypes, 85 PFGE patterns; 33/66 50%; 13 recalls, 67 products, 26 distributors; 2 April 2018) and the Rodda report (37; 22 September 2026;
about 1,000 drugs; four compounds not detected; four deaths in Utah; 15 to 50 times in mice; 26 August 2026). The tablet count and blood levels appear nowhere. The q, but, how[0], how[2–3], rate and the
Salmonella card stand.

## cl_gen_compulsory_treatment (writer 1658's patch; Cochran 2024), 0.3.3 → 0.3.4 (data/claims/general.json)

1. **Statement and how[3]: the 2010–2019 rise "was similar" / "at a similar pace".** A non-significant difference (p = 0.39; Table 3: difference −0.11, 95% CI −1.66 to 1.44). Fix: "did not differ significantly" (statement), "did not differ clearly between the groups" (how[3]).
2. **Statement: the authors' own view of mandated treatment left out.** "Recent literature has uncovered mandated treatment for SUD can be effective, but more research is needed", with "patient autonomy and consideration for capacity" still "valid concerns" (Discussion ¶2). Fix: new anchor; added as the authors' second-hand reading.

Every figure of the patch stands against the Abstract, Introduction, Methods, Results and Tables 1 to 3 (34 states and DC; 2010–21; Arizona, Pennsylvania, Wyoming; p 0.35; 1.21/1.32 p 0.39; 3.31/5.35 p 0.032;
1.61/2.23 p 0.053; p 0.019, p 3.0 × 10−8; n 16 and 35). Table 4 lists Wisconsin twice; nothing rests on it. The q, short, but, how[0–2], rate, plain and both cards stand.

## New anchors

- cl_opi_rehab_medication_access: carroll_2024, Discussion, 2nd paragraph ("OAT was widely unavailable among non-faith-based providers in our sample as well").
- cl_scb_school_vapes: cozier_2025, Results > Correlation of school demographics with SC positive e‐cigarettes, 1st paragraph ("However, there is weak/no correlation with persistent absence").
- cl_opi_end_of_life_survival: sathornviriyapong_2016, Discussion, 2nd paragraph ("consistent with the results from previous studies that showed the effects of morphine").
- cl_kra_product_contamination: rodda_2026, Preliminary Conclusions and Actions, 3rd paragraph ("naloxone is expected to reverse overdose").
- cl_gen_compulsory_treatment: cochran_2024, Discussion, 2nd paragraph ("recent literature has uncovered mandated treatment for SUD can be effective").

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_opi_rehab_medication_access | 6 | 1 |
| cl_scb_school_vapes | 6 | 1 |
| cl_opi_end_of_life_survival | 4 | 1 |
| cl_coc_honey_bees | 4 | 0 |
| cl_kra_product_contamination (patch) | 4 | 1 |
| cl_gen_compulsory_treatment (patch) | 2 | 1 |
| **Total** | **26** | **5** |

Most often: "how often" for "how many" or a share (rehab card, vapes statement and card, bees statement); a harm or a caution the paper gives left out
(morphine and cancer progression, naloxone, the faith-based caveat, the authors' view of mandated treatment); a non-significant difference worded as "similar".
