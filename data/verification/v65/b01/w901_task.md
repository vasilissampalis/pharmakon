# Writer 901, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w901.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w901.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w901_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w901_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myth 1: "Is ecstasy more dangerous than horse riding?" (new answer)
- Paper: Nutt 2009 (`nutt_2009`, `sc_nutt_2009`; the PDF has a cover page before p. 3: page texts `pcover1` and p3 to p5).
  Reader 863's section is your lead: cite it for the ARGUMENT, never for a risk number: the comparison rests on one Table 1 row
  with unsourced, undefined figures ("exposures" against "episodes"); only the US head-injury figure is cited (Thomas 2006);
  misprints on p. 5. Companion Forsyth 2001 not on file.
- id `cl_mdma_equasy`, file/substance `mdma`, section 14, relation `describes`, `draft` (an essay); pages mdma, general. Lines:
  `"topic": "The big debate"` (mdma), `"myth_section": "m-everyday"`. The honest answer for a person: what the essay argued, why its
  numbers cannot settle which is more dangerous, and what it shows about how risks get compared.
## Myth 2: "Is ketamine just a horse tranquilliser?" (new answer)
- Papers: Li & Vlisides 2016 (`li_2016`, `sc_li_2016`; PDF page numbers; reader 863: it never calls ketamine a veterinary drug; its
  history is human: first human dose 1964, FDA approval 1970; harms named without figures; record lacks article number 10:612:
  report it) and Mion 2017 (`mion_2017`, NO card: write a slim one in `data/study-cards/_incoming/ketamine/`), a history of
  ketamine in anaesthesia.
- id `cl_ket_horse_tranquilliser`, file/substance `ketamine`, section 14; pages ketamine. Lines: `"topic": "Why people take it"`
  (or "Myths and facts" if you judge it fits better), `"myth_section": "m-everyday"`. Skip every dosing table and every bioavailability
  or route figure: not needed for this question.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
