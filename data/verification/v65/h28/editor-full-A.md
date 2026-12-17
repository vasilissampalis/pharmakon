# h28 editor's full read, group A, 18 December 2026

Six answers (writers 1251 and 1252), each read in full against its paper's PMC full text (`v65-scratch/h28/text/<reference>/pmc.txt`):
statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, how_src, rate) and every myth-or-fact card. Fixes applied
by `scripts/editor/apply_h28_A.py` (every replacement must match once, or nothing is written). No checked anchor's text or locator was
changed. No quotation over 15 words; survey answer labels ('to get high', 'because I'm hooked') and the table label 'daily cannabis
exposure' are names, not quotations. Amounts: none remains in any line or card (the cigarette counts in cl_nic_few_a_day's lines were the
only ones; see below); the question keeps the myth's own vague words ("a few cigarettes a day"), as does card 1's statement (cl_nic_few_a_day). Exposure levels
stay in statements and plains only as the studies' conditions; the propofol doses stay out (the statement gives only a ratio).

## cl_nic_few_a_day (w1251; Hackshaw 2018), 0.2.2 → 0.2.3

1. **short, but, how[0], how[1]: cigarette counts in lines ("about one cigarette a day", "a pack a day", "one a day").** This round's rule:
   no amounts in a line or card. Fix: "very light smoking" against "heavy smoking" throughout the lines (short: "No. Across 141 long-term
   studies, very light smoking was linked with about half the extra heart-disease risk of heavy smoking in men, and a third in women.", 27
   words). The cards already used these words.
2. **how[1] and how[2]: "41% of the extra risk", "53% for heart disease in men", with no comparison named.** The share is of the excess
   risk of 20 a day (Abstract, Results). Fix: "of heavy smoking's extra risk" in both.
3. **statement: the cutting-down account and the source sentence.** Correction k5035 (BMJ 2018;363:k5035; PubMed PMID 30487298: "Published
   Erratum", no abstract or text) is unread, so the brief allows only what PubMed's abstract holds where it could touch a figure used. The
   cutting-down percentages (4.2% to 7.2%) come from Results > Heterogeneity and bias, 3rd paragraph, outside the abstract, while the
   statement said all figures came from the abstract and its tables. Fix: the percentages dropped; the source sentence says the headline
   figures are the abstract's and the cutting-down account comes from the Results text without its figures. Also (minor) the second
   cohort measured cardiovascular disease, not heart disease (same paragraph: "adjusted relative risk for cardiovascular disease ... 1.02"):
   "heart disease or cardiovascular disease (and, in the third, stroke)".

Every figure stands (141 / 55; 1946 to May 2015; 1.48 / 2.04, 1.74 / 2.27; 1.57 / 2.84, 2.19 / 3.95; 46 / 53%, 31 / 38%; 1.25 / 1.64,
1.30 / 1.56; 1.31 / 2.16, 1.46 / 2.42; 41 / 34%, 64 / 36%; about 5%; one to seven a day). The plain keeps its exposure levels as the study's
conditions. Rate and both cards stand.

## cl_nic_covid (w1251; Clift 2022), 0.2.2 → 0.2.3

1. **plain: "about six times the odds of dying of it" with no comparison (minor).** Abstract, Results: "Compared with never-smokers".
   Fix: "of people who never smoked" added.

Every figure stands (421,469; 68.6; 93.5%; 2.3 years; 13,711 = 3.3%; 3.2% tested; 968; 444; OR 1.80 (1.26 to 2.29, as printed); 1.31;
2.14 / 5.91 / 6.11 with intervals; 1.00; 0.55; 1.45 / 1.60 / 1.35; 2.51 / 5.09 / 10.02 with the text's intervals; 281,105; 114,080; 3.3
against 14.1%; E-value 9.3, Discussion). The null for infection and the weighted lower odds for heavy smoking are stated plainly. Short,
but, how, rate and both cards stand.

## cl_alc_beer_goggles (w1251; Maynard 2016, Harvey 2024), 0.2.2 → 0.2.3

1. **statement and grade (risk of bias): "in Bristol they knew the study was about alcohol and attractiveness".** Harvey's patrons were
   also told: invited to "a study of alcohol's effect on the perception of human faces" and "fully informed about the purpose of the study"
   (Method > Procedure, 1st paragraph). Fix: "in both studies people were told beforehand that it was about alcohol and attractiveness
   (Bristol) or alcohol and how faces are perceived (Harvey)"; grade note "in both studies participants were told the aim". New anchor [11].
2. **plain: the same-sex finding without its hedge.** The statement keeps the authors' "treated with caution" until replicated (DISCUSSION,
   1st paragraph); the plain dropped it. Fix: "a finding the authors say needs repeating before it is trusted".
3. **plain and but: "earlier studies found a small effect overall", "some earlier laboratory studies found a small effect".** The small
   effect is a meta-analysis of 16 studies cited by Harvey (second-hand; Introduction, 2nd paragraph), of bar and laboratory studies. Fix,
   plain: "a review of earlier bar and laboratory studies, cited by the second paper, found a small effect overall"; but: "a review of
   earlier bar and laboratory studies found a small effect".
4. **statement: "breath alcohol in Bristol was mostly low" (minor).** The paper: "the mean level of alcohol intoxication was relatively
   low" (DISCUSSION, 5th paragraph). Fix: "low on average".

