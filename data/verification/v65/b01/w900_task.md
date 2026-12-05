# Writer 900, batch b01 (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/b01/`. Page texts:
  `/home/claude/v65-scratch/b01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/b01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w900.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w900.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/b01/w900_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/b01/w900_report.md`; slim cards for papers without one.
- Existing first-pass cards: do not rewrite them; if one is wrong on a point you use, say so in the report (the PDF wins).
  The first readers' notes are in `data/verification/pdf-2026-12-03d/first-reader-reports.md` (only the sections named).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.

## Myths 1 and 2: "Do most people who use drugs become addicted?" and "Is cocaine more addictive than weed?"
- Papers: Wagner & Anthony 2002 (`wagner_2002b`, `sc_wagner_2002b`; reader 894: about 10% cannabis, 21% cocaine, 20% alcohol of
  people who ever used each became dependent; both printed GEE intervals misprinted: do not cite them), Vsevolozhskaya & Anthony
  2017 (`vsevolozhskaya_2017`, NO card), Grant et al. 2016 (`grant_2016`, NO card; NESARC-III: drug use disorder in the whole
  population, not among people who used: keep the denominator right; online-first PDF, cite "PDF p. N"). Write slim cards for the
  two in `data/study-cards/_incoming/cross-cutting/`.
- Existing answer to PATCH: `cl_gen_most_users_not_addicted` (general.json; Lopez-Quintero 2011, Heyman, Hart). Add what these
  papers add (Wagner: the share within a few years for each drug; Vsevolozhskaya: how the estimated chance changes with time since
  first use, by drug; Grant: only if it helps the person's question, with its denominator). Lines entry: `"topic": "Addiction and
  recovery"`, `"myth_section": "m-addiction"`, pages general, cocaine, cannabis.
- "Is cocaine more addictive than weed?": a NEW answer only if the papers carry a comparison a person can use (the same survey,
  the same measure, cocaine against cannabis): id `cl_coc_vs_cannabis_dependence`, file/substance `cocaine`, section 8; pages
  cocaine, cannabis; lines `"topic": "Myths and facts"` (cocaine), `"myth_section": "m-addiction"`. Do not contradict
  `cl_coc_dependence_onset` and `cl_can_dependence_how_many` (read them); a model's estimate is an estimate, not a measurement.
## Myth 3: "Why are many ecstasy studies weaker than they look?" (patch)
- Paper: Krebs & Johansen 2012 (`krebs_2012`, `sc_krebs_2012`), a two-page letter re-analysing Bauernfeind et al. 2011 (not on
  file): its recalculation is not documented: say so. Reader 863's section.
- Existing answer to PATCH: `cl_mdma_research_quality` (mdma.json; rests on Cole 2014 alone). Add Krebs as one worked example of a
  weakness, never as proof about all ecstasy studies. Lines entry: `"topic": "The big debate"`, `"myth_section": "m-stories"`,
  pages mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
