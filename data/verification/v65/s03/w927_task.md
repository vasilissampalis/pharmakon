# Writer 927, batch s03 (Start here, batch 3; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s03/`. Page texts:
  `/home/claude/v65-scratch/s03/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s03/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w927.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w927.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s03/w927_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s03/w927_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep guesses "one page more than the record's range = a cover page". It was wrong twice in s02 (no cover:
  PDF p.1 was the first printed page). For every paper whose prep note says so, look at page 1's text first; if it is the
  article's first page, rename the scratch texts to printed pages as writers 919 and 920 did, and say so in your report.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

## Myth 1: "Do 'bath salts' turn people into cannibals or zombies?"
- Paper: Karila et al. 2015 (`karila_2015`; review of synthetic cathinones). Prosser & Nelson 2012 is not in his folder: not
  used. No existing answer. NEW `cl_cath_bath_salts_zombie` (substance synthetic-cathinones): what the review reports of
  agitation, psychosis and violence and from what kind of evidence (case reports, poison centres), and whether it says anything
  of the "cannibal" story; a case report is a case, not a rate. `myth_section`: `m-stories`; pages: synthetic-cathinones.
## Myth 2: "Do synthetic cannabinoids turn people into 'zombies'?"
- Paper: Adams et al. 2017 (`adams_2017`, NEJM; the 2016 New York "zombie" outbreak, AMB-FUBINACA). NEW
  `cl_scb_zombie_outbreak` (substance synthetic-cannabinoids): what the patients had, what was found in them and in the product,
  how the authors explain the "zombie" look, how many people. `myth_section`: `m-stories`; pages: synthetic-cannabinoids.
## Myth 3: "Is 'wet' or 'fry' really embalming fluid?"
- Paper: Holland et al. 1998 (`holland_1998`; check page 1 as said above). NEW `cl_pcp_wet_embalming` (substance pcp): what
  was in the cases and what "wet"/"fry" turned out to contain. `myth_section`: `m-stories`; pages: pcp.
## Patch: "Is ecstasy safe if you only take it now and then?"
- Paper: Parrott 2002 (`parrott_2002`), now saved. PATCH `cl_mdma_occasional_use` (published in s02) only where it adds a
  finding on occasional or light use; an essay's or review's view is its view. If it adds nothing that answer needs: no anchor,
  one line in your report. `myth_section`: `m-psychedelics` if that is where the answer stands (check pages.json); pages: mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
