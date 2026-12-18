# Writer 1556, batch h34 (open-access round papers-2026-12-18g; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h34/_common.md` (paths, files,
hand-over; N = 1556 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18g/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h34/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Is GHB just a 'date rape drug'?"
- Papers: `guiraud_2022` (10.1177/02698811221104063) (rows 29 of `papers-2026-12-18g/myths.tsv`).
- A PATCH to the existing answer `cl_ghb_alcohol_medicine`: write a patch file `data/claims/_incoming/patch_v65_w1556.json` for `scripts/claim_patch.py` (add the paper's anchors and the sentences it carries; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Is someone in recovery from addiction a risky person to hire?"
- Papers: `goplerud_2017` (10.1097/JOM.0000000000001157) (rows 9 of `papers-2026-12-18g/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Does handing out free crack pipes do any good?"
- Papers: `prangnell_2017` (10.1186/s12889-017-4099-9) (rows 27 of `papers-2026-12-18g/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
