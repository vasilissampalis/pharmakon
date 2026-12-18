# h33 editor's full read, group D, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h33/text/<reference>/pmc.txt`): three from writer 1507 and two
from writer 1508. For each I checked the statement, population, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how,
rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h33_D.py`, which writes nothing unless every replacement matches
exactly once.

- Two new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read D)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation (only d'Abbs: "magic bullet").
- No drug amount, dose, timing or how-to-take appears in any question, line or card. Huedo-Medina's dose findings stay in the statement only, as a study condition.
- Varenicline: findings only; no method, no amount, no advice to start or stop a medicine. Z-drugs are named as a class apart from benzodiazepines.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_inh_low_aromatic_fuel (w1507; d'Abbs, Shaw & Field 2017), 0.3.1 → 0.3.2

1. **Plain: "Some people said young people moved to cannabis or alcohol instead, but cannabis use had been rising before the fall".** The paper: fieldworkers
   were told the fall "appeared to have led to an increase in use of cannabis, alcohol, or other drugs" (Results ¶12), not that young people moved; and
   "In many communities, the growth in cannabis use preceded the decline" (hedge dropped). Fix: "In some communities, people said the fall in sniffing seemed
   to bring more cannabis, alcohol or other drug use, but in many communities cannabis use had been rising before sniffing fell".
2. **Statement: "sniffing is linked to sudden death and to damage to the brain, kidneys ...".** The second-hand list is for volatile substance use in general,
   and names "neurological and cognitive impairments, including learning and memory impairment" (Background ¶5; anchor 7), not brain damage. Fix: "sniffing
   fumes (volatile substances) is linked to sudden death, to problems with learning and memory, and to damage to the kidneys, liver, heart and lungs".
3. **Statement: alcohol "reported ... less often".** A share of communities (6 of 18 against 15 of 23; Table 5), not how often. Fix: "fewer of them reported".
4. **Statement: the 5–9 count "too small to interpret with confidence".** The paper: "caution in interpreting the figures is appropriate" (Results ¶1). Fix:
   "numbers so small that the authors call for caution in reading them".
5. **Statement: "the 40 communities with age data".** Table 2 covers 40 communities; the paper does not say why. Fix: "40 of the communities (the paper's
   table of ages and frequency)". (minor)
6. **Population: "15 of them ... with comparable counts from 2005–06".** 17 had comparable counts; 15 of those stocked LAF throughout (Methods ¶11, Results ¶4). Fixed. (minor)

Every figure stands against Results ¶1–17 and Tables 2 to 5 (289, 204, 29.4%; 18, 15, 8; 79.3%, 77.5%; 4 to 8; 73 to 35; 51 to 54; 142 to 106; 28, 8, 3, 2;
3.9, 11.2, p = 0.51; 5.6, 11.0, p = 0.37; 0.94, 0.93; 141.6 to 5.5, 96%, p < 0.05; 3.7 to 5.5, p = 0.69; 604, 265, 93, 66; 26 of 31; 21; 14 of 41; RR 1.02,
0.98, 0.51, p = 0.06; 30% of 20 to 51.3% of 41; 63 and 37 deaths). The short answer, but, how-points, rate and both cards stand.

## cl_gen_river_pollution (w1507; Wilkinson et al. 2022), 0.3.1 → 0.3.2

1. **Statement, plain and how[0]: cotinine "formed from nicotine" / "a breakdown product of nicotine".** The paper names it only "metabolite of a stimulant and
   lifestyle compound" (Detection Frequencies ¶1). Fix: "cotinine, a breakdown product of a stimulant" (statement: "which the paper describes as ...").
2. **Plain: "found medicines in the water in every place it looked except two".** After "1,052 spots", this reads as every site; the exceptions are 2 of 137
   campaigns (Cumulative Concentrations ¶1), and compounds include caffeine and nicotine. Fix: "found medicines or everyday drugs in the water in every area it
   sampled except two".
3. **Statement, plain, how[0] and the nicotine card: "found on every continent, Antarctica included" without its base.** Antarctica had 2 sampling sites (Global
   Reach ¶1), which is why only 4 compounds count as found everywhere. Fix: the 2 sites added beside it in each place. New anchor.
4. **Nicotine card's why: "were found everywhere" and "Prescription medicines such as several antidepressants and temazepam".** They were found on every continent,
   not everywhere, and the paper does not call the 14 prescription medicines. Fix: "were found on every continent, Antarctica included, where only 2 sites were
   sampled. Medicines such as several antidepressants and temazepam ...".
5. **Statement, plain and how[3]: sites "through towns and cities".** The paper: "a populated area (village, town, or city)" (Materials and Methods ¶1). Fix:
   "along rivers through villages, towns and cities". (minor)
6. **But: "from one sample per site".** Each site was "duplicate sampled one time" (Materials and Methods ¶2). Fix: "from a single sampling of each site". (minor)
7. **Magnitude: "paracetamol, 227 µg/L, at one site in La Paz" had no anchor.** New anchor (Detection Frequencies ¶5).

Every other figure stands (1,052; 258; 104; 137; 61; 53; 4 and 14; 62%; over 50%; 270 of 1,052, 25.7%; 140; 9 of 13; 64; 34; 17 and 3 sites; F = 14.2,
P < 0.001). The abstract's wider wording of the 25.7% stays beside the results text's. The short answer, rate, the general and caffeine cards stand.

## cl_alc_minimum_unit_pricing (w1507; Wyper et al. 2023), 0.3.1 → 0.3.2

1. **Statement and plain: the four most deprived tenths, "where" death rates are "more than five times" / "far higher".** The cited gap is between the most and
   the least deprived areas (Introduction ¶1; anchor 7), not the four tenths. Fix: the gap stated as the paper cites it, apart from the subgroup result.
2. **Plain and but: a harm bearing on the question left out.** The question asks whether the price punishes poorer drinkers; the paper cites a study suggesting
   some subgroups "reduced their spending on food or lowered their food intake due to the financial pressures of the policy" (Discussion ¶3; anchor 5), which only
   the statement carried. Fix: plain "though another study it cites suggests some people may have spent less on food"; the but line likewise.
3. **Statement: "the hospital result changed with the choice of comparison (from −6.0% to +2.9%)".** The −6.0% came from a change of model (Scotland–England
   difference), not of comparison group (Table 3). Fix: "varied across the sensitivity analyses (from −6.0% to +2.9%), more so with the choice of comparison group".
4. **Statement: the pandemic "adds uncertainty, mostly for hospital stays".** The authors say it "increases the uncertainty of our findings related to
   hospitalisations" (Discussion ¶6). Fix: "adds uncertainty to the hospital results". (minor)
5. **Statement: deaths fell "most in people aged 65 and older".** Ages 16 to 34 were not estimated (Table 2). Fix: "more in people aged 65 and older (26.7%) than
   in those aged 35 to 64 (10.0%; ages 16 to 34 not estimated)". (minor)
6. **Alcohol card 2's why: "fell 13.4% compared with England's trend".** The estimate is against what Scotland would have seen without the policy, with England as
   the control (Results ¶3). Fix: "were 13.4% lower than expected, with England as the comparison".

Every figure stands against Tables 1 to 3 and Results ¶3–7 (13.4%, −18.4 to −8.3, p = 0.0004; 156, 69 to 243; 14.9%; 11.7%; 23.0%; 6.6%, −13.7 to 31.8;
4.1%, −8.3 to 0.3, p = 0.064; 7.3%; 7.2%, 0.3 to 14.7; 9.9%, −1.1 to 22.0; deciles 1–4 and 5–10; 14.8%, 12.0%, 26.7%; 6.2%; −4.8%, −9.4 to 0.2; −4.5%,
−10.8 to 2.3; −11.6% to −13.8%; −2.1%, −11.7 to 8.5). No price figure appears in any line or card. The short answer, how-points, rate and the other card stand.

## cl_nic_varenicline_mood (w1508; Thomas et al. 2015), 0.2.2 → 0.2.3

1. **Statement, short answer and nicotine card 1: "not detectably more often" / "more often depressed".** Table 4 counts people treated who had each event, so this
   is how likely, not how often. Fix: "not detectably more likely to have / to be"; the card "clearly more likely to be depressed".
2. **Statement: "the US FDA has required a boxed warning since 2009".** The paper (2015) can speak only for its own time. Fix: "at the time of this 2015 paper, the
   US FDA had required a boxed warning since 2009".
3. **Statement: no variation "by ... smoking status" for depression and suicidal thoughts.** Smoking status was tested for depression only; not calculated for
   suicidal ideation (Subgroup analyses ¶1). Fix: "(tested for depression only)". (minor)

Every figure stands against Table 4, Results and Discussion ¶1 (39 trials, 10,761, 5,817 and 4,944; 4/5352 against 2/4478, 1.67, 0.33 to 8.57; 15/2799 against
18/2191, 0.58; 163/5356 against 139/4487, 0.96; 0.98; 0.91; 13/5760 against 11/4887, 1.05; 603/5606, 2.38; 679/5621, 1.56; 1.63; 1.28; 209/4999, 0.75;
10, 40, 20, 60 and 10 per 1,000; 1.49 and 0.91; P = 0.126, 0.304, 0.386, 0.380; 18 and 8 of 44 trials; one to 52 weeks). The plain, but, how-points, rate
and the anxiety card stand. Nothing in the answer gives a method or an amount, or advises starting or stopping the medicine.

## cl_benzo_zdrugs_sleep_gain (w1508; Huedo-Medina et al. 2012), 0.2.2 → 0.2.3

1. **Statement, plain and how[3]: the second-hand harms list.** The paper lists "excess mortality with no significant difference from benzodiazepines"
   (Introduction ¶1; anchor 10); the plain and how[3] left out excess mortality, and the statement the "no difference from benzodiazepines", which matters in an
   answer that names Z-drugs as a class apart. Fix: statement adds "with no significant difference from benzodiazepines"; plain "addiction and more deaths, with
   no clear difference from benzodiazepines"; how[3] "addiction and more deaths".
2. **Plain: "part of that is the dummy pill's own effect and part is people getting better on their own".** The trials had no untreated group, so the parts could
   not be separated (Introduction ¶5; anchor 13). Fix: "that may include the dummy pill's own effect and people getting better on their own, which these trials
   could not separate".

Every figure stands against Tables 2 and 3 and the Results and Discussion (13 trials, 4,378, 65 comparisons; 61% women; 14 to 180 days, 33.9; −22, −33 to −11;
−0.36, −0.57 to −0.16; −42 and −20; −0.93 and −0.39; −6.90, −26.00 to 12.37, 2 comparisons; −0.33, −0.62 to −0.04, 11; 0.41, 14.05, 0.45; 63%). The Table 3
within-group total sleep figure (49.15 with an interval that does not hold it) stays unused, as the writer noted. "Ambien" and "Chantix" are brand names in
people's words, not findings. The short answer, but, how-points 0 to 2, rate and both cards stand.

## New anchors

- wilkinson_2022, Results and Discussion > Global Reach, 1st paragraph: sampling sites by continent, Antarctica 2 (qualifies).
- wilkinson_2022, Results and Discussion > Pharmaceutical Detection Frequencies and Concentrations, 5th paragraph: highest single level, paracetamol 227 µg/L on the Rio Seke, La Paz (supports).

## Counts

| Answer | Problems | Most serious |
|---|---|---|
| cl_inh_low_aromatic_fuel | 6 (2 minor) | the plain's "young people moved to cannabis or alcohol", with "in many communities" dropped |
| cl_gen_river_pollution | 7 (2 minor) | "found everywhere" and "every place it looked" without Antarctica's 2 sites or the 2 of 137 areas |
| cl_alc_minimum_unit_pricing | 6 (2 minor) | the cited food-spending harm left out of the lines of a question about poorer drinkers |
| cl_nic_varenicline_mood | 3 (1 minor) | the 2015 boxed-warning statement read as current |
| cl_benzo_zdrugs_sleep_gain | 2 | excess mortality, and "no difference from benzodiazepines", left out of the harms |

24 problems in 5 answers (7 minor). Two new anchors; no checked anchor changed. No certainty, status or direction changed.

Changed lines: 1 short answer (varenicline); 2 but lines (rivers, minimum pricing); 3 how-points (rivers how[0], how[3]; Z-drugs how[3]). Changed cards: 3
(rivers nicotine; minimum pricing alcohol 2; varenicline nicotine 1).

Most serious: the minimum-pricing lines, which answered "does it punish poorer drinkers" while leaving out the cited sign that some people cut spending on food;
then the low-aromatic-fuel plain, which turned reports of more drug use into young people moving to cannabis and dropped "in many communities".

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1507.json and v65_w1508.json with `--text /home/claude/v65-scratch/h33/text`: 2 new anchors, 0 to fix; with `--all`: 61 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all five answers.
- `python3 -I scripts/validate.py`: 9 hard failures, all the known one (cl_gen_incarceration_overdose_deaths points to sc_kajeepeta_2021, a card in _incoming
  merged at publishing). None comes from this read.
