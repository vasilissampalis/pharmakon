# Writer 901, b01 (2026-12-05)

## cl_mdma_equasy
Rests on Nutt 2009 (editorial, pp. 3–5) and uses it for the argument only. Neither of the two Table 1 acute-harm rates is
repeated: neither has a source, and the units differ (exposures in the text, episodes in the table). The only numbers
used are the newspaper figures from Forsyth (2001), marked second-hand. Forsyth is not on file.
Card `sc_nutt_2009` against the pages:
- It says the author was "the then chair" of the ACMD. The pages never say this (p. 3).
- It counts 14 references. The list on p. 5 has 15.
- The rest agrees, misprints included.

## cl_ket_horse_tranquilliser
Rests on Li & Vlisides 2016 alone (PDF pp. 1, 2, 4, 8). By the editor's ruling all Mion 2017 anchors are removed: its own
note says it was not peer reviewed (p. 574), and the file is the journal's PROOF. The veterinary origin it alone states
("began as a veterinary anaesthetic", Belgian patent 1963, with no reference) is no longer in the answer. Status is now single study.
- Smaller slips in Mion:
  - "ketamine anaesthesia" in a paragraph on 1958 PCP trials;
  - "S-(R)-ketamine" in the abstract;
  - Collingridge dated 1980 in the text, 1987 in reference 48;
  - first clinical studies dated 1965, where Li gives 1966.
- Reader 863's notes on Li are confirmed: its reference record lacks 10:612.
- The `mion_2017` reference record sits in `data/references/methamphetamine.json`.
- Slim card `sc_mion_2017` is kept but not cited.

Every paper contributed; no filter stopped a step.

## Fix pass (checker 905)
Both table rates read "episodes", so the claim that the units differ is removed everywhere. The Li word search is
removed, along with the sentences and the "but" line that rested on it.
Disagreement: Li PDF pp. 1–15, a search of all 15 prepared pages finds no "veterin", "horse" or "equine". It is true but
cannot be anchored to one page, so I left it out.
