# Writer 965, batch w01 (his WTF list, batch 1; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/w01/`. Page texts:
  `/home/claude/v65-scratch/w01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/w01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w965.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w965.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/w01/w965_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/w01/w965_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on. These are "WTF" papers (findings that overturn beliefs): state exactly
  what each found and no more; a surprising finding needs its limits beside it just as much as a scary one.

## Myth 1: "Did legal medical cannabis cut violent crime near the Mexican border?"
- Paper: Gavrilova, Kamada & Zoutman 2019 (`gavrilova_2019`; Econ J, medical marijuana laws and violent crime in US states bordering Mexico; 44 PDF pages, PDF page numbers). NEW `cl_can_border_crime` (substance cannabis): what was compared, the estimated change in violent crime and by which crimes, the mechanism the authors propose (and that it is their interpretation), and what the design can and cannot show. `myth_section`: `m-policy`.
## Myth 2: "Did legal weed cause more road deaths?"
- Paper: Hansen, Miller & Weber 2020 (`hansen_2020`; Econ Inq, recreational marijuana legalization in Colorado and Washington and traffic fatalities, synthetic control; PDF pages). NEW `cl_can_legal_road_deaths` (substance cannabis): what was compared, what was found, the confidence of the estimate, and its limits. The site has `cl_mix_cannabis_driving_alone` (crash risk of individual drivers; lean on it, do not repeat). `myth_section`: `m-policy`.
## Myth 3: "Does decriminalising cannabis make more teens use it?"
- Paper: Grucza et al. 2018 (`grucza_2018`; Int J Drug Policy, California's 2010 decriminalization of cannabis and youth outcomes). The site has `cl_can_legal_teens` (recreational legalization, read it): NEW `cl_can_decrim_teens` (decriminalization differs from legalization: say so), or PATCH `cl_can_legal_teens` only if it is the same question. `myth_section`: `m-policy`.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add` named paths, never `-A`).

## Added by the editor after your first hand-over: Myth 4: "Did legal weed free police to solve other crimes?"
- Paper: Makin et al. 2019 (`makin_2019`; Police Quarterly, recreational marijuana legalization and crime clearance rates in Colorado and Washington; the file you found under hansen's name; PDF pages, texts in `text/makin_2019/`). NEW `cl_can_legal_police_clearance` (substance cannabis): what was compared, what was found for each crime type and state, and what the design can and cannot show. `myth_section`: `m-policy`. Hansen 2020 stays out (the right file is asked of him).
