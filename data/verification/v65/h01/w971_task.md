# Writer 971, batch h01 (rest of the myth list, batch 1; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h01/`. Page texts:
  `/home/claude/v65-scratch/h01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_w971.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w971.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h01/w971_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h01/w971_report.md`; slim cards for papers without one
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

## Myth 1: "Are alcohol and tobacco safer than illegal drugs?"
- Paper: Lachenmeier & Rehm 2015 (`lachenmeier_2015`; Sci Rep, margin of exposure: toxicity against amounts people take, for alcohol, nicotine, cocaine, heroin, cannabis and others). NEW `cl_gen_toxicity_margin` (substance general, section 6 or 10): the method, what ranked how, what a margin of exposure does and does not measure (acute toxicity only: not dependence, injury, social harm), the authors' own caveats. No amounts. `myth_section`: `m-everyday`.
## Myth 2: "Is smoking weed the same as taking THC pills?"
- Paper: Hart et al. 2002 (`hart_2002`; Psychopharmacology, smoked cannabis vs oral THC in a residential lab study). The site has `cl_can_smoked_vs_vaped` (read it). NEW `cl_can_smoked_vs_pills` (substance cannabis, section 5): who, what was compared, which effects differed and which did not, the sample's size and who they were. Amounts are study conditions only; no route compared for strength as advice (state what the study found, never which way is "better" to take). `myth_section`: `m-cannabis`.
## Myth 3: "Is mixing cocaine and alcohol more dangerous because of cocaethylene?"
- Paper: Hart et al. 2000 (`hart_2000b`; intravenous cocaethylene vs cocaine in people who use cocaine). First search the site's claims for cocaine with alcohol (ids with `coc` and `alc` or `mix`; read them). PATCH the closest existing answer if Hart 2000 adds to it, else NEW `cl_coc_cocaethylene` (substance cocaine, section 6): what cocaethylene did compared with cocaine in this study (effects, heart rate, blood pressure, how long), the sample, and that it was given on its own, not made in the body by drinking. Mixing only as risk facts. `myth_section`: `m-stimulants`.
## Myth 4: "Is vaping as harmful as smoking?"
- Paper: Shahab et al. 2017 (`shahab_2017`; Ann Intern Med, biomarkers of nicotine, carcinogens and toxicants in long-term vapers, smokers, dual users and NRT users). The site has `cl_nic_vapes_exposure`, `cl_nic_vapes_harms`, `cl_nic_vapes_relative_risk` (read them). PATCH the one Shahab adds to (likely `cl_nic_vapes_exposure`) rather than a new answer, unless it carries something none says. Biomarkers are exposure, not disease: say so. Nothing about vaping to stop smoking (that topic waits for the senior author). `myth_section`: `m-everyday`.
