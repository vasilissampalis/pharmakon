# Writer 917, batch s02 (6 December 2026)

**Myth 1, occasional ecstasy.** New `cl_mdma_occasional_use` (mdma, 9, draft, very low, single study), 8 anchors on
Jager 2007: what "now and then" was (cap 10 tablets, median 1.5, 15 of 25 once), the nulls on performance and brain
activity, the nulls for amount and recency with the 20-tablet re-run, the limits, and the scope (fMRI only; the cohort's
other measures are in other papers). Acute harms left to `cl_mdma_hyponatremia` and `cl_mdma_overheating` by id, figures
not repeated. Editor's call: the headline null already stands in `cl_mdma_holes_in_brain` from s01, so one sentence here
points to it; merging, or thinning that answer's Jager block, may be better. Parrott 2002 not used (not saved).

**Myth 2, spinal fluid.** New `cl_mdma_spinal_fluid` (mdma, 4, draft, very low, mixed), 6 anchors on McCann 2000: who
had a lumbar puncture and why, the four studies (two outpatient disagreeing, two inpatient from the authors' own
laboratory), the animal basis for reading low 5-HIAA as injury, the review's limits and its hedge. A patch of
`cl_mdma_csf_5hiaa` could not carry the procedure or the four studies, so this leans on it for the 1994 figures.

**Patch.** `cl_mdma_holes_in_brain` +8 anchors on Müller 2019 (16 studies, 356 against 311): transporter lower in 8 of
13 regions, no difference in the neuron and glial markers or basal-ganglia blood flow, no relation to lifetime episodes,
I2 59-88%, leave-one-out fragility, poor study quality, downregulation as an open reading. Statement, plain, magnitude,
population, outcome and three grade notes follow; rating and status unchanged; minor bump, dry-run clean.

**Papers against themselves.** Jager Table 1: footnote markers mean p < 0.05 for age and IQ, against p = 0.34 and 0.93
in the text and the table's own closing note (text followed). Müller: "consistently associated" in its highlights
against 5 of 13 regions null and 3 more lost on leave-one-out; episodes partly imputed at 3.0 tablets each; sign
convention opposite to Roberts 2016 (said in the statement).

22 anchors, 0 to fix; schema valid; slim cards `sc_muller_2019` (AMSTAR 2, moderate confidence) and `sc_mccann_2000`
(narrative review, high) pass `check_card.py`. Editor: add both answers to `data/site/pages.json` myths
(`m-stimulants`, `m-stories`).
