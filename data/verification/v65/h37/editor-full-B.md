# h37 editor's full read, group B, 18 December 2026

I read three new answers in full against each paper's PMC full text (`v65-scratch/h37/text/<reference>/pmc.txt`): cl_gen_good_samaritan_arrest
(writer 1703; Hamilton 2021, Dickson-Gomez 2025), cl_ket_tusi_pink_cocaine and cl_opi_tapering_long_term_risk (writer 1704; Palamar 2025,
Vasquez-Rodriguez 2026, Fenton 2022), and the part writer 1703's patch and fix pass added this batch to the published answer
cl_opi_naloxone_risk_compensation (Elliott 2026: anchors 42 to 56, the statement, plain, population, exposure, comparator, outcome, magnitude and
reasoning sentences its changelog names, and its lines and cards, which were replaced in full this batch). For each I checked the statement,
population, exposure, comparator, outcome, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card. The fixes were applied by `scripts/editor/apply_h37_B.py`, which writes nothing unless every replacement matches exactly once;
in heroin.json it touched only cl_opi_naloxone_risk_compensation (patch bump), committed and pushed at once.

- 16 problems in 4 answers; two new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read B)". No checked anchor changed.
- Known point, palamar_2025's 41.2%: the statement follows the Results (tusi use among people who had used 2C drugs, 41.2% against 1.8%) and
  names the Discussion's contrary sentence; the 2C card says "far more likely to have used tusi too". Stands.
- No question, line or card names an amount, dose, timing, route or how-to-take. Fenton's dose bands (MME) stay only in the statement and
  magnitude as the study's conditions; no line gives advice to start, stop or change an opioid; suicide attempts and self-harm are named plainly as
  outcomes, with no method. The authors' advice of monitoring and support for two years stays only in the statement, as theirs. Tusi: mixing only as
  risk facts; the case series is said to be four cases. Deaths (Hamilton, Dickson-Gomez, Elliott): as the papers give them.
- At most one quotation per answer (Good Samaritan: 7 words; the others none), none over 15 words. Questions 12, 11, 8 and 11 words; short answers
  27, 29, 29 and 30 words.
- Checks: `v65_anchorcheck.py --all` on v65_w1703.json (26 anchors) and v65_w1704.json (30 anchors), 0 to fix; on cl_opi_naloxone_risk_compensation
  the 15 Elliott anchors pass (the older papers' anchors have no text in this round's folder, as before). Schema (`schema/claim.schema.json`,
  Draft 2020-12): 0 errors on all four answers. `validate.py`: 117 hard failures, all the known kind (patched answers pointing to this batch's study
  cards still in `_incoming`, among them sc_elliott_2026 for cl_opi_naloxone_risk_compensation).

## cl_gen_good_samaritan_arrest (w1703; Hamilton 2021, Dickson-Gomez 2025), 0.2.2 → 0.2.3

1. **Statement: the authors' caution on laws without a naloxone law dropped.** "Given the limits of this measure, this GSL-only finding should be
   interpreted cautiously" (Hamilton, Discussion ¶1). Fix: "and say this finding should be interpreted cautiously" (new anchor).
2. **Statement: the Len Bias law tied to the fear of a homicide charge.** The authors tie it to one participant's account of people jailed for years
   after someone died in their house: "it appears as if the participant may be referring to Wisconsin's Len Bias law" (Results > 1., ¶3; anchor 14).
   Fix: said as the paper says it.
3. **Statement: the man punished in jail, the reason left out.** He "ended up losing privileges after calling for help because he had also done some of
   the drugs" (Results > 2., ¶5; anchor 19). Fix: "because he had also used the drugs".
4. **how[3]: "Fear led some to wait to see if naloxone worked".** "Many participants reported administering naloxone and waiting to see if that revived
   their peers before calling 911 to avoid the risk of arrest" (Results > 4., ¶6; anchor 18). Fix: "Fear of arrest led many to wait ... and some to leave".
5. **Heroin card wider than measured.** "Laws shielding overdose callers from arrest were linked with fewer heroin and synthetic opioid deaths": the
   finding is for arrest-protection laws enacted with a naloxone access law (Results > Effects ¶1; anchor 4), and the why's "Death rates" did not say
   which. Fix: statement "passed with naloxone laws"; why "Heroin and synthetic opioid overdose death rates were 11% lower two years after such laws
   than without them".

