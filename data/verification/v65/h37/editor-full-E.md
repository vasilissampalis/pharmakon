# h37 editor's full read, group E, 18 December 2026

I read, against each paper's PMC full text (`v65-scratch/h37/text/<reference>/pmc.txt`), the parts this batch's patches and fix passes added
to four published answers (Hsu and Kovacs 2021 in cl_can_medical_laws_opioid_prescriptions; Ross et al. 2020 in cl_can_cognition_frequent_use;
Bowman et al. 2023 in cl_amph_smart_drugs; Dobischok et al. 2023 in cl_opi_swiss_prescribed_heroin: their anchors and the sentences their
changelogs name) and the new answer cl_caf_headache_pills (writer 1710; Lipton et al. 2017). For each I checked the statement, plain,
magnitude, limits, grade notes, the lines (q, short, but, how, rate) in `w1709_simple.json` and `w1710_simple.json` and every myth-or-fact
card. The fixes were applied by `scripts/editor/apply_h37_E.py`, which writes nothing unless every replacement matches exactly once.

- 27 problems in 5 answers; six new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read E)". One checked
  anchor's extracted text changed, only to restore the paper's hedge (Hsu anchor 14: "appear to have listed themselves").
- Known points: Dobischok's 2.61 is worded as a ratio of charge rates and property crime as the largest group (118 of 259), not most, in the
  statement, plain, lines and cards (already so after the fix pass; kept). Hsu's "17 in 100" is the authors' rough reading of a log-log
  coefficient, so marked in the statement, magnitude, plain, short and a how-point.
- No question, line or card names an amount, dose, timing or how-to-take (Bowman's doses, Lipton's caffeine amounts and Ilieva's capsule appear
  only as study conditions in the statements). Medicines: findings only, no advice to start, stop or change one.
- At most one quotation per answer, none over 15 words. Questions at most 12 words; short answers 29, 28, 29, 29 and 29 words.
- Checks: `v65_anchorcheck.py` on cannabis.json, amphetamine.json, heroin.json and v65_w1710.json: my 6 new anchors found exactly (the one
  other flag, cl_can_sleep_midlife_actigraphy's xu_2025, belongs to another batch's text folder); schema 0 errors in all four files;
  `validate.py` 121 hard failures, all the known kind (patched answers pointing to this batch's study cards still in `_incoming`:
  sc_bowman_2023, sc_ross_2020, sc_hsu_2021, sc_dobischok_2023 and the other writers' cards, merged at publishing). cl_can_cognition_frequent_use
  goes back from ai-anchored to metadata-verified until its two new anchors are checked (the validator requires it).

## cl_can_medical_laws_opioid_prescriptions (Hsu and Kovacs 2021 part), 0.2.3 → 0.2.4

1. **Statement: "similar links across all 3142 US counties and with same-year counts".** No anchor carried the same-year analyses. The paper:
   supplemental analyses "replicate our main findings among all 3142 counties" (Methods > Data collection ¶1) and supplemental table 5 shows "a
   consistent pattern" with current-year counts (Results ¶5). Fix: worded so, new anchor.
2. **Statement and anchor 14: unlicensed stores "listed themselves".** The paper: they "appear to have listed themselves" (Discussion > Strengths
   and weaknesses ¶2). Fix: hedge restored in both.
3. **Statement: toxicology differences "affect" deaths by opioid type.** The paper: "These variations could affect reporting" (Strengths and
   weaknesses ¶4). Fix: "could affect".
4. **Short: "by the authors' reading about 17 in 100".** The approximation overstates the change the model implies (statement, magnitude). Fix:
   "the authors' rough reading".
5. **how[3]: "The authors write that cannabis for pain has not been well established".** Ungrammatical, and after a how-point on the Medicare study
   "the authors" is ambiguous. The paper: "the efficacy of cannabis for pain management has not been well established" (Meaning of the study ¶2).
   Fix: "The store study's authors write that how well cannabis works for pain has not been well established, ...".
6. **Four cards: "fewer opioid deaths" for lower death rates.** The outcome is log age-adjusted death rates per 100 000 aged 21 or older. Fix:
   "lower opioid death rates" in the cannabis card's why, the first fentanyl card's statement, the second fentanyl card's why and the recreational
   heroin card's why.

Every figure of the added part stands against the Abstract, Methods, Results, Tables 1 and 3 and Discussion (812 counties; 23 states, 8 + DC
recreational, 15 medical only; 449 of 812 in 2018; −0.17 (−0.23 to −0.11), 0.002; −0.21; −0.08 twice, 0.03; −0.15, 0.002; −0.11, 0.01; −0.14,
−0.21; −0.12, 0.002; P = 0.07; 0.30; 17%, 8.5%, 21%; three months; 21 and older; 2015–2018; no funding, no competing interests). The q, but,
how[0], how[1], how[2], rate and the other cards stand.

## cl_amph_smart_drugs (Bowman et al. 2023 part), 0.3.3 → 0.3.4

1. **Statement, opening: "though they worked longer".** Time rose on dextroamphetamine and methylphenidate (both P < 0.0001), not clearly on
   modafinil (P = 0.10; Results > Drugs increased time spent ¶1). Fix: "though on two of the three drugs they worked longer".
2. **Statement and grade note: "whether people could tell the pills apart was not asked"; "no blinding check".** The text does not say either way.
   Fix: "the text does not report whether people could tell the pills apart"; grade note "no blinding check reported".
3. **Short: no "in one trial", and "(each taken separately)" beside a pooled result.** The value result is one slope for the drugs together
   (Results > Drugs decreased value attained ¶1). Fix: "Not on a hard puzzle, in one trial: 40 healthy young adults reached answers worth less,
   on average across Ritalin, dextroamphetamine and modafinil, than on a dummy pill."
4. **how[1]: "the authors read people's first full answers as less systematic".** The finding is that the first full bag matched the best answer
   less (slope −0.176, P = 0.003); "less systematic" is the authors' reading ("they appear to reduce the quality of effort"; Results > Quality of
   effort decreases ¶1–2). Fix: finding and reading both given.
