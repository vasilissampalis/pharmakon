# Round h32, 18 December 2026 (fifth round of the day): notes for the writers

Twenty-seven myths, thirty-five papers, every one open access with its full text in PubMed Central (fetched by `scripts/editor/v65_pmc.py`
into the scratch folder `/home/claude/v65-scratch/h32/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The key of each paper is the first
author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the text folder (`kuster_2013` is
Küster; Crossref's own id drops the umlaut, `kster_2013`, fixed in `todo_papers_1218e.py`, IDFIX). No key here was taken in data/ (grep of each).
The surprise line below is what each abstract (and, where needed, the paper's own results) states, read on PubMed and in the PMC text in the
finder's session; the writer reads the paper itself. Limits are what a writer must keep in the answer and on every card. Never amounts, doses
or how to take anything (CLAUDE.md): where a paper reports amounts (painkiller doses before a race, metal concentrations, cigarette butts per
litre for fish, diclofenac in carcasses, opioid doses, sleeping-pill doses), the answer says "a small amount", "more", "less" and never gives a
number to take. Records, surveys and models show links, not causes: say "linked to" unless the paper is a randomised trial. Subjects with rules
of their own: pregnancy and newborns (9), sexual assault (1: state the finding, no instructions), deaths (10, 14, 20). Each myth fits a section of
`data/site/pages.json` "myths"; the drug pages it bears on follow (ids as in data/site/questions.json).

1. **If you think your drink was spiked, was it a date-rape drug like GHB?** dalaker_2024, PMC11236145. Prospective study at an Oslo emergency
   clinic (September 2018 to May 2019): 100 patients aged 16 or older who came within 48 hours of a suspected drink spiking gave blood (and 72
   urine) samples, tested for 20 recreational drugs and for GHB by a specific method. GHB was found in NO ONE. Drugs the patient had not reported
   were found in 15 (clonazepam, MDMA, amphetamine, THC, cocaine and others); alcohol in 69, all of whom said they had drunk, and blood alcohol
   was higher in those with no unreported drug. Limits: one clinic, 100 people; median 5 hours after the event, so a short-lived drug such as GHB
   could be gone; an unreported drug may have been taken knowingly and not said. Harm stated plainly: spiking does happen (15 here), and feeling
   far drunker than expected is dangerous whatever the cause. Section m-stories; pages ghb-gbl, benzodiazepines, alcohol, general.
2. **Are supplements for sex, weight loss or muscles just herbs and vitamins?** tucker_2018, PMC6324457. Every US FDA warning on tainted
   supplements 2007-2016: 776 supplements contained unapproved real drugs, mostly products for sexual enhancement (sildenafil, the drug in
   Viagra), weight loss (sibutramine, withdrawn for heart risk) and muscle building (synthetic steroids); 157 (20.2%) held more than one, and
   some were found again after a warning. Limits: only products the FDA caught and warned about, not a sample of all supplements; no count of
   people harmed. Correction: an erratum (JAMA Netw Open 2018;1(7):e185765), read with the paper. Section m-everyday; pages general.
3. **Will bar staff refuse to serve someone who is obviously drunk?** hughes_2014, PMC3995285. 73 randomly chosen pubs, bars and nightclubs in a
   city in North West England (Liverpool), UK law forbids serving drunk people: actors playing highly drunk young people were served alcohol in
   83.6% of attempts; even in the best-run bars 66.7%; staff often saw the signs and served anyway, and in 18% of sales tried to sell a double.
   Limits: one city, one night-time test per venue, actors not real drunk people. Section m-policy; pages alcohol.
4. **Is a painkiller before a marathon a harmless way to run through the pain?** kuster_2013, PMC3641448. Bonn marathon 2010, 3,913 of 7,048
   runners answered: 49% had taken a painkiller (mostly over the counter) before the race; they had almost five times as many adverse events
   (risk difference 13%; quitting the race for stomach and gut trouble was commoner), and the 9 who went to hospital had all taken one
   (3 kidney failure after ibuprofen, 4 bleeds and 2 heart attacks after aspirin); none in the group that took none. Limits: an online survey,
   self-reported, after the race; no randomisation. The paper's dose analysis is NOT for any answer or card. Section m-everyday; pages general.
5. **Does paracetamol (Tylenol) help back pain?** machado_2015, PMC4381278. Systematic review and meta-analysis of 13 randomised placebo-
   controlled trials (to December 2014): "high quality" evidence that paracetamol is no better than a dummy pill for low back pain (pain,
   disability, quality of life), and gives only a small effect, not clinically important, for hip or knee osteoarthritis; people taking it were
   nearly four times as likely to have abnormal liver tests, of uncertain importance. Limits: short-term trials; says nothing of other pains
   such as headache. Section m-everyday; pages general, prescription-opioids.
6. **Can a pill you know is fake still ease your pain?** carvalho_2016, PMC5113234. Randomised trial in Portugal, 97 adults with chronic low
   back pain: three weeks of pills openly labelled as placebo (told so, with an explanation of placebo effects) added to usual care reduced
   pain (1.5 against 0.2 points out of 10) and disability more than usual care alone; the usual-care group improved too once given the pills.
   Limits: small, short, not blinded (it cannot be), self-reported outcomes; a 3-year follow-up by the same group (Pain 2023, not in this round)
   found no lasting effect. Correction: an erratum (Pain 2017;158(2):365), read with the paper. Section m-everyday; pages general.
7. **Does medical cannabis help people with cancer eat and put on weight?** simon_2022, PMC8818598. Systematic review and meta-analysis, 10
   studies (4 randomised trials, 6 non-randomised): low-quality evidence of NO significant benefit of cannabinoids for weight gain, appetite or
   quality of life in cancer-related wasting (cachexia); in one meta-analysis quality of life was worse with cannabinoids than with the comparison.
   Limits: few small studies, low quality, mostly THC pills (dronabinol) rather than smoked cannabis. Section m-cannabis; pages cannabis.
8. **Does cocaine damage the brain for good?** connolly_2013, PMC3601087; hirsiger_2019, PMC6412021. Connolly: cross-sectional MRI of 43
   abstinent cocaine users (1 to 102 weeks off) and 43 controls: less grey matter went with more years of use, but more grey matter
   went with longer abstinence, and after about 35 weeks the users' volumes matched, then exceeded, the controls'. Hirsiger: Zurich, 29 cocaine
   users and 38 controls scanned twice, use measured in hair: in the 15 who cut down, the thinner frontal cortex thickened
   again and thinking improved; in the 14 who kept using it tended to thin further. Limits: small samples; Connolly is cross-sectional (different
   people at different times, not the same brains recovering); neither proves full recovery of every function. Harm stated plainly: cocaine use
   is linked to thinner frontal cortex while use goes on. Section m-stimulants; pages cocaine.
9. **Can a common painkiller wipe out wild animals?** green_2007, PMC1930156; prakash_2012, PMC3492300. Diclofenac, an anti-inflammatory
   painkiller given to cattle, kills vultures that eat the carcasses (kidney failure). Green: liver samples from cattle carcasses in India
   (2004-2005) held enough diclofenac to explain the observed crash of the oriental white-backed vulture (expected declines of 80-99% a year
   against 48% a year observed). Prakash: by 2007 that vulture was at 0.1% of its early-1990s numbers; after India banned veterinary use of
   diclofenac in 2006, surveys in 2011 showed the declines had slowed and may have reversed for one species. Limits: models built on carcass
   sampling; the ban was incompletely applied. Animals, not people. Section m-everyday; pages general.
10. **Is the cloud from a vape just harmless water vapour?** olmedo_2018, PMC6066345. 56 e-cigarettes of daily users in Maryland: metals in the
   aerosol and the tank were far higher than in the refill liquid (nickel, chromium, lead, zinc), showing they come from the heating coil; for
   chromium, manganese, nickel and lead close to half or more of the aerosol samples exceeded health-based limits for breathing in. Limits: one
   US state, a laboratory measure of the aerosol, not of what reached the users' lungs or of disease. Harm stated plainly; no amounts
   on any card. Section m-everyday; pages nicotine.
11. **Do sweeps of homeless camps push people who use drugs towards housing and safety?** hayashi_2026, PMC13606962; zwick_2025, PMC12205401.
   Hayashi: Vancouver prospective cohort, 154 unhoused people who use drugs: those forcibly displaced were far LESS likely to leave homelessness
   (adjusted hazard ratio 0.07), and those whose belongings were taken too (0.35). Zwick: a decision model of 400 simulated adults with opioid
   use in Massachusetts encampments: sweeps gave more deaths, fewer weeks in treatment and higher costs than leaving the camp alone; housing
   without a treatment requirement saved the most lives. Limits: Hayashi observational, one city; Zwick a model, not observed outcomes. Section
   m-policy; pages general, heroin, fentanyl-and-analogues.
12. **Are pregnant women and newborns drug-tested only when there are signs of drug use?** choi_2026, PMC13071810; schoneich_2023, PMC9996400.
   Choi: systematic review and meta-analysis (16 studies 1993-2023, 6 pooled, over 50,000 women or infants): Black women and their babies were
   2.58 times as likely as white ones to be drug-tested (95% CI 2.03-3.29); earlier studies found more reports to child welfare and removals of
   Black and Hispanic children. Schoneich: 26,366 births at one Midwestern US academic centre, 2014-2020: when no test had been done in pregnancy,
   7.3% of Black newborns against 1.9% of white newborns were tested; tests of white newborns were more often positive for opioids, those of Black newborns for THC;
   no change after recreational cannabis was legalised. Limits: US studies; the reasons for testing were not all recorded. Pregnancy and newborns:
   state the finding, no advice. Section m-policy; pages general, cannabis.
13. **Can someone on long-term opioid painkillers easily find a new family doctor?** lagisetty_2019, PMC6628590. Simulated-patient ("secret
   shopper") calls to 194 primary care clinics in Michigan, 2018, for a patient on long-term opioids whose doctor had retired: 40.7% said their
   doctors would not prescribe opioids to the patient and 17.0% wanted more information first; larger clinics accepted more often; insurance
   made no difference. Limits: one state, telephone answers by staff, not what doctors would do in the room. Section m-opioids; pages
   prescription-opioids.
14. **Is growing weed natural and harmless to wildlife?** bauer_2015, PMC4364984; gabriel_2015, PMC4633177. Bauer: aerial imagery of four
   north-western California watersheds: water taken for cannabis growing could cut stream flow in the dry season by up to 23% in the least
   affected watershed and exceed the whole low flow in others, with likely lethal effects on protected salmon and steelhead trout and sensitive amphibians.
   Gabriel: necropsies of 167 fishers (a rare forest carnivore) in California: 10% died of poisoning, and all 13 poisoned fishers had illegal
   ("trespass") cannabis grows and their poisons within their home ranges; poisoning deaths rose 57% in the last three years. Limits: illegal
   outdoor grows in one region; Bauer estimates demand from plant counts, not measured diversions. Correction: Bauer has a correction (PLoS One
   2015;10(9):e0137935, recorded by Crossref and PubMed), read with the paper. Section m-cannabis; pages cannabis.
15. **Does letting bars stay open later spread drinkers out and calm the streets?** kypri_2011, PMC3041930; rossow_2012, PMC3380552. Kypri:
   Newcastle, New South Wales, pubs made to close at 3 or 3.30 am: night-time assaults fell 37% against a similar area without the change. Rossow:
   18 Norwegian cities, 2000-2010: each extra hour of opening went with about 16% more violence, and each hour less with about as much less.
   Limits: observational; other changes came with the hours. Section m-policy; pages alcohol.
16. **Do psychedelics work by switching off the brain's 'ego network'?** girn_2026, PMC13099416; gattuso_2023, PMC10032309. Girn: a mega-analysis
   of 11 brain-scan datasets (267 people, five psychedelics, five countries) reanalysed the same way: the main common effect was MORE connection
   between brain networks; the drop inside the default mode network that single studies made famous was only weak to moderate and varied across
   drugs and networks. Gattuso: a systematic review finds the default mode network disrupted during the drug, but how central this is to any
   treatment benefit is unclear. Limits: scans during the drug, in healthy volunteers mostly; brain scans do not show what the experience or a
   benefit is. Section m-psychedelics; pages psilocybin, lsd, dmt-ayahuasca, mescaline.
17. **Is the brain shrinkage from heavy drinking permanent?** gonzalez_2026, PMC12765173; petit_2026, PMC13002915. Gonzalez: US NCANDA study,
   690 people aged 12-29 scanned up to 10 times over 10 years: more binge drinking went with grey and white matter loss, and cutting down went
   with less shrinkage; those who went from frequent to infrequent binges had larger corpus callosum volumes than those who kept on. Petit: 37
   patients with severe alcohol use disorder scanned at the start and end of three weeks of supervised detoxification: grey matter volume rose
   fast across widespread forebrain areas as inflammation fell (some areas did not). Limits: Gonzalez observational; Petit small, three weeks, no
   proof of full recovery. Harm stated plainly: heavy drinking is linked to brain loss. Section m-everyday; pages alcohol.
18. **Are cigarette butts harmless litter?** slaughter_2011, PMC3088407. US EPA standard fish tests: water in which smoked cigarette butts had
   soaked killed half of the marine and freshwater fish at about one butt per litre; even unsmoked filters were toxic. Cigarette butts are the
   commonest litter (an estimated 4.5 trillion a year). Limits: a laboratory test of acute toxicity in two fish species, not of rivers or seas.
   No figure on any card. Correction: an erratum (Tob Control 2011;20(6):418), read with the paper. Section m-everyday; pages nicotine.
19. **Is it too late for older people who have taken sleeping pills for years to stop?** martin_2017, PMC5282809. From the EMPOWER cluster-
   randomised trial in Quebec: older adults (65-95) on long-term benzodiazepines who were mailed an educational booklet on their harms (27% of all who got it stopped within 6 months in the trial): six months later 32%
   of those with mild cognitive impairment and 38% of those without had stopped completely, and memory problems did not
   stop the booklet working. Limits: this paper looks only at the booklet group by memory status; the main trial's comparison with usual care is
   in another paper; stopping was done with doctors and pharmacists. Never tapering instructions. Section m-everyday; pages benzodiazepines.
20. **Are immigrants with drug problems more likely to die from drugs?** lundgren_2019, PMC6844649. Swedish registry study 2003-2017: 15,012
   people assessed for substance problems (Addiction Severity Index) linked to deaths: those born outside the Nordic countries (most often Iran,
   Somalia, Iraq, Chile) were 61% LESS likely than Swedish-born people to die of drugs other than alcohol, and those with parents born outside the
   Nordic countries 54% less; people born in other Nordic countries were 1.76 times as likely. Limits: people who reached Swedish services, not all
   people; one country. Section m-stories; pages general, heroin.
21. **Are long-used prescription medicines like some antidepressants and bladder pills harmless for the brain?** coupland_2019, PMC6593623. Nested
   case-control study in English general practices: 58,769 people with dementia and 225,574 matched controls aged 55 or older: the most use of
   strongly anticholinergic medicines over 1 to 11 years went with 49% higher odds of dementia (adjusted OR 1.49), clearest for anticholinergic
   antidepressants, bladder antimuscarinics, antipsychotics, antiparkinson and antiepileptic drugs; antihistamines were not clearly linked. If
   causal, about 10% of dementia diagnoses. Limits: observational; the illnesses treated may themselves be early signs of dementia. No advice to
   stop any medicine. Section m-everyday; pages general.
22. **Can you get drunk by soaking your feet in vodka?** hansen_2010, PMC3001960. BMJ Christmas self-experiment by three adult authors: feet in
   vodka for three hours; blood alcohol stayed below detection and no sign of drunkenness: the Danish urban myth is a myth. Limits: three people,
   not blinded, a light-hearted paper (peer-reviewed). Section m-everyday; pages alcohol.
23. **Did tobacco companies stay out of video games?** mcdaniel_2019, PMC6657901. Internal tobacco industry documents: companies saw video games'
   appeal to young people from 1980, put arcade and video games into bar and event promotions to reach young adults and collect names for
   marketing lists, and onto brand websites. Limits: documents show plans and some campaigns, not their effect on smoking. Section m-policy;
   pages nicotine.
24. **Would paying welfare on different days stop payday drug binges without other harm?** richardson_2021, PMC8176782. Randomised trial in
   Vancouver, 194 income-assistance recipients whose drug use rose on payment day: moving their payment off the common day (or splitting it in
   two) lowered the odds of a rise in drug use around payday (adjusted OR 0.38 and 0.44), BUT the group paid on a different day reported more
   exposure to violence (OR 2.71). Limits: small, six months, self-report; the authors call the results complex. Section m-policy; pages general.
25. **Does explaining addiction as genetic make people less judgemental?** siddiqui_2023, PMC9830773. Online experiment, 252 US adults: news
   articles explaining opioid or methamphetamine addiction as genetic, or as not genetic, made no difference to stigma; the belief that addiction
   is a separate category of person went with stigma more strongly than the belief that it is biological. Limits: one online sample, one short
   article; measures attitudes, not behaviour. Section m-addiction; pages general, prescription-opioids, methamphetamine.
26. **Does cocaine only harm the people who use it?** rivadeneyra_2023, PMC10439211. Spatial regression across Colombia's municipalities:
   coca crops were linked to forest loss nationally, and in two of four regions coca appears to cause it, with spillover to nearby
   municipalities (laundering through cattle ranching, airstrips, routes). Limits: statistical models of satellite and crop data; in two regions
   no link; other drivers of deforestation matter. Section m-stimulants; pages cocaine.
27. **Is a smoker's home harmless for the dog or cat?** cerquetella_2026, PMC13085830. Scoping review, 26 articles: of 11 studies of cancers,
   breathing and heart diseases in dogs and cats, over half found significant links with secondhand smoke; nicotine's breakdown product cotinine
   was found in pets' blood, urine, fur and amniotic fluid; no study of vape aerosol in pets. Limits: a scoping review of free-text papers only,
   inconsistent studies, mostly observational. Section m-everyday; pages nicotine.

## Corrections and retractions

- None retracted, none with an expression of concern: Crossref (data/auto/papers/crossref-myths-1218e.json, 35 of 35 answered, no retraction)
  and PubMed (CommentsCorrections read for every PMID).
- Four errata, each to be read with its paper: Bauer 2015 (PLoS One 2015;10(9):e0137935; Crossref records it as a correction, so papers.json
  carries it as "updates"); Tucker 2018 (JAMA Netw Open 2018;1(7):e185765), Carvalho 2016 (Pain 2017;158(2):365) and Slaughter 2011 (Tob Control
  2011;20(6):418), recorded by PubMed only.

## Left out after reading

- Myth already answered on the site (questions.json, simple.json, data/auto, data/claims and earlier rounds): words like "addict" and clinicians'
  judgements (Martinelli 2020, no effect of wording; the site has "Do words about drug use change how others see a person?"), study drugs and
  'smart drugs' (Bowman 2023), coffee and dehydration (Killer 2014, on site), dopamine as the pleasure chemical (Liggins 2012; cl_gen_dopamine),
  moderate drinking and the brain (Topiwala 2017, Daviet 2022, on site), the alcohol flush and cancer (Brooks 2009, on site), legal weed and young
  people's use (Nadareishvili 2025, Georgia), contingency management, banknotes and cocaine, polonium, nitrous oxide nerve damage, waterpipes,
  semaglutide and drinking (on site), cannabis and the lungs (Stefani 2020), alcohol and cancer awareness (Buykx 2016), heat and cocaine deaths.
- Not a clean surprise or too weak: Atkinson 2018 (closing hours, a simulation), Sathornviriyapong 2016 (opioids and survival at the end of life;
  about doses), DeChant 2020 (handler knowledge and detection dogs; no change in false alerts, no drug myth), Syros 2022 and Darouiche 2026
  (pharmacies stocking buprenorphine), Belzunegui-Eraso 2020 (well-informed teens use more; cross-sectional), Østby 2016 (sick leave and
  drinking; genetic confounding), Mehta 2018 (a month off alcohol; a reader would guess), Wang 2019 (cannabinoids and cancer appetite; its
  conclusion runs past its own confidence interval), Dmochowski 2021 (anticholinergics; Coupland 2019 is larger and independent), Young-Wolff
  2025 (cannabis retailers' advice in pregnancy; mixed), Sprague 2022 (COVID payments and overdoses; a change point, many causes), Walker 2011
  and Saxov 2023 (who drinks in pregnancy; no clean reversal), Tomasik 2021 and Costa 2017 (needles found in the street; no count of infections).
- Not in PMC's open-access set or no DOI: Hoffman 2016 PNAS (false beliefs about Black patients' pain), Cunningham 2016 (Native American drinking
  belief), Kim 2021 JAMA Intern Med (coffee and arrhythmia), Rogers 2010 (caffeine and withdrawal reversal), Mennella 2001 (alcohol and
  lactation, no DOI).
