# Round h29, 18 December 2026 (second round of the day): notes for the writers

Twenty-three myths, twenty-four papers, every one open access with its full text in PubMed Central (fetched by `scripts/editor/v65_pmc.py`
into the scratch folder `/home/claude/v65-scratch/h29/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The key of each paper is the first
author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the text folder (`devries_2020` is
de Vries, `doesimkins_2014` is Doe-Simkins, `evanswhipp` would be Evans-Whipp). `jones_2023` here is Jones, Ricard, Lipson and Nock on psilocybin
and arrests (10.3389/fpsyt.2023.1169692); round h28 also used the key `jones_2023` for Jones and Nock on ecstasy and social life
(10.1038/s41598-023-29763-x): keep the DOI beside the key when the two meet. The surprise line below is what each abstract (and, where
needed, the paper's own results) states, read on PubMed and in the PMC text in the finder's session; the writer reads the paper itself.
Limits are what a writer must keep in the answer and on every card. Never amounts, doses or how to take anything (CLAUDE.md): where a paper
reports amounts (ketamine and LSD in trials, paracetamol in the empathy trial, morphine equivalents, methadone doses), the answer says
"a single infusion", "small repeated doses of LSD", "an ordinary dose of paracetamol" and never gives a number to take. Records and
surveys show links, not causes: say "linked to" unless the paper is a randomised trial. Each myth fits a section of `data/site/pages.json`
"myths"; the drug pages it bears on follow (folder names as in data/site/substances.json; "General" and "Opioids" as in earlier rounds).

1. **Is ketamine's quick lift in depression all down to the drug?** lii_2023, PMC10769130. Randomised, triple-masked trial: 40 adults with
   major depression having routine surgery got ketamine or saline during general anaesthesia, so nobody could feel the drug. Depression
   scores fell a lot in BOTH groups over the next three days, with no evidence of a difference between ketamine and placebo (-5.82 points,
   95% CI -13.3 to 1.64); only 36.8% guessed their group right. The authors' reading: expectation and the care around treatment may carry
   much of ketamine's quick effect in earlier, poorly masked trials. Limits: small; surgery and anaesthesia are a context of their own; one
   infusion; it does not show ketamine never works, only that masked, it did no better here. Section m-psychedelics; pages Ketamine.
2. **Do needle exchanges leave used needles lying around the streets?** tookes_2012, PMC3358593. Walk-throughs of the most drug-affected
   neighbourhoods: 44 needles per 1,000 city blocks in San Francisco (with needle exchanges) against 371 in Miami (none), eight times more;
   people who inject drugs in Miami put 95% of their syringes out improperly against 13% in San Francisco (adjusted odds 34 times higher).
   Limits: two cities, one point in time, cross-sectional; other city differences may count. Section m-policy; pages General, Heroin.
3. **Does paracetamol only dull your own pain?** mischkowski_2019, PMC6455058. Double-blind, placebo-controlled: an ordinary dose of
   paracetamol (acetaminophen) made people feel less pleasure and less warm empathy when they read about other people's happy experiences;
   it did not change how positive they judged those experiences to be. Builds on the same team's earlier finding that it dulls empathy for
   others' pain (cited in the paper). Limits: lab study of students, short scenarios, one dose; small effects; no amounts in the answer;
   paracetamol stays a safe painkiller when used as labelled. Section m-everyday; pages General.
4. **Do dentists everywhere hand out strong painkillers after dental work?** suda_2019, PMC6632141. 2016 national data: 22.3% of US dental
   prescriptions were opioids against 0.6% in England, 37 times more (35.4 against 0.5 opioid prescriptions per 1,000 people); US dentists
   often gave oxycodone, never prescribed by English dentists, while the two countries' oral health is similar. Limits: prescriptions, not
   harm; one year; England's dental pain guidance differs. Section m-opioids; pages Prescription opioids.
5. **Is getting hooked on painkillers all down to the patient?** barnett_2017, PMC5428548. 377,629 US Medicare patients with no recent
   opioids, seen in an emergency department by whichever doctor was on shift (a natural experiment): doctors in the same hospital differed
   widely (7.3% against 24.1% of patients given opioids), and patients who happened to see a high prescriber were more likely to be on
   opioids long term a year later (adjusted odds 1.30). Limits: older Medicare patients; observational, though the shift assignment is close
   to random; long-term use, not addiction itself. Section m-opioids (or m-addiction); pages Prescription opioids.
6. **Is the overdose crisis mainly a white people's problem?** han_2022, PMC9490498. US national death records, March 2018 to August 2021:
   among adults aged 35 to 64 the overdose death rate was highest in Black men (61.2 per 100,000) and American Indian or Alaska Native men
   (60.0), and fentanyl deaths were highest in Black men (43.3); among people aged 15 to 34, American Indian or Alaska Native men had the
   highest rates. Limits: death certificates (race can be misrecorded), provisional 2021 data, research letter. Harm stated plainly: fentanyl
   and methamphetamine drove the rises. Section m-stories (or m-policy); pages General, Fentanyl and analogues, Methamphetamine.
7. **Can opioid painkillers make serious infections more likely?** wiese_2018, PMC6647022. Nested case-control study, Tennessee Medicaid
   1995-2014 (1,233 people with invasive pneumococcal disease, 24,399 controls): people currently taking prescription opioids had higher odds
   of this serious infection (aOR 1.62), more for long-acting and high-potency opioids, which are the ones known to suppress immunity in
   animals. Limits: observational; Medicaid population; the paper's comparison by strength is not for the answer (no amounts). Section
   m-opioids; pages Prescription opioids.
8. **Can long-term opioid painkillers lower a man's testosterone?** coluzzi_2018, PMC6244554; devries_2020, PMC7054712. Review (Coluzzi):
   opioid-induced androgen deficiency is common, 19% to 86% of men on long-term opioids depending on the definition, with effects on sex
   drive, mood, bones and body composition. Meta-analysis of 52 studies, 18,428 people (de Vries): low testosterone (hypogonadism) in about
   63% of men on long-term opioids (chronic pain or methadone), and low cortisol in 15% to 24% of people of both sexes. Limits: mostly
   cross-sectional studies with single morning tests; wide ranges. Say plainly: it is a common, under-recognised effect, and the paper's
   own advice is that doctors check hormones; never advice to stop a medicine alone. Section m-opioids; pages Prescription opioids,
   Methadone-Buprenorphine, Heroin.
9. **Does microdosing LSD help ADHD?** mueller_2025, PMC11923771. Randomised, double-blind trial in Basel and Maastricht: 53 adults with
   moderate to severe ADHD got small repeated doses of LSD or placebo twice a week for six weeks; symptoms improved about equally in both
   groups (LSD -7.1 points, placebo -8.9), no difference; LSD was safe and well tolerated. Limits: six weeks, one dose level, adults only;
   no amounts in the answer. Section m-psychedelics; pages LSD.
10. **Once someone is revived from an overdose, are they out of danger?** weiner_2020, PMC6920606. 11,557 people treated in Massachusetts
    emergency departments for a non-fatal opioid overdose: 5.5% were dead within a year, 1.1% within a month and 0.25% within two days; one
    death in five of that year came in the first month. Limits: one US state, 2011-2015, before fentanyl's peak; all causes of death. Harm
    stated plainly; the authors' point is to offer treatment such as buprenorphine at once. Section m-opioids; pages Opioids, Heroin,
    Fentanyl and analogues.
11. **Do care homes take patients treated for opioid addiction like anyone else?** kimmel_2022, PMC10775137. All 2018 referrals from a
    Boston safety-net hospital to post-acute care (rehabilitation units, nursing homes): patients with opioid use disorder were rejected
    83.3% of the time against 65.5%, with twice the odds of rejection after adjustment (aOR 2.2), and were sent to a small set of
    facilities that would take them. Limits: one hospital, one year; reasons for rejection not always recorded. Correction (Health Aff
    2022;41(4):610, doi 10.1377/hlthaff.2022.00274, listed by PubMed, not by Crossref): the writer opens it before writing and keeps only
    corrected figures. Section m-stories (stigma); pages Methadone-Buprenorphine, Opioids.
12. **Do supervised injection sites keep people injecting for ever?** debeck_2011, PMC5590717. 1,090 people recruited inside Vancouver's
    supervised injection site (Insite), followed 2003-2006: regular use of the site and contact with its addiction counsellor were linked to
    starting addiction treatment (AHR 1.33 and 1.54), and treatment was linked to stopping injecting for at least six months. Limits:
    observational; one site; the link to stopping runs through treatment. Section m-policy; pages Heroin, General.
13. **Is addiction treatment by video call second-rate?** vakkalanka_2022, PMC8219175. US veterans on buprenorphine, 2008-2017: video
    (telehealth) visits for substance use or mental health were linked to fewer people stopping treatment than in-person visits (aHR 0.69),
    in town and country alike. Limits: observational, veterans; telehealth users may differ. Section m-addiction; pages
    Methadone-Buprenorphine.
14. **Did letting people take methadone home cause more methadone deaths?** harris_2023, PMC10257097. US interrupted time series, 14,529
    methadone-involved deaths 2018 to mid-2022: after the March 2020 rule letting clinics give more take-home doses, monthly methadone deaths
    kept falling overall and fell faster among Black and Hispanic men; there was no rise linked to the policy in the other groups. Limit to
    state plainly: deaths jumped in April 2020, at the start of the pandemic, before falling again (the paper's own figure); the paper's
    introduction says other studies also found no harm to treatment outcomes. No doses in the answer. Section m-opioids (or m-policy);
    pages Methadone-Buprenorphine.
15. **Are people who take magic mushrooms more likely to end up arrested?** jones_2023, PMC10484513. 734,061 US adults (national survey
    2002-2020): having ever used psilocybin was linked to LOWER odds of arrest for property crime (aOR 0.77), assault (0.80), serious
    violence (0.57) and other crimes (0.90); the link held for White, Indigenous, Asian and multiracial people but not for Black or Hispanic
    people (the authors point to structural racism in arrests). Limits: cross-sectional, self-report, cannot show cause. Section
    m-psychedelics; pages Psilocybin.
16. **Does trying psychedelics lead young people to drink more heavily?** ciccone_2026, PMC13783056. Swiss men from army recruitment who
    already drank heavily at 20 (1,940): the 74 who first used a psychedelic at 21 had LOWER odds of heavy drinking at 25 (OR 0.54); the
    lower odds of alcohol use disorder did not reach significance. Limits: exploratory, not preregistered, few users, men only, self-report.
    Section m-psychedelics; pages Psilocybin, LSD, Alcohol.
17. **Do psychedelics push teenagers into psychosis?** simonsson_2024, PMC10938246. 16,255 Swedish twins assessed at 15: after adjusting
    for other drugs (99% of those who used psychedelics had used other drugs too), psychedelic use was linked to FEWER psychotic symptoms,
    also when comparing twins with each other; for manic symptoms there was an interaction with genetic risk for bipolar disorder (higher in
    those at higher genetic risk). Limits: self-reported symptoms, cross-sectional at 15, few users. State the bipolar finding plainly.
    Section m-psychedelics; pages Psilocybin, LSD.
18. **Do we know all the side effects of psilocybin therapy?** marinis_2025, PMC12641409. Systematic review of 24 trials of
    psilocybin-assisted therapy (2005-2024): side-effect reporting was high quality in only 6, low or very low in 14, and every randomised
    trial had a high risk of bias for side-effect outcomes; no sign that articles hid harms the trial registers showed. Hype tested: the
    evidence on harms is thinner than the headlines. Limits: judges reporting, not how often harms occur. Section m-psychedelics; pages
    Psilocybin.
19. **Do psychedelics make people 'drop out' and stop caring about the world?** kettner_2019, PMC6949937. Prospective online study (654 at
    the start) of people planning to use a psychedelic: their feeling of connection with nature rose and stayed higher two and four weeks
    later, more so with stronger ego dissolution and in natural settings. Limits: self-selected, high drop-out, no control group; nature
    relatedness, not behaviour. Section m-psychedelics; pages Psilocybin, LSD, DMT-Ayahuasca.
20. **Is meth's damage mostly to the teeth and the mind?** charoenpong_2023, PMC10711868. US pulmonary arterial hypertension registry (high
    blood pressure in the lungs' arteries, a serious disease): 42 people with methamphetamine-associated disease had as severe a disease as
    those with the idiopathic form, and 69% were women. Limits: small group, registry, cross-sectional; the paper's introduction gives the
    background that methamphetamine is a recognised cause. Harm stated plainly. Section m-stimulants; pages Methamphetamine.
21. **Do you need medical training to reverse an overdose with naloxone?** doesimkins_2014, PMC4004504. Massachusetts overdose-education and
    naloxone programme, 2006-2010, 4,926 people who use drugs: 373 reported 599 rescues; people who had never been trained but were handed a
    kit by someone who had did as well as trained rescuers (calling for help, rescue breathing, staying, naloxone working), and heroin use did
    not rise after training. Limits: self-report, retrospective; the emergency steps are his own text (CLAUDE.md): state the finding and point
    to the emergency numbers. Section m-opioids; pages Heroin, Opioids.
22. **Does relaxing drug laws make more people use drugs?** scheim_2020, PMC7507857. Systematic review of 114 studies of decriminalisation
    or legal regulation: across all measures of use, legal reform was most often NOT linked to changes in use. Limits: 96% of studies are
    about cannabis and 91% from the USA; say so. Section m-policy; pages General, Cannabis.
23. **Are college students the ones with the worst drug problems?** blanco_2008, PMC2734947. US national survey (NESARC 2001-2002), 5,092
    people aged 19 to 25: college students were LESS likely than peers not in college to have a drug use disorder or nicotine dependence; the
    higher rate of alcohol use disorder in students was not significant after adjustment. Limits: 2001-2002 data, cross-sectional. Section
    m-stories; pages General, Alcohol.

## Corrections and retractions

- None retracted (Crossref, data/auto/papers/crossref-myths-1218b.json; PubMed records read for every PMID).
- kimmel_2022: erratum, Health Aff (Millwood) 2022;41(4):610, doi 10.1377/hlthaff.2022.00274 (PubMed only; not readable in this session).

## Left out after reading

- Full text not in PMC's open-access set (the PMC record holds only an author manuscript or the abstract; v65_pmc.py found no body text):
  Jones 2022 JAMA Psychiatry (take-home methadone deaths), Friedman 2022 JAMA (teen overdose deaths), Larochelle 2021 AJPH (overdose deaths
  by race), Myran 2025 JAMA Psychiatry (hallucinogen emergency visits and schizophrenia), Schroeder 2019 JAMA Intern Med (dental opioids and
  later misuse), Martin 2018 JAMA (pharmacist brochure and sleeping pills), Mischkowski 2016 SCAN (paracetamol and empathy for pain),
  Charoenpong 2024 Chest (review of meth and lung hypertension), Ettner 2006 Health Serv Res (treatment pays for itself seven times),
  Evans-Whipp 2015 AJPH (school suspensions and student cannabis use), Friedman 2019 JAMA Intern Med (opioid prescriptions highest in poor
  white areas), Gomes 2022 JAMA (take-home doses in Ontario).
- No PMC record or not free: Thiessen 2018 (psychedelics and partner violence), Jones 2022 J Psychopharmacol (psilocybin and arrests; its
  open-access 2023 follow-up is used), Tannenbaum 2014 (EMPOWER), Collins 2005 (detox under anaesthesia), Horký 2021 (fish and meth),
  Obiora 2013 (benzodiazepines and pneumonia), Carhart-Harris 2015 (LSD and suggestibility).
- Already in data/: Lit 2011 (drug dogs), Ray 2023 (police drug busts), Zoorob 2024 (Oregon), Ennett 1994 and Hornik 2008 (D.A.R.E., anti-drug
  ads), Bentzley 2021, Wakeman 2020, Levengood 2021, Maghsoudi 2022, Gray 2016, Szigeti 2021, Müller 2022, Kopra 2022, Garcia-Romeu 2020,
  Johnson 2014 and 2017, Halpern 2011, Oviedo-Joekes 2009, Lopez-Quintero 2011 (both), Krebs 2013, MacLean 2011, Sordo 2017, Maust 2023,
  Evans 2023, Kirkpatrick 2012, Anderson 2010, Hart 2000, Ackerman 2010, Westwater 2016, Robins 1993, Dolder 2015 and 2017, Krebs 2018,
  Breeksema 2022, Molero 2019, Darke 2017, Busardò 2015, Hysek 2014, Wyper 2023, Muthukumaraswamy 2021, Cole 2011.
- Myth already answered on the site (questions.json and earlier rounds): Oregon decriminalisation, Portugal, D.A.R.E., street buprenorphine
  (Bazazi 2011), psilocybin and smoking (Johnson 2026), LSD and madness (so Simonsson 2024 is asked for teenagers only), flashbacks, LSD in
  the spine, ketamine bladder, laughing gas and nerves, benzodiazepines and dementia, microdosing in general, media framing.
- Not a clean surprise or too weak: Joshi 2023 (Oregon; answered), Rêgo 2021 (a letter), Herrmann 2023 (prescribers' own psychedelic use; a
  small survey), Song-Smith 2024 (medical students), Bailey 2026 (uncontrolled, small), Richardson 2021 (payday payments; mixed results),
  Todaro 2024 (brain injury after overdose; a commentary on a small study), Charoenpong 2024 (no open text; the 2023 registry is used).