5. **Rate: "some pooled studies were not checked for flaws".** The review applied no risk-of-bias tool to any of them (grade note). Fix: "the review
   did not check its pooled studies for flaws".
6. **Methylphenidate card: "healthy volunteers spent longer ...".** Wider than the group measured, and does not stand alone. Fix: "In one trial,
   healthy young adults on methylphenidate (Ritalin) spent longer on a hard puzzle, but each move gained less."

Every figure of the added part stands (40; 18 to 35, mean 24.5; 17 men, 23 women; four sessions at least 7 days apart; 90 minutes; eight
instances, twice each, 4-minute limit; 50.3%; −0.16, P = 0.11; −0.003, P = 0.02; 18.8, 29.1, P < 0.0001; 9.1, P = 0.10; 7.2, 6.1, 1.9; all
P < 0.001; 1.5 Sahni-k points; −0.176, P = 0.003; −0.43, −0.55, −0.21; R@MAP Chair; one author's consultancies). The q, but, how[0], how[2],
how[3] and the other cards stand. The Ilieva parts were not in this read.

## cl_opi_swiss_prescribed_heroin (Dobischok et al. 2023 part), 0.4.1 → 0.4.2

1. **Statement and how[0]: "charged (police recommended a charge; not a conviction)".** In the paper "Recommended Charge" is a different category,
   charges the police recommended that the Crown dropped (27 records); "Charged" means charges recommended against the person by the criminal
   justice system and is kept apart from it (Data and Analysis ¶1; Table 2). Fix: statement "(the police records' category for charges
   recommended against a person, kept apart from charges the Crown dropped; a charge is not a conviction)" (new anchor); how[0] "(a formal charge,
   not a conviction)".
2. **Short: "charges ... were about 2.6 times as frequent before they got injectable heroin or hydromorphone".** The 2.61 compares untreated time in
   the year before the trial with time on injectable treatment (Table 3); untreated time after joining was 1.72, not clear. Fix: "charges came about
   2.6 times as often in untreated time before people joined a trial as during treatment with injectable heroin or hydromorphone."
3. **Heroin card's why: "at about 2.6 times the rate before treatment".** Same point. Fix: "in untreated time before the trial as during
   treatment".

Every figure of the added part stands against the Abstract, Methods, Results, Tables 1 to 3, Discussion and Funding (202, 102/100; 192; five died,
five lost; 15 years, about 5 methadone attempts; 44.5, 70.3%, 58 (30.2%), 144 (75%); 81 of 192 (42.2%); 259; 118, 76; 62, 39; 45, 29, 16; 33, 13;
49 (25.5%); 186, six excluded; 0.07, 0.19, 0.14, 0.09; 2.61 (1.64–4.14), 2.73; 1.72 (0.99–2.97), 2.08; 1.25 (0.64–2.47), 1.27). The q, but,
how[1], how[2], how[3], rate and the other cards stand.

## cl_can_cognition_frequent_use (Ross et al. 2020 part), 0.3.2 → 0.3.3

1. **Statement: the one within-pair link "held in identical and non-identical pairs and with other substance use included".** In non-identical
   pairs alone it fell short of the study's bar (p < .01) once other substances were included, at about the same size (β = −0.020, p = .018;
   Results > Within-Family Exposure Averaged across Zygosity ¶4; anchor 16). Fix: said so.
2. **Statement: the link's absence across the sample left out.** "However, this effect was not significant at the phenotypic or between-family
   levels" (Discussion ¶1). Fix: added (new anchor).
