# Writer 972, batch h01 (rest of the myth list, batch 1; 7 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-07.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h01/`. Page texts:
  `/home/claude/v65-scratch/h01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/h01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_w972.json` (a JSON list; `[]` if none); patches
  `data/claims/_incoming/patch_v65_w972.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every anchor field incl.
  `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number changes; never
  delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h01/w972_simple.json` (for a patched answer too: its full lines as they should now read, and two new
  myth-or-fact cards); report `data/verification/v65/h01/w972_report.md`; slim cards for papers without one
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

## Myth 1: "Does LSD give you flashbacks for life (HPPD)?"
- Paper: Litjens et al. 2014 (`litjens_2014`; Eur Neuropsychopharmacol, review of hallucinogen persisting perception disorder and the serotonergic system; the PDF is an accepted manuscript: PDF pages). The site has `cl_xc_flashbacks` (read it). PATCH it with what Litjens carries that it lacks (definitions, how common, which drugs, what is and is not known), second-hand figures marked as such (a narrative review). NEW only if the patch would make it a different answer. `myth_section`: `m-psychedelics`.
## Myth 2: "Were the 1970s PCP horror stories true?"
- Paper: Morgan & Kagan 1980 (`morgan_1980`; J Psychoactive Drugs, where the PCP stories in the press came from). The site has `cl_pcp_prolonged_psychosis`, `cl_pcp_psychosis_treatment`, `cl_pcp_wet_embalming` (read them; do not repeat). NEW `cl_pcp_horror_stories` (substance pcp, section 14 or 10): what the paper examined, what it found about the sources and spread of the stories, what kind of evidence it is (an essay or analysis: its view is stated as its authors', not as fact). `myth_section`: `m-stories`.
## Myth 3: "Was PCP everywhere during the 1970s panic?"
- Paper: Newmeyer 1980 (`newmeyer_1980`; J Psychoactive Drugs, how common PCP use was; page 1 may be a cover page: check). NEW `cl_pcp_how_common_1970s` (substance pcp, section 10), or one answer with Myth 2 if the two papers answer one question better together (then say so in your report). Figures with their source surveys and years; second-hand figures marked. `myth_section`: `m-stories`.
