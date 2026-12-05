# Writer 906, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w906.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w906.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w906_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w906_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does meth cause brain damage, and were the animal studies anything like how people use it?"
- Papers: Segal et al. 2003 (`segal_2003`; animal study of dosing regimens: its PDF page 1 is a cover page, "cover1"),
  Moszczynska et al. 2004 (`moszczynska_2004`; post-mortem brains of people who used methamphetamine).
- Existing answers to read first: `cl_meth_dopamine_damage`, `cl_meth_dat_lower`, `cl_meth_dat_recovery` (methamphetamine.json).
  Likely shape: a NEW answer `cl_meth_animal_doses` (substance methamphetamine, section 14) on how the animal regimens that
  showed damage compare with how people take it (Segal), and a PATCH to `cl_meth_dopamine_damage` adding Moszczynska's
  post-mortem findings where they qualify or support it. You decide from the pages; say which in the report.
- Every rat finding labelled as in rats. Amounts only as the study's conditions, never as guidance; no routes compared.
- `myth_section`: `m-stimulants`; pages: methamphetamine.
## Myth 2: "Does DXM put holes in your brain (Olney's lesions)?"
- Paper: Olney et al. 1989 (`olney_1989`, Science, three pages). Read what drugs it actually tested, in which animals, and
  what it saw; if it never tested dextromethorphan, the answer must say so plainly (that is the myth's point), and must not
  carry its findings over to DXM or to people.
- Existing answers: none on this. NEW `cl_dxm_olney_lesions` (substance dxm, section 14). `myth_section`: `m-psychedelics`;
  pages: dxm (and ketamine, pcp only if the paper tested them).

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
