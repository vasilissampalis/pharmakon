Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-08.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h14/`. Page texts:
  `/home/claude/v65-scratch/h14/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h14/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h14/wN_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h14/wN_report.md`; slim cards for papers without one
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

- Page numbering per paper is in prep.json (`basis`, `cite_as`, `warning`). shahab_2017 uses PDF page numbers ("PDF p. N": the PDF holds more pages
  than the journal range). murray_2009 has a cover page taken off (look at page 1). hajek_2019's page files are numbered 1 to 9: look at page 1 and its
  running heads (NEJM 380(7), 629-637) and say in your report if the numbering is wrong (the editor renumbers); do not renumber files yourself.
- Retraction or correction: bonomo_2019 has a corrigendum (J Psychopharmacol 33(11), 1471; 10.1177/0269881119877724), its text in
  `/home/claude/v65-scratch/h14/text/bonomo_2019_corrigendum/p1.layout.txt`: read it with the paper; a figure it corrects is used only as corrected,
  with the anchor's `source_read` naming the corrigendum. No other correction listed for this batch.
- Section 7 (forms and ways of taking compared): cl_can_smoked_cancer, cl_can_smoked_lungs, cl_nic_vapes_stopping, cl_nic_vapes_exposure and
  cl_nic_smoke_or_nicotine are section 7 answers. Patch them like any other; they are published under the senior author's standing approval once checked
  (the editor records it). Never compare ways of taking for strength of effect; health effects compared are the point of these answers.
- Old leads, not sources: earlier patches to some of these answers were written against older versions and never fully checked
  (`data/claims/_incoming/patch_pdf1203_w854.json`, `patch_pdf1203_w860.json`, `data/verification/v65/h01/held_patch_v65_w971.json`, the round-2
  verdicts in `data/verification/pdf-2026-12-03/round2/out_reader870.json`, `out_reader875.json`). You may read them for what they found, but every
  anchor you write is read by you on the page now; never copy an old anchor unread.
- Danger and overdose: state risk facts as the papers give them (who, how often, compared with what); never an amount that harms or kills, never an amount at
  all except as a study condition where unavoidable, never how to take or combine anything. Animal and cell findings are labelled as such (in mice, in cells),
  never stated as human facts. Prescribed medicines: never advice to start, stop or change a medicine.
- Tables do not survive text extraction: for a figure taken from a table, look at the page picture (pdftoppm -r 150) before citing it.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the push is refused,
  `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only your own named files.
