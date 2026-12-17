Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h28/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h28/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h28/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h28/wN_simple.json`; report `data/verification/v65/h28/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata (the finder's notes; look each up first in PubMed's own record with the PubMed tools):
  - hackshaw_2018: two BMJ corrections. One only relabels a forest-plot axis; the other the finder could not read. Read PubMed's record; where
    the second could touch a figure you would use, use only what the published abstract as PubMed holds it says, and say so in your report.
  - li_2022: use the CORRECTED abstract's sentence (tramadol and codeine did not differ on any outcome).
  - hadland_2019: two table columns were swapped in print (the authors: conclusions unchanged). Use the corrected table only, and the text.
  - csengeri_2021: the correction only fixes a co-author's name.
- Special care this round:
  - lucas_2014 (coffee and mental health) bears on suicide: state the finding as the paper does, plainly, no method, no "protects" (it is a
    cohort link). The answer's question must not be about suicide itself.
  - berling_2025 (sniffing gas or aerosols): state the deaths plainly. What to do in an emergency is the senior author's own text: point to it,
    write no emergency steps of your own.
  - khalili_2021 (opium and the heart): the paper compares ways of taking opium: use none of that part.
  - imasogie_2021 and other papers report amounts (cigarettes, drinks, cups, anaesthetic, morphine): amounts appear in no line and no card;
    in a statement only as the study's conditions, never as guidance.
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

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h28/text/<ref>/pmc.txt

- 10.1136/bmj.j5855: `hackshaw_2018`
- 10.1136/thoraxjnl-2021-217080: `clift_2022`
- 10.1177/02698811231215592: `harvey_2024`
- 10.1093/alcalc/agv096: `maynard_2016`
- 10.1017/S2045796020000037: `schepis_2020`
- 10.1001/jamanetworkopen.2019.14078: `faherty_2019`
- 10.1371/journal.pone.0248062: `imasogie_2021`
- 10.1002/ana.23884: `nielsen_2013`
- 10.1001/jamanetworkopen.2018.6007: `hadland_2019`
- 10.1016/j.appet.2013.07.011: `ersche_2013`
- 10.1016/j.resplu.2026.101366: `brandt_2026`
- 10.3390/ph17121585: `ribouletzemouli_2024`
- 10.1001/jamanetworkopen.2022.43848: `gedin_2022`
- 10.3109/15622975.2013.795243: `lucas_2014`
- 10.1056/NEJMoa2214470: `young_2023`
- 10.1371/journal.pgph.0000533: `clark_2022`
- 10.1136/bmj.b5569: `parsons_2010`
- 10.26828/cannabis/2022.02.004: `mian_2022`
- 10.1001/jamanetworkopen.2022.44922: `gunadi_2022`
- 10.1093/eurheartj/ehaa953: `csengeri_2021`
- 10.1016/j.concog.2017.06.020: `benedek_2017`
- 10.1186/1471-2458-10-169: `rioufranca_2010`
- 10.1136/bmjment-2025-302159: `ermis_2026`
- 10.1186/s13075-022-02764-3: `li_2022`
- 10.1186/s42358-024-00417-4: `bahardoust_2024`
- 10.1016/j.drugalcdep.2015.02.027: `forray_2015`
- 10.1111/add.70082: `berling_2025`
- 10.1136/bmjopen-2017-018137: `shafer_2017`
- 10.1186/s12872-020-01788-4: `khalili_2021`
- 10.1038/s41598-023-29763-x: `jones_2023`
- 10.1038/s41598-018-35752-2: `eamudomkarn_2018`
- 10.1136/injuryprev-2018-043104: `tiesman_2019`
