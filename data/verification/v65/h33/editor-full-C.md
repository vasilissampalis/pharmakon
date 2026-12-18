# h33 editor's full read, group C, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h33/text/<reference>/pmc.txt`): two from writer 1505 and three
from writer 1506. I also read the part of `cl_gen_incarceration_overdose_deaths` (data/claims/general.json) that writer 1505's patch added this batch
(Kajeepeta et al. 2021: its anchors, the statement's new sentences, and the lines and card it added). For each I checked the statement, plain,
magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h33_C.py`, which writes nothing unless every replacement matches exactly once.

- Two new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read C)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card. The nicotine contents in Donny et al. stay in the statement only, as the trial's conditions.
- No answer gives advice to start, stop or change a medicine (naloxone is reported as what pharmacies said); the suicide finding in the county study is stated with no method and no amount.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_opi_naloxone_otc_pharmacies (w1505; Eldridge 2026, Marley 2024), 0.2.2 → 0.2.3

1. **Plain: "Since 2023, naloxone ... can be sold in the US without a prescription."** The FDA approved one product, a naloxone nasal spray (Eldridge
   Abstract, Importance; Marley Introduction ¶5). Fix: "a naloxone nasal spray can be sold ..., (naloxone is the medicine that reverses ...)".
2. **Statement limits: "North Carolina may differ from other states".** The authors name the one-state limit but add that earlier studies found North
   Carolina's access and prices "similar to that of other states" (Marley Limitations ¶1; anchor 14). Fix: the one-state limit with the authors' note.
3. **Statement: "60 of the 93 ... kept it behind the counter".** It is what staff "communicated" by phone (Marley Naloxone Availability ¶2). Fix: "said it was kept".
4. **Plain and how[1]: independents "less likely ... to have it".** The outcome is same-day availability without a prescription, not stocking. Fix: "to offer it that day".

Every figure stands against both papers' Results and Tables (1,108; 61.40, 57.34 to 65.46; 38.60; 19.73; 58.14, 31.74, 8.99; 45.84, 3.87, 0.06; $52.07;
ORs 0.53, 0.23, 0.09, 1.13 and the Table rows; 192, 97, 87; 81 and 111; 77/97, 26/87; 60/93; $90.93/$62.67 and $90.43/$62.94; $77.59, $57.74;
$53.58, $88.67, $65.43). The shared author (K. L. Egan) stands in the Crossref records. The short answer, but, rate and all six cards stand.

## cl_gen_police_diversion_ethnicity (w1505; Mills 2026), 0.1.3 → 0.1.4

1. **Short answer: "No, in England."** One study of 15 forces (38% of England's population), not all England. Fix: "Not in 15 English police forces: people
   recorded as Black were less likely than people recorded as White to be offered diversion, the route meant to avoid a criminal record." (30 words)
2. **Cannabis card (true, "only about 1 in 4 cases were offered diversion"): its why did not say that some forces had no scheme.** The Discussion compares
   "forces with diversion schemes" with "forces without diversion schemes" (¶8; anchor 5), so 26.3 in 100 is a share across both. Fix: the why adds "Not every
   police force studied had a diversion scheme."; the statement says so after the 26.3 and 70.7.
3. **Statement limits: imputation "assumes it is predictable from the recorded details".** The paper: it "assumes that missingness is at random conditional on
   the variables included" (Statistical Analysis ¶3; anchor 6). Fix: "assumes whether it is missing depends only on details that were recorded".
4. **Plain: "people caught with small amounts of drugs".** The paper gives no amount; the offence is possession, quantity judged "for personal use" by officers
   (Outcomes ¶5). Fix: "caught with drugs for their own use".

Every figure stands against Tables 1, 3 and 4 and the Results (32,758; 30,234; 15 forces, 21.8 million, 38%; 70.6; 8614, 26.3; 23,147, 70.7; 3727, 11.4;
0.75, 1.25, 0.86, 0.97; 0.76, 0.69 and 0.75, 0.70; 0.81, 0.77, 1.08, 0.98; 1747, 5.9 and 3568, 13.1). The but, how-points, rate and the other three cards stand.

## cl_nic_menthol_ban_black_market (w1506; Chung-Hall 2022 and 2024), 0.1.2 → 0.1.3

1. **Statement limits: a limit the authors name was left out.** The post-ban survey asked about quit attempts "in the last 18 months", so "some respondents may
   have reported quit attempts ... before menthol bans came into effect" (2022 Discussion ¶8). The answer leans on the quit-attempt result. Fix: added; new anchor.
2. **Statement limits: "so a bigger market may behave differently" stood as if the authors' reading.** The authors say the opposite: benefits "likely to be even
   greater in countries such as the USA" (2022 Discussion ¶7). Fix: "(editors' note; the authors expect the benefits of a ban to be even greater there)"; new anchor.
3. **Plain: "had quit two years later".** The surveys ran July to November 2016 and February to July 2018. Fix: "by the 2018 survey".

Every figure stands against both papers (138, 1,098; 59.1, 19.5, 21.5; 84.9, 1.1, 14.0; 1.72, 0.98 to 3.01; 36 and 38 (the two papers differ; the answer
uses percentages); 19, 9.0; 17, 10.5; 13, 7.9; 4, 2.6; 54.7, 31.0; 9, 51.2; 1,024, 9.1/8.7, p=0.69; 1,086, 9.7/9.2, p=0.56; 58.7/49.0, 1.61; 12.1/5.9,
2.30; 21.0/11.6, 2.21; about 38% and 2%, 35% and 5%). The short answer, but, how-points, rate and both cards stand.

## cl_nic_plain_packs_illicit (w1506; Scollo 2015), 0.1.2 → 0.1.3

1. **Statement, plain and short answer: "not followed by a rise", "No rise was seen", "No rise was found".** One counted kind, international brands at
   suspiciously low prices, went from under 0.1% to 0.2% (OR 3.49, 0.66 to 18.35; Table 1): not significant, with a wide interval, which the grade note itself
   words "as no detectable rise ... not as 'no change'". Fix: "a detectable rise" (statement), "No clear rise" (plain), short answer "No clear rise. In an
   Australian phone survey of 8,679 smokers, the illicit kinds counted stayed rare after plain packs; loose 'chop-chop' stayed at 3 to 4 in 100 smokers." (30 words)

Every figure stands against Tables 1 and 2 and the Results (8,679; 2193, 765, 5721; 6395, 6268; 0.2/<0.1, 0.24; <0.1/0.2, 3.49; 0.1/<0.1, 0.24; 0.92, 1.63;
8480; 3.7/3.0, 0.79; 3.2/2.1, 0.63; 12.5% tax rise, 0.87 and 0.94, p=0.042; 2.6%; 0.1%, 1.8% to 0.6%). The but, how-points, rate and both cards stand.

## cl_nic_very_low_nicotine_cigarettes (w1506; Donny 2015), 0.1.2 → 0.1.3

1. **Statement and how[2]: the quit-attempt result given without its limits.** It held only against usual-nicotine research cigarettes: "no significant
   differences in attempts were observed in comparisons with the group of participants assigned to their usual brand", the other reduced groups did not differ,
   and 81% answered the follow-up (Cigarette Use ¶3; anchor 6). Fix: all three added to the statement; how[2] adds "but not clearly more than people on their own brand."
2. **Plain and how[1]: "puff size did not go up".** The trial measured total puff volume from one cigarette in the lab (Assessments of Exposure ¶2; Abstract).
   Fix: "the total volume of their puffs".
3. **Statement limits: the authors' note that people on reduced-nicotine cigarettes "estimated lower nicotine levels" (Discussion ¶2; anchor 12) was left out**,
   though it bears on a double-blind trial's self-reports. Fix: added to the limits.

Every figure stands against the Abstract and Results (840, 839, 780, over 92%; 16.5, 16.3, 14.9 against 22.2 and 21.3, P<0.001; 20.8; 23 to 30%; 73 to 81% against
57%; 24 to 35% against 15%; 34.7% against 17%, P=0.005; NNAL P=0.02 and 0.009 against 0.0125; 76%; 116 ppm). Certainty moderate stands (high, one level down
for indirectness). The short answer, but, rate and both cards stand.

## cl_gen_incarceration_overdose_deaths (general.json; only the part added by writer 1505's patch: Kajeepeta 2021), 0.3.2 → 0.3.3

1. **Statement, plain, grade reasoning, how[2] and a general card: deaths "among everyone in the county" / "among everyone living there" / "among all residents".**
   The study counted deaths of residents younger than 75 only (Abstract, Methods; Exposures and outcomes ¶2; anchor 8). Fix: "among the county's residents
   younger than 75", "among people under 75 living there", "among residents under 75" in each place.
2. **Statement: the bounds from the withheld counts were given for substance-use deaths only, though the statement also gives the suicide rise.** The paper:
   suicide 1.3% and 4.3% (Results ¶5; anchor 11). Fix: added.
3. **Statement: "funded by the US National Institute on Drug Abuse".** The paper: "supported in part" (anchor 16). Fix: "supported in part by".

No method and no amount of suicide appears anywhere. Every Kajeepeta figure stands against the Abstract and Results (1,094, 36%, 33,882; 1.026, 1.020 to 1.032;
1.025, 1.020 to 1.029; 6.5%, 4.9%; 1.010 to 1.021; 1.3% and 7.3%). "Mostly larger and non-rural" stands: the authors write "larger, predominantly non-rural
counties" (Discussion ¶1). The but, rate, how[3] and the other card stand.

## New anchors

- chunghall_2022, Discussion, 8th paragraph: some quit attempts reported over the last 18 months may predate the menthol bans (qualifies).
- chunghall_2022, Discussion, 7th paragraph: the authors expect the benefits of a menthol ban to be even greater in countries such as the USA (qualifies).

## Counts

18 problems in 6 answers: naloxone 4, police diversion 4, menthol 3, plain packs 1 (in three places), very low nicotine 3, incarceration (Kajeepeta part) 3.
Two new anchors; no checked anchor changed. No certainty, status or direction changed. Changed lines: 2 short answers (police diversion, plain packs) and
5 how-points (naloxone how[1]; very low nicotine how[1], how[2]; incarceration how[2]). Changed cards: 2 (police cannabis 1 why; incarceration general 2 statement).

Most serious: the county study's deaths stated as "among everyone" when only residents under 75 were counted (five places), and the very-low-nicotine quit-attempt
result given without saying it did not hold against people's own brand; then the menthol answer's missing limit that quit attempts may predate the bans.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1505.json and v65_w1506.json with `--text /home/claude/v65-scratch/h33/text`: 0 and 2 anchors to check (the two new), 0 to fix.
  On general.json: no new anchor there (the 2 it flags to fix are another answer's, cl_gen_gabapentinoids, not touched).
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 9 hard failures, all the known one ("cl_gen_incarceration_overdose_deaths points to unknown study card sc_kajeepeta_2021",
  one per kajeepeta_2021 anchor; the card sits in `_incoming` and is merged at publishing).
