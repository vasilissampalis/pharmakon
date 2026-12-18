# Writer 1659, batch h36 (open-access round papers-2026-12-18i; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h36/_common.md` (paths, files,
hand-over; N = 1659 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18i/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h36/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Did banning smoking in pubs and workplaces cut heart attacks?"
- Papers: `lightwood_2009` (10.1161/CIRCULATIONAHA.109.870691) (rows 17 of `papers-2026-12-18i/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Is weed a good treatment for glaucoma?"
- Papers: `joshi_2024` (10.1159/000541461) (rows 16 of `papers-2026-12-18i/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Does weed help you sleep better?"
- Papers: `xu_2025` (10.1016/j.focus.2025.100387) (rows 29 of `papers-2026-12-18i/myths.tsv`).
- A PATCH to the existing answer `cl_can_sleep_midlife_actigraphy`: put it in your patch file `data/claims/_incoming/patch_v65_w1659.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 4: "Is sniffing gas or aerosols a harmless cheap high?"
- Papers: `tucci_2017` (10.1002/jbmr.2923) (rows 23 of `papers-2026-12-18i/myths.tsv`).
- A PATCH to the existing answer `cl_inh_sudden_collapse`: put it in your patch file `data/claims/_incoming/patch_v65_w1659.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
