# Writer 944, batch s05 (Start here, batch 5; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s05/`. Page texts:
  `/home/claude/v65-scratch/s05/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s05/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w944.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w944.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s05/w944_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s05/w944_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep found no cover page in this batch; still look at page 1 of each paper before citing pages.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

## Myth 1: "How often are "spiked" drinks really spiked?"
- Paper: Quigley et al. 2009 (`quigley_2009`; Emerg Med Australas, people presenting to an emergency department saying their drink was spiked, with toxicology). The site has `cl_ghb_drink_spiking` (read it): PATCH it with Quigley; a new answer only if the paper carries something the existing one does not. `myth_section`: `m-stories`; pages: ghb-gbl, alcohol.
## Myth 2: "Did medical cannabis laws lower opioid overdose deaths?" and "Did that finding hold up? (it reversed)" (one answer)
- Papers: Bachhuber et al. 2014 (`bachhuber_2014`; JAMA Intern Med, US states 1999-2010; PDF page numbers, cite "PDF p. N") and Shover et al. 2019 (`shover_2019`; PNAS, the same analysis extended to 2017). NEW `cl_can_medical_laws_overdoses` (substance cannabis): what each found, the time spans, that both are state-level associations (ecological), and what the authors say this can and cannot show. Both questions' wordings go in the lines. `myth_section`: `m-cannabis`; pages: cannabis, prescription-opioids.
## Patch: "Do 'bath salts' turn people into cannibals or zombies?"
- Paper: Prosser & Nelson 2012 (`prosser_2012`; J Med Toxicol, review of synthetic cathinones). PATCH `cl_cath_bath_salts_zombie` (published in s03, read it first): what Prosser adds on the effects reported and the case reports behind the stories; second-hand reports marked as such. Lines for the patched answer and two new cards. `myth_section`: `m-stories`; pages: synthetic-cathinones.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