Checked and kept: "how often people preferred a perfectly symmetrical version" is right (the paired task measures the proportion of
symmetrical choices, Results > Attractiveness judgements for same-face pairs). Every figure stands (311 = 115 + 100 + 96; 171 / 140; 35;
40 faces, 20 landscapes, 7-point scale; B and P for all five rows; 99 = 54 + 45, 18 to 62; 18 faces; 0.00 to 0.35%, median 0.07%;
p > 0.9; r = 0.215, p = 0.032; F = 10.81, p = 0.001; 16 studies, n = 1811). Short, how, rate and both cards stand.

## cl_opi_misuse_motives (w1252; Schepis 2020), 0.3.0 → 0.3.1

1. **short, plain, how[1] and the card: the half "said their last time was only to ease pain".** The half is a latent class, and 2.3% of
   that class also ticked 'to get high' (Results > Latent class model selection, 2nd paragraph); the statement says so, the lines did not.
   Fix, short: "No. Of people in a US survey who misused opioid painkillers, half were grouped as using only for pain last time; 6 in 100
   as mainly after a high." (28 words); plain: "half fell in a statistical group who had done it only to ease physical pain the last time (about
   2 in 100 of that group also named getting high)"; how[1]: "Half fell in a group naming physical pain alone (about 2 in 100 of them
   also named a high)"; card why: "Half were in a group who had done it only to ease physical pain."

Every figure stands (5,046 / 4,810 = 95.3%; nine reasons; 50.5 / 11.9 / 11.1 / 8.7 / 6.4 / 4.9 / 3.9 / 2.6% and Table 3's n; 49.2 / 63.6 /
70.3%; 40.4%; 31.2%; 31.7% editors' sum; 10.0 against 6.5% (Table 1, Table 3); 16.4% and 41.1%; aORs 2.63, 5.08, 6.49, 6.97, 13.57, 12.10;
17,000 deaths second-hand). The harm (16.4% with a prescription opioid use disorder) is in the but. Rate stands.

## cl_gen_pregnancy_punishment (w1252; Faherty 2019), 0.2.1 → 0.2.2

1. **plain and how[1]: civil commitment as "being held by a court for treatment" (minor).** The paper names "civil commitment" without
   saying for what (Methods > Data Sources, 2nd paragraph). Fix: "grounds for civil commitment (being held under a court order)".

Checked and kept: "laws" (the authors reviewed the relevant statutes, same paragraph). Every figure stands (8 states and their years;
4,567,963; 23,377 = 0.5%, 51 per 10,000; aOR 1.25 (1.06 to 1.46) and 1.33 (1.17 to 1.51); 46 / 57 / 60 per 10,000, excess 11 and 14;
reporting 1.14 and 1.13 with intervals). The harm to newborns and the authors' unmeasured explanation are kept as such. Short, but, rate and
all six cards stand.

## cl_can_sedation_propofol (w1252; Imasogie 2021), 0.3.1: no change

Read in full; nothing to fix. The ratio "about 1.8 times" is the editors' calculation from the abstract's means (0.33 against 0.18), stated
as such; the doses stay out of every layer. Daily against weekly or monthly use is stated in the text (Results and discussion, 1st
paragraph) from Fig 1B, which was not read, and the statement says so. The three complications, the not-significant difference and the
authors' small-sample caution are in the statement, plain and how[3]; the authors' "may not be causal" is in the but and rate. Every figure
stands (340 / 318 = 151 + 167; 22 excluded; 43.76 / 53.8; 30.4 / 60.4%; 68.9 / 41.3%; 53.0% daily; 80 / 36 / 13 / 19 = 148; p < 0.0001;
adjusted R2 0.61; 3 against 0).

## New anchors (status ai-located, for the next check)

- cl_alc_beer_goggles [11]: harvey_2024, Method > Procedure, 1st paragraph, locate "where they were fully informed about the purpose of the
  study": patrons were invited to a study of alcohol's effect on the perception of faces and told its purpose before consenting.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_nic_few_a_day | 3 | cigarette counts in the short, but and how (no amounts in lines); the share given with no comparison |
| cl_nic_covid | 1 (minor) | plain gives six times the odds with no comparison |
| cl_alc_beer_goggles | 4 (1 minor) | "only Bristol's patrons knew the aim" (Harvey's did too); the same-sex hedge dropped in the plain |
| cl_opi_misuse_motives | 1 | a statistical group given as what each person said ("only to ease pain", while 2.3% of it also named a high) |
| cl_gen_pregnancy_punishment | 1 (minor) | civil commitment explained as "for treatment" |
| cl_can_sedation_propofol | 0 | |

10 problems in 5 answers (3 minor); 1 new anchor; 5 answers bumped; 1 card changed (cl_opi_misuse_motives); 2 short answers changed
(cl_nic_few_a_day, cl_opi_misuse_motives). No answer needs a change of direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py` on v65_w1251.json and v65_w1252.json with `--text /home/claude/v65-scratch/h28/text`: new
anchors 1, 0 to fix (locate exact); with `--all` 28 + 28 anchors, 0 to fix. Schema (`schema/claim.schema.json`): 0 errors on all six.
`python3 -I scripts/validate.py`: 0 hard failures.
