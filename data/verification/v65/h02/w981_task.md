# Writer 981, batch h02 (rest of the myth list, batch 2; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h02/`. Page texts:
  `/home/claude/v65-scratch/h02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files : new claims `data/claims/_incoming/v65_w981.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w981.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h02/w981_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h02/w981_report.md`; slim cards for papers without one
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

## Myth 1: "What is MDMA-assisted therapy, and does it work?"
- Paper: Sessa, Higbed & Nutt 2019 (`sessa_2019`; Front Psychiatry, narrative review of MDMA's history, pharmacology and MDMA-assisted psychotherapy before the phase 3 trials). The site already has eight answers on the phase 3 and pooled phase 2 PTSD trials (`cl_mdma_ptsd_*`; read `cl_mdma_ptsd_efficacy` and `cl_mdma_ptsd_adverse_events`; never repeat them). NEW `cl_mdma_assisted_therapy_what` (substance mdma, section 12) ONLY for what the paper carries that those lack (what the therapy is and how a session is set up, its history, what the authors argue about mechanism, stated as theirs; any figures second-hand and marked); if it adds nothing, no answer and one line of reason in your report. `myth_section`: `m-psychedelics`.
## Myth 2: "What does LSD actually do to a healthy person?"
- Paper: Schmid et al. 2015 (`schmid_2015`; Biol Psychiatry, double-blind placebo-controlled crossover trial of LSD in 16 healthy people: subjective, autonomic, endocrine effects). The site has `cl_lsd_response_predictors`, `cl_lsd_vs_psilocybin`, `cl_lsd_body_toxicity`, `cl_lsd_stays_in_body` (read them; do not repeat). NEW `cl_lsd_healthy_effects` (substance lsd, section 5): what people felt and what was measured against placebo, with numbers from the tables, who was studied and under what care; the laboratory dose is a study condition only. `myth_section`: `m-psychedelics`.
## Myth 3: "What does modern research say about LSD?"
- Paper: Liechti 2017 (`liechti_2017`; Neuropsychopharmacology, review of modern clinical LSD research; accepted manuscript: PDF pages). One answer with Myth 2 or a patch of an existing LSD answer if it carries nothing new on its own; otherwise NEW `cl_lsd_modern_research` (substance lsd, section 14): what the modern trials have and have not shown (therapeutic results: how many people, controlled or not), second-hand figures marked. `myth_section`: `m-psychedelics`.
