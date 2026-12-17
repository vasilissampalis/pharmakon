# h29 editor's full read, group D, 18 December 2026

Five new answers (writers 1307 and 1308) and the Massachusetts sentences that writer 1307's patch added to the existing answer
cl_opi_naloxone_risk_compensation (data/claims/heroin.json). Each was read in full against its paper's PMC text
(`v65-scratch/h29/text/<reference>/pmc.txt`): statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate)
and every myth-or-fact card. Fixes applied by `scripts/editor/apply_h29_D.py` (every replacement must match once, or nothing is
written). No checked anchor's text or locator was changed, and no new anchor was needed: every fix narrows a sentence to what an
existing anchor already carries. No amount, dose or how-to-take in any line, card or question (the naloxone kit's contents and
instructions in doesimkins_2014's Methods appear nowhere). No quotation in any line or card. The emergency steps are not written:
the naloxone answer points to the site's emergency page.

## cl_psi_nature_connection (w1307; Kettner 2019), 0.3.0 → 0.3.1

1. **plain: the ego-dissolution link without its hedge.** The statement and how[1] say ego dissolution predicted the rise only in the
   model without mystical-type experience (Results > 3.3, 1st paragraph: "not significant in the model including the MEQ"); the plain
   dropped it. Fix: "and, in one of two main analyses, with a stronger sense of the self dissolving".
2. **plain and how[0]: "about 3%" with no comparison (minor).** It is 3% of the baseline mean (editors' calculation, anchor 4). Fix:
   "about 3% above the starting average".

Every figure stands (654 / 379 / 315 / 212 / 64; 4.01, 4.13, 4.12, p = 0.027 / 0.024 / 0.714; r = 0.331 / 0.250; beta 0.018, p = 0.014,
233; 291, 0.030 / 0.072, 0.032 / 0.058; r = 0.361 / 0.203; r = 0.306 / 0.267; 3.52 / 4.45; 3.00 to 3.34; 4.38; 47 of 64 = 73.4%; 4.28
printed in 3.4 against 4.12 in 3.2). The abstract's causal wording is reported as the authors' and refused. Short, but, rate and the four
cards stand (the ego-dissolution card carries its hedge in its why).

## cl_meth_lung_arteries (w1307; Charoenpong 2023), 0.3.0 → 0.3.1

1. **short and plain led with a caveat, not the finding.** Short: "This can't say. …"; plain: "This study cannot weigh that, but …". The
   paper's finding, and the answer to the myth, is that a serious lung artery disease is linked to meth (Introduction, 1st and 4th
   paragraphs, second-hand; anchors 0 and 6) and that people with it were as ill as those with the idiopathic form. Fix, short: "Meth is
   also linked to a serious lung artery disease: in a US registry, 42 people with it were about as sick at diagnosis as those with no
   known cause." (30 words); plain: "Not only: this study describes a serious lung disease that doctors linked to meth, though it cannot
   weigh where most of meth's harm falls." The plain's question now reads "mostly", as the myth does ("only" before).
2. **plain "though no tests were done"; statement "descriptive, without tests" (minor).** A reader takes "no tests" for medical tests;
   and the Methods name tests for the baseline variables (Method > Statistical analysis, 3rd paragraph) while Table 1 prints no p-values.
   Fix: plain "though the paper gives no statistical test for this"; statement "the paper's table gives no p-values for these last
   comparisons".
3. **how[3]: "29 of the 42 were women, fewer than in the other groups" (minor).** A share, not a count. Fix: "a smaller share than".

Every figure stands (38 centres, 2012; 42 / 1,073 / 715 of 2,550; 53 / 51 / 44, p = 0.34 / < 0.001; 9.01 / 9.59 / 7.5, p = 1 / 0.04;
2.17 / 2.28 / 2.48; 59.97 / 61.94 / 61.3; 43.59 / 48.75 / 56.95; 29 (69.1%) / 78.4% / 90.9%; 33 (78.6%); 4 (9.5%) / 1.6% / 1.8%;
26.2 / 12.4 / 11.9%; 35 and 15 printed as 0.03% and 0.02%, 3.3% and 2.1% by calculation). The harm is the answer itself. But, rate and
both cards stand.

## cl_opi_naloxone_untrained (w1307; Doe-Simkins 2014), 0.2.1 → 0.2.2

1. **plain "Most overdoses were from heroin"; grade indirectness "mostly heroin overdoses" (the most serious in this group).** The 60%
   and 72% are the RESCUERS' own past-month use (Table 1, row 'Heroin only', under "Opioid use, previous 30 days"); the paper records no
   drug for the overdoses rescued. Fix, plain: "Most rescuers used heroin themselves, the paper does not say which drugs each overdose
   involved, and fentanyl was not looked at separately."; indirectness: "by rescuers who mostly used heroin themselves; the drugs
   involved in the overdoses are not reported."
2. **grade risk of bias: "outcome recorded for a minority of untrained rescues".** 56 of 91 is 62% (Table 2, 'Naloxone successful').
   Fix: "outcome recorded for only 56 of 91 untrained rescues".
3. **plain: "about 96 of 100 rescues in both groups" (minor).** 97% trained, 96% untrained (Table 2). Fix: "96 or 97 of every 100".
4. **card (prescription-opioids page): "the people who taught others to use naloxone were not doctors or nurses".** The untrained
   rescuers learned from their social networks; only the programme's sessions were given by non-medical staff (Methods > Program
   description, 1st and 2nd paragraphs). Fix: "the staff who ran the training sessions were not doctors or nurses".

