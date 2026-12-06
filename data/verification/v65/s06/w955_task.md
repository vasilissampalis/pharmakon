# Writer 955, batch s06 (Start here, batch 6; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s06/`. Page texts:
  `/home/claude/v65-scratch/s06/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s06/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w955.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w955.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s06/w955_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s06/w955_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on.

## Myth 1: "Is sugar as addictive as cocaine?"
- Paper: Westwater et al. 2016 (`westwater_2016`; Eur J Nutr, critical review of sugar addiction in animals and humans). NEW `cl_gen_sugar_addiction` (substance general; animal findings marked as animal findings). `myth_section`: `m-addiction`; pages: general (and cocaine if the comparison is made).
## Myth 2: "Did decriminalising drugs in Oregon cause more overdose deaths?"
- Paper: Zoorob et al. 2024 (`zoorob_2024`; JAMA Netw Open, Oregon Measure 110 and fatal overdoses, with fentanyl's arrival accounted for; PDF pages). The site has `cl_gen_portugal` (read it): NEW `cl_gen_oregon_decrim` (substance general): what was compared, what was found before and after accounting for fentanyl, and what such a design can and cannot show. `myth_section`: `m-policy`.
## Myth 3: "Do drugs cause crime?"
- Paper: Bennett et al. 2008 (`bennett_2008`; Aggress Violent Behav, meta-analysis of drug use and crime). The site has `cl_gen_violence_three_ways` and `cl_meth_crime` (read both): NEW `cl_gen_drugs_crime` (substance general): the odds by drug, that association is not cause, and what the authors say on direction. `myth_section`: `m-addiction`.
## Patch: "Does meth make people violent?"
- Paper: McKetin et al. 2014 (`mcketin_2014`; Addiction, within-person analysis of violent behaviour during periods of methamphetamine use). PATCH `cl_meth_violence` (read it first; it already holds McKetin 2019, 2020 and Foulds 2020: add only what McKetin 2014 carries that it does not). Lines and two new cards. `myth_section`: `m-stimulants`; pages: methamphetamine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
