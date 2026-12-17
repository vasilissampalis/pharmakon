Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h29/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h29/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h29/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h29/wN_simple.json`; report `data/verification/v65/h29/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18b/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218b.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata: kimmel_2022 has an erratum (Health Aff 2022;41(4):610, doi 10.1377/hlthaff.2022.00274) that PubMed lists and Crossref
  does not. Look it up first with the PubMed tools; where it could touch a figure you would use and you cannot read it, use only what the abstract
  as PubMed holds it says, and say so in your report. No other corrections or retractions were found for this round.
- Special care this round:
  - The study key of the psilocybin-and-arrests paper (Jones, 2023, doi in notes.md) is `jones_2023b` (h28 already has a jones_2023): its card is
    `sc_jones_2023b`, its anchors' `ref` `jones_2023b`; its text is /home/claude/v65-scratch/h29/text/jones_2023b/pmc.txt.
  - simonsson_2024: the rise in manic symptoms among young people with a high genetic risk of bipolar disorder is a real harm: state it as plainly
    as the surprise, in the short answer's "but" at least.
  - weiner_2020 (deaths in the year after a revived overdose) and the naloxone papers: what to do in an emergency is the senior author's own text:
    point to it, write no emergency steps of your own.
  - Amounts appear in no line and no card (no doses, no "microdoses" in numbers, no counts of pills or days' supply); in a statement only as the
    study's conditions, never as guidance. The questions too: no amount in a question.
- An anchor may cite a paper's published abstract in PubMed where the PMC text is an older manuscript and the published version differs: page
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h29/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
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

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h29/text/<ref>/pmc.txt

- 10.1038/s44220-023-00140-x: `lii_2023`
- 10.1016/j.drugalcdep.2011.12.001: `tookes_2012`
- 10.3389/fpsyg.2019.00538: `mischkowski_2019`
- 10.1001/jamanetworkopen.2019.4303: `suda_2019`
- 10.1056/NEJMsa1610524: `barnett_2017`
- 10.1001/jamanetworkopen.2022.32314: `han_2022`
- 10.7326/M17-1907: `wiese_2018`
- 10.1007/s40618-018-0964-3: `coluzzi_2018`
- 10.1210/clinem/dgz022: `devries_2020`
- 10.1001/jamapsychiatry.2025.0044: `mueller_2025`
- 10.1016/j.annemergmed.2019.04.020: `weiner_2020`
- 10.1377/hlthaff.2021.01242: `kimmel_2022`
- 10.1016/j.drugalcdep.2010.07.023: `debeck_2011`
- 10.1007/s11606-021-06969-1: `vakkalanka_2022`
- 10.1001/jamahealthforum.2023.1235: `harris_2023`
- 10.3389/fpsyt.2023.1169692: `jones_2023b`
- 10.1136/bmjopen-2026-119042: `ciccone_2026`
- 10.1001/jamapsychiatry.2024.0047: `simonsson_2024`
- 10.1192/bjo.2025.10847: `marinis_2025`
- 10.3390/ijerph16245147: `kettner_2019`
- 10.1136/bmjresp-2023-001917: `charoenpong_2023`
- 10.1186/1471-2458-14-297: `doesimkins_2014`
- 10.1136/bmjopen-2019-035148: `scheim_2020`
- 10.1001/archpsyc.65.12.1429: `blanco_2008`
