# Writer 955, batch s06: report (2026-12-06)

**cl_gen_sugar_addiction** (new, section 8, insufficient evidence, very low, contested, draft). Rests on Westwater et al. 2016 alone: a perspective review with no stated search or appraisal, so every figure is second-hand. 8 anchors (pp. 55–65). The supplement was sponsored by Rippe Health (p. 55). The authors declare no conflicts (p. 66). Rat findings are labelled as rat findings.

**cl_gen_oregon_decrim** (new, section 14, does not detectably change, very low, single study). Rests on Zoorob et al. 2024, read from the version corrected in October 2024 (only figure axis labels changed). 8 anchors (PDF pp. 1–9). Spencer 2023 and Joshi 2023 appear only as this paper describes them.

**cl_gen_drugs_crime** (new, section 14, is associated with, very low, replicated). Rests on Bennett et al. 2008. 9 anchors (pp. 107–118). It points to cl_meth_crime, cl_meth_violence and cl_gen_violence_three_ways without repeating them.

**cl_meth_violence** (patch, minor bump). Adds McKetin et al. 2014 (6 anchors, pp. 799–804). This is the hostility study that the answer had flagged as "not yet read". Certainty, relation and status are unchanged. The dose-response note now covers the adjusted within-person gradient (2.4 and 8.9). It is still not used to rate up: use and hostility were rated for the same month, and the data come from one team's cohort.

Where the paper disagrees with itself or a reader could slip:
- Bennett, Table 2 marks Holloway & Bennett 2004 (OR 20.94, 14.72–29.80) as NS, but Table 3 gives P 0.0001. Its interval shows it is significant.
- Bennett, abstract: "three to four times". The results give 2.8–3.8.
- Bennett, Table 7: the fixed-effect confidence intervals in the comparison-group rows are shifted by one row.
- Bennett includes the authors' own two studies, one of them the largest effect.
- Bennett: violence beyond robbery (3 studies) was not analysed.
- McKetin 2014: 9%/24%/52% are model predictions. The raw shares of months (9/21/44%) are the editors' sums from Table 1.
- McKetin 2014: 138 people were left out because their diagnoses were missing.

No paper added nothing. No study cards existed, so I wrote four slim cards (three in cross-cutting, one in methamphetamine). No automatic filter stopped any step.

## Fix pass after checker 958 (2026-12-06)
I followed every correction through. Oregon now describes a changepoint in the share of fentanyl seizure reports and says the interval fits a rise or a fall in deaths. Sugar uses the paper's wording on conditioned place preference, keeps the hedge on sweet taste, cuts the chow and weight detail, and states the Rippe Health sponsorship in the limits. Meth hostility now runs from pushing or slapping upward, and the NZ odds (1.6) are worded as only just clear (fix patch `patch_v65_w955_fix.json`). I restored four details that corrected anchors had dropped as new anchors: Westwater p. 66 (conflicts), Bennett p. 107 (Home Office funding), Bennett pp. 107/112 (abstract against results) and McKetin p. 804 (limits). I replaced four rejected myth-or-fact cards (cocaine, heroin, cannabis, fentanyl) with cards that give no amounts. The meth card no longer gives a number of days of use.
