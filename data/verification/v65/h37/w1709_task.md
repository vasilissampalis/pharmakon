# Writer 1709, batch h37 (open-access round papers-2026-12-18j; 18 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h37/_common.md` (paths, files,
hand-over; N = 1709 there). Then this file. Date to write: 2026-12-18. For each myth, read its entry in `data/verification/papers-2026-12-18j/notes.md`
(the finder's lead: the surprise, its key number, the limits, harms to state plainly), then the paper's full text in
`/home/claude/v65-scratch/h37/text/<ref>/pmc.txt`. For each myth, first search `data/claims/*.json` for answers on the same thing: patch, never
repeat; a new answer may lean on an existing one but not repeat it. Every answer's lines list in `pages` every drug page it bears on, and every card stands on a page whose drug it names.

## Myth 1: "Do more weed shops mean more opioid deaths?"
- Papers: `hsu_2021` (10.1136/bmj.m4957) (rows 8 of `papers-2026-12-18j/myths.tsv`).
- A PATCH to the existing answer `cl_can_medical_laws_opioid_prescriptions`: put it in your patch file `data/claims/_incoming/patch_v65_w1709.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 2: "Do 'smart drugs' like Adderall or Ritalin make healthy people think better?"
- Papers: `bowman_2023` (10.1126/sciadv.add4165) (rows 6 of `papers-2026-12-18j/myths.tsv`).
- A PATCH to the existing answer `cl_amph_smart_drugs`: put it in your patch file `data/claims/_incoming/patch_v65_w1709.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.

## Myth 3: "Does prescribing heroin-like opioids to people who use them feed crime?"
- Papers: `dobischok_2023` (10.2147/SAR.S438451) (rows 18 of `papers-2026-12-18j/myths.tsv`).
- A PATCH to the existing answer `cl_opi_swiss_prescribed_heroin`: put it in your patch file `data/claims/_incoming/patch_v65_w1709.json` for `scripts/claim_patch.py` (one file, a list of patches if you have more than one; add the paper's anchors and the sentences they carry; bump the version with a changelog line; dry-run it, do not apply it); do not write a new answer. Its lines entry in your simple file replaces the answer's lines in full, with its myth_section.
- Lead with the surprise as the paper itself carries it, in people's words, with every limit notes.md names; state a real harm as plainly as the rest.