Every figure stands (4,926; 8,664 and 3,738; 295 (6.0%) and 78 (1.6%); 599 = 508 + 91; 97% (295/303) / 96% (54/56), p = 0.70 (the
abstract prints 0.69); 23 / 27%, p = 0.41; 47 / 52%, p = 0.54; 89 / 89%, p = 0.84; 38 / 35% and 9.4 / 14%; 5 to 60 minutes). The
authors' over-the-counter caution is kept. Short, but, how, rate and the two heroin cards stand.

## cl_opi_naloxone_risk_compensation (heroin.json; writer 1307's patch: Doe-Simkins 2014 repeat enrolments), 0.8.1 → 0.8.2

1. **statement's opening: "but no study found an increase:".** With the patch, the page now holds a study in which significantly more
   people used benzodiazepines or barbiturates on more days than on fewer (Table 3, p = 0.004); the opening meant the review's seven.
   Fix: "but none of the seven studies found an increase:"; likewise in the grade reasoning, "none of the review's seven studies found
   an increase".
2. **statement: "The repeat enrollers had more past overdoses and detox than one-time enrollers".** The paper compares the share who
   ever overdosed (63 against 51%), attended detox in the past year (70 against 62%) and reported a rescue (17 against 7%) (Results >
   Characteristics of the study population, 3rd paragraph; anchor 38). Fix: "were more likely than one-time enrollers to have ever
   overdosed, to have been in detox in the past year and to have reported a rescue".
3. **statement and plain: the benzodiazepine rise without the record's own limit.** The data did not separate prescribed from
   non-prescribed use (Discussion > Changes in substance use, 2nd paragraph; Limitations; anchor 39), which bears on the authors'
   suggested explanation. Fix: statement "the records did not separate prescribed from non-prescribed medicines"; plain "The records
   did not say whether these medicines were prescribed, the figures are what people said, and there was no comparison group." The harm
   stays as plain as before.
4. **plain: "twice, months apart" (minor).** At least 30 days, mean 364 (Results > Changes in opioid use …, 1st paragraph). Fix: "at
   least a month apart (about a year on average)".
5. **grade reasoning: "a significant rise in benzodiazepine or barbiturate days" (minor).** The test compares people who increased with
   people who decreased. Fix: "significantly more people using benzodiazepines or barbiturates on more days than on fewer".

Every figure of the patch stands (325; 30 days, mean 364; 35 / 38 / 27%, p = 0.52; 30 / 23%, p = 0.004; magnitude's methadone,
buprenorphine, other opioids, cocaine, alcohol and number of substances as in Table 3). Population and magnitude stand. Lines of this
answer were not in this read's scope.

