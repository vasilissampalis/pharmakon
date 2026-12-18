Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-18.

- Project: `/home/claude/pharmakon`. Scratch (not saved): `/home/claude/v65-scratch/h37/`. THIS BATCH HAS NO PDFs: each paper is its
  open-access full text from PubMed Central, `/home/claude/v65-scratch/h37/text/<ref>/pmc.txt` (title, abstract, every section, running-text
  paragraphs marked [P1], [P2] ... under "## Section > Subsection", tables row by row as [TABLE], legends as [FIGURE], notes, funding,
  disclosures). Every anchor cites `"page": "PMC HTML"` and a `locator` by section path and running-text paragraph as the file numbers them
  (e.g. "Results > Driving performance, 2nd paragraph" or "Table 2, row 'One Leg Stand'"); `locate` words copied from pmc.txt.
  `python3 -I scripts/editor/v65_anchorcheck.py <file> --text /home/claude/v65-scratch/h37/text` checks them against pmc.txt.
  Figures are not in the text: never read a value off a figure; take numbers only from the text and tables.
- Your files (N = your writer number): new claims `data/claims/_incoming/v65_wN.json` (a JSON list; `[]` if none); patches, only if an
  existing answer must change, `data/claims/_incoming/patch_v65_wN.json` (`scripts/claim_patch.py` format: `evidence_add` anchors with every
  anchor field incl. `locate`, `replace`/`set` for statement, plain, magnitude, limits, grade; `bump` minor where meaning or a number
  changes; never delete an existing anchor; check with `python3 -I scripts/claim_patch.py <file> --dry-run`); lines
  `data/verification/v65/h37/wN_simple.json`; report `data/verification/v65/h37/wN_report.md`; slim cards for papers without one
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
- This round was found and read by the editor's finder: `data/verification/papers-2026-12-18j/notes.md` gives, per myth, the surprise as the abstract
  states it, its key number and the limits you must keep. They are leads written before reading the full text: the paper wins. Many papers report
  amounts (LSD derivatives, CBD, ketamine, methylphenidate, opioids, DXM and bupropion, caffeine, nitrous oxide): none goes into a question, line or card.
- Choose for each new answer: `substance` = the file name in `data/claims/` that fits (e.g. `alcohol`, `cannabis`, `prescription-opioids`,
  `nicotine`, `psilocybin`, `ketamine`, `benzodiazepines`, `caffeine`, `kratom`, `alkyl-nitrites-and-inhalants`, `general`), section 12 unless the
  schema's section list fits better; `pages` = every drug page id it bears on (ids as in `data/site/questions.json`); `myth_section` = one of
  `m-addiction`, `m-stories`, `m-cannabis`, `m-psychedelics`, `m-stimulants`, `m-opioids`, `m-everyday`, `m-policy`.
- No retraction is listed for any paper of this batch (Crossref, data/auto/papers/crossref-myths-1218j.json). fenton_2022 has an erratum in
  PubMed that Crossref does not link: read it with the PubMed tools before quoting any figure. Crossref writes von Hofe as "Hofe, I. v.": do not copy it.
- Tables come from the PMC record itself, row by row: read the whole table and its notes before citing a cell. Figures are not in the text.
- Sync with `git fetch -q origin main && git merge --ff-only -q origin/main` (never pull --rebase while another writer's files are open); if the
  push is refused, `git fetch -q origin main && git merge --no-edit -q origin/main`, then push again. All agents share this one clone: commit only
  your own named files. The automatic lane also pushes to main every few minutes: that is normal.
- Patches to published answers (writer 1701: bailey_2026 to cl_mdma_memory; writer 1703: elliott_2026 to cl_opi_naloxone_risk_compensation; writer 1706: hofe_2024 to cl_benzo_dementia; writer 1707: rieser_2025 to cl_psi_addiction; writer 1707: lewer_2022 to cl_opi_heroin_starting_age; writer 1709: hsu_2021 to cl_can_medical_laws_opioid_prescriptions; writer 1709: bowman_2023 to cl_amph_smart_drugs; writer 1709: dobischok_2023 to cl_opi_swiss_prescribed_heroin; writer 1710: ross_2020 to cl_can_cognition_frequent_use): each in that
  writer's `data/claims/_incoming/patch_v65_wN.json` (one file, a list where a writer has two or more) for `scripts/claim_patch.py` (dry-run it; do
  not apply it: the editor applies it before its checks).
