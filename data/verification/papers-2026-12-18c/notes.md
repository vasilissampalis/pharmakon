# Round h30, 18 December 2026 (third round of the day): notes for the writers

Twenty-nine myths, thirty-one papers, every one open access with its full text in PubMed Central (fetched by `scripts/editor/v65_pmc.py`
into the scratch folder `/home/claude/v65-scratch/h30/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The key of each paper is the first
author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the text folder (`vanbreemen_2025`
is van Breemen, `deluca_2019` is De Luca, `lenoury_2015` is Le Noury, `hellstrom_2016` is Hellström; Crossref's own id for it is `hellstrm_2016`).
`smith_2025` is already used in data/ for another paper, so Smith and colleagues on spontaneous human combustion (10.1111/add.16739) are
`smith_2025b` here (`todo_papers_1218c.py`, IDFIX). The surprise line below is what each abstract (and, where needed, the paper's own results)
states, read on PubMed and in the PMC text in the finder's session; the writer reads the paper itself. Limits are what a writer must keep in
the answer and on every card. Never amounts, doses or how to take anything (CLAUDE.md): where a paper reports amounts (a label's milligrams,
breath alcohol, ethanol in bats, morphine in poppy seeds, morphine equivalents), the answer says "a small amount", "at the drink-drive limit",
"blood alcohol that would make a person very drunk" and never gives a number to take. Records and surveys show links, not causes: say
"linked to" unless the paper is a randomised trial. Three subjects touch rules of their own: pregnancy and babies (22, 24), suicide (2, 9)
and the emergency (none here): state the finding, keep the harms plain, never give medical instructions. Each myth fits a section of
`data/site/pages.json` "myths"; the drug pages it bears on follow (ids as in data/site/questions.json).

1. **Do 'magic mushroom' gummies and chocolates sold in shops contain magic mushrooms?** vanbreemen_2025, PMC12426793. Research letter:
   12 'magic mushroom' sweets (11 gummies, 1 chocolate) bought in ordinary shops in Portland, Oregon, were analysed: NONE contained psilocybin,
   even the one whose label promised it; 8 of the 12 held ingredients their labels did not list (caffeine, kava, psilocin without the
   mushroom's own compounds, which suggests synthetic psilocin, and synthetic tryptamines that do not occur in mushrooms). Limits: 12 products,
   one city, one moment; it tests what was in them, not what they did to people. Harm stated plainly: buyers take unknown compounds whose
   effects and toxicity are not known. No label amounts in the answer. Section m-psychedelics; pages psilocybin.
2. **Did the warnings that antidepressants can cause suicidal thoughts make young people safer?** lu_2014, PMC4062705. Quasi-experimental study
   of 11 US health plans, 2000-2010 (about 1.1 million adolescents, 1.4 million young adults, 5 million adults): after the widely publicised
   2003 FDA warnings, antidepressant use fell (by 31% in adolescents and 24% in young adults by the second year) and psychotropic drug
   poisonings, a validated proxy for suicide attempts, ROSE by 21.7% in adolescents and 33.7% in young adults (about 2 and 4 more per 100,000);
   completed suicides did not change. Limits: observational; poisonings stand in for attempts; other changes at the time may count; the
   paper does not show any single person was harmed by stopping. Suicide is a subject of its own: state the finding, no advice to start or
   stop a medicine. Section m-policy (a warning campaign that backfired); pages general.
3. **Does your doctor's choice to give you strong painkillers depend only on your pain?** neprash_2019, PMC6724149. 678,319 US primary care
   appointments with 5,603 doctors: the chance of an opioid prescription rose by 33% as the working day went on (4.0% of the first
   appointments against 5.3% of the 19th to 21st) and by 17% as appointments ran an hour or more late; prescriptions of anti-inflammatory
   painkillers and referrals to physiotherapy showed no such pattern. Limits: observational, one large US data set (2017); the patient's
   pain is not measured directly; the paper's reading is decision fatigue and time pressure. Section m-opioids; pages prescription-opioids.
4. **Do children get ADHD medicine only because they have ADHD?** holland_2019, PMC6800871. Systematic review of 20 studies: in 16 of them
   the YOUNGEST children in a school year were more often diagnosed with ADHD or given medicine for it than their older classmates; in
   countries that prescribe more, the youngest were 27% more likely to receive medication (risk ratio 1.27). Limits: heterogeneous studies,
   weaker and less consistent where prescribing is low; it shows a pattern, not that every such child was wrongly treated. Section
   m-stimulants; pages methylphenidate, amphetamine.
5. **Is depression caused by a lack of serotonin that antidepressants put right?** moncrieff_2023, PMC10618090. Umbrella review of 17
   systematic reviews, meta-analyses and large data sets: no consistent evidence that depression is linked to lower serotonin or serotonin
   activity (serotonin by-products in body fluids, receptors, the transporter, lowering tryptophan, the transporter gene). Limits: it tests
   the "chemical imbalance" story, not whether antidepressants help; the writer looks for published replies to it before writing. Say plainly: nobody should stop a medicine because of this paper. Section m-stories; pages
   general.
6. **Do more young adults drink every day than use weed every day?** patrick_2025, PMC11907322. US Monitoring the Future panel, 2023: among
   adults aged 19 to 30, daily or near-daily cannabis use (10.4%) was nearly three times as common as daily or near-daily drinking (3.6%); at
   35 to 50 the two were about level (7.5% and 7.8%); at 55 to 65 daily drinking was still twice as common (11.4% against 5.2%). Limits:
   self-report; US only; "daily or near-daily" means 20 or more occasions in 30 days, not amounts. Section m-cannabis; pages cannabis,
   alcohol.
7. **Does a drug pull on you the same way wherever you take it?** deluca_2019, PMC6469678. 56 rats that had learned to take either heroin or
   cocaine were then given the choice of both: rats tested in their own home cage preferred heroin, rats tested away from home preferred
   cocaine, whichever drug they had learned on; their earlier drug history made no difference. The paper notes that studies in people have shown
   the setting shapes drug reward in a similar way (cited there). Limits: rats, a laboratory setting; the human link is from other papers. Section m-addiction (Carl Hart's set and setting); pages heroin, cocaine.
8. **Can a trained police officer tell from your body which drug you are on?** kane_2013, PMC3828623. Methods review of the three studies
   most often cited in US courts as proof that the police "drug influence evaluation" (drug recognition experts) is accurate: every one had
   serious biases (selection, spectrum, verification, incorporation and others), and none measured the accuracy of the evaluation as police
   use it today. Limits: it judges the studies, not each officer; one author's analysis; it does not show the evaluation is never right.
   Section m-policy; pages general, cannabis.
9. **Was the antidepressant paroxetine (Paxil) shown to be safe and effective for teenagers?** lenoury_2015, PMC4572084. Reanalysis of
   SmithKline Beecham's Study 329 (275 adolescents with major depression; the 2001 article, by the paper's account largely ghostwritten,
   claimed paroxetine was effective and safe), from the company's own trial data: neither paroxetine nor imipramine worked better than placebo, and both
   brought clinically significant harms, including suicidal thoughts and behaviour with paroxetine and heart problems with imipramine.
   Limits: one trial; a reanalysis under the RIAT initiative. Suicide stated plainly; no advice to start or stop. Section m-stories (hype
   tested); pages general.
10. **Do women and men get the same painkillers for the same pain?** guzikevits_2024, PMC11331074. 21,851 emergency department patients with
    pain in two countries (Israel and the US): women were less likely than men to be prescribed pain relief, even after adjusting for their
    own pain scores and many patient, doctor and department factors; male and female doctors alike; women's pain scores were 10% less likely
    to be recorded and they waited about 30 minutes longer; in a vignette experiment 109 nurses judged a woman's pain as less intense than a
    man's. Limits: observational records (and one vignette study); pain relief of all kinds, not opioids alone. Section m-opioids (or
    m-stories); pages prescription-opioids, general.
11. **Do people with schizophrenia or depression smoke just to calm their symptoms?** wootton_2020, PMC7610182. Mendelian randomisation
    (genes as a natural experiment), UK Biobank (462,690 people) and psychiatric genetics consortia: smoking raised the risk of schizophrenia
    (OR 2.27) and depression (OR 1.99); genetic risk of depression also raised smoking a little, the evidence for schizophrenia raising
    smoking was mixed. Limits: Mendelian randomisation rests on assumptions (pleiotropy); European ancestry; it says "at least in part". Harm
    stated plainly. Section m-everyday; pages nicotine.
12. **Do people only start using heroin when they are young?** caulkins_2026, PMC13155316. US national surveys combined: among people who
    first used heroin in 2020-2021, about 40% were over 40 at the time, against nearly none before 1990; the share who misused prescription
    opioids before their first heroin rose from about a third before 1990 to 80% by 2010; heroin starting peaked in 1972, fell, then rose
    again from the late 1990s. Limits: self-report remembered years later; surveys miss people in prison or without homes. Section m-opioids
    (or m-addiction); pages heroin, prescription-opioids.
13. **Are the traces of anxiety and sleeping pills in rivers too weak to affect wildlife?** brand_2024, PMC11631415; hellstrom_2016,
    PMC5155400. Brand: wild brown trout smolts in a Swedish lake system given slow-release implants of temazepam at concentrations found in
    the environment moved differently and fewer reached the lake (probability 0.47 against 0.68 for untreated fish), probably because more
    were eaten. Hellström: oxazepam at a dilute concentration made Atlantic salmon smolts migrate downstream more intensely, in the
    laboratory and in a river. Limits: implants and exposures set by the researchers; two species, Sweden; effects on populations are not
    measured. Section m-stories (or m-everyday); pages benzodiazepines.
14. **Does weed protect you from COVID-19?** griffith_2024, PMC11193123. 72,501 patients with COVID-19 at a large US academic medical centre,
    2020-2022: current cannabis use was linked to HIGHER odds of hospital admission (OR 1.80) and intensive care (OR 1.27), after adjusting
    for tobacco smoking, vaccination and other illnesses; no link with death. Limits: records of one health system; cannabis use as written
    in the record; observational. The "protection" story came from laboratory work on cannabinoid acids (the writer names it only if the paper
    does). Correction: see below. Section m-cannabis; pages cannabis, nicotine.
15. **Do antidepressants work for most people who take them?** stone_2022, PMC9344377. FDA authors' analysis of 232 placebo-controlled trials
    submitted to the FDA, 1979-2016 (73,388 participants): responses fell into three groups (large, medium, minimal); people on the drug were
    more likely to have a large response (24.5% against 9.6% on placebo); the authors' reading is that about 15% of participants have a
    substantial effect beyond the placebo effect. Limits: trials, not everyday care; short acute treatment; many people also improve on
    placebo. No advice to start or stop. Section m-stories; pages general.
16. **If a medicine is approved and its trials are published, does it work?** eyding_2010, PMC2954275. Germany's health technology agency
    (IQWiG) reanalysed 13 trials of the antidepressant reboxetine (4,098 patients) with the manufacturer's unpublished data: data on 74% of
    the patients had never been published; with them, reboxetine was no better than placebo and was worse than SSRIs; published data had
    overestimated its benefit by up to 115% and underestimated its harms. Limits: one drug; acute treatment trials. Section m-stories; pages
    general.
17. **Do gabapentin and pregabalin (Lyrica) help back pain?** shanthanna_2017, PMC5557428. Systematic review and meta-analysis of eight
    randomised trials in chronic low back pain: no demonstrated benefit (against placebo, minimal improvement of pain) and significant
    risks of side effects: dizziness, fatigue, difficulties with thinking and visual disturbances (one person harmed in every 6 to 8
    treated). Limits: few, small trials; low to moderate certainty; nerve pain from other causes is another question. Section m-stories (or
    m-opioids: painkillers); pages general.
18. **Does weed help you sleep better?** vu_2026, PMC13653285. US CARDIA cohort followed 35 years, about 1,100 people in their sixties, sleep
    measured by a wrist monitor for a week: more years of cannabis use were linked to less time asleep in bed, more broken sleep and longer
    waking in the night; people using now had three times the odds of long waking in the night; yet their OWN rating of their sleep did not
    differ. Limits: observational; recreational use; middle age; the authors cannot say cannabis caused it. Section m-cannabis; pages
    cannabis.
19. **Is driving after a sleepless night safer than driving after a drink, and does coffee fix it?** lowrie_2020, PMC7310070. 30 young
    adults in a driving simulator, each tested rested, after 24 hours awake and at about the Scottish drink-drive limit: after a sleepless
    night reaction times were slower (2.86 against 2.34 seconds) and lane keeping worse than at the drink-drive limit; coffee did not improve
    sleep-deprived driving and performance got worse. Limits: small, students, simulator, one drink level; no amounts in the answer
    ("at about the drink-drive limit"). Harm stated plainly: both are dangerous. Section m-everyday; pages alcohol, caffeine.
20. **Can you get nicotine poisoning without ever smoking?** fassa_2014, PMC4112803. Random sample of tobacco workers on 1,100 farms in
    southern Brazil, 2009 season: green tobacco sickness, nicotine poisoning through the skin from handling tobacco leaves, affected 6.6% of
    men and 11.9% of women in the previous month; harvesting wet leaves raised the risk, and among men non-smokers were at higher risk.
    Limits: self-reported symptoms; hard to tell from pesticide poisoning (the paper says so). Harm stated plainly; children who work on
    farms are mentioned only if the paper does. Section m-everyday; pages nicotine.
21. **Does smoking in pregnancy cause ADHD?** thapar_2009, PMC2756407; langley_2012, PMC3406617. Thapar: 815 families of children conceived
    by IVF, where the mother who carried the baby was either genetically related or unrelated to it: smoking in pregnancy was linked to lower
    birth weight in both groups (a true harm), but to ADHD symptoms only where mother and child were related, so the ADHD link looks
    inherited. Langley: 8,324 UK children (ALSPAC): fathers' smoking during the pregnancy was linked to ADHD symptoms about as strongly as
    mothers', which points to family or genetic factors, not the womb. Limits: symptoms, not always diagnoses; a Finnish sibling study
    (Ekblad 2017, Nicotine Tob Res, 10.1093/ntr/ntx001, not used) still found an independent link with psychiatric diagnoses in general, so
    say that the evidence on ADHD itself points away from a cause. Harm stated plainly: smoking in pregnancy lowers birth weight and harms
    babies in other ways. Pregnancy subject: no advice beyond the facts. Section m-everyday; pages nicotine.
22. **Should mothers on methadone or buprenorphine avoid breastfeeding?** chu_2022, PMC8663542. Meta-analysis of 11 studies, 6,375 newborns
    with neonatal abstinence syndrome (withdrawal after opioids in the womb): breastfed babies were less likely
    to need medicine for withdrawal, needed it for a shorter time and went home sooner; no difference in the severity of symptoms. Limits:
    mostly observational; breastfeeding defined in different ways; the writer checks what official bodies advise (an official page, not this
    paper) before any line about who can breastfeed. Babies subject: no instructions. Section m-opioids; pages methadone-buprenorphine.
23. **Does weight-loss surgery leave your drinking alone?** kenkre_2024, PMC11306568. Systematic review of 42 studies of longer-term follow-up:
    a small but significant number of people develop NEW alcohol problems after bariatric surgery, most clearly two or more years later and
    after gastric bypass (higher risk than sleeve gastrectomy, then gastric banding); in alcohol treatment programmes 17% to 60% of patients
    who had had surgery were new cases. Limits: mixed measures and designs; the size of the risk varies. Harm stated plainly. Section
    m-everyday; pages alcohol.
24. **Are people who use meth a danger to everyone around them?** macdonald_2026, PMC13486945. Australian national survey (18,805 people aged
    15 and over): people who used methamphetamine were far more likely to have been VICTIMS of physical violence in the past year (adjusted
    OR 5.94 for use every few months, 9.04 for monthly or more), after adjusting for other drugs, drinking, age and more. Limits: exploratory,
    cross-sectional, self-report, few people using meth; it does not measure who attacked whom. Section m-stimulants; pages methamphetamine.
25. **Can antidepressants make some people violent?** molero_2015, PMC4570770. Swedish national registers, 856,493 people prescribed SSRIs,
    2006-2009, each compared with themselves on and off the medicine: overall a small rise in violent crime convictions (HR 1.19), but by age
    the link held only in people aged 15 to 24 (HR 1.40 for young men, 1.75 for young women), with none at 25 and over. Limits: the authors
    say time-varying factors could not be fully accounted for and the finding in young people needs confirming; convictions, not all
    violence. Hype and scare both tested: no link for most adults, a real signal in the young, stated plainly; no advice to stop a medicine.
    Section m-stories; pages general.
26. **Does alcohol make every animal drunk and clumsy?** orbach_2010, PMC2813879. Several species of fruit- and nectar-eating bats in Belize fed
    sugar water with ethanol and flown through an obstacle course: their flight and echolocation were not significantly affected, even at
    blood alcohol levels that would make a person very drunk. Limits: a field experiment, small numbers per species; tolerance in these bats
    only. No amounts in the answer. Section m-everyday; pages alcohol.
27. **Did doctors once believe heavy drinkers could burst into flames?** smith_2025b, PMC11986277. Historical study of English medical and
    literary texts, 1804-1900: more than half of the key English texts on alcohol's action in the first half of the 19th century had
    sections on spontaneous human combustion, which was linked to spirit drinking and helped shape early theories of alcohol's chemistry in
    the body. Limits: history of ideas; the phenomenon is discredited (say so). Section m-stories; pages alcohol.
28. **Can honey get you high, or make you seriously ill?** ullah_2018, PMC9080652. Review: "mad honey" made by bees from rhododendron nectar
    holds grayanotoxins; it is used on purpose as a sexual stimulant and folk remedy, and it causes poisoning: low blood pressure, a slow or
    blocked heartbeat, breathing trouble, dizziness, blurred vision, vomiting and fainting. Limits: a narrative review in a chemistry journal;
    poisoning counts come from case reports and series cited there. Harm stated plainly; no amounts. Section m-stories (lesser-known
    drugs); pages general.
29. **Are poppy seeds just a harmless baking ingredient?** haber_2019, PMC6513924. Short review and case: unwashed poppy seeds, sold legally
    online, are made into a tea with enough opioid content to give psychoactive effects, dependence and withdrawal; the paper reports a case
    and cites the few reported cases of poisoning and dependence. Limits: one case plus a short review; no numbers of morphine or seeds in the answer.
    Harm stated plainly. Section m-opioids; pages heroin, prescription-opioids.

## Corrections and retractions

- None retracted (Crossref, data/auto/papers/crossref-myths-1218c.json; PubMed records read for every PMID).
- griffith_2024: erratum, JAMA Netw Open 2024;7(7):e2427937, doi 10.1001/jamanetworkopen.2024.27937 (PubMed only; not recorded by Crossref):
  the writer opens it before writing and keeps only corrected figures.

## Left out after reading

- Not in PMC's open-access set or no body text: Memon 2020 Br J Psychiatry (lithium in drinking water and suicide, meta-analysis), Guina 2015
  (benzodiazepines and PTSD), Abouk 2023 (legal cannabis and workplace injuries), Bhattacharya 2018 (alcohol industry revenue from heavy
  drinkers), Brand 2025 Science (oxazepam and salmon migration through dams; the 2024 lake study is used), Winstock 2013 (synthetic against
  natural cannabis), Shohat-Ophir 2012, Venniro 2018, Morgan 2002 (animal studies), Mennella 2001 (alcohol and breastfeeding; no DOI).
- Already in data/ (DOI found by grep): Huedo-Medina 2012 BMJ (z-drugs and placebo), Kravitz-Wirtz 2020 JAMA Netw Open (Medicaid expansion
  and overdose deaths), Verster 2020 J Clin Med (hangover and driving), the "3Ks" and the liver (Int J Mol Sci 2016), kava reviews (Nutrients
  2020 and 2026, Drug Alcohol Rev 2025), kratom by momentary assessment (JAMA Netw Open 2024), ADHD medicine and hospital admissions (BMJ
  Ment Health 2026).
- Myth already answered on the site (questions.json, data/auto and earlier rounds): coffee and dehydration, absinthe, catnip, Prohibition,
  smokers' health costs, study drugs, animals drunk on purpose (spider monkeys, chimpanzees), sleeping pills, gabapentin with opioids,
  drink spiking with GHB, sniffer dogs at festivals, heat and cocaine deaths, kava, khat, betel nut, crack babies, who uses heroin now
  (so caulkins_2026 is asked for the age of starting only), hard times and opioid deaths, sport and doping.
- Not a clean surprise or too weak: Kohno 2020 (lithium in tap water and crime in Japan; ecological) and Knudsen 2017 (a Danish national
  cohort found no link between lithium in water and suicide), Ongeri 2019 (khat linked to psychotic symptoms: no myth turned), Hansen 2010
  (vodka through the feet; three people, a Danish legend), Belzunegui-Eraso 2020 (teens who feel informed use more; cross-sectional),
  Augustinsson 2024 (redheads and anaesthesia; inconclusive), Clarke 2019 (vets' opioid prescribing; one hospital), Ware 2024 (pets and
  cocaine; a small research letter), Zhang 2022 (police contacts and later overdose; small), Ellonen 2022 (police contact in youth and
  mortality), Hagström 2019 (temperature and drinking in Sweden), Mann 2026 (low-alcohol drinks), Di Ciano 2024 (older drivers and
  cannabis), Sampson 2026 and Harduar Morano 2018 (overdose deaths by occupation), Meißner 2023 (a trial protocol), Pravosud 2025 (older
  veterans' cannabis use), Kirsch 2008 (antidepressants and severity; Stone 2022 is newer and larger), Ekblad 2017 (see myth 21).
