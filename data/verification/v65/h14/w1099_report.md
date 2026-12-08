# Writer 1099, batch h14: report (2026-12-08)

No new answers (`v65_w1099.json` is `[]`); three patches in `patch_v65_w1099.json`, 10 anchors, anchor check clean, dry run clean, patched claims schema-valid.

**cl_nic_vapes_stopping** (minor bump): Hajek 2019, read in full with Tables 1-3 and 5 checked on page pictures. Five anchors cover the design, 1-year validated rates (79/438 against 44/446, RR 1.83), continued use (63/79 against 4/44; 173 against 19), side effects, serious events and symptoms (Table 5), and the limits. It is counted once: the Lindson card lists it among the included low-risk trials and names it in the NRT adverse-event text. The forest plot was not read. Hajek is also a review author. Rating unchanged.

**cl_nic_vapes_exposure** (minor bump): Shahab 2017. Four anchors cover the groups, Table 3 (page picture), and the limits and funding. The NASEM second-hand anchor is kept. Rating unchanged.

**cl_nic_smoke_or_nicotine** (patch bump): the 3,220 is the report's figure (its hhs_2014 anchor). The sentence and magnitude now name each figure's owner, and a Murray anchor gives 3,320. Lines unchanged: they never had the figure.

**Page numbering, for the editor:**
- hajek_2019: the PDF is the online-first version (published 30 January 2019), numbered 1-9. The print pages 629-637 are not in it. Anchors cite pp. 1-9 as printed on this file.
- murray_2009: the files are off by one. `pcover1` is printed p. 1076, the article's first page, not a cover. File pN holds printed page N+1, and p1082 is empty. My anchor cites printed pp. 1076-1078, which passes only because of the shift. Please renumber. The card cites the correct pages.

**Paper against itself:**
- Shahab PDF p. 5 says the NRT-only and vape-only groups had "at least half" of the smoking-only VOC values. Table 3 shows at most 54.2%. I used the table.
- The text extraction of Hajek Table 1 swaps the median CO values. The picture shows 20 (13–27) and 21 (13–28). Not used.

**Other:**
- An automatic filter stopped me reading an earlier batch's lines file for its format. I did not retry.
- The mend had no `myth_section`, so I set `m-everyday`. Please decide.
- This patch supersedes the unchecked lead `patch_pdf1203_w860.json` (same claim, same expected version). Do not apply both. Every anchor here was re-read on the page.
