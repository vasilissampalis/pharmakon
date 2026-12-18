# Round h31, 18 December 2026 (fourth round of the day): notes for the writers

Twenty-eight myths, thirty-three papers, every one open access with its full text in PubMed Central (fetched by `scripts/editor/v65_pmc.py`
into the scratch folder `/home/claude/v65-scratch/h31/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The key of each paper is the first
author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the text folder (`ostling_2020` is
Östling, `lefevre_2010` is Lefèvre, `tronnes_2022` is Trønnes, `aguilarnavarro_2019` is Aguilar-Navarro, `ostapchec_2025` is Ostap-Chec,
`vanschalkwyk_2022` is van Schalkwyk; Crossref's own ids drop the accented letters, `stling_2020`, `lefvre_2010`, `trnnes_2022`). `li_2024` is
already used in data/ for another paper, so Li and colleagues on legal weed and workplace injuries (10.1001/jamahealthforum.2023.5438) are
`li_2024b` here (`todo_papers_1218d.py`, IDFIX). The surprise line below is what each abstract (and, where needed, the paper's own results)
states, read on PubMed and in the PMC text in the finder's session; the writer reads the paper itself. Limits are what a writer must keep in
the answer and on every card. Never amounts, doses or how to take anything (CLAUDE.md): where a paper reports amounts (ethanol in bee food,
parts per billion of a pesticide, urine caffeine, antipsychotic milligrams, opioid tablets), the answer says "a small amount", "more", "less"
and never gives a number to take. Records and surveys show links, not causes: say "linked to" unless the paper is a randomised trial. Subjects
with rules of their own: pregnancy (25; teenage pregnancy in 27), suicide (10, where it names deaths by suicide), children (3, 27): state the
finding, keep the harms plain, never give medical instructions. Each myth fits a section of `data/site/pages.json` "myths"; the drug pages it bears on follow (ids as
in data/site/questions.json).

1. **Do dealers secretly put fentanyl in cocaine and meth to get customers hooked?** kelly_2025, PMC12186731. Qualitative study: 30 people
   held in Rhode Island's prisons for making or selling drugs were interviewed (April to July 2023). Most named accidents as the way fentanyl
   gets into stimulants: drugs that look alike mixed up, and leftover fentanyl on the surfaces and tools where stimulants are bagged. Some had
   heard that it is added on purpose to make users dependent, but NONE knew of it first hand, and those who knew the markets best thought it
   unlikely, because it would mix two markets that pay better kept apart. The authors call the belief in deliberate lacing unsubstantiated.
   Limits: 30 people in one state, what sellers say; it does not measure how often contamination happens. Harm stated plainly: fentanyl does
   turn up in cocaine and meth and kills people who did not expect it, whatever the cause. Section m-stories; pages fentanyl-and-analogues,
   cocaine, methamphetamine.
2. **Do police drug busts make the streets safer from overdose?** kral_2025, PMC11923703. Cross-sectional space-time study of San Francisco,
   2020 to September 2023: 2,653 police drug seizures with a selling charge and 1,833 opioid overdose deaths. Within 100 metres of a seizure
   the risk of a fatal opioid overdose was higher the next day (RR 1.74, 95% CI 1.06-2.83), and stayed higher for 7 days (RR 1.27); the same
   pattern at 250 and 500 metres, fading with time and distance. The authors suggest enforcement may have the unintended effect of more
   deaths. Limits: one city, records only, a link not a cause: police may act where markets and overdoses are already busy; the authors' proposed
   reason, untested here, is that arrests push people to new sellers whose drugs are unpredictable. Section m-policy; pages fentanyl-and-analogues, heroin.
3. **Did the companies behind strong painkillers stay away from children?** yakubi_2022, PMC9639061. Qualitative content analysis of internal
   documents from opioid makers (Janssen, Purdue, Teva and others) released in the Oklahoma lawsuit, 1999 to 2017. The companies sought to
   recruit sports coaches and school nurses to encourage opioid use by children, planned to "reach early" as young as elementary school,
   made unbranded campaigns telling adolescents to ask for pain medicine, and pitched opioids to women as a health need. Unbranded campaigns
   were described outside as public health and inside as a way to sell more. Limits: documents show plans and aims; the authors confirmed some
   campaigns in public records, not every one, and the paper does not measure how many children were prescribed opioids because of them.
   Section m-opioids; pages prescription-opioids.
4. **Is breathing in someone else's weed smoke harmless, unlike tobacco smoke?** wang_2016, PMC5015303; chambers_2023, PMC10422186.
   Wang: in rats, one minute of secondhand cannabis smoke at levels like real-world tobacco smoke impaired the arteries' ability to widen
   (flow-mediated dilation) as much as tobacco smoke did, but the impairment lasted at least 90 minutes, much longer than after tobacco; it
   happened even with smoke from cannabis with no cannabinoids and without rolling paper, so it is the smoke itself, not THC. Chambers: in a
   national US panel of 5,035 adults surveyed in 2017, 2020 and 2021, the share who thought secondhand cannabis smoke safer than tobacco's
   rose from 35.1% to 40.2% (and daily cannabis smoking safer than daily tobacco smoking, from 36.7% to 44.3%). Limits: Wang is in rats and
   measures a short-term change in blood vessels, not heart disease in people; Chambers measures beliefs. Harm stated plainly. Section
   m-cannabis; pages cannabis.
5. **Do bans and taxes on vapes stop young people from smoking?** friedman_2024, PMC11681375; friedman_2022, PMC9796020. Friedman 2024:
   US national survey data 2016-2023, 242,154 adults aged 18-29: state bans on flavoured vapes were linked to 3.6 percentage points less daily
   vaping (about 80% less) and 2.2 points MORE daily cigarette smoking (about 22% more) than in states without bans. Friedman 2022: US survey
   data 2010-2019, 38,906 people aged 18-25: higher vape taxes went with less daily vaping but more recent cigarette smoking, mainly as dual
   use; higher cigarette taxes went with more vaping. Limits: observational (difference-in-differences) and self-report; policies came with
   others. Harm stated plainly: smoking cigarettes is more harmful than vaping, which is why a rise in smoking matters. Section m-policy; pages
   nicotine.
6. **Would giving heroin to prisoners end in overdoses and chaos?** liebrenz_2020, PMC7552491. Retrospective cohort: a Swiss open prison
   (120 places) that has offered heroin-assisted treatment since 2000; 1,885 men in 2000-2015, 97 of them treated with prescribed heroin. In
   15 years there was no opioid overdose death, no non-fatal overdose and no serious medical complication in the heroin group, and their work
   (days worked, sick days, wages) was comparable to other prisoners'. Limits: one small prison, records only, men only; those treated were
   selected, severely dependent people under medical care; it is not a trial. Section m-opioids; pages heroin.
7. **Is cannabis the only plant that makes a THC-like high?** chicca_2018, PMC6200358. A liverwort (a moss-like plant, genus Radula) makes
   perrottetinene, which resembles THC; Radula products are sold online as a legal high. The scientists made the compound and showed in mice
   that it reaches the brain and acts through the same cannabinoid receptor (CB1) as THC, with THC-like effects; the authors call it a
   psychoactive cannabinoid from a different plant group, an example of plants evolving cannabinoids separately. Limits: mouse and lab
   receptor work; effects in people are only what users report, which the authors describe as moderately active. No amounts. Section
   m-cannabis; pages cannabis.
8. **Is alcohol nothing but a poison for animals?** ostapchec_2025, PMC12644987; lynch_2017, PMC5507509. Ostap-Chec: honeybees infected
   with a common gut parasite (Nosema ceranae), given a choice, took a larger share of food with alcohol in it than healthy bees did; the
   stronger alcohol food shortened life, but less so in infected bees. The authors say this may be self-medication, though other explanations
   remain. Lynch: fruit fly larvae eating food with alcohol had about half the parasite load and were 24 times as likely to survive to
   adulthood when attacked by one kind of parasitic wasp; larvae did not seek out alcohol after an attack. Limits: laboratory insects; alcohol
   still harmed them at higher levels; nothing here applies to people. No amounts. Section m-everyday; pages alcohol.
9. **Do laws that charge dealers with murder after an overdose save lives?** carroll_2026, PMC13595761. Community-engaged scoping review
   (8 publications) with focus groups. Six of the eight suggest these drug-induced homicide laws stop people calling emergency services to
   an overdose; one found that friends and family of the person who died make up about half of those charged, and that charges follow mostly
   the deaths of white people. No study found that the laws save lives. Family members of people who died rejected the finding about calls.
   Limits: few studies, most exploratory; US only. Section m-policy; pages general, fentanyl-and-analogues.
10. **Is landing in hospital after a psychedelic trip a one-off with no lasting risk?** myran_2025, PMC11879370. Ontario, Canada, whole
   population 2006-2022 (11.4 million people): 7,953 people had an emergency visit or hospital stay involving hallucinogens. Within 5 years,
   6.1% of them had died against 0.6% of matched people from the general population (HR 2.57); the risk stayed raised in people with no
   recorded mental illness or other drug problem (HR 3.25); deaths by suicide (HR 5.23), drug poisoning, lung disease and cancer were all
   more common. Limits: it covers only people who needed hospital care, not everyone who takes psychedelics; records cannot show cause, and
   other drugs and illness may play a part. Harm stated plainly; suicide named only as the paper does, with no advice. Section
   m-psychedelics; pages psilocybin, lsd.
11. **Do news stories about magic mushroom therapy match what the trials found?** madden_2026, PMC13684485. Systematic review of 70 clinical
   trials (2014-2024) and 172 news articles (2014-2025). Both reported benefits about as often (70% of trials, 73% of articles), but trials
   stressed small samples (93% had fewer than 100 people) and limits, while articles presented benefits as established and named PTSD (43%)
   and anxiety (42%) though trials gave no or little evidence for them; only 30% of articles mentioned safety, and long-term safety was rarely
   studied (6% of trials). Limits: English-language media only; it does not judge whether psilocybin works. Section m-psychedelics; pages
   psilocybin.
12. **Does making prescription painkillers harder to get stop people buying them?** martin_2018, PMC5998052. Interrupted time series of 31
   large darknet markets, 2013-2016, around the US rescheduling of hydrocodone products in 2014: prescription opioid sales on US darknet
   markets rose after the change (13.7% of all drug sales by July 2016 against 6.7% expected without it), with no such change for other
   drugs or outside the US, and buyers moved to stronger opioids: fentanyl went from the least bought to the second most bought. Limits:
   darknet listings and feedback, not all buying; a link in time, not proof of cause. Harm stated plainly. Section m-opioids; pages
   prescription-opioids, fentanyl-and-analogues.
13. **Do harsh prison sentences for crack stop people using it?** walker_2018, PMC6267913. US national survey data before and after the 1986
   law that punished crack 100 times as harshly as powder cocaine (1985-1990, 21,296 people) and the 2010 law that cut the gap (2009-2013,
   130,574 people): crack use did not fall after the harsh law, while powder cocaine use and prescription drug misuse (which the law did not
   touch) did; after the gap was cut, crack use did not change. The authors conclude that use follows other things than sentences. Limits:
   self-report surveys that miss people in prison and without homes; few people use crack, so estimates are wide. Section m-policy; pages
   cocaine.
14. **Do teenagers on ADHD stimulants grow up to use cocaine or meth?** mccabe_2023, PMC10336617. US national cohort of 5,034 high school
   seniors followed to age 23-24: those treated with stimulants for ADHD were no more likely than their peers to start or use cocaine or meth
   as young adults; teenagers who MISUSED prescription stimulants (not their own treatment) were (aOR 2.64). Limits: self-report; students
   in school only; treatment measured once. Section m-stimulants; pages methylphenidate, amphetamine, cocaine, methamphetamine.
15. **Did Uber and other ride apps only make nights out safer?** conner_2021, PMC8190695; burtch_2021, PMC7875688. Conner: Houston, Texas,
   2007-2019 (23,491 crash injuries, 93,742 drink- or drug-driving convictions, 24 million Uber rides): after Uber came in 2014, crash injuries
   at peak Friday and Saturday night hours fell 23.8%, and impaired-driving convictions fell where rides were used (IRR 0.76). Burtch: 113 US
   cities as Uber arrived: no change in how many people drank, but binge drinking rose about 4% in densely populated cities. Limits: one city
   (Conner); survey self-report (Burtch); both observational. Harm stated plainly: more binges. Section m-everyday; pages alcohol.
16. **Do bans on alcohol never work?** chakrabarti_2024, PMC11140782. Bihar, a populous Indian state, banned alcohol in April 2016;
   national survey data compared with neighbouring states (difference-in-differences): frequent drinking among men fell 7.1 percentage
   points, overweight and obesity among men fell, and women reported less emotional (-4.8 points) and sexual (-5.5 points) violence from
   partners; the authors estimate 2.1 million fewer cases of partner violence. Limits: self-report of an illegal act may fall for that reason
   alone; the authors name harms they did not measure: black-market alcohol, more toxic home-made spirits such as methanol, and turning to
   other drugs. State both sides plainly. Section m-policy; pages alcohol.
17. **Do poor families spend cash handouts on drink, cigarettes and drugs?** yoo_2022, PMC9070980; steedle_2026, PMC13149014. Yoo:
   randomised trial (Baby's First Years), 1,000 low-income US mothers of newborns given $333 or $20 a month: after a year, no meaningful
   difference in their alcohol, cigarette or opioid use or in household spending on alcohol and cigarettes; less than 1% of the extra money
   went on alcohol and tobacco. Steedle: Alaska pays nearly every resident a yearly dividend on one day (about $1,500 each); 2009-2019, all
   36,556 trauma injuries and 43,170 deaths: no rise in injuries or deaths in the days after the payment. Limits: self-report in Yoo; one
   state in Steedle; the earlier answer on homeless people (dwyer_2023) is a different group. Section m-addiction; pages general, alcohol.
18. **Does winning the lottery make people drink and smoke more?** ostling_2020, PMC7082720. Swedish lottery players (3,344 answered of
   4,820), surveyed 5 to 22 years after winning prizes of up to $1.6 million that were assigned at random among comparable players: the size
   of the prize was not linked to smoking, drinking, exercise, diet or health. Limits: self-report, long after the win; Swedish players only;
   69% answered. Section m-everyday; pages alcohol, nicotine.
19. **Does a beer make any difference to mosquitoes?** lefevre_2010, PMC2832015. In Burkina Faso, malaria mosquitoes (Anopheles gambiae)
   were offered the body odour of volunteers before and after drinking beer (25 volunteers, 2,500 mosquitoes) or water (18 volunteers, 1,800
   mosquitoes): after beer, more mosquitoes took off and flew towards the volunteers; after water, no change; breath carbon dioxide and body
   heat did not explain it. The authors call beer a possible risk factor for malaria. Limits: small, short-term, one setting; attraction in a
   tube, not bites or infections. No amounts. Section m-everyday; pages alcohol.
20. **Do top athletes stay off caffeine because it counts as doping?** aguilarnavarro_2019, PMC6412495. Caffeine was a prohibited substance
   until 2004, then moved to the anti-doping agency's monitoring list. Of 7,488 urine samples from official Olympic-sport competitions in
   Spain, the share with caffeine rose from about 70.1% (2004-2008) to 75.7% in 2015, highest in cycling, athletics and rowing. Limits:
   one country; urine levels show use, not how much each athlete took or why. No amounts in the answer. Section m-everyday; pages caffeine.
21. **Are antipsychotic medicines given only to people with psychosis?** marston_2014, PMC4281533. UK primary care records, 2007-2011,
   47,724 people prescribed antipsychotics: fewer than half of those on older antipsychotics had a recorded psychosis or bipolar disorder;
   for newer ones the share ranged from 36% (quetiapine) to 62% (olanzapine); the others often had depression, anxiety, dementia, sleep or
   personality disorders, and 6% to 17% had none of these diagnoses. Prescribing was higher in women, older people and the most deprived
   areas. Limits: diagnoses as recorded in GP notes; no milligrams or durations in the answer. Section m-stories; pages general.
22. **Do people take all the strong painkillers they are given after surgery?** bicket_2017, PMC5701659. Systematic review of 6 studies (810
   patients, 7 kinds of operation): 67% to 92% of patients had opioids left over, and 42% to 71% of all tablets went unused, mostly because
   pain was controlled; 73% to 77% did not keep them locked away, and few disposed of them the recommended way. Limits: small studies,
   mostly US. Harm stated plainly: leftover pills in homes are a source for misuse by others. No tablet counts as advice. Section m-opioids;
   pages prescription-opioids.
23. **Are the school alcohol lessons paid for by the drinks industry neutral?** vanschalkwyk_2022, PMC8754310. Discourse analysis of teaching
   materials from three UK school programmes funded by the alcohol industry or its bodies (Drinkaware for Education, The Smashed Project
   funded by Diageo, Talk About Alcohol): they put the problem in individual choices and peer pressure, hardly mention marketing, price or
   availability, present drinking as a normal adult product to be mastered, and present harms selectively, in line with industry messaging.
   Limits: an analysis of the materials, not of what pupils learned or did; qualitative. Section m-policy; pages alcohol.
24. **Does drug treatment only work if you choose it yourself?** copeland_2007, PMC1904209. Records of 27,198 adults in Texas public treatment
   with cannabis as their main drug, 2000-2005: 69% were there under legal pressure; they were more likely to complete treatment and to report
   no cannabis use in the month before the 90-day follow-up than those who came by themselves. Limits: records only; the coerced group had less
   distress and got less intensive treatment, so groups differ; follow-up incomplete. Section m-addiction; pages cannabis.
25. **Does a prescribed opioid painkiller in pregnancy hold a child back at school?** tronnes_2022, PMC9297111. Norwegian cohort, 64,256
   children of mothers who had pain in pregnancy, 1,483 exposed to an opioid painkiller in the womb: fifth-grade national test scores in
   reading, maths and English were similar to those of children whose mothers took opioids only before pregnancy; small differences after
   first-trimester or longer use, which the authors say may not matter clinically. Limits: self-reported use, mostly short; prescribed
   painkillers, not heroin or treatment for opioid dependence. Pregnancy: state the finding, no advice on taking or stopping a medicine.
   Section m-opioids; pages prescription-opioids.
26. **Is legal weed harmless for safety at work?** li_2024b, PMC10891478. Research letter: US state data 2006-2020 (632 state-years),
   workers aged 20-34: legal recreational cannabis with shops was linked to about 10% more workplace injuries; legalisation without shops was
   not; the rise came 2 and 3 years after the law. The authors note earlier research found fewer injury claims among older workers. Limits:
   state-level data, not who used cannabis; a few years after each law. Harm stated plainly. Section m-cannabis; pages cannabis.
27. **Do youth programmes with drug and sex education keep at-risk teenagers out of trouble?** wiggins_2009, PMC2714682. England, 2,724
   young people aged 13-15 judged at risk, at 54 youth sites: an intensive youth development programme with sex and drugs education did not
   cut monthly drunkenness or weekly cannabis use at 18 months, and young women in it more often reported pregnancy (16% against 6%); the
   authors say some results suggest harm. Limits: matched comparison, not randomised; the authors say their methods may explain part of it.
   Section m-policy; pages general, cannabis, alcohol.
28. **Do bees steer clear of nicotine-like pesticides in their food?** arce_2018, PMC6125916. Whole bumblebee colonies foraged for 10 days
   on feeders with no pesticide or with field-realistic levels of thiamethoxam, a neonicotinoid (a pesticide that acts on the same nicotinic
   receptors that nicotine does, which the paper notes are tied to learning and memory): bees visited the pesticide feeders more and more over
   time, and kept finding them after the feeders were moved. Limits: an enclosed experiment; it shows a growing preference, not addiction.
   No amounts. Section m-everyday; pages nicotine.

## Corrections and retractions

- None retracted, none corrected: Crossref (data/auto/papers/crossref-myths-1218d.json, 33 of 33 answered, no retraction and no update
  recorded) and PubMed (CommentsCorrections read for every PMID: no erratum, retraction or expression of concern).

## Left out after reading

- Not in PMC with body text: Gertsch 2008 PNAS (beta-caryophyllene in black pepper as a dietary cannabinoid) and Gertsch 2010 Br J Pharmacol
  (cannabinoids beyond the cannabis plant), both "no body text in the PMC record", so myth 7 has one paper; Horký 2021 J Exp Biol (wild
  trout drawn to methamphetamine), Petticrew 2018 Drug Alcohol Rev (industry misleading on alcohol and cancer): not in PMC.
- Already in data/ (DOI found by grep): Degenhardt 2008 PLoS Med, Lenoir 2007 PLoS One, Pletcher 2012 JAMA, Kepple 2012 J Stud Alcohol Drugs,
  Oliva 2020 BMJ, Maust 2023 JAMA Netw Open, Simonsson 2021 Sci Rep, Bouso 2022, Wyper 2023 Lancet, Hadland 2019, Smith 2022 PLoS One, Sun
  2017 J Sex Med, Dwyer 2023 PNAS, Tilhou 2023, Vickers-Smith 2025, Krieger 2018, Shade 2025, Day 2018, Coney 2025, Nguyen 2025, Brandt 2026.
- Myth already answered on the site (questions.json, simple.json, data/auto and earlier rounds): fentanyl test strips, naloxone and risk-taking,
  touching fentanyl, cigarette filters, sugar and cocaine, caffeine and bees, drug testing at work and at school, anti-drug ads, compulsory
  treatment, falling street prices, poppers and the eyes, nutmeg, beer before wine, hangovers and dehydration, microdosing, DMT and the pineal
  gland, cannabis and creativity, tianeptine, loperamide, recovery without treatment, medical cannabis laws and overdose, Oregon's
  decriminalisation, quitting smoking and mood, MDMA and water, levamisole, EVALI, indica and sativa, cluster headaches, AA, addictive
  personality, codeine, ayahuasca harms, fentanyl-laced weed, popcorn lung, pets and weed, edible labels, cocaine and the heart. So Yoo and
  Steedle are asked for mothers and a whole state (not homeless people), and Walker for sentencing (not crack against powder).
- Not a clean surprise or too weak: Lindenfeld 2022 (drug courts and fewer overdoses: what a reader would guess), Hiller 2021 (juvenile drug
  courts), Magier 2020 (school discipline and cannabis: mixed, alerting police went with less use), Li 2025 JAMA Psychiatry (ADHD medicine
  benefits weakening; the site has ADHD medicine and crime), Ritvo 2023 and Huff 2023 (benzodiazepine long-term symptoms; an automatic answer
  covers it), Kozor 2014 (cocaine and the arteries; 20 users), Mellner 2022 (psychedelics and sick days; a tiny difference), Pedersen 2019
  (one woman's story of early iatrogenic morphine addiction), Guly 2011 (medicinal brandy; history with no myth turned), Davis 2021 (foster care
  and psychiatric medicines; no clear difference from peers), Schwabe 2023 (THC labels; amounts), Keesey 2025 (methanol and fly courtship;
  the site has flies), Galanie 2015 (opioids made by yeast; close to the earlier myth on morphine without poppies), Grotenhermen 2017 (a
  comment).
