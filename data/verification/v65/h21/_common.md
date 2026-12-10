Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-10.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h21/`. Page texts:
  `/home/claude/v65-scratch/h21/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h21/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h21/wN_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h21/wN_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth in your task).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth may still get its own new answer when the papers
  carry something the existing answers do not; it may lean on, but must not repeat, them.
- Write each question in people's words (the myth as people say it), and lead the short line with what they want to know.
- Anchor check for patches too: run v65_anchorcheck.py on the patch file.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- The paper descriptions in your task are the editor's leads: the paper wins. Look at page 1 of each paper before citing pages. Do not open another
  writer's files. Never retry a step an automatic filter stopped: note it in your report and go on. State exactly what each paper found and no more;
  a reassuring finding needs its limits beside it as much as a scary one. Amounts in papers are study conditions only; skip dosing tables; no dosing,
  administration or "how to" guidance anywhere.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add`
named paths, never `-A`; see the sync line below).

## This batch's papers

- Surprises only (the senior author's word of 10 December 2026): each myth is a common belief about drugs or the people who use them that the data
  turn upside down. Lead the short line, the plain paragraph and every myth-or-fact card with the surprise, in people's words, and keep every hedge:
  most papers here are surveys or registers (associations, never causes; say "linked with", never "lowers" or "protects"). The trials are
  `kendall_2001`, `siebers_2021` and the trials pooled in `leone_2010`. A surprise is never bigger than its paper.
- Page numbering per paper is in prep.json (`basis`, `cite_as`). Special cases:
  - `haden_2020` is a ResearchGate download: `p114` is ResearchGate's cover and `p119` its trailer (never cite them); the article is pp. 115-118.
  - `chang_2017`, `zhang_2025`, `leone_2010` (a 123-page Cochrane review), `humensky_2010` and `siebers_2021` are cited by PDF page ("PDF p. N").
  - Two papers share a year with an older record: this batch's `chang_2017` is the ADHD and car crashes paper (JAMA Psychiatry); `chang_2017b` (JAMA,
    emergency pain) is NOT in this batch.
- No retraction or correction is listed for any paper of this batch (prep.json, retraction: clear).
- Tables do not survive text extraction: for a figure taken from a table, look at the page picture (pdftoppm -r 150) before citing it.
- Prescribed medicines (ADHD medicines, GHB as a medicine, diamorphine in hospital): never advice to start, stop or change one; the safe line is "ask
  the doctor who prescribed it", never our own rule. Overdose: risk facts as the papers give them; never an amount that harms or kills, never an amount
  at all in a card, a short line or a how point (amounts in papers are study conditions only, and in case reports are left out); never first-aid steps.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the push is refused,
  `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only your own named files.