Every figure stands against Hamilton's Abstract, Methods, Results and Discussion (45 and DC, 22/24, 36, 21 and 8, 2%; 3,190 and 3,109 counties, 49
states, 2013–2018; 0.97 (0.93–0.99), 0.93 (0.89–0.97), 1.05 (1.00–1.09), 0.90 (0.84–0.96; abstract 0.85–0.95), 0.89 (0.82–0.96); 0.84, 0.90, 0.71;
six states; two of three earlier studies null, one 15%) and Dickson-Gomez's (66, 33 women, 36 years; two counties, southeastern Wisconsin; 20 years;
a third of officers, six months, second-hand). The q, short, but, how[0]–[2], rate, grade and the other six cards stand.

## cl_opi_naloxone_risk_compensation (patch w1703: Elliott 2026 part only), 0.10.2 → 0.10.3

1. **Statement and magnitude: "months protected 1 to 10% of the time" with more overdoses.** The paper tests cut-offs: "only associated with higher
   overdose risk at the least consistent levels of use (i.e., ≥1–10%)" (Results > Degree of Protection ¶2; anchor 48), splits of at least 1% to at
   least 10% against less, whose protected side includes fully protected months. Fix: "splits at the lowest cut-offs (from any protection against
   none up to 10% or more against less)"; magnitude "higher only at the lowest cut-offs (1% to 10%), lower at cut-offs from 34%".
2. **Plain and "but": "months with just a little protection went with more risk than months with none".** What was measured is any protection against
   none (≥1% against 0%, Results ¶1; anchor 47); that the effect comes from nearly unprotected months is the authors' reading (Discussion ¶2; anchor
   51). Fix: plain "when months with any of that protection were compared with months with none, the protected months went with more risk-taking and
   overdoses, which the authors put down to counting nearly unprotected months as protected"; but "any protection at all against none went with more
   risk, which the authors put down to how months were counted".
3. **Fentanyl card's why: "only the least protected months were linked with more".** Same misreading of the cut-offs (anchor 48). Fix: "only splits
   at the very lowest levels of protection showed more".
4. **q: "Does carrying naloxone make people take more risks?"** The new cohort measured use with naloxone and a trusted person present, and shows that
   carrying is not protection (64.9% had a kit, 19.2% of use protected; anchor 46); the review measured being given naloxone. Fix: "Does having
   naloxone around make people take more risks with opioids?"

Every Elliott figure stands against the Abstract, Methods, Results, Discussion and Acknowledgments (422; 18 or older, 72 hours, five boroughs, up to 24
surveys, at least three; 27 behaviours, range 1–25; 47.5 years, 35.0%, 40.8%, 64.1%, 39.1%, 12.3%, 19.2%, 64.9%, 8.1 days, 17.3 of 24; ≥1% to ≥3%;
≥50%, >84%; ≥34%; ≥75%; 52.5/29.7, 52.5/36.8, 85.2/61.5, 18.5/6.3; race and ethnicity not gender; exploratory, not preregistered). The short, how[0]–[3],
rate and the other cards stand; the parts of the answer from Tse, Seal, McClellan, Doe-Simkins and Winograd were not in this read.

## cl_ket_tusi_pink_cocaine (w1704; Palamar 2025, Vasquez-Rodriguez 2026), 0.2.2 → 0.2.3

1. **how[1] and plain: "about 3 in 100 people entering New York dance-music nightclubs".** The 2.7% is weighted to "adults in the NYC EDM
   nightclub-attending population"; among the people surveyed at the door it was 6.8%, "driven by frequent nightclub attendees" (Results ¶2; Methods >
   Sample weights ¶1; anchor 2). Fix: "an estimated 3 in 100 adults who go to New York dance-music nightclubs said they had used tusi in the past year".
2. **Plain: "heart valves that had to be replaced".** All four had the mitral valve replaced and three had tricuspid annuloplasty, a repair (Case
   Presentation ¶10; anchor 10). Fix: "each had one valve replaced, and three had a second valve repaired".
3. **Ketamine card's why: the paper's own reason for "false" left implicit.** "Testing positive for two drugs does not necessarily mean that both drugs
   were used at the same time, but rather, they were used within the same day or two" (Discussion ¶4; anchor 7). Fix: "saliva shows only the last day
   or two, and two drugs found together need not have been taken at the same time".

