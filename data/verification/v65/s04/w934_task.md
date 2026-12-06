# Writer 934, batch s04 (Start here, batch 4; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s04/`. Page texts:
  `/home/claude/v65-scratch/s04/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s04/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w934.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w934.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s04/w934_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s04/w934_report.md`; slim cards for papers without one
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

## Myth 1: "Does the pineal gland flood the brain with DMT?"
- Paper: Nichols 2018 (`nichols_2018b`; J Psychopharmacology commentary). NEW `cl_dmt_pineal` (substance dmt-ayahuasca): what
  the amounts measured in the pineal (and in animals) can and cannot do; a commentary's view is its view.
## Myth 2: "Is DMT made in the human body?"
- Paper: Barker 2018 (`barker_2018`; Frontiers in Neuroscience review). NEW `cl_dmt_made_in_body`: what has been found in
  human samples and how, what is still not known; second-hand figures marked.
## Myth 3: "Does your brain release DMT when you dream or die?"
- Papers: Dean et al. 2019 (`dean_2019`; rats, cardiac arrest) and Palner et al. 2026 (`palner_2026`; Neuropharmacology).
  NEW `cl_dmt_dream_death`, leaning on the two above without repeating them. Animal findings labelled animal; dreams only if a
  paper measured them. For all three: `myth_section`: `m-psychedelics`; pages: dmt-ayahuasca.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
