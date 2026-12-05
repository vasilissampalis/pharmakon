# Writer 906, batch s01 (5 December 2026)

**Rests on**
- `cl_meth_animal_doses` (new, draft, single-study, low): Segal 2003, 10 anchors — Table 2, the authors' 37%/32%/15%, the escalation rationale and "presumed to be comparable" (p. 1731), the pilot survival run, and both sides of their own reading (pp. 1736–1737). Worded for rats.
- `cl_meth_dopamine_damage` (patch, minor): Moszczynska 2004, 9 anchors. The −61%/−50% figures and the normal metabolites, until now second-hand from the 2017 review, stand on the primary paper, with its authors' preferred reading (recent massive release), no pigmented nigral cell loss, and the putamen never reaching the Parkinson's range. No new answer needed.
- `cl_dxm_olney_lesions` (new, draft, single-study, very low): Olney 1989, 13 anchors. Dextromethorphan is not among the four drugs tested: this paper's gap, never a claim about other research.

**Disagreements with the pages**
1. Segal's PDF page 1 is printed 1730, not a cover; the extra page is a copyright notice at the end. Scratch text re-labelled (`pages.json`): p*N* = printed *N*.
2. Card `sc_segal_2003` puts "degeneration may be marginal" on pp. 1735–1736; it is p. 1737.
3. Olney's abstract calls the doses "relatively low" and invokes illicit use; nothing in it bears on illicit use, and ketamine acted only at its top dose.
4. Moszczynska's summary (p. 363) offers levodopa and a cognitive explanation, neither measured, and omits the discussion's own acute-release reading.

Added nothing: none. No cards needed.

**Fix pass after checker 912** (7 corrected anchors; no disagreement)
- p. 1736: morphometry is the authors' point about recovery, so the limits list the chemical outcomes. p. 1731: the missing conversion gives way to the presumption attributed to three papers.
- p. 1360: the dextromethorphan point reads as the four drugs tested; the editor found the word in none of the three page texts.
- p. 1361: the Figure 1C detail (smaller neurons free of vacuoles) leaves the statement — on the page, outside the packet; the anchor keeps the authors' hedge. Absent counts and later measurement are marked editors' reading. p. 1362: "confidence limits" as the note words them.
- Three rejected dose-schedule cards replaced without amounts or schedules; the ketamine card on what the authors knew of in people not restored.
- `cl_meth_dopamine_damage` 0.11.1 (`patch_v65_w906_fix.json`): the inference about other drug use gives way to what the paper reports.
