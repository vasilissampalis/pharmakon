# Round h34 (18 December 2026, seventh round of the day): notes for the writers

Twenty-five new myths and one patch, twenty-nine papers, every one open access with its full text in PubMed Central (fetched by
`scripts/editor/v65_pmc.py` into the scratch folder `/home/claude/v65-scratch/h34/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The
key of each paper is the first author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the
text folder (`harduarmorano_2018` is Harduar Morano, `laup_2026` La-up, `lecornec_2024` Le Cornec, `dipaula_2023` DiPaula; Crossref's ids drop
only the spaces and the hyphen). Three keys are taken in data/ by other papers, so this round keys them with a letter and
`todo_papers_1218g.py` adds them to IDFIX: `miller_2019` (Miller, M. J., 2019, the ritual bundle, round 12-11) becomes `miller_2019b`;
`lee_2020` (round 12-10) becomes `lee_2020b`; `jones_2023` and `jones_2023b` are taken (data/references/mdma.json, psychedelics.json), so
Jones, J. D., 2023 becomes `jones_2023c`. The surprise line below is what each abstract (and, where needed, the paper's own results) states,
read on PubMed and in the PMC text in the finder's session; the writer reads the paper itself. Limits are what a writer must keep in the
answer and on every card. Never amounts, doses or how to take anything (CLAUDE.md): where a paper reports amounts (psilocybin, semaglutide,
methylphenidate and sodium oxybate doses in the trials, the 'high-dose' MDMA in the alerts, bags of heroin a day, drug concentrations in shrimp
and water, the millilitres of wine glasses are not doses but stay plain sizes), the answer says "one session", "a small amount", "more",
"less" and never gives a number to take. Records, surveys and models show links, not causes: say "linked to" unless the paper is a
randomised trial (myths 1, 5, 7 in part, 19, 25 in part, 26 are trials; 2 is two small lab trials; 25 is a randomised hypothetical
scenario). Subjects with rules of their own: deaths (6, 9, 11, 18), children and teenagers (6), sexual assault (26, through its question
only). Each myth fits a section of `data/site/pages.json` "myths"; the drug pages it bears on follow.

1. **Could one magic mushroom session help people quit cocaine?** hendricks_2026, PMC13153991. Randomised, quadruple-blind trial at a US
   medical centre in the Deep South, 40 adults with cocaine use disorder who wanted to quit (82.5% Black, 65% with a yearly income of $20,000
   or less): one all-day session with psilocybin or an active dummy pill (an allergy medicine), both with talking therapy before and after.
   Over the 180 days after treatment, the psilocybin group had far more cocaine-free days, was far more likely to stay off cocaine
   completely and lapsed later; no serious adverse events. Limits: one small trial at one centre, recruited 2015-2023; the very wide
   confidence interval on complete abstinence; people without serious other illnesses; psilocybin was given with therapy in a clinic, never
   alone; no medicine is approved for cocaine use disorder (the paper says so). A comment appeared (JAMA Netw Open 2026, doi
   10.1001/jamanetworkopen.2026.11042), no correction. No amount on any card. Section m-psychedelics; pages psilocybin, cocaine.
2. **Is ecstasy the only drug that makes you feel close to a stranger?** molla_2023, PMC10516994. Two placebo-controlled laboratory studies in
   Chicago: healthy adults had a casual conversation with an unfamiliar partner after MDMA (18 people) or after methamphetamine (19 people).
   Both drugs raised feelings of connection with the partner compared with a dummy pill, and both raised oxytocin; only after MDMA did the
   oxytocin go with feeling closer. The authors call the methamphetamine result surprising. Limits: small, single-dose lab studies in
   healthy volunteers, most in their twenties with low-to-moderate past drug use; feelings in one conversation, not real relationships; one author consults for
   psychedelic companies (stated in the paper). No amount on any card. Section m-stimulants; pages mdma, methamphetamine.
3. **Does years of heroin use make your body age faster?** jones_2023c, PMC10305791. Case-control study in New York: an epigenetic 'clock'
   (DNA methylation) in 64 people of African ancestry who had used heroin for about 18 years on average and 32 who had not. The heroin group's
   biological age ran NO faster than their years; it ran less ahead than the controls' (about half a year against about five). Limits: one
   small study; the groups were said to be matched but the heroin group was about 12 years older on average; one clock, one ancestry; the
   paper's title says "no evidence", not "protects"; an earlier study with another measure (telomeres, Transl Psychiatry 2013) reported faster
   ageing, so the answer says the evidence is not settled. Heavy use and its other harms stay plain. Section m-opioids; pages heroin.
4. **In an ambulance, do Black and white patients in severe pain get the same strong painkillers?** brunson_2023, PMC10582796. Nationwide US
   cohort of 4.78 million emergency (911) ambulance calls for injuries, 2019-2021: among patients with a recorded pain score of 7 to 10 out
   of 10, Black patients were about half as likely as white patients to be given an opioid or ketamine (adjusted odds ratio 0.53), although
   their pain was recorded almost as often; other minority groups also received less, and Native American and Alaska Native patients were the
   least likely to have pain recorded at all. Limits: records, not causes; the paper cannot see what crews thought or what patients asked
   for; one national data set. A related answer, "Do doctors prescribe strong painkillers based only on your pain?"
   (cl_opi_appointment_time), covers appointment times; this one is about race. Section m-opioids; pages prescription-opioids, ketamine,
   general.
5. **Would giving a stimulant like Ritalin to people hooked on amphetamine make their drug use worse?** konstenius_2014, PMC4226329.
   Randomised, double-blind, placebo-controlled 24-week trial in Sweden: 54 men in medium-security prisons with ADHD and amphetamine
   dependence, started on long-acting methylphenidate or a dummy pill before release and followed in outpatient care with weekly therapy. The
   methylphenidate group had FEWER ADHD symptoms, more urine tests free of amphetamine and stayed in treatment longer. Limits: one small
   trial, men only, all with ADHD; high doses under close supervision (no figure on any card); a comment appeared (Addiction 2014;109:450),
   no correction. Section m-stimulants; pages methylphenidate, amphetamine, methamphetamine.
6. **If fewer teenagers use drugs, will fewer teenagers die of overdoses?** tanz_2022, PMC9762908. CDC report (MMWR) from overdose records in
   up to 47 US states and districts, July 2019 to December 2021: overdose deaths among 14- to 18-year-olds rose 94% from 2019 to 2020 while
   drug use among school students had fallen; monthly deaths among 10- to 19-year-olds roughly doubled; 84% involved illicitly made fentanyl,
   about a quarter had evidence of counterfeit pills, and in two thirds someone else was nearby who could have helped. Limits: deaths of
   teenagers (children's and deaths' rules: no blame, no detail of how anyone died; plain, kind words and where to get help); records cover the
   jurisdictions that report; 'potential bystander' means someone was nearby, not that they saw it. Section m-opioids; pages
   fentanyl-and-analogues, general.
7. **Can a weight-loss jab like Ozempic make people drink less?** hendershot_2025, PMC11822619; qeadan_2025, PMC11707322. A randomised,
   double-blind phase 2 trial in the US (48 adults with alcohol use disorder not seeking treatment, 9 weeks): semaglutide cut the alcohol drunk
   in a lab drinking test, the drinks on drinking days and craving, though not the number of drinking days. Health records of about 136 US
   health systems: people with opioid or alcohol use disorder who were prescribed this family of medicines had about 40% fewer opioid
   overdoses and half as many alcohol intoxications. Limits: a small, short trial at low doses; the records study shows a link, not a cause,
   and people given these medicines differ from others; neither medicine is approved for drinking or drug problems; no dose on any card.
   Deaths' rule (overdoses). Section m-everyday; pages alcohol, prescription-opioids, heroin.
8. **Is someone in recovery from addiction a risky person to hire?** goplerud_2017, PMC5671784. Analysis of the US National Survey on Drug
   Use and Health (employed adults, 2012-2014) for an employers' cost tool (funded by the National Safety Council): workers in recovery (treated
   before, no disorder in the past year) missed about a day LESS work a year than workers who never had a substance problem, changed jobs no
   more often than others, and had the lowest hospital use of any group; three in four adults with an untreated substance use disorder are
   in work. Limits: self-reported survey data; 'in recovery' is the paper's own definition; a tool built for employers (the paper names its
   purpose); untreated disorders do cost more, and the answer says so. Section m-addiction; pages general.
9. **Do overdose deaths mostly hit people who are out of work?** harduarmorano_2018, PMC6107320. CDC report (MMWR) on 57,810 overdose deaths in
   21 US states, 2007-2012, by usual occupation: construction workers had the highest share of deaths from overdose (proportional mortality
   ratio 1.25), then health care support (1.18), health care practitioners (1.16), extraction (1.16) and food service (1.11), each above the
   unpaid or unemployed (1.10); the authors link this to work injuries and opioid prescribing. Limits: proportions of deaths, not death rates;
   usual occupation from death certificates; 2007-2012, before the fentanyl years. Deaths' rule. Section m-opioids; pages
   prescription-opioids, heroin, general.
10. **Does mass drug testing by police on the street scare people off drugs?** otiashvili_2016, PMC4715284. Policy case study of the country of
   Georgia, 2002-2014 (literature, official reports, laws and court practice): massive random street drug testing and crackdowns on single
   drugs had little or no effect on problem drug use; each time one injected drug grew scarce, people turned to home-made injections from toxic
   ingredients (such as krokodil-type and 'vint' preparations) and chaotic mixing, with more harm to their health. Limits: a review by a
   Georgian research NGO's authors, not an experiment; one country; it describes trends, not causes. It answers the listed question "Do
   police crackdowns cut drug use, or just move it somewhere else?" (au_w_0007, status none: no answer published). Section m-policy; pages
   general.
11. **Has the flesh-rotting drug 'krokodil' spread across the US and western Europe?** hearne_2016, PMC4837500. Scoping review of home-made
   heroin and amphetamine substitutes: krokodil (home-made desomorphine) and similar drugs are common in parts of Eastern Europe, but reports
   from Germany and Norway were never confirmed, and despite US media stories only one confirmed US report exists. Where it is used, the harms
   are severe: gangrene, organ damage, blood-borne viruses and deaths, far worse than black-market heroin. Limits: a review published in 2016; it
   cannot rule out unreported use; the harms are real and stay plain. No recipe or how-to on any card (the paper describes making it: never
   repeated). Deaths' rule. It bears on the listed question "What is krokodil (desomorphine) like, and how risky is it?" (w_g0106, the
   finder's papers file only). Section m-stories; pages heroin, general.
12. **Does cocaine stay in the cities where people take it?** miller_2019b, PMC6554641. Freshwater shrimp (Gammarus pulex) from 15 sites on 5
   rivers in rural Suffolk, England: cocaine and lidocaine were the compounds found most often, cocaine in ALL 66 samples,
   among 56 chemicals detected. Limits: one county, one study; the amounts were small and the paper does not show harm to the shrimp from
   cocaine (its estimated effects were for some medicines); how cocaine reaches rural rivers (sewage) is the authors' discussion. No figures
   that read as amounts to take. Section m-everyday; pages cocaine. A related answer covers medicines in rivers (cl_gen_river_pollution).
13. **Does the size of your wine glass change how much you drink?** zupan_2017, PMC5728305; pechey_2016, PMC4896022. Measurements of 411 wine
   glasses from 1700 to 2017 (BMJ): the average capacity in England grew about sevenfold, most of it since the 1990s. A trial in a Cambridge
   bar-restaurant, changing glass size every fortnight while the measure served stayed the same: about 9% more wine was sold in the weeks of
   larger glasses. Limits: glass capacity is not what is poured; one venue; smaller glasses showed no clear change; the authors call for a
   repeat. Section m-everyday; pages alcohol.
14. **Do psychedelics like LSD make people tougher when life goes wrong?** korman_2024, PMC11189191. US national survey data 2008-2019
   (NSDUH, about 5 million unemployed job seekers when weighted): people who had used LSD before losing their job were MORE likely to report
   severe psychological distress afterwards, with or without adjustment for other factors. Limits: survey, one author; it shows a link, not
   that LSD causes distress; the timing rests on the author's exclusions; it tests the claim that psychedelics build resilience and does not
   support it. Section m-psychedelics; pages lsd, psilocybin.
15. **Do members of churches that drink ayahuasca end up with more drink and tobacco problems?** barbosa_2018, PMC5928846. Survey of 1,947
   members of the Brazilian church União do Vegetal, compared with a national sample of 7,939: more had ever drunk or smoked, but FEWER had
   alcohol or tobacco use disorders, and more ceremonies in the past year and longer membership went with fewer. Limits: a survey of church
   members (who choose to stay), compared with national norms, not a trial; the answer says "linked to". A
   related answer, "Does regular ayahuasca use harm the mind?" (cl_aya_long_term), covers mental health. Section m-psychedelics; pages
   dmt-ayahuasca, alcohol, nicotine.
16. **Does years of kratom use wreck your liver?** laup_2026, PMC12881633. Community study in Southern Thailand: 285 people who used kratom in
   the traditional way and 296 neighbours who did not; after adjusting for age, sex, weight, smoking and drinking, NO clinically meaningful
   differences in liver tests or blood counts, all within normal ranges; kidney markers looked slightly better in users, which the authors
   put down to lower body weight. Limits: one cross-sectional study of fresh-leaf, traditional use; Western products differ (the site's
   answer on contaminated kratom, cl_kra_product_contamination, stays); case reports of liver injury exist and the paper says so. Section
   m-everyday; pages kratom.
17. **Do people who use meth lie about their drug use?** carter_2023, PMC10952224. Within an Australian treatment trial (139 people dependent on
   methamphetamine, weekly over 12 weeks): their own reports picked up 96% of the weeks in which a saliva test found meth, and when they
   reported use the test agreed 91% of the time; when they said they had not used, they were right about 83% of the time. Limits: people in a
   research trial, where nothing hung on the answer; a saliva test sees only recent use; the paper's question is the value of 'I didn't use'
   for clinicians. Section m-stimulants; pages methamphetamine, general.
18. **When police take someone's drugs but don't arrest them, does that keep drugs off the street?** hayashi_2023, PMC10466876. Cohorts of 995
   people who use drugs in Vancouver, 2019-2021: 6.3% had drugs taken by police without arrest in six months; it was more likely for people
   who were homeless, who worked in the drug market and who had given naloxone to save someone; in 2009-2012, 68% of those whose drugs were
   taken got new drugs straight away. Limits: self-report; the 68% comes from the earlier period; the paper argues for ending the practice
   (an opinion, kept apart from the data). Deaths' rule (overdose response). Section m-policy; pages general, fentanyl-and-analogues.
19. **Can ketamine ease injury pain in an ambulance as well as morphine?** lecornec_2024, PMC10825723. Randomised trial in French ambulance
   services (251 adults with injury pain): ketamine eased pain as much as morphine (pain scores fell by almost 4 points out of 10 in both);
   ketamine gave more side effects, mostly brief strange feelings as it wore off (41% against 17%), none needing treatment. Limits:
   one country's emergency teams, under medical care; not a comparison of how either is taken outside medicine; no amounts on any card.
   Section m-psychedelics (ketamine); pages ketamine, prescription-opioids.
20. **Does a prison sentence help people who use heroin get back on their feet?** lee_2020b, PMC7552449. Taiwan's national records of people
   charged for heroin use in 2011: those sent to prison were more than twice as likely to be unemployed two years later as those given
   deferred prosecution (which in Taiwan comes with treatment), most of all among those who had a job before. Limits: records; the courts
   chose who went to prison, and the authors adjust for what they could; one country's system. Section m-policy; pages heroin, general.
21. **Are pills like Valium and Xanax mostly prescribed by psychiatrists, for anxiety?** agarwal_2019, PMC6484578. US national survey of
   doctor visits, 2003-2015: visits with a benzodiazepine doubled (3.8% to 7.4%); about half were with family doctors and other primary care
   physicians; the rate did not change at psychiatrists but rose among all other doctors; prescribing for back and chronic pain more than
   doubled; prescribing together with opioids quadrupled. Limits: visits, not people; one survey; an erratum corrected column headings in two
   tables (JAMA Netw Open 2019;2(3):e191203), not the findings. Mixing only as a risk fact (benzodiazepines with opioids). Section
   m-everyday; pages benzodiazepines, prescription-opioids.
22. **With a prescription for buprenorphine (Suboxone), can you just pick it up at any pharmacy?** dipaula_2023, PMC10663689; syros_2022,
   PMC9673453. Secret-shopper calls to 1,046 public pharmacies in Maryland: only 31% confirmed it could be picked up at once; the rest did not
   have it, would not say, or limited it. In South Florida, 38% of 200 outpatient pharmacies had any buprenorphine; more than half of the rest
   would order it (about two days). Limits: phone calls on given days; two states; stock changes. No dose on any card (the Florida script
   names one). A related answer from the last round covers naloxone in pharmacies. Section m-opioids; pages methadone-buprenorphine.
23. **Do ketamine clinics' adverts tell you the risks?** crane_2023, PMC10630893. Research letter: websites of all 17 direct-to-consumer
   ketamine advertisers with a clinic in Maryland (March 2023): 7 named no possible side effects at all, including the risk of misuse; 3
   falsely said ketamine is not addictive; 1 falsely said it is approved for depression in the US; 10 did not say their use was off-label.
   Limits: one state, one month, websites only; a short research letter (the writer reads its tables and supplement as the page shows them).
   Section m-psychedelics (ketamine); pages ketamine.
24. **Does handing out free crack pipes do any good?** prangnell_2017, PMC5292004. Two Vancouver cohorts of people who use drugs, 2005-2014
   (1,718 people who smoked crack): as pipe handouts grew, the share who got pipes only from health services rose from 7% to 62%, and reports
   of crack-related health problems (such as cut fingers, sores and coughing blood) fell; getting pipes from services went with fewer
   problems. Limits: self-reported health problems; a cohort recruited among people who inject drugs; links, not causes. Section m-policy;
   pages cocaine.
25. **Do warnings about super-strong ecstasy pills just make people want them more?** keygan_2025, PMC12117305. Online experiment with 625
   Australians who used MDMA pills or capsules in the past year, randomised to see a drug alert about very strong MDMA or not: 45% of those
   who saw an alert said they would not take the pill, against 21% without one; the wording of the alert made no difference. Limits:
   intentions in an imagined scenario, not behaviour; people recruited online. NEVER how much to take: the paper's other outcome (a smaller
   first amount) is told only as "fewer said they would take it as usual", with no amounts or advice. Section m-policy; pages mdma.
26. **Is GHB just a 'date rape drug'?** (patch to cl_ghb_alcohol_medicine) guiraud_2022, PMC9548946. Randomised, double-blind,
   placebo-controlled trial in several European countries (314 adults dependent on alcohol): sodium oxybate (the medicine form of GHB)
   gave more days fully free of alcohol over six months (about 43 more days in the planned analysis, about 32 when sites were weighed again),
   and the effect held after treatment stopped; it was well tolerated. It adds a modern trial to the answer's 2011 review. Limits: one
   author is employed by the medicine's maker (Laboratorio Farmaceutico CT, stated in the paper); results differed a lot between sites;
   approved for alcohol withdrawal and staying off alcohol only in Italy and Austria (since 1991 and 1999, the paper says). No dose on any card; sexual assault's rule (the question's words only, no detail). Section m-stories (the answer is
   listed there already); pages ghb-gbl, alcohol.

## Corrections and retractions

- None retracted, none with an expression of concern: Crossref (data/auto/papers/crossref-myths-1218g.json, 29 of 29 answered, no update)
  and PubMed (CommentsCorrections read for every PMID): one erratum (agarwal_2019: column headings in two tables); comments only on
  Hendricks 2026, Konstenius 2014 and Zupan 2017.

## Where the DOIs stand in data/

- None is cited in data/references or data/claims. Hendershot 2025 stands in data/doi-index.json and the access lists (data/access); round
  17b left it out for that reason, and round 18f's rule (Wyper 2023 and Englund 2023 stood there too) lets it in. Otiashvili 2016 stands in
  the machine lane's sources for au_w_0007 (no answer published); Hearne 2016 in the finder's papers file for w_g0106; Konstenius 2014 in the
  finder's papers file for w_g0163 (a question about methylphenidate in drug tests, not this myth).

## Left out after reading

- No body text in PMC: Hoffman 2016 (PNAS, false beliefs about Black patients' pain among medical trainees; its PMC record holds the abstract
  only); a research letter with no abstract or data to check here (Alkyl nitrite exposures in the US, JAMA Netw Open 2025).
- Myth already answered on the site or in an earlier round: xylazine and naloxone, tianeptine, nutmeg, dogs and cannabis, cluster
  headaches (round 12-09); kratom in overdose deaths (cl_kra_deaths); cocaine on banknotes (cl_coc_banknotes); gabapentin with opioids;
  magic mushrooms and emergency care (Kopra 2022, in data/references); DMT made in the brain, microdosing, drug-sniffing dogs, 'not even
  once' and anti-drug adverts, remission and first use to dependence (the myth list, hart.tsv); MDMA in young adults and later anxiety or
  depression (Addiction 2025; the list's 'lasting depression' myth); psilocybin and suicidal thoughts in teenagers (mixed, and a special
  subject).
- Not a clean surprise, too small, or only a hypothetical: ecstasy users stopping on their own (32 interviews), police contact and later
  overdoses (52 people, an erratum), cocaine precursor-chemical rules (a counterpoint, not a surprise to most readers), Oregon's psilocybin
  services (an erratum on coding errors), methylphenidate for apathy in Alzheimer's disease (the main trial is not open access), low doses
  of LSD in older volunteers (dose-centred), heroin stigma in Jordan, recreational laughing gas in France (prevalence only), GHB deaths in
  Australia.
- Not in PMC's open-access set: Diazepam for back pain (Friedman 2017), the OPAL opioid trial (Lancet 2023), ADHD medicines and mortality
  (JAMA 2024), teenage overdose trends (Friedman 2022, JAMA), the pneumonia risk of benzodiazepines in Alzheimer's disease (Taipale 2017),
  diet mixers and breath alcohol (Marczinski 2013), LSD and suggestibility (Carhart-Harris 2015), methamphetamine in wild trout (Horký 2021),
  'Dry January' (de Visser 2016), the anti-drug media campaign (Hornik 2008), MDMA, psilocybin and distress (Jones 2022), the AvertD
  genetic test and ancestry (Hatoum 2021), chess and 'smart drugs' (Franke 2017).

## Writer shares (nine, about three myths each, balanced by reading load in characters of PMC text)

- Share 1 (about 115k): myths 7 (hendershot_2025, qeadan_2025), 23 (crane_2023), 14 (korman_2024).
- Share 2 (about 105k): myths 12 (miller_2019b), 3 (jones_2023c), 6 (tanz_2022).
- Share 3 (about 115k): myths 15 (barbosa_2018), 13 (zupan_2017, pechey_2016), 4 (brunson_2023).
- Share 4 (about 110k): myths 2 (molla_2023), 21 (agarwal_2019), 1 (hendricks_2026).
- Share 5 (about 105k): myths 10 (otiashvili_2016), 9 (harduarmorano_2018), 11 (hearne_2016).
- Share 6 (about 110k): myths 26 (guiraud_2022, patch), 8 (goplerud_2017), 24 (prangnell_2017).
- Share 7 (about 110k): myths 22 (dipaula_2023, syros_2022), 16 (laup_2026), 5 (konstenius_2014).
- Share 8 (about 110k): myths 17 (carter_2023), 25 (keygan_2025), 18 (hayashi_2023).
- Share 9 (about 70k): myths 20 (lee_2020b), 19 (lecornec_2024).
