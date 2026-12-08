Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-08.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h11b/`. Page texts:
  `/home/claude/v65-scratch/h11b/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h11b/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h11b/wN_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h11b/wN_report.md`; slim cards for papers without one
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

- Page numbering: simmons_2022 by printed page (journal pages 1843-1856 on 14 PDF pages; say in your report if page 1 shows an accepted manuscript instead).
- Retraction or correction: none listed for simmons_2022.
- Tables do not survive text extraction: for a figure taken from a table or a forest plot, look at the page picture (pdftoppm -r 150) before citing it.
- Never a blood level, an amount or a time as a safe limit; study conditions only, as the paper gives them.
