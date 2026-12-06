# Writer 918, batch s02 (Start here, batch 2; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s02/`. Page texts:
  `/home/claude/v65-scratch/s02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w918.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w918.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s02/w918_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s02/w918_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does the 'three-month rule' for MDMA come from a scientific study?"
- Paper: Verheyden et al. 2003 (`verheyden_2003`; survey of 430 regular users on acute, subacute and longer-term effects).
  Existing near it: `cl_mdma_tolerance_chronic`, `cl_mdma_midweek_low`, `cl_mdma_sert_recovery`. If the paper says nothing of a
  waiting period, the answer may only say that this study did not test one and what it did find about frequency and
  after-effects; never "no study supports it". NEW `cl_mdma_three_month_rule` (substance mdma) only if the paper carries a
  clear answer; otherwise patch where it adds and say so in the report. No timing advice: findings only.
  `myth_section`: `m-stimulants`; pages: mdma.
## Myth 2: "Does MDMA cause 'Suicide Tuesday' or lasting depression?"
- Papers: Huxster et al. 2006 (`huxster_2006`; mood in the days after use) and Roiser et al. 2004 (`roiser_2004`; depression
  scores, users vs non-users, and the serotonin transporter gene). Existing answer `cl_mdma_midweek_low` (mdma.json): PATCH it
  with what these add (the mid-week dip: size, who, how measured; lasting depression: what the cross-sectional comparison can
  and cannot show; any gene-by-use finding as an association). A NEW `cl_mdma_lasting_depression` only if the lasting part is
  not carried by the patch. Self-reports stay self-reports. `myth_section`: `m-stimulants`; pages: mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
