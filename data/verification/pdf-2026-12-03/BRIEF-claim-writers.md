# Claim writers for the myth papers (rounds `pdf-2026-12-03`, `-03b` and `-03c`)

You write graded answers (claims), their plain lines and myth-or-fact items for Pharmakon (https://pharmakon.world), an
evidence library about drugs for the public and for people who use drugs. Project: `/home/claude/pharmakon` (read
`CLAUDE.md` there first, above all "Demand first" and the evidence rules). Scratch folder:
`/tmp/claude-0/-home-claude/26a1fab4-6c74-5648-a9fc-9f33a45fba6c/scratchpad/pdf1203/w<N>/` (N = your writer number;
create it; it is not saved).

## What the site is for now

The senior author, 3 December 2026 (decision 63 in `docs/AUTOMATION.md`): "the myth debunking list should become a
priority ... this is the purpose of the website from now on"; "the Carl Hart objective scientific non vilifying of drugs
point of view"; and at 21:26: "all the myth papers should become myth or fact questions and enrichen all the relevant drug
pages of the website or any other categories that are relevant". The papers below were chosen because each tests a
belief people hold about drugs. Your answers take each belief to its data: where the data do not carry a scare story, the
answer says so plainly and shows why; where the data show a real harm, the answer states it just as plainly. The evidence
rules do not change for this: they are what makes an answer worth more than the myth.

## Your procedure

Follow `data/verification/pdf-2026-11-14/BRIEF-claim-writers.md` exactly for everything general: its sections "Read
first", "Hard rules", "Where everything goes" and "Grading". In it read, everywhere: round `pdf-2026-12-03` for
`pdf-2026-11-14`; new claims in `data/claims/_incoming/pdf1203_w<N>.json`; patches in
`data/claims/_incoming/patch_pdf1203_w<N>.json` with `change` beginning "Round pdf-2026-12-03:"; plain lines in
`data/verification/pdf-2026-12-03/<N>_simple.json`; report in `data/verification/pdf-2026-12-03/<N>_report.md`; dates
`2026-12-03`. Its own question list (readers 681 to 686) and its grading examples are not yours: yours are below.

Also read, for your questions only: `data/verification/pdf-2026-12-03/first-reader-reports.md` (what each full text
changed; the reporting issues found), and the cards named below (first-pass, in `data/study-cards/_incoming/<folder>/`;
older checked cards in `data/study-cards/<folder>.json`, printed by id). The PDFs are under
`/mnt/user-data/uploads/DrugEncyclopedia/PDFs/`: the paths of this round's papers are in the "Your papers" tables of
`data/verification/pdf-2026-12-03/BRIEF-first-readers.md`, `data/verification/pdf-2026-12-03b/BRIEF-first-readers.md` and
`data/verification/pdf-2026-12-03c/BRIEF-first-readers.md`; an older paper's path is its reference record's
`verification.pdf_path`. Open the page of every number you use. Where a card and the PDF disagree, the PDF wins: say so in
your report. An older paper whose PDF is not there: use its checked card's anchor (`located_by` "AI reader <N> (claim
writer), from the study card <card id>").

Before you write a new claim, look for an answer the site already has (`data/site/simple.json` → `claims`, by `q`; and
`grep` in `data/claims/`): where one answers the same question, write a patch for it instead and say so in your report.
The claims named below were found that way; there may be others.

## How to write an answer that tests a myth

- **The question** (`q`) is the belief as people ask it, in their words: "Can touching fentanyl kill you?", "Is weed a
  gateway drug?". 12 words or fewer.
- **The short answer** (`short`) leads with the verdict the data carry, in plain words: "No.", "Not as the story goes.",
  "Rarely.", "Yes, for some people.", "Nobody has tested this properly." Then the number that settles it, with who was
  studied. Never a verdict stronger than the evidence, either way.
- **Where the belief came from and what was actually measured**, when a paper says it: the scare or the hype as the paper
  reports it, then what the data show, for whom, compared with what. Carl Hart's eye on method: what was measured against
  what was claimed; an association read as a cause; animal doses or test-tube conditions read as human use; people in
  treatment, prison or hospital read as everyone who uses; a headline, abstract or press release that says more than the
  results. These go into `but`, `how` and the claim's `limits`, as findings about the papers, never as our opinion.
