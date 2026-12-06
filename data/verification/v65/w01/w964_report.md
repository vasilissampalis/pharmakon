# Writer 964, batch w01: report (2026-12-06)

**cl_mdma_deaths_alone (new).** Based on Schifano et al. 2003 (np-SAD coroners' register, 202 deaths, England and Wales, 1996–2002). The paper disagrees with itself in three places:
- p. 521 gives 34 (17%) deaths with ecstasy as the sole drug, but the verdicts for that subsample (11, 65%; 5, 29%; 1) add up to 17.
- The abstract (p. 519) says "implicated in death" where the results say "found".
- The abstract gives MDMA as 86% "of cases", but that is 143 of the 167 confirmed cases, not of all 202.

The site's second-hand Parrott row (cl_mdma_deaths_medicines: 75 deaths, other drugs in 93%) comes from the same team's earlier BMJ 2003 paper, which this paper cites with n = 81. The two papers' figures differ. I did not reconcile them.

**cl_opi_sis_deaths_inside (new).** Based on Kennedy et al. 2017.
- The statement that no overdose death has been recorded inside a facility (p. 177) is cited to refs 6 and 8, not to any of the review's included studies, and it gives no counts. It is marked second-hand.
- In Table 2 (p. 172), the review gives the Vancouver deaths study's periods as "2 years before vs 2 years after". The primary paper's periods are 2.7 and 2.3 years.

**cl_opi_stopping_painkillers_overdose (new).** Based on Oliva et al. 2020. The abstract (PDF p. 1) gives "incidence of stopping" by length of treatment as 32.0/8.7/22.7/36.6%. These match the share of patients in each length group (PDF p. 4), so the abstract appears to mislabel them. I did not use these figures. The main hazard ratios have no confidence intervals (Table 2 footnote).

**cl_nic_quitting_mental_health (patch, minor).**
- Added Parrott 1999 (an essay; findings second-hand, several of them the author's own studies) with 5 anchors.
- Corrected the depression figures to the journal's correction. Its wording: "should have been −0.23 (−0.37 to −0.09) for 'General'" (BMJ 2014;348:g2216).
- The Taylor PDF is no longer on disk, so the corrected anchor 5 is set back to ai-located for recheck against the correction.
- To write the patched lines I read w952_simple.json for this claim only.

**For the editor.**
- The task said substance "opioids", which is not a site slug. I used heroin and prescription-opioids instead.
- No paper went unused.
