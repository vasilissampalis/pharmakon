# Writer 916, batch s02 (Start here, batch 2; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s02/`. Page texts:
  `/home/claude/v65-scratch/s02/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s02/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w916.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w916.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s02/w916_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s02/w916_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

## Myth 1: "Is Adderall basically meth?"
- Paper: Heal et al. 2013 (`heal_2013`; review of amphetamine vs methamphetamine pharmacology and abuse). Existing near it:
  `cl_amph_vs_mph`, `cl_amph_smart_drugs` (different questions). NEW `cl_amph_adderall_vs_meth` (substance amphetamine).
  Say what is the same, what differs (molecule, brain uptake, potency in studies, how each is used and sold), and which
  points are the review's own view or animal data. No amounts beyond study conditions; no routes compared for strength.
  `myth_section`: `m-stimulants`; pages: amphetamine, methamphetamine.
## Myth 2: "Is Ritalin just like cocaine?"
- Papers: Volkow et al. 1995 (`volkow_1995`, PDF numbering) and Volkow et al. 1998 (`volkow_1998`), PET studies. Kollins
  2001 is not yet saved: not used. NEW `cl_mph_vs_cocaine` (substance methylphenidate): same target, but how fast it enters and
  leaves the brain and how much of the target is taken, by route as the papers measured them (risk facts only, not a
  guide). Keep who was studied (often few, healthy or with prior use) in front.
  `myth_section`: `m-stimulants`; pages: methylphenidate, cocaine.
## Myth 3: "Is crack a different, worse drug that deserves harsher punishment than powder cocaine?"
- Paper: Palamar et al. 2015 (`palamar_2015`; US survey of powder vs crack use and its correlates). Existing answer
  `cl_coc_crack_powder` (cocaine.json): PATCH it where Palamar adds (who uses which, what differs between the groups, and
  what the authors say of sentencing; a finding vs the authors' argument). `myth_section`: `m-stimulants`; pages: cocaine.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
