# Writer 1031, batch h07 (rest of the myth list, batch 7; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h07/_common.md` (paths, files,
hand-over; N = 1031 there). Then this file. Date to write: 2026-12-07. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).

## Myth 1: "Does a little alcohol raise your risk of cancer?"
- Paper: Bagnardi et al. 2013 (`bagnardi_2013`; Annals of Oncology, meta-analysis of light drinking and cancer). The site has `cl_alc_cancer_light` (Bagnardi 2015 and others), `cl_alc_cancer_sites`, `cl_alc_cancer_burden` (read; do not repeat). PATCH `cl_alc_cancer_light` with what the 2013 analysis adds (which sites, how big, how many studies, its own limits); say whether its studies overlap the 2015 review (likely: same team), and do not count it as independent replication if so. `myth_section`: `m-everyday`.
## Myth 2: "Is it fine to drink a lot at the weekend if you don't drink during the week?"
- Paper: Roerecke & Rehm 2010 (`roerecke_2010`; American Journal of Epidemiology, irregular heavy drinking and heart disease, meta-analysis). Check for an existing answer (search claims for "binge", "heavy_episodic", "pattern"). NEW `cl_alc_binge_pattern_heart` (or patch): in people whose average drinking is moderate, what irregular heavy occasions did to the risk of heart disease compared with steady moderate drinking, with the review's own limits (observational, how heavy was defined). `myth_section`: `m-everyday`.
## Myth 3: "Do women and men handle alcohol the same way?"
- Paper: Frezza et al. 1990 (`frezza_1990`; NEJM, first-pass metabolism and gastric alcohol dehydrogenase in women and men; SCANNED, see _common.md). The site has `cl_alc_cirrhosis_women_men` (read; do not repeat). NEW `cl_alc_women_men_blood_levels`: who was studied (how many, which groups, including the people with alcohol use disorder in the study), what was measured, what differed and how much; that it is a small study from 1990, and what it did not test. `myth_section`: `m-everyday`.
