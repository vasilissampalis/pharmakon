# Writer 953, batch s06 (Start here, batch 6; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s06/`. Page texts:
  `/home/claude/v65-scratch/s06/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s06/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w953.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w953.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s06/w953_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s06/w953_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- Look at page 1 of each paper before citing pages. Do not open another writer's files. Never retry a step an automatic
  filter stopped: note it in your report and go on.

## Myth 1: "What is withdrawal from caffeine like?"
- Paper: Juliano & Griffiths 2004 (`juliano_2004`; Psychopharmacology, a critical review of caffeine withdrawal). The site has `cl_caf_withdrawal_headache` and `cl_caf_withdrawal_reversal` (read both): NEW `cl_caf_withdrawal_what_like` (substance caffeine): which symptoms the review finds, how often, when they start, peak and end, and that even small daily amounts were followed by withdrawal in some studies (as study conditions, not advice). Skip dosing tables; amounts only as study conditions. `myth_section`: `m-everyday`; pages: caffeine.
## Patch: "Does coffee dehydrate you?"
- Papers: Maughan & Griffin 2003 (`maughan_2003`; J Hum Nutr Diet, review) and Armstrong 2005 (`armstrong_2005`; Int J Sport Nutr Exerc Metab, review). PATCH `cl_caf_hydration` (Killer 2014; read it first): what the two reviews add (second-hand where they report other studies). Lines and two new cards. `myth_section`: `m-everyday`; pages: caffeine.
## Myth 2: "Does caffeine sober you up?"
- Paper: Marczinski & Fillmore 2006 (`marczinski_2006`; Exp Clin Psychopharmacol, laboratory study of alcohol with caffeine). The site has `cl_alc_caffeinated_drinks_hangover` (read it): NEW `cl_alc_caffeine_sober` (substance alcohol): what caffeine changed and did not change in impairment from alcohol, and how people felt; study conditions only. `myth_section`: `m-everyday`; pages: alcohol, caffeine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
