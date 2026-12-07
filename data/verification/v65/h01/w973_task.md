# Writer 973, batch h01 (rest of the myth list, batch 1; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h01/`. Page texts:
  `/home/claude/v65-scratch/h01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_w973.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w973.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h01/w973_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h01/w973_report.md`; slim cards for papers without one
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

## Myth 1: "Is prescribing heroin to people addicted to it just feeding the addiction?"
- Papers: Strang et al. 2010 (`strang_2010`; Lancet, RIOTT: supervised injectable heroin vs injectable methadone vs optimised oral methadone, England); Oviedo-Joekes et al. 2009 (`oviedo-joekes_2009`; NEJM, NAOMI: heroin vs methadone, Canada); Ferri et al. 2011 (`ferri_2011`; Cochrane review of heroin maintenance, 57 pages: read the summary of findings, results and the analyses you use; PDF pages). The site has `cl_opi_swiss_prescribed_heroin` (Switzerland, read it; do not repeat). NEW `cl_opi_prescribed_heroin_trials` (substance heroin, section 12): who was treated (people whom other treatment had not helped), what was compared, retention, street heroin use, crime, serious adverse events and deaths where reported, with numbers out of 100; the Cochrane review's pooled results and certainty. Supervised settings only: no dosing. If the RCT answer and the review answer read better as two answers, write two and say why. `myth_section`: `m-opioids`.
## Myth 2: "Does calling addiction a treatable illness make people judge it less?"
- Paper: McGinty et al. 2015 (`mcginty_2015`; Soc Sci Med, randomized survey experiment of news-story portrayals: untreated vs treated addiction, and stigma). The site has `cl_gen_words_labels_stigma`, `cl_gen_stigma_health_care` (read them; do not repeat). NEW `cl_gen_treatable_stigma` (substance general, section 10 or 14): who took part, what portrayals were compared, the measured effects (stigma, support for policies) with their sizes, and the limits of a vignette experiment. Person-first language. `myth_section`: `m-addiction`.
