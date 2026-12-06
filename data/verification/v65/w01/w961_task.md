# Writer 961, batch w01 (his WTF list, batch 1; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/w01/`. Page texts:
  `/home/claude/v65-scratch/w01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/w01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w961.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w961.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/w01/w961_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/w01/w961_report.md`; slim cards for papers without one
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

## Myth 1: "Are people who have used psychedelics more likely to commit crimes?"
- Paper: Hendricks et al. 2018 (`hendricks_2018`; J Psychopharmacol, US National Survey on Drug Use and Health, lifetime classic psychedelic use and criminal behaviour). NEW `cl_psy_crime` (substance psychedelics): the associations, what was adjusted for, and that a cross-sectional survey cannot show that psychedelics prevent crime. `myth_section`: `m-psychedelics`.
## Myth 2: "Do psychedelics make men more violent towards their partners?"
- Paper: Walsh et al. 2016 (`walsh_2016`; J Psychopharmacol, men in a criminal justice sample, psychedelic use and intimate partner violence). NEW `cl_psy_partner_violence` (substance psychedelics). Who was studied, what was measured, the direction of the association and its limits. `myth_section`: `m-psychedelics`.
## Myth 3: "Was LSD ever used to treat alcoholism, and did it work?"
- Paper: Krebs & Johansen 2012 (`krebs_2012b`; J Psychopharmacol, meta-analysis of randomized trials of LSD for alcoholism, 1966-1970). NEW `cl_lsd_alcoholism` (substance lsd): how many trials and people, what was compared, the pooled effect at each follow-up, how long it lasted, and the trials' age and quality. Amounts given in the trials are study conditions only (or leave them out). `myth_section`: `m-psychedelics`.
## Myth 4: "How does weed affect driving?"
- Paper: Hartman & Huestis 2013 (`hartman_2013`; Clin Chem, review of cannabis effects on driving skills: simulator, on-road and epidemiological studies). The site has `cl_mix_cannabis_driving_alone` (crash risk, read it) and `cl_mix_cannabis_alcohol_driving`: PATCH `cl_mix_cannabis_driving_alone` with what Hartman 2013 carries that it lacks (which driving skills change in experiments, how people compensate, how long effects were measured), or NEW `cl_can_driving_skills` if the patch would turn the crash-risk answer into a different answer. Second-hand figures marked as such (a narrative review). No amounts or timing advice for driving. `myth_section`: `m-cannabis`.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add` named paths, never `-A`).
