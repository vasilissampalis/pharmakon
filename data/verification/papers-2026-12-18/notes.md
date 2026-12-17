# Round h28, 18 December 2026: notes for the writers

Thirty myths, thirty-two papers, every one open access with its full text in PubMed Central (fetched by `scripts/editor/v65_pmc.py`
into the scratch folder `/home/claude/v65-scratch/h28/text/<ref>/pmc.txt`; anchors cite page "PMC HTML"). The surprise line below is
what each abstract states, read on PubMed in the finder's session; the writer reads the paper itself. Limits are what a writer must keep
in the answer and on every card. Never amounts, doses or how to take anything (CLAUDE.md); where a paper reports amounts (cigarettes a
day, drinks a day, cups of coffee, breath alcohol, anaesthetic dose, morphine needs), the answer says "one cigarette a day", "about a
drink a day", "a few cups", "more anaesthetic" in words where the finding needs it, and never gives a number to take. Records and
surveys show links, not causes: say "linked to" unless the paper is a randomised trial. Each myth fits a section of `data/site/pages.json`
"myths" (named after its sources below); the drug pages it bears on follow the section.

1. **Is smoking just a few cigarettes a day almost harmless?** hackshaw_2018, PMC5781309. Meta-analysis of 141 cohort studies (55 reports):
   one cigarette a day carried about half the extra heart-disease risk of 20 a day (men 46%, women 31% of the excess; 53% and 38% with fuller
   adjustment) and for stroke 41% (men) and 34% (women); the authors: no safe level, quit rather than cut down. Limits: observational cohorts;
   few people smoke only one a day; the 1-a-day risk is modelled from the dose curve. Two corrections: k1611 (BMJ 2018;361:k1611) only relabels
   the forest plots' x axis (1, not 0); k5035 (BMJ 2018;363:k5035) was not readable here (bmj.com is closed to this session): the writer opens it
   before writing and drops the row if it touches the finding. Section m-everyday; pages Nicotine.
2. **Did smoking protect people from COVID-19?** clift_2022, PMC8483921. 421,469 UK Biobank adults: current smokers had higher odds of COVID-19
   hospital admission (OR 1.80) and, at 10 or more a day, of death (OR about 6); genetic (Mendelian randomisation) analyses of 281,105 people
   point the same way, so the early reports of a "protective" effect (cited in the paper) did not hold. Limits: UK, mostly white, first waves;
   few deaths (444); genetic analyses have wide intervals. Section m-everyday (or m-stories); pages Nicotine.
3. **Do 'beer goggles' make people look more attractive?** harvey_2024, PMC10944579; maynard_2016, PMC4755554. 99 bar patrons: higher breath
   alcohol made people worse at seeing that a face was lopsided, but did NOT change how attractive they rated faces (Harvey). 311 patrons in three
   Bristol pubs: no clear link between breath alcohol and attractiveness ratings of faces, opposite-sex faces or landscapes (Maynard). Limits:
   observational field studies (people chose how much they drank), single ratings on a screen; earlier lab studies (cited in both) found an
   effect, so say "two studies in real bars found none". Section m-everyday; pages Alcohol.
4. **Do people who misuse painkillers mostly do it to get high?** schepis_2020, PMC6996055. 4,810 US adults and teens (national survey 2017-18)
   who misused prescription opioids in the past year: the largest group (50.5%) did so only to relieve physical pain; "to get high" was the
   main profile of 6.4%; 'dependent/hooked' 2.6%. Limits: self-report; misuse still carries overdose risk; latent classes are a statistical
   grouping. Section m-opioids; pages Prescription opioids.
5. **Does punishing pregnant women who use drugs protect their babies?** faherty_2019, PMC6902764. 4.57 million births in 8 US states
   (2003-2014): in states with punitive policies (as the paper defines them: the writer quotes its definition), the odds of
   neonatal abstinence syndrome were 25% higher in the first full year after the law and 33% higher later; reporting-only policies showed no
   link. Limits: repeated cross-sectional, 8 states; cannot prove the laws caused it (the authors suggest women avoiding care). Write with care;
   never blame mothers. Section m-policy; pages Opioids, General.
