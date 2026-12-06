# Writer 925, batch s03 (Start here, batch 3; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s03/`. Page texts:
  `/home/claude/v65-scratch/s03/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s03/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w925.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w925.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s03/w925_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s03/w925_report.md`; slim cards for papers without one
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

## Myth 1: "Can you overdose on weed?"
- Papers: Rock et al. 2022 (`rock_2022`), Calabria et al. 2010 (`calabria_2010`). Existing near it: `cl_can_deaths_attributed`
  (sudden deaths, autopsy). NEW `cl_can_overdose` (substance cannabis), leaning on but not repeating the existing answer: whether
  a fatal poisoning from cannabis alone is documented, and what "too much" does do (what brings people to hospital, children
  eating edibles if the papers say so), as the papers report it. No amounts beyond study conditions. `myth_section`: `m-cannabis`;
  pages: cannabis.
## Myth 2: "Is weed a gateway drug?"
- Papers: Morral et al. 2002 (`morral_2002`; cards exist: `data/study-cards/cannabis.json#sc_morral_2002` and an _incoming one;
  use them, add no duplicate), Hall & Lynskey 2005 (`hall_2005`). Existing answer `cl_gen_gateway` (general.json): PATCH it where
  these add (Morral: a model showing a shared propensity can produce the same pattern; Hall & Lynskey: the evidence for and
  against, the authors' own conclusion). A model is a model, not a human finding. `myth_section`: `m-cannabis`; pages: cannabis.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
