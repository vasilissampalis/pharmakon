# Writer 902, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w902.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w902.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w902_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w902_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myth 1: "What do people report after using mescaline?" (new answer)
- Paper: Agin-Liebes et al. 2021 (`agin-liebes_2021`, card `sc_agin_liebes_2021` in `data/study-cards/_incoming/mescaline/`).
  Reader 861's section is your lead: 452 self-selected online respondents, one retrospective survey, no comparison group;
  "worsened" always pooled with "no change", so the paper never says how many got worse (never write that few or none did);
  alcohol improvement is 48 of 72 by Table 1 (67%), not the text's 76%: the table wins, say so; the abstract's 35 to 50% is among
  improvers; no harm data of its own; one odds ratio outside its interval. Everything is what people REPORTED.
- id `cl_mesc_what_people_report`, file/substance `mescaline`, section 5; pages mescaline. Lines: `"topic": "Myths and facts"`,
  `"myth_section": "m-psychedelics"`. Related on the site (do not contradict): `cl_mesc_peyote_long_term`, `cl_xc_afterglow`.
## Myth 2: "Who uses 5-MeO-DMT, and what happens?" (new answer)
- Paper: Davis et al. 2018 (`davis_2018`, `sc_davis_2018`; reader 861 said anchors cite "PDF p. N", but prep.json gives a printed
  basis 779 to 792: use the printed pages, and say so if the card differs). Reader 861's section is your lead: 515 self-selected
  online respondents; the abstract's 37% averages item shares: by people, at least 63% recalled fear, 52% the experience of their own
  death, 48% feeling dead or dying, 40% panic; "low potential for addiction" rests on single unvalidated items (39% re-dosed at least
  sometimes, 8% reported craving): self-reports, never facts. Companion Sklerov 2005 not on file.
- id `cl_5meo_who_uses`, file/substance `5-meo-dmt`, section 5; pages 5-meo-dmt. Lines: `"topic": "What it feels like"`,
  `"myth_section": "m-psychedelics"`. Never amounts, routes or how it is taken beyond one phrase of who was studied.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
