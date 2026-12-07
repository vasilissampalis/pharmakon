# Writer 974, batch h01 (rest of the myth list, batch 1; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h01/`. Page texts:
  `/home/claude/v65-scratch/h01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_w974.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w974.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h01/w974_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h01/w974_report.md`; slim cards for papers without one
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

## Myth 1: "Are methadone and buprenorphine just swapping one addiction for another?"
- Papers: Mattick et al. 2014 (`mattick_2014`; Cochrane review, buprenorphine maintenance vs placebo and vs methadone, 63 pages: read the summary of findings, results and analyses used; PDF pages); Wakeman et al. 2020 (`wakeman_2020`; JAMA Netw Open, six treatment pathways for opioid use disorder and later overdose and serious opioid-related harm, US claims data). The site has `cl_opi_treatment_mortality` (read it; it is the deaths answer). Write what these papers add on the myth: retention in treatment and illicit opioid use (Mattick: buprenorphine vs placebo, and vs methadone, with the review's certainty), and which treatment pathways went with fewer overdoses (Wakeman: an observational study; adjusted figures, what was and was not controlled for). NEW `cl_opi_maintenance_works` (substance methadone-buprenorphine, section 12), and PATCH `cl_opi_treatment_mortality` only if Wakeman adds to it what the new answer should not repeat. No dosing (doses studied are study conditions only). `myth_section`: `m-opioids`.
## Myth 2: "Does a drink help you sleep?"
- Paper: Ebrahim et al. 2013 (`ebrahim_2013`; Alcohol Clin Exp Res, review of alcohol's effects on sleep in healthy people). The site has `cl_alc_sleep_onset`, `cl_alc_sleep_rem`, `cl_alc_sleep_stopping` (read them and the papers they rest on). PATCH those Ebrahim adds to (falling asleep, deep sleep, REM, the second half of the night), second-hand figures marked (a review), rather than a new answer. Make sure one answer's question is the myth as people say it; name which in your report. Amounts are study conditions only. `myth_section`: `m-everyday`.
