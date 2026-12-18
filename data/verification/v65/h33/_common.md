Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h33/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h33/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h33/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h33/wN_simple.json`; report `data/verification/v65/h33/wN_report.md`; slim cards for papers without one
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
  "causes"); a small trial is a small trial; a model is a model (its assumptions named); a review reports others' figures (second-hand: say so).
- Every paper is PMC HTML (see the Project line): no page numbers, section-and-paragraph locators.
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18f/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep. They are leads written before reading the full text: the paper wins. Many papers report
  amounts (THC and CBD, nicotine, caffeine, opioid amounts, drink-drive limits, metals, ethanol in food): none goes into a question, line or card.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`,
  `nicotine`, `psilocybin`, `ketamine`, `benzodiazepines`, `caffeine`, `kratom`, `alkyl-nitrites-and-inhalants`, `general`), section 12 unless the
  schema's section list fits better; `pages` = every drug page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of
  `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`, `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- No retraction or correction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218f.json; the finder checked PubMed).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- A patch to a published answer (writer 1505, kajeepeta_2021 to cl_gen_incarceration_overdose_deaths): a patch file
  `data/claims/_incoming/patch_v65_w1505.json` for `scripts/claim_patch.py` (dry-run it; do not apply it: the editor applies it before its checks).
- Special care this round:
  - Suicide (thomas_2015, varenicline; kajeepeta_2021): state the findings plainly; no method, no amount; never advice to start or stop a medicine.
  - Deaths and poisoning (yip_2020 hand sanitiser, aghababaeian_2020 methanol, wyper_2023, kajeepeta_2021): facts as the papers give them;
    what to do in an emergency is the senior author's own text.
  - Children (gorgus_2016): facts only; no amounts in any line or card; no advice about a child.
  - Medicines (zolpidem and Z-drugs, varenicline, naltrexone and disulfiram, naloxone, opioids after surgery): report what the papers found; never
    advice to start, stop or change one. A doctor sentence, if needed, only in the statement's limits.
  - greene_2015, shao_2026 and aghababaeian_2020 are reviews or reports resting on others' figures; glantz_2018 re-analyses a company's data;
    englund_2023 is one lab trial; dabbs_2017, haghpanahan_2019, wyper_2023, scollo_2015 and the menthol studies are observational: say so.
  - glantz_2018 and the tobacco-industry papers: name who made the data; no brand praised or blamed beyond what the paper says.
  - wilkinson_2022 (rivers) is about rivers and their wildlife risk thresholds, said as such.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions. No how-to of any kind.
- The editor's full reads of h32 found most often (86 problems in 27 answers): harms the paper names left out; a short answer that answered beside
  the question; "linked with illness" for studies that measured only signs in the body; a reference group named loosely ("Swedish-born" for
  Swedish-born with Swedish-born parents); a share of everyone given as a share of a subgroup; a non-significant difference stated as "did not
  change"; one study's figure given as a general fact; a company or affiliation the paper does not name.
- The editor's full reads of h31 found most often (68 problems in 28 answers): a "replicated" status for studies that share an author; a figure
  reported as significant that misses the paper's own bar; a before-and-after comparison read as a gap between places; a harm the paper names
  left out; "no difference" where limits named by the paper could hide one; a model estimate stated as an observed share.
- Earlier rounds: a hedge dropped from the plain paragraph or lines; a card judging all research from one study or speaking of a wider group;
  'how often' for 'how many'; a figure with no comparison; the GRADE arithmetic inconsistent (starting level, levels down, final certainty must
  agree); more than one quotation (at most one, under 15 words); short lines at most 30 words.
- An anchor may cite a paper's published abstract in PubMed where the PMC text is an older manuscript and the published version differs: page
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h33/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
- Packets for the checkers hold the cited paragraph with its neighbours, every table the locator names (whole), and the other paragraphs or
  table rows holding the anchor's numbers: name the table in the locator for a table figure, and put the locate words in the paragraph that carries
  the anchor's main content. Every fact in an anchor's extracted text must stand in the paragraph or table its locator names.

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h33/text/<ref>/pmc.txt

- 10.1038/s41386-022-01478-z: `englund_2023`
- 10.1007/s40429-015-0074-7: `greene_2015`
- 10.1136/tobaccocontrol-2018-054413: `glantz_2018`
- 10.1016/S0140-6736(18)32850-2: `haghpanahan_2019`
- 10.1136/bmj.e8343: `huedomedina_2012`
- 10.1038/s41598-017-08678-4: `mills_2017`
- 10.1056/NEJMsa1502403: `donny_2015`
- 10.1136/tobaccocontrol-2014-052072: `scollo_2015`
- 10.1136/tobaccocontrol-2020-056259: `chunghall_2022`
- 10.1136/tc-2022-057697: `chunghall_2024`
- 10.1371/journal.pone.0190823: `marot_2018`
- 10.1186/s13011-017-0121-6: `dabbs_2017`
- 10.1038/s41380-024-02830-z: `calder_2025`
- 10.1038/s41398-026-04285-y: `johansen_2026`
- 10.1016/S0140-6736(23)00497-X: `wyper_2023`
- 10.1016/j.alcohol.2020.07.006: `aghababaeian_2020`
- 10.15585/mmwr.mm6932e1: `yip_2020`
- 10.1001/jamanetworkopen.2026.23617: `eldridge_2026`
- 10.1001/jamahealthforum.2024.1920: `marley_2024`
- 10.1136/bmj.h1109: `thomas_2015`
- 10.1186/s13037-018-0163-3: `salottolo_2018`
- 10.5435/JAAOSGlobal-D-25-00250: `volaski_2026`
- 10.15288/jsad.2020.81.249: `hobin_2020`
- 10.1111/acps.13802: `bach_2025`
- 10.3390/ijerph18168884: `qeadan_2021`
- 10.1038/s41398-026-03875-0: `shao_2026`
- 10.3390/ijerph17155512: `prozialeck_2020`
- 10.1073/pnas.2113947119: `wilkinson_2022`
- 10.1093/jat/bkw046: `gorgus_2016`
- 10.1111/dar.70230: `mills_2026`
- 10.1016/S2468-2667(20)30283-8: `kajeepeta_2021`
