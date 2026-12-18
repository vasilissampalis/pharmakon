# Writer 1658, batch h36 (open-access round papers-2026-12-18i; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h36/_common.md` (paths, files,
hand-over; N = 1658 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18i/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h36/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Is kratom just a pure, natural leaf powder?"
- Papers: `schwensohn_2022` (10.1089/fpd.2022.0013), `rodda_2026` (10.15585/mmwr.mm7546a2) (rows 24, 25 of `papers-2026-12-18i/myths.tsv`).
- A PATCH to the existing answer `cl_kra_product_contamination`: put it in your patch file `data/claims/_incoming/patch_v65_w1658.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Does forcing people into drug treatment work?"
- Papers: `cochran_2024` (10.3389/fpsyt.2024.1283169) (rows 30 of `papers-2026-12-18i/myths.tsv`).
- A PATCH to the existing answer `cl_gen_compulsory_treatment`: put it in your patch file `data/claims/_incoming/patch_v65_w1658.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Do only humans and other mammals fall for cocaine?"
- Papers: `sovik_2014` (10.7717/peerj.662) (rows 4 of `papers-2026-12-18i/myths.tsv`).
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
