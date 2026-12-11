Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-11.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h23/`. Page texts:
  `/home/claude/v65-scratch/h23/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h23/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h23/wN_simple.json`; report `data/verification/v65/h23/wN_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth in your task).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth may still get its own new answer when the papers
  carry something the existing answers do not; it may lean on, but must not repeat, them.
- Write each question in people's words (the myth as people say it), and lead the short line with what they want to know.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- The paper descriptions in your task are the editor's leads, written before reading: the paper wins. Look at page 1 of each paper before
  citing pages. Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.
  State exactly what each paper found and no more; a reassuring finding needs its limits beside it as much as a scary one. Amounts in papers
  are study conditions only; skip dosing tables; no dosing, administration or "how to" guidance anywhere.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean if any, commit and push your files only: `git add`
named paths, never `-A`; see the sync line below).

## This batch's papers

- Surprises only (the senior author's word of 10 December 2026): each myth is a common belief about drugs or the people who use them that the
  data turn upside down. Lead the short line, the plain paragraph and every myth-or-fact card with the surprise, in people's words, and keep every
  hedge. A surprise is never bigger than its paper: a survey or a cohort shows a link, never a cause ("linked with", never "protects" or
  "causes"); a small trial is a small trial; an animal study is about that animal.
- Page numbering (prep.json `basis`, `cite_as`). Printed pages ("p. N"): `freudenmann_2006` (1241-1245), `sneader_1998` (1697-1699),
  `rasmussen_2008` (974-985), `hernan_2002` (276-284), `pullan_1994` (811-815), `newhouse_2012` (91-101), `wilkinson_2018` (150-158),
  `lyons_2018` (811-819), `grabski_2022` (152-162). PDF pages ("PDF p. N"): `malik_2019` (1-5), `nagele_2015` (his PDF is the Author's
  Accepted Manuscript, 32 pages, tables and figures at the end: never the issue's pp. 10-18), `myles_2025` (1-10), `reid_2019` (1-7),
  `morelli_2021` (1-3), `yorkwilliams_2019` (the Frontiers provisional PDF, 1-17), `hockings_2015` (1-6), `campbell_2022` (1-6).
- `pullan_1994` is a scan: its page texts are OCR (machine-read from the picture). Check every number you take from it on the page picture
  (`pdftoppm -r 150 -f 1 -l 5 -png <pdf> /tmp/pullan`: PDF page 1 = p. 811); OCR can misread digits and names. Its `locate` words must still be
  found in the OCR text (copy them from the .txt file).
- History papers (Freudenmann 2006, Sneader 1998, Rasmussen 2008, Morelli 2021) are historians' accounts: dates, names, documents and figures
  stated as the paper gives them, with "according to the documents the author read" where a reader could take a reading for a measurement.
  A figure an author takes from another source is second-hand: say so. Grade such answers by what they are (historical documents, read by one
  or two authors), never higher than the paper carries.
- Prescribed or trial medicines (ketamine, nitrous oxide, nicotine as a treatment): findings of trials only, never advice to start, stop or
  change a treatment; the safe line is "ask a doctor", never our own rule. No amounts anywhere in lines or cards (trial conditions may stand in
  the statement only, as conditions, never as guidance).
- No retraction or correction is listed for any paper of this batch (prep.json, retraction: clear).
- Tables do not survive text extraction: for a figure taken from a table, look at the page picture (pdftoppm -r 150) before citing it.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files.
