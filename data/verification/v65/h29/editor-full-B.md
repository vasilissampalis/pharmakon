# h29 editor's full read, group B, 18 December 2026

Six answers (writers 1303 and 1304), each read in full against its paper's PMC full text (`v65-scratch/h29/text/<reference>/pmc.txt`;
for kimmel_2022 also `pubmed_abstract.txt`): statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every
myth-or-fact card. Fixes applied by `scripts/editor/apply_h29_B.py` (every replacement must match once, or nothing is written). No checked
anchor's text or locator was changed. No quotation in any line or card, none over 15 words anywhere. No amount, dose, number of doses or
how-to-take in any question, line or card (the LSD trial's dose and 12 doses stay in the statement only, as study conditions; the opioid
dose bands of Wiese and de Vries appear nowhere). weiner_2020 points to the site's emergency page and gives no emergency steps. kimmel_2022:
every figure used is the published abstract's (PubMed), the erratum still unread; the star rating and "the majority on medication" come from
the manuscript text without figures.

## cl_opi_infections_pneumococcal (w1303; Wiese 2018), 0.2.0 → 0.2.1

1. **short, plain, card why: "25 in 100 people with a serious bacterial infection were on prescribed opioids", with no denominator (the
   most serious here).** The cohort was TennCare enrollees with at least one filled opioid prescription (Methods > Study Cohort, 1st
   paragraph); 25.2% against 14.4% are shares within that group, not of everyone with the infection. Fix, short: "Yes, a link: in one US
   study of people ever prescribed opioids, 25 in 100 with a serious bacterial infection were taking them, against 14 in 100 without it."
   (29 words); plain: "among people who had filled an opioid prescription at some point"; card why: "Among people who had been prescribed opioids at
   some point, 25 in 100 were, against 14 in 100."
2. **statement: a hidden factor would be needed "to explain the whole link".** The paper: such a factor would explain "the observed lower
   confidence interval bound of the aOR (1.36)" (Results > Sensitivity analyses, 2nd paragraph). Fix: "to explain away even the lower end of
   the link's confidence interval (1.36)".

Every figure stands (1,233 / 24,399; 221,096; 73.9% = 911; 25.2 / 14.4%; 1.62 (1.36–1.92); 1.87; 1.58; 1.54; 1.94; 2.44 with 21 cases; 1.61;
1.56; 1.51 (0.66–3.45); OR 2 / >35%, 2.5 / 3.5 / 5.5; 39% and 38% second-hand; 5–7 / 20 / 22% second-hand). Dose results are left out as the
answer says. But, how, rate and the second card stand.

## cl_opi_testosterone (w1303; de Vries 2020, Coluzzi 2018), 0.2.1 → 0.2.2

1. **plain, how[2], statement: low cortisol in "15 to 24 in 100" with no comparison and no sign that studies disagreed.** Results >
   Hypothalamic–pituitary–adrenal axis, 1st paragraph: of 21 studies, 9 found an inhibitory effect, 4 a stimulatory one and 8 no effect;
   in one of the two insulin tolerance test studies behind the 24%, "inadequate cortisol peaks 22% (n = 4) of the control subjects" against
   33% and 50% on opioids; the two largest studies found lower cortisol than in controls. Fix: statement adds all three; plain "though
   studies of it disagreed and in one small study about 1 in 5 people not on opioids also tested low"; how[2] the same. New anchor [15].
2. **how[0] and card (prescription-opioids, 3) why: the 36%–100% range "depending on the test and cut-off used".** de Vries gives the range
   without a cause and says only that tests and definitions differed (Discussion > Strengths and limitations, 2nd paragraph); "depending on
   the threshold" is Coluzzi's account of its own 19–86%. Fix: "and studies used different tests and cut-offs" / "Studies used different
   tests and cut-offs."
3. **statement and plain: the symptom data without their hedge (minor).** de Vries: "Regarding symptomatology, the results were limited.
   One study found no correlation between sexual dysfunction and opioid use" (Male hypothalamo–pituitary–gonadal axis, 1st paragraph).
   Fix: statement "Data on symptoms were limited, and one included study found no link …"; plain "(another found no link)".
