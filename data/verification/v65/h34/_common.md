Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h34/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h34/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h34/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h34/wN_simple.json`; report `data/verification/v65/h34/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18g/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep. They are leads written before reading the full text: the paper wins. Many papers report
  amounts (psilocybin, semaglutide, methylphenidate, sodium oxybate, ketamine and morphine, buprenorphine, MDMA pill strength): none goes into a question, line or card.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`,
  `nicotine`, `psilocybin`, `ketamine`, `benzodiazepines`, `caffeine`, `kratom`, `alkyl-nitrites-and-inhalants`, `general`), section 12 unless the
  schema's section list fits better; `pages` = every drug page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of
  `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`, `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- No retraction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218g.json; the finder checked PubMed). One
  erratum: agarwal_2019 (wrong column headings in two tables only; read it with the PubMed tools before citing those tables).
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- A patch to a published answer (writer 1556, guiraud_2022 to cl_ghb_alcohol_medicine): a patch file
  `data/claims/_incoming/patch_v65_w1556.json` for `scripts/claim_patch.py` (dry-run it; do not apply it: the editor applies it before its checks).
- Special care this round:
  - Medicines and trials (psilocybin for cocaine use, semaglutide for drinking, methylphenidate in amphetamine use, sodium oxybate for alcohol,
    ketamine against morphine in ambulances, buprenorphine in pharmacies, benzodiazepine prescribing): report what the papers found; never
    advice to start, stop or change one; no amount in any question, line or card. A doctor sentence, if needed, only in the statement's limits.
  - keygan_2025 (warnings about strong ecstasy pills): never how much to take; its "smaller first dose" outcome only as fewer people saying they
    would take it as usual.
  - Deaths and young people (tanz_2022; harduarmorano_2018): facts as the papers give them; children's rules apply to tanz_2022.
  - jones_2023c (heroin and ageing): the groups' ages were mismatched and an earlier study found faster ageing: "not settled".
  - guiraud_2022: one author is employed by the medicine's maker: say so. brunson_2023: race and pain relief, facts only, person-first.
  - miller_2019b (cocaine in river shrimp) is about shrimp and rivers, said as such. Observational, survey and model papers show links, not causes.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions. No how-to of any kind.
- The editor's full reads of h33 found most often (112 problems in 26 answers): the authors' hedged readings stated as firm conclusions; a
  limit the authors name left out (quit attempts that may predate a ban, belief rated after the coffee); "not measured" for "not reported";
  "did not go up" for a non-significant result; a group named wider than the one counted ("everyone" for residents under 75); a harm the paper
  cites left out; a card judging all research from one or two studies.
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
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h34/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
- Packets for the checkers hold the cited paragraph with its neighbours, every table the locator names (whole), and the other paragraphs or
  table rows holding the anchor's numbers: name the table in the locator for a table figure, and put the locate words in the paragraph that carries
  the anchor's main content. Every fact in an anchor's extracted text must stand in the paragraph or table its locator names.

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h34/text/<ref>/pmc.txt

- 10.1001/jamanetworkopen.2026.11029: `hendricks_2026`
- 10.1038/s41598-023-43156-0: `molla_2023`
- 10.1016/j.addicn.2023.100096: `jones_2023c`
- 10.1001/jamanetworkopen.2023.38070: `brunson_2023`
- 10.1111/add.12369: `konstenius_2014`
- 10.15585/mmwr.mm7150a2: `tanz_2022`
- 10.1001/jamapsychiatry.2024.4789: `hendershot_2025`
- 10.1111/add.16679: `qeadan_2025`
- 10.1097/JOM.0000000000001157: `goplerud_2017`
- 10.15585/mmwr.mm6733a3: `harduarmorano_2018`
- 10.1186/s13011-016-0049-2: `otiashvili_2016`
- 10.1186/s12954-016-0105-2: `hearne_2016`
- 10.1016/j.envint.2019.04.038: `miller_2019b`
- 10.1136/bmj.j5623: `zupan_2017`
- 10.1186/s12889-016-3068-z: `pechey_2016`
- 10.1371/journal.pone.0304991: `korman_2024`
- 10.3389/fpsyt.2018.00136: `barbosa_2018`
- 10.1038/s41598-026-35524-3: `laup_2026`
- 10.1111/add.16085: `carter_2023`
- 10.1186/s12954-023-00833-7: `hayashi_2023`
- 10.1001/jamanetworkopen.2023.52844: `lecornec_2024`
- 10.1186/s13011-020-00320-3: `lee_2020b`
- 10.1001/jamanetworkopen.2018.7399: `agarwal_2019`
- 10.1016/j.rcsop.2023.100356: `dipaula_2023`
- 10.1186/s13722-022-00346-x: `syros_2022`
- 10.1001/jamanetworkopen.2023.42210: `crane_2023`
- 10.1186/s12889-017-4099-9: `prangnell_2017`
- 10.1111/dar.14037: `keygan_2025`
- 10.1177/02698811221104063: `guiraud_2022`
