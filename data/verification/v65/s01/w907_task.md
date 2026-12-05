# Writer 907, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w907.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w907.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w907_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w907_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does ecstasy put holes in your brain?"
- Papers: Halpern et al. 2004 (`halpern_2004`; people with minimal use of other drugs), Jager et al. 2007 (`jager_2007`;
  prospective fMRI of people who began to use), Roberts et al. 2016 (`roberts_2016`; meta-analysis of serotonin transporter
  imaging; an accepted manuscript, cite "PDF p. N"), Halpern et al. 2011 (`halpern_2011`; already cited by the site).
  NOT `muller_2019`: his file is a copy of Roberts 2016 (mis-saved); do not cite it.
- Existing answers to read first: `cl_mdma_neurotoxicity_contested`, `cl_mdma_sert_binding`, `cl_mdma_sert_prospective`,
  `cl_mdma_minimal_polydrug`, `cl_mdma_memory` (mdma.json). Likely shape: a NEW myth answer `cl_mdma_holes_in_brain`
  (substance mdma, section 14): where the "holes" story came from only if a paper you read says so (never from memory), what
  scans and tests in people actually show, in plain numbers; plus PATCHES where a paper adds to an existing answer (Roberts
  to `cl_mdma_sert_binding`; Halpern 2004 to `cl_mdma_minimal_polydrug`; Jager to `cl_mdma_sert_prospective` or
  `cl_mdma_memory`). Do not repeat what the existing answers already say; you decide, say which in the report.
- `myth_section`: `m-stimulants`; pages: mdma.
## Myth 2: "Is today's weed much stronger than it used to be?"
- Paper: ElSohly et al. 2016 (`elsohly_2016`; US seized samples over two decades; accepted manuscript, cite "PDF p. N").
- Existing answer: `cl_can_potency_trends` (cannabis.json; rests on Freeman 2021). PATCH it with ElSohly's US figures (THC
  and CBD, the THC:CBD ratio, the years and the samples: seized by police, so not a sample of what people buy). A new
  answer only if the myth needs something the patched answer cannot carry. `myth_section`: `m-cannabis`; pages: cannabis.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
