# Writer 1105, batch h16 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h16/_common.md` (paths, files,
hand-over; N = 1105 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Can you drink alcohol while taking antibiotics?"
- Papers: Williams & Woodcock 2000 (`williams_2000`; Annals of Pharmacotherapy; a review of the case reports behind the metronidazole-alcohol
  "disulfiram-like reaction" warning) and Visapää et al. 2002 (`visapaa_2002`; same journal; a placebo-controlled trial in healthy volunteers measuring
  blood acetaldehyde and symptoms). Say what each found and how strong it is (case reports vs a small trial; who took part; what was measured), and what
  it does NOT show (other antibiotics; people who are ill; one drug, metronidazole, only). Mixing question: risk facts only; the safe line is to ask the
  prescriber or pharmacist; never "it is fine to drink". `cl_alc_*` and `data/claims/interactions.json`: check for an existing answer first.
  `myth_section`: `m-everyday`; pages: `alcohol`, `interactions`.

## Myth 2: "Do hangovers get worse as you get older?"
- Paper: Tolstrup et al. 2014 (`tolstrup_2014`; Alcoholism: Clinical and Experimental Research; a Danish cross-sectional survey of hangover by age).
  Who answered, how hangover was asked, the age pattern with and without accounting for how much people drank on the occasion, and its limits
  (self-report, cross-sectional, not the same people followed over time). Check the existing hangover answers (`cl_alc_hangover_*`) and do not repeat them.
  `myth_section`: `m-everyday`; pages: `alcohol`.

## Myth 3: "Does a heroin overdose kill instantly, or is there time to help?"
- Papers: Darke & Duflou 2016 (`darke_2016`; Addiction; toxicology of heroin-related deaths in Sydney, how often other drugs were present and what blood
  levels show) and Sporer 1999 (`sporer_1999`; Annals of Internal Medicine; a clinical review of acute heroin overdose: how often deaths are instant,
  witnesses, time course, naloxone). The site has `cl_opi_overdose_too_much`, `cl_opi_overdose_recognition`, `cl_opi_deaths_heroin_alone`,
  `cl_gen_deaths_missed`, `cl_fent_naloxone_works`: read them; new answer only for what they lack (the timing and the window to help), patches where a
  paper adds to one of them. Sporer is a review: its figures are second-hand, say whose. No amounts that harm or kill (blood levels only as the papers'
  comparison between groups, with care; prefer saying "levels overlapped with those of living users" in words if the paper says so).
  `myth_section`: `m-opioids`; pages: `heroin`, `fentanyl-and-analogues` only if it bears on fentanyl (it may not: say so).
