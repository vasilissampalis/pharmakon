# Claim writer 849, round pdf-2026-12-03: what addiction is (questions 7 and 8)

Files: `data/claims/_incoming/pdf1203_w849.json` (two new drafts), `data/verification/pdf-2026-12-03/849_simple.json`.
No existing claim answered either question, so no patch; related answers are linked by name (most people not becoming
dependent, recovery, genes and the home, words and labels, Rat Park). Both ids are already on `pages.json` "myths".

## `cl_gen_brain_disease` (section 14): "Is addiction a brain disease?"

Rests on McLellan et al. (2000), Lewis (2018), Hall et al. (2015), Heyman (2013), Hart (2017) and one Nutt et al. (2015)
anchor; Lopez-Quintero et al. (2011, remission) only to check that its predictors include no treatment variable (Tables
3–4: none). Very low (low, minus risk of bias, indirectness, imprecision); contested, six-part box; draft (narrative
sources only). The box shows both sides' overstatements: McLellan compares any
return to use with symptom recurrence needing care (by its own figures 10–45 in 100 back to dependent use, editors'
calculation) and switches diabetes type; Lewis cites Lopez-Quintero for recovery without treatment, a between-person
correlation for prefrontal "rebound", Rat Park as universal; Hall cites books without figures; Hart cites nothing.

Missing: Volkow, Koob & McLellan (2016), https://doi.org/10.1056/NEJMra1511480 (the model's own case).

## `cl_gen_dopamine` (section 4): "Is addiction just dopamine?"

Rests on Nutt et al. (2015) only; Figures 1–2 measured on 300-dpi renderings. Very low (same downgrades); draft. Status
"replicated" (amphetamine release in 9 studies, small THC changes in 3), but the heroin null rests on two studies, one by
the authors: the editor may prefer replicated-same-team. The abstract's "not in opiate dependence" contradicts its body
and Figure 2; the claim says so.

Missing (no DOIs printed): Daglish et al. (2008), Watson et al. (2013) on heroin; Stokes et al. (2009), Bossong et al.
(2009) on THC; a systematic review (Ashok et al., 2017, is a record only).

## Myth-or-fact items

Four, all false: "Once someone is addicted, they stay addicted for life"; "A brain scan can show whether someone is
addicted"; "All addictive drugs work by flooding the brain with dopamine"; "With fewer dopamine receptors, you get less
of a high from stimulants". Each keyed under every page of its answer.

## For the editor

- Dopamine pages add `amphetamine` to the brief's list (Figure 1's consistent release is amphetamine data).
- Dopamine how-point 3 reads at grade 8.2 (chemical names); other lines within target.

## Cards and records against the PDFs

- `sc_mclellan_2000`: locators one paragraph off: "Pathophysiology, 4th" is the 5th (p. 1691); "Comparing Treatments…,
  2nd/3rd/4th" are the 1st/2nd/3rd (p. 1693). Numbers match.
- `mclellan_2000` record: page "1689" only; the article runs 1689–1695.
- Not on `sc_lewis_2018`: the one human source for poverty and low status lowering D2/D3 receptors (ref 72) is, by its
  title, a study of social exclusion; the receptor studies cited are in monkeys.
- Not on `sc_mclellan_2000`: its source for dopamine impairment 3 months after cocaine (Volkow et al., 1991, 1992) has
  titles about brain metabolism.
- `sc_nutt_2015`, `sc_hall_2015b`, `sc_heyman_2013`, `sc_hart_2017`: no disagreement; figure readings agree within half a
  point.
