# Writer 1505, batch h33 (open-access round papers-2026-12-18f; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h33/_common.md` (paths, files,
hand-over; N = 1505 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18f/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h33/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Now that naloxone (Narcan) is sold over the counter, can you just buy it at any pharmacy?"
- Papers: `eldridge_2026` (10.1001/jamanetworkopen.2026.23617), `marley_2024` (10.1001/jamahealthforum.2024.1920) (rows 18, 19 of `papers-2026-12-18f/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Does locking people up protect them from drugs?"
- Papers: `kajeepeta_2021` (10.1016/S2468-2667(20)30283-8) (rows 31 of `papers-2026-12-18f/myths.tsv`).
- A PATCH to the existing answer `cl_gen_incarceration_overdose_deaths`: write a patch file `data/claims/_incoming/patch_v65_w1505.json` for `scripts/claim_patch.py` (add the paper's anchors and the sentences it carries; bump the version with a changelog line); do not write a new answer.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "When police steer people caught with drugs away from court, is everyone treated the same?"
- Papers: `mills_2026` (10.1111/dar.70230) (rows 30 of `papers-2026-12-18f/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
