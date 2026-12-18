# Writer 1606, batch h35 (open-access round papers-2026-12-18h; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h35/_common.md` (paths, files,
hand-over; N = 1606 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18h/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h35/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Were pharmacies just innocent middlemen in the opioid crisis?"
- Papers: `chiu_2023` (10.1016/j.dadr.2023.100199) (rows 4 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Do more people overdose on a full moon?"
- Papers: `subramaniam_2025` (10.1111/imj.70154) (rows 27 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Is weed being laced with fentanyl?"
- Papers: `andersano_2026` (10.1111/1556-4029.70365) (rows 28 of `papers-2026-12-18h/myths.tsv`).
- A PATCH to the existing answer `cl_can_fentanyl_laced`: put it in your patch file `data/claims/_incoming/patch_v65_w1606.json` for `scripts/claim_patch.py` (add the paper's anchors and the sentences it carries; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
