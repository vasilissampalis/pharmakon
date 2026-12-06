# Writer 947, batch s05: report (2026-12-06)

## Myth 1: "Does weed cure cancer?" → NEW `cl_can_cures_cancer` (cannabis, section 12)

Insufficient evidence, very low certainty, single study. 11 anchors, all `ai-located`; anchor check 11 of 11 exact; schema valid.

- **Guzmán et al. 2006** (8 anchors, pp. 197–203): the only study in people. It was a pilot phase I safety study of THC infused into recurrent glioblastoma in 9 patients, with no comparison group. Median survival was 24 weeks (15–33). All nine died 9 to 53 weeks after surgery (Table 1). The tumour course of three patients is described, and so are the lab-dish and biopsy findings. The authors say the effect on survival was unclear (p. 203). The one quote shown to readers is the authors' "clearly supports" sentence (p. 203).
- **Kramer 2015** (3 anchors, pp. 110, 113, 117): preclinical antitumoral findings in seven cancer types, with clinical trials limited. Its scope and search cover symptom uses only. Dronabinol is approved for chemotherapy nausea. All of this is second-hand.
- Symptom relief is kept apart from cure and points to the existing `cl_can_med_chemo_nausea` and `cl_can_med_chronic_pain` without repeating them. Cancer risk stays in `cl_can_smoked_cancer`.
- Slim cards written: `sc_guzman_2006`, `sc_kramer_2015` (check_card ok).

## Where the paper disagrees with itself or needs a decision

1. Guzmán: the abstract dates the 24-week median from the start of THC. The Statistics section (p. 199) and the Discussion (p. 200) date it from surgery for the relapse. The answer uses the latter, and the difference is a few days.
2. Guzmán, p. 203: the authors write that the study "clearly supports" that THC does not speed tumour growth or shorten survival. An uncontrolled study of 9 cannot show this. The answer says so as an editors' note.
3. Kramer PDF: this is the online-first layout, with an unnumbered CME page and then pages printed 1–13. Following prep's basis, the anchors cite journal pages 109–122 (CME page = 109, printed "1" = p. 110). The editor should confirm this mapping against the version of record.
4. The text layer of Guzmán p. 203 is complete: I checked it against the page image.
5. Neither paper covers trials after 2015, and the answer says so.

No paper added nothing. No automatic filter stopped a step.

## Fix pass after checker 948 (2026-12-06)

- Anchors 1, 3 and 8 corrected by the checker (in main). The quote shown to readers ("clearly supports") is removed from anchor 8, because its packet ended before the quote.
- **Restored:** anchor 12, p. 203, right column, 1st paragraph. It carries the authors' conclusion that THC did not speed tumour growth or shorten survival "at least in our cohort", and the one quote now sits there. It is unchecked and needs a whole-page re-check. It is the source for the editors' note in the statement.
- Statement: the editors' note is narrowed to "at least in their patients". Plain: it now says first that survival could not be judged (as the authors say), and then that all 9 died of a cancer that had already come back. Version 0.2.1.
- Lines: the checker's new short and myth-or-fact card are kept. `but` is reworded so that it does not repeat the short ("lab dishes and animals do not show it treats cancer in people").
- The chemotherapy-nausea sentence and the abstract's 24-week dating, both cut by the checker, are not restored: the answer does not need them (Kramer p. 110 carries the nausea point).
- Anchor check: 1 unchecked anchor, exact; schema valid.