6. **Does weed make you easier to put to sleep for an operation?** imasogie_2021, PMC7932135. 318 people having endoscopy at one Ontario
   clinic: people who used cannabis needed more propofol (the anaesthetic) to be sedated, daily users most, and the 3 sedation complications
   were all in the cannabis group. Limits: case-control at one clinic, self-reported cannabis use, one anaesthetist; no amounts in the answer
   ("needed more anaesthetic"). The safety point: tell the anaesthetist. Section m-cannabis; pages Cannabis.
7. **Is nicotine only found in tobacco?** nielsen_2013, PMC4864980. Peppers, tomatoes and potatoes belong to tobacco's plant family and hold
   tiny amounts of nicotine; in 490 people with Parkinson's disease and 644 controls (Washington State), eating more of them, peppers above all,
   went with a lower risk of Parkinson's, mainly in people who had never smoked or smoked briefly. Limits: case-control, remembered diets; the
   authors ask for confirmation; never a reason to smoke (cl_nic_parkinson stands). Section m-everyday; pages Nicotine.
8. **Could free meals for doctors be linked to overdose deaths?** hadland_2019, PMC6484875. US counties: drug-company opioid marketing to
   doctors (434,754 payments, 39.7 million dollars, 2013-15; meals, travel, fees and the like) was followed by more opioid prescribing and more prescription-opioid
   overdose deaths a year later (adjusted relative risk 1.09 per SD of dollars, 1.18 per SD of payments). Limits: county-level association.
   Correction (JAMA Netw Open 2019;2(3):e191625, PubMed only): two columns of Table 3 and of eTable 3 were swapped; effect sizes comparable,
   conclusions unchanged; quote the corrected figures. Section m-opioids; pages Prescription opioids.
9. **Do people who use cocaine stay thin because they stop eating?** ersche_2013, PMC3863945. 35 men dependent on cocaine against 30 men
   without drug problems: the cocaine users ate MORE fat and carbohydrate and ate in a less controlled way, yet had less body fat; leptin went
   with the length of stimulant use: cocaine seems to change how the body stores fat, not appetite alone. Limits: small, men only, one city
   (Cambridge, UK), cross-sectional. Section m-stimulants; pages Cocaine.
10. **Was tobacco always seen as bad for you?** brandt_2026, PMC13233785. Historical review: in the second half of the 1700s blowing tobacco
   smoke into the rectum ("enema fumosum"), learned from Indigenous peoples of Acadia, was the most used way to revive people pulled from the
   water, recommended in France in 1740 and adopted by rescue societies, until doctors (Hunter 1776, Kite, Curry) doubted it; by the mid-1800s
   it was replaced. Limits: a history review (Resuscitation Plus, 2026); the old "successes" are anecdotes; nothing here is a treatment.
   Section m-stories; pages Nicotine.
11. **Was cannabis always an illegal street drug?** ribouletzemouli_2024, PMC11840289. Review of primary sources: hemp extract (Extractum
   Cannabis) was a pharmacy medicine for indigestion and stomach upset in Barcelona through the 1800s and early 1900s, until prohibition.
   Limits: one city's archives, varying quality; the authors' modern suggestions are hypotheses, not evidence that it works. Section m-stories
   (or m-cannabis); pages Cannabis.
