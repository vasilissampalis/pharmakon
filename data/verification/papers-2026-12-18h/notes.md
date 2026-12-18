# Round h35 (18 December 2026, eighth round of the day): notes for the writers

Twenty-five new myths and three patches, thirty papers, every one open access with its full text in PubMed Central (fetched by
`scripts/editor/v65_pmc.py` into the scratch folder `/home/claude/v65-scratch/h35/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The
key of each paper is the first author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the
text folder (`laup_2022` is La-up, `kerrgaffney_2025` Kerr-Gaffney, `vanamsterdam_2020` van Amsterdam; Crossref's ids drop only the hyphen
and the space). Two keys need IDFIX in `todo_papers_1218h.py`: Crossref drops the z-caron of Petruželka (`petruelka_2020` becomes
`petruzelka_2020`), and `dolder_2016` is taken in data/ by another paper (Dolder, P. C., 2016, the pharmacokinetics of oral LSD,
data/references/psychedelics.json), so Dolder, P. C., 2016 (fear recognition and empathy) is keyed `dolder_2016b`. The surprise line below is
what each abstract (and, where needed, the paper's own results) states, read on PubMed and in the PMC text in the finder's session; the writer
reads the paper itself. Limits are what a writer must keep in the answer and on every card. Never amounts, doses or how to take anything
(CLAUDE.md): where a paper reports amounts (lorazepam and zolpidem in catatonia and brain injury, pharmaceutical GHB in the detox wards,
caffeine in the two trials, the self-chosen ayahuasca, the LSD, MDMA and psilocybin in the laboratory and OCD trials, the psilocybin against
the nicotine patch, alkaloid contents of kratom, nitrous oxide amounts, cocaine concentrations in seized cannabis), the answer says "a
session", "a small amount", "more", "less" and never gives a number to take; purity percentages of seized meth are not doses and may stand
as plain shares. Records, surveys and models show links, not causes: say "linked to" unless the paper is a randomised trial (the myths are
numbered below as in this file, not as myths.tsv's rows: both papers of myth 8 are randomised, double-blind trials; 13 and 21 are
placebo-controlled laboratory trials, the psilocybin arm of 21 open-label; 12 is a randomised laboratory experiment; 20 is a small
randomised phase 1 trial; 27 is an open-label randomised pilot; 7 is a matched comparison, not randomised). Subjects with rules of their
own: deaths (4, 10, 11, 25: overdose deaths, a worker's death, ecstasy deaths, deaths in intensive care), suicide (none as a subject; myth
20 reports suicide-severity scores as a safety measure only), mixing (11, only as risk facts), children (none; myth 22 is about pets). Each myth fits a section of `data/site/pages.json` "myths"; the drug pages it bears on follow.

1. **Do pills like Valium and Ambien only ever knock people out?** bot_2026 (PMC13327237) and zhang_2021 (PMC8226545). Bot: systematic
   review and meta-analysis of 53 studies, mostly case series, of benzodiazepines (mostly lorazepam) for catatonia, a state in which a person
   may freeze, stop speaking or stop eating: remission in 55% and response in 77%, usually within a week; on the rating scale a very large
   improvement. Zhang: retrospective record study of 146 people in a US rehabilitation programme for disorders of consciousness after brain
   injury (traumatic, anoxic or stroke); of 95 given a trial of zolpidem (Ambien) or lorazepam, 11 (11.6%) responded with clear functional
   improvement, enough for the drug to be continued; none of the 11 with stroke responded; after oxygen-starvation injury lorazepam worked in
   4 of 14 and zolpidem in none of 30. Limits: Bot's evidence is mostly uncontrolled case series (the authors call for controlled trials) and
   catatonia is treated in hospital, never at home; Zhang is one centre's records, without a comparison group, and most people did not
   respond (some just fell asleep); the paradox is rare and unexplained. Never doses or how to take. Section m-stories; pages benzodiazepines.
2. **Do the scientists who study drugs stay away from them?** ompad_2024 (PMC11295455). Online survey of 669 drug researchers in 43 countries
   (89% with postgraduate education, 79% in academia): 86% had used drugs in their lifetime and 47% in the past three months; of those who had
   used, 59% had told colleagues at their institution, 25% had told research participants and 11% had disclosed it in their published work;
   write-in answers describe stigma and professional risk as reasons for silence, and the view that the silence narrows research. Limits:
   targeted, not random, recruitment, so the shares describe those who answered; 'drug use' includes any drug the respondents counted
   (alcohol is not the point of the paper; the writer checks the paper's definition); nothing on how much or how often beyond those time
   frames. A non-judging subject: no names, no suggestion of bias either way. Section m-stories; pages general.
3. **Were pharmacies just innocent middlemen in the opioid crisis?** chiu_2023 (PMC10713840). Content analysis of Walgreens' internal
   documents released in litigation (Opioids Industry Document Archive, 1997-2020): stores filled opioid prescriptions without resolving
   'red flags', managers pressed pharmacists to fill more opioid prescriptions, distribution centres did not investigate very large orders,
   and drug companies sponsored pharmacists' continuing education that promoted opioid pain treatment. Limits: one chain, documents selected
   by litigation, a qualitative reading; it shows practices, not how many deaths they caused; lawsuits are the paper's context, not its
   finding; the answer names no individual. Section m-opioids; pages prescription-opioids, general.
4. **Are overdose deaths in the US still climbing every year?** friedman_2026 (PMC13486926; the published version of a medRxiv preprint,
   cite the journal). National death records (CDC WONDER, 1999-2024): the US overdose death rate fell 24.4% from 2023 to 2024, driven by
   fewer deaths involving illicitly made fentanyl, with or without stimulants; the 'fourth wave' (fentanyl with stimulants) fell for the first
   time; Black Americans had the largest fall (29.3%) but still died at 1.5 times the national rate; American Indian and Alaska Native people
   had the highest rate (2.15 times the national rate) and a smaller fall; deaths involving stimulants without fentanyl, and those involving
   xylazine, are a growing share. Limits: one year of decline, causes not tested (the paper does not say why); the crisis is not over; deaths
   are a special subject (plain, kind words; where to get help). Section m-opioids; pages fentanyl-and-analogues, heroin, general.
5. **Is psilocybin a far stronger antidepressant than ordinary pills?** hieronymus_2025 (PMC12311713). Meta-analysis of the control groups of
   17 double-blind depression trials (4 psilocybin, 2 esketamine, 11 SSRI): people given the comparison treatment in psilocybin trials improved
   far less (effect size about 0.50) than people given dummy pills in antidepressant trials (about 1.05), closer to waiting-list groups,
   while the drug arms improved about equally; response in control groups was 14 points lower than in SSRI trials and 23 lower than in
   esketamine trials. The authors suggest that people can tell when they did not get psilocybin, but say the data cannot show why. Limits:
   indirect comparison of different trials, populations and years; only four small psilocybin trials; an erratum appeared (JAMA Netw Open
   2025;8(9):e2536707), which the writer reads. Leans on the answer cl_xc_trials_blinding (how blinding fails in psychedelic trials).
   Section m-psychedelics; pages psilocybin, ketamine.
6. **Do red, green and white kratom really feel different?** huisman_2023 (PMC10379209). Anonymous survey of 644 people who use kratom, most
   of them customers of one vendor whose products an independent laboratory had analysed: people reported distinct effects for red, green
   and white 'strains', matching the sellers' descriptions, but the laboratory found no significant difference in alkaloid content between
   the colours; the authors suggest marketing and expectation shape the reported differences. Limits: one vendor, self-report, no blinded
   test; minor alkaloids and terpenes were not ruled out. Like the indica-or-sativa myth (the list's own). Section m-everyday; pages kratom.
7. **Would doctors ever use GHB to help someone come off GHB?** beurmanjer_2020 (PMC7275016). Matched observational comparison of two usual
   treatments for GHB dependence in inpatient detox: 42 people tapered with benzodiazepines in Belgium and 42 matched people tapered with
   pharmaceutical GHB in the Netherlands; withdrawal was much milder and adverse events fewer with the GHB taper; craving did not differ.
   Limits: not randomised, two countries and treatment systems, a historical matched sample; this is hospital treatment under medical care,
   never a self-taper (no amounts, no schedule, no 'how to'); GHB withdrawal can be dangerous (the answer cl_ghb_withdrawal). Section
   m-addiction; pages ghb-gbl, benzodiazepines.
8. **Does your daily coffee sharpen your memory?** lin_2023 (PMC9849460) and leon_2025 (PMC12267838). Lin: randomised, double-blind,
   crossover trial in 20 healthy young men who drank coffee daily: after ten days of caffeine three times a day, they made more errors and
   were slower on the hardest working-memory task than after ten days of dummy capsules (and made more errors in withdrawal too); brain
   activity on the task was unchanged except less activity in the right hippocampus on caffeine. Leon: randomised, double-blind trial in 97
   adults who saw ten faces and then took caffeine or a dummy pill; the next day the caffeine group was worse at telling the faces from
   similar new ones, against the authors' own expectation. Limits: two small laboratory studies, young adults, one task each; the effects are
   modest; caffeine does make people feel more alert, which the answer says; no amounts on any card. Section m-everyday; pages caffeine.
9. **Do psychedelics like ayahuasca scramble your memory?** doss_2025 (PMC11967096). Observational study of 24 members of a Santo Daime church
   in the Netherlands with hundreds of past ayahuasca sessions: after drinking their church's ayahuasca they remembered pictures more
   accurately, with more 'recollection' of detail, and were no more prone to false memories than at baseline; the authors call it
   surprising, since earlier lab work found psychedelics impair this kind of memory. Limits: no placebo, small, very experienced users, a
   self-chosen amount; practice effects cannot be ruled out (the paper says so); not a finding for other psychedelics or for new users.
   Section m-psychedelics; pages dmt-ayahuasca.
10. **Is working in the legal weed industry a harmless job?** weaver_2023 (PMC10684356). CDC report (MMWR) of an OSHA and state health
   investigation: a 27-year-old woman with no history of asthma, working in a Massachusetts indoor cannabis facility where cannabis was
   ground, developed work-related asthma and died of an asthma attack at work in January 2022; four of ten coworkers with similar duties
   reported breathing or skin symptoms; cannabis dust is a recognised cause of occupational asthma. Limits: one death, one workplace; not a
   finding about using cannabis; deaths' rules (no detail of the dying, plain kind words). Section m-cannabis; pages cannabis.
11. **Is ecstasy the most dangerous drug people take at parties?** vanamsterdam_2020 (PMC7249611). Risk-assessment review from national data:
   in the Netherlands about one moderate-to-severe health incident per 900 ecstasy pills, against one per 1,600 cocaine uses and one per 95 GHB
   uses; in Great Britain, the yearly risk of death from ecstasy alone per person who uses it was estimated at 0.01-0.06%, similar to cocaine
   and far below heroin and morphine (0.35%). The authors stress that data are scarce and that ecstasy 'is not a safe substance'. Limits:
   rough denominators (survey prevalence, assumed numbers of uses), Dutch and British data only; ecstasy deaths (heat, water) stay plain;
   mixing only as risk facts; deaths' rules. Related answers: the horse-riding comparison (simple.json) and GHB's answers. Section
   m-stimulants; pages mdma, ghb-gbl, cocaine.
12. **Does a drink after seeing a crime make you a worse witness?** gawrylowicz_2017 (PMC5362659). Randomised experiment with 83 students and
   staff in London: after watching a filmed crime, people who were given alcohol (whether they expected it or not) were less likely the next
   day to repeat false details planted in a written account than people who had no alcohol. Alcohol drunk after an event can protect the
   memory of it ('retrograde facilitation'); drinking before or during an event still harms memory. Limits: one laboratory study, a moderate
   amount, a video, not a real crime; not advice to drink. Related answer: cl_alc_memory_before_drinking (memory of things learnt before a
   drink); this one is about eyewitnesses and false details. Section m-everyday; pages alcohol.
13. **Does LSD make you better at reading other people's feelings?** dolder_2016b (PMC5026740). Two placebo-controlled, double-blind,
   crossover laboratory studies in 40 healthy volunteers aged 25-65: LSD made people feel happier, closer to others and more trusting, raised
   their emotional empathy and their generosity in a sharing task, yet made them worse at recognising sad and fearful faces. Limits: small,
   healthy, mostly psychedelic-naive volunteers in a laboratory; feelings on tests, not real relationships; no amount on any card. Like the
   MDMA answer cl_mdma_empathy. Section m-psychedelics; pages lsd.
14. **Do supervised injection sites drag down house prices nearby?** schaefer_2024 (PMC11214419). Interrupted time series of home sales within
   200 m of Montreal's three supervised consumption sites, opened in 2017 (2014-2021 sales): an immediate dip of about 10% after the first
   two opened, then prices rose faster than before every month, recovering within months; no immediate dip after the third; at 500 m and
   1,000 m no immediate dip and the same faster rise. Limits: one city, a gentrifying market, sales not values; the dip is real and stays in
   the answer. Related answer: cl_opi_supervised_injection_crime. Section m-policy; pages heroin, general.
15. **Did cracking down on the chemicals used to make meth shrink the meth trade?** petruzelka_2020 (PMC7663038). Time-series study in the
   Czech Republic: tighter rules on pseudoephedrine and other precursors were followed by a shift of the meth market to organised and foreign
   crime groups, with no change in the number of meth-related arrests or non-fatal meth poisonings. Limits: one country, structural-break
   analysis of official series, other changes at the same time cannot be excluded. Section m-policy; pages methamphetamine.
16. **Is street meth cut with all sorts of other stuff?** koncsol_2026 (PMC13718678; the published version of a medRxiv preprint). Community
   drug checking in Los Angeles, 2023-2025, 2,193 samples by mass spectrometry: samples sold as meth were on average 78% pure and rarely
   contained other drugs, but meth turned up, unexpected, in samples sold as fentanyl, heroin or other amphetamines. Limits: one city's drug
   checking clients, purity varied widely; the danger flips the myth: the surprise in other drugs. Section m-stimulants; pages
   methamphetamine, fentanyl-and-analogues.
17. **Does ketamine treatment for depression wreck the bladder the way street ketamine can?** kerrgaffney_2025 (PMC12572349). Systematic
   review of 27 trials and observational studies of ketamine for psychiatric disorders (24 in depression): urinary or bladder symptoms in 0%
   to 24.5% of patients, mostly mild or moderate; urinary measures did not change from baseline; the authors conclude treatment does not
   appear linked to a raised risk. Limits: only 15% of studies at low risk of bias; few studies of long-term treatment; symptoms often not
   asked about systematically; recreational ketamine's bladder harm (the answer cl_ket_bladder) stays plain. Section m-everyday; pages ketamine.
18. **Is kratom bad for your waistline and cholesterol?** laup_2022 (PMC9124704). Cross-sectional study of 581 adults in Nam Phu, Surat Thani,
   Thailand, where traditional kratom use is allowed: metabolic syndrome in 11.9% of people who used kratom against 21.6% of those who did not
   (adjusted odds ratio 0.56), with smaller waists, lower triglycerides and higher 'good' HDL cholesterol. Limits: one community,
   cross-sectional, traditional leaf use (not Western powders or extracts), cannot show cause; heart-rhythm case reports and dependence stay
   in the answer (cl_kra_addictive). Section m-everyday; pages kratom.
19. **Does weed make people selfish?** vigil_2022 (PMC9119984). Cross-sectional study of 146 young adults aged 18-25 in New Mexico, THC
   measured in urine: people with THC scored higher than THC-free peers on prosocial behaviour, empathy and two moral scales (harm, fairness),
   lower on in-group loyalty, and the scores were higher the more recent the use; women who used cannabis scored higher on aggression.
   Limits: small, one university area, cross-sectional (kinder people may be the ones who use it); the aggression finding stays. Section
   m-cannabis; pages cannabis.
20. **Would a psychedelic make obsessive-compulsive disorder (OCD) worse?** moreno_2026 (PMC13310279). Small randomised trial in 15 adults
   with OCD (double-blind phase with an active dummy, then open sessions): psilocybin was well tolerated, with no serious adverse events, no
   psychosis and no rise in suicide-severity scores, and lowered OCD scores; after eight weeks 73% had responded and 40% were in remission;
   the effect faded but stayed substantial at six months. Limits: phase 1, five people per arm in the blinded phase, given in a research
   clinic with careful screening; larger trials are needed (the authors say so); no amount on any card. Section m-psychedelics; pages
   psilocybin.
21. **Do ecstasy and magic mushrooms make people more forgiving?** gabay_2018 (PMC5974271). Two laboratory studies in healthy volunteers
   (MDMA: 20 people, placebo-controlled, double-blind, crossover; psilocybin: 19 people, open-label): on either drug, people turned down unfair
   money offers less often in the Ultimatum Game, without judging them fairer; on MDMA they also offered more to others; the change with MDMA
   went with feeling more prosocial. Limits: small, short laboratory games, the psilocybin study had no placebo. Section m-psychedelics;
   pages mdma, psilocybin.
22. **Is weed the only drug that poisons pets?** ware_2024 (PMC11662247). Calls to Pet Poison Helpline (an animal poison centre in the US and
   Canada), 2019-2023: 63 cats and 433 dogs exposed to cocaine or methamphetamine; cocaine exposures rose about 39% a year in dogs and 52% a
   year in cats. Limits: calls, not confirmed poisonings or deaths; one helpline; counts, not rates. Related answer: the weed and pets answer
   (simple.json, 'Is weed dangerous for dogs and cats?'). Section m-stories; pages cocaine, methamphetamine.
23. **Is cocaine a young person's drug?** zipursky_2025 (PMC12123467). Ontario health records, 2010-2023: emergency visits related to stimulants
   among people aged 66 and older rose about ninefold (from 1.4 to 12.6 per 100,000); 65% involved cocaine; only 1.6% followed a recent
   prescription stimulant; most were men from the poorest neighbourhoods. Limits: one province, emergency visits not use, a research letter.
   Related myth of round 17b (older people and overdose deaths, imtiaz_2024); this one is about cocaine and emergencies. Section
   m-stimulants; pages cocaine.
24. **Are the magic mushroom shops in Canada legal?** matsukubo_2025 (PMC11962669). Review of the websites and social media of Canadian
   psilocybin stores, November 2023 to May 2024: 68 stores operated openly although selling psilocybin is illegal in Canada (57 still open at
   the end); 90% of the websites made health claims (and 90% gave some warning), most delivered by post, under half had an age check (none
   asked for ID), and half sold other drugs such as DMT. A comment accompanies it (JAMA Netw Open, doi 10.1001/jamanetworkopen.2025.2858).
   Limits: what the websites said, not what the products contained; Canada only. Like the 18g myth on ketamine clinic adverts and the answer
   on shop 'mushroom' gummies (cl_psi_shop_edibles). Section m-policy; pages psilocybin.
25. **Do more people overdose on a full moon?** subramaniam_2025 (PMC12515467). Registry study of 25,577 adults admitted to 172 intensive care
   units in Australia and New Zealand after an overdose (2018-2023): admissions on full-moon days were as common as on other lunar days, and
   hospital deaths did not differ (1.3% against 1.3%). Limits: only overdoses serious enough for intensive care; one region. Deaths' rules.
   Section m-stories; pages general.
26. **Is weed being laced with fentanyl?** (patch to cl_can_fentanyl_laced) andersano_2026 (PMC13534965). Laboratory testing of 118 cannabis
   flower samples seized in Arizona and California, 2023-2024, for 16 drugs: no fentanyl was found in any; 21% contained other drugs, mostly
   cocaine (20%), then meth (3%) and MDMA (1%), probably from contamination where cannabis is packed; one sample held a cocaine level that
   could harm. Limits: a pilot, seized black- and grey-market flower in two states. Section m-cannabis; pages cannabis,
   fentanyl-and-analogues.
27. **Can psilocybin help people quit smoking for good?** (patch to cl_psi_smoking) johnson_2026 (PMC12976795). Open-label randomised pilot at
   Johns Hopkins, 82 psychiatrically healthy adults who smoked, recruited 2015-2023: one psilocybin session or 8 to 10 weeks of nicotine
   patches, both with 13 weeks of CBT; six months later 40.5% of the psilocybin group and 10.0% of the patch group had stayed off cigarettes
   (checked biochemically). Limits: pilot, unblinded (participants and investigators knew), one centre, given in a clinic with therapy; no
   amount on any card. Section m-psychedelics; pages psilocybin, nicotine.
28. **Is nerve damage from laughing gas a rare freak event?** (patch to cl_n2o_nerve_damage) dawudi_2024 (PMC11136741). Every adult admitted
   with severe nitrous oxide-related neurological disease in Greater Paris, 2018-2021 (181 people): the cases peaked in mid-2021; among people
   aged 20-25 that year, spinal-cord and nerve disease from nitrous oxide was far more common than spinal-cord inflammation from other causes
   and than Guillain-Barré syndrome; rates were two to three times higher in the most deprived areas. Limits: hospital cases only; one region
   and period. Section m-everyday; pages nitrous-oxide.

## For the editor

- Crossref's APA strings carry two oddities a writer should not copy into prose: chiu_2023 lists an author as "Roderos, A.-J. (. J. )." and
  dawudi_2024 lists "Broucker, T. D. E."; both come from Crossref's records (no override was made, as none has a cited source yet).
- myth 5 (hieronymus_2025) is listed as new (its own question) but adds to cl_xc_trials_blinding; myth 23's subject sits next to round 17b's
  older-people myth.
- PubMed lists no correction for the other papers; hieronymus_2025 has an erratum; koncsol_2026 and friedman_2026 are published versions of
  preprints (cite the journals only).

## Left out after reading

- Already in data/ (grep of the DOI): opioid tapering (Fenton 2022, Larochelle 2022), cryptomarket drug purity (Coney 2025), the Bronze Age
  hair (Guerra-Doce 2023), MDMA-assisted therapy for alcohol (Thurgur 2025), LSD for anxiety (Gasser 2014, Holze 2024), Bouso 2012, Werb 2013,
  YorkWilliams 2019, Skumlien 2023, Dwyer 2023, Simonsson 2021, the Canadian older-adult overdose deaths (Imtiaz 2024).
- Topics the site already answers: 4/20 and emergency visits (no surprise: visits rose 17%, Lin 2025), Molly's purity, MDMA in autism,
  smoking and Parkinson's, Oregon's Measure 110, banknotes, levamisole, ibogaine, catnip, cannabis and pets, drug testing at work, phenibut,
  tianeptine, EVALI, the red-wine headache, polonium, school drug tests, enforcement and violence, coca leaves, DMT 'entities', creativity, cannabis
  and exercise, ecstasy's 'Tuesday blues', ketamine deaths in the UK (Pullen 2026, an update of the answer's source), nitrous oxide for
  depression (Gill 2025), caffeine in bees' nectar (round 12-17; Motta 2023 on caffeine against bee infections would add to it).
- Not a clean surprise or too thin: ADHD stimulant fills in adults (Danielson 2023; children still have the highest share), a single dog given
  an LSD analogue (a one-animal case report), MDMA and antidepressants in post-mortem records (Rock 2026; a mixing question with an inverse
  link that could be misread as safety), MDMA and working memory (Bailey 2026, uncontrolled), juvenile drug courts (Belenko 2022, modest
  positive effects), the Gateway caution trial (too few followed up), CBD and driving (no effect, no surprise), stigmatising words in medical
  records (Himmelstein 2022, not a common belief), esketamine liking and craving (23 patients), cannabis use disorder and later deaths
  (Myran 2025; an erratum and a subject near cl_can_deaths_attributed), Walgreens' sister papers, kratom lipids (La-Up 2021, the same sample as
  myth 18), repeated GHB comas (Raposo Pereira 2020, close to cl_ghb_thinking_after), xylazine wounds (no belief to overturn).
- Not in PMC's open-access set or no PMC record: the 4/20 crash re-analysis (Harper 2019), the MDMA oxytocin test (Atila 2023, the Lancet
  paper), LSD and synaesthesia (Terhune 2016), the coca deforestation papers.

## Writer shares (ten, two or three myths each, balanced by reading load in characters of PMC text)

- Share 1 (about 96k): myths 8 (lin_2023, leon_2025), 22 (ware_2024), 23 (zipursky_2025).
- Share 2 (about 110k): myths 1 (bot_2026, zhang_2021), 4 (friedman_2026), 10 (weaver_2023).
- Share 3 (about 96k): myths 17 (kerrgaffney_2025), 9 (doss_2025).
- Share 4 (about 99k): myths 20 (moreno_2026), 2 (ompad_2024).
- Share 5 (about 106k): myths 11 (vanamsterdam_2020), 24 (matsukubo_2025), 18 (laup_2022).
- Share 6 (about 98k): myths 3 (chiu_2023), 25 (subramaniam_2025), 26 (andersano_2026, patch).
- Share 7 (about 97k): myths 12 (gawrylowicz_2017), 16 (koncsol_2026), 28 (dawudi_2024, patch).
- Share 8 (about 106k): myths 21 (gabay_2018), 27 (johnson_2026, patch), 5 (hieronymus_2025).
- Share 9 (about 98k): myths 6 (huisman_2023), 7 (beurmanjer_2020), 14 (schaefer_2024).
- Share 10 (about 93k): myths 15 (petruzelka_2020), 19 (vigil_2022), 13 (dolder_2016b).
