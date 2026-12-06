# Writer 924, batch s03 (Start here, batch 3; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s03/`. Page texts:
  `/home/claude/v65-scratch/s03/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s03/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w924.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w924.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s03/w924_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s03/w924_report.md`; slim cards for papers without one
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

## Myth 1: "Do most overdoses involve just one drug?"
- Papers: Darke et al. 1997 (`darke_1997`, PDF numbering) and Darke, Ross & Hall 1996
  (`darke_1996b`; both have cards already, used in s02 for other questions: reuse, do not duplicate anchors). Existing near it:
  `cl_opi_deaths_heroin_alone`, `cl_gen_polydrug`, `cl_opi_overdose_too_much`. PATCH `cl_opi_deaths_heroin_alone` where these
  papers add (how often other drugs, alcohol and benzodiazepines were found or reported, and what that does and does not show);
  a NEW `cl_opi_overdose_one_drug` only if the patch cannot carry the question as people ask it. `myth_section`: `m-opioids`;
  pages: heroin, alcohol, benzodiazepines (only those the answer bears on).
## Myth 2: "Is fentanyl resistant to naloxone? Do you need a much stronger dose?"
- Papers: Payne et al. 2024 (`payne_2024`, CDC MMWR), Moe et al. 2020 (`moe_2020`), Mahonski et al. 2020 (`mahonski_2020`).
  Existing near it: `cl_opi_naloxone_programs`, `cl_fent_touch`. NEW `cl_fent_naloxone_works` (substance fentanyl-and-analogues):
  whether naloxone reverses fentanyl overdoses, how many doses were given in the studies and what the studies can and cannot
  say about why. Numbers of naloxone doses given are study facts, never advice. `myth_section`: `m-opioids`; pages:
  fentanyl-and-analogues, heroin.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