4. **statement: 78% with sexual dysfunction without its context (minor).** Coluzzi (Clinical consequences > Sexual function, 2nd
   paragraph): in the same study 19% had androgen deficiency, and the review notes chronic pain itself affects sexual function (anchor
   [10]). Fix: both added.
5. **statement: "testosterone normalising within a month" (minor).** Coluzzi: "opioid withdrawal may normalize testosterone levels within
   1 month" (Management, 1st paragraph). Fix: "saying testosterone may normalise".

Every figure stands (52 studies, 22 low risk, 18,428; 21 / 9 / 4 study counts; 15 studies, 3,250, 99.5% = 3,234; 36–100%; 63% (55–70);
69% (50–85) in 7; 26.6 months (6–100); 27 studies 16,256; 205 (58% male; Table 1 207); 15% (6–28), 24% (16–33); 89% of 48; 23 of 24;
280 in 6 studies; Coluzzi 1969–2018, 19–86%, Table 2 13 studies 8–1,585 men, 19–100%; 17 studies 800 / 1,969; 120 men 78%). Short, but,
rate and the other three cards stand.

## cl_lsd_microdosing_adhd (w1303; Mueller 2025), 0.3.1 → 0.3.2

1. **how[1]: the larger improvement among those who believed they had LSD was "a gap not tested for chance" (minor).** The paper calls it
   "nominally larger" and says such associations "were explored" (Results > Blinding; Methods > Statistical Analysis > Secondary Efficacy
   Outcomes). Fix: "a gap the paper does not show to be more than chance."

Every figure stands (53 = 27 + 26 of 74 screened; 50 at Basel (93% in the text, 94% in Table 1); age 37; 22 women; AISRS 36; −7.1 (−10.1 to
−4.0), −8.9 (−12.0 to −5.8), 1.8, P = .80 one-sided, 1.8 (−2.5 to 6.2) two-sided; ASRS −12.6 both; CGI 16/23, 15/23; 37 of 46, 16 of 24,
21 of 22, 29 = 63%; 124 / 64 AEs, 23 / 8; 2 stopped; 7 dropped out). The harms (more side effects, two people stopping) are in the plain,
how and statement. Short, but, rate and both cards stand.

## cl_opi_after_overdose_year (w1304; Weiner 2020), 0.2.1: no change

Read in full; nothing to fix. Every figure stands (17,241; 11,557 = 67.0%; 635 = 5.5% (5.08–5.92); 130 = 1.1%; 29 = 0.25%; 20.5% and
4.6% of the 635; 22.4% of the first month's; 428 = 67.4%; 460 / 121 / 13 / 41; 310 / 146; median 39 (31–53) at 31 December 2015; 451 =
71.0%; 125 = 19.7%). No comparison group, deaths from any cause, one state and no fentanyl are in the but, plain and cards; the authors'
advice is marked untested; the plain points to the site's emergency page and gives no steps. Short, how, rate and all four cards stand.

## cl_bup_care_home_rejection (w1304; Kimmel 2022), 0.2.1 → 0.2.2

1. **q "care homes" and plain "nursing homes and rehab facilities": wider than the facilities studied (minor).** Only skilled or subacute
   nursing facilities were kept; acute rehabilitation facilities and rest homes were excluded (Methods > Cohort selection, 1st paragraph;
   anchor [1]). Fix: q and plain "Do nursing homes take people treated for opioid addiction like anyone else?".

Every figure is the published abstract's (8.2 / 6.6; 83.3 / 65.5%; aOR 2.2); the manuscript's interval (2.17, 1.71–2.76) and counts
(144 of 166 on medication) stay out while the erratum is unread. The authors' explanations and the word "discrimination" stand as theirs.
Short, but, how, rate and all five cards stand.

## cl_opi_sis_treatment_entry (w1304; DeBeck 2011), 0.2.1 → 0.2.2

