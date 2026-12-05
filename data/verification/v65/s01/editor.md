# Editor, batch s01 (Start here, batch 1; 5 December 2026)

## Rulings
- `muller_2019`: his file MDMA/mller_2019_j_neubiorev_2018_11_004.pdf is byte-identical to Roberts 2016 (md5 eddc9a2b...): mis-saved, not read, not cited; asked of him.
- `obrien_2005`: Crossref lists an erratum (10.1038/sj.npp.1300763), read at the publisher's page: it corrects one abstract sentence
  (21 to 25 year olds are LESS, not more, likely than 18 to 20 year olds to become dependent soon after first use); the text and
  tables are used (writer 910).
- Status `replicated-same-team` on `cl_coc_dependence_onset` (writer 910): Chandra 2020 and O'Brien 2005 share an author (Anthony): holds.
- `olney_1989`: "dextromethorphan" appears in none of the paper's three page texts (editor's text check; checker 912 n29 could not see
  it from the packet). The answer says what this paper tested, never a claim about other research.
- v65_prep's cover-page guess was wrong for Segal 2003 and Hughes 2007 (the extra page is a publisher's notice at the back); MacCoun 2001's
  is a real cover. Fixed in `scripts/editor/v65_prep.py` (the page that reads more like a notice is the extra one) and the batch re-prepared.
- Writer 909 restored two Scott-Ham facts the checker had cut (footnote b; Table 1's limits) but left the anchors marked checked: set back
  to ai-located by the editor and sent to the whole-page re-check with the other restored anchors (c915b).

## Held
- `cl_dxm_olney_lesions`: the editor's sample step on it was stopped by an automatic filter. Not retried (CLAUDE.md); the answer stays in
  `data/claims/_incoming/v65_w906.json`, unpublished.

## Disagreements (writers against checkers; all facts a cut packet lacked)
- Restored from the pages by writers 907, 908, 909, 910, 911 (each with page and reason in their fix-pass messages): 25 anchors in all,
  re-checked by checker 915 on the WHOLE cited pages (c915b). Results below.

## The editor's sample (one myth in five: 3 of 13)
- `cl_nic_vs_heroin` (7 anchors): every anchor's figures on its page (pp. 2295, 2296, 2298, 2299, 2301); the editors' calculation
  (at most about 38 in 100 of those who try: 25 / 66.7) right; lines and the one card carried by the statement. Pass.
- `cl_can_dutch_coffeeshops` (9 anchors): every figure on pp. 123 to 127, Table 1's means (−3.6, −0.1, +4.7) as printed; hypothesis kept
  apart from findings; the threshold amounts on p. 123 rightly left out. Lines and cards carried. Pass.
- `cl_ghb_drink_spiking` (18 anchors; 10 and 12 in the re-check): every figure on its page (Hughes pp. 89–90; Scott-Ham pp. 175–184;
  Hall pp. 292–296); "not that spiking does not happen" stated; no emergency guidance. Lines and six cards carried. Pass.

## Whole-page re-check (checker 915, c915b: 25 anchors)
- 16 confirmed, 6 corrected (applied: ElSohly's contract and sample source; O'Brien Table 3's "5 of 33" dropped, Table 4 kept; Ducci
  "ranges wide" dropped; Roberts "midbrain" dropped twice; Jager's practice contrast without a p value), 3 not-found.
- The three not-found, checked by the editor at the page pictures: Halpern 2004 (two anchors, the same text): p. 139 and Table 3 on
  p. 141 carry every figure and the 9 and 3 starred cells; Boles 2003 Table 1 (p. 162) carries every mark. Confirmed.
- The checker's own commit of c915b_out.json was refused by a permission check; the editor committed it with the batch.
