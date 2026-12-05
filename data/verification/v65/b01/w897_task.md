# Writer 897, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w897.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w897.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w897_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w897_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myth 1: 'Are "overdose" deaths always caused by the drug alone?' (patches)
- Papers: Ruttenber et al. 1984 (`ruttenber_1984`, card `sc_ruttenber_1984`), Zador et al. 1996 (`zador_1996`, `sc_zador_1996`),
  Ruhm 2016 (`ruhm_2016`, `sc_ruhm_2016`). Reader 893's section of the reports is your lead (note its warnings: Ruttenber's
  Table 1 not its text for morphine; Zador's shifting denominators 152/150/138/68; the 87% and 22% are of the 68 alcohol-positive
  deaths; Ruhm's 17,670 not to be cited; nothing in Ruhm validated against toxicology).
- Existing answers, to PATCH (never a new answer for the same thing): `cl_opi_deaths_heroin_alone` (heroin.json; rests on the
  Darke & Zador 1996 review `darke_1996`: add Zador 1996 as the PRIMARY series it leans on, with its strongest facts: one drug
  alone in 27%, two or more in 71%; alcohol present in 45% but named on 7% of certificates; 80% coded as dependence; median blood
  morphine lower with alcohol), and `cl_gen_deaths_missed` (general.json; already cites `ruhm_2018`, a different paper: add Ruhm
  2016's correction for certificates naming no drug, 38.6% to 54.3% opioid analgesics, 26.9% to 42.8% two or more classes, 2012).
  Ruttenber: the comparison groups are other deaths, not survivors: say so; add where it qualifies.
  Lines entry for `cl_opi_deaths_heroin_alone`: `"topic": "Drug deaths"`, `"myth_section": "m-opioids"`, pages heroin, general.
  For `cl_gen_deaths_missed`: `"topic": "How drug deaths are counted"`, `"myth_section": "m-stories"`, pages general.
## Myth 2: "Do heroin overdoses come from too much heroin?" (new answer)
- Paper: Darke & Hall 2003 (`darke_2003`, `sc_darke_2003`; the reference record names one author, the PDF two: report it), a
  narrative review: every figure second-hand, so the claim stays `draft` and says so; the p. 195 "0.004%" is unusable. Ruttenber's
  finding (quantity, price and quinine predict deaths equally well only across 1972 to 1982) and Zador's lower morphine with
  alcohol may stand as primary anchors here.
- id `cl_opi_overdose_too_much`, file/substance `heroin`, section 14; pages heroin. Lines: `"topic": "Myths and facts"`,
  `"myth_section": "m-opioids"`.
- Never amounts, never what to do in an overdose (his own text), never signs to act on.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
