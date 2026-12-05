# Writer 898, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w898.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w898.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w898_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w898_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myth 1: "What happened to people given prescribed heroin in Switzerland, years later?" (new answer)
- Papers: Rehm et al. 2001 (`rehm_2001`, `sc_rehm_2001`), Güttinger et al. 2003 (`guttinger_2003`, `sc_guttinger_2003`),
  Uchtenhagen 2010 (`uchtenhagen_2010`, `sc_uchtenhagen_2010`). Reader 894's section is your lead: both Swiss studies have no
  comparison group: state gains as before-and-after figures in people who stayed, never as what the heroin did; Rehm's printed
  retention counts are not people; the 30 deaths have no causes given; Güttinger's abstract against its own Table 2 and
  Conclusions (no gains in work, money or friendships; welfare doubled): the table wins; 43 of 366 died, with where they died
  relative to treatment. Uchtenhagen: narrative, author wrote the protocol and declares no interest; the 1999 vote 54%.
- No claim on the site covers this yet (checked by the editor). id `cl_opi_swiss_prescribed_heroin`, file/substance `heroin`,
  section 12; pages heroin, general. Lines: `"topic": "Myths and facts"` (heroin) and `"myth_section": "m-policy"`.
- Never how, how much or how often it was given beyond the study's conditions in one phrase.
## Myth 2: "Do drugs make people violent, or do drug markets?" (new answer)
- Paper: Goldstein 1985 (`goldstein_1985`, `sc_goldstein_1985`), an essay with no data of its own; its view that market
  ("systemic") violence is most drug-related violence is labelled by the author as an impression: say so. Reader 864's section.
- Related answers on the site (do not change them; your answer must not contradict them): `cl_meth_violence`, `cl_meth_crime`.
- id `cl_gen_violence_three_ways`, file/substance `general`, section 14, relation `describes`, `draft`; pages general. Lines:
  `"topic": "Scare stories and urban legends"`, `"myth_section": "m-stories"`. If a step is stopped by an automatic filter,
  do not retry: say so and go on.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
