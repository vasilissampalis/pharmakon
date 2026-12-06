# Writer 956, batch s06 (6 December 2026)

One myth, patched, no new claim: "Can adrenochrome get you high, and where did the story start?"

## What the patch rests on
`patch_v65_w956.json`: 18 anchors added to `cl_gen_adrenochrome`, with its opening and closing, plain text, magnitude,
population, exposure, comparator, outcome, three grade notes and the reasoning rewritten. Inconsistency down one level
(certainty unchanged, very low); status single-study to contested; relation unchanged.
- Origin: Mills (2010) pp. 178, 180-181 (adrenaline and mescaline alike; Hutcheon naming "pink adrenalin" as
  adrenochrome; first subjects the researchers, their wives, a colleague); Hoffer et al. (1954) pp. 32-33.
- Reported: Hoffer et al. (1954) pp. 38-39, 42-44 — open unblinded self-experiments, first amount stated as uncertain,
  the authors' claim and their own hedge. Lea (1955) pp. 538-546 — 1,008 men against 5,127; allergy 1 of 500 against 17
  of 500; no adrenochrome measured; the author's cautions.
- Second-hand: Smythies (2002) pp. 147-149 (Grof et al. 1963 as relayed; the 1957/1958 blood dispute).
- Failures: Mills (2010) pp. 183-184, 186-187, 188-189 (artefact finding, failed replications, Smythies's 1960 doubt —
  the claim's one shown quote, 11 words — and Ban's evaluation).
New first-pass cards: `sc_hoffer_1954`, `sc_lea_1955`, `sc_smythies_2002`, `sc_mills_2010` (cross-cutting).

## For the editor
- The task sheet calls Lea (1955) a self-experiment report; it analyses British service records, treated here as
  records-based case-control.
- The task sheet gives Mills (2010) as Rev Gen Psychol; paper and reference record say History of Psychology.
- Hoffer's extra last page is a publisher download notice, not content, so no anchor (keyed "back1", which the anchor
  check cannot address).
- Lea's printed chi-square and P values are garbled in the text layer; transcribed nowhere.
- Smythies (2002) omits his own 1960 doubt, which Mills (2010) quotes; noted in both cards.
- Grof et al. (1963), the only placebo-controlled human study, was not read: it reaches the answer only through a review
  by a co-originator of the hypothesis.
- All four papers used. Anchor check 18/0; patch dry-run clean; cards pass `check_card.py`.
