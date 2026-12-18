Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h31/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h31/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h31/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h31/wN_simple.json`; report `data/verification/v65/h31/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18d/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218d.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata: none found for this round (Crossref and PubMed).
- Special care this round:
  - myth 25 (tronnes_2022, a prescribed opioid in pregnancy and school results): facts only; no instruction about a pregnancy or a medicine.
    A doctor-or-midwife sentence, if needed, only in the statement's limits, never in a line or card.
  - myth 10 (myran_2025) names deaths by suicide: state the finding plainly, no method; the question is never about suicide itself.
  - myths 3 (yakubi_2022, opioid makers and children) and 27 (wiggins_2009, youth programmes): about children; facts only.
  - kelly_2025 is 30 interviews: a qualitative finding, never a rate. wang_2016 is rats; arce_2018 is bees and preference, not addiction;
    liebrenz_2020 is one prison; li_2024b is a short research letter; wiggins_2009 is not randomised. Say so where the finding is stated.
  - chicca_2018: what a plant's compound does in the lab or in mice is not a "high" in people; no how-to, no amounts.
  - lefevre_2010 (beer and mosquitoes), ostapchec_2025 and lynch_2017 (alcohol and insects): animal findings, said as such.
  - Medicines (antipsychotics, ADHD stimulants, opioids after surgery): report what the papers found; never advice to start, stop or change one.
  - Emergencies: the senior author's own text; point to it, write no emergency steps of your own.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions.
- The editor's full reads of h30 found most often (80 problems in 29 answers): a short answer that answered beside the question; an adjusted
  odds ratio worded as "more often"; a hedge the authors keep dropped ("suggest" made "conclude", "may contain" made "contains"); a harm the
  paper names left out; certainty raised by a large effect where the design cannot show which came first; the GRADE arithmetic left
  inconsistent (starting level, levels down, final certainty must agree); a claim of a paper's content that the paper contradicts.
- An anchor may cite a paper's published abstract in PubMed where the PMC text is an older manuscript and the published version differs: page
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h31/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
- Packets for the checkers now hold the cited paragraph with its neighbours, every table the locator names (whole), and the other paragraphs or
  table rows holding the anchor's numbers: name the table in the locator for a table figure, and put the locate words in the paragraph that carries
  the anchor's main content.
- The editor's full reads of the last batch found most often: a hedge kept in the statement but dropped from the plain paragraph or lines; a
  myth-or-fact card that judges all research from one study, or speaks of a wider group than the one measured; a count that a table contradicts;
  'how often' where the paper measured 'how many'; a possibility or the authors' reading turned into a finding. Check your own lines and cards for
  these before handing over.
- The editor's full reads of h27 found most often (67 problems in 30 answers): a figure with no comparison ("3.6 times" - than whom?); a finding
  claimed for something the paper did not test (catnip, where only silver vine was tested); a card whose true/false verdict the statement does not
  support; more than one quotation in an answer (at most one, under 15 words); the first finding of the abstract turned into the whole answer while
  the question asked something else; a time span wrong ("10 days" for a week). Short lines at most 30 words.
- The editor's full reads of h28 found most often (53 problems in 30 answers): amounts or counts in a question, line or card; a figure with no
  comparison; a statistical group read as what people said; a statement about all people from one group; duplicated or near-duplicate cards; a
  limit of the central finding missing (e.g. guesses with no time span against own use in the past month).

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h31/text/<ref>/pmc.txt

- 10.1016/j.ssmqr.2025.100568: `kelly_2025`
- 10.1001/jamanetworkopen.2025.1158: `kral_2025`
- 10.1136/bmjopen-2021-052636: `yakubi_2022`
- 10.1161/JAHA.116.003858: `wang_2016`
- 10.1001/jamanetworkopen.2023.28691: `chambers_2023`
- 10.1001/jamahealthforum.2024.4594: `friedman_2024`
- 10.1111/add.16002: `friedman_2022`
- 10.1186/s12954-020-00412-0: `liebrenz_2020`
- 10.1126/sciadv.aat2166: `chicca_2018`
- 10.1093/beheco/araf121: `ostapchec_2025`
- 10.1371/journal.pone.0180182: `lynch_2017`
- 10.1186/s40352-026-00419-y: `carroll_2026`
- 10.1503/cmaj.241191: `myran_2025`
- 10.1001/jamanetworkopen.2026.38843: `madden_2026`
- 10.1136/bmj.k2270: `martin_2018`
- 10.1186/s12914-018-0182-2: `walker_2018`
- 10.1001/jamanetworkopen.2023.22650: `mccabe_2023`
- 10.1001/jamasurg.2021.2227: `conner_2021`
- 10.2196/15402: `burtch_2021`
- 10.1016/j.lansea.2024.100427: `chakrabarti_2024`
- 10.1186/s12889-022-12989-1: `yoo_2022`
- 10.1093/aje/kwag007: `steedle_2026`
- 10.1001/jamanetworkopen.2019.19713: `ostling_2020`
- 10.1371/journal.pone.0009546: `lefevre_2010`
- 10.3390/nu11020286: `aguilarnavarro_2019`
- 10.1136/bmjopen-2014-006135: `marston_2014`
- 10.1001/jamasurg.2017.0831: `bicket_2017`
- 10.1371/journal.pone.0259560: `vanschalkwyk_2022`
- 10.1186/1471-2458-7-111: `copeland_2007`
- 10.1001/jamanetworkopen.2022.22425: `tronnes_2022`
- 10.1001/jamahealthforum.2023.5438: `li_2024b`
- 10.1136/bmj.b2534: `wiggins_2009`
- 10.1098/rspb.2018.0655: `arce_2018`
