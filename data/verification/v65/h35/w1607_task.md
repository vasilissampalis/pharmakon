# Writer 1607, batch h35 (open-access round papers-2026-12-18h; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h35/_common.md` (paths, files,
hand-over; N = 1607 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18h/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h35/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Does a drink after seeing a crime make you a worse witness?"
- Papers: `gawrylowicz_2017` (10.1007/s00213-017-4564-2) (rows 14 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Is street meth cut with all sorts of other stuff?"
- Papers: `koncsol_2026` (10.1016/j.dadr.2026.100482) (rows 18 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Is nerve damage from laughing gas a rare freak event?"
- Papers: `dawudi_2024` (10.1007/s00415-024-12264-w) (rows 30 of `papers-2026-12-18h/myths.tsv`).
- A PATCH to the existing answer `cl_n2o_nerve_damage`: put it in your patch file `data/claims/_incoming/patch_v65_w1607.json` for `scripts/claim_patch.py` (add the paper's anchors and the sentences it carries; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
