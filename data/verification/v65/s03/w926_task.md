# Writer 926, batch s03 (Start here, batch 3; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s03/`. Page texts:
  `/home/claude/v65-scratch/s03/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s03/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w926.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w926.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s03/w926_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s03/w926_report.md`; slim cards for papers without one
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

## Myth 1: "Does everyone who gets painkillers after an operation get hooked?"
- Paper: Brat et al. 2018 (`brat_2018`; US insurance claims after surgery). NEW `cl_opi_after_surgery` (substance
  prescription-opioids): how often "misuse" was recorded, how it was defined (a claims code, not a diagnosis by a person), and
  what changed with refills vs length of prescription. Keep the denominator. `myth_section`: `m-opioids`; pages:
  prescription-opioids.
## Myth 2: "How many pain patients on opioids become addicted?"
- Paper: Vowles et al. 2015 (`vowles_2015`; systematic review of misuse, abuse and addiction rates in chronic pain). NEW
  `cl_opi_pain_addiction_rates`: the ranges, how wide they are and why (definitions, study quality), the authors' own summary.
  `myth_section`: `m-opioids`; pages: prescription-opioids.
## Myth 3: "Was the opioid crisis caused by pills alone?"
- Paper: Dasgupta et al. 2018 (`dasgupta_2018`; AJPH essay on the opioid crisis). NEW `cl_opi_crisis_causes` leaning on
  `cl_opi_porter_jick_letter`: what the paper's data show (waves, which drugs over time) vs the authors' argument (social and
  economic causes); an essay's view is its view. `myth_section`: `m-opioids`; pages: prescription-opioids, heroin,
  fentanyl-and-analogues.
## Patch: "Is Ritalin just like cocaine?"
- Paper: Kollins et al. 2001 (`kollins_2001`; meta-analysis of methylphenidate's abuse potential in human studies), now saved.
  PATCH `cl_mph_vs_cocaine` (published in s02; methylphenidate) where it adds, with who was studied in front. Lines and two new
  cards for the patched answer. `myth_section`: `m-stimulants`; pages: methylphenidate, cocaine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
