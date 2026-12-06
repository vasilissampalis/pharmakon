# Writer 946, batch s05 (Start here, batch 5; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s05/`. Page texts:
  `/home/claude/v65-scratch/s05/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s05/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w946.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w946.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s05/w946_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s05/w946_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep found no cover page in this batch; still look at page 1 of each paper before citing pages.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

## Myth 1: "Is psilocybin a miracle cure for depression?"
- Papers: Haikazian et al. 2023 (`haikazian_2023`; Psychiatry Res, meta-analysis; PDF page numbers), Li et al. 2025 (`li_2025`; J Affect Disord), Szigeti et al. 2024 (`szigeti_2024b`; Biol Psychiatry CNNI, expectancy and blinding). The site has `cl_psi_depression` (read it first): PATCH it, or a NEW `cl_psi_miracle_cure` only if these papers carry what the existing one does not (sizes of effect, how long they last, blinding and expectancy). `myth_section`: `m-psychedelics`; pages: psilocybin.
## Myth 2: "Is ketamine a miracle cure for depression?"
- Paper: McIntyre et al. 2021 (`mcintyre_2021`; Am J Psychiatry, international expert synthesis; 35 PDF pages, cite "PDF p. N"). The site has `cl_ket_depression_infusion` and `cl_ket_esketamine` (read them first): PATCH, or a NEW `cl_ket_miracle_cure` only if the paper carries what they do not. An expert synthesis's views are its authors' views, stated as such. `myth_section`: `m-psychedelics`; pages: ketamine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
