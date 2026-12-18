# h36 editor's full read, group B, 18 December 2026

I read in full, against each paper's PMC full text (`v65-scratch/h36/text/<reference>/pmc.txt`), three new answers (writer 1653:
cl_mph_brain_disease; writer 1654: cl_psi_parkinsons_pilot, cl_psi_lifespan_mice) and what this batch's patches added to two published answers
(cl_mdma_social_functioning in `data/claims/mdma.json`, Wunderli 2018, writer 1653; cl_gen_deaths_excited_delirium in `data/claims/general.json`,
Walsh 2023 and Fritz 2024, writer 1654). For each I checked the statement, population, exposure, plain, magnitude, grade notes and reasoning, the lines
(q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h36_B.py`, which writes nothing unless every
replacement matches exactly once.

- Eight new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". No checked anchor's extracted text, page or locator changed.
- No answer has more than one quotation; none quotes more than 15 words. No question, line or card names an amount, dose, timing or how-to-take; the
  Parkinson's trial's and the mouse study's amounts and schedules stay in the statement and exposure only, as the study's conditions.
- Medicines (methylphenidate, psilocybin therapy): findings only, no advice to start, stop or change one. Mice and cells are said to be mice and cells;
  the Parkinson's pilot is said to be small, open-label and without a comparison group. "Excited delirium": facts as the papers give them, person-first.
- After the fixes every question is at most 12 words and every short answer at most 30 (30, 30, 29, 30, 26); no card removed or replaced.
- A race: another reader's script rewrote `data/claims/general.json` between this script's read and write, dropping the excited-delirium fixes once;
  they were applied again (`--only cl_gen_deaths_excited_delirium`). The cl_mdma_social_functioning fixes in `data/claims/mdma.json` went to GitHub
  inside reader C's commit 04118670 (that reader committed the whole file); this commit carries the rest (`--root` builds the same files from HEAD).

## cl_mph_brain_disease (w1653; Park 2025), 0.2.0 → 0.2.1

1. **Harms the review's own table records left out, beside "blood pressure and weight did not differ significantly".** Table 1: Kurowski 2019 (children after
   brain injury) "mild weight loss (~1 kg), increased systolic BP (~3–6 points), and mild appetite changes"; Leijenaar 2020 and Rahman 2006 (single doses,
   other dementias) "increase SBP"; Dymowski 2017 "A trend of increased blood pressure"; McDonald 2017 and Plenger 1996 insomnia and headaches; Egger's
   test significant for systolic blood pressure (p = 0.005; anchor 10). Fix: added to the statement; plain "in single trials blood pressure rose"; how[2]
   the same (new anchor, Table 1 rows).
2. **"Children and adults (aged 10.7 to 78)" (statement, population).** The review's "ages ranged from 10.7 to 78 years" cites two trials whose Table 1
   rows give 10.7 ± 2.9 and 78 ± 8: group averages, so the children were younger than 10.7. Fix: "ages given as 10.7 to 78, which the review's table shows
   are the average ages of its youngest and oldest trial groups"; population "trial groups' average ages 10.7 to 78" (new anchor).
3. **Limits: "follow-up was at most 7.5 months".** The paper: "many of the studies ... had FU periods ≤ 7.5 months, but most had FU periods < 2 months"
   (Discussion ¶9); Table 1 lists a 9-month follow-up (Dymowski). Fix: "7.5 months or less in many trials and under 2 months in most".
4. **how[1]: the stroke movement gain "smaller than patients would be expected to notice".** The paper's threshold is the minimum clinically important
   difference (Discussion ¶5). Fix: "smaller than the smallest change thought to matter to patients".

Every figure stands against the Methods, Results, Tables 1 and 2 and the Discussion (4 November 2024; 33: 14, 5, 4, 7, 2, 1; 1,369: 444, 128, 149, 584, 38,
26; GCS 0.51; MMSE 0.22; attention 0.43 (0.03–0.84) I² 82.89/82.80, TBI 0.30 (0.06–0.54); executive 1.62; FMA 0.66 (0.13–1.18), MCID 12.4 and 3.5; UPDRS
−0.30; freezing 0.17; ADL 0.71 (0.37–1.06); QoL 0.17; apathy −0.60 (−0.95 to −0.26); depression −0.50 (−0.94 to −0.05), Egger 0.007; fatigue −0.21; pulse
0.28 (0.10–0.47); SBP 0.22, DBP 0.21, weight −0.22; 9 (27%) and 24 (73%); Herrmann 13; Rosenberg 29/31; Zeng 98/101). The q, short, but, how[0], how[3],
rate and both cards stand.

## cl_mdma_social_functioning (w1653 patch; Wunderli 2018 part only), 0.3.1 → 0.3.2

1. **Two limits the authors name left out.** "we cannot rule out that the superior cognitive empathy of MDMA users is in fact a consequence at least of light
   or moderate MDMA consumption", and the harm "is based only on the correlation between past drug use (hair analyses) across the last 3 to 6 months and
   current cognitive empathy" (Discussion ¶5). The statement gave only the authors' predisposition reading. Fix: both added (new anchor).
2. **Other drug use in the MDMA group left out.** "MDMA users reported a larger lifetime dose of cannabis"; 12 of the 38 had amphetamine and/or cocaine
   above the hair cut-offs (Results > Demographic Characteristics and Drug Use ¶2). Fix: added beside the matching (new anchor).
3. **Plain: "more often chose a fair split".** A share of people (53% against 25%). Fix: "more of them chose the only fair split".
4. **Three cards (lsd ×2, mescaline): "reported slightly more/less difficulty".** The survey gives adjusted odds of reporting difficulty, not its amount.
   Fix: "were slightly more/less likely to report difficulty".

Every figure stands against the Methods, Results, Tables 1 to 3 and the Discussion (53, 38, 56; 18 to 60; 25.8/25.9; 76.3%/53.5% p .03; 25.1 days; 3 days,
24 hours; d .62, .50, .39, .47, .51; 36.4/34.8, 25.3/23.8; P > .24, d .58; 63.2/67.9, d .41, .56; 53%/25% p .006; β −.324 (−.34 in the Abstract); P .35, .32;
d .66, .53, .57; 26). The q, short, but, how-points, rate and both mdma cards stand.

## cl_psi_parkinsons_pilot (w1654; Bradley 2025), 0.1.3 → 0.1.4

1. **Statement: "safety concerns had kept people with neurodegenerative disease out of earlier psilocybin trials" carried by no anchor.** Abstract: "as safety
   concerns have excluded people with neurodegenerative disease from previous trials". Fix: new anchor.
2. **Statement: "two of five computer thinking tasks improved at both time points and a third at one month only, as did a task of mental flexibility".**
   Reads as if reversal learning improved at one month only; it improved at both (Results > Safety ¶3; Table 3). Fix: "two of five computer thinking tasks
   and a task of mental flexibility improved at both time points, and a third computer task at one month only".
3. **Statement: care partners reported "fewer" neuropsychiatric symptoms.** The NPI-Q measures "the severity of neuropsychiatric symptoms" (Results ¶4).
   Fix: "less severe".
4. **Plain: "hope can explain some gains".** The authors: positive expectancy "is a well-documented source of placebo response" (Discussion ¶5); how[3]
   already says "may". Fix: "may".

Every figure stands against the Abstract, Methods, Results, Tables 1 to 3 and the Discussion (12; 7/5; 63.2 ± 8.2; 4.5 years; 12 (100%); 7 (58.3%); 40–75;
H&Y 1–3; MoCA < 18; 3 and 9; 10 (83) ×2; 8/3; 6/6; 4/3; 3/6; 1/2; 2/1; > 160 / > 100; 2 severe; g 0.87; Part I −13.5/−13.8 from 21.4; II −6.8/−7.5 from 15.8;
III −3.6/−4.6 from 37.9, g 0.3; MCID 2.64, 3.05, 3.25; IV −0.5 p .083; eSAPS 2.3, −1.3; MADRS −7.9, −7.4, −9.3 from 21.0; HAM-A −4.5, −3.2 p .073, −3.8
p .031 from 17.0; MCID 3–6 and 4; NPI-Q −5.1, −4.1, −5.2; 10 of 12). The q, short, but, how-points, rate and both cards stand.

## cl_psi_lifespan_mice (w1654; Kato 2025), 0.1.2 → 0.1.3

1. **Statement: the study's end not given.** "All mice were sacrificed once any group reached 50% mortality" (Methods > Animal studies ¶1; anchors 2 and 4).
   Fix: "(as its protocol required, once half of one group had died)".
2. **Statement: "nothing here is about ... taking psilocybin repeatedly".** The mice were given it monthly, ten times (Introduction ¶3). Fix: "nothing here is
   about mushrooms or about people taking psilocybin".
3. **Plain and card: mice "more often (still) alive".** A share of mice (24 of 30 against 14 of 28). Fix: "More of the old female mice ... were still alive";
   card "a larger share of old female mice given psilocybin were alive ten months later than of mice given salt water".
4. **Plain: "Mouse and dish findings often do not hold in people".** No anchor carries it. Fix: taken out; "No person was studied." stays.

Every figure stands against the Introduction, Fig. 2 legend and Methods (29%, 57%, 51%; 3–5 and 4 technical replicates; 19 months, 60–65 years; 10
treatments; 58: 30 and 28; 24 (80%) and 14 (50%), p = 0.014). The q, short, but, how-points, rate and the other card stand.

## cl_gen_deaths_excited_delirium (w1654 patch; Walsh 2023 and Fritz 2024 parts only), 0.5.3 → 0.5.4

1. **The other reading Walsh et al. name for the racial gap left out.** The 2021 task force report suggests differential assessment "because persons of color
   more frequently have dangerous encounters with law enforcement"; the authors: "It may be that Black men are labeled with ExD more often because they
   interact with law enforcement more frequently", or are suspected of danger through a biased conception (Health Equity ¶4). Fix: added (new anchor).
2. **Walsh's reasons for avoiding the term left out.** "little medical evidence that supports a distinct entity", "growing evidence that the label is
   associated with health inequities", "evidence that the term is associated with patient harm" (Four Actions 1 ¶1; anchor 28). Fix: added to the statement.
3. **A harm Fritz et al. cite left out.** "It has been used to justify inappropriate restraint based on race and ethnicity, gender, and mental illness"
   (Discussion ¶1). Fix: added, as cited by the authors (new anchor).
4. **Plain: "Severe agitation itself is real and risky" carried by no anchor of these sources.** Walsh: "the heightened risk of significant harm to the patient,
   the healthcare worker, or even both" (Introduction ¶1). Fix: statement and plain say so, attributed (new anchor).
5. **"Apart from US medical examiners" (plain, how[0], card).** The paper names one body: "Aside from the National Association of Medical Examiners, no other
   leading medical organizations have adopted ExD" (Lack of Clarity ¶1), as of its writing. Fix: "the US National Association of Medical Examiners ... by
   2023"; the card's "leading US medical body" (the paper names no country) is "leading medical body", and its why says emergency doctors reported this in 2023.
6. **Plain: "fewer Black than White adults had ever used powder cocaine or meth".** Shares of people (9.6% against 18.6%; 2.3% against 7.3%), and crack went
   slightly the other way (4.4% against 4.1%). Fix: "a smaller share ... (and a slightly larger share had used crack)".
7. **how[1] and two cards' why: "studies they cite found" the one city's 56% and 35%.** One study (Strote; Health Equity ¶2). Fix: "a study they cite found".
8. **cocaine and methamphetamine cards: "Black adults in the US are more likely than White adults to have ever used ..." (false).** One survey year's figures,
   cited second-hand, given as a general fact. Fix: "In a 2020 US survey, a larger share of Black than White adults had ever used ...".

Verification status back to metadata-verified until the three new anchors are checked. Every figure stands against Walsh (63%; 56% and 35%; 4.4/4.1, 2.3/7.3,
9.6/18.6; 2009, 2021, April 2022) and Fritz (August 2023, March 2024; 32 of 50 and DC, 62.7%; 21 (65.6%); 7; 43.8%; 12 of 13, 9 of 18, P = .02; 9 of 12, 5 of
20, P = .01; 19 states). The q, short, but, how[2], how[3], rate and the other three cards stand.

## New anchors (8)

| Answer | Reference | Locator | Locate words |
|---|---|---|---|
| cl_mph_brain_disease | park_2025 | Table 1, rows Kurowski, Dymowski, McDonald, Plenger, Leijenaar and Rahman | Methylphenidate included mild weight loss (~1 kg), increased systolic BP (~3–6 points) |
| cl_mph_brain_disease | park_2025 | RESULTS > Study identification and characteristics, 2nd paragraph; Table 1, rows Mahalick and Rosenberg | ages ranged from 10.7 [14] to 78 years [15] |
| cl_mdma_social_functioning | wunderli_2018 | Discussion, 5th paragraph | cannot rule out that the superior cognitive empathy of MDMA users is in fact |
| cl_mdma_social_functioning | wunderli_2018 | Results > Demographic Characteristics and Drug Use, 2nd paragraph | MDMA users reported a larger lifetime dose of cannabis |
| cl_psi_parkinsons_pilot | bradley_2025 | Abstract, 1st paragraph | as safety concerns have excluded people with neurodegenerative disease from previous trials |
| cl_gen_deaths_excited_delirium | walsh_2023 | Introduction > Excited Delirium Is a Health Equity Issue, 4th paragraph | It may be that Black men are labeled with ExD more often because they interact |
| cl_gen_deaths_excited_delirium | walsh_2023 | Introduction, 1st paragraph | given the heightened risk of significant harm to the patient, the healthcare worker |
| cl_gen_deaths_excited_delirium | fritz_2024 | Discussion, 1st paragraph | It has been used to justify inappropriate restraint based on race and ethnicity |

## Counts and checks

- Problems: 24 in five answers (methylphenidate 4, MDMA social 4, Parkinson's 4, lifespan 4, excited delirium 8); cards changed 7 (lsd 2, mescaline 1,
  psilocybin 1, general 1, cocaine 1, methamphetamine 1; the cocaine card's why counted with its statement), none replaced or removed.
- Most serious: the methylphenidate answer said blood pressure did not differ while the review's own table records systolic rises in single trials
  (children after brain injury among them) and a significant bias test for systolic blood pressure; the excited-delirium patch gave only the stereotype
  reading of the racial gap, leaving out the police-encounter reading the authors themselves name, and the restraint harm Fritz et al. cite; the mouse answer
  said nothing was about repeated psilocybin when the mice were given it ten times.
- `v65_anchorcheck.py` on both claim files with `--text /home/claude/v65-scratch/h36/text`: 3 anchors, 0 to fix; on the two patched answers: 5 anchors, 0 to fix.
  Schema (`schema/claim.schema.json`): 0 errors on all five answers. `validate.py`: 97 hard failures, all "points to unknown study card" for this batch's
  cards still in _incoming (sc_bala_2014, sc_cochran_2024, sc_fritz_2024, sc_jones_2022c, sc_rodda_2026, sc_schwensohn_2022, sc_tucci_2017, sc_walsh_2023,
  sc_wunderli_2018, sc_xu_2025), merged at publishing; none of another kind.