- **The same test for hype**: claims of benefit (psychedelic therapy, quitting aids, hangover cures) get the same scrutiny
  as claims of harm.
- **Real harms stated plainly**: a myth taken apart is not a harm denied. Where a paper shows a real risk, the answer says
  it in the same plain words, with its number.
- **Words**: person-first and without blame ("a person who uses heroin", "people who use drugs"; never "addict",
  "abuser", "junkie", "clean" or "dirty"; "misuse" only in a study's own label, in quotation marks). No words of alarm
  or of reassurance.
- The claim itself stays in the evidence format of the schema (statement, population, exposure, comparator, outcome,
  magnitude, limits, grade); the plain lines are where people's words go.

## Myth-or-fact items: every myth paper becomes at least one

For every answer you write or revise, write at least one `tf` item in your plain-lines file: the belief stated as people
hold it ("Touching fentanyl can make you overdose.", answer false; or a belief the data bear out, answer true). Where the
paper also has a finding people would repeat to a friend, write a second. Each item: `statement` at most 25 words;
`answer` true or false; `why` at most two short sentences giving the finding and its number, saying nothing beyond the
plain lines. Key the item by every page in the answer's `pages`. `docs/INTEREST-RULES.md` governs them: never amounts,
doses, timing, routes compared for strength, or reaching or strengthening effects; mixing only as risk facts. For a revised
answer that already has items on the site (`data/site/simple.json` → `tf`), do not repeat one: write a new item only for
what the new paper adds.

## Every relevant page

`pages` lists every page where a person would look for the answer: the drug's page (ids as in
`data/site/substances.json` → `slug`, for example `lsd`, `psilocybin`, `mescaline`, `dmt-ayahuasca`, `pcp`, `cocaine`);
every other drug the answer is about; `general` ("Big questions about drugs") for answers about drugs in general, about
addiction, policy, campaigns and stories about drugs; `interactions` and `drug-checking` where they fit. One paper that
tests two beliefs gives two answers. An answer that belongs on no page the site has: put it under `general` and say in your
report what page or section it calls for (the editor makes pages).

## Rules repeated, because they are never broken

Findings only: no advice on how much, how often, when or how to use; no preparation or potentiation; doses only as a
study's conditions, never as a comparison of strength. Mixing only as risk facts. Emergency guidance is the senior
author's: never a list of signs to act on or what to do. Pregnancy and children: findings as the papers state them, no
advice. Animal findings labelled as such and never standing in for people. An association is not a cause. Counts out of
100 (out of 1,000 for rare events), absolute numbers before relative ones, editors' calculations labelled and redoable.
At most one quotation per claim, at most 15 words. A narrative review, a position statement, a seminar, a letter or an
opinion piece is cited for what it says, never as if it measured something; a claim resting only on such sources stays a
draft and says its figures are second-hand. Only peer-reviewed papers and official bodies' pages count as sources (CLAUDE.md,
"Which sources count"): every paper below is peer-reviewed. If an automatic filter stops you, do not retry or reword that
step; go on with the rest and say in your report what was left.

---

## Your questions

Ids, files and pages are proposals: keep them unless the site already has the answer (then patch it). Sections are those of
METHODS §8 (5 effects, 6 acute risks, 8 dependence and patterns of use, 9 long-term effects, 10 epidemiology, 11 harm
reduction, 12 treatment and therapeutic research, 14 contested questions).

### Writer 848: the forum questions of round `pdf-2026-12-03` (all cards done)

Cards: `cross-cutting/sc_behonick_2001`, `interactions/sc_rose_1994`, `benzodiazepines/sc_soyka_2017`,
`alcohol/sc_pizarro_2026`, `alcohol/sc_seth_2026`, `pcp/sc_hamilton_2012`; older: `sc_hart_2000b` (`data/study-cards/cocaine.json`
or `_incoming/cocaine/`).

1. **`cl_gen_adrenochrome`** (file `general`, substance `general`, section 3; pages `general`). "What is adrenochrome, and
   can it get you high?" A story told online holds that adrenochrome is a drug harvested for its effects. What the review
   says it is (an oxidation product of adrenaline, one of the aminochromes), what was studied (toxicity to the heart, in
   animals and in cells), and that it reports nothing on effects on the mind: say that plainly, and that the absence of a
   finding in one review is not a test. Very low; the review's own design (narrative or systematic) decides the start.
