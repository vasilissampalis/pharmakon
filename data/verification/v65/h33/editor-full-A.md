# h33 editor's full read, group A, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h33/text/<reference>/pmc.txt`): three from writer 1501 and three
from writer 1502. For each I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and
every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h33_A.py`, which writes nothing unless every replacement matches exactly once.

- Seven new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words; the one answer with two quotations (Gorgus) now has none.
- No drug amount, dose, timing or how-to-take appears in any question, line or card (one short answer lost the study length, "for three months").
- No answer gives medical advice (the medicines answer reports findings only; the children's answer has no amount and no advice about a child). No answer writes emergency steps.
- After the fixes, every question is at most 12 words and every short answer at most 30. One card removed (ayahuasca, below).

## cl_xc_brain_growth_people (w1501; Calder 2025, Johansen 2026), 0.2.2 → 0.2.3

1. **Plain: BDNF "did not go up".** The pooled effect was not significant (SMD 0.024, p = 0.64); a non-significant result is not "did not". Fix: "showed no clear rise".
2. **Plain: changes may come "only in people with depression".** Calder: "relatively specific to treatment responders who had been depressed" (Limitations ¶1); the statement and but already say so. Fix: "only in people whose depression lifts".
3. **Short: BDNF called "a marker of brain growth".** The paper's whole point is that blood BDNF may not be a valid marker (Discussion ¶5; Reliability ¶2). Fix: "Not clearly in people: in 29 studies (826 people), BDNF, a blood marker taken as a sign of brain growth, did not clearly rise after ketamine, LSD, psilocybin and others." (30 words.)
4. **how[0]: "studies with a placebo" reported smaller changes.** Table 2: placebo alone against baseline only −0.006 (−0.27 to 0.25), not significant; only placebo with a baseline measurement was smaller (−0.31, p = 0.031). Fix: "Studies that compared with both a placebo and levels before the drug, ...".
5. **Statement: the setting difference (frontal p = 0.03) given without its bar.** Johansen: "We did not pre-specify thresholds for exploratory analyses" (Discussion ¶8; anchor 18). Fix: "no threshold for these exploratory tests was set in advance" added to the authors' caveats.
6. **But and a psilocybin card: "Animal studies do find" / "Mouse studies do find new connections".** No line of this answer carries mice; the paper names preclinical research (Introduction ¶1). Fix: "Animal studies report new connections" / "Animal studies report them". New anchor for the first sentence's animal findings (Calder, Introduction ¶1).
7. **Rate: "Many studies agree the blood marker does not rise".** Fix: "Many studies together show no clear rise in the blood marker".
8. **Ayahuasca card "Human studies show that ayahuasca makes the brain grow new connections" (false).** It judged all human research on ayahuasca from two studies that were never analysed alone, and one of them reported a BDNF increase (Table 1, de Almeida: "Increase"). Fix: card removed; the page keeps its true card on the pooled result.

Every figure stands against Calder's Results ¶1–3, Tables 1 and 2, and Johansen's Results and Table 1 (29 studies, 104 effect sizes, 826; 17, 7, 3, 2, 2, 1 each;
14 and 16; 25 within 48 h; 0.024, p = 0.64, −0.08 to 0.13; I² 22.64%; Egger 0.15; 0.03, 0.048, 0.01, 0.007; 0.0005, p = 0.038; −0.31, 0.77, 0.26; 100 to 1000-fold;
12 of 15; 0.3 mL/cm³, 2.3%, p = 0.29; 3.0%, p = 0.33; −0.01 and 0.01; 24% and 2% conditional power; βMR −28 and −33; 3.0, 0.4 to 5.5, p = 0.03; 1.9, p = 0.09; 1.1, −0.5 to 2.7;
9 of 12 in the room group). The other cards stand.

## cl_alc_covid_methanol_iran (w1501; Aghababaeian 2020), 0.1.2 → 0.1.3

1. **Statement: on the black market "methanol is added because it is cheap".** The paper cites the World Health Organization for a general statement: "Usually methanol is intentionally added to illicitly and informally produced alcoholic drinks since it is cheap" (Brief report ¶5); it is not a finding about Iran. Fix: "citing the World Health Organization, the authors note that methanol is usually added on purpose to illicitly made drinks because it is cheap and widely available". New anchor.
2. **Plain: "in Iran the belief turned deadly", with the authors' hedge left out.** The paper: the investigation's findings "might show reasons other than the rumours" (¶9, point k; anchor 4). Fix: the last sentence adds "an official investigation might yet find causes other than the rumour".
3. **Alcohol card: "11 times more ... deaths in March and April 2020 than a year before".** The 2020 count runs 7 March to 8 April (¶5); 728 against 66 is 11 times as many. Fix: "about 11 times as many methanol-poisoning deaths from 7 March to 8 April 2020 as in March and April 2019".

Every figure stands (31 provinces, 26 with deaths; more than 3,000, 1,066, 73, 728; 471 with 422 and 49; 257 with 205 and 52; 14 to 78; 192; 66, 11-fold; 64,586
and 3,993; 12.6% and 2.7%). The short answer, but, how-points, rate and the other card stand.

## cl_nic_heated_tobacco_biomarkers (w1501; Glantz 2018), 0.2.1 → 0.2.2

1. **Statement: switched people "did not show detectably better markers".** True of the US study, not of the Japanese one (4 of 13 better by the text, 3 by the table and abstract). The paper's own conclusion: "fail to show consistently lower risks" (Abstract). Fix: "did not show consistently better markers"; plain: "did not show consistently better body markers of harm" (was "clearly healthier bodies").
2. **Statement, plain and how[3]: the author called "a tobacco-control researcher".** No affiliation is in the text read (sole author; funders and "Competing interests: None declared" only). Fix: "one author", "An outside researcher", "one researcher".
3. **Statement: the abstract's count for Japan left out.** The abstract gives no difference "in 10 of 13 biomarkers" (that is, 3), the Results text 4 of 13, the table's summary row 3 (the known contradiction). Fix: the abstract's figure named beside the table's (new anchor); plain and how[1] say "3 or 4 of 13 ... (the paper gives both)".
4. **A harm the paper reports left out.** "There is already independent evidence that IQOS compromises functioning of arteries, a key risk factor for heart disease and heart attacks, as badly as a cigarette" (Discussion ¶4; cited, second-hand). Fix: added to the statement (new anchor).
5. **Statement: PMI's sample "to show the largest reduction achievable".** The paper: "the maximum exposure reduction achievable" (Methods ¶3). Fix: "largest exposure reduction achievable".
6. **Short: "switched to IQOS for three months".** Fix: the study length taken out (it stays in the but as a limit); "people who kept smoking", "markers of possible harm" (28 words). how[2]: "a reference cigarette's smoke" (3R4F, Discussion ¶9).

Every figure stands against Table 1 and the Results (24 and 13 markers; 47/45, 32/30, 9/8/7; 70, 41, 37; ICAM 10.59%, 4.03 to 16.71; CRP 16.23%, −21.69 to 42.33;
systolic −0.7, −4.5 to 3.1; WBC −0.57, −1.04 to −0.10; ICAM 8.72%, 2.05 to 14.94; PGF2α 12.71%, 2.55 to 21.81; HDL 4.53, 1.17 to 7.88; 1.2 and 0.65 expected; 56, 22, 7;
350 °C; 25 January 2018). Both cards and the rate stand.

## cl_alc_medicines_hospital_stays (w1502; Bach 2025, Qeadan 2021), 0.2.2 → 0.2.3

1. **Plain and how[3]: "In US treatment centres".** TEDS-A covers only facilities that report to state agencies (publicly funded or state-licensed) and "does not capture private facilities" (2.1.1 ¶1; Limitations ¶1; anchors 9 and 15). Fix: "In US treatment centres that report to the states".
2. **Statement: the payment-source shares (5.39% private insurance, 0.56% out of pocket) given without the paper's warning.** "primary source of payment) had a large proportion of missing responses (making up to nearly 60% of all admissions)" (Limitations ¶1). Fix: added to Qeadan's limits (new anchor).
3. **Statement: the funders and "no conflicts of interest" had no anchor.** New anchor (the PMC record's funding statement; Conflicts of Interest).
4. **Alcohol card "Most people diagnosed with an alcohol problem in that Swedish study ..." (false).** "That" points to nothing on a card that stands alone. Fix: "In a big Swedish study, most people diagnosed with an alcohol problem filled a prescription for a medicine for it."; why: "during the study's follow-up" (Results ¶1: at least once during follow-up).

Every figure stands against Bach's Results ¶1–5, Sensitivity and Subgroup paragraphs and Tables 1 and 2 (93,727; 61.6%; 37.0; 5.0 years; 25.2%, 17.0%; 12.9, 8.6, 11.0,
0.6; 5% at 18 to 24; 0.85, 0.80, 0.83, 0.96, 0.79; 0.68, 0.57, 0.82 p = 0.0509, 0.92; 23,340 and 8,232; 0.74 to 0.85, 1.03, 1.19) and Qeadan's Results and Discussion
(7,406,716; 0.49%, 0.53%, 1.64%; under 0.50%; 0.9%; 3.40%, 0.13%; 5.39%, 0.56%; 24.36%). The short answer, but, rate and the other card stand.

## cl_alc_transplant_relapse (w1502; Marot 2018), 0.2.2 → 0.2.3

1. **Statement: the 14% came "after leaving out two studies".** Among people with clinically severe hepatitis only one study without strict selection was left out: "after the exclusion of a discrepant study" (Discussion ¶2; anchor 8); the other (Shakil 1997) was of hepatitis found in the removed liver (Table 1). Fix: "after leaving out the study that transplanted people still drinking without strict selection (Van Thiel 1995; the other such study concerned hepatitis found in the removed liver)".
2. **Statement, population, comparator, plain, how[0] and how[1]: the comparison group "transplanted ... after the usual (six-month) wait".** The paper says "patients with alcoholic cirrhosis who underwent elective liver transplantation" (Results ¶4); it does not say they waited six months. Fix: "people given a planned (elective) transplant for alcohol-related cirrhosis".
3. **Plain: "Across all the studies, ... the difference could go either way".** Across all studies the odds ratio was 2.28 (0.98 to 5.29, p = 0.055), mostly above no difference; "either way" fits the strictly selected comparison (1.68, 0.79 to 3.58). Fix: "Among carefully chosen people, drinking again was not clearly more common ..., though the numbers are small and the range wide; across all the studies the difference was borderline." how[0] also names "Among carefully chosen people".
4. **Plain, how[2] and an alcohol card: "similar people" who got no new liver.** They were "non-responders to corticoids who were not transplanted" (Results > 6-month survival ¶4; Table 2), in two studies, not people chosen like those transplanted. Fix: "people whose hepatitis did not respond to medicine and who got no new liver".
5. **Statement, plain, how[3], rate and a grade note: "nothing beyond six months" / "no follow-up past six months".** The paper says "data on long-term prognosis were not available" (Discussion ¶3); survival was measured at six months, and the text does not say how long drinking was followed. Fix: "no data on survival beyond six months" / "Survival past six months is not known" / "no survival data past six months".

Every figure stands against the abstract, Results and Tables 1 and 2 (11 studies; 325, 240, 85; 0.22, 0.12 to 0.36, I² 76%; Egger 0.02; 0.20, I² 84%; 0.14, 0.08 to 0.23,
I² 0%; 0.15, 0.07 to 0.27; 0.23; 2.28, 1.68, 2.3; 0.85, 0.80; 16.69, 6.21 to 44.81; 19% of 152 and 23% of 26; 2.00, p = 0.07; Egger 0.01; Im 2/16, Lee 4/17, Mathurin 3/26,
Siddachari 3/33, Van Thiel 33/64). The short answer, but and the other card stand.

## cl_alc_hidden_in_food (w1502; Gorgus 2016), 0.2.2 → 0.2.3

1. **Statement: two quotations ('almost 2-fold', 'by far').** At most one is allowed. Fix: both in the paper's words without quote marks ("almost twice, in the paper's words"; "the paper says up to four times, and that they exceed it by far").
2. **Statement and magnitude: the paper's own "up to 4-fold" had no anchor (known).** "This is up to 4-fold higher than the 'signal' value" (Consequences for risk assessment ¶6; also the abstract). Fix: new anchor; the magnitude names the paper's "almost 2-fold and up to 4-fold" beside the editors' 1.7 and 3.9.
3. **Short: "and so did packed bakery products such as burger rolls".** Not all: crispbread, zwieback and a packed apple pie were below the limit of quantification (Table I). Fix: "No: every apple, orange and grape juice tested from German shops held a little alcohol, and so did most packed breads and rolls, a 2016 lab study found." (28 words; no amount.)
4. **Plain: "far above it in children who eat a lot of one of these foods".** A modelled scenario, not children measured (Exposure scenarios ¶2; Table III). Fix: "and, in the model, far above it for a child who eats a lot of one of these foods".
5. **Alcohol card "That German study showed ..." (false).** "That" points to nothing on a card that stands alone. Fix: "A German lab study showed that the alcohol in ordinary food harms children."

Every figure stands against Table I to III and the text (3 and 5 and 5 brands; 0.29 to 0.86, 0.06 to 0.66, 0.16 to 0.73 g/L; 1.28 and 1.21 g/100 g; 0.03 to 0.29;
bananas 0.02 to 0.04; 162.8 mL, 74.8 g, 23.5 g; 10.3 mg/kg with 8.0, 2.0, 0.3; 12.8, 23.3, 12.5; 6 mg/kg; 0.38% v/v, 3 g/L; Steigerwald grant). The text's g/L for bakery
products stays noted as the paper's slip; its "0.4 g/100 g in ripe bananas" (Consequences ¶2), which its own table contradicts, is not used. No line or card holds an
amount, and none advises about a child. The but, how-points, rate and the other card stand.

## New anchors

- calder_2025, Introduction, 1st paragraph: preclinical research found growth of nerve-cell branches and synapses (second-hand background; qualifies).
- aghababaeian_2020, Brief report, 5th paragraph: citing the WHO, methanol is usually added on purpose to illicit drinks because it is cheap (qualifies).
- glantz_2018, Abstract, Results: no significant difference in 10 of 13 Japanese markers (qualifies).
- glantz_2018, Discussion, 4th paragraph: cited independent evidence that IQOS impairs artery function as badly as a cigarette (qualifies).
- bach_2025, Funding statement; Conflicts of Interest: Karolinska Institutet, FORTE, Region Stockholm; no conflicts (qualifies).
- qeadan_2021, 4. Discussion > Limitations, 1st paragraph: payment source and days waiting missing for up to nearly 60% of admissions (qualifies).
- gorgus_2016, Results and discussion > Consequences for risk assessment, 6th paragraph: high scenarios up to 4-fold the 6.0 mg/kg signal value (supports).

## Counts

31 problems in 6 answers: brain growth 8, methanol 3, IQOS 6, medicines 4, transplant 5, alcohol in food 5 (one problem can touch several fields). Seven new
anchors; no checked anchor changed. No certainty, status or direction changed. Changed lines: 3 short answers (brain growth, IQOS, alcohol in food), 1 but, 2 rates
(brain growth, transplant), 10 how-points (brain growth how[0]; IQOS how[1], how[2], how[3]; medicines how[3]; transplant how[0] to how[3]). Changed cards: 6
(psilocybin 2; methanol alcohol 1; medicines alcohol 2; transplant alcohol 2; food alcohol 2); one card removed (dmt-ayahuasca 2).

Most serious: the transplant answer's "two studies left out" for the 14% (one was), with its comparison group described as waiting six months and the
non-transplanted called "similar people"; the IQOS statement's "did not show detectably better markers", which the Japanese study contradicts, and the artery
harm it cites left out; the ayahuasca card that judged all human research false from two pooled studies, one of which reported a rise.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1501.json and v65_w1502.json with `--text /home/claude/v65-scratch/h33/text --all`: 42 and 41 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 9 hard failures, all the known one ("cl_gen_incarceration_overdose_deaths points to unknown study card sc_kajeepeta_2021";
  the card sits in `_incoming` and is merged at publishing).
