# h33 editor's full read, group E, 18 December 2026

I read the three answers of writer 1509 (`data/claims/_incoming/v65_w1509.json`) in full against each paper's PMC full text
(`v65-scratch/h33/text/<reference>/pmc.txt`). For each I checked the statement, plain, population, exposure, comparator, magnitude, limits, grade notes and
reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h33_E.py`, which writes nothing
unless every replacement matches exactly once.

- Three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read E)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No amount, dose, timing or how-to-take is in any question, line or card after the fixes: the 45-minute measuring time left the caffeine lines and plain
  paragraph, and the drink-drive limits in g/dL now stand only in the statement (taken out of the exposure field). The caffeine amounts stand only in the
  statement as the study's conditions.
- No answer gives medical advice or emergency steps.
- After the fixes every question is at most 12 words and every short answer at most 30 (30, 30, 29).

## cl_alc_cancer_warning_labels (w1509; Hobin 2020), 0.2.2 → 0.2.3

1. **Statement: "the shortened labelling and media contamination ... also pushed the difference toward none", as something the authors "say".** The paper:
   "It is reasonable to assume that" these led to smaller differences (Limitations ¶1; anchor 6). Fix: "and think it reasonable to assume that ...".
2. **Statement, limits: "so the change cannot be put on the cancer label alone, as the authors say".** The paper: "it is difficult to attribute the changes in
   consumer knowledge ... solely to the cancer warning" (Limitations ¶2; anchor 9). Fix: "so, as the authors say, the change in knowledge is hard to put on the
   cancer label alone".
3. **Statement, limits: the sample "represent[s] people buying alcohol there".** The paper adds "One bias would have been toward heavier drinkers" (Limitations ¶2;
   anchor 9). Fix: "broadly represent people buying alcohol there, likely tilted toward heavier drinkers".
4. **Statement: "drinkers surveyed at that store".** Later waves were surveyed by email (Recruitment ¶1). Fix: "drinkers recruited at that store".
5. **Comparator: "(a pregnancy warning since 1991)"; card 1 "an unlabelled city".** Yellowknife's stores also carried warnings on operating machinery and general
   health (Study design ¶1). Fix: comparator names them (new anchor); card 1 and its why say "a city without the cancer labels".
6. **Plain: "Canada's big alcohol makers".** The paper: "representatives of Canada's national alcohol producers" (Timing ¶1; anchor 0). Fix: those words.
7. **Plain: "about a quarter", "six months later they still did more often".** The paper: "almost 25%"; the six-month result is a share of drinkers, not how
   often (Discussion ¶1; Results ¶3). Fix: "almost a quarter"; "six months later more still did than in that city"; "a comparison city", not "a similar city".
8. **Plain: knowledge rose "only a little more where the labels were" with no hedge.** AOR 1.1 (0.7 to 1.5), not significant (Results ¶4; anchors 5, 6). Fix:
   "a difference too small to be sure of"; the authors' media explanation reworded to say it was the comparison city's rise.
9. **Plain, but, rate and card 2: the study "did not measure" drinking / "not how much they drank".** Alcohol use was measured, as a covariate (Other covariates
   ¶1); it was not reported as an outcome, as the statement says. Fix: "did not report" in plain, but, rate and the card's why.
10. **Short: "about 1 in 4 surveyed drinkers", "far more than elsewhere".** Fix: "almost 1 in 4", "far more than in another city" (30 words).
11. **how[0]: "Pressure ... stopped the labels".** The territorial government halted its participation owing to that pressure (Timing ¶1). Fix: "The local
    government stopped the labels ..., under pressure from Canada's national alcohol producers".

Every figure stands against the text and Table 3 (20 November 2017; one of eight months; 47,000 and 53,000 labels; 2,049, 1,233, 816; 8.9% and 8.0%; 53.2% and
47.5%; +24.2 vs 0.6, 32.7 (5.4–197.7); +12.6 vs +1.6, 8.8 (1.6–49.4); +35.7 vs 4.1, 6.2 (3.6–10.9); +23.7 vs +4.6, 3.5 (2.0–6.2); 25.6 and 23.0; +12.1 vs +11.6,
1.1 (0.7–1.5); +16.0 vs 11.4, 1.1 (0.7–1.6); almost 25% and 43%; 2.3 (1.9–2.7); 51.6% to 61.3%; 1.6 (1.38–1.89); Group 1 since 1988, seven sites). The q, how[1],
how[2], how[3] and the grade (low, one level down, very low) stand.

## cl_alc_drink_drive_limit (w1509; Haghpanahan 2019), 0.2.2 → 0.2.3

1. **Statement: the authors' second explanation, "people who changed their behaviour but cause only a small share of accidents".** The paper: "people who
   previously used to drink-drive between the new and old limits have changed their behaviours" (Discussion ¶4; anchor 5). Fix: names those who used to drive
   with blood alcohol between the old and new limits.
2. **Exposure: "(study conditions: 0.08 to 0.05 g/dL)".** The limits stand only in the statement this round. Fix: taken out of the exposure field.
3. **Plain: "police-recorded road accidents did not fall".** Rate ratio 1.01 (0.94 to 1.08), not significant (Results ¶3). Fix: "did not detectably fall".
4. **Plain: "People bought slightly less alcohol in bars", shop sales left out.** On-trade is bars and restaurants; off-trade, 73% of sales, did not change
   detectably (Results ¶5; Discussion ¶1; anchor 3). Fix: both said; how[1] "bars and restaurants".
5. **Card: "road accidents".** Fix: "police-recorded road accidents" (all police-recorded accidents were the outcome; anchor 7).
6. **Short at 31 words.** Fix: "without extra police checks" (30 words).

Every figure stands against Table 2 and the text (5 December 2014; 1 January 2013 to 31 December 2016; 1.01 (0.94–1.08); 1.00 (0.96–1.06); 1.07 (0.98–1.17;
p 0.10); 1.07 (1.02–1.13; p 0.007); 0.94 (0.89–0.99), 0.94 (0.92–0.96); 1.04 (0.90–1.19), 1.04 (0.92–1.17); 0.99 (0.87–1.15) and 0.99 (0.87–1.14), the text
swapping models i and j against the table; −0.3% (−1.7 to 1.1), −0.7% (−0.8 to −0.5); 73% in 2017; 7%, 8%, 14%, 18%; 7.4%, 4.5%, 4.3%, 3.4%; 25% fewer breath
tests; 1.74 per 0.02%; half breath tested). The q, but, how[0], how[2], how[3], rate and the grade (low, no level down, low) stand.

## cl_caf_withdrawal_belief (w1509; Mills 2017), 0.2.2 → 0.2.3

1. **Statement: the gene variant "putting them at heightened risk".** The script told them they "may be at a heightened risk" (Delivery of results ¶1;
   anchor 9). Fix: "that may put them at heightened risk"; how[2] "might be prone".
2. **Statement, plain, how[1]: "The more strongly people believed ..., the larger the fall", with no word on when belief was asked.** Belief came from the Exit
   Questionnaire at the end of the session (Effects of Belief ¶1; Test Session ¶1), and some participants said they judged the coffee by how they felt
   (Exclusions ¶1; anchor 1), so the link may run both ways. Fix: an editors' note in the statement (new anchor); plain "though belief was asked only at the
   end"; how[1] "The surer people said, at the end, ...".
3. **Statement and plain: the secondary outcomes left out.** "No significant main-effects or interactions were observed" for blood pressure and the concentration
   test, included mainly to make the study look medical (Secondary Outcomes ¶1; Design ¶1). Fix: one sentence each (new anchor).
4. **Statement, limits: the trace caffeine "too little to matter".** The paper: "unlikely to have resulted in any notable pharmacological buffering" (Discussion
   ¶6; anchor 7). Fix: "unlikely to have had any notable effect".
5. **Population: "80 ... (of 93 recruited; aged 18 to 64, average 29.9)".** The ages are of the 93 (Participants ¶1). Fix: "(of 93 recruited, who were aged ...)".
6. **But, rate and plain: "45 minutes after one cup".** A timing; none may stand in a line or card. Fix: "soon after one cup".

Every figure stands against Table 1 and the text (93, 38 male, 29.9, 18–64; 13 excluded, 80, 20 per group; 4 of 40 and 2 of 40; 270 mg, 296.9 mg, 3.1 cups;
F 22.86, partial eta squared 0.244, 14.6 points; 48.28/28.13 and 41.98/34.63; 13.75, p 0.015; 45.13; p 0.088 and 0.019; b 3.77, SE 0.723, t 5.209; 44.8 and
45.45, p 0.950, 0.65 points; Bayes factor 4.87, printed 4.78 in the Discussion; p 0.078; 4 mg or less per 180 ml). The q, short, how[0], how[3], both cards and
the grade (high, two levels down, low) stand.

## New anchors

- cl_alc_cancer_warning_labels: Method > Study design, 1st paragraph ("with an additional warning in Northwest Territories about drinking and operating
  machinery"): the comparison site's existing warnings.
- cl_caf_withdrawal_belief: Results > Effects of Belief ..., 1st paragraph; Methods > Procedure > Test Session, 1st paragraph ("participants' response to a
  question in the Exit Questionnaire"): belief rated at the end.
- cl_caf_withdrawal_belief: Results > Secondary Outcomes: Blood Pressure and Concentration, 1st paragraph; Methods > Design, 1st paragraph ("No significant
  main-effects or interactions were observed for the two secondary outcome variables").

## Counts

| Answer | Problems | Most serious |
|---|---|---|
| cl_alc_cancer_warning_labels | 11 (5 minor) | the authors' "reasonable to assume" and "difficult to attribute" stated more firmly; drinking said "not measured" when it was measured but not reported |
| cl_alc_drink_drive_limit | 6 (3 minor) | "did not fall" for a non-significant change; shop sales left out of the plain paragraph |
| cl_caf_withdrawal_belief | 6 (1 minor) | the belief link given with no word that belief was asked afterwards, partly from how people felt; the no-effect secondary outcomes left out |

That is 23 problems in 3 answers (9 minor), with 3 new anchors and no change to any checked anchor. No certainty, status or direction changed. Changed lines:
2 short answers (labels, drink-drive), 2 buts (labels, caffeine), 4 how-points (labels how[0]; drink-drive how[1]; caffeine how[1], how[2]), 2 rate lines
(labels, caffeine). Changed cards: 3 (alcohol: labels 1 and 2, drink-drive 1).

Checks:
- `scripts/editor/v65_anchorcheck.py data/claims/_incoming/v65_w1509.json --text /home/claude/v65-scratch/h33/text --all`: 40 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all three answers.
- `python3 -I scripts/validate.py`: 9 hard failures, all the known one (cl_gen_incarceration_overdose_deaths points to sc_kajeepeta_2021, a card in `_incoming`
  merged at publishing). None comes from this read.