12. **Is the pain relief from medical cannabis all down to the drug?** gedin_2022, PMC9706362. Meta-analysis of 20 placebo-controlled trials
   (1,459 people with pain): the PLACEBO arms alone gave a moderate-to-large drop in pain (Hedges g 0.64), larger in the better trials; media
   attention to the trials was high and strongly positive whatever they found. Limits: measures the placebo response, not cannabinoids against
   placebo (state the authors' background line: limited superiority of cannabinoids over placebo); small trials. Section m-cannabis; pages Cannabis.
13. **Is coffee bad for your mental health?** lucas_2014, PMC4213948. Three US cohorts (43,599 men, 164,825 women), 277 suicides: people who
   drank a few cups of coffee a day had about half the risk of suicide of those who drank little or none (RR 0.55 and 0.47). Limits:
   observational, health professionals, mostly white; never "coffee prevents suicide"; no amounts as advice. Crisis lines stay where the site
   puts them. Section m-everyday; pages Caffeine.
14. **Do babies born dependent on opioids need opioid medicine to get through withdrawal?** young_2023, PMC10433732. Cluster-randomised trial in
   26 US hospitals, 1,305 newborns: care centred on the baby eating, sleeping and being consoled (parents present, rooming in) cut the time to
   being ready to go home from 14.9 to 8.2 days and the share given opioid treatment from 52.0% to 19.5%, with no worse safety at three months.
   Limits: babies born at 36 weeks or later; open (not blinded) care. Children: the writer keeps it a care fact, no amounts. Section m-opioids;
   pages Opioids, Methadone-Buprenorphine.
15. **Is the whole world awash with opioid painkillers?** clark_2022, PMC10021698. Time series 1997-2017 of the morphine each country tells the
   UN drug board it needs and uses, against what people dying of cancer need: world supply rose, yet only 16% to 30% of countries estimated
   enough, almost all low- and middle-income countries far too little, with little change in 20 years. Limits: cancer deaths only (other pain
   not counted); estimates and reports, not patient data; the paper's need calculation uses a daily morphine figure: never quote it. Section
   m-opioids; pages Opioids.
16. **Is it pointless to quit smoking once you have lung cancer?** parsons_2010, PMC2809841. Systematic review (10 studies) of early-stage lung
   cancer: continuing to smoke went with about three times the death rate (HR 2.94) and more recurrence; modelled 5-year survival was 33% for
   people who kept smoking against 70% for those who quit (small-cell: 29% and 63%). Limits: observational studies, few; life-table model.
   Section m-everyday; pages Nicotine.
17. **Do arrests for weed stop people using it?** mian_2022, PMC10212252. 49 US states, 2002-2013 (national survey plus FBI arrest data, 592
   state-years): more cannabis-possession arrests went with people seeing more risk and harsher penalties, but NOT with less cannabis use.
   Limits: state-level, self-report; the risk finding weakens without the two 2012 legalising states. Section m-policy; pages Cannabis.
18. **Does legalising weed stop teenagers being arrested for it?** gunadi_2022, PMC9855298. FBI arrest data, 31 states, 2010-2019: legal
   recreational cannabis cut adult possession arrests (by 76% where there had been no decriminalisation, by 40% where there had), but showed
   no change in arrests of under-18s, and no narrowing of the Black-White gap. Limits: voluntary police reporting (Colorado and Florida left
   out); 9 legalising states. Section m-policy; pages Cannabis.
19. **Is a drink a day good for your heart?** csengeri_2021, PMC7982286. 107,845 Europeans followed about 14 years: even about one drink a day
   went with a 16% higher risk of atrial fibrillation (an irregular heartbeat that raises stroke risk), for beer, wine and spirits alike, while
   low drinking went with less heart failure: the heart is not one organ for alcohol. Limits: observational, self-reported drinking; no amounts
   as advice. Correction (Eur Heart J 2021;42(27):2711, PubMed only): a co-author's name order; nothing else. Section m-everyday; pages Alcohol.
20. **Does a drink only ever make your thinking worse?** benedek_2017, PMC5700800. Randomised, placebo-controlled: 70 young adults (beer or
   alcohol-free beer, mild intoxication): alcohol made executive control worse but made people BETTER at a creative word-association puzzle
   (Remote Associates Test), and did not change open-ended idea generation. Limits: one small lab study, one puzzle type, mild intoxication
   only; never advice to drink (no amounts). Section m-everyday; pages Alcohol.
21. **Is everyone your age smoking, drinking and getting high?** rioufranca_2010, PMC2858117. 731 French university students: 84%
   overestimated how many peers smoked, 55% cannabis, 37% alcohol and 56% binge drinking; students who had seen cannabis prevention campaigns
   overestimated cannabis and tobacco use MORE. Limits: one country, 12 classes, cross-sectional. Section m-policy (campaigns); pages General,
   Alcohol, Cannabis, Nicotine.
22. **Do ADHD stimulants push people with bipolar disorder into mania?** ermis_2026, PMC13034203. 17,971 people with bipolar disorder in
   Swedish registers, each compared with themselves: periods with a stimulant added to their mood medicine had fewer psychiatric admissions
   (aHR 0.89) and substance-related admissions (0.75), and NO more mania admissions (0.93, interval includes 1). Limits: observational, people
   already on mood stabilisers or antipsychotics; the mania estimate is imprecise. Section m-stimulants; pages Methylphenidate, Amphetamine.
23. **Is tramadol a mild, safe painkiller?** li_2022, PMC8996663; bahardoust_2024, PMC13488824. 100,358 people with osteoarthritis in British
   Columbia: starting tramadol went with more deaths within a year than starting common anti-inflammatory painkillers (naproxen, diclofenac,
   Cox-2 inhibitors; hazard ratios 1.2 to 1.5), more hip fractures than diclofenac or Cox-2 inhibitors and more blood clots than diclofenac; against codeine, no difference (Li). Meta-analysis of 7 matched cohorts (1.9 million people):
   tramadol vs codeine, no difference in deaths or heart disease (Bahardoust). So: tramadol is as risky as codeine, a full opioid, not a "mild"
   one. Limits: observational, older patients. Li's correction (Arthritis Res Ther 2022;24:114): the abstract's last results sentence should
   read "No differences were observed between tramadol and codeine for all events"; write from the corrected sentence. Section m-opioids;
   pages Prescription opioids.
24. **Can people with a drug problem stop when life gives them a reason?** forray_2015, PMC4387084. 152 pregnant women using substances (US
   trial cohort): 83% stopped at least one substance during pregnancy, quitting alcohol, cannabis and cocaine more readily than cigarettes;
   after birth 80% of those abstinent restarted at least one, cocaine least (relapse a third of cigarettes'). Limits: women in a treatment
   trial; self-report checked by urine tests. Tell both halves: stopping is common, and support after birth matters. Section m-addiction;
   pages General, Cocaine, Cannabis, Alcohol, Nicotine.
25. **Is sniffing gas or aerosols a harmless cheap high?** berling_2025, PMC12319642. Review: sudden collapse after inhaling hydrocarbons
   (lighter gas, aerosols, fuels), 'sudden sniffing death', happens mostly in teenagers and young adults, during or right after use, almost
   always set off by exertion or fright; people who collapse alone are often found dead, while those whose collapse is seen and who get CPR
   and defibrillation at once survive far more often. Limits: narrative review; uncommon. The emergency steps are his own text (CLAUDE.md):
   the answer states the finding and points to the emergency numbers. Section m-everyday (or m-stories); pages Alkyl nitrites and inhalants.
26. **Did smoking bans ruin small bars and restaurants?** shafer_2017, PMC5719307. US employment data 1990-2014 (all states) and North Carolina
   counties 2001-2014: smoke-free laws did not shift jobs away from small restaurants and bars; the paper's background states such laws
   generally have a null or positive economic effect. Limits: employment only, not profits; observational panel. Section m-policy; pages Nicotine.
27. **Does opium protect the heart?** khalili_2021, PMC7778811. 9,990 adults of the Rafsanjan cohort in Iran, where a belief that opium
   protects the heart is common (the paper notes differing opinions): opium use went with higher odds of heart disease (OR 1.51) and heart
   attack (1.79), more with more use. Limits: cross-sectional; mostly men use it; ignore the paper's comparison of ways of taking it (routes
   compared: never). Section m-opioids; pages Opioids.
28. **Do people who have taken ecstasy end up socially withdrawn?** jones_2023, PMC9922292. 214,505 US adults (national survey 2015-2019):
   having ever used MDMA went with LOWER odds of difficulty dealing with strangers (aOR 0.92) and with social activities (0.90, 0.84); other
   drugs showed no link or worse odds. Limits: cross-sectional, small effects, cannot show cause; MDMA's risks (cl_mdma_* answers) stay.
   Section m-stimulants; pages MDMA.
29. **Should you avoid coffee after an operation?** eamudomkarn_2018, PMC6255780. Meta-analysis of 6 randomised trials (601 people after
   abdominal surgery): coffee shortened the time to the bowel working again (first bowel movement about 10 hours sooner, eating solid food
   about 15 hours sooner) and the hospital stay (by about three quarters of a day), with no harms reported. Limits: trials open, high risk of
   performance bias; small; the surgeon's instructions come first. Section m-everyday; pages Caffeine.
30. **Do overdoses only happen at home or at parties?** tiesman_2019, PMC9187154. US census of fatal work injuries 2011-2016: 760 people died
   of a drug overdose AT WORK; the rate rose 24% a year, highest in transport and mining, a third in workplaces with fewer than 10 staff, heroin
   the drug most often named (17%). Limits: rare (0.9 per million full-time workers); deaths at work only. Section m-opioids; pages Opioids,
   General.

## Left out after reading

- No body text in PMC (the PMC record exists, but its text is not in the open-access set the tool reads): Charlton 2004 (medicinal tobacco),
  Gardner 2006 (doctors in cigarette adverts), Scollo 2003 (all studies finding bans hurt bars were tobacco-funded), Johansen 2006 (wine and
  beer buyers' shopping), Bowdring 2023 (beer goggles in friends), Mennella 1993 and 2001 (beer and breastfeeding), Plunk 2019 (arrests after
  decriminalisation), Zeng 2019 and Xie 2021 (tramadol, JAMA), Schuler 2020 (opioid misuse motives by age), Nalini 2021 and Khademi 2012
  (Golestan opium cohorts), Baker 2020 (policing and HIV), Li 2024 (ADHD medicines and mortality, JAMA), Wong 2017 and 2011 (zolpidem sleep
  behaviours and media), Knaul 2019 (access to pain relief), Neighbors 2006 (student drinking norms).
- Already in data/: Köchling 2019 (beer before wine), Gomes 2017 (gabapentin and opioids), Arria 2017 (study drugs and grades), Danforth
  2018 (MDMA and autism), Bogenschutz 2022 (psilocybin and alcohol), Song 2017 (filter ventilation), Bonn-Miller 2017 (CBD labels), Lenoir 2007
  (sweetness over cocaine), Trivedi 2021 (naltrexone-bupropion for meth), Chang 2017 (opioids against other painkillers in emergencies),
  Volkow 2001 (meth and dopamine recovery), Hart 2012 (meth and thinking).
- Not a clean surprise: Bradford 2020 (evictions and drug deaths; a correction not readable here, a weaker county-level design); the marula
  and elephants paper (FEMS Microbes 2023: it does not refute the story); adolescents, psychedelics and suicidal thoughts (Sci Rep 2022:
  psilocybin lower, LSD higher); Australian workers (Health Promot Int 2025: "most people who use drugs are employed" is cited, not measured);
  MDMA and simulated rejection (a lab effect, no belief turned over); Kelly 2017 recovery prevalence (the site answers recovery without
  treatment); occupational overdose deaths (MMWR 2018, not a peer-reviewed journal); tobacco and medicine history in general (only Brandt 2026
  had open text).
