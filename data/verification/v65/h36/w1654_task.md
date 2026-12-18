# Writer 1654, batch h36 (open-access round papers-2026-12-18i; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h36/_common.md` (paths, files,
hand-over; N = 1654 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18i/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h36/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Is a magic mushroom trip too risky for people with Parkinson's?"
- Papers: `bradley_2025` (10.1038/s41386-025-02097-0) (rows 20 of `papers-2026-12-18i/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Is 'excited delirium' a real medical condition?"
- Papers: `walsh_2023` (10.5811/westjem.2022.10.56478), `fritz_2024` (10.1001/jamanetworkopen.2024.19183) (rows 14, 15 of `papers-2026-12-18i/myths.tsv`).
- A PATCH to the existing answer `cl_gen_deaths_excited_delirium`: put it in your patch file `data/claims/_incoming/patch_v65_w1654.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Could magic mushrooms help you live longer?"
- Papers: `kato_2025` (10.1038/s41514-025-00244-x) (rows 2 of `papers-2026-12-18i/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
