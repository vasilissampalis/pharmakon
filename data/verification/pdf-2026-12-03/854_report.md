# Claim writer 854: cannabis, psychosis, lungs and the law (items 23–25), 3 December 2026

All three PDFs read in full; every number used checked on rendered pages (Frisher's figure tables at 300 dpi; Melchior's sideways tables at 170 dpi). Files: `data/claims/_incoming/patch_pdf1203_w854.json` (dry run passes), `data/claims/_incoming/pdf1203_w854.json` (schema passes), `854_simple.json`. In a scratch copy with the three cards merged, `validate.py` gives 0 hard failures.

## Claims

**23. `cl_can_schizophrenia_trends`** (0.2.4 → 0.3.0; 7 anchors). Frisher 2009: in 183 UK practices (≈600,000 aged 16–44 a year), new schizophrenia diagnoses flat 1996–2005 (18.9 → 17.9 per 100,000; p = 0.68), recorded prevalence fell (99.7 → 74.7); psychoses rose to 1999, then fell. No cannabis data. Editors' fit (reproduced): incidence −0.4%/yr (−3.5 to +2.7) includes the model's ≈+1.3%/yr, while prevalence (−4.0 to −0.8) excludes its ≈+0.9%. **Very low**, mixed; imprecision now −1. No longer review-only. Missing: Hickman et al. (2007, Addiction 102, 597–606) and Ajdacic-Gross et al. (2007, Schizophrenia Research 95, 9–18); no DOIs printed.

**24. `cl_can_smoked_lungs`** (0.4.1 → 0.5.0; 7 anchors) and **`cl_can_smoked_cancer`** (0.5.2 → 0.6.0; 5 anchors). Tashkin 2013 is a narrative review, so everything from it is second-hand. Lungs: tobacco-adjusted symptoms (NHANES III, Dunedin), the Los Angeles FEV1 decline against tobacco, airway inflammation (bronchoscopy, 10 people a group), emphysema on CT (1 of 75 against 17 of 92), infection and pneumothorax (case reports), and "far lower than tobacco" as a comparison of typical amounts, extended in the abstract to heavy use. Cancer: carcinogen content of the smoke, precancerous biopsy changes, the Kaiser and Los Angeles nulls, New Zealand 5.7 (14 cases), and North African studies confounded by tobacco. Both stay **very low**, mixed. Missing: Aldington et al. (2008, Eur Respir J 31, 280–286); Tan et al. (2009, CMAJ 180, 814–820).

**25. `cl_can_legal_young_people`** (new; 7 anchors). Melchior 2019 covers decriminalisation outside the USA and people up to 25, so it needed a new answer rather than a patch of `cl_can_legal_teens`, which it links. **Very low**, insufficient evidence, mixed. Decriminalisation and medical laws were too heterogeneous to pool (I² 99.5%, 100%). The recreational pooled SMD of 0.03 (−0.01 to 0.07) drops the only very-low-risk study (a rise in Washington, none in Colorado). AMSTAR 2 critically low; the abstract says more than the results. Missing: Cerdá et al. (2017, JAMA Pediatrics 171, 142–149); Sarvet et al. (2018, Addiction 113, 1003–1016).

Myth-or-fact items: 7 new (two on `general`).

## Cards and records against the PDFs

- `sc_frisher_2009`: the model figures are Introduction, **3rd** paragraph (p. 124) by METHODS counting (the card says 2nd). Its numbers and trend fits match.
- `sc_tashkin_2013`, `sc_melchior_2019`: no disagreement found. Tashkin's Vancouver 2.59 (1.58–3.62) is probably a misprint: the 2024 review in the lungs claim prints 2.39 with the same interval.
- The three reference records match the PDFs.

## For the editor

1. **Section 7.** Both lung answers are section 7. The lungs answer is approved at 0.4.1: once its new anchors are checked and the snapshot moves, the gate leaves it off the site until he approves 0.5.0. Hold the patch or route it to him. Nothing added compares routes.
2. His to-do page shows the cancer answer at v 0.5.3; the claim file is 0.5.2.
3. Hashibe et al. (2006) is on file (reader 865, round `-03d`). It should replace Tashkin's second-hand Los Angeles figures; the cancer patch could wait for it.
4. The existing myth-or-fact items of the three patched answers still hold under the new plain lines: restamp their `v`.
5. `cl_can_smoked_lungs` answers Tashkin's myth but is not on the `myths` list in `data/site/pages.json`.
