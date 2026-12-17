Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-17.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h27/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h27/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h27/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h27/wN_simple.json`; report `data/verification/v65/h27/wN_report.md`; slim cards for papers without one
  (`data/study-cards/_incoming/<substance>/sc_<ref>.json`).
- Each lines entry also carries `"topic": "Myths and facts"` and `"myth_section"` (given per myth in your task).
- To read an existing answer: `python3 -I -c "import json,glob;[print(json.dumps(c,indent=1,ensure_ascii=False)) for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id']=='ID']"`.
  Never a new answer for what an existing one already says: patch it. A myth may still get its own new answer when the papers
  carry something the existing answers do not; it may lean on, but must not repeat, them.
- Write each question in people's words (the myth as people say it), and lead the short line with what they want to know.
- A paper that adds nothing the myth's answer needs: no anchor; one line of reason in your report.
- The paper descriptions in your task are the editor's leads, written before reading: the paper wins. Look at page 1 of each paper before
  citing pages. Do not open another writer's files. Never retry a step an automatic filter stopped: note it in your report and go on.
  State exactly what each paper found and no more; a reassuring finding needs its limits beside it as much as a scary one. Amounts in papers
  are study conditions only; skip dosing tables; no dosing, administration or "how to" guidance anywhere.

Hand over as the role sheet says (anchor check clean, schema valid, patch dry-run clean if any, commit and push your files only: `git add`
named paths, never `-A`; see the sync line below).

## This batch's papers

- Surprises only (the senior author's word of 10 December 2026): each myth is a common belief about drugs or the people who use them that the
  data turn upside down. Lead the short line, the plain paragraph and every myth-or-fact card with the surprise, in people's words, and keep every
  hedge. A surprise is never bigger than its paper: a survey or a cohort shows a link, never a cause ("linked with", never "protects" or
  "causes"); a small trial is a small trial; a model is a model (its assumptions named); an archaeological find is one site.
- Every paper is PMC HTML (see the Project line): no page numbers, section-and-paragraph locators.
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-17b/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1217b.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata (the finder's notes): das_2019 has a correction (figure data points, a significance bar, units, one supplement sentence,
  an author line; the main finding stands): cite nothing the correction changed. PubMed links two 2012 Science errata notices to shohat-ophir_2012
  (Crossref records none): look them up first (PubMed tools); if either touches the finding you would use, drop that paper and say so in your report.
- Packets for the checkers now hold the cited paragraph with its neighbours, every table the locator names (whole), and the other paragraphs or
  table rows holding the anchor's numbers: name the table in the locator for a table figure, and put the locate words in the paragraph that carries
  the anchor's main content.
- The editor's full reads of the last batch found most often: a hedge kept in the statement but dropped from the plain paragraph or lines; a
  myth-or-fact card that judges all research from one study, or speaks of a wider group than the one measured; a count that a table contradicts;
  'how often' where the paper measured 'how many'; a possibility or the authors' reading turned into a finding. Check your own lines and cards for
  these before handing over.
