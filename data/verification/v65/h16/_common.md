Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-10.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h16/`. Page texts:
  `/home/claude/v65-scratch/h16/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h16/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h16/wN_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h16/wN_report.md`; slim cards for papers without one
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
named paths, never `-A`; see the sync line below).

- Page numbering per paper is in prep.json (`basis`, `cite_as`, `warning`). pope_2000 uses PDF page numbers ("PDF p. N": its record gives no page
  range). tolstrup_2014's last page file reads as a notice (a back page): look at page 1 and the last page before citing.
- No retraction or correction is listed for any paper of this batch (prep.json, retraction: clear).
- A drug with no page of its own (anabolic steroids): the answer goes in `data/claims/general.json`'s lane (new claims file entry as usual), with
  pages `["general"]`; it stands on the myths page and the general page.
- Mixing questions (alcohol with an antibiotic): risk facts only, as the papers give them; never advice to take, stop or time a medicine or a drink,
  and always "ask the doctor or pharmacist who prescribed it" as the safe line, never our own rule.
- Danger and overdose: state risk facts as the papers give them (who, how often, compared with what); never an amount that harms or kills, never an amount at
  all except as a study condition where unavoidable, never how to take or combine anything. Animal and cell findings are labelled as such (in mice, in cells),
  never stated as human facts. Prescribed medicines: never advice to start, stop or change a medicine.
- Tables do not survive text extraction: for a figure taken from a table, look at the page picture (pdftoppm -r 150) before citing it.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the push is refused,
  `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only your own named files.
