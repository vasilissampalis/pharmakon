# Writer 911, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w911.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w911.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w911_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w911_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Is there such a thing as an 'addictive personality'?"
- Paper: Belcher et al. 2014 (`belcher_2014`, Trends in Cognitive Sciences review): second-hand figures marked; an essay's view
  is not a finding. NEW `cl_gen_addictive_personality` (substance general, section 8). Existing to glance at for overlap:
  `cl_gen_most_users_not_addicted`. `myth_section`: `m-addiction`; pages: general.
## Myth 2: "If addiction runs in your family, are you bound to become addicted?"
- Paper: Ducci & Goldman 2012 (`ducci_2012`, review of heritability; 25 pages: read what the answer needs). Existing:
  `cl_gen_genes_family` (general.json; Kendler 2012 adoption study and others). PATCH it with the review's heritability ranges
  (second-hand, marked), and above all what heritability does and does not mean for one person, unless the myth needs its own
  answer; then NEW `cl_gen_family_bound` leaning on, not repeating, it. `myth_section`: `m-addiction`; pages: general.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
