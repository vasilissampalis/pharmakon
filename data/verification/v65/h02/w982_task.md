# Writer 982, batch h02 (rest of the myth list, batch 2; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h02/`. Page texts:
  `/home/claude/v65-scratch/h02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files : new claims `data/claims/_incoming/v65_w982.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w982.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h02/w982_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h02/w982_report.md`; slim cards for papers without one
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

## Myth 1: "Does ketamine really wreck your bladder?"
- Paper: Chu et al. 2008 (`chu_2008`; BJU Int, case series of people who used ketamine with lower urinary tract damage in Hong Kong). The site has `cl_ket_bladder` (read it). PATCH it with what Chu carries that it lacks (who was seen, what was found on tests and scopes, what happened when people stopped, as a case series without a comparison group: say so). `myth_section`: `m-everyday`.
## Myth 2: "What does GHB do, and when does it get dangerous?"
- Paper: Busardò & Jones 2015 (`busardo_2015`; Curr Neuropharmacol, review of GHB pharmacology and toxicology; 24 PDF pages). The site has `cl_mix_ghb_alcohol`, `cl_ghb_driving`, `cl_ghb_thinking_after`, `cl_ghb_drink_spiking` (read them; do not repeat). NEW `cl_ghb_what_it_does` (substance ghb-gbl, section 6): how it acts in the body, the effects people feel, what makes it dangerous (the steep curve, mixing with alcohol and other depressants as risk facts, dependence and withdrawal if the review covers them), second-hand figures marked. NOTHING on amounts: no doses, blood levels, or an amount that kills, even as numbers the review gives. `myth_section`: `m-everyday`.
