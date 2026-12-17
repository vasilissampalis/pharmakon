# Writer 1208, batch h27: report (2026-12-17)

Three new answers, each from one PMC full text; no patches (no existing answer covers lawyers, the sex gap by birth cohort, or student sport;
cl_alc_lawyers points to cl_gen_better_off_youth, cl_alc_women_men_gap to cl_alc_aud_prevalence, without repeating them).

- **cl_alc_lawyers** (krill_2016, 15 anchors, very low, m-addiction): 20.6% of 11,278 US lawyers positive on the AUDIT; youngest highest. Notes.md said
  "low response rate": the paper says the participation rate cannot be calculated (convenience sample); written so. "More than other professions" rests
  on the authors' comparison with other studies: marked second-hand. Men screened positive more often on the full AUDIT, women more on the AUDIT-C: both
  stated. The paper has no income measure: indirectness rated down; nothing says lawyers are rich. Tables 1 to 5 are not in the text.
- **cl_alc_women_men_gap** (slade_2016, 16 anchors, low, m-everyday): ratios from Tables 5 to 7. Disagreements: the Results text gives the 1991–2000
  problematic-use interval as 0.9 to 1.5, which Table 6 gives for 1986–1990 (table followed; abstract agrees with the table). The Results text (and the abstract)
  place the 3.6 harm ratio in the earliest cohort; Table 7 has no estimate for 1891–1910 and gives 3.6 (0.4 to 30.4) for 1911–1920. That CI
  crosses 1, so the answer says the earliest harm ratio does not show a clear gap (notes.md's "3.6 times as likely to come to harm" would overstate it).
  "Mostly high-income countries" is not in the paper: written as "about three in four studies from Europe or North America" (editors' calculation 52/68).
- **cl_gen_sport_youth_drinking** (lisha_2010, 15 anchors, very low, m-everyday): a vote-counting review. Illicit drugs: the Results say 15 studies,
  the Discussion 16, and the counts add to 16: stated. Notes.md's "mostly US" is not in the text (countries are in Table 1, not in the text): left out.
  The authors call sport "protective" against smoking and illegal drugs in the Discussion; the answer keeps it a link (no longitudinal data).

Anchor check: 46 anchors, 0 to fix. Schema valid; cards check clean.

## Fix pass after checker 1214

Followed through the 5 corrected anchors and the line and card fixes the editor had applied. Lawyers: the 21 in 100 is now said to be of the
11,278 who answered the full test (plain paragraph too). Sex gap: the short line and one card now say 50 pooled studies, not 68, and the statement
names the Results text's misplaced 3.6 harm ratio. Sport: 'mostly cannabis' is gone from the plain paragraph, and 'higher drinking rates' is in
the statement. The sport-type limit now has its own anchor (4.1, 1st paragraph). The weak cards are replaced: 5 in 100 of the ratios show women
drinking more; half of the lawyers who had treatment feared others finding out; the sport-and-smoking link is not a cause. Washington State and
the database names stay only in the cards, where the paper's Introduction and Methods carry them. Anchor check clean; validate.py 0 hard failures.