Every figure stands against Palamar's Abstract, Introduction, Methods, Results, Discussion and Limitations (95%; 124 of 1,296 events; 1,465; 67.2%;
1,024, 69.9%; 2.7% (1.9–3.9), 6.8%, 16.6%; 7.0/1.5, 41.2/1.8; 5.10, 0.27, 0.30, 6.59, 3.44, 14.82 with their intervals; P 0.005, <0.001; 84, 65,
77.4%, 44, 67.7%, 18, 17; 48 hours) and Vasquez-Rodriguez's (four, 26/39/30/41; at least weekly, 6 months; severe MR 4 of 4, TR 3 of 4; ventilation;
replacement 4, annuloplasty 3; 5-HIAA in 2; one year; 96, 96, 88, 72, 52%). The q, short, but, how[0], how[2], how[3], rate, grade and the other
seven cards stand.

## cl_opi_tapering_long_term_risk (w1704; Fenton 2022), 0.2.2 → 0.2.3

1. **Statement, plain and how[0]: the first year after tapering left without its finding.** The answer leaves out months 1 to 12 "so that short-term
   effects could wash out", which can read as a safe year; the authors' own earlier report on the same cohort found that "opioid dose tapering was
   associated with higher rates of overdose and mental health crisis during a 1-year follow-up period" (Introduction ¶3). Fix: added, as their
   earlier report, second-hand (new anchor).
2. **Statement and outcome: the overdose-or-withdrawal outcome narrower than defined.** It counted "any drug overdose, alcohol intoxication, or drug
   withdrawal" (Methods > Outcomes ¶1; anchor 2). Fix: the definition added to the statement and outcome.
3. **q and plain: "a pain patient's" opioids, people on opioids "for pain".** The cohort is adults on stable long-term opioid doses (50 MME or more),
   without cancer, hospice or palliative care; it is not defined by pain (Methods > Design and Participants ¶1; anchor 0). Fix: q "Is cutting down
   someone's long-term prescription opioids always the safe choice?"; plain "on steady long-term prescribed opioids".
4. **how[2]: "no level of cut went with fewer emergencies than before".** The paper: "no achieved tapered dose was associated with significantly
   reduced posttaper rates" (Discussion ¶2; anchor 7); for stopping, overdose 0.86 (0.62–1.20). Fix: "clearly fewer".

Every figure stands against the Abstract, Methods, Results, Tables 1 to 3, Discussion and Conclusions (50 MME, 10%, 15%, 60-day windows; 2008–2017;
30,255 and 28,018; 21,515, 71.1%, 19,377; 56.9, 53.8%, 38.2%; 0.61, 39%; 15.2/23.3/31.9/24.9/4.7%; 9.1 months; 888/25,142, 880/16,257, 3.5/5.4,
1.57 (1.42–1.74); 505, 455, 2.0/2.8, 1.40 (1.22–1.61); 747, 714, 3.0/4.4, 1.52 (1.35–1.71); Table 3 rows; 1.56/1.57; 67–84%, 55–100%; 2019; 2 years);
the erratum (PMID 35838678) concerns an author's name only. The short, but, how[1], how[3], rate, grade and both cards stand.

## New anchors (2)

| Answer | Reference | Locator | Locate words |
|---|---|---|---|
| cl_gen_good_samaritan_arrest | hamilton_2021 | Discussion, 1st paragraph | this GSL-only finding should be interpreted cautiously |
| cl_opi_tapering_long_term_risk | fenton_2022 | Introduction, 3rd paragraph | opioid dose tapering was associated with higher rates of overdose and mental health crisis |

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_gen_good_samaritan_arrest | 5 | 1 |
| cl_opi_naloxone_risk_compensation (Elliott part) | 4 | 0 |
| cl_ket_tusi_pink_cocaine | 3 | 0 |
| cl_opi_tapering_long_term_risk | 4 | 1 |
| **Total** | **16** | **2** |

Most serious: in the naloxone answer, the authors' reading (that the higher risk comes from nearly unprotected months) stated as a finding in the plain
and "but", and the overdose cut-offs read as "months protected 1 to 10% of the time"; in the tapering answer, the first year left out without the
authors' own finding of higher rates in it. Most often: a group or comparison named other than the one measured (people at the door for the
nightclub-attending population; pain patients; carrying for protected use; "a little" protection for any protection).
