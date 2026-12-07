# Writer 974, batch h01: report

**New answer `cl_opi_maintenance_works`** (methadone-buprenorphine, section 12, `m-opioids`): 18 anchors (12 Mattick 2014, 6 Wakeman 2020). Rests on the Cochrane review (retention and urine tests, against placebo and against methadone, with its GRADE) and on the US claims study (adjusted hazard ratios by pathway, with limits). Certainty moderate for the trials, low for the claims study; status replicated; draft. The "swap" worry itself was never measured: the answer says so and quotes the review's own line that methadone can maintain dependence.

**Patches** (minor bumps, 5 anchors each, Ebrahim marked as a review's counts, nothing pooled): `cl_alc_sleep_onset` (0.1.2) and `cl_alc_sleep_rem` (0.1.3). Anchor check clean on both files; claim schema valid; patch dry-run clean; slim cards pass `check_card.py`.

**Myth question:** `cl_alc_sleep_onset` now carries "Does a drink help you sleep?" (`m-everyday`). `cl_alc_sleep_stopping` is not patched (Ebrahim excluded alcohol dependence and adds nothing on stopping), but its question ("Does alcohol help sleep, and what happens when I stop?") overlaps, and its first clause (alcohol helps healthy people fall asleep) now sits against the pooled average. Editor to decide whether to reword.

**Places where a paper disagrees with itself (table or results used):**
- Wakeman abstract says "only" buprenorphine or methadone cut overdose; Table 2 also shows nonintensive behavioral health lower at 12 months (0.69, 0.56 to 0.85) and for acute care use.
- Ebrahim abstract says REM onset is significantly delayed at all doses; results say non-significant at moderate doses (5 of 7). Ebrahim says sleep onset is shorter in all studies; the 2025 pooled analysis found no detectable average shortening (stated in the patch).
- Mattick text gives 929 and benzodiazepine SMD 0.05 (-0.12 to 0.22); the summary table gives 919 and (-0.09 to 0.18); the table is used.

**Uncertain:** Wakeman's duration groups (grouped by days of buprenorphine or methadone, unadjusted) do not add up to the 5,123 initial-pathway group, so they are worded as a separate grouping.

**No anchor, one line each:** Wakeman added nothing to `cl_opi_treatment_mortality` (it concerns leaving treatment, and Wakeman has no death data), so that answer is not patched. No automatic filter stopped any step.
