# Claim writer 860 (pdf-2026-12-03): hangover cures, coffee and heart rhythm, nicotine and cancer, vapes for quitting

All five PDFs read in full; editors' arithmetic in `860_calculations.py`.

## Claims

**43. `cl_alc_hangover_cures`** (new; section 12; alcohol). Pittler et al. (2005), systematic review to January 2005: 8
single-day trials, one per remedy, 10–109 people (340 randomised). Five null; three positive, each with a weakness the
review leaves out (tolfenamic acid: intake unmeasured; borage: unpublished, 18 of 40 analysed; yeast: 3 single symptoms,
though the abstract groups it with overall scores). None of the 38 remedies in its internet box was tested. **Very low**
(high −1 bias −1 indirectness −2 imprecision); insufficient evidence; single study. Links `cl_alc_nac_hangover`, not
counted. Would update it: Jayawardena et al. (2017) https://doi.org/10.1002/hup.2600; Roberts et al. (2022)
https://doi.org/10.1111/add.15786.

**44. `cl_caf_heart_rhythm`** (new; section 6; caffeine). Marcus et al. (2023): premature atrial beats 58 against 53 a day
(primary, null); premature ventricular beats 154 against 102 (secondary, multiplicity unadjusted, means only); more steps,
36 minutes less sleep. Kim et al. (2021): HR 0.97 per step of coffee, mostly atrial fibrillation; coded premature beats
null. **Low** (trial: high −1 bias −1 imprecision); the cohort alone would be very low and is labelled an association.
One research group: not counted as replication. Neither paper measured felt palpitations: said plainly. Not read: the
trial's supplement; Dixit et al. (2016) https://doi.org/10.1161/JAHA.115.002503.

**45. `cl_nic_cancer`** (new; section 9; nicotine), not a patch: `cl_nic_smoke_or_nicotine` asks a broader question,
rests only on the 2014 report and is a held section 7 draft. Murray et al. (2009): gum HRs near 1 for lung,
gastrointestinal and any cancer; smoking during the trial predicted lung cancer; at 2 pieces a day the lung interval
reaches about 1.25 (editors'). The Surgeon General's verdict (inadequate) from card `sc_hhs_2014` (not re-read; no web);
its human data are the same cohort, counted once. **Very low** (low −1 −1 −1); insufficient evidence; single study.

**46. `cl_nic_vapes_stopping`** (patch 0.1.2 → 0.2.0; dry run passes). Hajek 2019 was not an anchor, but its data sit
inside the Cochrane pool (the review's card names it among included trials compared with nicotine replacement). Three
qualifying anchors add observed 1-year rates (18.0% against 9.9%, weekly support, UK services), quitters still vaping (80%
against 9% on nicotine replacement) and the limits. Counted once: rating and status unchanged. The forest plot listing
the 11 pooled trials was not read: worth a glance.

## Myth-or-fact items

Eight: alcohol 3, caffeine 2, nicotine 3 (one new for the vape patch; its existing item untouched).

## For the editor

- `cl_nic_vapes_stopping` is section 7 and absent from `senior-gate.json`: held off the site; v0.2.0 needs his approval.
  Not on the myths list.
- `cl_alc_hangover_cures` is section 12 as proposed; the other hangover answers are section 7, and the NAC one is held,
  so its cross-reference may point to an answer not yet shown.
- `pittler_2005`: Online First PDF (pages 1–4), anchors "PDF p. N"; not in `data/access/pdf-page-basis.json`.
- `cl_nic_smoke_or_nicotine` repeats the report's 3,220 followed; the paper analysed 3,320.
- `check_anchor_numbers.py` flags five Kim numbers only because JAMA prints thousands with thin spaces (386 258).
- An as-treated result by number of coffees (Marcus) was left out: it breaks randomisation and would read as an amount.

## Cards and records against the PDFs

No disagreement in `sc_pittler_2005`, `sc_marcus_2023`, `sc_kim_2021`, `sc_murray_2009` or `sc_hajek_2019`: every reporting
issue they list was confirmed at its stated place. Reference records match the PDFs (corrections already recorded).
