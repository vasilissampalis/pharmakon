# Writer 1093, batch h13: report (2026-12-08)

## Myth 1: supervised consumption sites and crime (patch to `cl_opi_supervised_injection_crime`, 0.2.2 to 0.3.0)
Rests on Chalfin et al. 2023 (New York; difference-in-differences against 17 syringe programmes; Tables 1-3 checked on page pictures) plus the existing Vancouver anchors. Relation changed from insufficient-evidence to does-not-detectably-change, status from single-study to replicated. Certainty stays very low because of two treated sites, the sharp fall in police enforcement and the wide intervals. 10 anchors added.
Disagreements in the paper: (1) the abstract's conclusion that expansion "can be managed" generalises from 2 sites over 13 months; (2) the Discussion (PDF p. 8) says significant estimates pointed to decreases in "crime reports". By Tables 2-3, the significant falls are in 911 calls in the wider areas, not in recorded crime; (3) the 911 trespass estimate is called significant though its CI reaches 0% (PDF p. 6), and it is not in Table 2; (4) the descriptive fall in medical 911 calls is printed as 50.1%, but 90.4 to 44.6 is about 50.7% (editors' calculation; rounding?). The supplement was not read.

## Myth 2: naloxone and risk-taking (patch to `cl_opi_naloxone_risk_compensation`, 0.3.2 to 0.4.0)
McClellan 2018 (accepted manuscript; PDF p. 1 is the publisher's cover sheet; PDF numbering correct) is used as state-level association evidence. Winograd 2020 is used only for who holds the belief. Relation, status and certainty are unchanged. 17 anchors added.
Disagreements: McClellan's highlights (PDF p. 24) give 20% and 13% where its results give 23% and 15%, and use causal wording. Its Figure 4 axis says "percentage-point" from -200 to 200, and its possession provision has an interval below zero that the text omits (editors' reading). Abstract "30 states" vs results 28 and 21 (overlap, fine). Winograd contradicts itself on age: the Results say older participants scored higher, while the abstract and the Discussion say younger. Text and Table 1 also differ on the number of multiracial participants (102 vs 108).

## For the editor
- winograd_2020b numbering: the PDF is the online-first version, printed 1-7. Pages were cited as 245-251 per prep.json (p. 245 = printed 1). Renumber if wanted.
- Seal 2005 (jurban/jti053) was not staged, so it was not used.
- Levengood 2021 was mis-saved and not used.

## Fix pass after checker 1094 (2026-12-08)
- Restored anchors, in `patch_v65_w1093b.json` and reopened for a new check:
  - `cl_opi_naloxone_risk_compensation` anchor **13**: the two kinds of law and the critics' reasoning (PDF p. 5), with the locate inside the definitions passage.
  - Anchor **18**: the use measure does not rule out more use by people already using (PDF p. 13). The locate now sits on those words.
  - Anchor **20**: Figure 4, with its footnote from the text layer. The plotted estimates and the axis were read on the page picture and are labelled as the editors' reading, because the image has no text the packet can hold.
- No anchors were restored for `cl_opi_supervised_injection_crime`: all its new anchors were confirmed.
- Anchors 22 (affiliations) and 29 (Winograd limits) keep the checker's trimmed text. The answer does not use the dropped parts (the survey-runner note, the conflict statement, the grant number), so no sentence changed.
- The checker's line fixes are already applied in `w1093_simple.json`: both upper bounds in how[1], and the naloxone short now reads "Not so far, but the evidence is thin". These fixes match the statement and plain, which already give both bounds and say the evidence is insufficient.
