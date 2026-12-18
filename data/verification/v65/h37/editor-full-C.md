# h37 editor's full read, group C, 18 December 2026

I read one new answer and three patched published answers in full against each paper's PMC full text
(`v65-scratch/h37/text/<reference>/pmc.txt`): cl_can_cbd_stress_placebo (writer 1706; Winkler et al., 2025), and the parts this
batch's patches and fix passes added to cl_benzo_dementia (vom Hofe et al., 2024: anchors 27 to 40 and the sentences the 0.5.0 and
0.6.1 changelogs name), cl_psi_addiction (Rieser et al., 2025: anchors 9 to 28 and their sentences) and cl_opi_heroin_starting_age
(Lewer et al., 2022: anchors 12 to 23 and their sentences). For each I checked the statement, population, exposure, comparator, plain,
magnitude, grade notes and reasoning, debate where present, the lines (q, short, but, how, freq, rate) and every myth-or-fact card.
The fixes were applied by `scripts/editor/apply_h37_C.py`, which writes nothing unless every replacement matches exactly once.

- 19 problems in 4 answers; two new anchors (Winkler), each `ai-located` by "AI reader (v65 editor's full read C)". One checked anchor's
  extracted text narrowed to the paper's words (Winkler, Study procedure: a sentence the methods contradict removed); no other checked
  anchor changed.
- Known points kept: Rieser's groups are 18 psilocybin and 19 placebo as in Table 1 (the Results' first paragraph printing 19 and 18 is
  noted as such); Winkler's Table 3 prints 22 of 52 as 19.7%, given with the editors' 42.3%; the Swiss adverse events carry the serious ones
  (1 against 4, all inpatient withdrawal treatments) beside the 13 against 7 in the statement, plain and how[1].
- No question, line or card names an amount, dose, timing or how-to-take (the CBD schedule by body weight, the 25 mg psilocybin dose and
  the anxiolytic medians stay out of every line; amounts appear only in statements as study conditions). CBD, benzodiazepines and
  psilocybin: findings only, no advice to start, stop or change a medicine.
