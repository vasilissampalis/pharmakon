# Writer 935, batch s04 (Start here, batch 4; 6 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-06.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/s04/`. Page texts:
  `/home/claude/v65-scratch/s04/text/<ref>/p<N>.txt` and `p<N>.layout.txt`. N follows each paper's `basis` in
  `data/verification/v65/s04/prep.json`: `printed` = printed page (cite "p. N"); `pdf` = PDF page (cite "PDF p. N").
  Check prep.json's note per paper (a cover page taken as page 1, or PDF numbering). PDFs (for a page picture only):
  `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
- Your files: new claims `data/claims/_incoming/v65_w935.json` (a JSON list; `[]` if you write none); patches to existing
  answers `data/claims/_incoming/patch_v65_w935.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a
  number changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/s04/w935_simple.json` (for a patched answer too: its full lines as they should now read, and two
  new myth-or-fact cards); report `data/verification/v65/s04/w935_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth below).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth's question may still get its own new answer
  when the papers carry something the existing answers do not; then the new answer may lean on, but must not repeat, them.
- Anchor check for patches: run v65_anchorcheck.py on the patch file too.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.

- Page numbering: prep guesses "one page more than the record's range = a cover page". It was wrong twice in s02 (no cover:
  PDF p.1 was the first printed page). For every paper whose prep note says so, look at page 1's text first; if it is the
  article's first page, rename the scratch texts to printed pages as writers 919 and 920 did, and say so in your report.
- Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.

- Scanned paper: `ascher_1993` has no text layer; its page texts (p103, p104) are OCR. Every `locate` must still match the OCR
  text; check each number against the page picture (PDF pages 1 and 2) and say in your report that you did.
## Myth 1: "Do people get high by licking toads?"
- Papers: Lyttle et al. 1996 (`lyttle_1996`; J Psychoactive Drugs, "Bufo lore") and Lyttle 1993 (`lyttle_1993`; Int J
  Addictions, the toad-licking stories in the press). NEW `cl_5meo_toad_licking` (substance 5-meo-dmt): how many real cases
  the papers found vs press stories, what the toads' venom holds, and the poisoning risk where the papers report it (findings,
  never how). `myth_section`: `m-stories`; pages: 5-meo-dmt. lyttle_1996: prep took page 1 as a cover page; check it.
## Myth 2: "Did poppers cause AIDS?"
- Paper: Ascher et al. 1993 (`ascher_1993`; Nature commentary with data from the San Francisco Men's Health Study). NEW
  `cl_pop_aids` (substance alkyl-nitrites-and-inhalants): who was studied, AIDS in men with vs without HIV by nitrite use;
  real nitrite harms stated where the paper states them. `myth_section`: `m-stories`; pages: alkyl-nitrites-and-inhalants.
## Patch: "Does drug checking encourage people to take drugs?"
- Papers: Murphy et al. 2021 (`murphy_2021`; Drug and Alcohol Review brief report, festival survey) and Palamar et al. 2020
  (`palamar_2020`; J Substance Use, an experiment with a headline about adulteration). PATCH `cl_dc_encourage_use` (published in
  s03): stated intentions are intentions, not use; who was asked and the denominators. Lines for the patched answer and two new
  cards. palamar_2020: prep took page 1 as a cover page; check it. `myth_section`: `m-policy`; pages: drug-checking, mdma.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean, commit and push your files only).
