# Round h33, 18 December 2026 (sixth round of the day): notes for the writers

Twenty-five new myths and one patch, thirty-one papers, every one open access with its full text in PubMed Central (fetched by
`scripts/editor/v65_pmc.py` into the scratch folder `/home/claude/v65-scratch/h33/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The
key of each paper is the first author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the
text folder (`dabbs_2017` is d'Abbs, `huedomedina_2012` Huedo-Medina, `chunghall_2022` and `chunghall_2024` Chung-Hall; Crossref's ids drop only
the punctuation, so `todo_papers_1218f.py` adds nothing to IDFIX). No key here is taken in data/ by another paper; `shao_2026` stands in the
machine lane's source list of au_w_g0068 ("What is betel nut (areca nut) like, and how risky is it?", status none: no answer was published), the
same paper. The surprise line below is what each abstract (and, where needed, the paper's own results) states, read on PubMed and in the PMC
text in the finder's session; the writer reads the paper itself. Limits are what a writer must keep in the answer and on every card. Never
amounts, doses or how to take anything (CLAUDE.md): where a paper reports amounts (THC and CBD in the vaporiser, nicotine per gram of tobacco,
caffeine a day, opioid milligrams, blood alcohol limits, metal and drug concentrations, ethanol in food), the answer says "a small amount",
"more", "less", "a lower legal limit" and never gives a number to take. Records, surveys and models show links, not causes: say "linked to"
unless the paper is a randomised trial. Subjects with rules of their own: suicide (17), deaths (13, 14, 15, 26), children (24). Each myth fits a
section of `data/site/pages.json` "myths"; the drug pages it bears on follow.

1. **Does the CBD in weed protect you from THC's paranoia and memory blanks?** englund_2023, PMC10156730. Randomised, double-blind, crossover
   trial, 46 healthy adults who used cannabis infrequently: vaporised THC with no CBD or with CBD in the ratios most common in
   medical and recreational products. THC impaired delayed recall and brought on psychosis-like symptoms, and NO amount of CBD tested changed
   either, nor any other cognitive, psychotic, pleasant or bodily effect. Limits: single sessions in the lab, infrequent users, inhaled; higher
   CBD ratios than tested, or CBD taken separately, were not studied. A comment appeared (Neuropsychopharmacology 2023;48:850), not a correction.
   No ratio or amount on any card. Section m-cannabis; pages cannabis.
2. **When a pain patient seems hooked on opioids, is it really 'pseudoaddiction' from too little medicine?** greene_2015, PMC4628053. Review
   of every Medline article using the term to 2014: 224 articles discussed "pseudoaddiction" (coined in 1989), and NONE tested
   or confirmed it; of 18 that argued for or against it, 12 were proponents, including all 4 that acknowledged drug-company funding, while
   the 6 that questioned it had no such funding; it was used to justify more opioids for patients who looked addicted. Limits: a review of
   the literature by two authors, one database; it shows absence of evidence, not that undertreated pain never exists. Section m-opioids;
   pages prescription-opioids, general.
3. **Is heated tobacco (IQOS) much safer than smoking cigarettes?** glantz_2018, PMC6202159. Analysis of Philip Morris International's own
   human studies submitted to the US FDA: in American adults, 23 of 24 biomarkers of potential harm showed NO detectable difference between
   IQOS users and cigarette smokers; in Japan, 10 of 13. Lower levels of some toxins did not show up as lower harm in the body. Limits: a
   re-analysis by one author (a tobacco-control researcher) of short industry studies; biomarkers, not disease. Section m-everyday; pages
   nicotine.
4. **Does a lower drink-drive limit cut road crashes?** haghpanahan_2019, PMC6346081. Natural experiment: Scotland lowered its legal limit for
   drivers on 5 December 2014, England and Wales did not; police records of road accidents 2013-2016: NO change in Scotland's weekly accident
   rate (rate ratio 1.01), with a small fall in alcohol sold in bars. The authors note that no extra police enforcement or random breath testing came with it.
   Limits: two years after, police-recorded accidents; the result does not say lower limits never work elsewhere. No limit figures on cards.
   A comment appeared (Lancet 2019;393:297). Section m-policy; pages alcohol.
5. **Do sleeping pills like Ambien (zolpidem) give you a lot more sleep?** huedomedina_2012, PMC3544552. Meta-analysis of the trials submitted
   to the US FDA to approve the Z-drugs (13 trials, 4,378 adults): people fell asleep about 22 minutes sooner than on dummy pills, and the
   dummy pills' own effect was about half of the drug's; other sleep outcomes were too thinly reported to judge. Limits: approval trials only,
   short; says nothing of harms (the site's answer "Are sleeping pills harmless?", cl_benzo_hypnotic_mortality, covers those). A comment
   appeared (BMJ 2013;346:e8699). Section m-everyday; pages benzodiazepines.
6. **Does your morning coffee ease caffeine withdrawal only because of the caffeine in it?** mills_2017, PMC5566379. Experiment in Sydney, 93
   regular coffee drinkers off caffeine for a day, then all given decaf: those TOLD it was caffeinated reported a bigger drop in withdrawal
   symptoms than those told the truth; a fake "withdrawal gene" result changed nothing. Limits: one lab study, self-reported symptoms, one
   cup; caffeine withdrawal itself is real (the site's answer says so). No caffeine amounts on cards. Section m-everyday; pages caffeine.
7. **Would cigarettes with almost no nicotine just make smokers smoke more?** donny_2015, PMC4642683. Randomised double-blind trial at 10 US
   sites, 840 smokers not planning to quit, 6 weeks of free cigarettes: those given very-low-nicotine cigarettes smoked FEWER a day (about 15
   to 16 against 21 to 22), were less dependent and craved less, with no sign of smoking harder to make up for it. Limits: six weeks; other
   nicotine sources were not barred; no nicotine figures on cards. Comments and letters appeared (NEJM 2015-2016), no correction. Section
   m-policy; pages nicotine.
8. **Did plain cigarette packs just push smokers to the black market?** scollo_2015, PMC4401342. Continuous national telephone surveys of
   8,679 Australian smokers from 6 months before to 15 months after plain packaging, which the tobacco industry predicted would boost illicit
   tobacco: NO increase in cheap 'white' brands, in deeply discounted packs, in buying from informal sellers or in unbranded 'chop-chop'
   (about 3% throughout). Limits: self-report; cannot measure the total illicit market. Section m-policy; pages nicotine.
9. **Would banning menthol cigarettes just send smokers to the black market?** chunghall_2022, PMC8490485; chunghall_2024, PMC10336976. Canada's
   provincial menthol bans, 2016-2018 surveys of 1,236 smokers: 21.5% of menthol smokers quit; menthol smokers were more likely than others to
   try to quit and to stay quit; buying illicit cigarettes from First Nations reserves did NOT rise (and most who still said they smoked
   menthol were in fact smoking a non-menthol brand). Limits: survey, 138 menthol smokers, two years; most menthol smokers switched brands.
   Section m-policy; pages nicotine.
10. **Will people given a new liver after alcohol-related liver failure just drink again?** marot_2018, PMC5764315. Meta-analysis of 11 studies
   of liver transplants for alcoholic hepatitis, which challenges the usual rule of six months without drinking before a transplant: with careful selection, 14% of patients with
   severe disease drank again, no more than people transplanted for alcohol-related cirrhosis after the usual wait; 85% were alive at six
   months. Limits: few, mostly observational studies, highly selected patients, varied definitions of relapse. Section m-addiction; pages
   alcohol.
11. **Is petrol sniffing in remote communities impossible to stop?** dabbs_2017, PMC5561594. Independent evaluation in 41 remote Indigenous
   Australian communities, 2010-2014: in 15 communities that stocked subsidised low-aromatic fuel (made to deter sniffing) since 2005-06, the
   median rate of petrol sniffing fell 96%; rates were lower where the fuel was sold. Limits: community counts by informants; anecdotes of
   more cannabis use, which the authors say began before the fuel; services improved over the same years. Person-first language; no
   community named as a problem. Section m-policy; pages alkyl-nitrites-and-inhalants.
12. **Do psychedelics and ketamine make the brain grow new connections in people?** calder_2025, PMC11753367; johansen_2026, PMC13650139. Calder:
   pre-registered meta-analysis of 29 human studies of ketamine, esketamine, LSD, psilocybin, ayahuasca, DMT, MDMA and others: NO rise in
   blood BDNF, the growth-factor marker used as proof of "neuroplasticity" (better-run studies found smaller effects). Johansen: PET scans of
   15 healthy volunteers a week after one psilocybin session: no significant rise in synaptic density overall; those dosed in a calm room
   (not a scanner) had more mystical experiences and somewhat larger rises. Limits: blood BDNF may be a poor marker; Johansen is small; animal
   and cell findings stand; no dose on cards. Section m-psychedelics; pages psilocybin, lsd, dmt-ayahuasca, ketamine, mdma.
13. **Does a minimum price for alcohol only punish poorer drinkers without saving lives?** wyper_2023, PMC10154457. Controlled interrupted time
   series, Scotland against England, 32 months after minimum unit pricing (May 2018): deaths wholly caused by alcohol fell 13.4% (mostly
   alcoholic liver disease) and hospital stays 4.1% (not significant), with the biggest falls in the four most deprived tenths of the
   population. Limits: observational, some COVID months; no price figures on cards. Comments appeared (Lancet 2023; Gastroenterology 2023).
   Deaths: stated as counts of deaths averted, no blame. The DOI stands in data/doi-index.json (an old planning list), not cited. Section
   m-policy; pages alcohol.
14. **Can drinking alcohol protect you from a virus like COVID-19?** aghababaeian_2020, PMC7368655. A short report in the journal Alcohol: after
   a rumour in Iran that drinking alcohol prevents or cures COVID-19, illicit drinks containing methanol poisoned more than 3,000 people
   between 7 March and 8 April 2020, by official reports the paper cites, and 471 deaths were linked to it. Limits: a short report built on
   official and news figures; counts early in the outbreak. Deaths: state the finding plainly; alcohol prohibition in Iran is context, not
   blame. Section m-stories; pages alcohol.
15. **Is hand sanitiser just ordinary alcohol in a different bottle?** yip_2020, PMC7440116. CDC report (MMWR), Arizona and New Mexico, May-June
   2020: 15 adults who swallowed imported alcohol-based hand sanitisers that contained methanol: 4 died, 3 were left with impaired vision and 6
   had seizures; the FDA had warned against those products. Limits: 15 cases; the report notes that people with alcohol use disorder may swallow such products in place of
   drinks, and several patients were American Indian or Alaska Native: person-first, no group blamed. No how-to of any kind. Section m-stories; pages alcohol.
16. **Now that naloxone (Narcan) is sold over the counter, can you just buy it at any pharmacy?** eldridge_2026, PMC13379737; marley_2024,
   PMC11282446. Eldridge: secret-shopper calls to 1,108 US retail pharmacies in 2024, a year after FDA approval for over-the-counter sale: only
   61.4% offered naloxone the same day without a prescription; chains and pharmacies in whiter areas were more likely to. Marley: 192 North
   Carolina pharmacies before and after: same-day availability rose only from 42.2% to 57.8%. Limits: phone calls, US only; prices on cards
   only if the writer judges them needed (they are not amounts of a drug). Section m-opioids; pages fentanyl-and-analogues, heroin,
   prescription-opioids.
17. **Does the quit-smoking pill varenicline (Chantix) make people depressed or suicidal?** thomas_2015, PMC4357491. Meta-analysis of 39
   placebo-controlled trials, 10,761 people: NO rise in suicide or attempts, suicidal thoughts, depression, irritability or aggression with
   varenicline; more sleep problems, insomnia and abnormal dreams, and LESS anxiety. No difference by psychiatric history or by who paid for
   the trial. Limits: trials exclude some people at high risk, and suicide is rare (wide interval); the US warning was later removed (not in
   this paper: no such claim on cards). Suicide: state the finding, no advice; the emergency numbers line stands. Section m-everyday; pages
   nicotine.
18. **Do people who use weed need fewer strong painkillers after an injury or an operation?** salottolo_2018, PMC6007004; volaski_2026,
   PMC13400010. Salottolo: 261 car-crash patients at four US trauma centres: people who used cannabis (and no other drugs) were given MORE
   opioid painkiller in hospital and reported more pain than non-users. Volaski: 259 adults after ankle-fracture surgery in New York: people
   who used cannabis stayed on opioid prescriptions somewhat longer, with no difference in pain scores or complications. Limits: both
   observational, self-reported use, small; Salottolo a pilot. No opioid amounts on cards. Section m-cannabis; pages cannabis,
   prescription-opioids.
19. **Would a cancer warning on alcohol bottles make any difference?** hobin_2020, PMC7201213. Real-world quasi-experiment in Yukon, Canada:
   cancer warning labels went on bottles in one liquor store and were stopped after ONE month under pressure from national alcohol producers;
   even so, two and six months later drinkers there were far more likely to recall the cancer warning than at the comparison site;
   knowledge that alcohol causes cancer rose only a little more than at the comparison site (not significant). Limits: one store, the label stopped early; recall is not drinking less. The industry's role is a fact
   stated in the paper; no motive beyond it. Section m-policy; pages alcohol.
20. **Is there no medicine that helps people stop drinking?** bach_2025, PMC12213011; qeadan_2021, PMC8394149. Bach: Swedish registers, 93,727
   people with a first diagnosis of alcohol use disorder, 2009-2019: periods on naltrexone or disulfiram went with about 20% fewer
   alcohol-related hospital stays (acamprosate and nalmefene: no clear link). Qeadan: US treatment admissions for alcohol only: naltrexone was
   used in 0.49% in 2000 and still only 1.64% in 2018. Limits: Bach observational (within-person periods); Qeadan counts admissions, not
   prescriptions outside treatment centres. Never how to take any of them. The site's checked answers on these medicines (cl_alc_naltrexone,
   cl_alc_acamprosate, cl_alc_aud_other_medicines) have no myth question; the answer links to them. Section m-addiction; pages alcohol.
21. **Is chewing betel nut (areca nut) just a harmless tradition?** shao_2026, PMC12923706. Review: betel nut is the fourth most used
   psychoactive substance in the world, mainly in the Asia-Pacific; chewing it is linked to oral cancer, heart disease and metabolic syndrome,
   and its main compound, arecoline, is addictive through the same brain systems as other drugs. Limits: a narrative review; figures it
   repeats are second-hand; respect for the cultures where it is chewed. It answers a question people ask (w_g0068). Section m-everyday;
   pages general.
22. **Is kratom just a pure, natural leaf powder?** prozialeck_2020, PMC7432033. Eight kratom products bought legally in head shops near
   Chicago: all held kratom's alkaloid in very different amounts; 7 held nickel, lead and chromium at significant levels and 6 held bacteria
   or fungi (none Salmonella). Limits: eight products, one area; no measure of harm in people. No alkaloid or metal figures on cards.
   Section m-everyday; pages kratom.
23. **Do the medicines and drugs people take simply vanish once they reach the rivers?** wilkinson_2022, PMC8872717. Samples from 1,052 sites on
   258 rivers in 104 countries: at 25.7% of sites at least one medicine was above the level considered safe for water life or of concern for
   antibiotic resistance; caffeine, nicotine, paracetamol and cotinine were found on every continent; the worst pollution was in low and
   middle income countries. Limits: one sampling campaign, 61 compounds; risk thresholds, not observed harm. Animals and the environment.
   Section m-everyday; pages general, caffeine, nicotine.
24. **Is there alcohol only in things labelled as alcoholic?** gorgus_2016, PMC5421578. German market: orange, apple and grape juice and packed
   bakery products held small amounts of alcohol; in a modelled day of a 6-year-old's ordinary food, alcohol intake was above a level at which
   warnings are asked for herbal medicines. Limits: a model from food surveys; says nothing of harm. Children: state the finding, no advice,
   no amounts. Section m-everyday; pages alcohol.
25. **When police steer people caught with drugs away from court, is everyone treated the same?** mills_2026, PMC13481990. 32,758 drug-possession
   incidents in 15 police forces in England (38% of the population): Black suspects were a quarter less likely than White suspects to be
   offered diversion (odds ratio 0.75), Asian suspects more likely; Black suspects were not significantly more likely to get a criminal
   sanction. Limits: police records, missing data imputed; officers' reasons unknown. Section m-policy; pages general, cannabis.
26. Patch to cl_gen_incarceration_overdose_deaths (**Does locking people up protect them from drugs?**). kajeepeta_2021, PMC8054445. 1,094 US
   counties, 1987-2017: within a county, a rise in the jail incarceration rate went with more deaths from substance use (2.6% more for each
   extra person per 1,000 jailed, a year later) and from suicide, infectious and other diseases, after crime, poverty and other factors. It
   adds the community to the answer's individual finding. Limits: county-level, observational. Deaths and suicide: state the finding.
   Section m-policy (the answer is listed there already); pages general.

## Corrections and retractions

- None retracted, none corrected, none with an expression of concern: Crossref (data/auto/papers/crossref-myths-1218f.json, 31 of 31 answered,
  no update) and PubMed (CommentsCorrections read for every PMID: comments only, on Englund, Haghpanahan, Donny, Huedo-Medina, Wyper, Thomas).

## Where the DOIs stand in data/

- None is cited in data/references or data/claims. Wyper 2023 and Englund 2023 stand in data/doi-index.json (an old planning list) and the
  access lists; Huedo-Medina 2012 and Mills 2017 stand only in the access lists (data/access, access-openalex-2026-10-16); Shao 2026 stands in the
  machine lane's sources for au_w_g0068 and au_w_g0070 (no answer published).

## Left out after reading

- Myth already answered on the site: excited delirium (cl_gen_deaths_excited_delirium), psilocybin and personality (openness, on site), 'God
  encounter' surveys and atheists (cl_aya_dmt_entities), esketamine's evidence (cl_ket_esketamine; Gastaldon 2019), flavoured-vape bans, sugar
  and cocaine in rats, catnip and mosquitoes, psychedelics and heart and metabolic health, harsh cocaine sentences (2018 BMC paper).
- Not a clean surprise, or too weak: truck drivers and amphetamines (Girotto 2014; prevalence 0.2-82.5%), endocarditis surgery in people who
  inject (Rodger 2019: survival lower, as feared), methamphetamine residue in homes (Kuhn 2019, Wright 2021; uncertain, an author with a
  commercial interest), microdosing and heart valves (Rouaud 2024 warns, Effinger 2025 in mice finds nothing; and doses), Captagon reviews (no
  test of the 'jihadi drug' story), MDMA with autistic adults (Danforth 2018; a pilot of 12), cough medicines and placebo (Eccles 2020, a
  narrative review), prescribed alternative stimulants (dose-focused), kava (no clean review read), the Sonoran toad's diet (no myth).
- Not in PMC's open-access set, or no body text: Larochelle 2016 and 2018 (opioids after overdose), D'Onofrio 2015 (buprenorphine in the
  emergency room), Petticrew 2018 (industry and cancer), Zhao 2020 (Yukon sales), Erland 2017 and Cohen 2023 (melatonin content; Cohen's PMC
  record holds no body), Tan and Glantz 2012 (smoke-free laws and heart attacks), Bent 2006 (valerian), Lindson-Hawley 2016 (quitting
  abruptly), Tardelli 2020 and Nuijten 2016 (prescribed stimulants for cocaine), Suarez-Rodriguez 2013 (birds and cigarette butts), Rogers 2013
  (caffeine withdrawal reversal), Bailey 2013 (grapefruit; free in PMC but not in the open-access set).

## Writer shares (nine, about three myths each, balanced by reading load in characters of PMC text)

- Share 1 (about 115k): myths 12 (calder_2025, johansen_2026), 14 (aghababaeian_2020), 3 (glantz_2018).
- Share 2 (about 120k): myths 20 (bach_2025, qeadan_2021), 10 (marot_2018), 24 (gorgus_2016).
- Share 3 (about 105k): myths 21 (shao_2026), 22 (prozialeck_2020), 15 (yip_2020).
- Share 4 (about 125k): myths 18 (salottolo_2018, volaski_2026), 1 (englund_2023), 2 (greene_2015).
- Share 5 (about 120k): myths 16 (eldridge_2026, marley_2024), 26 (kajeepeta_2021, patch), 25 (mills_2026).
- Share 6 (about 110k): myths 9 (chunghall_2022, chunghall_2024), 8 (scollo_2015), 7 (donny_2015).
- Share 7 (about 125k): myths 11 (dabbs_2017), 23 (wilkinson_2022), 13 (wyper_2023).
- Share 8 (about 90k): myths 17 (thomas_2015), 5 (huedomedina_2012).
- Share 9 (about 125k): myths 19 (hobin_2020), 4 (haghpanahan_2019), 6 (mills_2017).
