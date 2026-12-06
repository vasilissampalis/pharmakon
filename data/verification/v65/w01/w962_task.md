# Writer 962, batch w01 (his WTF list, batch 1; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/w01/`. Page texts:
  `/home/claude/v65-scratch/w01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/w01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w962.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w962.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/w01/w962_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/w01/w962_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on. These are "WTF" papers (findings that overturn beliefs): state exactly
  what each found and no more; a surprising finding needs its limits beside it just as much as a scary one.

## Myth 1: "Do couples who smoke weed fight more?"
- Paper: Smith et al. 2014 (`smith_2014`; Psychol Addict Behav, newly married couples followed over nine years, marijuana use and intimate partner violence). NEW `cl_can_couples_violence` (substance cannabis): who, how long, what was found for husbands' and wives' use and the partner violence each did, and what such a study can and cannot show. The site has `cl_mdma_couples` (unrelated; do not lean on it). `myth_section`: `m-cannabis`.
## Myth 2: "Which drugs actually make people aggressive?"
- Paper: Hoaken & Stewart 2003 (`hoaken_2003`; Addict Behav, review "Drugs of abuse and the elicitation of human aggressive behavior"). The site has `cl_gen_violence_three_ways`, `cl_alc_violence` and `cl_meth_violence` (read them): NEW `cl_gen_drugs_aggression` (substance general): which drugs the review finds tied to aggression in experiments and which not, as the review states it (a narrative review: its figures are second-hand; mark them so). Do not repeat the existing answers. `myth_section`: `m-stories`.
## Myth 3: "Is weed or alcohol worse for the brain's structure?"
- Paper: Thayer et al. 2017 (`thayer_2017`; Addiction, cannabis and alcohol use and brain structure in adults and adolescents; PDF pages). The site has `cl_can_brain_size` (read it; one study, Weiland 2015) and `cl_alc_brain_volume`: PATCH `cl_can_brain_size` with what Thayer 2017 adds, and say plainly what the paper found for alcohol beside cannabis (the myth's comparison) only as far as the paper carries it; if the comparison needs its own answer, NEW `cl_can_vs_alc_brain`. `myth_section`: `m-cannabis`.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only: `git add` named paths, never `-A`).
