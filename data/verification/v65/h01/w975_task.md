# Writer 975, batch h01 (rest of the myth list, batch 1; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h01/`. Page texts:
  `/home/claude/v65-scratch/h01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_w975.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w975.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h01/w975_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h01/w975_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth may still get its own new answer when the papers
  carry something the existing answers do not; it may lean on, but must not repeat, them.
- Write each question in people's words (the myth as people say it), and lead the short line with what they want to know.
- Anchor check for patches too: run v65_anchorcheck.py on the patch file.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- The paper descriptions below are the editor's leads: the paper wins. Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic filter
  stopped: note it in your report and go on. State exactly what each paper found and no more; a reassuring finding needs its
  limits beside it as much as a scary one. Amounts in papers are study conditions only; skip dosing tables; no dosing,
  administration or "how to" guidance anywhere.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add`
named paths, never `-A`; if the push is refused, `git pull --rebase -q origin main` then push).

## Myth 1: "Is kratom as addictive and deadly as heroin?"
- Paper: Kruegel & Grundmann 2018 (`kruegel_2018`; Neuropharmacology, review of kratom's pharmacology, abuse liability and dependence; accepted manuscript: PDF pages). The site has `cl_kra_use_survey` and `cl_kra_deaths` (read them; do not repeat). NEW `cl_kra_addictive` (substance kratom, section 8): what is known of dependence and withdrawal in people, what comes only from animals or cells (say so: never as a human fact), how it compares with classic opioids where the review says so, second-hand figures marked. `myth_section`: `m-opioids`.
## Myth 2: "Should kratom be banned?"
- Paper: Prozialeck et al. 2019 (`prozialeck_2019`; Int J Drug Policy, kratom policy and the evidence behind proposed bans). NEW `cl_kra_ban` (substance kratom, section 14), or a patch of `cl_kra_addictive` if the paper carries no more than evidence on harms: state what the authors argue as THEIR view (a commentary or review) and the evidence they cite, second-hand. The site takes no side on the law: say what the evidence shows and what the authors argue. `myth_section`: `m-policy`.
## Myth 3: "Is Spice just synthetic weed?"
- Paper: Castaneto et al. 2014 (`castaneto_2014`; Drug Alcohol Depend, review of synthetic cannabinoids' pharmacology, effects and harms compared with cannabis; accepted manuscript: PDF pages, 99 pages: read the abstract, conclusions and the sections you use). The site has `cl_scb_hangover_vs_cannabis`, `cl_scb_zombie_outbreak` (read them). NEW `cl_scb_vs_cannabis` (substance synthetic-cannabinoids, section 6): how they differ from THC (receptor action, strength, what is in products), the harms reported (case reports and poison-centre series: say what kind of evidence), second-hand figures marked. Nothing on amounts. `myth_section`: `m-everyday`.
