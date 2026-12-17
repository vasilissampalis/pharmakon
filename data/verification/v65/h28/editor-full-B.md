# h28 editor's full read, group B, 18 December 2026

Six answers (w1253: three; w1254: three), each read in full against its paper's full text (`v65-scratch/h28/text/<reference>/pmc.txt`):
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, how_src, rate) and every myth-or-fact card. Fixes applied by
`scripts/editor/apply_h28_B.py` (every replacement must match once, or nothing is written). No checked anchor's text or locator was changed;
no new anchor was needed (every fix narrows a line to what the anchors already carry). No amount, dose, timing or how-to-take stands in any
line or card: the pepper frequencies (Nielsen, Table 2), the methadone and buprenorphine amounts (Ersche), the 1932 hashish amount
(Riboulet-Zemouli, 5.2 Safety, 7th paragraph) stay out; the one how-to detail found (the instruments for the smoke enema) was removed. No
quotation over 15 words; at most one per answer.

## cl_nic_nightshades_parkinson (w1253; Nielsen 2013), 0.2.0 → 0.2.1

1. **plain and how[3]: "never smoked or smoked only briefly".** Results, 2nd paragraph: "never used tobacco regularly or who had smoked
   cigarettes <10 years"; up to 10 years is not "briefly". Fix: "had smoked cigarettes for less than 10 years".
2. **how[2]: "the link was weak and could be chance" (minor).** The paper calls the combined trend inverse with p trend 0.07 and the CI
   including 1; "weak" is not its word. Fix: "the link could be chance".
3. **statement: the other answer named as 'Do people who smoke get Parkinson's less often?' (minor).** Its title on the site is "Do smokers
   really get Parkinson's less often?" (`data/site/questions.json`). Fix: the site's title.

Every figure stands (490 / 387 / 103; 644; 1992–2008; 486 and 636 (99%); 102.1 / 43.8 / 29.7 / 19.25 µg/kg, eggplant below quantification;
RR 0.81 (0.65–1.01), p trend 0.07; 1.00 (0.92–1.10), 0.95; 0.004; 0.005; ≥30% at 2–4 times a week (statement only, a study condition);
p interaction ≥0.15; 154 and 173; 93% and 92%). Short, but, rate and both cards stand.

## cl_opi_marketing_deaths (w1253; Hadland 2019), 0.2.1 → 0.2.2

