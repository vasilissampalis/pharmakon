# Writer 1608, batch h35: report

**cl_mdma_ultimatum_punish** (new; mdma, section 5; m-psychedelics; pages mdma, psilocybin). Rests on gabay_2018 (10 anchors): two lab studies of men in the Ultimatum Game. MDMA (20, placebo crossover): fewer rejections of unfair first-person offers (OR 0.57), third-party not significant (p = 0.057), computer none; offers 55.7% vs 48.2%. Psilocybin (19, open-label, fixed order): fewer rejections of offers from a person (OR 0.48) and from a computer (OR 0.30).
- Disagreement: the abstract gives OR 0.42 for psilocybin; the Results give 0.48 (first-person) and 0.30 (computer). The answer uses the Results.
- "Without judging them fairer" (notes.md) is not in the paper: not used.

**cl_psi_smoking** (patch, 0.3.0 to 0.4.0; dry run clean; 10 new anchors, every old anchor kept). johnson_2026: open-label pilot RCT, 82 people; verified prolonged abstinence at 6 months 17/42 vs 4/40 (OR 6.12); side effects (blood pressure above 160/100 in 24 of 40, nitroglycerin once, headache 22 vs 4) and the authors' limits. Relation insufficient-evidence to is-associated-with; certainty very low to low; status kept single-study (the 2014 pilot had no comparison group and shares authors). The lines replace the old ones in full; the old nicotine card ("better than patches: false") must go.

**cl_psi_control_groups** (new; psilocybin, section 12; m-psychedelics; pages psilocybin, ketamine). hieronymus_2025 (9 anchors): comparison groups improved less in psilocybin trials (SMC 0.50 vs 1.12 and 1.00); drug groups similar (P = .55). Very low (indirect comparison starts low; minus 1 risk of bias, minus 1 imprecision). Leans on cl_xc_trials_blinding and cl_psi_miracle_cure.
- Erratum (PMC12426791, read on PubMed): it corrects only one author's conflict-of-interest disclosure. No figure changes.

Checks: anchor check 29/29 clean; schema valid (patched claim simulated too); 3 slim cards pass. The PMC texts carry no funding or conflict statements, except an award to gabay_2018's first author (cards: "not stated in the PMC text read").

## Fix pass (checker 1618)
cl_psi_smoking 0.5.1: NCT number and psilocybin amount out of statement/exposure; "registered" out of the grade notes; magnitude gives the 68 behind the cigarettes-a-day means; plain says blood pressure was not checked in the patch group. New anchors: Methods > Participants ¶1 (advertisements, unpaid); Discussion > Limitations ¶4 (contact time). MDMA plain names the offer types and the psilocybin comparison. Cards: no "proved"/"showed"; new nicotine card (rash, vivid dreams only on patches) and ketamine card (esketamine and psilocybin drug groups improved by about as much).
