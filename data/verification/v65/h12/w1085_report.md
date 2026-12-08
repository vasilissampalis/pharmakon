# Writer 1085, h12 (2026-12-08)

## Myth 1: quitting opioids without medication: NEW `cl_opi_detox_vs_medication_deaths` (19 anchors)
Rests on Larochelle 2018 (Massachusetts linked records, 17,568 overdose survivors; time-varying Cox, Table 2 read on the page picture) and Ravndal & Amundsen 2010 (276 people leaving drug-free inpatient treatment in Norway; 8-year death register). Leans on `cl_opi_treatment_mortality` and does not repeat it. Very low, single study for each part.

- **Page files shifted by one (larochelle_2018):** PDF page 1 is printed p. 137, the abstract page, not a cover. `pcover1.txt` = p. 137, `p137.txt` = p. 138, and so on. Each page's footer shows this, and the page picture of Table 2 shows printed p. 143. The anchors cite the true printed pages. Against the shared text folder, 10 Larochelle anchors fail. Against a corrected copy (`/home/claude/v65-scratch/h12/w1085_textfix/`), all 19 pass. The editor should rename the shared files or check against that copy.
- Larochelle: the detox and residential terms of the model are only in Appendix Table 2, which was not on file. So the answer says the study gives no death rate for detox alone.
- Larochelle: the abstract gives naltrexone's opioid-related hazard ratio as 1.42; Table 2 gives 1.43. Naltrexone is not used.
- Ravndal p. 67: "29 (69%)" is not 69% (29/36 is 81%). Not used.

## Myth 2: is kratom addictive: PATCH `cl_kra_addictive` (13 new anchors, minor bump)
Adds Singh 2014 (293 men in Malaysia chosen for regular use) and Weiss & Douglas 2021 (cases, no denominator; the dosing analysis is not used).

- Singh p. 134 prints 151/293 as 73%. It is 51.5%, and the answer gives both.
- Singh's abstract says symptoms grow more severe with longer use, but the results (p. 134) find no difference. Its discussion (p. 136) says most had moderate craving; the results say 23% high and 77% low. The answer uses the results.
- Kruegel's retelling ("milder than classical opioids, 1-3 days") cites Singh 2016 and 2014. Singh 2014 gives 1-3 days for 64% only and does not compare with opioid withdrawal, so the statement now says this.
- The q was widened to "Is kratom addictive, and is it as addictive as heroin?" so the old myth is kept.
- For the editor: status is left as single-study, although two independent first-hand sources now show that dependence occurs. Whether to change it to replicated is your call.
