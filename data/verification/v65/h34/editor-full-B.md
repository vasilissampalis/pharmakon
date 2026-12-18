# h34 editor's full read, group B, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h34/text/<reference>/pmc.txt`): three from writer 1553 and three
from writer 1554. For each I checked the statement, population, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how,
rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h34_B.py`, which writes nothing unless every replacement matches
exactly once.

- Five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation now (only Brunson: "about half as likely"); Molla's three quoted item names and the plain's "love drug" are gone.
- No drug amount, dose, timing or how-to-take appears in any question, line or card (checked by search for mg, mL and kg). Hendricks names no amount anywhere; Pechey's glass sizes and measures stay in the statement only, as study conditions.
- Medicines (benzodiazepines, psilocybin): findings only, no advice to start, stop or change one.
- After the fixes, every question is at most 12 words and every short answer at most 30. Every answer keeps two or more cards; one weak card (Molla, oxytocin) was replaced by a new fact the statement carries.

## cl_aya_church_alcohol_tobacco (w1553; Barbosa 2018), 0.1.2 → 0.1.3

1. **Statement lead: members "had alcohol and tobacco use disorders several times less often", and "more of them had ever drunk or smoked".** A share of members, not how often (Table 4); and at 18 to 24 fewer members had ever drunk (72.2 against 78.6, Table 3). Fix: "Alcohol and tobacco use disorders were several times less common among members ... although more members aged 25 and over had ever drunk or smoked".
2. **dmt-ayahuasca card: "had drink problems far less often".** Same. Fix: "far fewer members of an ayahuasca church had a drink problem than people nationally".
3. **Plain: "Members over 25".** The bands are 25 to 34 and 35 and over (Table 3). Fix: "aged 25 and over".
4. **The church's part in recruiting was in the grade note but carried by no anchor and absent from the limits.** "The UDV's Scientific Committee ... and Medical Scientific Department ... then contacted local UDV temples to explain the study goals and gather a list of volunteers" (Methods > Recruitment procedures ¶1). Fix: new anchor; added to the statement's limits.
5. **how[2]: "About 1 in 10 members ... had drunk any alcohol in the past year".** 149 of 1,575 is 9 in 100, as the statement says (editors' calculation, anchor 6). Fix: "About 9 in 100".

Every figure stands against Table 1 to 6 and the Results (1,947; 35 temples, 10 states; 7,939; 39.85; 9.44 years, 34.99 ceremonies; 372 and 1,393; 72.2/78.6 p 0.029, 86.6/79.5,
87.7/75.0, 34.9/39.5 p 0.126, 52.8/40.8, 61.3/52.6; 4.9/19.2, 2.3/14.7, 1.0/10.4, 3.4, 0,5, 0.2; 2.4/9.4, 2.5/9.4, 0.9/12.2, 1.6, 1.1, 0.4; 0.946, 0.904-0.991; 0.950, 0.908-0.995;
0.169, 0.062-0.464; 0.258, 0.100-0.667; 23 and 21; 149/1,575 and 45/1,581). The short answer, but, rate and the other four cards stand.

## cl_alc_wine_glass_size (w1553; Pechey 2016, Zupan 2017), 0.2.2 → 0.2.3

1. **Statement: "each of the larger and smaller used for two fortnights, in a fixed order, not at random".** Re-check 1571 cut the order of periods and the counts per glass from the design anchor (14); no anchor carries them, and the paper never says "not at random". Fix: "in repeated periods with the standard 300 mL glass and periods in which a larger 370 mL or a smaller 250 mL glass of the same design replaced it".
2. **Statement: "higher risk of bias than a randomized experiment".** The paper: "than an experimental design" (Strengths and limitations ¶2; anchor 5). Fixed.
3. **Plain "the glasses were not switched at random", rate "in a set order rather than at random", grade note "in a fixed order, not at random", reasoning "non-randomized".** Not carried (as 1). Fix: the authors' own limit, in plain words ("swapping glasses this way is less reliable than a true experiment"; rate "glasses swapped every two weeks rather than in a true experiment"; note "A reversal design the authors rate at higher risk of bias than an experimental design"; reasoning "a field study with a reversal design").
4. **Statement and population: glasses "used or sold".** Zupan: "available or sold in England" (The wine glasses studied ¶1; anchor 8). Fixed.
5. **Statement: "two authors shared with the bar study".** True of the bylines, but carried by no anchor. Fix: "by authors who call the bar study their own earlier study" ("we found", Wine sales ¶1; anchor 12).
6. **Plain: "most of the growth since the 1990s".** The paper says the rise was "gradual until the 1990s, when it became more marked" (Wine glass capacity since 1700 ¶1); no share of the growth is given. Fix: "growing fastest since the 1990s".
7. **alcohol card "In that bar-restaurant study, smaller wine glasses clearly cut the wine sold." (false).** "That" points to nothing on a card that stands alone. Fix: "In a study in one English bar-restaurant, ...".

Every figure stands against Pechey's Methods, Results and Tables 1 and 2 (mid-March to early July 2015; 125/175 mL, 750, 500/1000; 300, 370, 250; 78%; 93% and 63%; 9.4%, 1.9 to 17.5;
14.4%, 3.3 to 26.7; 8.2%, −2.5 to 20.1; −0.021, −0.108 to 0.066, p 0.632; 16,681, 16,624, 18,993) and Zupan's text (411; 43, 24, 65, 180, 99; 66 SD 21.69, 417 SD 170, 449 SD 161;
sevenfold; one of two further bars). The short answer, but, how-points and the other card stand.

## cl_opi_ambulance_race_pain (w1553; Brunson 2023), 0.1.2 → 0.1.3

1. **Plain: American Indian and Alaska Native patients "got these medicines less often, and were the least likely to have their pain recorded".** Odds, not how often (AOR 0.53 and 0.74; Results ¶2 and ¶3). Fix: "had about half the odds of getting these medicines, and the lowest odds of having their pain recorded at all".
2. **A limit the authors name left out (it was dropped in the fix pass as not carried).** "This may bias our results toward the null" (Discussion ¶1): limiting to injuries, where disparities seem less apparent. Fix: new anchor; added to the statement.
3. **The authors' caveat on the American Indian and Alaska Native results left out.** "... but also statistical bias in that they comprise a small percentage of the US population and may be clustered in areas that have low rates of recording race" (Discussion ¶4). Fix: new anchor; added to the statement and to the general card's why.
4. **Statement: "a registered analysis plan" carried by no anchor.** Methods ¶1: "The prespecified statistical analysis plan was registered at Open Science Foundation." Fix: new anchor.
5. **prescription-opioids card "In that study, Black patients missed out on opioids mainly because ..." (false).** "That" points to nothing; "opioids" for "an opioid or ketamine". Fix: "In US ambulance records, Black patients in severe pain missed out on an opioid or ketamine mainly because paramedics did not record their pain."
6. **general card "That US ambulance study shows why the gap in pain medicine happened." (false).** Fix: "A big study of US ambulance records shows why Black patients got less pain medicine."
7. **ketamine card "In US ambulances, most injured people ..." and general card "... recorded by US paramedics".** Wider than the records counted (advanced life support 911 transports for injuries, from agencies that recorded a pain score and gave these medicines at least once; Analytic Cohort ¶1–2). Fix: "In US ambulance records," and "In US ambulance records of injuries, ... the least likely to have their pain recorded."

Every figure stands against the Results and Tables 1 and 2 (4,781,396; 2019 to 2021; 14 to 99; 68.5%; 1,304,783, 39.8%; 36.8%, 63.2%; 0.53, 0.52-0.54; 0.53, 0.50-0.56; 0.74, 0.71-0.76;
0.79; 0.96, 0.95-0.97; 7% to 20%; 15.6%; 4.1% to 48.7%). Odds stay odds, among patients in severe pain, person-first. The short answer, but, how-points, rate and the other two cards stand.

## cl_mdma_meth_connection (w1554; Molla 2023), 0.2.2 → 0.2.3

1. **Statement: three quotations ('small talk', 'how close did you feel to your partner', 'high'); plain: "a 'love drug'", words the paper does not use.** At most one quotation per answer. Fix: none quoted ("small-talk conversation", "how close they felt to their partner", "feeling high"); the plain says what the paper says methamphetamine is known for: "a treatment for ADHD and obesity, and for its abuse liability" (Discussion ¶10; anchor 19), now also in the statement beside "surprising".
2. **Statement: the methamphetamine study had "almost none with past MDMA use".** The paper: "few of the participants in Study 2 reported prior MDMA use" (Discussion ¶9; Table 1: median 0, range 0 to 3). Fix: "few".
3. **Plain: "ecstasy's rise in feeling close was smaller and not clear".** "Smaller" compares two studies the authors say cannot be compared directly (Discussion ¶9); the rises were 1.5 and 1.6 points. Fix: "was not clear".
4. **Short: "methamphetamine also made healthy young adults like a stranger more and feel closer".** "Also" reads as if MDMA clearly raised closeness (p = 0.08, Table 2). Fix: "methamphetamine, like ecstasy, made healthy young adults like a stranger more after small talk, and it made them feel closer, in two small studies." (29 words.)
5. **how[3]: "more talking".** The paper: "the quantity or the quality of verbal interaction" (Discussion ¶4). Fix: "more or better talk".
6. **methamphetamine card "In that lab study, a link between oxytocin and feeling closer was found after methamphetamine." (false).** Weak (a secondary, preliminary correlation) and "that" points to nothing. Fix: replaced by "In a small lab study, methamphetamine made healthy young adults feel closer to a stranger after small talk than a dummy pill did." (true; why: 5.1 to 6.7 out of 9, expected only from ecstasy, called surprising, 19 people in one lab), carried by the statement and anchors 6 and 19.
7. **mdma card "In a lab study, ...".** Two studies in separate people. Fix: "In two small lab studies,".

Every figure stands against Tables 1 to 4 and the Results (18, 17, 16; 19; 1 to 40; 6.2/8.1, 6.2/7.6, 4.2/6.0, 4.9/6.4 p 0.08, 3.0/4.0 p 0.05; 6.7/8.1, 6.2/7.9, 5.1/6.3, 5.1/6.7, 3.9/4.9;
4.6/6.2; 4.8/6.6; 12 of 17, 1 of 17, 18 of 19, 9 of 19; p 0.03 and 0.8; 75% and 74%). The but and rate stand.

## cl_benzo_who_prescribes (w1554; Agarwal & Landon 2019), 0.1.2 → 0.1.3

1. **Statement, plain, how[0] and how[1]: the share "did not change" at psychiatrists (29.6% to 30.2%, P = .90) and for insomnia (26.9% to 25.6%, P = .72).** Non-significant results with wide intervals (insomnia 15.3% to 39.6% in 2015; Abstract, Results ¶1–2). Fix: "showed no clear change" (insomnia "with a wide interval").
2. **A harm the paper reports left out of the statement.** "Benzodiazepines are also involved in many presentations to the emergency department as well as falls and fractures, motor vehicle crashes, and cognitive impairment" (Introduction ¶1; anchor 8, cited). Fix: added beside the overdose deaths, second-hand.
3. **Plain: no harm but the mix.** Fix: "they also cite a rise in deaths from benzodiazepine overdose".
4. **Lines: three how_src entries for four how-points.** Fixed (four).

Every figure stands against the Abstract, Results and Tables 1 and 2 (386 457; 919 and 1672; 27.6 and 62.6 million; 3.8%, 3.2-4.4, 7.4%, 6.4-8.6; OR 2.09, 1.67-2.62; 52.3%, 50.0-54.6;
51.4% and 47.7%; 22.0%, 16.6%, 9.1%; 3.6/7.5, 1.0/4.3, 3.3/6.0; 26.6/33.5, 3.6/8.5, 1.8/4.4; 23.7 of 62.6; 0.9% to 1.1%, 4.2% to 6.4%; 0.5% to 2.0%; 26.4%; 0.6 to 4.4; 53.5%;
5% to 15%). The q, short, but, rate and all four cards stand.

## cl_psi_cocaine (w1554; Hendricks 2026), 0.2.2 → 0.2.3

1. **Plain: "No serious treatment-related side effects happened, though more people on psilocybin had high blood pressure, distress or crying during the session."** Harms not given plainly: 13 of 20 against 2 of 20 (Results > Outcomes ¶4); "happened" where only potentially serious or drug-related events were systematically documented (Table 3 note); the later passive suicidal thoughts absent. Fix: "No serious treatment-related side effects were recorded, but 13 of 20 people given psilocybin had a side effect, against 2 of 20 on the comparison pill, most often high blood pressure, distress or crying, mostly during the session; one had passive suicidal thoughts more than a month later, after going back to cocaine, which the team did not count as related to the drug."
2. **A limit of the design left out.** "No power calculations were conducted before study initiation. ... No multiplicity adjustments were applied" (Methods > Statistical Analysis ¶1). Fix: new anchor; added to the statement's further limits.
3. **psilocybin card "The trial of psilocybin for cocaine use showed that psilocybin works without therapy." (false).** Fix: "A small trial of psilocybin for cocaine use showed ...".
4. **cocaine card "6 of 20 on psilocybin, against 0 of 20 on a comparison pill, reported no cocaine use ..." (true).** No study named on a card that stands alone. Fix: "In a small trial, 6 of 20 people given psilocybin with therapy, against 0 of 20 given a comparison pill, reported ...".
5. **cocaine card "In the trial of psilocybin for cocaine use, the researchers recorded serious ..." (false).** Fix: "In a small trial of psilocybin for cocaine use, researchers recorded ...".

Every figure stands against the Results, Tables 1 to 3 and the Discussion (May 2015 to August 2023; 40, 20 per group; 33 men, median 50, 33 Black, 7 White, 26 at $20 000 or less; 4 lost;
β 0.94 p .89; 28.95, 18.22 to 39.67; 26.31, 35.88, 28.36; 2 of 20 and 3 of 20; 6 of 20 and 0 of 20, OR 18.37, 1.92-2468.17, NNT 3.33; 55.0% and 21.05%, HR 0.28, 0.13-0.60; 13 and 2;
6, 5, 5, 3, 1; 18 of 20, 9 of 19, 39 of 40; 64.25 and 41.42, 15 of 20). No amount appears anywhere in the answer. The q, short, but, how-points, rate and the other card stand.

## New anchors (5)

| Answer | Reference | Locator | Locate words |
|---|---|---|---|
| cl_aya_church_alcohol_tobacco | barbosa_2018 | Methods > Recruitment procedures, 1st paragraph | contacted local UDV temples to explain the study goals and gather a list of volunteers |
| cl_opi_ambulance_race_pain | brunson_2023 | Methods, 1st paragraph | The prespecified statistical analysis plan was registered at Open Science Foundation. |
| cl_opi_ambulance_race_pain | brunson_2023 | Discussion, 1st paragraph | This may bias our results toward the null |
| cl_opi_ambulance_race_pain | brunson_2023 | Discussion, 4th paragraph | but also statistical bias in that they comprise a small percentage of the US population |
| cl_psi_cocaine | hendricks_2026 | Methods > Statistical Analysis, 1st paragraph | No power calculations were conducted before study initiation. |

## Counts and checks

- Problems: 35 in six answers (Barbosa 5, Pechey/Zupan 7, Brunson 7, Molla 7, Agarwal 4, Hendricks 5); cards changed 10, one replaced, none removed.
- Most serious: the wine statement, plain, rate and grade note named a fixed, non-random order that no anchor carries (and the paper never states); the ambulance plain gave odds as how often for American Indian and Alaska Native patients and left out two limits the authors name; the psilocybin plain did not give the harms plainly; the benzodiazepine statement left out the harms the paper cites.
- `v65_anchorcheck.py` on both files: 0 to fix (the new anchors' locate words found exactly). Schema (`schema/claim.schema.json`): 0 errors on all six answers.
  `validate.py`: 15 hard failures, all the known one (cl_ghb_alcohol_medicine points to sc_guiraud_2022, a card in _incoming merged at publishing).
