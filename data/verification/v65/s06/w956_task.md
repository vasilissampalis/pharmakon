# Writer 956, batch s06 (Start here, batch 6; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s06/`. Page texts:
  `/home/claude/v65-scratch/s06/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s06/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w956.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w956.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s06/w956_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s06/w956_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on.

## Patch: "Can adrenochrome get you high, and where did the story come from?"
- Papers: Hoffer, Osmond & Smythies 1954 (`hoffer_1954`; J Ment Sci, the "adrenaline hypothesis" of schizophrenia; one page more than the record's range: a back notice, check it), Lea 1955 (`lea_1955`; J Ment Sci, a self-experiment report), Smythies 2002 (`smythies_2002`; Neurotox Res, the later view) and Mills 2010 (`mills_2010`; Rev Gen Psychol, the history of the hypothesis). PATCH `cl_gen_adrenochrome` (read it first; it rests on Behonick 2001): what these add on where the idea came from, what was reported (small self-reports and uncontrolled observations, marked as such), and what later work and the history say; never a statement that adrenochrome works or how to take it; the modern conspiracy stories are not in these papers, so the answer says only what they hold. Lines for the patched answer and two new cards. `myth_section`: `m-stories`; pages: general.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