- Special care this round:
  - Medicines and trials (CBD oil, ADHD medicines in children, 'smart drugs', opioid tapering, DXM with bupropion, caffeine in headache pills,
    psilocybin and alcohol, benzodiazepines and dementia): report what the papers found; never advice to start, stop or change one; no amount in
    any question, line or card. A doctor sentence, if needed, only in the statement's limits.
  - fenton_2022 (opioid tapering): suicide and overdose plainly, no method, no amount, no advice.
  - Deaths (fenton_2022, hsu_2021, hamilton_2021, dicksongomez_2025, elliott_2026, dobischok_2023): facts as the papers give them.
  - Children (pelham_2022, ross_2020): facts only, no advice about a child.
  - vaccaro_2025 (drugs on prison mail): what was found and how often, never how it is done.
  - Tusi (palamar_2025, vasquezrodriguez_2026): mixing only as risk facts; the case series is a few cases, said as such.
  - Animal findings (hernandezalvarez_2026, shelter dogs) are about dogs; small studies said as such.
  - Amounts appear in no question, line or card; in a statement only as the study's conditions. No how-to of any kind.
- The editor's full reads of h36 found most often (118 problems in 25 answers): harms the paper's own tables show left out (blood pressure rises,
  brain damage, worse hearing); detections in death records counted as deaths; a question answered beside the point; our own note contradicted
  by the paper's table; the authors' second explanation left out; "UK" for data covering only part of it.
- The editor's full reads of h35 found most often (123 problems in 25 answers): an author's conclusion reversed or firmed up ("did not lower"
  for "plausibly did not increase"; "likely triggered" for "consistent with"); harms the paper reports left out; our own calculation presented
  as the paper's; a group or place the paper does not name; shares of people worded as "less often"; a hedge dropped from a short answer.
- The editor's full reads of h34 found most often (109 problems in 26 answers): a harm the paper reports left out (side effects, lowered
  consciousness, delirium tremens after stopping); the authors' named limits missing; a non-significant result stated as no change; odds read as
  shares; the comparison group or the group measured left vague; a card beginning "that study" that cannot stand alone; quotations or words the
  paper never uses ("love drug", "flesh-rotting").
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
  "PubMed abstract", the abstract saved as /home/claude/v65-scratch/h37/text/<ref>/pubmed_abstract.txt (save it there, from the PubMed tools).
- Packets for the checkers hold the cited paragraph with its neighbours, every table the locator names (whole), and the other paragraphs or
  table rows holding the anchor's numbers: name the table in the locator for a table figure, and put the locate words in the paragraph that carries
  the anchor's main content. Every fact in an anchor's extracted text must stand in the paragraph or table its locator names.

## This round's papers: DOI, study key (`ref`; card `sc_<ref>`), text at /home/claude/v65-scratch/h37/text/<ref>/pmc.txt

- 10.3390/vetsci13010096: `hernandezalvarez_2026`
- 10.1186/s42238-025-00366-9: `winkler_2025`
- 10.1111/add.70069: `palamar_2025`
- 10.1016/j.case.2026.01.003: `vasquezrodriguez_2026`
- 10.1037/ccp0000725: `pelham_2022`
- 10.1126/sciadv.add4165: `bowman_2023`
- 10.1001/jamanetworkopen.2022.16726: `fenton_2022`
- 10.1136/bmj.m4957: `hsu_2021`
- 10.1016/j.drugpo.2021.103294: `hamilton_2021`
- 10.1186/s12954-025-01284-y: `dicksongomez_2025`
- 10.1002/dta.3864: `vaccaro_2025`
- 10.4103/ijp.ijp_907_24: `ashwin_2025`
- 10.1186/s10194-017-0806-2: `lipton_2017`
- 10.1016/j.eclinm.2025.103149: `rieser_2025`
- 10.1177/02698811261464991: `bailey_2026`
- 10.1016/j.drugalcdep.2019.107712: `ross_2020`
- 10.1016/j.drugalcdep.2025.112989: `elliott_2026`
- 10.2147/SAR.S438451: `dobischok_2023`
- 10.1111/add.15911: `lewer_2022`
- 10.1186/s12916-024-03437-5: `hofe_2024`
- 10.1186/s42238-026-00456-2: `jugl_2026`
- 10.1093/crocol/otaf034: `loeb_2025`
- 10.3390/jcm15197475: `albou_2026`
- 10.1016/j.drugalcdep.2018.05.005: `ashford_2018`
