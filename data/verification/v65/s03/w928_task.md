# Writer 928, batch s03 (Start here, batch 3; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s03/`. Page texts:
  `/home/claude/v65-scratch/s03/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s03/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w928.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w928.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s03/w928_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s03/w928_report.md`; slim cards for papers without one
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

## Myth 1: "Do illegal drugs kill more people than alcohol and tobacco?"
- Paper: Peacock et al. 2018 (`peacock_2018`, 38 PDF pages: PDF numbering; global statistics on alcohol, tobacco and illicit
  drug use and harms). Existing near it: `cl_gen_harm_ranking`, `cl_gen_deaths_how_counted`. NEW `cl_gen_deaths_legal_illegal`
  (substance general): deaths and disability attributed to tobacco, alcohol and illicit drugs worldwide, by the paper's own table,
  with the year, what "attributable" means here and the paper's own caveats (missing data, countries). Check every figure in the
  table, not only the abstract. `myth_section`: `m-everyday`; pages: alcohol, nicotine, and general if it exists.
## Myth 2: "Does drug checking encourage people to take drugs?"
- Paper: Saleemi et al. 2017 (`saleemi_2017`; card exists, used in s02 for "Is 'Molly' pure MDMA?": reuse it). Murphy 2021 and
  Palamar 2020 are not in his folder: not used. Existing near it: the `cl_dc_*` answers (drug-checking.json), e.g.
  `cl_dc_continued_use`, `cl_dc_caution_harms`. Write an answer ONLY if Saleemi measures something about whether testing
  changes use or intent (what people said they would do after a result); if it does not, no answer, one line in your report.
  If you write one: NEW `cl_dc_encourage_use` (substance drug-checking), the survey's own limits in front. `myth_section`:
  `m-policy`; pages: drug-checking, mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
