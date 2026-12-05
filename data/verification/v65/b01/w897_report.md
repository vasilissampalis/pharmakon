# Writer 897, batch b01 (5 December 2026)

**Rests on**
- `cl_opi_deaths_heroin_alone` (patch, minor): Zador 1996, the review's own series, read directly (6 anchors: one drug alone 27% of 150, two or more 71%; alcohol 45% but on 7% of certificates; 80% coded dependence; morphine 0.17 v 0.34 mg/L). Ruttenber 1984 qualifies (3 anchors): its controls are other deaths, not survivors; other opioids excluded by definition.
- `cl_gen_deaths_missed` (patch, minor): Ruhm 2016, 4 anchors (38.6% to 54.3%; 26.9% to 42.8%; caveats); counted with Ruhm 2018, not as replication.
- `cl_opi_overdose_too_much` (new, draft, mixed, very low): Darke & Hall 2003 (6 anchors, second-hand), with primary anchors from Ruttenber (regressions, potency view, OR 15.2) and Zador (lower morphine with alcohol).

**Disagreements with the pages**
1. Ruttenber p. 16 text: bile and urine morphine higher in cases; Table 1 shows them lower than morphine-positive controls. Table used.
2. Ruttenber's summary ("predict equally well") holds only for 1972–1982 combined (Table 3); within the epidemic no composition measure predicted deaths (p. 18).
3. Zador: denominators 152/150/138/68; the 87% and 22% are of the 68 alcohol-positive deaths. Existing checked anchor `darke_1996` [1] gives the 22% as of "the authors' series": left untouched; editor to fix by `evidence_set`.
4. Not printed in Zador 1996, though the review gives them for "the authors' series": "22% took more than 3 hours" and "a third below 0.16 mg/L". Statement now says so.
5. Monforte: 74% in the review and claim, 75% in Zador p. 207. Never in methadone: 72% on Zador p. 205, 75% on card `sc_darke_1996`.
6. Reference record `darke_2003` names one author; the PDF names Darke and Hall.
7. Not used: Darke p. 195 "0.004%" (impossible); Ruhm's 17,670 (42.8% of 41,502 is about 17,763, editors' calculation).

**Added nothing**: none. No filter stops.

**Fix pass after checker 903 (5 December 2026)**: all verdicts applied. Statements now follow them: the coding shares (80/10/9), Ruhm 2016 with no toxicology wording, the review's studies named as US/Europe/Australia, DEA-analysed samples, mean age. One new card per page for `cl_opi_deaths_heroin_alone` replaces each rejected card.
- Disagreement: card "A model that filled in…": the checker's why said "not checked against case files". Ruhm 2016 never says that (the checker took the same words out of anchor 23, PDF p. 11), so it now reads "a model estimate, not a count".
