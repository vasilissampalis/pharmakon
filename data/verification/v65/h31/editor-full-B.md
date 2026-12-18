# h31 editor's full read, group B, 18 December 2026

I read six answers in full (writers 1403 and 1404) against each paper's PMC full text (`v65-scratch/h31/text/<reference>/pmc.txt`). For each I checked the
statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by
`scripts/editor/apply_h31_B.py`, which writes nothing unless every replacement matches exactly once.

- No checked anchor's extracted text, page or locator was changed. One new anchor (martin_2018, the model's equation).
- No quotation over 15 words, and none in any line or card.
- No amount, dose, timing or how-to-take in any question, line or card. Chicca's mouse doses, Ostap-Chec's and Lynch's alcohol strengths stay in the papers;
  the statements give none of them.
- Suicide (Myran) is stated as a finding, with no method and no advice; the question is not about suicide. No medicine advice; no emergency steps.
- After the fixes every question is at most 12 words and every short answer at most 30.

## cl_can_liverwort_perrottetinene (w1403; Chicca 2018), 0.1.2 → 0.1.3

1. **Statement: "until then [1994], the authors write, the cannabis plant was the only known natural source" of CB1 activators.** The paper says this of today:
   "To date, the plant Cannabis sativa L. is the only known natural source of CB1 cannabinoid receptor (CB1R) activators"; what was presumed unique until 1994
   was the THC scaffold (Introduction ¶1; anchor 0). Fix: "until then THC's chemical scaffold was presumed unique to cannabis, and the authors write that, to
   date, the cannabis plant is the only known natural source...".
2. **Plain and but: "nobody knows how much" the products contain (minor).** The paper: "Given the uncertain amounts of cis-PET in the purchasable preparations"
   (Discussion ¶1; anchor 7). Fix: "...is uncertain".

Every figure stands against Table 1 and the Results: Ki 481 / 127 / 22 nM; EC50 406 / 43 nM; 60 to 80% of CP55,940; Kp 0.91 / 0.51 / 0.51; 44 targets, 68% and 75%
at 1 μM, others 5% to 32%; male BALB/c mice, n = 5 to 15 per group (legend; the Methods say five to eight per treatment group). The mouse tetrad is not called a
high; the abuse-potential and fewer-side-effects lines are the authors' readings; the kidney concern is cited from other work. Short, how-points, rate and both cards stand.

## cl_alc_insects_parasites (w1403; Ostap-Chec 2025, Lynch 2017), 0.2.2 → 0.2.3

1. **Statement opening and reasoning: "in two laboratory studies, alcohol in food went with protection against parasites".** In bees nothing showed protection
   against the parasite: spore load did not differ by diet (P = 0.19; anchor 6), there was no alcohol-free group, and the lower harm of the stronger food in
   infected bees is a survival interaction (anchor 5); the abstract says only that the shift "may benefit" infected bees. Fix: each finding stated for its own
   insect (fly larvae survived a wasp far better; infected bees took a bigger share and were less harmed by the stronger food, with no difference in parasite load).
2. **Rate: "two small lab studies" (minor).** The bee study had 3,200 bees; only the fly experiments were small (anchor 16). Fix: "two lab studies in insects,
   one in bees and one with small groups of flies".

Every figure stands: 3,200 bees (4 × 2 × 2 × 5 × 40), 15 days; total intake P = 0.835 / 0.326 / 0.587; odds 26% (4.64% to 52.30%), estimate 0.233; HR 2.49, 1.26,
0.75, post hoc 0.79 / 1.05; spores 6.46 against 3.11 log; Lynch two-fold eggs, 24-fold survival, two-fold before, none after; L. boulardi P = 0.009; larval choice
P = 0.48 / 0.91, 83.3% and 96.7% parasitized; egg-laying 3 of 4; unparasitized survival P = 0.76; 6 to 7 replicates of about 20. The cited withdrawal and
older-bee findings are marked second-hand. Short, but, how-points and both cards stand.

## cl_gen_drug_induced_homicide (w1403; Carroll 2026), 0.2.2, unchanged

No problems found. Checked against the Abstract, Methods, Results, Table 1, Discussion, Limitations and Conclusion: 393 records, 242 abstracts, 67 full texts,
9 then 8 records after the retraction; 2017 to 2022; 3 systematic and 5 exploratory; six of eight "suggest" deterrence of 911 calls, size not determinable; aOR 2.6
(1.7 to 4.0) in 173; 40 interviews; 263 cases, 50% and 47%, 43 and 43, all after a white person's death (the 86-against-124 gap flagged); Haywood County potency
fell and renormalised after the 2018 conviction; focus groups 4, 7 and 5 (all women who had lost an adult child); prosecutors' survey second-hand; abstract
"limited but consistently indicates negative consequences". The short answer says "Not shown" and "suggest", the plain says "may keep people from calling".
All four cards are carried. (Table 1 calls the 2018 conviction manslaughter, the text second-degree murder; the answer says "murder conviction", as the text.)

## cl_xc_hallucinogen_hospital_deaths (w1404; Myran 2025), 0.3.0 → 0.3.1

1. **Statement limits: "the paper's group includes psilocybin and LSD as well as dissociatives such as ketamine and PCP, and MDMA".** That is the introduction's
   description of hallucinogens in general (Introduction ¶1; anchor 13). The study's exposure is the codes F16, T40.8 (LSD) and T40.9 (anchor 1), and the paper
   does not say that ketamine or MDMA were captured. Fix: "the paper's introduction describes hallucinogens broadly as including ... ; which of them the codes
   captured is not stated".

