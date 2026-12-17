# Writer 1256, batch h28 (2026-12-18): report

Three new answers, all PMC full text (no patches; each leans on, without repeating, the answer the task named).

- **cl_nic_quit_after_lung_cancer** (nicotine, section 9; m-everyday; pages nicotine). Rests on parsons_2010: 8 anchors. No trials; 10 cohorts, early-stage disease; adjusted all-cause mortality HR 2.94 (non-small cell) and 1.86 (small cell); recurrence and second-primary figures; the 33% against 70% five-year survival is stated as a life-table model that assumes cause. Very low, replicated (10 studies, one direction). The funding and the declared conflicts (consultancy for cessation-drug makers; Pfizer conference costs) are stated.
- **cl_can_arrests_use** (cannabis, section 10; m-policy; pages cannabis). Rests on mian_2022: 7 anchors. No detectable link of arrests with past-year use or starting; links with perceived penalties; the perceived-risk link drops without CO and WA 2013. Very low, single-study.
- **cl_can_legal_youth_arrests** (cannabis, section 10; m-policy; pages cannabis). Rests on gunadi_2022: 8 anchors. Adult arrests fell 76.3% and 40.0%; under-18s showed no detectable change (intervals, editors' calculation: about -57% to +8% and -32% to +2%, so a fall is not ruled out); Black and White adult falls similar. Very low, single-study.

Where the paper disagrees with itself (stated in the answers or cards):
- mian_2022: the abstract says 2002-2013, Data says 2003-2013. 'Great risk' 0.80 (-0.16 to 1.8) is marked p < .05 although its interval includes zero. 'No punishment' is -2.94 in Table 2 and -2.79 in the text. Community service is p < .05 in the abstract and p < 0.001 in the text. The abstract's arrest range is 0.04-5.63, Table 1's 0.00-5.63. The title's "increase" is causal wording for an association.
- parsons_2010: "five studies" on all-cause mortality are listed as four non-small cell and two small cell.
- notes.md lead for gunadi ("no narrowing of the gap"): the paper tested whether the percentage falls differed (they did not). I worded it as the authors' conclusion, not as a measured gap.

Left out: gunadi's Table 1 baseline rates (descriptive only; the arrest gap is in cl_can_legal_arrest_gap). Nothing was stopped by a filter.

Checks: anchor check 23 of 23 clean; claim schema valid; check_card.py passes all 3 slim cards.
