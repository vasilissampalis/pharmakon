# Writer 1032, batch h07 (2026-12-07)

**Myth 1, cold turkey after heavy drinking**: no new answer. The lines go under `cl_alc_withdrawal_delirium`, which is patched from Mayo-Smith (1997) with 4 anchors. The patch adds:
- the seizures in the placebo groups of five trials (1965 to 1983): 17 of 196 (editors' sum), 9 of them in the 1969 trial. Table 2 was read on the page rendered at 150 dpi (text layer misses most cells).
- the guideline's own words, without a rate: symptoms are frequently minor but can become severe, even fatal; many patients get through with minor symptoms and little or no medicine (3 cited studies, settings not given); seizures come early; past seizures and sedative-hypnotic misuse are risk factors; severe symptoms carry a significant risk if untreated.

The answer's verification status (ai-anchored) is left to the editor.

**Myth 2, depressant or pep**: new `cl_alc_stimulant_sedative`, from King et al. (2011), with 12 anchors cited by PDF page. The abstract stresses stimulation as a predictor. In Figure 5 (PDF p. 9), stimulation was not linked to the heavy drinkers' trajectory group (r = +0.06, P = .53). It did predict binge frequency in the GEE models (PDF p. 6). Both are stated.

**Myth 3, stopping benzos suddenly**: `cl_benzo_stopping_suddenly` is patched from Lader (2014), with 7 anchors. That review is not independent of Lader (2011): it has the same author, and its harms section draws heavily on the 2011 review. Its summary (p. 295) says "perhaps a third" of long-term takers get symptoms. Its body (p. 297) says "around 20%" of the people originally taking them are dependent, citing the author's own 1987 paper. They are not reconciled. The review gives no seizure rate and no study comparing sudden with gradual stopping.

Every paper added something. No automatic filter stopped any step.

## Fix pass (checker 1037), 2026-12-08
Mayo-Smith Table 2 (p. 145), seizure column, placebo rows, as read on the page image (150 dpi), for the whole-page re-check: Sereny and Kalant 1965 0/11; Kaim et al. 1969 9/130; Zilm et al. 1980 2/15; the 1983 diazepam trial 4/25; the 1983 lorazepam trial 2/15; Rosenfeld and Bizzoco 1961 not reported. Total 17/196 (editors' sum). Seizure timing, past seizures and sedative-hypnotic misuse now have their own anchors (pp. 146, 148); "severity varies greatly" removed. King: mediation is worded as the authors' suggestion; stimulation shows "no significant link" (r = +0.06). The benzodiazepines page now has one myth-or-fact card for this answer, because the checker removed the second.
