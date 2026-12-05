# Writer 908, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w908.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w908.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w908_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w908_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does long-term weed use harm thinking once people stop?"
- Paper: Grant et al. 2003 (`grant_2003`; meta-analysis of non-acute effects). Existing answer `cl_can_cognition_after_stopping`
  (cannabis.json): PATCH it (effect sizes as given, by domain, what "non-acute" meant, the studies' number and limits).
  `myth_section`: `m-cannabis`; pages: cannabis.
## Myth 2: "Is weed not addictive?"
- Paper: Budney et al. 2004 (`budney_2004`; review of cannabis withdrawal). Not saved by him, so not used: Dawson 2024, Compton 2019.
  Existing answers: `cl_can_withdrawal`, `cl_can_dependence_how_many` (cannabis.json). Budney is a review: its figures are
  second-hand. Patch `cl_can_withdrawal` where it adds; a NEW myth answer `cl_can_not_addictive` (section 8) only if, with the
  existing answers, it gives the myth a clear answer they do not already give; it may lean on them. You decide.
  `myth_section`: `m-cannabis`; pages: cannabis.
## Myth 3: "Did Dutch coffee shops make more people use cannabis?"
- Paper: MacCoun & Reuter 2001 (`maccoun_2001`; PDF page 1 is a cover, "cover1"). Existing: `cl_can_legal_young_people` (a
  different question; lean on it only if useful). NEW `cl_can_dutch_coffeeshops` (substance cannabis, section 10). Name the
  periods, the comparison countries and what the authors measured versus argued (an essay's view is not a finding).
  `myth_section`: `m-policy`; pages: cannabis.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
