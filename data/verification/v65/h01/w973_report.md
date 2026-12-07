# Writer 973, batch h01: report (7 December 2026)

**New answers (2), no patches (empty patch file).**
- `cl_opi_prescribed_heroin_trials` (heroin, section 12, 30 anchors): RIOTT (Strang 2010, 8 anchors incl. funding), NAOMI (Oviedo-Joekes 2009, 10), Cochrane review (Ferri 2011, 12). One answer, not two: the review pools the same two trials, so a second answer would repeat. Swiss answer not repeated. Certainty moderate, status replicated.
- `cl_gen_treatable_stigma` (general, section 14, 10 anchors): McGinty 2015, heroin portrayals in full, painkiller briefly. Certainty low, single-study.
- Slim cards written for all four papers (`_incoming/heroin/`, `_incoming/cross-cutting/`); `check_card.py` ok.

**Where a paper disagrees with itself (table followed, stated in the answer and card):**
- Ferri: summary text prints adverse-event RR 14.42 (2.74 to 75.95); abstract and Analysis 1.3 give 13.50 (2.55 to 71.53). The text says every trial found less illicit use with heroin, then says Hartnoll found no difference. "Consistent across studies" sits beside I2 67%.
- McGinty: text says treated stories did not move policy support versus untreated; Table 3 shows 0.72 (0.13 to 1.31) for heroin. Untreated heroin policy figure (-0.65, -1.2 to -0.09) is printed without an asterisk; not used. Fig. 1 bar labels (78, 85, 90, 94, 83) are not in the page text: written as "editors' reading" in the anchor.
- NAOMI: abstract says overdoses in 10 and seizures in 6 patients; Table 4 counts events (11, 7); both given.

**Uncertain:** Ferri's German/Dutch/Spanish figures are second-hand (not read); marked so. The AMSTAR card scores 7 items only (stated on the card). The Ferri funding section was not read.

**For the editor:** add both ids to `data/site/pages.json` "myths" (m-opioids, m-addiction); no automatic filter stopped any step; `pdf p. 3` (not 2) is the Ferri abstract page.
