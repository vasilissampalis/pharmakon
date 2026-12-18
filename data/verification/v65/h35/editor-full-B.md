# h35 editor's full read, group B, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h35/text/<reference>/pmc.txt`): two from writer 1604
(`v65_w1604.json`) and three from writer 1605 (`v65_w1605.json`). For each I checked the statement, population, plain, magnitude, limits, grade
notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h35_B.py`,
which writes nothing unless every replacement matches exactly once.

- 28 problems in 5 answers. Six new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". One checked anchor's
  extracted text changed, only to restore the paper's hedge (van Amsterdam, anchor 6: alcohol may also be on a death certificate counted as
  "MDMA only"). No page or locator of a checked anchor changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card (searched for mg, µg, mL, kg, dose, amount): the only hits are
  van Amsterdam's risks "per dose" and "per pill", which are the paper's units of risk, not amounts. Moreno's amounts stay "higher" and "lower";
  the session length (about 10 hours) is in the statement only, as the trial's condition.
- Suicide (Moreno): stated plainly as a safety measure, no method, no amount; the how-point now says no rise reached a plan or intent.
- Medicines (Moreno, psilocybin and SRIs): findings only; the SRI analysis is stated as post hoc, with no advice to start, stop or change a medicine.
- Mixing (van Amsterdam): risk facts only. The authors' "does not necessarily mean the mix was more harmful" now stands beside their warning that
  stimulants may substantially increase ecstasy's toxicity, in the plain and the how-point. Ecstasy's real harms (not a safe substance,
  overheating, low blood sodium, deaths after a single pill, risk conditions) stated plainly.
- After the fixes, every question is at most 12 words and every short answer at most 30 (OCD 23, researchers 28, ecstasy 26, Canada 24, kratom 27).
- Anchor check (`v65_anchorcheck.py --all`, both files): 74 anchors, 0 to fix. Schema (`schema/claim.schema.json`, Draft 2020-12): 0 errors on all
  five. `validate.py`: 36 hard failures, all the known ones (the three patched answers pointing to sc_andersano_2026, sc_dawudi_2024 and
  sc_johnson_2026, whose cards are in `_incoming` and merge at publishing).

## cl_psi_ocd_trial (w1604; Moreno 2026), 0.1.1 → 0.1.2

1. **Statement: "no change in blood tests".** The paper: blood count and metabolic panel "yielded no significant change in any variable"
   (Results > Clinical laboratory assessments ¶1); no anchor carried it. Fix: "no significant change in blood counts or blood chemistry" (new anchor).
2. **A harm the paper reports left out: tiredness and dizziness.** Table 2: fatigue 27 / 25 / 30% (higher / lower / lorazepam), dizziness 12 / 15 / 5%.
   Fix: added to the statement, the magnitude, the plain ("tiredness") and how[1].
3. **Statement: the SRI analysis "responded less often", and not said to be post hoc.** A share of 6 people (2 of 6 against 9 of 9), a post hoc
   analysis (Results > Exploratory analysis ¶1). Fix: "In a post hoc exploratory analysis, fewer of the 6 ... responded".
4. **Facts with no anchor: "not powered to compare groups" (limits), the setting (University of Arizona research centre, about 10-hour days,
   two trained facilitators), enrollment 2019 to 2022 (population) and the free psilocybin from the Usona Institute.** Fix: three new anchors
   (Methods > Participants ¶2 and ¶3; Methods > Intervention procedure ¶2 and ¶3; the funding note).
5. **Plain: "In the first month, people given psilocybin had lower scores than people given a calming medicine".** True only of the day-after
   scores; a week after sessions the groups did not differ significantly (p = 0.092; Next week effects ¶1). Fix: "scores the day after each session
   were lower in people given psilocybin".
6. **Plain: "People with a family history of psychosis".** The exclusion was "personal or family history of psychosis or mania" (Participants ¶5). Fixed.
7. **how[0]: "after six months, 8 of 14 still counted as improved a lot".** Table 4 gives shares at two time points, not that the same people kept
   their response. Fix: "8 of 14 counted as improved a lot".
8. **how[1]: "nausea, headaches and anxiety" listed as psilocybin's side effects.** Headache (29 / 40 / 30%), fatigue and anxiety (23 / 20 / 20%) were
   as common with lorazepam (Table 2). Fix: nausea "more often with psilocybin"; headaches, tiredness and anxiety "about as often with the comparison medicine".
9. **how[2]: only "passive thoughts of suicide" rose.** Table 3: non-specific thoughts rose in 3% and active thoughts without a plan in 1% of
   higher-amount sessions; no level with intent or plan. Fix: "thoughts of suicide were higher ... never with a plan or intent".
10. **how[3]: "some had to stop their usual OCD medicine first; in a side analysis of those 6 people, they improved less often".** Fix: "6 had to stop
    their usual OCD medicine first, and in a side analysis fewer of them improved a lot (2 of 6, against 9 of 9 others)".

Every other figure stands against the Methods, Results and Tables 1 to 5 (578, 18, 15, 14; 18.8 SD 10.0; 28.6 SD 5.2; 17.8, 20.6, 25.9, p 0.007,
0.03, 0.58, 0.21; p 0.092, 0.044; 80.0 / 73.3 / 40.0 and 71.4 / 57.1 / 21.4; 9 of 9, 2 of 6, p 0.004; 20, 20 and 75 sessions; nausea 11 / 35 / 0;
depression 17 / 15 / 0, p 0.14; Table 3's rises and falls). The grade (high, −1 risk of bias, −2 imprecision, very low) is consistent. The short
answer, but, rate and both cards stand.

## cl_gen_researchers_drug_use (w1604; Ompad 2024), 0.2.0 → 0.2.1

1. **Statement: "The drugs listed, ever and in the past 3 months: ..." left out inhalants.** Table 5: inhalants 34.8% ever and 3.6% in the past
   3 months, more than ketamine, which was listed. Fix: "Among the drugs listed" and inhalants added (statement and magnitude).
2. **Plain and how[1]: "Few were open about it".** Of those who had used drugs, 59.7% had told a colleague at their own institution and 59.2% one
   elsewhere (Drug use disclosure and context ¶2); few were open in public. Fix: "About 6 in 10 of those who had used drugs had told a colleague,
   but ... only about 1 in 6 of all who answered saw themselves as 'out', and about 1 in 10 ... in their research or published work".
3. **Plain: "most of them university staff with advanced degrees".** The paper: 79.4% in academic organizations, 88.2% with a completed graduate
   degree (Tables 3 and 4). Fix: "most of them working in academia, with graduate degrees".
4. **Short: "86 in 100 said they had used drugs, nearly half in the past three months".** Reads as half of those who had used; 46.8% is of all
   669 (Drug use ¶1). Fix: "86 in 100 said they had ever used drugs, and 47 in 100 in the past three months" (and "in 43 countries" dropped for length).

Every other figure stands against the text and Tables 3 to 5 (899, 887, 669; 3,822; 53.5 / 46.2; 62.2; 41.8; 52.2; 87.5 / 88.2 / 89; 79.4; 85.8,
46.8; 81.8 / 35.0, 50.2 / 9.9, 46.2 / 6.7, 42.3 / 4.9, 33.2 / 10.6, 18.4 / 3.7, 17.9 / 5.1, 12.0 / 0.7, 2.2 / 0.3; 74.6; 17.8, 55.4; 25.4 / 21.8,
11.1; 554, 0.9, 14.6, 4.9, 19.2). The grade (low, −1, very low), but, rate and both cards stand.

## cl_mdma_party_risk (w1605; van Amsterdam 2020), 0.1.3 → 0.1.4

1. **Statement: "it used government monitoring reports".** The paper: information "from governmental and non-governmental organisations"
   (Data, data quality ¶1; anchor 0). Fixed.
2. **Statement: "about 10 times" and "about half" placed after the severe-only figures.** Those ratios are the paper's for moderate or severe
   incidents (Results ¶5); for severe incidents alone GHB's 0.47% is about 16 times ecstasy's 0.03%. Fix: the comparison now follows the moderate-or-severe
   figures, and the severe-only figures stand after it.
3. **MDMA-only deaths: a hedge dropped.** "MDMA was the only substance mentioned on the death certificate (no other drugs, but alcohol may also
   have been mentioned)" (Fatal incidents ¶2). Fix: the statement adds "in England and Wales alcohol could also be named", and anchor 6's extracted
   text restores the hedge.
4. **Harms the paper names left out: risk conditions and pill content.** "Crowding, insufficient drinking, poor ventilation, excessive physical
   exertion" and high-dose pills may raise the risk (Discussion > Non-fatal incidents ¶3); "the variability of MDMA-content in ecstasy pills" (¶2).
   Fix: one sentence in the statement (new anchor), with the authors' note that whether high-dose pills raised the incident rate is unclear.
5. **Mixing as a risk fact: the plain and how[2] gave only the authors' "does not necessarily" caveat.** The same paragraph says stimulants
   (notably amphetamine and cocaine) "may substantially enhance ecstasy's acute toxicity" (¶4; anchor 12). Fix: added to the plain and how[2];
   how[2]'s "does not show the mix caused it" is now "this alone does not show the mix was more harmful", as the paper words it.
6. **cocaine card "In British death records, deaths per person who used cocaine were far lower than for ecstasy." (false).** The cocaine figure
   exists for England and Wales only (Table 4, note c), and Scotland's ecstasy figure (0.060%) is above it. Fix: "In death records for England and Wales".

Every other figure stands against the text and Tables 1 to 4 (5,905, 1,747, 1,201, 546, 43 / 36; 62 / 28 / 10, 662; 57 / 29, 35 / 21; 70 and 33%;
370,000, 1.2, 4.0, 4.8, 1.8 m; 1 in 70, 340, 900, 3,400, 700; cocaine 1,600 and 6,000, GHB 95 and 212; 56, 35, 550,000; 27, 3, 45,000; 0.010, 0.060,
0.003; 1,164, 432, 91 among 335,000, 875,000, 1.7 m; 0.35, 0.05, 0.005; 62 and 24% under 25; up to 28%). The abstract's "ecstasy alone" reading
is handled as the writer did (Table 4 followed). The grade (low, −1, very low), short answer, but, rate and the other five cards stand.

## cl_psi_canada_dispensaries (w1605; Matsukubo 2025), 0.1.3 → 0.1.4

1. **Statement: "legal access is only through clinical trials or Health Canada's Special Access Program".** The paper: "2 primary pathways"
   (Introduction ¶2; anchor 10). Fix: "the two main legal routes are".
2. **Statement: the warnings about groups at risk left out children and counted driving among them.** Table 3 and Health Warnings ¶1: children
   7 of 22 (31.8%); driving (9.1%) is a safety precaution (¶3), not a group. Fix: children added; driving in its own clause ("only 2 ... warned about driving").
3. **Plain "Specific warnings were rare" and how[2] "Few websites gave specific warnings".** 19 of 22 websites gave at least one warning and 12 of
   22 warned about specific groups (Health Warnings ¶1; 45 of 50 store websites, Table 1); what was rare were key warnings (psychosis 7, pregnancy 3,
   driving 2). Fix: "Most websites gave some warning, but key ones were rare", with children in the plain and pregnancy in how[2].
4. **Grade note: missed stores "would undercount, not overcount".** The authors say closed stores "may have appeared active" (Limitations ¶1;
   anchor 9). Fix: "stores without web or media presence may be missed and some closed stores may have looked open, as the authors say". The grade
   (low, not rated down) stands.

Every other figure stands against the text and Tables 1 to 3 (68, 11, 57; 0.18; 15 of 42, 35.7; 4 of 13, 38, 17, 1, 1; 815,628, 2.6; 37.9; 35 (61.4),
18; 52; 50: 44, 24, 45, 45, 25 (DMT 23, cannabis 20); 46: 100, 97.8, 93.4, 91.3, 65.2; 22: 19, 18, 17, 16, 5, 2, 12, 7, 3, 2, 9). The short answer,
but, rate and both cards stand.

## cl_kra_metabolic_syndrome (w1605; La-up 2022), 0.1.2 → 0.1.3

1. **"how often" for "how many": "they had metabolic syndrome less often than neighbours" (statement and kratom card), "less often exercised
   actively" (statement), "People who used kratom less often had a large waist" (how[1]), "They less often had a large waist or low HDL" (plain).**
   All are shares of people (Tables 1 to 3). Fix: "fewer of them had metabolic syndrome", "fewer exercised actively", "Fewer people who used kratom
   had a large waist", "Fewer had a large waist or low HDL"; the card: "fewer people who used kratom leaves had metabolic syndrome than neighbours who did not".
2. **Plain: "their blood sugar and blood pressure were about the same".** High fasting blood sugar was 23.9 against 29.7 in 100, not significant
   (p = 0.111, Table 3): a non-significant result stated as no difference. Fix: "the shares with high blood sugar or high blood pressure did not clearly differ".
3. **A difference the paper reports left out of the plain and lines: higher diastolic blood pressure.** 72.38 against 70.49 mmHg, p = 0.049
   (Table 1; Results ¶1). Fix: added to the plain and how[3].
4. **Funders named in the statement with no anchor.** Fix: new anchor (Declarations > Funding statement ¶1; Declaration of interests ¶1).

Every other figure stands against the text and Tables 1 to 4 (285, 296, 11; 78.6 / 29.7; 55.77 / 55.73; 83.41 / 86.11; 23.09 / 25.24; 56.68 / 53.56;
114.57 / 125.48, p 0.077; 54.0 / 13.2, 26.0 / 7.8, 28.1 / 38.5; 11.9 (8.4-16.3) / 21.6 (17.1-26.8); 0.56 (0.33-0.96), p 0.035; 0.57 (0.36-0.90);
35.4 / 61.8, 20.0 / 29.1, 17.5 / 33.1, 23.9 / 29.7, 16.5 / 16.2; 5.0, 16.2, 7.2, 9.6, p 0.363). The grade (low, −1, very low), short answer, but,
rate and the HDL card stand.

## New anchors

| Answer | Locator | Fact carried |
|---|---|---|
| cl_psi_ocd_trial | Methods > Participants, 2nd and 3rd paragraphs | not powered for between-group differences; recruitment; enrollment Spring 2019 to Spring 2022 |
| cl_psi_ocd_trial | Methods > Intervention procedure, 2nd and 3rd paragraphs | about 10-hour session days at the University of Arizona research centre; two trained facilitators |
| cl_psi_ocd_trial | Results > Safety and tolerability > Clinical laboratory assessments, 1st paragraph | no significant change in blood count or metabolic panel |
| cl_psi_ocd_trial | Funding note (after the Conclusion) | the Usona Institute gave the psilocybin free of charge |
| cl_mdma_party_risk | Discussion > Non-fatal incidents, 2nd and 3rd paragraphs | risk conditions, high-dose pills (effect on incident rate unclear), variable MDMA content |
| cl_kra_metabolic_syndrome | Declarations > Funding statement; Declaration of interests statement | funders; no conflict of interest |

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_psi_ocd_trial | 10 | 4 |
| cl_gen_researchers_drug_use | 4 | 0 |
| cl_mdma_party_risk | 6 | 1 (and anchor 6's hedge restored) |
| cl_psi_canada_dispensaries | 4 | 0 |
| cl_kra_metabolic_syndrome | 4 | 1 |
| **Total** | **28** | **6** |

Most common: a harm or difference the paper reports left out (tiredness and dizziness; the ecstasy risk conditions; higher diastolic pressure;
the stimulant warning beside the mixing caveat), and "less often" for a smaller share of people (four places in the kratom answer, one in the OCD
answer). Most serious: the ecstasy plain and how-point gave the authors' caveat that mixing "does not necessarily" do more harm without their
warning that stimulants may make ecstasy substantially more toxic; and the drug researchers' "Few were open about it", when about 6 in 10 had told a colleague.
