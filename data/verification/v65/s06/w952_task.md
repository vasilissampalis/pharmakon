# Writer 952, batch s06 (Start here, batch 6; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s06/`. Page texts:
  `/home/claude/v65-scratch/s06/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s06/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w952.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w952.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s06/w952_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s06/w952_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on.

## Myth 1: "Does smoking relieve stress?" and "Will quitting smoking make you more anxious and stressed?" (one answer)
- Paper: Taylor et al. 2014 (`taylor_2014`; BMJ, systematic review and meta-analysis of mental health before and after stopping smoking; PDF page numbers, cite "PDF p. N"; it carries a later correction notice: check whether the PDF includes it and whether it changes a figure you use). The site has `cl_nic_abstinence_symptoms` (withdrawal in the first weeks; read it): NEW `cl_nic_quitting_mental_health` (substance nicotine) on how anxiety, depression and stress change after quitting compared with continuing; observational, so say what that can and cannot show; lean on, do not repeat, the withdrawal answer. Both wordings go in the lines. `myth_section`: `m-everyday`; pages: nicotine.
## Patch: "Is weed not addictive?"
- Papers: Compton et al. 2019 (`compton_2019`; Drug Alcohol Depend; PDF pages) and Dawson et al. 2024 (`dawson_2024`; Drug Alcohol Depend; PDF pages). PATCH `cl_can_not_addictive` (read it first): what share of people who use cannabis meet criteria for cannabis use disorder, by how often they use, in these samples; keep it plain that most people who use do not, and that some do. Lines for the patched answer and two new cards. `myth_section`: `m-cannabis`; pages: cannabis.
## Patch: "Do ADHD medicines lead to drug problems later?"
- Paper: Quinn et al. 2017 (`quinn_2017`; Am J Psychiatry, US insurance claims, within-person comparison of periods on and off ADHD medication). PATCH `cl_mph_adhd_later_drug_problems` (read it first): what Quinn adds to the Humphreys meta-analysis, with its design and what it can and cannot show. Lines and two new cards. `myth_section`: `m-stimulants`; pages: methylphenidate, amphetamine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