- At most one quotation per answer, none over 15 words. Questions 5, 5, 11 and 10 words; short answers 30, 30, 29 and 30 words.
- Checks: `v65_anchorcheck.py` on the four claim files, 0 to fix (with `--all`, every hofe_2024, rieser_2025, lewer_2022 and winkler_2025
  anchor passes; the files' other failures are papers of earlier batches not prepared in this scratch folder). Schema
  (`schema/claim.schema.json`, Draft 2020-12): 0 errors on the four answers. `validate.py`: 121 hard failures, all the known kind
  (patched answers pointing to this batch's study cards still in `_incoming`: sc_bailey_2026, sc_bowman_2023, sc_dobischok_2023,
  sc_elliott_2026, sc_hofe_2024, sc_hsu_2021, sc_lewer_2022, sc_rieser_2025, sc_ross_2020).

## cl_can_cbd_stress_placebo (w1706; Winkler et al. 2025), 0.3.0 → 0.3.1

1. **Statement, plain, grade reasoning and how[3]: only one of the authors' two readings on higher amounts.** The answer gave "a higher amount
   might act differently" (Discussion ¶10, "possibly below the therapeutic threshold"), but the authors also write that the placebo account
   "may also be true for higher CBD oil doses", since a higher-amount study without a placebo found effects not considerably higher
   (Discussion ¶2). Fix: both readings given (statement, plain, reasoning); how[3] "a higher amount might act differently, or might not"
   (new anchor 1).
2. **An anchor the methods contradict, and the limits built on it.** The Study procedure anchor said "the Methods describe no further
   questionnaire after day 30", but Study design ¶3 names "questionnaires for baseline, post and follow-up measurement". Fix: that clause
   cut from the anchor (narrowed to the paper's words); limits "the abstract (at 4 weeks) and the methods name a follow-up ... but the paper
   gives no results"; risk-of-bias note likewise (new anchor 2).
3. **Plain: students on either oil "rated their stress, low mood and bodily complaints lower".** The finding is a larger fall (group-by-time
   contrasts on change; the CBD group started highest, 26.25 against 24.67 and 24.80, Table 2). Fix: "students' own ratings ... fell more than
   in students who took nothing".
4. **Plain: the CBD oil "did no better" on anything.** The contrasts were non-significant (stress d = 0.16, −0.21 to 0.54). Fix: "did not
   clearly do better".
5. **'But' line: "rated their stress lower".** Fix: "reported a bigger fall in stress".
6. **Card (cannabis, true): "Stressed students who took an oil with no CBD in it rated their stress lower than students who took nothing."**
   Wider than the one trial and the same "lower" for a fall. Fix: "In a German trial, stressed students given an oil with no CBD in it
   reported a bigger fall in stress than students given nothing"; its why no longer repeats the trial.
7. **Rate line: "one oil for one month" as a reason.** Indirectness is not rated down; the grade's reasons are risk of bias and imprecision.
   Fix: "Low: one randomised trial with a blinded dummy oil, but about 110 students in the key comparison, too few to rule out a small extra
   effect, and some planned results not reported."

New anchors: (1) Discussion, 2nd paragraph, "This may also be true for higher CBD oil doses given that" (qualifies); (2) Methods > Study
design, 3rd paragraph, "questionnaires for baseline, post and follow-up measurement" (qualifies).

## cl_benzo_dementia (vom Hofe et al. 2024 part), 0.6.2 → 0.6.3

1. **"The highest" or "largest" cumulative amount of anxiolytics, for a split at the median (the most serious of this read).** The paper
   splits cumulative dose at the median (Statistical analyses ¶1; anxiolytic median given in the Fig. 1 and 2 legends) and reports "low"
   and "high" cumulative dose (Results > Incident dementia ¶2: 1.05 against 1.33). Calling the upper half "the highest" or "the largest
   total" made the raised estimate look confined to the heaviest use. Fix in nine places: statement ("anxiolytic use above the median
   cumulative amount ... in the lower half"), plain ("people in the upper half of total use"), debate (evidence for, editors' reading),
   inconsistency and dose-response notes, reasoning, how[0] and the benzodiazepines card.
2. **Opening sentence: "In their main adjusted analyses all six studies read find somewhat more dementia in at least some groups".** The
   Rotterdam main analysis found no association (1.06, 0.90 to 1.25); the raised estimate is a secondary one. Fix: "In their adjusted
   analyses ... (in Rotterdam in one group only, with no link overall)".
3. **The authors' counterpoint to their own confounding reading left out.** They write that higher estimates in people with anxiety suggest
   confounding by indication, "although we observed elevated effect estimates with high cumulative doses of Z-drugs, typically prescribed
   against sleep problems" (Discussion ¶3; anchor 35). Fix: added to the statement and to the debate's evidence against.
4. **"Printed as 12.8%, a share of those who had used them".** The paper prints "345 (12.8%) participants"; that it is a share of users is our
   calculation (anchor 31). Fix: "which matches a share of those who had used them". How[0]'s "the authors think may reflect" now "say might
   reflect" (the paper: "might have influenced").

No new anchors.

## cl_psi_addiction (Rieser et al. 2025 part), 0.6.2 → 0.6.3

1. **Statement: "all described as Caucasian".** Table 1 gives Caucasian 37 and African 1 (note a: one participant selected more than one).
   Fix: "all 37 described as Caucasian, one of them also as African".
2. **Frequency note: adults who had "just finished" withdrawal treatment.** Enrolment was within six weeks of it (Methods; anchor 9), as the
   plain's "recently" says. Fix: "recently finished".
3. **How[3]: self-reported drinking given as a shared weakness without the Swiss trial's check.** The authors write that "objective alcohol
   use markers replicated the observed participant-reported outcomes" (Discussion ¶7) and that urine ethyl glucuronide supported the
   self-reports (anchors 18, 25). Fix: "; in the Swiss trial, urine and blood tests agreed".

Checked and kept: the 18 and 19 of Table 1; the serious adverse events beside the 13 against 7 (statement, plain, how[1]); craving "fell in
both groups ... with a further fall in the psilocybin group" (Results ¶9 and ¶10, called transient in Discussion ¶8); the psilocybin card's
"small effects could be missed" is the authors' own "may have been underpowered to detect smaller effects". No new anchors.

## cl_opi_heroin_starting_age (Lewer et al. 2022 part), 0.2.3 → 0.2.4

1. **Statement: "the median age of people who had started injecting in the past three years rose from 22 in 1990 ...".** That reads as by
   survey year; the paper estimates age at first injection "by reported year of initiation, rather than by the year when surveys were
   completed", among people surveyed within three years of starting (Methods > Analysis ¶1). Fix: "the median age at first injection, among
   people surveyed within three years of starting, rose from 22 for those who started in 1990 to 26 in 2008 and 33 in 2019".
2. **Statement: the UK shows "the same shift".** First injection is a different first step from first heroin use (as the status note says).
   Fix: "a similar shift".
3. **Short answer: "Not in UK surveys ... 22 in 1990 and 33 in 2019 ... far fewer start each year".** The 1990 to 2019 series is England, Wales
   and Northern Ireland only (Scotland's survey began in 2008), and "far fewer" had no comparison. Fix: "Not in surveys from England, Wales
   and Northern Ireland: newcomers to injecting were typically 22 in 1990, 33 in 2019; a model suggests far fewer started in 2019 than
   1998." (30 words.)
4. **Heroin card (true): "In UK surveys ... people starting to inject in 2019 were older than those starting in 1990."** Same place problem;
   its why named the limit without what it does. Fix: "In surveys from England, Wales and Northern Ireland of people who inject drugs,
   mostly heroin, ..."; why "People new to injecting may be under-counted, which the authors say would push these ages up" (Limitations ¶1).
5. **Plain: the authors' main limit given without its effect.** Under-representation of recent starters "would mean our estimates of the
   age of the population, age of initiation, and duration of injecting are higher than the population values" and, if it changed over time,
   "may partly explain" the rising age (Limitations ¶1; anchor 21). Fix: "which would make the ages found too high and may partly explain
   their rise".

No new anchors.

## Counts

| Answer | Problems | New anchors |
|---|---|---|
| cl_can_cbd_stress_placebo | 7 | 2 |
| cl_benzo_dementia (vom Hofe part) | 4 | 0 |
| cl_psi_addiction (Rieser part) | 3 | 0 |
| cl_opi_heroin_starting_age (Lewer part) | 5 | 0 |
| Total | 19 | 2 |
