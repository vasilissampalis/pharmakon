# Claim writer 853, round pdf-2026-12-03: cannabis, the brain and the mind (questions 19 to 22)

Files: `data/claims/_incoming/pdf1203_w853.json` (2 new claims), `data/claims/_incoming/patch_pdf1203_w853.json` (2 patches,
dry run passes), `data/verification/pdf-2026-12-03/853_simple.json` (4 answers, 8 myth-or-fact items). Every number was checked in
the PDF; figure values were measured at 300 dpi and agree with the cards and with reader 839's script.

## Per claim

- **`cl_can_teen_iq`** (patch, 0.3.0 → 0.4.0; very low, contested, unchanged). Mokrysz et al. (2016) read in full instead of
  second-hand: IQ 2.9 points lower than expected from IQ at 8 and exams 11.6 points lower (about a grade per subject) in the 74
  teenagers with 50+ uses, both shrinking to 0.1 and 2.2 (p = 0.083) after adjustment, tobacco above all. The "did not differ"
  headline is tested as hard as a scare: intervals reach −3.7 IQ and −4.7 exam points; adjusting for tobacco smoked with the cannabis
  can remove part of a real effect (the paper never weighs this); outcomes at 15–16. Eight anchors; debate box extended; question
  now "Does using weed as a teen lower your IQ?" ("later in life" dropped: IQ measured at 15).
- **`cl_can_motivation`** (patch, 0.3.1 → 0.4.0; very low; single study → contested, with a new debate box; inconsistency −1
  added). Pacheco-Colón et al. (2018): 9 of 22 studies positive, 4 of them controlling other drugs; daily use without dependence
  not linked to apathy (d = .06), dependence and low mood were; two observational longitudinal studies the review over-reads as
  causal. Eight anchors.
- **`cl_can_brain_size`** (new; very low, single study, insufficient evidence). Weiland et al. (2015): no corrected difference in
  four regions, but no power analysis (80% power only for d ≈ 0.75 and 0.57), an unmentioned adolescent cerebellum difference
  (−3.7%, p = 0.033), comparison groups abstinent only 2 to 3 months.
- **`cl_can_high_thinking`** (new; very low: starts high, risk of bias −1, imprecision −2; single study). Hart et al. (2001): in 18
  near-daily smokers, tasks about 30% slower and premature responses doubled, digit recall worse, other accuracy unchanged but never
  printed. Written new rather than patching `cl_can_thc_impairment_duration`, which answers a different question (pooled driving
  skills over time); it links to it in one sentence.

## Card and record points

- No card disagrees with its PDF on any number I used. The cards' reporting issues are confirmed (Mokrysz Table 1 cell and Ed5a/Ed5b
  labels; Weiland's multivariate statistics; Pacheco-Colón's "4 of 7" against Table 1's 4 of 9; Hart's missing accuracy data).
- Curran et al. (2016) Box 1, as anchored in `cl_can_teen_iq` (anchor 28), gives 72 teenagers with more than 50 uses; Mokrysz's PDF
  has 74 with 50 or more. Curran's PDF is not on file, so Box 1 could not be checked; the claim now uses the primary figure.
- "About eight grades" for 11.6 GCSE points uses the paper's own yardstick (2.9 points ≈ two grades); equal 6-point grade steps would
  give about nine, but the paper prints no intermediate grade points.
- Reader 845's report on Hart (2001) was in the reports file when read; it matches the PDF.

## For the editor

- All four ids are already in `data/site/pages.json` → "myths" (m-cannabis); no new page needed.
- The existing motivation item "People who use weed several days a week are less motivated…" (false, v0.3.1) now reads firmer than
  the contested claim: its `why` should mention the mixed review. The two existing teen-IQ items still hold.
- Two questions were reworded into people's words (teen IQ; "Does weed make you lazy or unmotivated?").

## Not read (would change the answers)

Mokrysz's supplement (Tables S1–S7: exact intervals); Gilman et al. (2014), https://doi.org/10.1523/JNEUROSCI.4745-13.2014 (the study
Weiland set out to repeat); Lac & Luk (2018), Prevention Science 19:117–126, and Martz et al. (2016), the two longitudinal studies
behind the review's causal reading (no DOIs printed); Stiby et al. (2014), Addiction 110:658–668 (same cohort, school results).
