# Writer 942, batch s05 (Start here, batch 5; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s05/`. Page texts:
  `/home/claude/v65-scratch/s05/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s05/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w942.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w942.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s05/w942_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s05/w942_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep found no cover page in this batch; still look at page 1 of each paper before citing pages.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

## Myth 1: "Is heroin only a drug of poor, inner-city communities?"
- Paper: Martins et al. 2017 (`martins_2017`; JAMA Psychiatry, NESARC 2001-2002 vs NESARC-III 2012-2013, lifetime heroin use and heroin use disorder by group). NEW `cl_opi_who_uses_heroin` (substance heroin): who reported heroin use in each survey and how the shares changed by group (race, income, region, age) as the paper gives them, with denominators. `myth_section`: `m-opioids`; pages: heroin. PDF page numbers (cite "PDF p. N").
## Myth 2: "Does forcing people into drug treatment work?"
- Paper: Werb et al. 2016 (`werb_2016`; Int J Drug Policy, systematic review of compulsory treatment). NEW `cl_gen_compulsory_treatment` (substance general): how many studies, of what kind, what they found for drug use and reoffending, and the quality the review gives them. `myth_section`: `m-policy`; pages: general.
## Myth 3: "Does prison help people get off drugs?"
- Paper: Merrall et al. 2010 (`merrall_2010`; Addiction, meta-analysis of drug-related deaths soon after release from prison). The site already has `cl_gen_release_deaths` (read it first): PATCH it with what Merrall adds; a new answer only if the paper carries something the existing one does not. The answer to the myth must state what the paper measured (deaths after release), never more. `myth_section`: `m-policy`; pages: general, heroin.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