1. **short and card (prescription-opioids page) why: "Across 2,208 US counties, more … payments … went with higher … death rates" (the
   most serious in this group).** The 2,208 are the counties that received marketing (Results, 1st paragraph; Table 1 note "counties that did
   not receive any … marketing are not included"); the death-rate models were run across all US counties (Abstract, Design: "All US counties
   were included"; Table 2 title "Across All US Counties", 9,398 county-years). Fix: "Across US counties" in both.
2. **statement: adjusted for "city or country location" (minor).** The covariate is metropolitan or nonmetropolitan location (Methods >
   Variables, 2nd paragraph). Fix: "metropolitan or non-metropolitan location".

Every figure stands (434,754; $39.7 million; 67,507; 2,208; 7.4 (9.0); aRR 1.09 (1.05–1.12), 1.18 (1.14–1.21), 1.12 (1.08–1.16); 9,398;
corrected Table 3 1.82 / 11.08 / 13.59, 8,885 county-years; 3% / 11% / 26%). The reverse-targeting hedge, the mixed-drug deaths, that meals
were never analysed alone and the correction note are kept in statement, plain, but and rate. Plain, how and rate stand ("one standard
deviation" in how[1] is jargon but exact; left).

## cl_coc_appetite_body_fat (w1253; Ersche 2013), 0.2.1 → 0.2.2

1. **short: "No." to "Do people who use cocaine stay thin because they stop eating?".** One cross-sectional study of 65 men in one city
   answers for everyone who uses cocaine. Fix: "Not in one UK study. 35 men dependent on cocaine said they ate more fat than 30 men without
   drug problems, and were not clearly thinner by weight for height." (29 words).
2. **how[2]: "weight for height and waist size" (minor).** The paper measured the waist–hip ratio (Results > Anthropometry, 1st paragraph).
   Fix: "the waist-to-hip ratio".

Every figure stands (65 = 35 + 30; 40% / 60%; 15.3 years; 91% / 43% / 29%; 13% and 57%; 53%; 86% against 20%, χ² 28.2; F values 19.8,
15.7, 16.8, 16.9; 91% and 94%; F 11.6, 6.9; t 2.3, p 0.026; t 2.2, p 0.031; p 0.853 and 0.918; r 0.39). That fat-storage disruption and
weight gain on stopping are the authors' hypothesis, the self-reported diets and the other dependencies are kept. Plain, but, rate and both
cards stand.

## cl_nic_smoke_enema_drowning (w1254; Brandt 2026), 0.2.1 → 0.2.2

1. **plain: "blow tobacco smoke into their bottom with a pipe or bellows" (minor).** The instruments are a how-to detail of giving the smoke,
   which no line needs. Fix: "with a pipe or bellows" removed.

Every date stands (1639; 1740; 1767; more than 50 years; 1776; Kite and Curry; early 1800s; 1857; 1708 and 1744). The origin is kept as the
authors' inference from two French sources; the revivals as uncontrolled accounts; "saved hundreds, perhaps thousands" as the authors'
reading. Short, but, how, rate and both cards stand.

## cl_can_barcelona_pharmacy_hemp (w1254; Riboulet-Zemouli 2024), 0.2.2 → 0.2.3

1. **statement: "one region's archives (53 archival collections plus online databases)" (minor).** The 53 fonds were "in Spain and abroad"
   (7. Materials and Methods, 2nd paragraph: Geneva, Vienna, London, Paris, Ann Arbor among them). Fix: "records about one region, from 53
   archival collections in Spain and abroad plus online databases".
2. **plain: "for period pain" (minor).** The commonest indication is "common menses disorders (dysmenorrhea, metrorrhagia, menorrhagia, and
   amenorrhea)" (2.1.2, 2nd paragraph), not pain alone; how[0] already says "period problems". Fix: "period problems".

Every date stands (mid-1870s to at least 1939; 1875–1915; 1860, France 1916, UK 1924; 1918; 1919 and 1924; 1929; 1939; 1935 survey,
second-hand). Safety and benefit stay perceptions of the time; the company funding is kept. Short, but, how, rate and both cards stand.

## cl_can_pain_placebo_response (w1254; Gedin 2022), 0.2.2 → 0.2.3

1. **card 1 (cannabis page) statement: "In cannabis pain trials, people given a dummy medicine reported …".** A card speaking for all cannabis
   pain trials from the 20 of 53 eligible that one review could pool. Fix: "In 20 cannabis pain trials pooled by one review, …".
2. **plain: "20 trials in which 1,459 adults … got either a cannabis medicine or a dummy" (minor).** 8 of the 20 were crossover trials in
   which people got both (Results > Included Studies, Table, column "Crossover design"). Fix: "20 trials, with 1,459 adults in pain, that
   compared a cannabis medicine with a dummy look-alike (placebo) without people knowing which they got."

Every figure stands (20; 1,459; 51; 56%; g 0.64 (0.13), I² 87%; g 0.95; difference 0.32, P = .09; P = .02; P = .04; P = .54; 45 minutes to
16 weeks; 136 items, 14 of 20; ρ 0.10, P = .74; 2 / 14 / 4; 33 of 53; 3 CBD trials). The natural-easing hedge, the authors' media
hypothesis as untested and the blinding risk are kept. Short, but, how, rate and card 2 stand.

## New anchors

None.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_nic_nightshades_parkinson | 3 (2 minor) | "smoked only briefly" for under 10 years of smoking |
| cl_opi_marketing_deaths | 2 (1 minor) | short and a card place the link "across 2,208 counties" (those that got marketing; the models used all US counties) |
| cl_coc_appetite_body_fat | 2 (1 minor) | short answers "No" for everyone from one study of 65 men |
| cl_nic_smoke_enema_drowning | 1 (minor) | instruments for giving the smoke in the plain |
| cl_can_barcelona_pharmacy_hemp | 2 (both minor) | archives "of one region" were in Spain and abroad |
| cl_can_pain_placebo_response | 2 (1 minor) | card 1 speaks for all cannabis pain trials |

12 problems in 6 answers (8 minor); 0 new anchors; 6 answers bumped; 2 cards changed; 2 short answers changed (cl_opi_marketing_deaths,
cl_coc_appetite_body_fat). No answer needs a change of direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py --all` on v65_w1253.json (30 anchors) and v65_w1254.json (32 anchors): 0 to fix. Schema
(`schema/claim.schema.json`): 0 errors. `python3 -I scripts/validate.py`: 0 hard failures.
