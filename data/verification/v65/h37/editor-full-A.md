# h37 editor's full read, group A, 18 December 2026

I read three answers in full against each paper's PMC full text (`v65-scratch/h37/text/<reference>/pmc.txt`). The first is the part of the
published cl_mdma_memory that writer 1701's patch and fix pass added this batch (Bailey et al., 2026: anchors 15 to 26, the new statement
sentences, magnitude, plain, population, lines and cards). The other two are writer 1702's new answers, cl_can_ibd_remission (Jugl 2026, Loeb
2025) and cl_dxm_depression_bupropion (Ashwin 2025). For each I checked the statement, plain, magnitude, limits, grade notes and reasoning, the
lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h37_A.py`, which writes nothing
unless every replacement matches exactly once.

- 16 problems in 3 answers; five new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's
  extracted text, page or locator changed.
- Known point (Bailey's resting EEG slope): already fixed in the writer's fix pass (0.5.1) and still right. The statement says the slope at rest
  was "only a trend over the whole head (p = 0.066), and significant over the back of the head only at electrodes chosen after looking at the task
  data" (Results > Resting state aperiodic slope ¶1); how[2] says "at rest only as a trend"; the plain and cards do not mention the slope.
- No question, line or card names an amount, dose, timing or how-to-take. Bailey's doses and Ashwin's mg stay out of every field; Loeb's propofol
  is given in the statement with no amount. The DXM answer gives findings only, no advice to start, stop or change a medicine.
- At most one quotation per answer, none over 15 words. Questions 11, 7 and 9 words; short answers 30, 29 and 30 words.
- Checks: `v65_anchorcheck.py` on v65_w1702.json (`--all`, 35 anchors) and on cl_mdma_memory's new anchors (3): 0 to fix. Schema
  (`schema/claim.schema.json`, Draft 2020-12): 0 errors in mdma.json and v65_w1702.json. `validate.py`: 117 hard failures, all the known kind
  (patched answers pointing to this batch's study cards still in `_incoming`, among them sc_bailey_2026). cl_mdma_memory's verification status goes
  back to metadata-verified until its three new anchors are checked: without that, validate.py fails it as ai-anchored with unchecked anchors.
- For the editor: Bailey's t(28) = 2.567 does not give p = 0.005 (it gives about 0.016, two-sided; d = 0.561 with 29 people gives t of about 3.0).
  The writer flagged this. The statement keeps the paper's p and d. Jugl's paper contradicts itself on which trials measured remission (Table 3
  rates Naftali 2021b and not Irving; the text and n = 150 point to Irving). The answer gives only "three trials, 150 people", which both readings support.

## cl_mdma_memory (patch w1701: Bailey 2026 part only), 0.5.2 → 0.5.3

1. **Statement and how[2]: "more power across several brain-wave bands after both drugs".** In the main analysis, the rise was significant only after
   MDMA: "the difference between sessions for the psilocybin condition was not significant" (p-holm = 1.0, d = −0.028; Results > EEG oscillatory
   activity ¶2). Both drugs showed rises only after the aperiodic activity was subtracted (¶2 of the next section). The abstract's "both groups" goes
   further than its own results. Fix: the statement adds "(in the main analysis significantly only after MDMA; after both once the background
   'aperiodic' activity was subtracted)". The magnitude gives both groups' figures. how[2] adds "(in the main test, only after MDMA)". New anchor.
2. **Statement: the authors' second reading was left out.** Without a control group, they also argue that "the persistence of effects at the 3-month
   follow-up may therefore be more consistent with a sustained drug-related change than with familiarity alone" (Discussion ¶9). The answer gave only
   the practice reading. Fix: one sentence added, which says this comes "still without a control group". New anchor.
3. **Limits: a smaller sample than planned was not named.** The study had 50 consenting and 48 dosed, "below our initial recruitment goal of 100
   participants", because resources ran short (Methods > Participants ¶1). Fix: "fewer people than planned (48 dosed, against a goal of 100)". New anchor.
4. **Plain: "29 ... and 29" reads as 58 people.** 16 people took both drugs (Methods > Participants ¶2; anchor 15). Fix: "(16 of them took both, months apart)".
5. **Plain, short and two cards: "a week or two later".** The test was 5 to 16 days after the dose (Methods > Study procedures ¶1; anchor 24). Fix: "5 to 16 days".
6. **Plain: "about the same after psilocybin".** The change was not significant (d 0.287, p = 0.134, BF10 0.57, which is only anecdotal evidence for
   no change; Results > Behavioural data ¶1). Fix: "not clearly differently after psilocybin".
7. **how[3]: "all were tested only after they started".** The statement says "almost every study". Jager et al. (2007), on the same page, tested
   people before they started. Fix: "almost every study tested people only after they started".

These figures check against the paper: 31 to 68; 46.79 and 49.59; 19/10 and 20/9; 21 years; 3 months; 100 uses; 1 to 16 and 5 to 16 days; 72 hours;
2 to 4 people; 160 letters, 25%, 21 trials; t, p, d and BF for both drugs; F(1,56) 9.066, p 0.004, 0.555, 0.621; 10 missing at 3 months; 0.253,
0.325; p-holm 0.014, <0.001, 0.039; d 0.388, 0.678, 0.289; BF 272.074; 40 adults aged 18 to 25, 3 weeks, d 0.599, CIs; p 0.066; theta and alpha
not correlated; the funding and the adviser role; the contract supply. The q, but, how[0], how[1], rate, population, exposure, comparator, outcome,
grade notes and the other two cards stand. Side effects were collected (a questionnaire) but not reported in this paper, and the answer says so.
One person was excluded before dosing for high blood pressure. That was not a drug effect, so it is not given as a harm.

## cl_can_ibd_remission (w1702; Jugl 2026, Loeb 2025), 0.2.2 → 0.2.3

1. **Statement, first sentence: "did not bring more remission ... and did not change the inflammation seen at endoscopy, in the four small
   randomised trials".** These were non-significant results: remission was measured in three trials and endoscopy in two, not in all four (Results >
   Qualitative evidence synthesis for RCTs ¶2; anchors 1, 2). Fix: "did not bring significantly more remission ... nor significantly change ...,
   in the small randomised trials".
2. **Statement: the reviewers' overall verdict was missing.** "Current evidence is inconclusive as to whether THC-containing cannabis products might
   have a positive effect in IBD" (Abstract, Conclusions). Fix: added before their conclusion on approved treatments. New anchor.
3. **Statement limits: "people with severe disease ... left out".** One trial enrolled people with moderate to severe disease. The paper says "most
   trials did not include patients with moderate-to-severe IBD or complex comorbidities" (Discussion ¶6; anchor 9). The limits also left out the
   dropouts the reviewers name ("notable attrition in select trials", Evidence ratings ¶6; anchor 5). Fix: "most trials without people with
   moderate to severe disease or complex other illnesses, and people with psychiatric or addiction diagnoses left out; notable dropouts in some trials".
4. **Statement: Loeb's sedation finding was left out.** Table 2 shows more propofol in total in those reporting cannabis use (P < .001), but not
   significantly more per minute (P = .082). The title and the authors' first finding rest on this. Fix: added with no amounts. New anchor.
5. **how[3], rate and the first cannabis card: all four trials' reports "did not match what they planned to measure".** The Discussion counts
   "Three of the four RCTs" (¶6; anchor 9). Results > Risk of bias ¶1 puts every trial at high risk, mainly for this reason, so the paper is not
   consistent with itself. Fix: "most reported outcomes that did not match their plans".
6. **Rate: "remission did not improve".** This was a non-significant result. Fix: "did not clearly improve".

These figures check against the papers: Jugl's 4 + 4 studies; 56, 32, 34 and 60; 56 to 70 days; n = 150, 88, 56, 180, 148, 122 and 88; the
non-interventional counts (four, two, two, two of three); the critical/serious ratings; FDA funding; the search to February 2026. Loeb's figures:
62 + 62; 60 Crohn's and 64 colitis; 2018 to 2022; 43/62 (69.4%) against 31/62 (50.0%), P = .044; 41 against 33.5 minutes; 71.0% and 74.2%;
P = .84; 11.3% and 6.5%; 82 endoscopists; the exclusions; no conflicts. The q, short, but, how[0] to how[2], plain, grade (high, −1, −1 = low)
and the second card stand.

## cl_dxm_depression_bupropion (w1702; Ashwin 2025), 0.3.0 → 0.3.1

1. **Short: "DXM brought depression into remission ... against 16 to 17 in 100 on comparison pills".** It was the combination that brought
   remission, and "comparison pills" leaves both comparisons unnamed (Supplementary Table 2; anchor 1). Fix: "No: DXM combined with the
   antidepressant bupropion brought depression remission to 40 to 47 in 100 adults in two trials, against 16 to 17 on bupropion alone or dummy
   pills." (30 words). The "but" line keeps "two short trials".
2. **Plain: side effects "more common on the combination" with no hedge.** Against bupropion alone, the difference was not statistically
   significant (RR 1.13, 0.84 to 1.52; Results > Meta-analysis ¶2; anchor 4). Fix: "(against bupropion alone, not by a statistically significant margin)".
3. **First DXM card's why: "Only two short trials so far".** This judged all research from one review. Ashwin searched to 2024 and found two. Fix: "The review found only two short trials."

These figures check against the paper: 46.5/16.2 and 39.5/17.3; 80 (43, 37) and 327 (163, 164); phases 2 and 3; 18 to 65; 6 weeks; RR 3.33
(1.39 to 7.94), P = 0.006; 72.9/64.6 and 61.7/45.1; 12.5/12.5 and 6.2/0.6; RR 1.13 and 1.00 with CIs; low risk of bias in all domains; no
conflicts; funding nil. The editors' 2.9 and 407 are marked as ours. The q, but, how points, rate, grade (high, −1, −1 = low) and the second card stand.

## New anchors (5)

- cl_mdma_memory: bailey_2026, Results > EEG oscillatory activity, 2nd paragraph. Task-EEG power rose in the main analysis only after MDMA (p-holm < 0.001, d 0.496); psilocybin not significant (p-holm = 1.0, d −0.028).
- cl_mdma_memory: bailey_2026, Methods > Participants, 1st paragraph. 50 consented and 48 were dosed, below the goal of 100.
- cl_mdma_memory: bailey_2026, Discussion, 9th paragraph. The authors argue that the gain at 3 months may fit a lasting drug effect better than familiarity alone.
- cl_can_ibd_remission: jugl_2026, Abstract, Conclusions. The evidence is inconclusive.
- cl_can_ibd_remission: loeb_2025, Results, 2nd paragraph, and Table 2. More propofol in total (P < .001), not significantly more per minute (P = .082); longer procedures.

## Counts

| Answer | Problems | New anchors | Version |
|---|---|---|---|
| cl_mdma_memory (Bailey part) | 7 | 3 | 0.5.2 → 0.5.3 |
| cl_can_ibd_remission | 6 | 2 | 0.2.2 → 0.2.3 |
| cl_dxm_depression_bupropion | 3 | 0 | 0.3.0 → 0.3.1 |
| Total | 16 | 5 | |
