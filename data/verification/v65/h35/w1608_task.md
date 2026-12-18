# Writer 1608, batch h35 (open-access round papers-2026-12-18h; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h35/_common.md` (paths, files,
hand-over; N = 1608 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18h/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h35/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Do ecstasy and magic mushrooms make people more forgiving?"
- Papers: `gabay_2018` (10.1038/s41598-018-26656-2) (rows 23 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Can psilocybin help people quit smoking for good?"
- Papers: `johnson_2026` (10.1001/jamanetworkopen.2026.0972) (rows 29 of `papers-2026-12-18h/myths.tsv`).
- A PATCH to the existing answer `cl_psi_smoking`: put it in your patch file `data/claims/_incoming/patch_v65_w1608.json` for `scripts/claim_patch.py` (add the paper's anchors and the sentences it carries; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Is psilocybin a far stronger antidepressant than ordinary pills?"
- Papers: `hieronymus_2025` (10.1001/jamanetworkopen.2025.24119) (rows 6 of `papers-2026-12-18h/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
