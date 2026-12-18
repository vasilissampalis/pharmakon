# Writer 1706, batch h37: report

## Myth 1, "Does CBD oil ease stress?": new answer `cl_can_cbd_stress_placebo` (cannabis, section 12)
Rests on winkler_2025 (PMC12664194), 13 anchors, new slim card `sc_winkler_2025`. Randomised three-arm trial, 180 stressed German students: CBD oil no better than a dummy oil on any outcome (stress d = 0.16, −0.21 to 0.54); both oils beat no oil. Grade: high, down 1 risk of bias, down 1 imprecision: low; single-study; relation does-not-detectably-change. One quotation (Conclusions). Myth section m-cannabis; pages cannabis. Related answers not repeated: cl_can_mental_health_treatment, cl_can_cbd_labels, cl_can_cbd_liver.

Places where the paper disagrees with itself:
- Table 3 prints the CBD group's 22 of 52 with a reliable fall in depressive symptoms as 19.7% (42.3% by our calculation). The statement says so; the lines leave the number out.
- The abstract names a 4-week follow-up, and the Methods say side effects were asked about. The Results report neither. The answer says so.
- The legends of Figures 3 and 4 look swapped. No figure value is used.

## Myth 2, "Do Valium-type pills cause dementia?": patch to `cl_benzo_dementia` (0.4.2 to 0.5.0, minor)
`patch_v65_w1706.json` adds hofe_2024 (PMC11218055): 12 anchors, new slim card `sc_hofe_2024`. Rotterdam cohort: no overall link (HR 1.06, 0.90 to 1.25). The highest total of anti-anxiety types went with more dementia (1.33, 1.04 to 1.71). People who had used them showed faster hippocampal shrinkage on brain scans, with no rise for heavier use. Certainty stays very low and status contested. The lines replace the old ones in full, under myth section m-everyday.

Places where the paper disagrees with itself:
- Abstract: 2,697 people (49.5%) had used them. Results: 2,701 (49.6%).
- The 345 people still using are given as "12.8% of participants". That is 12.8% of the people who had used them, and 6.3% of everyone.
- The abstract dates the first visits 2005–2008. The Methods say 2002–2008.
- The amygdala interval is printed as fully below zero for a result the text calls only a trend. That figure is left out.

## Checks
- Anchor check: 25 of 25 anchors clean.
- Both claims pass the schema.
- Patch dry run: clean.
- Both cards: check_card ok.

## For the editor
- The author's surname is "vom Hofe" in Crossref's record (given name "Ilse vom"). The finder's notes say "von Hofe". I wrote "vom Hofe".
- The CBD myth still has to be added to the "myths" list in `data/site/pages.json`. I did not touch it, because it is not one of my files.
