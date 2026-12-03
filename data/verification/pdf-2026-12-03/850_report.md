# Claim writer 850 (round pdf-2026-12-03): who stays addicted, and who can choose

Files: `data/claims/_incoming/pdf1203_w850.json` (two drafts), `patch_pdf1203_w850.json` (dry run passes, not applied),
`850_simple.json`, `850_calculations.py` (all editors' calculations). Every number was checked on its PDF page; Robins (1974) and
Shewan & Dalgarno (2005) on rendered pages.

## cl_opi_vietnam_veterans (patch, 0.1.3 → 0.2.0): low, unchanged
Robins, Davis & Nurco (1974), 12 anchors. First-year outcome of men first addicted in Vietnam from Table 3, no longer read off
a figure: addicted again 2% of 90 (random sample), 7% of 341 (urine-positive sample); 65% and 61% used no narcotics. Checks:
blind interviews, urine at interview, military records; repeated heroin use and withdrawal behind self-reported addiction.
Versus the 1993 lecture: its 5% cites this paper, which prints only 2% and 7%; the two papers' 12% are different groups and
times; the 1974 95% compares prevalences, not the same men. Same cohort, counted once.

## cl_gen_remission (patch, 0.5.2 → 0.6.0): very low, unchanged
Lopez-Quintero et al. (2011, Addiction), 6 anchors: projected remission (end of every dependence sign, recalled ages, no
intervals) within a year 3.0–8.6%, a decade 18.4–75.8%, a lifetime 83.7–99.2%; why these differ from Heyman's figures already
in the claim. No treatment data; no heroin.

## cl_gen_choice_animals (new): very low, single study
Venniro et al. (2018): rats chose a peer over methamphetamine or heroin on about 11–14 of 15 trials, "addicted" rats too;
delay or footshock moved choice toward the drug. Down for SYRCLE high and preclinical indirectness; the title's "prevents
addiction" shown as untested. Rat Park and cocaine-voucher answers linked, one sentence each.

## cl_opi_controlled_use (new): very low, single study
Shewan & Dalgarno (2005): 126 never-treated, never-imprisoned people in Glasgow; ordinary lives beside real harms (a quarter
near-daily, 6 of 85 into treatment, 4 with breathing difficulty involving heroin). Down for self-report, network recruitment,
a third lost.

## Myth-or-fact items
Six new, each keyed by every page it bears on (the remission item not under heroin, which the survey did not cover).

## For the editor
- No new page needed; all four ids are already in the myths list (`data/site/pages.json`).
- The site's two remission items define recovery as "not counting as dependent for a year": right for the survey-wide figure,
  not for the curves by drug. Reword when re-stamping.
- The Vietnam picture now shows 2, 7 and 12 in 100 (was 5 and 12).

## Cards and records against the PDFs
- `sc_robins_1974` misses that p. 41's "more than two-thirds had no use" contradicts Table 3 (65%, 61%).
- `sc_lopez_quintero_2011b` does not note that the printed decade values sit at 9 years in Figure 1 (Heyman's ten-year
  figures at 10), nor that the curves reach half their lifetime totals about a year before the printed 14, 6 and 5 years.
- `sc_venniro_2018`, `sc_shewan_2005` and all four records match; the `lopez-quintero_2011b` correction note calls Pérez de los
  Cobos the second author (he is third).

## Not read (no DOIs printed unless given)
Robins et al. (1980), three-year report; Robins (1973; 1974) monographs; Moos & Finney (2011), Addiction 106:670–671; Venniro's
Supplementary Information (10.1038/s41593-018-0246-6); Shewan et al. (1998); Gossop et al. (1995).

validate.py will warn on "addiction"/"addicted": the studies' constructs; nobody is labelled.
