# Writer 1042, batch h08 (2026-12-08)

## Answers
- **cl_caf_bones_growth** (new, section 9, very low, mixed): rests on Heaney 2002 only, a single-author narrative review; all figures second-hand (6 anchors). It does not discuss growth in children; the answer says so for this review only.
- **cl_caf_coffee_health** (patch, minor bump): adds Grosso 2017 (6 anchors). It agrees with Poole in direction but differs on fractures in women: no association found, where Poole found a higher risk. It puts the lowest dose–response point at 4–5 cups, Poole at 3. Certainty unchanged.
- **cl_caf_deaths** (new, section 6, very low, replicated): Jones 2017 (51 published deaths, 5 anchors) and Temple 2017 (3 anchors, one quote). No amounts or blood levels given. Neither paper gives a death rate.

## Where the paper disagrees with itself or its abstract
- Heaney p. 1265: the tallies (7 + 3 + 21 + 2 = 33) do not match "at least 32" studies. Table 1 has 32 rows.
- Grosso: the counts disagree between the abstract (112/20/9 meta-analyses), the flowchart (7 trial meta-analyses, but 4 + 5 below it), the Results text (7, then 6 caffeine) and the Discussion (127 meta-analyses, 62 outcomes). The text calls stroke "highly possible", but Table 3 lists stroke under no association. The text says the listed analyses had no significant heterogeneity, but childhood leukaemia has I² 55%. The PDF is a 29-page publisher download (pp. 131–156) with access stamps, cited by PDF page.
- Jones: the abstract stresses that most victims were women (61%), but Table II finds the sex ratio not significant (P = 0.128).
- Temple: no death counts. Its figures come from an Institute of Medicine report. It was written at AAAS's request, and one author has been an expert in energy-drink legal cases (PDF p. 19).

## Papers that added nothing
None. Temple's poison-centre and pregnancy passages were not used because they are outside the death question.

No filter stopped any step. No retraction or correction notice appears on any paper's pages.

## Fix pass after checker 1046 (2026-12-08)
All corrections were carried through the statements, plain text and lines. Changes:
- Coffee: Grosso's "convincing" grade is now explained as needing trial evidence. The 4–5 cups comparison and the conflicts note were removed.
- Deaths: the cause of death is reworded to "heart and circulation events". "Rare" is attributed to Temple. The co-ingested drugs' "added to the harm" was dropped.
- Bones: the plain text now gives the low-calcium condition.
- Two cards were added, one each for bones and deaths.

Restored (whole-page re-check please):
- cl_caf_coffee_health, new anchor grosso_2017 PDF p. 13 (Table 3 and the paragraph under it): the grades, the caffeine probable rows and the absence of a "convincing" row.
- cl_caf_deaths, new anchor jones_2017 pp. 167, 170 (abstract and Co-ingested drugs): other drugs found mostly at therapeutic levels; the author's judgment on drinks alone; caffeine the only drug in 5 of 20 Swedish deaths.

Disagreement for the editor: the checker's coffee `rate` line says the review authors rated the evidence "low or very low". That fits Poole (GRADE), but Grosso used probable/possible grades (PDF pp. 4, 13). A suggested fix: "Poole's authors rated...".
- The bones `short` line was changed from "Growth was not studied." to "This review did not look at growth." The old wording turned one source's silence into a claim about all research (role sheet, error 1).
