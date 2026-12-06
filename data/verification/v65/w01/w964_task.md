# Writer 964, batch w01 (his WTF list, batch 1; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/w01/`. Page texts:
  `/home/claude/v65-scratch/w01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/w01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w964.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w964.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/w01/w964_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/w01/w964_report.md`; slim cards for papers without one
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

## Myth 1: "Do ecstasy deaths usually involve ecstasy alone?"
- Paper: Schifano et al. 2003 (`schifano_2003`; Hum Psychopharmacol, ecstasy-related deaths in England and Wales, 1997-2000). The site has `cl_mdma_deaths_medicines` and `cl_mdma_deaths_fatal_level` (read them): PATCH `cl_mdma_deaths_medicines` (how many deaths had ecstasy alone vs with other drugs) or NEW `cl_mdma_deaths_alone` if that answer cannot carry it. Death-certificate data: what "related" means here. No amounts. `myth_section`: `m-stimulants`.
## Myth 2: "Has anyone died of an overdose inside a supervised injection site?"
- Paper: Kennedy et al. 2017 (`kennedy_2017`; Curr HIV/AIDS Rep, systematic review of supervised injection facilities). The site has `cl_opi_supervised_injection` and `cl_opi_supervised_injection_crime` (read them): NEW `cl_opi_sis_deaths_inside` (substance opioids) on deaths inside facilities and overdose outcomes as the review reports them (second-hand figures marked), or PATCH `cl_opi_supervised_injection` if the review only adds to it. `myth_section`: `m-policy`.
## Myth 3: "Does cutting people off their painkillers prevent overdoses?"
- Paper: Oliva et al. 2020 (`oliva_2020`; BMJ, US Veterans Health Administration, stopping long-term opioid treatment and later overdose or suicide deaths). NEW `cl_opi_stopping_painkillers_overdose` (substance opioids): who, what was compared, the association by length of treatment, and that it is observational. Suicide is reported only as the paper's outcome, in plain neutral words, nothing more. `myth_section`: `m-opioids`.
## Patch: "Does smoking relieve stress?" (two sources)
- (a) Parrott 1999 (`parrott_1999`; Am Psychol, "Does cigarette smoking cause stress?"; 4 pages, pp. 817-820, now the whole paper). PATCH `cl_nic_quitting_mental_health` (read it; it holds Taylor 2014): add what Parrott 1999 carries (smokers' stress levels, mood between cigarettes, stress after quitting), marking what is the author's argument and what are second-hand findings.
- (b) Taylor 2014's correction (BMJ 2014;348:g2216; PDF `/mnt/user-data/uploads/DrugEncyclopedia/PDFs/Nicotine/taylor_2014_correction_bmj_g2216.pdf`, one page; text `/home/claude/v65-scratch/w01/taylor_2014_correction.txt`): Table 8's depression estimates for general and psychiatric populations were wrong in the paper and in its text (corrected to −0.23, −0.37 to −0.09, general; −0.53, −0.77 to −0.29, psychiatric). In the same patch, correct every place in `cl_nic_quitting_mental_health` (anchors' `extracted`, statement, magnitude, plain lines, cards) that gives the old −0.39 / −0.30 pair: the anchor keeps reference `taylor_2014`, its locator adds "as corrected (BMJ 2014;348:g2216)", its `quote` stays from the paper's page; put the correction's own wording (at most 15 words) in your report for the editor. Conclusion unchanged, as the correction says.
- `myth_section`: `m-everyday`.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add` named paths, never `-A`).
