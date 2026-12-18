# Writer 1706, batch h37: report

## Myth 1, "Does CBD oil ease stress?": new answer `cl_can_cbd_stress_placebo`
Cannabis, section 12. Rests on winkler_2025 (PMC12664194): 13 anchors, new card `sc_winkler_2025`. A randomised trial in 180 stressed students found CBD oil no better than a dummy oil on any outcome (stress d = 0.16, −0.21 to 0.54); both oils beat no oil. Grade: high, minus 1 for risk of bias, minus 1 for imprecision, so low; single study. Section m-cannabis, page cannabis.

Where the paper disagrees with itself:
- Table 3 prints 22 of 52 as 19.7% (it is 42.3%). The statement says so; the lines leave it out.
- The abstract names a 4-week follow-up, and side effects were asked about. The Results report neither, and the answer says so.
- The legends of Figures 3 and 4 look swapped. No figure value is used.

## Myth 2, "Do Valium-type pills cause dementia?": patch to `cl_benzo_dementia`
Version 0.4.2 to 0.5.0. Adds hofe_2024 (PMC11218055): 12 anchors, new card `sc_hofe_2024`. No overall link (HR 1.06, 0.90 to 1.25). The highest total of anti-anxiety types: 1.33 (1.04 to 1.71). Faster hippocampal shrinkage on scans, with no rise for heavier use. Certainty stays very low; status stays contested. The lines replace the old ones in full, section m-everyday.

Where the paper disagrees with itself:
- Abstract 2,697 (49.5%) against Results 2,701 (49.6%).
- 345 still using is 12.8% of the people who had used them, not of all participants (6.3%).
- The abstract dates the first visits 2005–2008; the Methods say 2002–2008.
- The amygdala interval is printed below zero for a "trend". It is left out.

## Checks
- Anchor check: 25 of 25 clean.
- Schema: valid.
- Patch dry run: clean.
- check_card: both ok.

## For the editor
- Crossref spells the author "vom Hofe" (Ilse); the notes say "von". I used "vom".
- The CBD myth is not yet in the `pages.json` myths list; I did not edit that file.
