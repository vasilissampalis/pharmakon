# Writer 954, batch s06 (Start here, batch 6; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s06/`. Page texts:
  `/home/claude/v65-scratch/s06/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s06/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w954.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w954.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s06/w954_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s06/w954_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on.

## Myth 1: "Does cocaine sober you up when you're drunk?"
- Papers: Farré et al. 1993 (`farre_1993`; J Pharmacol Exp Ther; a SCAN: its text is OCR in text/farre_1993/p1364-p1373.txt, so read a page picture for every number you use) and McCance-Katz et al. 1993 (`mccance-katz_1993`; Psychopharmacology). The site has `cl_mix_cocaine_alcohol` (read it: cocaethylene and risks): NEW `cl_mix_cocaine_sober` (substance cocaine; pages cocaine, alcohol): what cocaine changed in how drunk people felt and how they performed, and what it did not change (blood alcohol, some impairments), plus the risk facts the papers give; never how to combine. `myth_section`: `m-stimulants`.
## Myth 2: "Does a drink help you speak a foreign language better?"
- Paper: Renner et al. 2018 (`renner_2018`; J Psychopharmacol, randomized lab study of a low alcohol dose and rated foreign-language fluency). NEW `cl_alc_foreign_language` (substance alcohol): what was rated, by whom, what changed and what did not (self-ratings), sample and limits. `myth_section`: `m-everyday`; pages: alcohol.
## Myth 3: "Does alcohol make people violent, or is that just an excuse?"
- Paper: Duke et al. 2011 (`duke_2011`; J Stud Alcohol Drugs, alcohol and aggression). The site has `cl_gen_violence_three_ways` (Goldstein's essay; read it): NEW `cl_alc_violence` (substance alcohol): what the study found, for whom, and what it shows about expectations or personal traits versus alcohol itself, without making alcohol harmless or the sole cause. `myth_section`: `m-everyday`; pages: alcohol.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
