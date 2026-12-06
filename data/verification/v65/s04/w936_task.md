# Writer 936, batch s04 (Start here, batch 4; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s04/`. Page texts:
  `/home/claude/v65-scratch/s04/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s04/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w936.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w936.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s04/w936_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s04/w936_report.md`; slim cards for papers without one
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

## Myth 1: "Do strict drug laws mean less drug use?"
- Paper: Degenhardt et al. 2008 (`degenhardt_2008`; PLoS Medicine, WHO World Mental Health Surveys, 17 countries). NEW
  `cl_gen_strict_laws_use` (substance general): use by country set beside how strict its policy is, as the authors put it;
  a comparison of countries, not a test of laws.
## Myth 2: "Has the war on drugs made drugs scarcer or dearer?"
- Paper: Werb et al. 2013 (`werb_2013`; BMJ Open, government surveillance data on price, purity, seizures). NEW
  `cl_gen_war_on_drugs_supply`: what happened to street prices (adjusted) and purity while seizures rose; where and which years.
## Myth 3: "Does cracking down on drugs reduce violence?"
- Paper: Werb et al. 2011 (`werb_2011b`; Int J Drug Policy systematic review). NEW `cl_gen_enforcement_violence`: how many
  studies found more violence with more enforcement, of how many; study kinds; second-hand figures marked. May lean on
  `cl_gen_violence_three_ways` without repeating it. For all three: `myth_section`: `m-policy`; pages: general.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