2. **Patch `cl_mix_cocaine_alcohol`** (print it first) with Rose (1994): what cocaethylene is, what the seminar says of its
   effects and toxicity against cocaine's and on what evidence, and its own point that a toxic level in people is unknown.
   A 1994 seminar: second-hand; keep the claim's own human data first. Risk facts only.
3. **Benzodiazepine dependence and withdrawal** with Soyka (2017): first print `cl_benzo_stopping_suddenly`; patch it with
   what the review adds (how often dependence and withdrawal occur, which symptoms, the risks of stopping suddenly, the
   kinds of treatment it describes and the evidence behind each), or write `cl_benzo_dependence_withdrawal` (file
   `benzodiazepines`, section 8; pages `benzodiazepines`) if the question differs ("Are benzos addictive, and what is
   withdrawal like?"). Never a schedule, a taper or a dose.
4. **How alcohol kills** with Pizarro (2026): first print `cl_alc_deaths_global`, `cl_alc_cancer_sites`,
   `cl_alc_cancer_burden`; patch the one the review fits, or write `cl_alc_how_it_kills` (file `alcohol`, section 9; pages
   `alcohol`; "How can drinking kill you?") with the causes it covers and their figures, each with the data behind it.
5. **Seth (2026)**: write a claim only where its anchors carry one (the first reader judged it weak: read the card's
   `reporting_issues`); otherwise say in your report why not. Nothing on how much is safe before driving.
6. **Hamilton (2012)**: no claim about 2-oxo-PCE (the paper is about methoxydine and methoxetamine). If a claim on
   methoxetamine already exists (`grep -i methoxetamine data/claims/*.json`), say in your report what the two cases would
   add; write nothing else.

### Writer 849: what addiction is (cards of readers 833, 836, 837)

Cards: `cross-cutting/sc_mclellan_2000`, `sc_lewis_2018`, `sc_hall_2015b`, `sc_nutt_2015` (in `_incoming/cross-cutting/`);
older: `sc_hart_2017`, `sc_heyman_2013` (`data/study-cards/cross-cutting.json` or `_incoming/cross-cutting/`).

7. **`cl_gen_brain_disease`** (file `general`, substance `general`, section 14; pages `general`, and the drug pages the
   papers' data are about). "Is addiction a brain disease?" Contested: the six-part debate box. What each side argues and
   on what data: McLellan's comparison with diabetes, high blood pressure and asthma (heritability, taking medicines as
   prescribed, relapse); the critiques (Hall 2015, Lewis 2018, Heyman 2013, Hart 2017): recovery without treatment,
   choice and context, what brain scans of groups can and cannot show about a person. Opinion and review papers are cited
   for what they argue; where a number appears, give its own source as the paper names it, second-hand.
8. **`cl_gen_dopamine`** (file `general`, section 4; pages `general`, `cocaine`, `heroin`, `alcohol`, `cannabis`,
   `nicotine`, as the paper's data fit). "Is addiction just dopamine?" What Nutt et al. (2015) show about dopamine release
   and receptors across drugs in human imaging: where the dopamine account fits (stimulants) and where the data do not
   support it (opioids, cannabis), with the studies the review names.

### Writer 850: who stays addicted, and who can choose (cards of readers 830, 836, 837)

Cards: `heroin/sc_robins_1974`, `cross-cutting/sc_lopez-quintero_2011b` (the card's id may differ: list the folder),
`cross-cutting/sc_venniro_2018`, `heroin/sc_shewan_2005`; older: `sc_robins_1993`, `sc_robins_1975`, `sc_hart_2000`
(`data/study-cards/cocaine.json`), and the cards behind `cl_gen_rat_park` and `cl_coc_alternative_rewards`.

9. **Patch `cl_opi_vietnam_veterans`** with Robins (1974): the first-year figures by sample, how use and addiction were
   checked (urine tests, interviews), and where they differ from Robins (1993) and why.
10. **Patch `cl_gen_remission`** with Lopez-Quintero et al. (2011, remission): how many people with dependence on each drug
    were in remission over their lives, by drug, and how fast, as survey reports.
11. **`cl_gen_choice_animals`** (file `general`, section 8; pages `general`, `heroin`, `methamphetamine`). "Does an addicted
    animal always choose the drug?" Venniro et al. (2018): what the rats chose when a social reward was offered, how many,
    and what happened when the choice was delayed or punished. Animal findings: say so in the question's answer itself.
    Link `cl_gen_rat_park` and `cl_coc_alternative_rewards` in one sentence each; do not repeat them.
12. **`cl_opi_controlled_use`** (file `heroin`, section 8; pages `heroin`, `general`). "Can people use heroin and keep
    ordinary lives?" Shewan and Dalgarno (2005): who was recruited and how (never in treatment), how long they had used,
    how often, what they reported of health, work and dependence, and what such a sample can and cannot show about everyone
    who uses heroin.

### Writer 851: scare stories and legends (cards of readers 835, 837, 838)

Cards: `fentanyl-and-analogues/sc_moss_2018`, `prescription-opioids/sc_leung_2017`, `cross-cutting/sc_best_1985`,
`cross-cutting/sc_werb_2011`, `methamphetamine/sc_anderson_2010`; older: `sc_moss_2017`, `sc_beletsky_2020`
(`data/study-cards/fentanyl-and-analogues.json`), the cards behind `cl_gen_antidrug_ads` and `cl_gen_dare`.

13. **`cl_fent_touch`**: Moss (2018) is the same position statement as Moss (2017), which the claim already rests on, printed
    again in another journal. Count it once: add an anchor only where the 2018 text says something the 2017 one does not
    (compare them), and say in your report what you found. Write a new myth-or-fact item only if the claim has none.
14. **`cl_opi_porter_jick_letter`** (file `prescription-opioids`, section 10; pages `prescription-opioids`, `general`). "Did
    one short letter make opioids look safe?" Leung et al. (2017): what the 1980 letter reported and about whom (patients in
    hospital), how often it was cited, how, and how often it was cited as evidence that addiction is rare. What the letter
    could and could not show.
15. **`cl_gen_halloween_candy`** (file `general`, section 10; pages `general`). "Do strangers put drugs or poison in Halloween
    candy?" Best and Horiuchi (1985): how many reports they found, how many were confirmed, what the confirmed cases turned
    out to be, and how they collected the reports (newspapers: say what that can miss).
16. **Anti-drug campaigns**: patch `cl_gen_antidrug_ads` (print it first) with Werb et al. (2011, a systematic review of
    campaigns) and Anderson (2010, the Montana Meth Project), or write `cl_gen_scare_campaigns` (file `general`, section 11;
    pages `general`, `methamphetamine`; "Do scary anti-drug ads stop people using drugs?") if the question differs. What
    each found on use and on intentions, and the design behind it.

### Writer 852: ranking drugs by harm (cards of reader 838)

Cards: `cross-cutting/sc_van-amsterdam_2010`, `cross-cutting/sc_lachenmeier_2015` (list the folder for the exact ids);
older: the cards behind `cl_gen_harm_ranking` (`nutt_2010`, `caulkins_2011`).

17. **Patch `cl_gen_harm_ranking`** with van Amsterdam et al. (2010): how the Dutch experts scored, which drugs ranked where,
    how far it agrees with the UK ranking, and the same limits (experts' judgements, not measurements).
18. **`cl_gen_toxicity_margin`** (file `general`, section 6; pages `general`, `alcohol`, `nicotine`, `cocaine`, `heroin`,
    `cannabis`, `mdma`, as the paper's data fit). "Which drugs are most toxic for the amounts people take?" Lachenmeier and
    Rehm (2015): what a margin of exposure is (in plain words), which drugs had the smallest margins, the data behind each
    (animal toxicity figures, estimated intakes), and what the method leaves out (dependence, accidents, mixing).
    Findings only: nothing that reads as a safe amount.

### Writer 853: cannabis, the brain and the mind (cards of readers 839 and 845)

Cards: `cannabis/sc_mokrysz_2016`, `cannabis/sc_weiland_2015`, `cannabis/sc_pacheco-colon_2018`, `cannabis/sc_hart_2001b`
(list the folder for the exact ids); the claims `cl_can_teen_iq`, `cl_can_motivation`, `cl_can_cognition_frequent_use`,
`cl_can_thc_impairment_duration`.

19. **Patch `cl_can_teen_iq`** with Mokrysz et al. (2016): IQ and exam results at 15 against cannabis use in the UK birth
    cohort, before and after accounting for other things (tobacco above all), in numbers.
20. **`cl_can_brain_size`** (file `cannabis`, section 9; pages `cannabis`). "Does weed shrink your brain?" Weiland et al.
    (2015): daily users and non-users, adults and teenagers, with alcohol taken into account: what the scans found, and the
    earlier studies they set out to test.
21. **Patch `cl_can_motivation`** with Pacheco-Colón et al. (2018): what the systematic review found across studies of
    motivation and apathy, and how consistent it was.
22. **Hart et al. (2001)**: what smoked cannabis did to complex thinking in people who smoked it daily, in the laboratory:
    patch the claim that fits (print `cl_can_thc_impairment_duration` and look for others on acute effects) or write
    `cl_can_high_thinking` (file `cannabis`, section 5; pages `cannabis`; "Does being high wreck your thinking?").

### Writer 854: cannabis, psychosis, lungs and the law (cards of readers 839 and 840)

Cards: `cannabis/sc_frisher_2009`, `cannabis/sc_tashkin_2013`, `cannabis/sc_melchior_2019` (list the folder for the exact
ids); the claims `cl_can_schizophrenia_trends`, `cl_can_smoked_lungs`, `cl_can_smoked_cancer`, `cl_can_legal_teens`.

23. **Patch `cl_can_schizophrenia_trends`** with Frisher et al. (2009): diagnoses of schizophrenia and psychoses in UK
    general practice 1996–2005 against the rise in cannabis use, what a model predicted, and what such trends can and
    cannot show.
24. **Lungs**: patch `cl_can_smoked_lungs` and, where it fits, `cl_can_smoked_cancer` with Tashkin (2013): lung function,
    bronchitis, lung cancer, each with its evidence; say where tobacco was accounted for.
25. **Legal cannabis and young people**: patch `cl_can_legal_teens` with Melchior et al. (2019), or write
    `cl_can_legal_young_people` (file `cannabis`, section 10; pages `cannabis`, `general`) if the review covers more than
    the US states: what was found, where, and with what designs.

### Writer 855: psychedelics and mental health, and the ecstasy scare research (cards of readers 840 and 841)

Cards: `cross-cutting/sc_johansen_2015`, `cross-cutting/sc_hendricks_2015`, `cross-cutting/sc_muthukumaraswamy_2021`,
`psilocybin/sc_carbonaro_2016`, `mdma/sc_cole_2014` (list the folders for the exact ids); the claims
`cl_xc_psychedelics_mental_health`, `cl_xc_difficult_how_common`, `cl_mdma_neurotoxicity_contested`,
`cl_mdma_retraction_2002`.

26. **Patch `cl_xc_psychedelics_mental_health`** with Johansen and Krebs (2015) and Hendricks et al. (2015): the US survey
    findings on mental health problems and suicidality among people who had used psychedelics, adjusted for what, and what a
    survey cannot show. Count overlapping samples once (Krebs 2013 and Johansen 2015 use the same survey years: check).
27. **Patch `cl_xc_difficult_how_common`** with Carbonaro et al. (2016): what people reported of their worst bad trip on
    psilocybin mushrooms (an online survey of people who answered an invitation), how many sought help, and how many
    reported lasting problems or lasting benefit.
28. **`cl_xc_trials_blinding`** (file `psilocybin`, substance `psilocybin`, section 12; pages `psilocybin`, `lsd`, `mdma`,
    `dmt-ayahuasca`). "Are psychedelic therapy trials as strong as they look?" Muthukumaraswamy et al. (2021): breaking the
    blind, expectancy, and other ways the trials' results may be overstated, as the paper shows them, with the trials it
    names. Hype tested like scares.
29. **Cole (2014)**: what the review says about how the research behind ecstasy's harms was done and reported (samples, the
    retracted 2002 paper, publication): patch `cl_mdma_neurotoxicity_contested` or `cl_mdma_retraction_2002` where it fits,
    or write `cl_mdma_research_quality` (file `mdma`, section 14; pages `mdma`, `general`; "How good is the research behind
    ecstasy scares?"). An opinion or review: cited for what it argues.

### Writer 856: LSD myths (cards of reader 842)

Cards: `lsd/sc_halpern_2003`, `lsd/sc_dolder_2016`, `lsd/sc_nichols_2018`, `lsd/sc_passie_2008`; the claims
`cl_xc_flashbacks`, `cl_lsd_chromosomes`.

30. **Flashbacks**: patch `cl_xc_flashbacks` with Halpern and Pope (2003) (what "flashbacks" and HPPD mean, how often each is
    reported and from what kind of evidence, and why the figures vary), or write `cl_lsd_flashbacks` (file `lsd`, section 9;
    pages `lsd`, `psilocybin`) if the claim's question differs ("Do LSD flashbacks happen to everyone?").
31. **`cl_lsd_stays_in_body`** (file `lsd`, section 3; pages `lsd`). "Does LSD stay in your spine forever?" Dolder et al.
    (2016): how long LSD was found in the blood after a single dose given in the laboratory, its half-life, and how long
    its effects lasted, in plain words. Findings only: nothing about timing, testing or amounts.
32. **`cl_lsd_body_toxicity`** (file `lsd`, section 6; pages `lsd`). "Is LSD toxic to the body?" Nichols and Grob (2018) and
    Passie et al. (2008): what is known of LSD's physical toxicity in people, on what evidence (case reports of very large
    amounts, trials), and the real risks the papers name. No amounts beyond the study conditions.

### Writer 857: mushrooms, peyote and ayahuasca (cards of reader 843)

Cards: `psilocybin/sc_johnson_2018`, `psilocybin/sc_van-amsterdam_2011`, `mescaline/sc_halpern_2005` (or its folder),
`dmt-ayahuasca/sc_bouso_2012` (list the folders for the exact ids).

33. **`cl_psi_addictive`** (file `psilocybin`, section 8; pages `psilocybin`). "Are magic mushrooms addictive?" Johnson et al.
    (2018): what the review of abuse potential found (animals choosing it or not, people's patterns of use, dependence,
    withdrawal), each with its kind of evidence.
34. **`cl_psi_harms_overall`** (file `psilocybin`, section 6; pages `psilocybin`). "How harmful are magic mushrooms?" van
    Amsterdam et al. (2011): physical, mental and social harms, each with its evidence and its figure; the real risks
    stated plainly (accidents, mistaking other mushrooms, poorly judged situations), as the paper names them.
35. **`cl_mesc_peyote_long_term`** (file `mescaline`, substance `mescaline`, section 9; pages `mescaline`). "Do years of
    peyote use harm the mind?" Halpern et al. (2005): Native American Church members against comparison groups, the tests
    used, what was found, and what such a design can show.
36. **`cl_aya_long_term`** (file `dmt-ayahuasca`, section 9; pages `dmt-ayahuasca`). "Does regular ayahuasca use harm the
    mind?" Bouso et al. (2012): long-term members of ayahuasca churches against comparison groups, at the start and a year
    later; the tests and what was found; and who was studied (religious users in a ritual setting).

### Writer 858: "crack babies", PCP and violence, meth and sleep (cards of readers 835, 844, 845, 847)

Cards: `cocaine/sc_frank_2001`, `cocaine/sc_betancourt_2011`, `cocaine/sc_ackerman_2010`, `pcp/sc_mccarron_1981`,
`methamphetamine/sc_hart_2003` (list the folders for the exact ids); older: `sc_hatsukami_1996`, `sc_rainey_1975`; the
claims `cl_coc_crack_powder`, `cl_pcp_prolonged_psychosis`, `cl_meth_violence`.

37. **`cl_coc_prenatal_exposure`** (file `cocaine`, section 9; pages `cocaine`, `general`). "Were 'crack babies' real?" What
    the systematic review (Frank 2001) found on growth, thinking, language, movement, attention and behaviour once tobacco,
    alcohol, marijuana and the home were accounted for; what the studies of school-age children found, as Ackerman et al.
    (2010) review them; what one cohort found in the teenage years (Betancourt et al. 2011); and how the term arose, where a
    paper says it. Pregnancy and children: findings
    only, as the papers state them; no advice.
38. **`cl_pcp_violence`** (file `pcp`, section 6; pages `pcp`). "Does PCP make people violent or superhuman?" McCarron et
    al. (1981): how many people seen for PCP were violent, in what share, and the other findings it reports; the setting
    (a hospital series) and what it can show. If the paper says nothing about strength, say so plainly. Brecher et al.
    (1988) has no card: do not cite it.
39. **`cl_meth_sleep_deprivation`** (file `methamphetamine`, section 5; pages `methamphetamine`). "What does meth do to
    thinking and mood after a night without sleep?" Hart et al. (2003): the laboratory design, who was studied, what was
    measured and what changed, against a dummy pill. Doses only as the study's conditions.

### Writer 859: needles, supervised sites and naloxone (cards of readers 844 and 845)

Cards: `cross-cutting/sc_wodak_2006`, `cross-cutting/sc_wood_2006b`, `cross-cutting/sc_tse_2022` (list the folder for the
exact ids); the claims `cl_opi_supervised_injection`, `cl_opi_naloxone_programs`.

40. **`cl_gen_needle_programs`** (file `general`, section 11; pages `general`, `heroin`, `cocaine`, `methamphetamine`). "Do
    needle exchanges make people use more drugs?" Wodak and Cooney (2006): HIV and hepatitis outcomes, and drug use, as the
    review states them, with the strength of each line of evidence.
41. **Supervised injection sites and crime**: patch `cl_opi_supervised_injection` with Wood et al. (2006) (crime and public
    order around Vancouver's site, before and after it opened), or write `cl_opi_supervised_injection_crime` (file
    `heroin`, section 11; pages `heroin`, `fentanyl-and-analogues`, `general`; "Do supervised injection sites bring
    crime?") if the claim's question differs.
42. **Does naloxone encourage drug use?** Patch `cl_opi_naloxone_programs` with Tse et al. (2022), or write
    `cl_opi_naloxone_risk_compensation` (file `heroin`, section 11; pages `heroin`, `fentanyl-and-analogues`,
    `prescription-opioids`) if the claim does not answer it: what the systematic review found on drug use and risk after
    naloxone was handed out, and on what designs.

### Writer 860: hangover cures, coffee and the heart, nicotine (cards of readers 846 and 847)

Cards: `alcohol/sc_pittler_2005`, `caffeine/sc_marcus_2023`, `caffeine/sc_kim_2021`, `nicotine/sc_murray_2009`,
`nicotine/sc_hajek_2019` (list the folders for the exact ids); the claims `cl_alc_nac_hangover`,
`cl_alc_water_dehydration`, `cl_caf_coffee_health`, `cl_nic_smoke_or_nicotine`, `cl_nic_vapes_stopping`,
`cl_nic_vapes_stopping_support`.

43. **`cl_alc_hangover_cures`** (file `alcohol`, section 12; pages `alcohol`). "Do hangover cures work?" Pittler et al. (2005):
    how many trials of which remedies, how good they were, what they found. Keep it consistent with `cl_alc_nac_hangover`
    (link it).
44. **`cl_caf_heart_rhythm`** (file `caffeine`, section 6; pages `caffeine`). "Does coffee make your heart skip beats?" The
    randomized trial (Marcus et al. 2023: extra beats from the heart's upper and lower chambers, steps and sleep, on
    coffee days against days without) and the cohort (Kim et al. 2021: irregular heartbeat over the years): each with what
    its design can show.
45. **Does nicotine cause cancer?** Patch `cl_nic_smoke_or_nicotine` with Murray et al. (2009), or write `cl_nic_cancer`
    (file `nicotine`, section 9; pages `nicotine`) if the claim does not answer it: cancer in the Lung Health Study's people
    who used nicotine replacement for years, against those who did not.
46. **E-cigarettes for quitting**: patch `cl_nic_vapes_stopping` with Hajek et al. (2019) if it is not already among its
    anchors (check first); if it is, say so and write nothing for it.

---

## Saving your work

After each file passes its check, commit and push it (other agents work in the same folder: add only your own files):
`cd /home/claude/pharmakon && git add <your files> && git -c user.name="Claude (Anthropic), AI co-editor" -c user.email="noreply@anthropic.com" commit -q -m "Claim writer <N> (pdf-2026-12-03): <what>" -m "Co-Authored-By: <the line for the model you are> <noreply@anthropic.com>" -m "Claude-Session: https://claude.ai/code/session_018eyT8uK1o68qcrMFU7AWHn" && git push -q origin main`
(if refused: `git pull -q --no-rebase --no-edit origin main`, then push again; if the pull is refused because of someone
else's uncommitted files, push again later). Never `git stash`, `git add -A` or `git add .`.

## Final message

Under 200 words: the files written, per claim its certainty in one line, the myth-or-fact items written (how many), and
anything the editor must decide (a page or section an answer calls for; a card or reference record that disagrees with the
PDF).
