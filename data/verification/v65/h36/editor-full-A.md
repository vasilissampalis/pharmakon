# h36 editor's full read, group A, 18 December 2026

I read three new answers in full against each paper's PMC full text (`v65-scratch/h36/text/<reference>/pmc.txt`): one from writer 1651 and two
from writer 1652, and the part of cl_alc_heart_heavy_days that writer 1651's patch added this batch (Bala et al., 2014: anchors 17 to 24, the new
statement sentences, plain, population, lines and card). For each I checked the statement, population, exposure, comparator, plain, magnitude,
limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h36_A.py`, which writes nothing unless every replacement matches exactly once.

- 20 problems in 4 answers; six new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's
  extracted text, page or locator changed.
- Known point from re-check 1671: Rock et al.'s anchor 21 now carries only the abstract (limited evidence that NPS are made in the UK; China long
  recognised as a primary source). The statement says only that China is "long recognised as a primary source of NPS by the authors' account", and
  the plain and lines say "a main source"; nothing says the UK market is supplied by imports. Detections in death records are kept apart from
  deaths caused by a drug throughout (the class counts are now called detections; see problem 1).
- No question, line or card names an amount, dose, timing or how-to-take (the DMT dose and infusion schedule and Bala's vodka amount stay out of every
  field; the statements give only "over 10 minutes" and "by body weight" as study conditions). DMT: findings only, no advice to start, stop or change
  a treatment.
- At most one quotation per answer, none over 15 words. Questions at most 12 words; short answers 29, 28, 30, 29 words.
- Checks: `v65_anchorcheck.py` on both claim files, 0 to fix (the 6 new anchors). With `--all` one old checked anchor is flagged (cl_gen_psa_legal_highs_deaths
  anchor 4: the editors' 93.1% for 338 of 363 is not on the page; it is our arithmetic, marked so in the statement); schema 0 errors in both files and
  alcohol.json; `validate.py` 94 hard failures, all the known kind (patched answers pointing to this batch's study cards still in `_incoming`:
  sc_bala_2014 and the other writers' cards).

## cl_gen_psa_legal_highs_deaths (w1651; Deen 2021, Rock 2026), 0.3.1 → 0.3.2

1. **Statement, magnitude and a card: Deen et al.'s counts by class called deaths.** Table 1 heads them "Number of deaths", but they add up to the
   363 detections (SCRAs 195 = 38 + 157; anxiolytics 115 = 39 + 76; stimulants 44 = 36 + 8; Results > Types of NPS ¶1), and 244 after the Act is more
   than the 202 deaths. Fix: "Detections of synthetic cannabinoids went from 38 to 157 ...", with the table's heading and the editors' sums; the card's
   why "Detections of them in deaths rose after the ban" (new anchor).
2. **Plain: synthetic cannabinoids "found in deaths most often in 2018 and 2021".** Table 3's rows sum to 87 in 2018 and 89 in 2020 (editors' sum, total
   488 as the paper says); the paper's "first peaking in 2018" is a local peak. Fix: plain "peaked in 2018 and again in 2021"; statement and magnitude
   add 2020's 89 (new anchor, Table 3).
3. **Statement: the register "renamed".** No anchor carries a renaming; Rock's Methods ¶2 still calls the database NPSAD. Fix: "here called the National
   Programme on Substance Use Mortality, its database still named NPSAD in the methods"; population likewise (new anchor; it also carries "the same register").
4. **Statement: classical substances "in the vast majority of deaths".** Rock studied only deaths with opioids, stimulants or cannabinoids (Methods >
   Case identification ¶1). Fix: "in the deaths with opioids, stimulants or cannabinoids it studied".
5. **Statement: Rock's main finding given only through the conclusion, and the conclusion widened.** "they appear to have had limited impact on the
   appearance of NPS in deaths ... reductions ... correlated more with the introduction of Chinese controls" (Discussion > UK vs. Chinese ¶1; anchor 14);
   the conclusion is about reducing "NPS availability in the UK", not cutting NPS. Fix: both said as the paper says them.
6. **China's May 2021 date carried by no anchor.** Introduction > Chinese legislative control ¶1. Fix: new anchor (text unchanged).
7. **Short, plain and two cards: "UK death records" for Deen et al.'s data.** The register covers England, Wales and Northern Ireland (Method ¶1).
   Fix: short "In coroners' records for England, Wales and Northern Ireland, deaths with 'legal highs' found more than doubled ... 202 against 91";
   plain lead and the general and cocaine cards name the three nations (Rock's own cards keep "UK", the paper's word).
8. **Plain, how[1] and a card: the ban "may have pushed some people back to older drugs".** The paper: "the potential for the PSA to have contributed to
   users turning or returning to established stimulants" (Discussion > Displacing and replacing NPS ¶1; anchor 19). Fix: "turn or return to older stimulants".

Every figure stands against Deen's Abstract, Method, Results, Tables 1 and 2 and Discussion (75 of 93; 7.2 months; 11,253; 293, 2.6%; 363; 91, 202;
222.0%; 5,269, 5,691, 8.0%; 283, 239; 38/157, 39/76, 36/8, 17/60; 338, 77, 261, 86.0%; 24, 2, 12, 3, 7; 74.8, 94.5; 38.3, 34.4; 65.9, 50.0; 14/202,
19/91; 1,346/2,393; 160/210; 27/318; three of five authors on the ACMD group; no funding) and Rock's (over 85%; 2007 to 2022; 488; 87, 112, 14 in 12;
114, about 40; 30, 22, October 2015, May 2016; 59.3% and 86.4%; no statistical tests). The q, but, how[0], how[2], how[3], rate, grade and the other
five cards stand.

## cl_alc_heart_heavy_days (patch w1651: Bala 2014 part only), 0.6.1 → 0.6.2

1. **Statement: "one group, not randomised".** The study had "alcohol-abstinent individuals (age- and gender-matched) receiving equal volume of orange
   juice" as controls (Materials and Methods > Human studies ¶1; anchor 17). Fix: "one drinking group with matched controls given juice, not randomised".
2. **Plain and population: "healthy US adults".** The paper names its review board and research centre at the University of Massachusetts Medical
   School, not where the volunteers came from. Fix: "healthy adults at one US medical school".
3. **Plain and how[2]: "women had higher levels than men".** Higher blood alcohol (n = 8) and endotoxin, the endotoxin difference significant only at
   4 hours (Results ¶1; anchor 18); nothing on the bacterial DNA by sex. Fix: "higher blood alcohol and toxin levels ... (the toxin significantly so at
   4 hours)"; how[2] "significantly at 4 hours".
4. **how[3]: blood exposed to "similar" toxin levels.** The authors' own word is "biologically comparable", in blood of 4 volunteers (Results >
   "Physiological" dose ¶1; anchor 21). Fix: "blood from 4 people, exposed to toxin levels the authors call comparable".

Every figure of the added part stands (11 men, 14 women, 21 to 56; 48 hours; 30 minutes, 3 hours, 24 hours; n 8, 16, 22, 21, 4; 1, 4 and 24 hours;
NIH AA 011576). The rest of the answer (Roerecke 2010 and 2014, Holmes, Mukamal, GBD) was not in this read. The q, short, but, how[0], how[1], rate and
both cards stand.

## cl_can_metals_blood (w1652; McGraw 2023), 0.1.1 → 0.1.2

1. **Statement and plain: the comparison group "used neither".** It was people not using either currently; "Of individuals who used neither marijuana
   nor tobacco currently, 47% had used marijuana in their lifetime" (Results ¶1; Table 1). Fix: statement adds "47% of them had used marijuana at some
   time"; plain "4,666 who had used neither in the past month (about half of them had used cannabis at some time)" (new anchor).
2. **Plain and how[1]: the recency comparison "people who had not used for over a year".** The reference was people who never used or had not used in
   over a year (Results ¶3; anchor 5). Fix: "people who had never used or not for over a year".
3. **Statement: mercury "no longer significantly so" after the seafood adjustment, its direction left out.** "Although these estimates were no longer
   significant, the estimates were still positive" (Discussion ¶4; anchor 7). Fix: "though still higher".
4. **q: "Is smoking weed free of toxic metals like lead?"** NHANES did not record method of use (Discussion ¶3, ¶7; anchors 10, 11), so the study says
   nothing about smoking as such. Fix: "Is weed free of toxic metals like lead?"

Every figure stands against the Methods, Results, Tables 1 and 2 and Discussion (2005 to 2018, seven cycles; 7,254; 358, 4,666; 10 ng/mL; 1.22
(1.11–1.34), 1.27 (1.07–1.50), 1.18 (1.06–1.31), 1.21 (0.99–1.50), 1.34 (1.03–1.73); 1.23, 1.39, 1.20, 1.31; 0.22/0.22, 0.81/0.82; 34.9/40.0;
57.8/44.7; 40.2/22.6). The short, but, how[0], how[2], how[3], rate, grade and both cards stand.

## cl_dmt_depression_iv_trial (w1652; Erritzoe 2026), 0.2.1 → 0.2.2

1. **Statement: 47 side effects, "15 of them mild and 10 moderate".** The 15 and 10 are participants: "largely mild, observed in 15 participants,
   while 10 participants experienced moderate TEAEs" (Results > Safety ¶1; anchor 10). Fix: "mild in 15 people and moderate in 10".
2. **Statement: "scores stayed lower up to three months" given only with the all-participant figure.** In the group given DMT first the three-month
   fall was 7.8 points (12 assessed, response 41.7%) against 11.0 at two weeks (Table 2). Fix: added (new anchor, Table 2, AA day 105 row).
3. **Plain and how[3]: "people with psychosis in the family" left out.** Exclusion was "an immediate family or personal history of psychosis" (Methods >
   Participants ¶1; anchor 0). Fix: "psychosis in themselves or close family".
4. **Card: "In a small trial in adults with depression".** The trial took adults with moderate to severe depression after at least two unsuccessful
   treatments (anchor 0). Fix: "In a small trial in adults whose depression earlier treatments had not eased".

Every figure stands against the Abstract, Results, Tables 1 to 3, Discussion and Methods (34, 17/17; 32.8, 29.4%, 88.2%, 10.5 years; 8; October 2021
to December 2022; 25.9; 11.0, 3.6, 7.35 (1.08–13.62), P 0.023, d 0.82; 12.5; 10.75 (4.55–16.95); 35%/12% (−3.9 to 50.9); 29%/12% (−8.9 to 44.2);
7.03 (−1.04 to 15.11), P 0.08; 11.8, 46.7%, 30; 9 of 34; 25 (73.5%), 47; 64.7%, 62.5%, 23.5%; 15, 6, 5; Small Pharma, HMR). The q, short, but,
how[0]–[2], rate, grade and the other card stand.

## New anchors (6)

| Answer | Reference | Locator | Locate words |
|---|---|---|---|
| cl_gen_psa_legal_highs_deaths | deen_2021 | Results > Types of NPS, 1st paragraph; Table 1, drug-class rows | SCRAs (53.7% of detections, n = 195/363) |
| cl_gen_psa_legal_highs_deaths | rock_2026 | Table 3, synthetic cannabinoid rows | Detections of cannabinoids in deaths reported to the NPSUM 2007–2022 |
| cl_gen_psa_legal_highs_deaths | rock_2026 | Introduction > Chinese legislative control of NPS, 1st paragraph | a set of generic controls on many SCRA structural families in May 2021 |
| cl_gen_psa_legal_highs_deaths | rock_2026 | Methods > National programme on substance use mortality (NPSUM), 2nd paragraph | All drugs detected by toxicological testing of post-mortem samples are entered on the NPSAD database |
| cl_can_metals_blood | mcgraw_2023 | Results, 1st paragraph; Table 1, row 'Ever marijuana use' | used neither marijuana nor tobacco currently, 47% had used marijuana in their lifetime |
| cl_dmt_depression_iv_trial | erritzoe_2026 | Table 2, row 'Day 105' (AA group, stage 2, DMT after active) | Day 105 \| 12 \| 16.7 (12.26) \| –7.8 (13.63) \| −0.59 \| 41.7 |

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_gen_psa_legal_highs_deaths | 8 | 4 |
| cl_alc_heart_heavy_days (Bala part) | 4 | 0 |
| cl_can_metals_blood | 4 | 1 |
| cl_dmt_depression_iv_trial | 4 | 1 |
| **Total** | **20** | **6** |

Most serious: detections counted as deaths (Deen's class counts) and a "most often" that the paper's own Table 3 contradicts. Most often: a group or
place wider or looser than the one measured (UK for three nations; "US adults"; "used neither"; "with depression"; psychosis "in the family").
