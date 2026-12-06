# Writer 919, batch s02 (Start here, batch 2; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s02/`. Page texts:
  `/home/claude/v65-scratch/s02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w919.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w919.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s02/w919_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s02/w919_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does alcohol kill brain cells, or is moderate drinking harmless for the brain?"
- Papers: Daviet et al. 2022 (`daviet_2022`; UK Biobank brain imaging, 36,678 adults) and Harper 2009 (`harper_2009`; review of
  alcohol-related brain damage; page 1 taken as a cover: check it). Existing answers `cl_alc_brain_cells` (cell counts in heavy
  drinkers) and `cl_alc_moderate_brain` (Whitehall II): PATCH where these add; a NEW answer only for what neither carries.
  Associations stay associations (UK Biobank: middle-aged, mostly white, volunteers); give the volumes as the paper gives them,
  with its own comparison (e.g. years of ageing) only as the authors framed it. `myth_section`: `m-everyday`; pages: alcohol.
## Myth 2: "Is a drink a day good for you?"
- Paper: Fillmore et al. 2007 (`fillmore_2007`; meta-analysis on misclassifying former and occasional drinkers as abstainers).
  Stockwell et al. 2016 is not in his folder: not used. Existing `cl_alc_low_volume_mortality` (alcohol.json): PATCH it where
  Fillmore adds (the bias, how many studies had it, what the pooled risk was with and without it). `myth_section`:
  `m-everyday`; pages: alcohol.
## Myth 3: "Is red wine good for your heart?"
- Paper: Semba et al. 2014 (`semba_2014`; resveratrol from diet, measured in urine, in older adults in Chianti; PDF numbering).
  Existing `cl_alc_heart_cohorts`, `cl_alc_heart_genes` (heart and drinking in general). NEW `cl_alc_red_wine_resveratrol`
  (substance alcohol): what was measured and what was not found, in whom; "no association found" is never "no effect".
  `myth_section`: `m-everyday`; pages: alcohol.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
