# Writer 983, batch h02 (rest of the myth list, batch 2; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h02/`. Page texts:
  `/home/claude/v65-scratch/h02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files : new claims `data/claims/_incoming/v65_w983.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w983.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h02/w983_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h02/w983_report.md`; slim cards for papers without one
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

## Myth 1: "Do fentanyl test strips actually help?"
- Paper: Peiper et al. 2019 (`peiper_2019`; Int J Drug Policy, people who inject drugs given test strips in Rhode Island: what they found and whether they changed what they did). The site has `cl_dc_overdose_strip_users` (read it). PATCH it with what Peiper carries (self-reported behaviour change is self-report: say so; no overdose outcome unless the paper measured one), or NEW `cl_dc_strips_behaviour` (substance drug-checking, section 11) if the patch would make it a different answer. `myth_section`: `m-opioids`.
## Myth 2: "Do prescription painkillers lead people to heroin?"
- Paper: Compton, Jones & Baldwin 2016 (`compton_2016`; N Engl J Med review article on the relationship between non-medical use of prescription opioids and heroin use). The site has `cl_gen_gateway` (cannabis) and `cl_opi_stopping_painkillers_overdose` (read them; do not repeat). NEW `cl_opi_painkillers_to_heroin` (substance prescription-opioids, section 10): how many people who misuse painkillers start heroin and how many who use heroin started with painkillers, which direction the figures run (second-hand survey figures with their source and years, marked), and what the authors say about cause and other factors, as theirs. `myth_section`: `m-opioids`.
## Myth 3: "Why did overdose deaths come in three waves?"
- Paper: Ciccarone 2019 (`ciccarone_2019`; Int J Drug Policy, commentary on the triple wave epidemic: prescription opioids, heroin, then illicit fentanyl). NEW `cl_opi_three_waves` (substance fentanyl-and-analogues, section 10): the waves with their years and the figures the paper cites (second-hand, marked), and what the author argues about causes stated as his view (a commentary). Lean on but never repeat `cl_opi_painkillers_to_heroin`. `myth_section`: `m-opioids`.