1. **plain, how[0], statement, magnitude and two cards (general): the 57% and 23% given as shares of people who entered treatment or
   "said" they stopped (the most serious in this group).** They are cumulative incidences at 24 months from survival analysis, with people
   censored at their last follow-up (2. Methods > 2.3 Statistical Analyses, 1st paragraph; median 3 visits, Results 1st paragraph); the
   events actually seen were 261 entries into treatment among 621 and 95 stops among 902 (about 1 in 10, against "23 in 100 of everyone
   said"). Fix: statement and magnitude "by the study's estimate (cumulative incidence …)" with the counts seen; plain "The study estimated
   that within two years about 57 in 100 … would enter it, and about 23 in 100 would go at least six months without injecting (people were
   followed for different lengths of time; 261 entries into treatment and 95 stops were actually seen)"; how[0] the same without the
   counts; card general 0 "were estimated to enter", why "The study estimated about 57 in 100, allowing for people followed for different
   lengths of time."; card general 1 "were estimated to go", why "This is an estimate allowing for different lengths of follow-up, and
   stopping was by their own report." New anchor [8].
2. **short: "Many did move on." (minor).** Vague, and reads as people leaving injecting, while the finding is entry into treatment (and only
   95 of 902 were seen to stop). Fix: "Many entered addiction treatment. At one Vancouver site, weekly visitors did so at 1.33 times the
   rate of less frequent visitors, and treatment was linked with quitting injecting." (28 words).

Every figure stands (6,747 registered; 1,090; 188 = 17%; 902; 3,315; median 3 visits; 281 / 621; 1,234 observations; 2,162; 1.33
(1.04–1.72); 1.54 (1.13–2.08); 1.55; 0.59; 0.66; 1.57 (1.02–2.40); 1.85 (1.06–3.24)). But, rate and the two heroin cards stand.

## New anchors (status ai-located, for the next check)

- cl_opi_testosterone [15]: devries_2020, Results > Systematic review of all hypothalamus–pituitary–end organ axes > Hypothalamic–pituitary–
  adrenal axis, 1st paragraph, locate "inadequate cortisol peaks 22% (n = 4) of the control subjects": 21 studies, 9 inhibitory, 4
  stimulatory, 8 no effect; the two largest lower cortisol than controls; ITT study 22% of controls against 33% and 50%; 15% in the other.
- cl_opi_sis_treatment_entry [8]: debeck_2011, 2. METHODS > 2.3. Statistical Analyses, 1st paragraph, locate "participants who remained
  persistent active injectors were censored as of their last study follow-up": time zero at recruitment, event at the first report,
  censoring at the last follow-up or June 2006.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_opi_infections_pneumococcal | 2 | 25 in 100 given without the group measured (people ever prescribed opioids) |
| cl_opi_testosterone | 5 (3 minor) | low cortisol with no comparison and no word that studies disagreed (22% of controls in one ITT study) |
| cl_lsd_microdosing_adhd | 1 (minor) | "not tested for chance" where the paper says nominal and explored |
| cl_opi_after_overdose_year | 0 | |
| cl_bup_care_home_rejection | 1 (minor) | "care homes" / "rehab facilities", wider than the nursing facilities studied |
| cl_opi_sis_treatment_entry | 2 (1 minor) | estimated cumulative incidences (57%, 23%) given as shares who entered or said they stopped (95 of 902 seen) |

11 problems in 5 answers (6 minor); 2 new anchors; 5 answers bumped; 4 cards changed (1 pneumococcal, 1 testosterone, 2 supervised
injection site); 2 short answers changed (pneumococcal, supervised injection site); 1 question changed (care homes). No answer needs a
change of direction or certainty.

Checks: `scripts/editor/v65_anchorcheck.py` on v65_w1303.json and v65_w1304.json with `--text /home/claude/v65-scratch/h29/text`: new
anchors 1 + 1, 0 to fix (locate exact); with `--all` 35 + 24 anchors, 0 to fix. Schema (`schema/claim.schema.json`): 0 errors on all six.
`python3 -I scripts/validate.py`: 10 hard failures, all in cl_opi_naloxone_risk_compensation (data/claims/heroin.json, writer 1307's patch,
already at HEAD 21d893d2: reference and study card `doesimkins_2014` not yet merged); none in these files (the same 10 with HEAD plus only
this group's four files).
