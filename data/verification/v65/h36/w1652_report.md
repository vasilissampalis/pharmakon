# Writer 1652, batch h36: report

Two new answers. No existing answer covered either. Myth sections were not given in the task, so I took them from notes.md.

**cl_can_metals_blood** (cannabis, section 9, m-cannabis): mcgraw_2023, 12 anchors, very low certainty, single study.
- The paper prints its adjusted estimates as "μg/L higher" (blood cadmium 1.22). The model has a log link, the intervals sit around 1, and the median blood cadmium is 0.22 μg/L. So I read them as ratios, labelled the editors' reading. The lines give no size.
- Before adjustment, the medians were almost equal (Table 2). This is stated as a limit.
- The abstract's urine intervals (1.0 and −0.006) differ from the Results (1.06 and 0.99); the Results figures are used.
- The Discussion contradicts itself on lead in tobacco against cannabis use (similar, and also 26% higher), and its urine cadmium figures do not match Table 2. That comparison is not used.
- The rise in urine lead (p=0.06) is called not statistically clear, though the authors write "confirmed".

**cl_dmt_depression_iv_trial** (dmt-ayahuasca, section 12, m-psychedelics): erritzoe_2026, 14 anchors, low certainty, single study.
- At 2 weeks, the response and remission differences have intervals that include no difference. The 3-month result is open-label.
- All harms in Table 3 are stated.
- The sponsor, Small Pharma (now Cybin UK), ran and paid for the trial. The competing-interests statement is not in the PMC text.
- Table 1 and Table 2 swap the two groups' baseline MADRS; I follow Table 2. The text gives 10.5 years of depression, Table 1 gives 10.4.
- The MADRS range is not in the text, so it is not stated.

Checks: anchor check 26 anchors, 0 to fix. Both claims are valid against the schema. Both cards pass check_card.

## Fix pass (checker 1662)
Applied every correction. w1652_make.py no longer rebuilds the claims file, because the checked anchors were edited in place.
- Cannabis: the statement and plain paragraph now say the gap appears only after adjustment and that the unadjusted levels were nearly equal. The past-week line names its comparison group. New card, carried by the statement: the plant soaks up metals from soil, water and fertilizers.
- DMT: dropped the amount, and corrected "part B" to the 9-of-34 dropout wording. The sponsor "designed and supported" the trial (no longer "financed"). The plain paragraph compares side effects with the dummy (about 6 in 10 against 2 in 10).
- New anchors: erritzoe_2026, Results > Safety 4th paragraph (regret and suicidal thinking); erritzoe_2026, Methods > Trial oversight 2nd paragraph (HMR supervised the trial; the sponsor reviewed the data).
