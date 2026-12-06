# Writer 937, batch s04 (Start here, batch 4; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s04/`. Page texts:
  `/home/claude/v65-scratch/s04/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s04/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w937.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w937.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s04/w937_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s04/w937_report.md`; slim cards for papers without one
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

## Myth 1: "Do police drug busts reduce overdoses?"
- Paper: Ray et al. 2023 (`ray_2023`; AJPH, Indianapolis seizures and overdoses nearby). NEW `cl_gen_drug_busts_overdoses`
  (substance general): what followed in the area and weeks after a seizure, compared with what; an observational study's
  limits. Pages: general, heroin, fentanyl-and-analogues.
## Myths 2 and 3: "Do police arrest by drug use, or by race?" and "Why are Black people arrested for drugs more often?"
- Papers: Beckett et al. 2006 (`beckett_2006`; Criminology, Seattle) and Mitchell & Caudy 2015 (`mitchell_2015`; Justice
  Quarterly, a national US youth cohort). One NEW answer `cl_gen_arrests_race` if the two questions share one answer (then
  `q` is the clearer one, and the report says the other question is answered there), or two NEW answers if they do not: use
  and selling by group vs arrests by group, what the authors tested as explanations and what held. mitchell_2015: prep took the
  last page as a back page; check it. For all: `myth_section`: `m-policy`; pages: general.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
