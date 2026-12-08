# Writer 1045, batch h08: report

**cl_nic_quit_late (new, section 9), Jha 2020, PDF pages.** It is a new answer, not a patch. cl_nic_smoking_health is a section 7 draft held for the senior author, and it is about how big the harms are. The new answer leans on it. Overlap: the review's 10/9/6 years for stopping at 30/40/50 cite Jha 2013, which is the author's own cohort and already sits in cl_nic_smoking_health. The figure of 4 years at 60 comes from Box 1, labelled "author's calculations". The editor may prefer to fold this into a patch. Every figure in it is second-hand, and the answer stays draft.

**cl_coc_heart (patch), Mittleman 1999.**
- Schwartz 2010 (already anchored) gives "4-fold" for hours 2 and 3. The paper's text and figure show both hours as not significant, with intervals crossing 1.
- The authors call the patients "otherwise at relatively low risk". Their own Table 1 shows that 32 of the 38 smoked and 9 had had a heart attack before.
- The text layer turns ± into "6" (44.1±7.9 reads as 44.167.9). The ages were read from that pattern.
- The page `pback1` is the publisher's notice and was not used.

**cl_coc_nose_damage (patch), Trimarchi 2014.**
- The summary calls 4.8% the prevalence of the lesions. The introduction says their prevalence is unknown, and gives 4.8% for isolated septal perforation from a 1998 US survey.
- It reports "no mismanagement", but the same team's 2001 series describes people given cytotoxic drugs without benefit.
- No levamisole and no "safe threshold" appear in its pages, although Saibene 2025 cites it for that threshold.
- The 2001 Brescia patients (its reference 7) are probably counted again among its 164.
- I removed it from the claim's not-read list in the flag note.

**cl_coc_overdose (new, section 6), Kaye 2004.**
- The abstract gives opioids at 40% of the most recent overdoses; the text and Figure 1 give 36%. I used 36%.
- The cocaine-career means in the text (9.0 overall against 7.7/6.0 by group) don't fit together. They were not used.
- Responses at overdoses people had seen (giving other drugs, CPR) were left out as emergency guidance, which is the senior author's.

No paper added nothing. No automatic filter stopped a step. No retraction notice on any page read.

## Fix pass after checker 1047 (2026-12-08)
All corrections are carried through. The changes to cocaine.json are in `patch_v65_w1045b.json`, now applied.
- **cl_nic_quit_late:**
  - The 97% is gone. In its place stands Box 1's "nearly all" (anchor 0).
  - The figure for 60 is now named as the author's own calculation.
  - The paper says "after five years", and the wording now matches it.
- **cl_coc_heart:**
  - The figure reading is out.
  - The question now reads "Can cocaine trigger a heart attack?"
  - One card was removed and replaced with a new one: "rests on just 9 heart attacks".
- **cl_coc_overdose:**
  - The plain text and the How lines no longer compare overdose rates by route.
  - "About 6 in 10" replaces "two in three" for the 64%.
- **cl_coc_nose_damage:** the remark on repair results is out of the statement.

**Restored (please re-check against the whole page):**
- cl_coc_heart, p. 2739, Discussion, 5th to 7th paragraphs: "No data were collected on the method of cocaine exposure". Covers route, self-report, survival and recall limits.
- cl_nic_quit_late, PDF p. 36, Competing interests and Funding: "The funders had no role in study design, data collection and interpretation".
- cl_coc_overdose, p. 1321, Acknowledgements: "This study was funded by the Australian Government Department of Health and Ageing".
