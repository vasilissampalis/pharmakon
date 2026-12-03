# Claim writer 851: scare stories, legends and the Dutch harm ranking (items 13–17), 3 December 2026

All six PDFs read in full; every number used checked on the rendered page. Editors' calculations, both figure readings measurable again
from the PDFs: `851_calculations.py`.

## Claims

**13. `cl_fent_touch`: no patch.** Moss 2018 repeats the 2017 statement word for word, apart from copy-editing, the disclosure line and
four authors' affiliations (Palmer's now a private firm, Toxicology Associates PLLC). Nothing about fentanyl is new: no anchor; the claim
already has four items.

**14. `cl_opi_porter_jick_letter`** (new; prescription-opioids, §10). Leung 2017: 608 citing articles; 439 (72.2%) cited the letter as
evidence that addiction was rare; 491 (80.8%) omitted that its patients were in hospital; comparison letters, median 11. Figure 1 by
pixel: citations jumped from 6 to 22 in 1989, six years before OxyContin; affirmational share 85% to 1995, 46% from 2008. **Low**
(descriptive census); **very low** on a strict reading, the index, coding rules and agreement being only in the unread appendix. The
crisis link is the authors' belief. Missing: Porter & Jick (1980), NEJM 302, 123 (no DOI printed), and the appendix.

**15. `cl_gen_halloween_candy`** (new; general, §10). Best & Horiuchi 1985: 76 alleged incidents in four newspapers to 1984; 20 with
injuries, none a stranger's killing or life-threatening injury; both deaths traced to family; drugs in 6 of 12 incidents before 1967, 4 of
64 after. **Very low** (unverified press reports, uneven searches). Their "mostly hoaxes" rests on a trade magazine and an
unpublished industry paper: not used. No count after 1984 was read.

**16. `cl_gen_scare_campaigns`** (new; general, methamphetamine, §11), since `cl_gen_antidrug_ads` asks about one US campaign and cannabis.
Anderson 2010: Montana's fall began before the ads and also happened in North Dakota; trend-adjusted −0.9 points (−2.1 to +0.3); the
abstract omits small rises among nonwhite and younger students. Werb 2011: trials measured intention right after viewing, pooled null
leaning toward more intention; campaigns mixed; message type never classified. **Very low**, insufficient evidence, status mixed. The US
national campaign (in Werb as Orwin 2004) is counted once, by cross-reference. Missing (no DOIs printed): Erceg-Hurn (2008), Prevention
Science 9, 256–263; Witte & Allen (2000), Health Education & Behavior 27, 591–615, on fear appeals as such.

**17. `cl_gen_harm_ranking`** (patch 0.6.1 to 0.7.0, anchors 28–34; dry run passes). Dutch panel: crack 2.63 and heroin 2.53 top,
mushrooms 0.40 last; r = 0.87 with the 2007 UK panel; limits as briefed. Very low and contested, unchanged. Its six existing items still
hold under the new lines and can be re-versioned to 0.7.0.

Eight new myth-or-fact items, two per answer.

## Cards and records against the PDFs

- `sc_moss_2018`, design_detail: the College membership reviewed the statement; it did not approve it (the two boards did).
- The other five cards: no disagreement; figure readings reproduced.
- All six reference records match the PDFs.

## For the editor

- The myths page already lists all four answers.
- "Addiction" (Leung's construct; the Dutch panel's psychiatrists) trips the validator's "addict" warning.
