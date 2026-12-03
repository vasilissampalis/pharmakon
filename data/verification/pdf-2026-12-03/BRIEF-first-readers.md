# First readers for the papers saved on 3 December 2026 (round `pdf-2026-12-03`)

You are a first reader for Pharmakon (https://pharmakon.world), an evidence library about drugs for the public and for
people who use drugs. Project: `/home/claude/pharmakon` (read `CLAUDE.md` there first, above all "Demand first" and the
evidence rules). Your scratch folder: `/tmp/claude-0/-home-claude/26a1fab4-6c74-5648-a9fc-9f33a45fba6c/scratchpad/pdf1203/r<N>/`
(N = your reader number; create it). You write study cards; claim writers then write the answers from them, and blind
second readers check everything you write against the same files.

## The procedure

It is the one of the round of 26 November. Read `data/verification/pdf-2026-11-26/BRIEF-first-readers.md` and follow its
sections "Read first", "Reading the files", "Cards", "Rules (from the STUDY-CARD-BRIEF ...)" and "Saving your work" exactly,
with these changes only:

- the round is `pdf-2026-12-03`; in `verification`, `"first_pass_on": "2026-12-03"` and `"first_pass_by": "AI (Claude,
  reading agent <N>)"`;
- your scratch folder is the one above;
- your papers and what to record are below, not those of that brief (ignore its "What to record, by question" and "Your
  papers");
- commit messages: `First reader <N> (pdf-2026-12-03): <card ids>`, ending with the Co-Authored-By line for the model you
  are and the line `Claude-Session: https://claude.ai/code/session_018eyT8uK1o68qcrMFU7AWHn`.

The reference records exist for every paper below (`data/references/*.json`, ids as given; made today from Crossref's
records). Say in your final message where a record disagrees with the PDF.

## Why these papers, and how to read them

The senior author asked on 3 December 2026 for the site to give real drug information in Carl Hart's critical,
evidence-first view: every claim tested against its data, myths and scare stories taken apart where the data do not carry
them, no vilifying of drugs or of people who use them, and real harms stated plainly where the data show them. Read each
paper that way. Record the finding in numbers, for whom, compared with what, how strong the design is, what the paper
cannot show, and where its own title, abstract or conclusion says more (or less) than its data. Several papers answer
questions people ask on drug forums (named below, in our wording): read them for what a person asking needs to know.

## What to record, by reader

**830, four myths.**
- `robins_1974` (heroin), "Once addicted to heroin, always addicted?": how many men used narcotics and how many were
  addicted in Vietnam; how many used, and how many were addicted again, after coming home; how the men were sampled and
  checked (urine tests, interviews), the follow-up time, and what the data cannot show. The site has Robins (1993)
  (`sc_robins_1993` in `data/study-cards/heroin.json` or `cross-cutting.json`): note where the two papers' figures differ
  and why (follow-up, samples).
- `brecher_1988` (pcp), "Does PCP give people superhuman strength or make them violent?": how many reports were reviewed,
  the criteria they were held to, how many met them, what the authors conclude about violence and about strength (if the
  paper says nothing about strength, say so), and its limits. The PDF is a scan: the rendered pages are the source.
- `moss_2018` (fentanyl-and-analogues), "Can touching fentanyl kill you?": what the statement says about risk from skin
  contact and from breathing it in, the reasoning and evidence it gives, who wrote it (two toxicology societies). A
  position statement: `narrative-review` with the five-domain checklist.
- `frank_2001` (cocaine), "Were 'crack babies' real?": the review's inclusion criteria and how many studies met them;
  what it found on growth, cognition, language, motor skills, attention and behaviour once tobacco, alcohol and marijuana
  exposure and the home environment were accounted for; AMSTAR 2. Pregnancy and children: record the findings as the paper
  states them, no advice.

**831, NBOMes and 2C drugs.** Questions: "What are NBOMes (N-bombs) like, and how risky are they?", "What is 2C-I like,
and how risky is it?", "Is 2C-B addictive?", "Are PMA and PMMA addictive?", "How long does 2C-B stay in your body, and can
a drug test find it?", "What is 2C-B-FLY like, and how risky is it?". For each drug a paper covers: effects reported in
people; harms in numbers (deaths, hospital cases, seizures) and from which data; how the drugs were sold or mistaken (for
example NBOMes sold as LSD on blotter); dependence, where the paper says anything (say so where it says nothing); detection;
interactions with medicines (Inan 2020); and which findings are animal or test-tube work. The site has `sc_wood_2015`
(NBOMe cases): do not repeat it. Papers: `herian_2023` (lsd), `halberstadt_2017` (lsd), `king_2014` (2c-x), `inan_2020`
(2c-x), `de-boer_2004` (2c-x).

**832, alcohol: stopping and withdrawal.**
- `becker_2026` (alcohol), "What is withdrawal from alcohol like?": the symptoms and their timing as the review states them,
  how often severe forms (seizures, delirium tremens) occur and in whom, and the controversies it names. Treatment only as
  the kind of care and the evidence behind it: never a schedule or a dose.
- `menge_2025` (alcohol), "What helps people stop drinking alcohol?": which medicines, and how strong the evidence for each
  is, as the review states it; no doses.
- `counts_2025` (alcohol), "How does naltrexone help with alcohol or opioid dependence?": what the pharmacogenomic studies
  found (for example the OPRM1 A118G variant), in how many studies and people, how consistent, and whether the review says
  a genetic test is ready for use.

**833, alcohol: blood levels, deaths, addiction; and cocaethylene.**
- `seth_2026` (alcohol), "What is the effect of two drinks on blood alcohol concentration?": what the scoping review found on
  blood alcohol and crash risk, in numbers as stated, and what changes blood levels (food, sex, body size). Amounts appear
  only as the studies' conditions; nothing on how much is safe before driving.
- `pizarro_2026` (alcohol), "How can you die from alcohol?": the cancers and other causes it covers, their risk figures and
  the data behind them.
- `mclellan_2000` (cross-cutting), "Is alcohol addictive?" and "Is addiction a chronic illness?": what it argues (the
  comparison with diabetes, high blood pressure and asthma: heritability, adherence, relapse), on which data. The site holds
  the critiques of the brain-disease model (`sc_hart_2017`, `sc_heyman_2013`): record McLellan's paper itself; name the
  critique only as context in one line.
- `rose_1994` (interactions), "How does cocaethylene compare to cocaine and alcohol in terms of danger?": what cocaethylene
  is, what the paper says of its effects and toxicity against cocaine's, and on what evidence (a 1994 seminar: say so).
  Risk facts only.

**834, four others.**
- `behonick_2001` (cross-cutting), "What is adrenochrome, and can it get you high?": what aminochromes are, what the paper
  says of their toxicity (to the heart) and on what evidence (animal or test-tube work); whether it says anything about
  effects on the mind (if not, say so plainly).
- `hamilton_2012` (pcp), "What is 2-oxo-PCE (O-PCE) like, and how risky is it?": which two drugs the case reports are about,
  named as the paper names them (if neither is 2-oxo-PCE, say so plainly in your report), what happened to the patients, and
  that a case report is one person. Crossref lists the hospital trust among the authors; the byline names E J Hamilton and
  G P Misselbrook: report it.
- `soyka_2017` (benzodiazepines): dependence and withdrawal: how often, which symptoms, the risks of stopping suddenly, and
  the kinds of treatment the review describes, never a schedule or doses.
- `sisco_2024` (drug-checking): which urine test strips beyond fentanyl strips were tested on drug samples (for example
  xylazine and benzodiazepine strips), how often they were right, false positives and negatives in numbers, under the
  study's conditions. An author manuscript: give `PDF p. N` and say so in `source_read`.

## Your papers

| Reader | Papers: reference id (card substance folder) file under `/mnt/user-data/uploads/DrugEncyclopedia/PDFs/` |
|---|---|
| 830 | `robins_1974` (heroin) `Heroin/robins_1974_AJPH_64_12_Suppl_38.pdf` · `brecher_1988` (pcp) `PCP/brecher_1988_00004714_198812000_00004.pdf` · `moss_2018` (fentanyl-and-analogues) `Fentanyl-and-analogues/moss_2018_15563650_2017_1373782.pdf` · `frank_2001` (cocaine) `Cocaine/frank_2001_jama_285_12_1613.pdf` |
| 831 | `herian_2023` (lsd) `25I-NBOMe/herian_2023_10408444_2023_2194907.pdf` · `halberstadt_2017` (lsd) `2C-x/halberstadt_2017_7854_2016_64.pdf` · `king_2014` (2c-x) `2C-x/king_2014_dta_1570.pdf` · `inan_2020` (2c-x) `2C-x/inan_2020_ftd_0000000000000725.pdf` · `de-boer_2004` (2c-x) `2C-x/deboer_2004_b_phar_0000018600_03664_36.pdf` |
| 832 | `becker_2026` (alcohol) `Alcohol/becker_2026_a03260192.pdf` · `menge_2025` (alcohol) `Alcohol/menge_2025_01_jaa_0000000000000106.pdf` · `counts_2025` (alcohol) `Alcohol/counts_2025_14622416_2026_2613634.pdf` |
| 833 | `seth_2026` (alcohol) `Alcohol/seth_2026_02791072_2026_2661581.pdf` · `pizarro_2026` (alcohol) `Alcohol/pizarro_2026_liv_70930.pdf` · `mclellan_2000` (cross-cutting) `Alcohol/mclellan_2000_jama_284_13_1689.pdf` · `rose_1994` (interactions) `Alcohol/rose_1994_0735_6757_94_90070_1.pdf` |
| 834 | `behonick_2001` (cross-cutting) `Adrenochrome/behonick_2001_jat_793.pdf` · `hamilton_2012` (pcp) `2-oxo-PCE/norfolkandnorwichuniversityhospitalnhsft_2012_amja_0566.pdf` · `soyka_2017` (benzodiazepines) `Benzodiazepines/Soyka_2017_BenzodiazepineDependenceTreatment.pdf` · `sisco_2024` (drug-checking) `_Cross-cutting/Sisco_2024_OtherTestStrips.pdf` |

Not read in this round, on purpose: `Glennon & Dukat (2023)` (saved for 5-MeO-DALT; it is about another drug,
alpha-ethyltryptamine) and `Isoardi et al. (2026)` (saved for diphenhydramine with alcohol; it is about sedation in emergency
departments).

## Final report (your last message)

As the brief of 26 November says (under 250 words): for each paper the card file written and one or two lines on what the
full text changed compared with its abstract; reporting issues that matter for the answers; any companion paper that
matters and was not among your files (with its DOI); any reference record that disagrees with the PDF.
