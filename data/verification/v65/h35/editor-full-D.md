# h35 editor's full read, group D, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h35/text/<reference>/pmc.txt`): two from writer 1608 and three
from writer 1609, and the part of cl_psi_smoking that writer 1608's patch added this batch (Johnson 2026's anchors 12 to 23, the new statement
sentences, plain, lines and cards). For each I checked the statement, population, exposure, comparator, plain, magnitude, limits, grade notes and
reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h35_D.py`, which writes
nothing unless every replacement matches exactly once.

- 32 problems in 6 answers; four new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read D)". Two checked anchors of
  cl_ghb_taper_with_ghb were narrowed to the paper's words without the taper durations (as asked); no other checked anchor changed.
- No question, line or card names an amount, dose, timing, route or how-to-take. GHB: no taper duration, schedule, step, interval or amount remains in
  any field of cl_ghb_taper_with_ghb (searched for days, hours, mg, mL, grams, weeks); left as the paper's own: "30 days before admission" (the window
  for other drug use) and "a rise on day 3" (the withdrawal pattern), neither of which is a taper step.
- Medicines (psilocybin, esketamine, SSRIs, benzodiazepines, pharmaceutical GHB): findings only, no advice to start, stop or change one.
- At most one quotation per answer, none over 15 words. Every question is at most 12 words and every short answer at most 30 (30, 30, 28, 29, 28, 27).
- The Hieronymus erratum (JAMA Netw Open 2025;8(9):e2536707, PMID 40932724) was read in PubMed: "Error in Conflict of Interest Disclosures"; the grade reasoning stands.
- Checks: `v65_anchorcheck.py` on both claim files, 0 to fix (all 38 anchors of w1609 and the 4 new ones with `--all`/default); cl_psi_smoking's
  Johnson 2026 anchors pass (its 2014 and 2017 anchors cite PDF pages outside this batch's texts, as before); schema 0 errors in both files and in
  psilocybin.json; `validate.py` 35 hard failures, all the known ones (sc_andersano_2026, sc_dawudi_2024, sc_johnson_2026 cards in _incoming).

## cl_mdma_ultimatum_punish (w1608; Gabay 2018), 0.1.2 → 0.1.3

1. **Statement: "MDMA did not change a measure of reward sensitivity".** A non-significant result (no main effect of session, p = 0.588; Results > Reward sensitivity task ¶1). Fix: "showed no effect on a reaction-time measure of reward sensitivity".
2. **The psilocybin drop in rejections of computer offers given without the authors' prediction.** "We included a non-social control condition in both studies, and hypothesised that neither compound would alter behaviour in this condition" (Introduction ¶10). Psilocybin lowered rejections there too (OR 0.30), which sits badly with the 'social reward' reading the answer reports. Fix: new anchor; the statement, plain and how[2] say the researchers had predicted no change.
3. **Statement: the prosocial subscale's example item ("enjoying treating others fairly") carried by no anchor.** Discussion ¶5 lists the five items. Fix: new anchor.
4. **Risk-of-bias note: "Participants were deceived about whose offers they saw and how they would be paid".** Only the psilocybin study's pay is shown false ("in reality participants were paid a fixed sum", psilocybin Methods > The Ultimatum Game ¶3; anchor 7). Fix: "In the psilocybin study participants were misled about how they would be paid."
5. **mdma card "In a lab study, ..." (true).** Two small studies, 20 men in this one. Fix: "In a small lab study,".
6. **mdma card "In the lab study, ... even when deciding for someone else" (false).** "The" points to nothing on a card that stands alone. Fix: "In a small lab study,".

Every figure stands against the Results and Discussion (21/20, 24.8, 9.3 days; 23/20/19, 26.6, 36.0 days; OR 0.57 0.41–0.80 p 0.001; 0.68 0.45–1.01 p 0.057; 0.85 0.56–1.30 p 0.413;
48.2%/55.7%, d 0.82; p 0.588; p 0.138/0.337; p 0.03; beta −0.498, R2 0.248, p 0.035; OR 0.48 p 0.018; 0.30 p 0.009; abstract 0.42). The q, short, but, rate and the psilocybin card stand.

## cl_psi_control_groups (w1608; Hieronymus 2025), 0.1.1 → 0.1.2

1. **Statement and exposure: comparison "a very low dose of psilocybin".** The paper: "low-dose psilocybin" (Methods > Data Acquisition ¶1). Fixed (statement twice, exposure twice).
2. **Statement: "They conclude that psilocybin may not be as broadly effective ... and that its acute effects may be overestimated."** The second part is conditional in the paper: "If a methodologic factor common to psilocybin trials ... results in poorer control treatment outcomes, the acute antidepressant effects of psilocybin may be overestimated" (Discussion ¶10; anchor 9). Fix: both 'if' branches given.
3. **Plain and how[0]: esketamine "a nasal spray related to ketamine".** The paper gives no route. Fix: "a form of ketamine".
4. **Plain: "The authors suggest people can often tell they did not get psilocybin".** The paper: "blinding is more difficult to maintain with psilocybin administration" (Discussion ¶3). Fix: "it may be harder to hide who got psilocybin".
5. **Short: "across 17 trials, people on psilocybin improved ...".** Psilocybin was in 4 of the 17. Fix: "in a review of 17 trials".
6. **psilocybin card "In psilocybin depression trials, comparison groups improved less ..." (true).** Wider than the four trials reviewed. Fix: "In four psilocybin depression trials, comparison groups improved less than those in SSRI trials."
7. **psilocybin card "In trials, people given psilocybin improved far more ..." (false).** Judges all trials from one review. Fix: "In depression trials reviewed together,".
8. **ketamine card "Comparison groups in esketamine trials improved as little as ..." (false).** Same. Fix: "In a review of depression trials, comparison groups in esketamine trials ...".

Every figure stands against the Results, Tables 1 and 2 and the Discussion (17; 4/373, 2/573, 11/4014; 1.21, 1.43, 1.28; 0.50, 1.12, 1.00; 0.70, 0.30, 0.27; QM 10.7/10.4/1.21, P .005/.005/.55;
89/186, 181/349, 1245/2694; 35/187, 94/224, 433/1320; 23 and 14 points; 10/186, 20/187, 43/349, 18/224, 866/2694, 467/1320; 0.37, 0.64, 1.05). The but, rate, how[1–3] and the other ketamine card stand.

## cl_psi_smoking (writer 1608's patch; Johnson 2026), 0.5.2 → 0.5.3 (data/claims/psilocybin.json)

1. **Statement: "had tried to quit before".** Eligibility was "more than 1 previous unsuccessful quit attempt" (Methods > Eligibility Criteria ¶1; anchor 13). Fix: "had tried to quit more than once".
2. **Short: the comparison without the counselling both groups had.** Fix: "Maybe: in a small trial with counselling for all, 41 in 100 smokers ..." (30 words).
3. **psilocybin card "smokers given one psilocybin session more often stayed off cigarettes ..." (true).** How many, not how often. Fix: "more smokers given one psilocybin session stayed off cigarettes for 6 months than smokers given nicotine patches"; why adds "Both groups had the same counselling".
4. **nicotine card "The psilocybin trial compared it with the strongest quit-smoking medicines." (false).** Cannot stand alone. Fix: "A small trial of psilocybin for quitting smoking compared it ...".

Not changed, noted: the outcome definition says abstinence was confirmed by carbon monoxide and cotinine; the paper adds that people who reported other non-combustible nicotine
products were coded abstinent when the diary and carbon monoxide both showed no smoking (Methods > Outcome Measures ¶1). The answer speaks of staying off cigarettes, which this
fits. Every figure of the patch stands against the Abstract, Methods, Results, Tables 1 and 2 and the Limitations (82, 42/40, 152; 47.6, 49, 73, 52, 15.7, 6, 53/64.6%, 13.8%; 17/42 40.5%,
4/40 10.0%, OR 6.12 1.99–23.26; 22/42 52.4%, 10/40 25.0%, OR 3.30 1.32–8.70; 68; 0/1 serious; 35/11; 24 of 40 above 160/100; 22/4, 6/0, 0/7, 0/6, 12/9, 9/12; 29.6/16.8 h; 1.79/3.73; about 8% and 20%).
The plain, but, how-points and rate stand.

## cl_kra_strain_colours (w1609; Huisman 2023), 0.1.1 → 0.1.2

1. **Plain and how[0]: "red was more often used to relax or sleep".** It is the rank given to the reason by people who use red (mean position 3.83 of 13; Results 3.3 ¶3), not how often. Fix: "people who use red ranked relaxing or sleeping higher among their reasons".
2. **Plain, short and the kratom card: "the four main compounds".** The paper calls paynantheine and speciogynine "minor alkaloids" (Introduction ¶3). Fix: "the four compounds it measured, or total alkaloids" (plain, card why), "four compounds it measured" (short), "the compounds measured" (card statement).
3. **Limits: the authors' own background that strains can differ chemically left out.** "Findings from analytical chemistry suggest that different strains of kratom can vary in their alkaloid content" (Introduction ¶5). Fix: new anchor; added to the statement's limits (second-hand).

Every figure stands against the Results (644; 22 July to 12 September 2022; 86.40%, 85.98%; 184/288/131; 3.83/5.15/6.06; 5.30/5.72/6.97; 39 items, 6 significant, p 0.0364;
69.42/60.98/49.79; 66.5/64.46/52.93; 62.61/52.94/48.79; 39.39/41.74/26.45; 41.14/26.45/18.43; p 0.362, 0.917, 0.803, 0.762, 0.500). Tables 5 and 6 are not in the text; nothing rests on them
beyond what the Results state. The q, but, rate, how[1–3] and the other card stand.

## cl_ghb_taper_with_ghb (w1609; Beurmanjer 2020), 0.1.1 → 0.1.2

1. **Anchor 4 (Subjective withdrawal): "over the first 7 days; results did not differ when all 11 days of GHB tapering were included".** Taper durations in an anchor (not allowed in any field). Fix: narrowed to "compared over the usual length of benzodiazepine tapering; results did not differ when the whole of GHB tapering was included" (Results > Subjective Withdrawal Symptoms ¶1).
2. **Anchor 8: its `locate` was "Tapering with BZDs took on average 7 days and tapering with GHB took 11 days."** Fix: locate "GHB detoxification thus seems more gradual" (Discussion ¶4, exact).
3. **Statement and anchor 8: GHB "started straight away".** The paper: GHB was "initiated ... after the last ingestion of street GHB, and then continued ... in a fixed schedule" (Discussion ¶3). Fix: "given on a fixed schedule from the start" (statement); anchor 8 narrowed to "started after the last ingestion of street GHB and continued on a fixed schedule" (no interval).
4. **Statement: "benzodiazepines (diazepam, a sedative medicine)"; comparator "mainly diazepam".** No anchor carried the regimen, and lorazepam was used with serious liver disease (Methods > Detoxification with Benzodiazepines ¶1). Fix: new anchor (no amounts); "diazepam, or lorazepam when serious liver disease was present, given according to blood pressure and heart rate".
5. **Statement "Craving ... did not differ"; ghb-gbl card why "Craving did not differ".** "No differences in craving scores were found" (Results > Craving ¶1). Fix: "no difference was found".
6. **The authors' hypothesis on light and heavy use left out of the statement.** "In patients with relatively low levels of GHB use, BZD tapering might be sufficient" (Discussion ¶8; anchor 11). Fix: added as a question for future research.
7. **Risk-of-bias note: "outcome raters knew the treatment".** Not reported. Fix: "no blinding of the people rating withdrawal is described".

Every figure stands against the Abstract, Methods, Results, Table 1 and the Discussion (42/42 of 229; six centres; October 2015 to May 2018, March 2011 to December 2012; 29 69.0%, 31 73.8%;
30.5/28.7; 15.90 SD 13.83, 36.50 SD 21.08, F 42.336; 3.72 SD 2.56, 8.05 SD 4.68, F 39.2; 12 29% / 2 5%, χ2 8.5714 p 0.003; 9 21% / 1 2%, p 0.007; two to intensive care). The latent suicidal
thoughts stay as the paper reports them, a harm, plainly and with no method. Table 2's daily amounts appear nowhere. The q, short, but, how-points, rate, plain and the other three cards stand.

## cl_opi_sis_house_prices (w1609; Schaefer & Panagiotoglou 2024), 0.1.1 → 0.1.2

1. **Lines: pages heroin and general.** The paper names no drug. Fix: pages ["general"]; the empty heroin card list stays empty; two cards stay on general. The answer stays in heroin.json with the site's other supervised-site answers (substance unchanged).
2. **Short: "prices ... dipped about 10%".** A model estimate. Fix: "In Montreal, by the authors' models, prices of homes sold within 200 metres dipped about 10% ..." (27 words).
3. **Statement: why only the first two sites went with a dip left out.** "The first two SCS which includes the largest SCS located in the densest neighbourhoods" (Discussion ¶2; anchor 7). Fix: added beside the authors' 'potentially incurred a price shock'.
4. **general card "the third supervised consumption site, opened in November 2017, was followed by no clear dip" (true).** Weak: a date, not the surprise. Fix: replaced by "In a Montreal study, home prices near new supervised consumption sites kept falling month after month once the sites opened." (false; why: the models' 10% dip within 200 metres, then a faster monthly rise; one city, no comparison neighbourhoods), carried by the statement and anchors 4, 5 and 8.

Every figure stands against the Abstract, Results, Tables 1 and 2 and the Sensitivity analysis (505; 4, 0.8%; 87; $275,819; −10.5% −19.1 to −1.1; 1.1% 0.7–1.6; 2.4% −10.4 to 17.0; 0.9% 0.4–1.5;
−9.6% −15.0 to −3.8; 0.9% 0.6–1.2; 4.9%; 0.9% 0.5–1.3; −0.3%, −0.9%; 500 m −3.2% −8.1 to 2.0, 6.2%, 0.9%, 0.7%; −7.0% −11.0 to −2.8; 1000 m 1.6% −0.9 to 4.1, −2.3% −4.7 to 0.1, 0.2–0.3%;
237, 46.9%; 5–7%; nine months). The q, but, how-points, rate, plain and the 1,000-metre card stand.

## New anchors

- cl_mdma_ultimatum_punish: gabay_2018, Introduction, 10th paragraph ("hypothesised that neither compound would alter behaviour in this condition").
- cl_mdma_ultimatum_punish: gabay_2018, Discussion, 5th paragraph ("This subscale has the following items").
- cl_kra_strain_colours: huisman_2023, 1. Introduction, 5th paragraph ("analytical chemistry suggest that different strains of kratom can vary in their alkaloid content").
- cl_ghb_taper_with_ghb: beurmanjer_2020, Methods > Detoxification Treatment > Detoxification with Benzodiazepines, 1st paragraph ("Diazepam (or lorazepam when serious liver disease was present) was titrated based on vital parameters").

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_mdma_ultimatum_punish | 6 | 2 |
| cl_psi_control_groups | 8 | 0 |
| cl_psi_smoking (patch) | 4 | 0 |
| cl_kra_strain_colours | 3 | 1 |
| cl_ghb_taper_with_ghb | 7 | 1 |
| cl_opi_sis_house_prices | 4 | 0 |
| **Total** | **32** | **4** |

Most often: a card judging all trials from one review or pointing to "the" study (7); a hedge dropped or a non-significant result stated as no change (4); words or facts the paper does not give (nasal spray, "very low", "straight away", "main" compounds, raters who knew).
