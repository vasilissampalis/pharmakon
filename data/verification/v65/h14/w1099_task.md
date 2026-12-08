# Writer 1099, batch h14 (the rest of the myth list; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h14/_common.md` (paths, files,
hand-over; N = 1099 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each; take page ids from the existing answer's entries in `data/site/questions.json` or the claims file names).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat. A paper that adds nothing the
answer lacks gets no anchor and one line of reason in your report.

## Myth 1: "Do e-cigarettes help people stop smoking?"
- Paper: Hajek et al. 2019 (`hajek_2019`; NEJM 380(7), 629-637; randomised trial in England, e-cigarettes vs nicotine replacement, both with
  behavioural support; check the page numbering, see _common.md). Card: `sc_hajek_2019` in `data/study-cards/nicotine.json`. The site has
  `cl_nic_vapes_stopping` (0.1.2, section 7: the Cochrane living review, Lindson 2026; read it whole, and `cl_nic_nrt`). The review already pools
  trials that likely include Hajek's: say so if its tables name it. PATCH `cl_nic_vapes_stopping` with what the single largest trial adds: who took part
  (people seeking help at stop-smoking services), the one-year validated abstinence in each arm, the relative risk with its interval, how many in each arm
  were still using their product at one year, the reported respiratory symptoms and adverse events, and its limits (no blinding possible, the support
  both arms had, people seeking help are not all smokers). Use the table's page picture for every figure.
  `myth_section`: `m-everyday`; pages: `nicotine`.

## Myth 2: "Is vaping as harmful as smoking?"
- Paper: Shahab et al. 2017 (`shahab_2017`; Annals of Internal Medicine; cross-sectional study of long-term e-cigarette and NRT users vs smokers,
  biomarkers in urine and saliva; PDF page numbers). Card: `data/study-cards/_incoming/nicotine/sc_shahab_2017.json`. The site has
  `cl_nic_vapes_exposure` (0.2.0, section 7: McNeill 2022, Goniewicz 2018, Hartmann-Boyce 2023, NASEM 2018; read it whole). Writer 971's held patch
  (`data/verification/v65/h01/held_patch_v65_w971.json`, the Shahab part only) is a lead, never checked. PATCH with what Shahab adds: the five groups and
  their sizes, the measured differences in nicotine, tobacco-specific nitrosamines (NNAL) and volatile organic compounds for vape-only and NRT-only users
  against cigarette-only users (from the tables' page pictures, with the paper's own percentages), the dual-use finding, and its limits
  (cross-sectional, small groups, long-term users self-selected, exposure markers are not disease).
  `myth_section`: `m-everyday`; pages: `nicotine`.

## Mend 3: `cl_nic_smoke_or_nicotine` (section 7)
- Its text says "3,220 people followed"; Murray et al. (2009) (`murray_2009`, card `sc_murray_2009`; cover page taken off) analysed 3,320.
  Read Murray's own methods and results page and the anchor the 3,220 rests on: if the 3,220 is the report's figure and Murray's paper says 3,320, write
  the sentence so each figure is said as whose it is ("by the report's count; the study's own paper analysed 3,320") with a Murray anchor, or correct
  it if the answer's anchor is Murray itself. Nothing else in that answer changes. `cl_nic_cancer` already says it: read it, do not repeat it.
  Lines: give its full current lines unchanged except where the figure changes (no new myth-or-fact cards needed for a mend).
