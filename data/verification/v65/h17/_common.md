Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-10.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h17/`. Page texts:
  `/home/claude/v65-scratch/h17/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h17/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h17/wN_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h17/wN_report.md`; slim cards for papers without one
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

- Page numbering per paper is in prep.json (`basis`, `cite_as`, `warning`). Special cases:
  - `noller_2018` is an in-press PDF behind an unnumbered download cover (`pcover1`); the article's own pages are numbered 1 to 10 and are cited so
    ("p. 1" to "p. 10"; `data/access/pdf-page-basis.json`), not the issue's pp. 37-46.
  - `kowal_2015` is the Online First PDF, which prints no page numbers: its 12 pages are cited by the issue's pp. 1123-1134 as prep.json numbers them.
  - `aubin_2012` is the BMJ's two-page print summary of the full meta-analysis (same DOI): cite "PDF p. 1" and "PDF p. 2"; say in the card that it is the
    print summary.
  - `grumann_2020` and `witkiewitz_2019` are accepted manuscripts (PDF page numbers); `love_2023` has a cover page (`pcover1`) before p. 173.
- No retraction or correction is listed for any paper of this batch (prep.json, retraction: clear).
- Tables do not survive text extraction: for a figure taken from a table, look at the page picture (pdftoppm -r 150) before citing it.
- Mixing questions: risk facts only, as the papers give them; never advice to take, stop, time or change a medicine or a drug, and the safe line is always
  "ask the doctor or pharmacist who prescribed it", never our own rule.
- Danger and overdose: risk facts as the papers give them (who, how often, compared with what); never an amount that harms or kills, never an amount at
  all except as a study condition where unavoidable, never how to take or combine anything, never first-aid steps or signs to act on (the site's
  emergency text is the senior author's own). Animal, cell and lab findings are labelled as such (in rats, in cells, in lab tests of products), never
  stated as human facts. Prescribed medicines: never advice to start, stop or change one.
- A drug with no page of its own (ibogaine): the answer goes in `data/claims/general.json`'s lane (substance `general`, new claims file entry as usual),
  with pages `["general"]` plus any drug page whose readers it serves; it stands on the myths page and those pages.
- Section 7 (forms or routes compared): an answer whose point is a comparison of forms or products of one drug takes `section: 7`; it is allowed (his
  standing approval; the editor records its version at publishing, as `cl_nic_popcorn_lung` in h16). Never routes compared for strength.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the push is refused,
  `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only your own named files.
