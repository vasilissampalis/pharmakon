# Round h36 (18 December 2026, ninth round of the day): notes for the writers

Eighteen new myths and seven patches, thirty papers, every one open access with its full text in PubMed Central (fetched by
`scripts/editor/v65_pmc.py` into the scratch folder `/home/claude/v65-scratch/h36/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The
key of each paper is the first author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the
text folder. Two keys need IDFIX in `todo_papers_1218i.py`: Crossref drops the o-slash of Søvik (`svik_2014` becomes `sovik_2014`), and
`jones_2022` and `jones_2022b` are taken in data/ by other papers of the same team, so Jones, G. M., & Nock, M. K. (2022) is keyed `jones_2022c`.
Crossref dates Rock, K. L., et al. to 2026 (`rock_2026`; PubMed's record says 2025): the reference follows Crossref. The surprise line below is
what each abstract (and, where needed, the paper's own results) states, read on PubMed and in the PMC text in the finder's session; the writer
reads the paper itself. Limits are what a writer must keep in the answer and on every card. Never amounts, doses or how to take anything
(CLAUDE.md): where a paper reports amounts (psilocybin given to mice and in the Parkinson's trial, DMT in the depression trial, methylphenidate in
the brain-disease trials, opioid amounts at the end of life, the alcohol given in the binge study, synthetic cannabinoid concentrations in the
school vapes, metal levels in blood), the answer says "a session", "more", "less" and never gives a number to take; levels measured in blood or
in a seized liquid are not doses but stay off the cards. Records, surveys and models show links, not causes: say "linked to" unless the paper is
a randomised trial (the myths are numbered below as in this list, not as myths.tsv's rows: only myth 17's paper is a randomised, double-blind
trial, and myth 16 pools randomised trials; myth 15 is an open-label pilot without a control group; myth 2 and myth 4 are animal experiments;
myths 9 and 13 rest on case reports and a small series). Subjects with rules of their own: deaths (5, 7, 8, 13, 19, 25: deaths after legal
highs, at the end of life, after overdose, in police custody, a kratom-product death, overdose deaths), suicide (22 reports suicidal thinking
in a survey; its rules hold), children (1: pupils aged 11 to 18, but no child was tested; only seized devices), mixing (none). Each myth fits a
section of `data/site/pages.json` "myths"; the drug pages it bears on follow.

1. **When pupils collapse after vaping at school, is it weed?** cozier_2025 (PMC12426342). Vapes and e-liquids seized by teachers in 27
   English secondary schools, tested in the laboratory: synthetic cannabinoids (lab-made chemicals sold as cannabis, often far stronger and less
   predictable) were found in 17.4% of all samples and at 77.8% of the schools, almost all in refillable devices and bottles; only 1.2% held THC,
   the drug in cannabis; the share of synthetic-cannabinoid vapes was higher in schools with more pupils on free school meals. Limits: seized
   devices, not a random sample of what pupils vape (the paper discusses this bias); no pupil was tested and no collapse was linked to a sample;
   England only. Children: plain, kind words; no blame of pupils; no amounts or concentrations on any card. Section m-stories; pages
   synthetic-cannabinoids, cannabis.
2. **Could magic mushrooms help you live longer?** kato_2025 (PMC12238350). Laboratory study: psilocin (what the body turns psilocybin into)
   extended the lifespan of human skin and lung cells in culture, and aged female mice (roughly 60-65 in human years) given psilocybin once a
   month for ten months survived more often: 80% (24 of 30) against 50% (14 of 28) given a dummy. Limits: mice and cells, one laboratory, one
   sex of mice, ten months of follow-up; not shown in people (a 2026 commentary in the same journal calls it a hypothesis); the hype is tested,
   not sold: no "anti-ageing" claim in people. No amount on any card. Section m-psychedelics; pages psilocybin.
3. **Does cocaine on your fingertips prove you took it?** jang_2020 (PMC7005170). Forensic laboratory study: people who had never used cocaine
   but had touched it carried cocaine and also its breakdown product (benzoylecgonine, long taken as a sign the drug was swallowed or snorted)
   in their fingerprints, and cocaine stayed above background levels for up to 48 hours; only when hands were washed before the print was
   taken did the breakdown product mark people who had actually taken cocaine. Limits: a small validation study by one UK team; it speaks to
   fingerprint tests, not urine, blood or hair tests; it does not say how often such tests are used. Related answer: cl_coc_banknotes (cocaine on
   money). Section m-policy; pages cocaine.
4. **Do only humans and other mammals fall for cocaine?** sovik_2014 (PMC4232840). Honey bee experiments: bees given cocaine came to prefer the
   place where they got it, foraged harder at poor-quality sugar feeders, and showed stronger simple reflexes, as the reward systems of mammals
   do; earlier work (cited in the paper) found that bees on cocaine dance more about food. Coca leaves make cocaine partly as an insect
   poison, yet in bees it acts on the same kind of reward chemistry. Limits: an insect laboratory study; it shows reward-like behaviour, not
   addiction in people; no amounts. Section m-stories; pages cocaine.
5. **Is smoking weed free of toxic metals like lead?** mcgraw_2023 (PMC10467359). US national survey with blood and urine tests (NHANES
   2005-2018, 7,254 adults): people who used only cannabis (no tobacco) had higher cadmium in blood and urine and higher lead in blood than people
   who used neither; the authors suggest the cannabis plant takes up metals from soil and that cannabis is a source of lead and cadmium. Limits:
   cross-sectional, self-reported use, no data on the products used or on legal against illegal cannabis; levels are averages, not poisoning;
   the urine lead difference was not statistically clear. A real harm, stated plainly. Section m-cannabis; pages cannabis.
6. **Did the UK's ban on 'legal highs' cut deaths from them?** deen_2021 (PMC8600590) and rock_2026 (PMC12894293). Deen: UK death records
   (National Programme on Substance Abuse Deaths) three years before and after the Psychoactive Substances Act 2016 banned all new psychoactive
   substances: deaths with such substances found rose from 91 to 202 (222%), against 8% for other drug deaths; afterwards the people who died
   were older and more often from deprived areas, and synthetic cannabinoids and sedatives made up more of them. Rock: 15 years of the same
   records (2007-2022): falls in these deaths matched China's controls on making the chemicals more closely than UK laws; after China's 2021
   ban on whole families of synthetic cannabinoids they almost vanished from UK deaths in 2022. Limits: deaths with a substance detected, not
   always caused by it; counting may have improved; the ban may have cut use among young and better-off people (Deen says so); Rock links
   timings, not causes. Deaths' rules. Section m-policy; pages synthetic-cannabinoids, synthetic-cathinones, general.
7. **Does cannabis stop cancer immunotherapy from working?** piper_2024 (PMC11011043). Reanalysis of two Israeli observational studies (Bar-Sela
   and colleagues; retrospective, 140 patients, and prospective, 102) that reported lower response to immunotherapy among patients who used
   cannabis and have been cited over 200 times, including by guidelines: only one of 22 p-values in the prospective report could be verified,
   percentages were miscalculated, and cannabis users were younger, which the first report did not say; the authors conclude the reports
   should be viewed cautiously and call for larger studies. Limits: the interaction may still exist (the mechanism is plausible, the authors
   say); the answer neither clears cannabis nor repeats the scare; it says what is and is not known; patients should talk with their cancer
   team. Section m-cannabis; pages cannabis.
8. **Does morphine at the end of life speed up death?** sathornviriyapong_2016 (PMC5117570). Records of 317 people with advanced cancer in a
   palliative care programme at a Bangkok hospital (2013-2015): higher and lower amounts of opioids were not linked to how long people lived;
   palliative care visits were linked to longer survival. The paper's starting point: the fear that opioids hasten death keeps doctors from
   relieving pain. Limits: one hospital, retrospective, mostly modest amounts, observational; no amount on any card (say "higher" and
   "lower"). Deaths' rules: plain, kind words. Section m-opioids; pages prescription-opioids, heroin.
9. **Is the heart damage from meth permanent?** bhatia_2021 (PMC8842989). Records of heart failure linked to methamphetamine at a US centre: in
   28 people whose hearts pumped weakly, those who stopped using methamphetamine improved their pumping (ejection fraction up by about 11 points)
   and had fewer heart failure admissions than those who kept using; in 28 people with the other kind of heart failure (stiff heart, normal
   pumping) no clear improvement was seen. Limits: small, retrospective, one health system; who stopped was not random; the harm is real and
   stays at the top. Section m-stimulants; pages methamphetamine.
10. **Once someone survives an overdose, is the harm over?** todaro_2023 (PMC10626561) and mokhtarinejad_2021 (PMC8271270). Todaro: brain scans
   of 49 people with opioid use disorder at the US National Institutes of Health: the 17 who had survived an opioid overdose had a smaller left
   hippocampus (the brain's memory hub) than the 32 who had not; case reports describe sudden memory loss after overdose. Mokhtarinejad: hearing
   tests of 95 people treated for illicit drug overdose in a Tehran hospital and 44 healthy people: sensorineural hearing loss in 15.8% against
   2.3%, in 21.7% of those who had overdosed on opioids. Limits: both small and cross-sectional; brain differences may partly come before the
   overdose; one Iranian hospital (opium, methadone and tramadol are common there); what helps: calling for help fast, naloxone. Overdose
   and deaths' rules: no detail of dying. Section m-opioids; pages heroin, fentanyl-and-analogues, prescription-opioids.
11. **Does drug rehab offer the treatment that works best for opioid addiction?** carroll_2024 (PMC11527574). Callers posing as uninsured people
   who use heroin phoned every residential addiction service they could find in North Carolina (66 reached): only 7 (10.6%) offered methadone
   or buprenorphine on site and 9 more allowed it from an outside prescriber, although these are the only treatments shown to cut overdose
   deaths; staff at half the services made discouraging or stigmatising remarks about them ("swapping one addiction for another"). Limits: one
   state, one point in time, phone answers rather than records; leans on cl_opi_maintenance_works and cl_opi_detox_vs_medication_deaths.
   Section m-addiction; pages methadone-buprenorphine, heroin.
12. **Is weed a good treatment for glaucoma?** joshi_2024 (PMC11521503). Review of studies since the 1970s: cannabinoids do lower eye pressure, but
   only for a few hours, there is no good way to deliver them to the eye, and side effects follow; the evidence is inadequate to recommend them
   for routine treatment. Limits: a narrative review; it does not say cannabis harms eyes; patients keep their prescribed treatment. Related
   answer: cl_can_med_other_conditions (glaucoma among the conditions without good evidence). Section m-cannabis; pages cannabis.
13. **Did banning smoking in pubs and workplaces cut heart attacks?** lightwood_2009 (PMC2967202). Meta-analysis of studies from North America
   and Europe: hospital admissions for heart attack fell after strong smoke-free laws, by about 17% after a year (pooled rate ratio 0.83), and
   the fall grew with time; the size fits the known risk of second-hand smoke. Limits: natural experiments, not trials; studies differed;
   other changes at the same time cannot be ruled out; a comment accompanies it in the journal. Related answer: cl_nic_smokefree_small_bars (bars'
   jobs). Section m-policy; pages nicotine.
14. **Can laughing gas cause blood clots?** doukhi_2025 (PMC11870820) and valladares_2025 (PMC12640767). Doukhi: two people at a French
   reference centre with clots in the veins of the brain after regular nitrous oxide use, and ten more from the literature; most used it
   often, nine of the twelve had raised homocysteine (nitrous oxide disables vitamin B12, and homocysteine builds up), seven had other risk
   factors; most recovered with blood thinners and stopping, one had a second clot after using again. Valladares: a 31-year-old man with a
   large clot in the lungs and a leg clot during ongoing use, with low B12 and high homocysteine. Limits: case reports; they cannot show how
   common clots are or prove cause (both papers say so); the nerve-damage answer cl_n2o_nerve_damage stays. Section m-everyday; pages
   nitrous-oxide.
15. **Is a magic mushroom trip too risky for people with Parkinson's?** bradley_2025 (PMC12170852). Open-label pilot in 12 people with mild to
   moderate Parkinson's disease and depression or anxiety, two psilocybin sessions with therapy (people with neurodegenerative disease had been
   kept out of trials for safety): no serious adverse events, no worsening of Parkinson's symptoms; mood, non-motor and some motor symptoms and
   some thinking tasks improved. Limits: no control group, tiny, carefully screened, a research clinic; anxiety, nausea and raised blood
   pressure were common; no amount on any card. Section m-psychedelics; pages psilocybin.
16. **Is Ritalin only a medicine for children with ADHD?** park_2025 (PMC12438567). Systematic review and meta-analysis of 33 randomised trials
   (1,369 people) of methylphenidate in brain injury, stroke, Parkinson's, Alzheimer's and other dementias and multiple sclerosis: it improved
   attention (most after brain injury), daily activities after stroke and in Alzheimer's, apathy in Alzheimer's, and depression in Parkinson's,
   stroke and brain injury; no effect on overall thinking, fatigue or quality of life. Limits: small trials of mixed quality; short follow-up;
   effects modest; side effects are in the paper and stay; no amounts. Section m-stimulants; pages methylphenidate, amphetamine.
17. **Can a short DMT trip ease depression?** erritzoe_2026 (PMC12920121). Phase IIa randomised, double-blind, placebo-controlled trial in 34
   adults with moderate to severe depression: one session of DMT given into a vein over ten minutes, with therapeutic support, lowered
   depression scores more than a dummy two weeks later (about 7 points on a 60-point scale); in the open phase that followed the effect lasted
   up to three months; side effects mostly mild (pain where it was given, nausea, short-lived anxiety), none serious. Limits: small, short
   blinded phase, people may guess what they got (cl_xc_trials_blinding), given in a clinic with support; a drug company sponsored it (the
   writer reads the declarations); no amount on any card. Section m-psychedelics; pages dmt-ayahuasca.
18. **Is 'excited delirium' a real medical condition?** (patch to cl_gen_deaths_excited_delirium, which stands on no myth list yet: add it to
   m-policy) walsh_2023 (PMC10047747) and fritz_2024 (PMC11214108). Walsh: analysis of the 2009 emergency-medicine report that defined
   'excited delirium': its criteria (unusual strength, not feeling pain, bizarre behaviour) rest on old racial stereotypes and the label has been
   given more often to Black people; the authors ask emergency medicine to drop it. Fritz: US statewide ambulance protocols: after medical
   bodies condemned the term (from 2020), 43.8% of state protocols still used it in 2024, fewer among recently updated ones. Limits: Walsh is an
   analysis of language, not a count of deaths; Fritz is a short research letter on documents; deaths in custody: deaths' rules, no names.
   Section m-policy; pages general, cocaine, methamphetamine.
19. **Is sniffing gas or aerosols a harmless cheap high?** (patch to cl_inh_sudden_collapse) tucci_2017 (PMC5977397). Case of a 28-year-old US man
   whose bones grew abnormally dense and deformed, with pain and stiff joints, after two years of sniffing a computer duster spray containing
   difluoroethane: blood, urine and bone fluoride were high (skeletal fluorosis); the authors say the practice seems widespread among young
   people and more cases may exist. Limits: one case; the answer's sudden-death facts stay first. Section m-everyday; pages
   alkyl-nitrites-and-inhalants.
20. **Is kratom just a pure, natural leaf powder?** (patch to cl_kra_product_contamination) schwensohn_2022 (PMC10961741) and rodda_2026
   (PMC13804097). Schwensohn: CDC and state investigation, 2017-2018: kratom contaminated with Salmonella made 199 people ill in 41 states, 54 of
   them in hospital, the first outbreak traced to kratom; products were recalled. Rodda: a death in San Francisco in 2026 involving a
   semi-synthetic opioid made from a kratom alkaloid, from tablets labelled as cat's claw, a different herb. Limits: one outbreak; one death
   (deaths' rules); neither is about kratom leaf itself. Section m-everyday; pages kratom.
21. **Is weekend heavy drinking fine if you don't drink during the week?** (patch to cl_alc_heart_heavy_days) bala_2014 (PMC4020790). Laboratory
   study in healthy adults: a single binge raised bacterial toxins (endotoxin) and bacterial DNA from the gut in the blood within 30 minutes,
   more in women, with signs of inflammation and immune disturbance lasting longer; levels returned to baseline by the next day. Limits: small,
   one laboratory, short-term markers, not disease; no amount on any card. Section m-everyday; pages alcohol.
22. **Does MDMA cause 'Suicide Tuesday' or lasting depression?** (patch to cl_mdma_lasting_depression) jones_2022c (PMC9551032). US household survey
   (NSDUH 2008-2019, 484,732 adults): among White adults, having ever used MDMA or psilocybin went with lower odds of recent psychological
   distress and of suicidal thinking and planning; among racial and ethnic minority groups the links were far fewer. Limits: cross-sectional,
   self-report, cannot show cause; the race finding stays in the answer. Suicide's rules (where to get help). Section m-stimulants; pages mdma,
   psilocybin.
23. **Do people who have taken ecstasy end up socially withdrawn?** (patch to cl_mdma_social_functioning) wunderli_2018 (PMC5888715). Zurich
   study of 38 regular but abstinent MDMA users (use checked by hair tests) and 56 people who had never used it: the users were better at
   reading others' thoughts and feelings (cognitive empathy) and less self-serving in money games; but among users, more MDMA in hair went with
   lower cognitive empathy. Limits: small, cross-sectional; the authors suggest empathic people may be drawn to MDMA; the dose-linked harm stays.
   Section m-stimulants; pages mdma.
24. **Does weed help you sleep better?** (patch to cl_can_sleep_midlife_actigraphy) xu_2025 (PMC12448000). American Time Use Survey 2003-2021
   (175,493 adults aged 18-65): recreational cannabis laws were linked to about 5 minutes less sleep a night and falling asleep about 7 minutes
   later; medical cannabis laws were not linked to sleep. Limits: a policy study of whole populations, not of people who use cannabis; small
   effects; cannot show cause. Section m-cannabis; pages cannabis.
25. **Does forcing people into drug treatment work?** (patch to cl_gen_compulsory_treatment) cochran_2024 (PMC10869443). US death records
   2010-2021: opioid overdose death rates did not differ between states with and without civil commitment laws for substance use before 2020,
   and were higher in states with such laws in 2020-2021. Limits: a simple comparison of state averages (t-tests and analysis of variance), no
   control for other differences; states may have passed laws because deaths were high (the authors say so). Deaths' rules. Section
   m-policy; pages general, heroin.

## For the editor

- Crossref's APA strings carry oddities a writer should not copy into prose: walsh_2023 lists "Agboola, I." twice; rodda_2026's title reads
  "Notes from the field : Death involving..." (a space before the colon, from the italic in Crossref's title); no override was made, as none has a
  cited source yet.
- Patches: myths 18-25. cl_gen_deaths_excited_delirium (myth 18) is on no myth list; its question is new to the page. Myth 11 leans on
  cl_opi_maintenance_works; myth 12 on cl_can_med_other_conditions; myth 13 on cl_nic_smokefree_small_bars.
- Three DOIs appear in data/ only as candidates in the machine lane's finder files, never as an answer's source: jones_2022c (data/auto/live.json,
  data/auto/papers/w_a0029.json), doukhi_2025 (w_g0125.json, w_g0130.json), wunderli_2018 (w_0008.json).
- This round has eighteen new myths and seven patches (25 rows of questions), short of the 25 to 30 new myths asked: ten good candidates had
  no body text in PMC (see below), and many other subjects (MDMA, ketamine, GHB) are already answered on the site.
- Search helper: `scripts/editor/pm_find.py` (PubMed with "pubmed pmc"[sb], each DOI flagged where it already stands in data/; `--abs` prints
  abstracts to the terminal, nothing is kept).

## Left out after reading

- No body text in PMC (v65_pmc.py: "no body text in the PMC record"): ADHD medicines and lower deaths (Li 2024, JAMA), the cannabis and
  nivolumab study itself (Taha 2019, The Oncologist; its reanalysis piper_2024 stays), opioid escalation at the end of life (Abraham 2021),
  rehab programmes offering buprenorphine (Beetham 2020, JAMA), LSD for generalised anxiety (Robison 2025, JAMA), bees dancing on cocaine
  (Barron 2009), nitazene naloxone review (Berger 2025), benzodiazepines ranked most effective for panic disorder (Guaiana 2023, Cochrane),
  methylphenidate for apathy in Alzheimer's (Mintzer 2021; park_2025 stays), hyperalgesia after opioid use disorder (Trøstheim 2024).
- Already in data/ or on the site: xylazine overdoses milder (Love 2023), GLP-1 drugs and overdoses (Qeadan 2025), kratom deaths (Olsen 2019),
  MDMA and methamphetamine connectedness (Molla 2023), ADHD medicines and hospital stays (Ermis 2026), loperamide and the heart, octopus and
  MDMA, excited delirium and restraint (de Boer, Freeman), cocaine in river shrimp, coca deforestation, police seizures without arrest.
- Not a clean surprise, contested or too thin: nitazene overdoses and naloxone (Amaducci 2023: more naloxone given; a naloxone-amount
  question), MDMA memory in users (mdma_memory stands), household methamphetamine residue (Kuhn 2019, Wright 2020: uncertain either way),
  benzodiazepine long-term symptoms surveys (Ritvo 2023 carries a 2026 editorial note; Huff 2023 the same team), a letter on chemical restraint
  in custody (Gomez 2026, a letter), GLP-1 drugs in veterans (Kennedy 2026, mixed), ketamine dependence case reports (Talbot 2019), cannabis and
  memory complaints in older adults (Mulhauser 2023: harm expected), codeine for cough (Marko 2026: inconsistent), public views of
  decriminalisation in British Columbia (Imtiaz 2025).

## Writer shares (nine, two to four myths each, balanced by reading load in characters of PMC text)

- Share 1 (about 104k): myths 6 (deen_2021, rock_2026), 21 (bala_2014, patch).
- Share 2 (about 97k): myths 5 (mcgraw_2023), 17 (erritzoe_2026).
- Share 3 (about 92k): myths 16 (park_2025), 23 (wunderli_2018, patch).
- Share 4 (about 102k): myths 15 (bradley_2025), 18 (walsh_2023, fritz_2024, patch), 2 (kato_2025).
- Share 5 (about 101k): myths 10 (todaro_2023, mokhtarinejad_2021), 7 (piper_2024), 3 (jang_2020).
- Share 6 (about 100k): myths 14 (doukhi_2025, valladares_2025), 22 (jones_2022c, patch), 9 (bhatia_2021).
- Share 7 (about 102k): myths 11 (carroll_2024), 1 (cozier_2025), 8 (sathornviriyapong_2016).
- Share 8 (about 90k): myths 20 (schwensohn_2022, rodda_2026, patch), 25 (cochran_2024, patch), 4 (sovik_2014).
- Share 9 (about 108k): myths 13 (lightwood_2009), 12 (joshi_2024), 24 (xu_2025, patch), 19 (tucci_2017, patch).
