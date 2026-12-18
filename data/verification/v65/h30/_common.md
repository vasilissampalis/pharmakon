Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h30/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h30/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h30/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h30/wN_simple.json`; report `data/verification/v65/h30/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18c/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep (animal study, model, survey, small sample, one site ...). They are leads written
  before reading the full text: the paper wins. Some answers must leave out amounts the paper reports, and some must state a harm plainly beside
  the surprise: notes.md flags each.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`, `heroin`,
  `caffeine`, `nicotine`, `psilocybin`, `lsd`, `cocaine`, `general`), section 12 unless the schema's section list fits better; `pages` = every drug
  page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`,
  `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- Review, history and model papers are authors' accounts and analyses: say what kind of paper it is, state figures as the paper gives them; a
  figure an author takes from another source is second-hand: say so. An animal or cell study is about that animal or those cells.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218c.json).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Corrections and errata: griffith_2024 has an erratum (JAMA Netw Open 2024;7(7):e2427937, doi 10.1001/jamanetworkopen.2024.27937) that PubMed
  lists and Crossref does not. Read it first with the PubMed tools; where it touches a figure you would use and you cannot read it, use only what
  the abstract as PubMed holds it says, and say so in your report. No other corrections or retractions were found for this round.
- Special care this round:
  - lu_2014 and lenoury_2015 bear on suicide; state each finding plainly, as the paper does, with no method; the question is never about suicide
    itself. molero_2015 (antidepressants and violence) is a link in one age group: never "causes".
  - thapar_2009, langley_2012 (smoking in pregnancy) and chu_2022 (breastfeeding on methadone or buprenorphine): facts only, as the papers
    give them; no instruction to anyone about what to do with a pregnancy, a baby or a medicine. Where the finding bears on a decision, say that
    it is one to make with a doctor or midwife. The notes name a contrary sibling study for myth 21 (Ekblad 2017) that is not in this round:
    say only what these papers carry, and their own limits.
  - Medicines (antidepressants, reboxetine, gabapentinoids, paroxetine): report what the papers found; never advice to start, stop or change a
    medicine. moncrieff_2023 is an umbrella review: state what it reviewed and its own limits; a reading of its finding that goes beyond the
    paper (for example that antidepressants do not work) is not in it.
  - ullah_2018 (mad honey), haber_2019 (poppy seed tea), fassa_2014 (nicotine poisoning in harvesters), vanbreemen_2025 (mushroom gummies):
    state the harms plainly; nothing on how to make, get or take anything; no amounts.
  - lowrie_2020 (sleepless driving, alcohol, coffee): no amounts of alcohol or coffee, and no blood alcohol figure, in any question, line or card.
  - Emergencies: the senior author's own text; point to it, write no emergency steps of your own.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions.
- An anchor may cite a paper's published abstract in PubMed where the PMC text is an older manuscript and the published version differs: page
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h30/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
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

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h30/text/<ref>/pmc.txt

- 10.1001/jamanetworkopen.2025.31345: `vanbreemen_2025`
- 10.1136/bmj.g3596: `lu_2014`
- 10.1001/jamanetworkopen.2019.10373: `neprash_2019`
- 10.1007/s00787-018-1229-6: `holland_2019`
- 10.1038/s41380-022-01661-0: `moncrieff_2023`
- 10.1111/add.16748: `patrick_2025`
- 10.1007/s00213-018-5115-1: `deluca_2019`
- 10.1186/1477-5751-12-16: `kane_2013`
- 10.1136/bmj.h4320: `lenoury_2015`
- 10.1073/pnas.2401331121: `guzikevits_2024`
- 10.1017/S0033291719002678: `wootton_2020`
- 10.1111/add.70370: `caulkins_2026`
- 10.1098/rspb.2024.1760: `brand_2024`
- 10.1038/ncomms13460: `hellstrom_2016`
- 10.1001/jamanetworkopen.2024.17977: `griffith_2024`
- 10.1136/bmj-2021-067606: `stone_2022`
- 10.1136/bmj.c4737: `eyding_2010`
- 10.1371/journal.pmed.1002369: `shanthanna_2017`
- 10.1001/jamanetworkopen.2026.38303: `vu_2026`
- 10.1186/s12889-020-09095-5: `lowrie_2020`
- 10.1002/ajim.22307: `fassa_2014`
- 10.1016/j.biopsych.2009.05.032: `thapar_2009`
- 10.1093/aje/kwr510: `langley_2012`
- 10.1097/NNR.0000000000000555: `chu_2022`
- 10.1007/s13679-024-00577-w: `kenkre_2024`
- 10.1111/add.70455: `macdonald_2026`
- 10.1371/journal.pmed.1001875: `molero_2015`
- 10.1371/journal.pone.0008993: `orbach_2010`
- 10.1111/add.16739: `smith_2025b`
- 10.1039/c8ra01924j: `ullah_2018`
- 10.1007/s40122-019-0113-5: `haber_2019`
