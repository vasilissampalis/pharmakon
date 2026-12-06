# Writer 917, batch s02 (Start here, batch 2; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s02/`. Page texts:
  `/home/claude/v65-scratch/s02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w917.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w917.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s02/w917_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s02/w917_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Is ecstasy safe if you only take it now and then?"
- Paper: Jager et al. 2007 (`jager_2007`; prospective fMRI study of novice users; its text is also in s01 and some of it is
  anchored in `cl_mdma_holes_in_brain` and `cl_mdma_minimal_polydrug`). Parrott et al. 2002 is not yet saved: not used. NEW
  `cl_mdma_occasional_use` (substance mdma) only if, with the existing answers, it gives the myth a clear answer; it may lean
  on them. "No harm found on these tests" is never "safe": name what was and was not measured, the numbers used, and the
  acute risks the existing answers carry (lean on `cl_mdma_hyponatremia`, `cl_mdma_overheating` by id, do not repeat them).
  `myth_section`: `m-stimulants`; pages: mdma.
## Myth 2: "Does ecstasy drain your spinal fluid?"
- Paper: McCann et al. 2000 (`mccann_2000`; PDF numbering). Existing: `cl_mdma_csf_5hiaa` (McCann 1994: spinal fluid
  serotonin metabolite). The myth likely grew from lumbar punctures in research: say only what the papers say (who had a
  lumbar puncture and why, what was measured). NEW `cl_mdma_spinal_fluid` (substance mdma) leaning on `cl_mdma_csf_5hiaa`,
  or a patch of it: you decide. Never a statement about all research from one paper's silence.
  `myth_section`: `m-stories`; pages: mdma.
## Patch: "Does ecstasy put holes in your brain?"
- Paper: Müller et al. 2019 (`muller_2019`; neuroimaging meta-analysis; an accepted manuscript, PDF numbering, 31 pages).
  Existing `cl_mdma_holes_in_brain` (mdma.json): PATCH where it adds (what the pooled imaging found, in how many studies and
  people, effect sizes as given, limits: cross-sectional, polydrug, heterogeneity). In s01, his file was a copy of Roberts
  2016; it is now the right paper (title check passed). `myth_section`: `m-stimulants`; pages: mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
