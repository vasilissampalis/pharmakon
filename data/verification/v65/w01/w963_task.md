# Writer 963, batch w01 (his WTF list, batch 1; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/w01/`. Page texts:
  `/home/claude/v65-scratch/w01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/w01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w963.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w963.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/w01/w963_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/w01/w963_report.md`; slim cards for papers without one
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

## Myth 1: "Can people use cocaine for years without losing control?"
- Paper: Cohen & Sas 1994 (`cohen_1994`; Addict Res, ten years of cocaine use in non-deviant users in Amsterdam). NEW `cl_coc_controlled_use` (substance cocaine): who was followed, how their use changed over the years, how many stayed in control, and how the sample was found (not representative). The site has `cl_coc_dependence_onset` and `cl_opi_controlled_use` (read them; do not repeat). `myth_section`: `m-addiction`.
## Myth 2: "Can people use heroin now and then without getting hooked?"
- Paper: `anon_1976` ("The natural history of 'chipping'", Am J Psychiatry 1976; 4 pages; look at page 1 for who wrote it and say in your report whether the record's author field is right). PATCH `cl_opi_controlled_use` (read it; it holds Shewan 2005): add what this paper carries (occasional heroin use over time; how its people were found; that it is an early descriptive study). `myth_section`: `m-addiction`.
## Myth 3: "Do people get over cocaine addiction without treatment?"
- Paper: Toneatto et al. 1999 (`toneatto_1999`; Psychol Addict Behav, natural recovery from cocaine dependence). The site has `cl_gen_remission` (read it): PATCH `cl_gen_remission` with what Toneatto 1999 carries for cocaine, or NEW `cl_coc_recovery_without_treatment` if the cocaine finding needs its own answer (then lean on, do not repeat, cl_gen_remission). `myth_section`: `m-addiction`.
## Myth 4: "Do most people who use drugs young stop by their thirties?"
- Paper: Chen & Kandel 1995 (`chen_1995`; Am J Public Health, the natural history of drug use from adolescence to the mid-thirties in a general population sample). PATCH `cl_gen_remission` (if you patch it for Myth 3 too, one patch file holds both, in one entry) or NEW `cl_gen_stop_by_thirties` if it answers a different question (use, not addiction: say which). `myth_section`: `m-addiction`.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add` named paths, never `-A`).
