# Writer 1070, batch h11: report (2026-12-08)

New answers: `cl_ket_addictive`, `cl_dxm_addictive`, `cl_dxm_otc_safe`. No patches (no existing answer covers ketamine or DXM
dependence, or DXM harm outside the laboratory). Slim cards: `sc_liu_2016`, `sc_miller_2005`, `sc_logan_2009`, `sc_wilson_2011`.

- **cl_ket_addictive** (6 anchors, Liu et al. 2016). PDF p. 1 shows the accepted manuscript (21 PDF pages), not the typeset
  version. A thin narrative review: the human evidence is one sentence pair of withdrawal-type symptoms (fatigue, poor appetite,
  drowsiness; craving, anxiety, sleep problems, dysphoria), second-hand from two cited studies, with no numbers. It gives no
  figure for how often dependence develops, in whom, or for tolerance; the answer says so for this review only. The animal
  self-administration and place-preference findings are labelled animal. The authors' "high potential of drug abuse" (PDF p. 4)
  rests on rat studies; noted in the claim.
- **cl_dxm_addictive** (6 anchors, Miller 2005). Page 1 prints **Addiction Biology** 10, 325-327, not "Addictive Disorders & Their
  Treatment" as the task said; the reference record (Crossref) agrees with page 1. Confirmed a single case report; the answer says
  one person and cannot give a rate. Amounts in the case were left out.
- **cl_dxm_otc_safe** (11 anchors, Wilson et al. 2011; Logan et al. 2009). Logan's deaths were from bulk DXM powder from one
  website, not cough syrup: stated in the claim, the lines and a "how" point; two of the five had moved from over-the-counter cold
  medicines to the powder, and two took Benadryl and Robitussin HL with it. No blood concentrations given (they are amounts tied to
  deaths). Wilson's outcome counts sum to the stated 33,308 (editors' check). Wilson mentions five deaths from purified DXM in 2005;
  they may be Logan's cases (editors' note in the claim).

Abstract against pages: no disagreement found in any of the four papers.

For the editor: the five-deaths overlap; status `single-study` chosen for each answer (each part rests on one paper).
Nothing was stopped by an automatic filter.

## Fix pass (checker 1075), 2026-12-08

- `cl_dxm_addictive`: the statement, the plain text, the short line and "how" points 1 and 2 now give the dependence criteria, the tolerance and the withdrawal as her own account ("by her own account", "she said", "described"); "subjectively worse during the first 3 days" added.
- `cl_dxm_otc_safe`: "major" now reads "major (life-threatening or disabling)" in the plain text, the short line, "how" point 3 and the false card, matching the corrected card 3. The checker's "Not risk-free." is kept. The statement had nothing that rested on the trimmed Logan anchors (the three states come from the abstract anchor; nothing said "could not be diagnosed").
- `cl_ket_addictive`: no corrections, nothing changed.
- Restored: none.
- Disagreements: none. For the editor: after card 3 was removed, `cl_dxm_addictive` has one myth-or-fact card on `dxm`, not two; I left that to your call.
