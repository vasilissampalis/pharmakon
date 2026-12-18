# h32 editor's full read, group D, 18 December 2026

I read six new answers in full against each paper's PMC full text (`v65-scratch/h32/text/<reference>/pmc.txt`): three from writer 1457 and three from
writer 1458. For each answer I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card. I applied the fixes with `scripts/editor/apply_h32_D.py`. That script writes nothing unless every replacement matches exactly once.

- No checked anchor's extracted text, page or locator was changed. No new anchor was needed: every fix narrows a line to what an existing anchor carries.
- No answer quotes more than 15 words, and none has more than one quotation (only Lundgren's "61% less likely").
- No amount, dose, timing or how-to-take appears in any question, line or card. The amounts in the statements (Hansen's vodka, Coupland's exposure
  category) are the studies' conditions.
- No answer gives advice to start, stop or change a medicine; the doctor sentences stand only in the statements' limits.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_benzo_empower_older_stop (w1457; Martin & Tannenbaum 2017), 0.1.2 → 0.1.3

1. **Statement, plain and how[1]: the withdrawal figure read as a share of those who stopped.** The lines said "About 12 in 100 had withdrawal symptoms while
   stopping". Table 2 gives 31 of all 261 (11.9%), everyone who received the booklet, whether or not they stopped or cut down. Withdrawal was asked of everyone
   at 6 weeks and 6 months (Design & methods > Data collection ¶1; anchors 3 and 6). The paper gives no share among the 92 who stopped or the 120 who stopped or
   cut down, and that share could be more than twice as high. Fix: "Withdrawal symptoms were reported by 31 of all 261 (11.9%), a share of everyone who got the
   booklet, whether or not they stopped or cut down; the paper does not give the share among those who did" (statement). The plain and how[1] say the same in
   plain words.
2. **Statement (minor): "35 in 100, editors' calculation".** Table 2 prints 92 (35.2). Fix: "(35.2%)".

Every figure stands, checked against Tables 1 and 2:
- 303 recruited and 261 analysed; ages 65 to 95, mean 74.4; 187 women (71.6%); about 10 medicines; 10.7 years of use.
- Earlier attempts: 45.6% tried and 15.7% succeeded. Mild cognitive impairment: 122 (46.7%).
- Stopping: 39 (32.0%, 24.4 to 40.7) against 53 (38.1%, 30.5 to 46.4), adjusted OR 0.79 (0.45 to 1.38). Dose reduction: 28 (16 and 12).
- Stopping or cutting down: 55 (45.1%) against 65 (46.8%), 1.07 (0.62 to 1.83). Process outcomes: 61.5/59.0, 54.9/57.6, 55.7/54.7; 39.1% and 21.1%.
- The main trial's 27% is second-hand, and the power for a 15-point difference is the paper's.

The missing comparison group, the exclusion of possible dementia and the low average amounts are kept. The q, short, but, how[0], how[2], rate and both cards stand.

## cl_gen_immigrant_drug_deaths (w1457; Lundgren et al. 2019), 0.1.1 → 0.1.2

1. **Short, how[1] and both cards: the comparison group was "Swedish-born people".** The reference group is people born in Sweden whose parents were both born
   in Sweden (Methods > Key Independent Variable ¶1; Tables 2 to 4; anchor 2). Swedish-born people with a parent from abroad are separate groups with different
   figures. For example, 3.5% of those with a Nordic-born parent died a drug-related death, and 1.1% of those with a parent from outside the Nordic countries
   died an alcohol-related death. Fix: "Swedish-born people with Swedish-born parents". The short answer was reworded to fit in 29 words.
2. **how[0]: the adjustment hedge was dropped for the second generation.** The line said that people born in Sweden with a parent from outside the Nordic
   countries "also had under half the rate". That is the adjusted hazard ratio, 0.46 (Table 4). Before adjustment, their share was the same as the reference
   group's (2.5% against 2.5%, crude HR 1.11; Table 2; anchor 4). Fix: "...but only once the same differences were allowed for; before that, their share was
   the same, 2.5 in 100."
3. **Plain (minor): "well under half the rate".** The hazard ratio is 0.39 (0.23 to 0.69). Fix: "under half", as in the short answer.
4. **Statement (minor): "about 40 in 100 of all such assessments".** The paper says about 40% "of individuals who completed an ASI baseline interview"
   (Methods > Sample ¶3; anchor 1). Fix: "of all people given this assessment".

Every figure stands, checked against Tables 1 to 4:
- 15 012 people; 71% men; mean age 38.9. Groups: 67, 4.6, 12.2, 7.7 and 8.5%.
- Adjusted drug-related death: 0.39, 0.46, 1.76 (0.98 to 3.16, flagged: marked P < .05 although the interval includes 1) and 0.94.
- Crude drug-related death: 2.5/1.9/2.5/3.5/2.5% (HRs 0.79, 0.82, 1.37, 1.11).
- Alcohol-related death: 3.32/6.14/1.09%; adjusted 1.34 and 0.52.

The authors' reasons for the Nordic-born result are kept as theirs, untested, and their warning against comparing countries is kept. The q, but, how[2], rate and
the cards' verdicts and whys stand.

## cl_gen_anticholinergic_dementia (w1457; Coupland et al. 2019), 0.1.2 → 0.1.3

1. **Short: "Possibly." answered the question beside the point, and "with the most prescriptions" misread the measure.** The question asks whether these pills
   are linked to dementia. The study found a link (adjusted OR 1.49, 1.44 to 1.54; anchor 4). What it cannot show is a cause (Discussion ¶2; anchor 7).
   The exposure is the total amount prescribed (standardised daily doses), not the number of prescriptions (Methods > Exposures ¶3). Fix: "Linked, yes; cause
   unproven. In England, people 55 and older prescribed the most strongly anticholinergic medicines had about 1.5 times the odds of dementia of people
   prescribed none." (28 words.)

Every figure stands, checked against Tables 1, 3, 4 and 5 and the Results:
- 58 769 cases and 225 574 controls; mean age 82.4; 63.1% women; 56.6 and 51.0% with any prescription; 16.7 and 12.2% in the top category.
- Adjusted ORs from lowest to highest category: 1.06, 1.17, 1.36 and 1.49. Later windows: 1.46 and 1.44.
- By type: 1.29, 1.52, 1.70, 1.65 and 1.39; antihistamines 1.14 (0.98 to 1.34); antipsychotics in the 5-to-20-year window 1.23 (0.93 to 1.62).
- Under 80, 1.81 against 1.35; vascular dementia 1.68 against Alzheimer disease 1.37. Attributable fraction 10.3%, given as "if causal".

The significance bar of P < .01 is stated. The grade's dose-response upgrade of evidence rated down for bias gives the strict reading (very low), as METHODS §6.3
asks; I left it. The plain, but, how-points, rate and both cards stand.

## cl_alc_feet_vodka (w1458; Hansen et al. 2010), 0.2.1, no change

No problem found. Every fact stands, checked against the abstract, Methods, Results, table, Discussion and notes:
- Three authors (two men and one woman, median age 32, 31 to 35), open-label, with no control group.
- Plasma ethanol stayed below 2.2 mmol/L throughout the three hours; the symptom ratings changed by no significant amount.
- The rise at the start is "probably due to the setup". Strong drinks and ulcers are the authors' untested possibilities, and the funding note is reported.
"Suggest" is kept, and a level below detection is not called zero. The question, short, how-points, but, rate and card carry only this.

## cl_nic_video_game_marketing (w1458; McDaniel & Forsyth 2019), 0.1.2, no change

No problem found. Every figure and date stands, checked against Methods and Results:
- 293 documents (1980 to 2008), from an archive of nearly 15 million; RJR's 1980 tournament test.
- Bar nights: $712,652 for 24 simulators; 104,400 attendees, 13,100 names (78% new); 36% of surveyed young men more favourable to KOOL.
- At home: Doral CD-ROMs aimed at ages 21 to 35 (1999); KOOL Mixx (2004) and the attorneys general's suit; Camel Casino's 591,542 visits (2007 to 2008).
- Lorillard's teen website (December 1999): nearly 600,000 visitors in its first year.
The harm to smoking is marked second-hand. "No evidence of paid placement" carries the authors' warning that documents may be missing, and card 2's why says so.

## cl_gen_welfare_payday_timing (w1458; Richardson et al. 2021), 0.2.2 → 0.2.3

1. **Plain: "in the one trial that tested it" spoke for all research.** The paper says only that, "to the best of our knowledge", it is the first such
   experimental study (Discussion ¶2), and no anchor carries that. Fix: "in one trial that tested it".
2. **Short (minor): "one group was likelier to report violence".** That could be read as violence the participants did. The outcome is exposure to violence:
   being robbed, threatened, attacked and so on (Methods > Outcomes ¶3; anchor 9). Perpetration is reported elsewhere. Fix: "...was likelier to report robbery,
   threats or attacks" (30 words).

Every figure stands, checked against the Abstract and the Results:
- 194 people (45, 72 and 77), randomised from October 2015 to January 2019; 26 completed the intervention and 89 part of it; recruitment stopped at 194 of 400.
- Payday rises, government payday: 0.38 and 0.44. Each person's own payday: 0.50 and 0.49.
- How often drugs were used: 0.46 and 0.54. How much: 0.40 and 0.48. Exposure to violence: 2.71 (1.06 to 6.91).
- 51 people with a severe or life-threatening adverse event; six deaths, none attributed directly to the intervention.
The authors' "standing out" reading is kept as untested, and "not eliminated" is kept. The but, how-points, rate and both cards stand.

## New anchors

None.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_benzo_empower_older_stop | 2 (1 minor) | the withdrawal share (31 of all 261) read as a share of those who stopped, which the paper does not give |
| cl_gen_immigrant_drug_deaths | 4 (2 minor) | the comparison group widened to all Swedish-born people; the adjusted-only lower rate for the second generation stated without its hedge |
| cl_gen_anticholinergic_dementia | 1 | short answer "Possibly" beside the question (a link was found; the cause is what is unshown); "most prescriptions" for most prescribed |
| cl_alc_feet_vodka | 0 | none |
| cl_nic_video_game_marketing | 0 | none |
| cl_gen_welfare_payday_timing | 2 (1 minor) | one trial called "the one trial that tested it" |

There were 9 problems in 4 answers (4 of them minor). No new anchor was added, and no checked anchor changed. No certainty, status, direction or number changed.

Changed lines:
- 3 short answers: Lundgren, Coupland and Richardson.
- 3 how-points: Martin how[1]; Lundgren how[0] and how[1].
- 2 cards: Lundgren general 1 and 2.

Checks:
- `scripts/editor/v65_anchorcheck.py` with `--text /home/claude/v65-scratch/h32/text --all`: 32 anchors in v65_w1457.json and 35 in v65_w1458.json, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 13 hard failures. All are the known one, cl_ghb_drink_spiking pointing to sc_dalaker_2024 (a card in _incoming, merged at
  publishing). None comes from this read.
