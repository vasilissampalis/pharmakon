# Claim writer 853, round pdf-2026-12-03: cannabis, the brain and the mind (questions 19 to 22)

Files: `data/claims/_incoming/pdf1203_w853.json` (2 new claims), `data/claims/_incoming/patch_pdf1203_w853.json` (2 patches, dry
run passes), `853_simple.json` (4 answers, 8 myth-or-fact items). Every number was checked in the PDFs; figure readings (300 dpi)
agree with the cards.

## Per claim

- **`cl_can_teen_iq`** (patch, 0.4.0; very low, contested, unchanged). Mokrysz et al. (2016) now read in full: in 74 teenagers with
  50+ uses, IQ 2.9 points below those with the same IQ at 8, exams 11.6 points lower; 0.1 and 2.2 (p = 0.083) after adjustment,
  tobacco above all. The "did not differ" headline is tested like a scare: intervals reach −3.7 IQ and −4.7 exam points; adjusting for
  tobacco smoked with the cannabis can remove part of a real effect, which the paper never weighs; outcomes at 15–16.
- **`cl_can_motivation`** (patch, 0.4.0; very low; single study → contested, new debate box, inconsistency −1). Pacheco-Colón et
  al. (2018): 9 of 22 studies positive, 4 of them controlling other drugs; dependence and low mood, not daily use as such, went with
  apathy; two observational longitudinal studies that the review over-reads as causal.
- **`cl_can_brain_size`** (new; very low, single study). Weiland et al. (2015): no corrected difference in four regions, but no power
  analysis (80% power only for d ≈ 0.75 and 0.57), an adolescent cerebellum difference its text omits (−3.7%, p = 0.033), comparison
  groups abstinent only 2 to 3 months.
- **`cl_can_high_thinking`** (new; very low: starts high, risk of bias −1, imprecision −2). Hart et al. (2001), 18 near-daily
  smokers: tasks about 30% slower, premature responses doubled, digit recall worse, other accuracy unchanged but never printed. Not a
  patch of `cl_can_thc_impairment_duration`, which answers another question (pooled driving skills over time); linked in one sentence.

## Card and record points

- No card disagrees with its PDF on any number used; the cards' reporting issues are confirmed.
- Curran et al. (2016) Box 1, as anchored in `cl_can_teen_iq` (anchor 28), gives 72 teenagers with more than 50 uses; Mokrysz has 74
  with 50 or more. Curran's PDF is not on file; the claim now uses the primary figure.
- "About eight grades" for 11.6 GCSE points uses the paper's yardstick (2.9 points ≈ two grades); equal 6-point steps would give
  about nine, but intermediate grade points are not printed.

## For the editor

- All four ids are already in `data/site/pages.json` → "myths"; no new page needed.
- The existing motivation item "People who use weed several days a week are less motivated…" (false, v0.3.1) now reads firmer than
  the contested claim; its `why` should mention the mixed review. The two teen-IQ items still hold.
- Two questions reworded into people's words (teen IQ; laziness).

## Not read (would change the answers)

Mokrysz's supplement (exact intervals); Gilman et al. (2014), https://doi.org/10.1523/JNEUROSCI.4745-13.2014 (the study Weiland
repeated); Lac & Luk (2018), Prevention Science 19:117–126, and Martz et al. (2016), behind the review's causal reading (no DOIs
printed); Stiby et al. (2014), Addiction 110:658–668 (same cohort, school results).
