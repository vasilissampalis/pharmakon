# Writer 920, batch s02 (Start here, batch 2; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s02/`. Page texts:
  `/home/claude/v65-scratch/s02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w920.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w920.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s02/w920_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s02/w920_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Do heroin overdoses happen because the heroin was too strong?"
- Papers: Darke et al. 1997 (`darke_1997`; PDF numbering) and Darke et al. 1999 (`darke_1999`). Existing answer
  `cl_opi_overdose_too_much` (heroin.json; written in b01 from Darke 2003): PATCH it where these add (blood morphine levels in
  deaths vs in living people who use heroin, other drugs found, who died). Toxicology findings, not amounts to take.
  `myth_section`: `m-opioids`; pages: heroin.
## Myth 2: "Are experienced heroin users safe from overdose?"
- Paper: Darke et al. 1996 (`darke_1996b`; Sydney survey of non-fatal overdose; page 1 taken as a cover: check it). Existing
  near it: `cl_opi_overdose_too_much`, `cl_opi_deaths_heroin_alone`, `cl_opi_using_alone`. NEW `cl_opi_experienced_overdose`
  (substance heroin): how many had overdosed, after how many years of use, what went with it (other drugs, being alone, after a
  break). Self-reports stay self-reports; a risk fact, never a guide. `myth_section`: `m-opioids`; pages: heroin.
## Myth 3: "Is 'Molly' pure MDMA?"
- Papers: Saleemi et al. 2017 (`saleemi_2017`; US seizures sold as Molly) and Palamar et al. 2016 (`palamar_2016`; hair tests of
  US nightclub and festival attendees; an author manuscript, PDF numbering, 26 pages). Existing `cl_mdma_pill_content`
  (mdma.json): PATCH it where these add, or a NEW `cl_mdma_molly` (substance mdma) if "Molly" as a name gets a clear answer the
  existing one does not carry. Name the place, years and samples; a seizure is not what every person buys.
  `myth_section`: `m-stimulants`; pages: mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
