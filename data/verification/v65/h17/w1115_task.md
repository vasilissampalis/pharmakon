# Writer 1115, batch h17 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h17/_common.md` (paths, files,
hand-over; N = 1115 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Can you get hooked on nicotine gum or patches?"
- Paper: Hajek et al. 2007 (`hajek_2007`; Preventive Medicine; 1518 consecutive people prescribed nicotine replacement at a London stop-smoking clinic,
  followed up at one year: how many were still using it, by product, by how dependent on smoking they were, and by cost). Long-term use is not the same
  as dependence: say exactly what was measured and what the authors conclude, with the denominators (of all patients, of those followed up, of
  abstainers?). Read `cl_nic_nrt`, `cl_nic_nrt_forms`, `cl_nic_nrt_harms`, `cl_nic_oral_nrt_withdrawal` and `cl_nic_smoke_or_nicotine` first: patch one
  if it already covers long-term use, else a new answer. If the answer's point is the products compared, it takes `section: 7` (see _common.md).
  `myth_section`: `m-everyday`; pages: `nicotine`.

## Myth 2: "Does quitting smoking make you put on a lot of weight?"
- Paper: Aubin et al. 2012 (`aubin_2012`; BMJ; the two-page print summary of a meta-analysis of 62 studies: weight change at 1 to 12 months in people
  who stayed off cigarettes, untreated and with stop-smoking medicines, and how much it varied between people). The people's question is "a lot?":
  give the average and the spread (how many lost weight, how many gained a lot), when most of it happened, and who these studies followed (people who
  stayed abstinent in trials). No advice on diet or on quitting; the figures and their limits only. Check `cl_nic_*` for weight first.
  `myth_section`: `m-everyday`; pages: `nicotine`.

## Myth 3: "Is never drinking again the only way to recover from alcohol problems?"
- Papers: Dawson et al. 2005 (`dawson_2005`; Addiction, "For debate"; the US national survey NESARC 2001-02: 4422 adults who had met DSM-IV alcohol
  dependence before the past year, and their status in the past year: still dependent, partly recovered, recovered as abstainers, as low-risk drinkers,
  as drinkers at risk; who had had treatment) and Witkiewitz et al. 2019 (`witkiewitz_2019`; Addiction; accepted manuscript, cite PDF pages; profiles
  of functioning three years after treatment in Project MATCH, including people who drank heavily yet functioned well). Give the shares with their
  denominators and how each paper defines recovery; limits (Dawson: one interview, past-year status, self-report, a definition of low-risk drinking;
  Witkiewitz: people who sought treatment, self-report, profiles a model drew). A real harm or a group for whom drinking again went badly is stated
  as plainly as the rest, where the papers give it. Never advice to drink or not to drink. Read `cl_gen_remission`, `cl_alc_aa_evidence`,
  `cl_coc_recovery_without_treatment`, `cl_gen_stop_by_thirties` first (lean on them, do not repeat them).
  `myth_section`: `m-addiction`; pages: `alcohol`.
