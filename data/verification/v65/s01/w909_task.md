# Writer 909, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w909.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w909.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w909_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w909_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Is GHB (or Rohypnol) the drug usually used to spike drinks?"
- Papers: Hughes et al. 2007 (`hughes_2007b`; PDF page 1 a cover, "cover1"), Scott-Ham & Burton 2005 (`scott-ham_2005`),
  Hall et al. 2008 (`hall_2008`). Read who was tested, how soon after, what was found, and what could not have been found
  (drugs that leave the body fast). Never state that spiking does not happen: say what was found in the people tested.
  NEW `cl_ghb_drink_spiking` (substance ghb-gbl, section 10). `myth_section`: `m-stories`; pages: ghb-gbl, benzodiazepines,
  alcohol.
- No guidance on what to do if spiked (emergency guidance is his own text).
## Myth 2: "Do drugs make people violent?"
- Paper: Boles & Miotto 2003 (`boles_2003`; a literature review). Existing: `cl_gen_violence_three_ways` (general.json; on
  Goldstein 1985, essay), also `cl_meth_violence`, `cl_alc_...` for context. PATCH `cl_gen_violence_three_ways` with what the
  review reports, drug by drug where it does (second-hand figures marked), unless the myth needs its own answer; you decide.
  `myth_section`: `m-stories`; pages: general.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