3. **Statement: how many twins had used cannabis.** Only 248 at the assessment at 17 and 466 at 23 had ever used it (Age of Initiation ¶1), which
   matters beside "856 twins" in the lines. Fix: added to the limits (new anchor).
4. **Short: "more use mostly did not go with lower scores than their own twin".** Within-pair links were not significant, which is not the same as
   none; the authors say they may have lacked power (Limitations ¶2). Fix: "those who used more mostly scored no clearly lower than their twin".
5. **But: "lower scores ..., which may have been there before use".** Fix: "a gap that may have been there before use" (the authors: lower Common EF
   predating cannabis initiation could explain it; Conclusion ¶1).

Every figure of the added part stands (856; 437/419; 428 families, 232 identical, 196 non-identical; 2003–2008, 2009–2013; 17.3, 22.8; 91.9%;
ages 4, 7, 12; six and five associations; 0.023 SD, p < .001; 0.528, p = .001; 1 of 70; 16 and 62; six months; NIH grants, no conflicts). The q,
how[0] to how[3], rate and both cannabis cards stand; the Scott, Broyd and Meier parts were not in this read.

## cl_caf_headache_pills (w1710; Lipton et al. 2017), 0.2.0 → 0.2.1

1. **Statement: "The Journal of Headache Pain".** Fix: "The Journal of Headache and Pain".
2. **Statement: "pooled %SPID 57.6 against 50.6" after "4 crossover studies".** Table 2 pools 2 trials. Fix: "pooled from 2 of them".
3. **Statement, plain and how[2]: side effects "usually mild".** The paper: "usually mild or moderate" (Tolerability ¶1). Fix: "mild or moderate".
4. **Statement, plain and how[2]: the authors' reading of which side effects came from caffeine left out.** "nervousness, nausea, and dizziness were
   most likely related to consumption of caffeine", abdominal pain "probably due to" NSAIDs (Discussion ¶1). Fix: added as the authors' reading
   (new anchor).
5. **Statement: the review's other side of the caffeine story left out.** It cites an uncontrolled, clinic-based study suggesting that stopping
   caffeine can improve acute migraine treatment (Discussion ¶2). Fix: added (new anchor).
6. **how[1]: caffeine alone beat a dummy pill "on one measure".** In Table 4 it was better than placebo on pain intensity at 2 hours (< 0.02) and on
   global assessment (0.0132), not on weighted SPID, function or time to half relief. Fix: "beat a dummy pill on some measures but not on how soon
   half the pain went, and did less than the painkillers".
7. **But: "using headache pills to excess, caffeine ones included, can raise the risk of more headaches".** The authors' sentence is about
   caffeine-containing painkillers and names medication overuse headache and chronic headache (Discussion ¶2). Fix: "caffeine headache pills used
   to excess can put people at risk of medication overuse headache and of headaches turning chronic".

Every figure stands against the Methods, Results, Tables 2 to 4, Estimate of benefit, Tolerability, Safety, Potential for overuse and Discussion
(1966 to November 2016; 597, 365, 52; 7 trials, 2/2/3; 1900; 57.6, 50.6, 42.7; 301; 1743, 84%, 13%, 3%; 65, 73, 79, 81, 107, 133 min, P = .02;
44.7, 40.2, 31.4, 24.6, P = 0.002; 1220, 21/7, 59/33, 0.2/1.6; 1555, 2.7/2.4/2.0; NNT 14; 6.5, 4.3, 4.1, 3.2%; ≥96%; RR 1.60; OR 0.87, 0.64–1.19).
The q, short, how[0], how[3], rate and the card stand. The relation "increases" at low certainty is kept: randomized trials, as in 24 other
published answers.

## New anchors

- hsu_2021, Methods > Data collection, 1st paragraph; Results, 5th paragraph: supplementary analyses replicate the main findings in all 3142
  counties and with same-year counts (supports).
- dobischok_2023, Materials and Methods > Data and Analysis, 1st paragraph; Table 2: what "charged" means, apart from charges the Crown dropped
  (qualifies).
- ross_2020, Discussion, 1st paragraph: the within-pair link was not significant across the sample or between families (qualifies).
- ross_2020, Method > Substance Use > Age of Initiation, 1st paragraph: 248 and 466 had ever used cannabis (qualifies).
- lipton_2017, Discussion, 1st paragraph: the authors' reading of which side effects came from caffeine (qualifies).
- lipton_2017, Discussion, 2nd paragraph: an uncontrolled clinic study suggesting stopping caffeine improves acute migraine treatment (qualifies).

## Counts

Problems: Hsu part 6, Bowman part 6, Dobischok part 3, Ross part 5, cl_caf_headache_pills 7; 27 in all. New anchors: 6. Changed fields: 5 statements,
1 plain, 1 grade note, 1 anchor's extracted text (hedge), 4 shorts, 2 buts, 5 how-points, 1 rate, 6 cards.
