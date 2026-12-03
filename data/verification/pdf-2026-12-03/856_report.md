# Claim writer 856 (round `pdf-2026-12-03`): LSD myths

Files: `data/claims/_incoming/pdf1203_w856.json` (2 new claims), `data/claims/_incoming/patch_pdf1203_w856.json`
(1 patch, dry run passes), `data/verification/pdf-2026-12-03/856_simple.json` (3 answers, 6 myth-or-fact items).
All four PDFs read in full; every number used was checked in the running text, and the Passie tables (pp. 297, 298,
300, 304) and Nichols p. 142 on rendered pages.

**Patch `cl_xc_flashbacks` (item 30), very low, unchanged.** Patched rather than writing `cl_lsd_flashbacks`: the site's
answer asks the same question, so Halpern and Pope (2003) joins it as 8 anchors (the range almost none to 77 in 100
under definitions the authors call useless; prevalence "cannot be estimated even crudely"; people with no hallucinogen
history reporting the same things; the two comparison groups; no relation to how often a person had used). Status
single study → mixed and inconsistency −1, because the figures cannot be reconciled; the certainty was already at the
floor. Its figures are second-hand throughout and the statement says so.

**`cl_lsd_stays_in_body` (item 31), low.** Dolder et al. (2016), a registered crossover in 16 people, starts high;
−1 risk of bias (small, no blinding check, metabolite profile in 8 of 16, concentrations at the assay floor by 16–24 h),
−1 indirectness (the tissue half of the answer is animal data at amounts far above human ones, second-hand through
Passie et al., 2008, and nothing in people was measured past 24 h). Blood and urine alone would read moderate.

**`cl_lsd_body_toxicity` (item 32), very low, status mixed.** Two narrative reviews with no search method (starts low,
−1 risk of bias) plus Dolder for the measured physical effects. Mixed because Passie says no human overdose death is
documented and Nichols describes two. One quotation (9 words), the forensic review's "non-toxic and medically safe"
abstract claim, which its own method cannot carry.

**Cards against the PDFs.** No number disagreed. Two locators drift: the Passie card puts the chromosome and
teratogenicity findings in "Toxicological Data, 4th paragraph" (p. 297 has them in the 3rd), and the Dolder card ties
"effects lasted up to 12 h, up to 16 h in some" to the Results, where it is in the Discussion (PDF p. 14). Confirmed
from the page: Dolder's Table 1 renal clearance is printed 79 ± 36 mL/min against 1.32 ml/min in the text; Passie's
plasma figures for the Klock series (1000–7000 µg/100 mL) are unusable; Nichols's lethal-amount figures are animal
extrapolations.

**For the editor.** (1) `data/site/pages.json` → myths lists both `cl_lsd_flashbacks` and `cl_xc_flashbacks`; drop the
first. (2) The flashbacks answer sits in section 5; persisting perceptual symptoms belong in section 9 — I did not move
it. (3) Its site question ("Can I get flashbacks after LSD or psilocybin?") may want the myth wording I used.
(4) Pregnancy and teratogenicity (Passie p. 297, second-hand) would make a separate answer; not written here.

**Not read, each would change something.** Klock et al. (1975), Clinical Toxicology 8(2):191–203 (no DOI printed);
Griggs & Ward (1977), J Ky Med Assoc 75(4):172–173; Fysh et al. (1985), Forensic Sci Int 28(2):109–113; Schmid et al.
(2015), Biol Psychiatry 78(8):544–553, doi:10.1016/j.biopsych.2014.11.015; Dolder's online supplement; Halpern et al.
(2001), the peyote abstract behind the prevalence argument. No filter stopped any step.