## cl_gen_drug_law_reform_use (w1308; Scheim 2020), 0.1.2 → 0.1.3

1. **card (general page): "When using a drug stopped being a crime, the number of people using it usually went up." (false).** A
   universal statement judged from six studies in one review. Fix: "In a review of studies of places where using a drug stopped being a
   crime, the number of people using it usually went up."
2. **card (cannabis page): "Studies have shown that relaxing cannabis laws causes more people to use cannabis." (false), why silent on
   the adult data.** Judges all research from one review, and the why left out the later data the authors cite suggesting small rises in
   adults (Discussion, 3rd paragraph, second-hand). Fix, statement: "A 2020 review of studies found that relaxing cannabis laws made more
   people use cannabis."; why: "In the review's mostly US studies, no detected link with use was the most common result, though later
   data the authors cite suggest small rises in adults. Such studies cannot show cause."
3. **how[2]: emergency visits rising without the hedge (minor).** All but one of those studies had no control (Results > Impacts …, 2nd
   paragraph); the statement and plain say so. Fix: "and half the measures of emergency visits, mostly in studies with no place to
   compare."
4. **plain: "Opioid prescribing fell in most measures" (minor).** Six of nine prescription drug use measures, opioid and other
   prescribing (same paragraph). Fix: "Prescribing, mostly of opioids, fell in six of nine measures after medical cannabis laws."

Every figure stands (114; 1976 to 2019; ten databases to 4 October 2018; 104 (91.2%); 109 (95.6%); 96 / 19; 48.0 to 52.4%; 6 studies,
8 measures, 3 rises; 7 of 7; 6 of 12; 5 of 8, quality 12.0; 6 of 9, quality 16.3; 4 and 3; 74 (64.9%), 26 (22.8%), 6 (5.3%); 4
(3.5%); 224 outcome measures). Noted, not changed: anchor 0 gives 213 full texts (Results > Study characteristics), while the abstract
prints 221; the paper is inconsistent and no answer text uses the number. Short, but, rate and the two other cards stand.

## cl_gen_college_drug_disorders (w1308; Blanco 2008), 0.1.1 → 0.1.2

1. **short: "those not in college had more of them than college students" (minor).** Reads as a count of disorders per person; the
   table gives the share with one. Fix: "Not for drug use disorders. In a 2001–2002 US survey of 19- to 25-year-olds, about 7 in 100 of
   those not in college had one, against 5 in 100 students." (30 words)
2. **two alcohol-page cards speak of all US college students.** "Once background was allowed for, US college students were not clearly
   likelier …" and "College students with a drinking or drug disorder got treatment more often …" (false) judge all students from one
   2001–2002 survey. Fix: "In a 2001–2002 US survey, once background was allowed for, college students …" and "In a US survey, college
   students with a drinking or drug disorder …".

Every figure stands (43,093, 81%; 2,188 / 2,904; Table 2: 5.08 / 6.85, 0.73 and 0.70; 4.25 / 5.35; 1.40 / 2.26; 15.21 / 15.63, 0.97;
14.55 / 20.66, 0.60; 29.45 / 41.48, 0.53; 29.15 / 31.51, 0.83 and 0.89; 20.37 / 16.98, 1.25 and 1.19; 12.52 / 10.22, 1.26 and 1.16;
Table 4: 5.36 / 9.82, 0.52 and 0.49). The alcohol exception is in the but. Plain, how, rate and the other four cards stand.

## Counts

- Problems: 20 (Kettner 2, Charoenpong 3, Doe-Simkins untrained 4, risk compensation patch 5, Scheim 4, Blanco 2); fixed 20.
- New anchors: none. Anchor check (`--all`): 31 anchors (w1307) and 22 (w1308), 0 to fix. Schema: valid (all six answers).
- `scripts/validate.py`: 10 hard failures, all already present before this read: cl_opi_naloxone_risk_compensation cites
  `doesimkins_2014` and `sc_doesimkins_2014`, whose reference record and card are still in `_incoming` (merge step pending since commit
  21d893d2, which applied writer 1307's patch). Nothing in this read adds to them.
