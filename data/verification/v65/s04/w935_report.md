# Writer 935, batch s04: report

**Pages.** The page 1 of lyttle_1996 and of palamar_2020 is a real publisher cover page, so nothing was renamed. murphy_2021 and palamar_2020 are online-first PDFs, cited by their issue pages as saleemi_2017 is (see source_read).

**ascher_1993 (scan).** Every locate matches the OCR text. Every number was checked against PDF pages 1 and 2, and Tables 1 and 2 match. The OCR reads 9.9% as "99", so that number stands after "editors' reading".

**cl_5meo_toad_licking** (new, very low): 12 anchors. Both papers are essays by one lead author, every venom and poisoning figure is second-hand, and neither counts cases. Where the papers disagree:
- bufotenine is "possibly hallucinogenic" in 1993 (p. 522) but not psychedelic in 1996 (p. 279). The statement reports both.
- the press-named man is "G. Murphy" (1993, p. 533) or "R. Murphy" (1996, p. 275).
- the first press wave falls in the mid-1980s (1993) or the early 1980s (1996).

An unverified tabloid death claim is left out.

**cl_pop_aids** (new, low): 6 anchors. The paper reports no harms of nitrites, and the claim says so. The group sizes 39 and 328 are an editors' calculation that matches Table 1.

**cl_dc_encourage_use** (patch, to 0.2.0): 7 anchors added. Intentions are kept apart from use, and each study's denominators are given. The existing anchors are unchanged.
- Murphy's abstract says neither group reported a higher intention. Table 2 shows the 35 people who had never used ecstasy with slightly higher averages in both checking scenarios, and their Bayes factor is only 2.98. The statement says so.
- Palamar tests a headline, not a checking service. Its effect appears in a subgroup only (interaction not significant, no main effect). The percentages are weighted, and group sizes are not printed.

Lines written fresh (s03 file not opened).

## Fix pass (checker 940)
All corrections followed through (`patch_v65_w935_fix.json` applied, cl_dc_encourage_use 0.3.1; v65_w935.json edited).
- Restored, unchecked: cl_pop_aids, anchor 6, p. 104 (CDC criteria regardless of HIV); cl_dc_encourage_use, anchor 12, p. 974 (Murphy n = 35).
- Dropped: funding/conflict lines, Palamar weighting, "(not shown)", the four drugs named.
- Disputed: cl_5meo_toad_licking anchor 3 (child case) is on p. 275, not 274: the page image shows it under footer 275. Its page also reads "274" without "p.". Not edited (checked anchor).
- Checked extracts still say "users" (cl_dc anchors 8, 9; cl_pop anchor 5).
