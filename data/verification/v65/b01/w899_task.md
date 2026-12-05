# Writer 899, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w899.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w899.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w899_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w899_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myth 1: 'Is "meth mouth" real?' (new answer)
- Papers: Shetty et al. 2015 (`shetty_2015`, `sc_shetty_2015`; Crossref shows a CORRECTION notice for it: say in your report that
  the notice was not read, and do not rest a number on anything a correction might change without saying so) and Murphy et al.
  2016 (`murphy_2016`, NO card: write a slim one in `data/study-cards/_incoming/methamphetamine/`), the matched comparison with a
  national sample (NHANES). Reader 864's section on Shetty is your lead (the dose-response claim rests on an unadjusted OR; after
  adjustment all include no effect; 69% smoke; Table 2 sizes impossible against Table 1).
- id `cl_meth_meth_mouth`, file/substance `methamphetamine`, section 9; pages methamphetamine. Lines: `"topic": "Myths and
  facts"`, `"myth_section": "m-stimulants"`. The person's question: do people who use meth really get rotten teeth, and is it the meth?
## Myth 2: "Do ADHD medicines lead to drug problems later?" (new answer)
- Paper: Humphreys et al. 2013 (`humphreys_2013`, `sc_humphreys_2013`). Reader 865's section is your lead (unadjusted observational
  ORs 0.80 to 2.21, all intervals include 1; no bias appraisal; treated children may have been those at higher risk; the medicine is
  methylphenidate, no amphetamine study; misreports: 2,565 vs 2,618; P = .52; cite printed random-effects figures, not the diamonds).
  Quinn et al. 2017 is on the list but not saved: say so in the report, never as "nobody studied".
- id `cl_mph_adhd_later_drug_problems`, file/substance `methylphenidate`, section 9; pages methylphenidate, amphetamine (only
  if the lines do not suggest amphetamine was studied). Lines: `"topic": "Myths and facts"`, `"myth_section": "m-stimulants"`.
- "No association found" is never "safe" or "no effect".

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
