# Writer 1352, batch h30 (18 December 2026)

Three new answers, 26 anchors (anchor check clean, schema valid), four slim cards (check_card clean).

- **cl_mph_relative_age** (holland_2019, 8 anchors; low; replicated; m-stimulants; methylphenidate, amphetamine). 16 of 20 studies; pooled RR 1.27 only for medicine in higher-prescribing countries. Kept: the Danish RR 0.91 (0.86–0.96) means slightly *fewer* diagnoses among the youngest (the paper says only "not significant"); misdiagnosis is the authors' untested reading.
- **cl_gen_serotonin_theory** (moncrieff_2023, 9 anchors; jauhar_2023, 3 anchors; low; contested; m-stories; general). As notes.md asked, I looked for published replies. I found Jauhar et al. 2023, "A leaky umbrella has little value" (Mol Psychiatry, 10.1038/s41380-023-02095-y, PMC10618084), and read it in full (fetched with v65_pmc.py into the scratch folder). It is cited as the other side (second-hand figures; some authors declare industry ties). A second reply, Bartova et al. 2023 (10.1038/s41380-023-02093-0), is a letter with no abstract and was not read. The answer says the review did not test whether antidepressants work and is no reason to stop a medicine. Disagreement in the paper: Table 1 gives 663 + 1806 = 2469 women for the plasma meta-analysis, but the abstract says n = 1869. The table figure is used.
- **cl_can_daily_vs_alcohol_age** (patrick_2025, 6 anchors; low; single-study; m-cannabis; cannabis, alcohol). Disagreements in the paper: (1) the 2013 figures for ages 19–30 are given in reverse order in the comparison paragraph and the trend paragraphs; (2) alcohol at ages 35–50 in 2023 is 7.6% in the trend paragraph but 7.8% in the abstract and comparison; (3) the stated percentage-point rises (4.4, 4.8) differ by 0.1 from the printed percentages (editors' calculation 4.5, 4.7); No counts of occasions in the question, lines or cards.

For the editor: new reference id jauhar_2023 (not yet in data/references; check_card warns). No paper added nothing.

## Fix pass after checker 1362 (18 December 2026)
- Checker's 11 corrected anchors kept as written; statements, plain paragraphs and limits carried through.
- New anchors (7, ai-located, anchor check clean): holland_2019 Results ¶7 (other countries I² 98%/97%); Clinical and research implications ¶3 (research needed on misdiagnosis); Discussion ¶2 (studies differ). moncrieff_2023 Depletion studies ¶2 (mood falls in people with depression, mostly on antidepressants); Methods ¶1 (quality rating changed after registration). jauhar_2023 Conclusion ¶2 (the reply's own proposal). patrick_2025 Comparing ¶1–3 (significance by age).
- Relative age: "up to 18" dropped; no cause-wording in question, short line or plain; amphetamine page dropped (no card can name it); new methylphenidate card (27% in higher-prescribing countries, naming methylphenidate).
- Serotonin: stop-a-medicine sentence removed from statement and plain; "smaller" earlier studies now "lower-certainty"; reply's one-group hedge kept; new general card (gene studies).
- Cannabis: rate line gives grade reasons only.