Every figure stands against the Results text and Tables 1 to 3 and 5: 11,415,713; 7,953 (0.07%); 77,101 (the text-against-table mismatch flagged); 88.2% emergency
only; 482 (6.1%) against 460 (0.6%), 9.7-fold, HR 9.68 and 2.57 (2.09 to 3.15); 54 of 1,175 against 269 of 56,202, HR 3.25; 4.05; 4.78; E-value 4.58; cause-specific
HRs to 2018 (2.03, 5.23 on 18 against 9 deaths, 2.46, 2.88, 1.00, 1.48); alcohol 0.89, stimulants 1.10, opioids 1.36; homelessness 10.5% against 0.2%, alcohol care
27.6% against 1.7%. The link-not-cause wording, the tobacco and other-drug limits, and the authors' explanations as their reading are kept. The short answer gives
the crude 6 against under 1 in 100 with its comparison; the adjusted 2.6 times stands in how[0] and the plain. Lines and all four cards stand.

## cl_psi_news_vs_trials (w1404; Madden 2026), 0.2.2 → 0.2.3

1. **Plain: "The trials did not do much better" on safety (minor).** The paper compares no such thing; it gives 31 trials (44%) reporting safety outcomes and
   51 articles (30%) mentioning risks (Results > Safety Reporting ¶1–2; anchor 6). Fix: "Among the trials, 44 in 100 reported safety outcomes,".

Every figure stands against Tables 1 to 3 and the Results: 70 trials (36 / 30 / 4); 49 (70%), 5, 1, 4, 11; 65 (93%) under 100; 172 articles, 163 (95%) for the public;
125 (73%); 122 (71%: 98 and 24), 45 (26%), 5 (3%); depression 47 (67%) and 138 (80%); PTSD 0 and 74 (43%); anxiety 4 (6%) and 72 (42%); Alzheimer 0 and 5; safety
31 (44%), 24 (34%) short-term, 4 (6%) long-term; 51 (30%), 12 (7%); legalisation 48 (28%), access 45 (26%); kappa 0.57. "Presented benefits as established" is the
authors' reading. Short, but, how-points, rate and both cards stand.

## cl_opi_rescheduling_darknet (w1404; Martin 2018), 0.2.2 → 0.2.3

1. **Statement and magnitude: Table 1's "after change" coefficient read as the yearly rise after the rule.** The model (Methods > Analysis ¶4–5) is
   P = β0 + (β1 + β2·X)·T, with X zero before and 1 after 6 October 2014: the "after change" β is a change in slope added to the "before" slope ("with a slope change
   at the day of the schedule change", ¶3; "an increased rate of change", ¶6). So "after it, it rose by about 3.9 percentage points a year" misread it. Fix: "the
   model's yearly rate of change grew by a further 3.9 percentage points (a change in slope, P < 0.01; the paper's text calls it a 4-point increase)"; the magnitude
   says the after-change coefficients are slope changes. New anchor: the equation.
2. **Statement: illegal opioids "fell after it".** The paper's text says they "showed a statistically significant increase before the schedule change followed by a
   decrease after change" (Results ¶3), but by the same model the slope change (−4.185) against the earlier slope (10.027) leaves a smaller rise. Fix: the paper's
   "decreased" is given beside the model's reading, marked as the editors'.
3. **Statement opening: "no clear change for other drugs" (minor).** Illegal opioids did change (P < 0.05 in Table 1). Fix: "other prescription drugs".
4. **Short answer: 31 words.** Fix: "US darknet sales" for "US darknet drug sales" (30 words).

Every other figure stands: 31 markets, 12 September 2013 to 18 July 2016; 2,968,217 transactions (27.2% of 10,930,608), 1,613,776 drug listings; 71% feedback estimate
(not used); 13.7% (11.5% to 16.0%) against 6.7% (3.7% to 9.6%); outside the US −0.162 (P = 0.64); sedatives 0.797, steroids −0.166, stimulants −0.197, other 0.948;
fentanyl from least (July to September 2014) to second (July 2016); the Discussion's "doubled from 6.7% to 13.7%" flagged. The plain, but, how-points, rate and all
three cards stand (none uses the 3.9).

## New anchors

- cl_opi_rescheduling_darknet, martin_2018, Methods > Analysis, 4th and 5th paragraphs (locate "represents a dummy variable defined as zero before and 1 after
  the schedule change"): the model's second slope term applies only after the change, so Table 1's "after change" coefficients are changes in slope (editors'
  reading of the equation). Status ai-located, located by "AI reader (v65 editor's full read B)".

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_can_liverwort_perrottetinene | 2 (1 minor) | "only known natural source" dated to before 1994; the paper says it of today |
| cl_alc_insects_parasites | 2 (1 minor) | "went with protection against parasites" said of bees, whose parasite load did not differ and who had no alcohol-free group |
| cl_gen_drug_induced_homicide | 0 | none |
| cl_xc_hallucinogen_hospital_deaths | 1 | the study's group said to include ketamine, PCP and MDMA; that is the introduction's general description |
| cl_psi_news_vs_trials | 1 (minor) | the plain's "trials did not do much better" on safety, a comparison the paper does not make |
| cl_opi_rescheduling_darknet | 4 (1 minor) | the model's change in slope read as the yearly rise after the rule (and the illegal-opioid "fall") |

That is 10 problems in 5 answers (4 of them minor). One new anchor; no change to any existing anchor. Five answers bumped. Changed lines: 1 short answer (Martin),
1 but (Chicca), 1 rate (insects). No card changed, and no answer changes its direction or certainty.

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1403.json and v65_w1404.json with `--text /home/claude/v65-scratch/h31/text --all`: 42 and 44 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 20 hard failures, none from these files: all are cl_gen_drug_busts_overdoses in `data/claims/general.json` citing kral_2025 and
  sc_kral_2025, whose reference record and study card are not yet in place (w1401's applied patch).
