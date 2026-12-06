# Writer 943, batch s05 (Start here, batch 5; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s05/`. Page texts:
  `/home/claude/v65-scratch/s05/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s05/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w943.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w943.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s05/w943_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s05/w943_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep found no cover page in this batch; still look at page 1 of each paper before citing pages.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

## Myth 1: "Does drug testing in schools stop drug use?"
- Paper: Yamaguchi et al. 2003 (`yamaguchi_2003`; J School Health, schools with and without drug testing, Monitoring the Future). NEW `cl_gen_school_drug_testing` (substance general): who was studied, the comparison and the result for each drug and grade, with the authors' limits. `myth_section`: `m-policy`; pages: general.
## Myth 2: "Do drug-sniffing dogs always get it right?"
- Paper: Lit et al. 2011 (`lit_2011`; Animal Cognition, handler beliefs and detection-dog alerts). The site has `cl_gen_festival_policing` (read it; a different question). NEW `cl_gen_sniffer_dogs_accuracy` (substance general): the experiment's design (no target scent present), alerts by condition, with the counts. `myth_section`: `m-policy`; pages: general.
## Patch: "Can you fail a drug test from secondhand weed smoke?"
- Paper: Berthet et al. 2016 (`berthet_2016`; Forensic Sci Int, review of passive cannabis exposure). PATCH `cl_can_secondhand_test` (read it first): what the exposure studies found in urine, blood, oral fluid and hair against the usual cut-offs, and under what conditions (study conditions only, never advice). Lines for the patched answer and two new cards. `myth_section`: `m-cannabis`; pages: cannabis.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
