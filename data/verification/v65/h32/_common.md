Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h32/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h32/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h32/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h32/wN_simple.json`; report `data/verification/v65/h32/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18e/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218e.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata (read each with the PubMed tools before writing; where one touches a figure you would use and you cannot read it,
  use only what the published abstract as PubMed holds it says, and say so in your report): bauer_2015 (PLoS One 10(9):e0137935),
  tucker_2018 (JAMA Netw Open 1(7):e185765), carvalho_2016 (Pain 158(2):365), slaughter_2011 (Tob Control 20(6):418).
- Special care this round:
  - dalaker_2024 (suspected drink spiking): state plainly what was and was not found; never make light of spiking or of the people affected,
    and never suggest that their symptoms were imagined. What to do in an emergency is the senior author's own text.
  - Medicines (paracetamol, painkillers before a marathon, sleeping pills in older people, anticholinergic medicines): report what the papers
    found; never advice to start, stop or change one. A doctor sentence, if needed, only in the statement's limits.
  - choi_2026 and schoneich_2023 (drug testing in pregnancy and newborns): facts only; no instruction about a pregnancy or a baby.
  - hansen_2010 (vodka and feet) is a three-person self-experiment; hayashi_2026, zwick_2025, kypri_2011 and rossow_2012 rest partly on models
    or observational data; richardson_2021 has mixed results; carvalho_2016 is one small trial: say so wherever the finding is stated.
  - Animal and plant findings (vultures, wildlife, pets) are about those animals, said as such.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions. No how-to of any kind.
- The editor's full reads of h31 found most often (68 problems in 28 answers): a "replicated" status for studies that share an author; a figure
  reported as significant that misses the paper's own bar; a before-and-after comparison read as a gap between places; a harm the paper names
  left out; "no difference" where limits named by the paper could hide one; a model estimate stated as an observed share.
- The editor's full reads of h30 found most often (80 problems in 29 answers): a short answer that answered beside the question; an adjusted
  odds ratio worded as "more often"; a hedge the authors keep dropped ("suggest" made "conclude", "may contain" made "contains"); a harm the
  paper names left out; certainty raised by a large effect where the design cannot show which came first; the GRADE arithmetic left
  inconsistent (starting level, levels down, final certainty must agree); a claim of a paper's content that the paper contradicts.
- An anchor may cite a paper's published abstract in PubMed where the PMC text is an older manuscript and the published version differs: page
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h32/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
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

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h32/text/<ref>/pmc.txt

- 10.1371/journal.pone.0306191: `dalaker_2024`
- 10.1001/jamanetworkopen.2018.3337: `tucker_2018`
- 10.1136/jech-2013-203287: `hughes_2014`
- 10.1136/bmjopen-2012-002090: `kuster_2013`
- 10.1136/bmj.h1225: `machado_2015`
- 10.1097/j.pain.0000000000000700: `carvalho_2016`
- 10.1002/jcsm.12861: `simon_2022`
- 10.1371/journal.pone.0059645: `connolly_2013`
- 10.1016/j.nicl.2019.101652: `hirsiger_2019`
- 10.1371/journal.pone.0000686: `green_2007`
- 10.1371/journal.pone.0049118: `prakash_2012`
- 10.1289/ehp2175: `olmedo_2018`
- 10.1371/journal.pmed.1005033: `hayashi_2026`
- 10.1001/jamanetworkopen.2025.17095: `zwick_2025`
- 10.1093/haschl/qxag079: `choi_2026`
- 10.1001/jamanetworkopen.2023.2058: `schoneich_2023`
- 10.1001/jamanetworkopen.2019.6928: `lagisetty_2019`
- 10.1371/journal.pone.0120016: `bauer_2015`
- 10.1371/journal.pone.0140640: `gabriel_2015`
- 10.1111/j.1360-0443.2010.03125.x: `kypri_2011`
- 10.1111/j.1360-0443.2011.03643.x: `rossow_2012`
- 10.1038/s41591-026-04287-9: `girn_2026`
- 10.1093/ijnp/pyac074: `gattuso_2023`
- 10.1016/j.dcn.2025.101653: `gonzalez_2026`
- 10.1038/s41398-026-03907-9: `petit_2026`
- 10.1136/tc.2010.040170: `slaughter_2011`
- 10.1186/s12877-017-0432-5: `martin_2017`
- 10.1097/ADM.0000000000000524: `lundgren_2019`
- 10.1001/jamainternmed.2019.0677: `coupland_2019`
- 10.1136/bmj.c6812: `hansen_2010`
- 10.1371/journal.pone.0220407: `mcdaniel_2019`
- 10.1016/S2468-2667(21)00023-2: `richardson_2021`
- 10.1186/s13011-022-00512-z: `siddiqui_2023`
- 10.1038/s41598-023-40119-3: `rivadeneyra_2023`
- 10.18332/tpc/217790: `cerquetella_2026`
