# Writer 1083, batch h12: report (2026-12-08)

## Answers
- `cl_opi_prescribed_overdose` (new, section 6, m-opioids): rests on Bohnert et al. 2011 only (7 anchors). Existing `cl_opi_stopping_painkillers_overdose` (stopping, Oliva 2020), `cl_opi_pain_addiction_rates` (addiction prevalence) and `cl_opi_after_surgery` (misuse codes after surgery) do not cover prescribed amount or schedule against overdose death, so no patch. Dose bands named only as highest and lowest; no milligram figure anywhere in the claim, lines or cards. Certainty low, single study.
- `cl_opi_long_term_pain_relief` (new, section 5, m-opioids): Krebs et al. 2018 (9 anchors) and Busse et al. 2018 (7 anchors). `cl_opi_pain_addiction_rates` is about addiction, not relief, so no overlap. Certainty moderate (randomized, down one for unmasked self-report and trial-level bias). Relation `does-not-detectably-change`, worded as no detectable advantage over non-opioid medicines, not "useless".

## Where a page disagrees with an abstract, table or card
- Krebs Table 1 (PDF p. 5) prints 36 (13) women in each group; the text gives 32 women (13.0%) overall. The text is used; noted in the anchor and the card.
- Busse abstract (PDF p. 1) groups anticonvulsants with comparators showing "similar" benefit, but the text (PDF p. 8) gives -0.90 cm (-1.65 to -0.14), slightly more pain relief with opioids, and the Discussion says so. The claim follows the text.
- Bohnert's Conclusions call the data a "prospective cohort"; it is a case-cohort analysis of existing records. The card notes this.

## Not used
- Bohnert's per-band milligram cut-offs, Krebs's and Busse's dose figures and Busse's dose meta-regression: amounts, left out by rule.
- Busse's sleep, social, role and emotional functioning outcomes: not needed for the myth.

## Cards
Slim cards written: sc_bohnert_2011, sc_krebs_2018, sc_busse_2018 (check_card clean). No supplements read (Busse and Krebs eTables).
