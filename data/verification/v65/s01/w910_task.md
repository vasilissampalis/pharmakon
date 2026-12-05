# Writer 910, batch s01 (Start here, batch 1; 5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s01/`. Page texts:
  `/home/claude/v65-scratch/s01/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s01/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  PDFs (for a page picture only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w910.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w910.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s01/w910_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s01/w910_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Does everyone who tries cocaine get hooked?"
- Paper: O'Brien & Anthony 2005 (`obrien_2005`). Crossref lists an erratum (10.1038/sj.npp.1300763): it corrects ONE sentence
  of the abstract, which wrongly said 21 to 25 year olds are at excess risk of becoming dependent soon after first use; the text
  and tables show they are LESS likely than 18 to 20 year olds. Use the text and tables, never that abstract sentence; say so in
  the report and in a `limits` line.
- Existing: `cl_coc_dependence_onset` (cocaine.json, on Chandra 2020), `cl_gen_most_users_not_addicted`. PATCH
  `cl_coc_dependence_onset` with O'Brien's estimates (share dependent within about 24 months of starting, who was studied, years)
  unless the myth needs its own answer; then NEW `cl_coc_everyone_hooked` (section 8) leaning on, not repeating, the existing ones.
  `myth_section`: `m-addiction`; pages: cocaine.
## Myth 2: "Is nicotine as addictive as heroin?"
- Paper: Benowitz 2010 (`benowitz_2010`, NEJM review): every figure second-hand, so the claim stays `draft` and says so. Read
  whether it compares nicotine with heroin at all; if it does not, the answer says what it does say and that this review does not
  rank them, and never invents the comparison. Existing: `cl_nic_smoke_or_nicotine` (different question). NEW
  `cl_nic_vs_heroin` (substance nicotine, section 8). `myth_section`: `m-addiction`; pages: nicotine, heroin (heroin only if
  the answer speaks of heroin).

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
