# h37 editor's full read, group D, 18 December 2026

I read writer 1708's three new answers (`data/claims/_incoming/v65_w1708.json`) in full against each paper's PMC full text
(`v65-scratch/h37/text/<reference>/pmc.txt`): the statement, population, exposure, comparator, plain, magnitude, limits, grade notes and
reasoning, the lines (q, short, but, how, rate) and every myth-or-fact card (`data/verification/v65/h37/w1708_simple.json`). The fixes were
applied by `scripts/editor/apply_h37_D.py`, which writes nothing unless every replacement matches exactly once. Writer 1705's answers were not touched.

- 12 problems in 3 answers; three new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read D)". No checked anchor changed.
- No question, line or card names an amount, dose, timing, route or how-to-take. Methylphenidate: the amounts stay only in the statement as the
  study's condition, with no number; the authors' advice on taking it before tests is not reported. Vaccaro: no amount per square of paper appears
  anywhere (only the editors' ratio, now "more than 200 times"); how the paper is used or dried is left out.
- Children (Pelham): facts only, no advice to start, stop or change a medicine.
- At most one quotation per answer, none over 15 words. Every question is 9 words; the short answers are 30, 27 and 29 words.
- Checks: `v65_anchorcheck.py --all` on v65_w1708.json, 29 anchors, 0 to fix. Schema (`schema/claim.schema.json`, Draft 2020-12): 0 errors.
  `validate.py`: 114 hard failures, all the known ones (patched answers pointing to this batch's study cards still in _incoming: sc_bailey_2026,
  sc_bowman_2023, sc_dobischok_2023, sc_elliott_2026, sc_hofe_2024, sc_hsu_2021, sc_lewer_2022, sc_rieser_2025, sc_ross_2020).

## cl_mph_school_learning (Pelham 2022), 0.3.1 → 0.3.2

1. **Statement: higher test scores on the medicine "already before the teaching (0.6 more of 20 ...)".** The 0.2 and 0.6 are the main effect of
   medication, averaged over pre-test and post-test; the paper says the acute effect showed "at both pre-test and post-test" (Discussion ¶3). Fix:
   "at the start of each unit as at its end (on average 0.6 more ...)".
2. **Statement limits, population, indirectness: the group measured named wider than it was.** The trial excluded children with an IQ below 80,
   "documented intolerance to methylphenidate or a failed trial of sustained release methylphenidate at full therapeutic doses", and others
   (Method > Participants ¶3). Fix: new anchor; added to the limits ("left out children known not to tolerate methylphenidate or not helped by an
   earlier full trial of it"), the population and the indirectness note (no number of any amount).
3. **Plain and how[1]: "about half as many class rules than".** Fix: "as".

Every figure stands against the Abstract, Method, Results and Discussion (173; 7–12, mean 9.2; 77%, 86%, 10%; 2014–2016; eight weeks; 25 min, 12 days
over three weeks; 80% lowest amount; 99%; 20 and 12 items; 4.8→6.6 d 0.80 0.68–0.91, p .15, .73; 8.4→14.7 d 2.00 1.87–2.14; 11.9/11.3 d 0.19
0.05–0.32 p .007, .75; 0.2/0.6, 1.7/3.0 points; 37% 6.7/5.0; 53% 1.9/3.9; p < .001). The q, short, but, how[0, 2, 3], rate and both cards stand.

## cl_gen_addict_word_snap_judgments (Ashford 2018), 0.3.1 → 0.3.2

1. **Statement: 'relapse' and 'recurrence of use' "tied to 'bad' about equally".** Both were the strongest associations and "not significantly
   different from each other (p = 0.833)" (Results > Implicit associations ¶5; 'recurrence of use' was slightly higher, 2.016 against 1.940). Fix: "both
   tied most strongly to 'bad', not significantly differently".
2. **Statement, how[2]: 'medication-assisted treatment' read as the stigmatizing term.** The authors: its association "was not significantly
   different among the positive or negative", so the data do not support that it elicits stronger negative bias (Discussion ¶4). Fix: new anchor;
   added to the statement and how[2].
3. **Plain: "when the same volunteers read a short story ..., swapping 'addict' for person-first words".** Each volunteer read one story, assigned at
   random within the group (Methods > Procedure ¶1); nobody swapped. Fix: "when each volunteer read one short story about a woman, picked at random,
   the wording (a label such as 'addict' or person-first words) made no clear difference".
4. **But: the authors' own reading of the null left out.** They "believe that our current sample size ... was ultimately too small" (Discussion ¶6).
   Fix: "..., and that the story test may have been too small."
5. **general card "a short story with person-first words made readers keep less distance than one with 'addict' did" (false).** The study found no
   clear difference and the authors call the test too small, so it cannot show the opposite either. Fix: "keep clearly less distance" (the why already
   carries the hedge).

The Results are followed where the Discussion contradicts them (all four labels differed from their person-first counterparts, Results ¶2, ¶3, ¶4, ¶6).
Every figure stands against the Methods and Results (1,288, 1,126, 162; 75.8%, 88.8%, 43.18, 40.5%, 64.1%; 98,000; 2.395/2.069 p 0.001; 2.169/1.862
p 0.007; 2.436/2.031 p < 0.001; 2.413/2.218 p 0.010; 1.940/2.016 p 0.833; 1.426/0.900; 1.990/1.701; 1.413, 1.264/1.024; F 1.286 p .280, 1.001 p 0.369,
1.501 p 0.226; 1.27 p 0.001; 0.88, 1.15; 1.79, 1.33; 1.28, 1.37). The q, short, how[0, 1, 3], rate and the first card stand.

## cl_scb_prison_paper (Vaccaro 2025), 0.2.1 → 0.2.2

1. **Statement, plain, how[2], a card: the harm the authors draw from the uneven spread left out (the most serious problem of this group).** "Due to
   uneven distribution on the paper and the different potency of the SCRAs employed, the psychoactive effects can vary greatly and be unpredictable"
   (Results and Discussion > Seized Paper Analysis ¶2; the finder's note asked for it: "unpredictable strength"). Fix: new anchor; added to the
   statement, plain, how[2] and the why of the synthetic-cannabinoids card "every piece held about the same amount" (false).
2. **Exposure: "Paper soaked with ... 5F-MDMB-PINACA, sent into prison".** The paper says only that the sheet was seized by HM Prison Service (Material
   and Methods > Seized Paper Sample ¶1); how it came in is not reported. Fix: "seized in a prison (how it came in is not reported)".
3. **Statement and magnitude "about 212 times"; plain, short and card "about 200 times".** Table 3: 55.1 (17A) against 0.2591 (11C), nearly 213. Fix:
   "more than 200 times" throughout (anchor 2's "about 212", a checked anchor, is left as it is).
4. **Short: "Yes." first, the uneven spread last.** The surprise is that one sheet gives no way of knowing how much a piece holds. Fix: "Yes, and
   unevenly: on a sheet seized in a UK prison, every square tested held a synthetic cannabinoid, but one held more than 200 times as much as another."
   (29 words).

Every figure stands against the Abstract, Introduction, Material and Methods, Results, Table 3 and the Conclusions (A5, October 2018, April 2019; roughly
316 units; 39; 119%, 22%; two to three orders of magnitude; 52% of 1250; 46.7%; 48%, 2015–2020). The q, but, how[0, 1, 3], rate and the second card stand.

## New anchors

- cl_mph_school_learning [10]: pelham_2022, Method > Participants, 3rd paragraph (exclusion criteria), qualifies.
- cl_gen_addict_word_snap_judgments [10]: ashford_2018, Discussion, 4th paragraph ('medication-assisted treatment' not tied more to the negative), qualifies.
- cl_scb_prison_paper [6]: vaccaro_2025, Results and Discussion > 5F-MDMB-PINACA Quantification > Seized Paper Analysis, 2nd paragraph (effects can vary
  greatly and be unpredictable), supports.

Counts: Pelham 3, Ashford 5, Vaccaro 4; 12 problems, 3 new anchors, 0 checked anchors changed.
