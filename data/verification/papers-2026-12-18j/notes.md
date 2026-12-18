# Round h37 (18 December 2026, tenth round of the day): notes for the writers

Eleven new myths and ten patches, twenty-four papers, every one open access with its full text in PubMed Central (fetched by
`scripts/editor/v65_pmc.py` into the scratch folder `/home/claude/v65-scratch/h37/text/<key>/pmc.txt`; anchors cite page "PMC HTML"). The
key of each paper is the first author's surname in lower case, letters only, and the year: the same key here, in myths.tsv's order and in the
text folder. One key needs IDFIX in `todo_papers_1218j.py`: Crossref drops the accents of Hernández-Álvarez (`hernndezlvarez_2026` becomes
`hernandezalvarez_2026`). Crossref writes von Hofe as "Hofe, I. v." (key `hofe_2024`). No key is taken in data/ by another paper. The surprise
line below is what each abstract (and, where needed, the paper's own results) states, read on PubMed and in the PMC text in the finder's
session; the writer reads the paper itself. Limits are what a writer must keep in the answer and on every card. Never amounts, doses or how to
take anything (CLAUDE.md): where a paper reports amounts (1cp-LSD given to dogs, CBD oil, the stimulants in the 'smart drug' trial,
methylphenidate in children, psilocybin in the alcohol trial, MDMA and psilocybin in the memory study, opioid amounts before tapering, DXM and
bupropion in the trials, caffeine in headache pills, laughing gas used by the patients, synthetic cannabinoid on prison paper), the answer says
"a session", "more", "less" and never gives a number to take; levels measured on paper or in blood stay off the cards. Records, surveys and
models show links, not causes: say "linked to" unless the paper is a randomised trial (numbered as in the list below: myths 1, 2, 4, 5 and 12
rest on randomised trials, myth 10 on a review of two; myth 13 is an uncontrolled study; myths 3 (second paper), 9 and 20 rest on case series
or one seized sample; myth 1 is a small dog study). Subjects with rules of their own: deaths (6, 7, 8, 15, 16: overdose deaths and crises),
suicide (6: the 'mental health crisis' outcome includes suicide attempts; its rules hold), children (4: children aged 7 to 12 with ADHD; 14:
teenagers), mixing (3: tusi is a mixture of drugs; risk facts only). Each myth fits a section of `data/site/pages.json` "myths"; the drug pages
it bears on follow.

1. **Could a form of LSD help stressed shelter dogs?** hernandezalvarez_2026 (PMC12846581). Randomised, blind trial in 20 shelter dogs in
   four groups (1cp-LSD, a legal-in-some-countries forerunner of LSD; behaviour sessions by veterinary behaviourists; both; neither):
   blinded raters found the combination of low amounts of 1cp-LSD with behaviour sessions did best for sociability, calmness and positive
   emotional reactions, and the gains lasted three weeks after treatment stopped. Limits: tiny (five dogs a group), one shelter, preliminary
   (the authors call for larger studies and safety data); a veterinary study, nothing about people; never a suggestion to give pets any drug;
   no amount on any card. Section m-stories; pages lsd.
2. **Does CBD oil ease stress?** winkler_2025 (PMC12664194). Randomised trial in 180 highly stressed students at a German university, at risk
   of depression: a month of over-the-counter full-spectrum CBD oil, an identical dummy oil, or nothing. Stress, depressive symptoms and body
   complaints fell more with either oil than with nothing, but CBD oil did no better than the dummy oil on any outcome: the benefit was a
   placebo effect. Limits: one low-strength product, one month, students; it does not test CBD medicines for epilepsy; no amount on any card.
   Related answers: cl_can_cbd_labels, cl_can_cbd_liver. Section m-cannabis; pages cannabis.
3. **Is 'pink cocaine' (tusi) a kind of cocaine?** palamar_2025 (PMC12221795) and vasquezrodriguez_2026 (PMC13131392). Palamar: survey with
   optional saliva tests of 1,465 adults entering randomly chosen electronic dance music events in New York City, 2024: 2.7% had used tusi in
   the past year; tusi is a coloured mixture, usually built on ketamine with other drugs, that is confused with cocaine or with 2C-B (a
   psychedelic); people who used it were more likely to test positive for several drugs (cocaine, ketamine, MDMA, methamphetamine,
   synthetic cathinones), sometimes without knowing. Vasquez-Rodriguez: four young adults in Colombia (26 to 41) with severe leaking heart
   valves after chronic tusi use; the authors suspect a serotonin-driven valve disease, like that once seen with the diet drug fenfluramine,
   and cite Colombian analyses of tusi that found mostly caffeine, ketamine and other drugs. Limits: Palamar is self-report with a saliva subsample, New York
   nightclubs only; Vasquez-Rodriguez is four cases, cause not proven. Mixing: risk facts only. A real harm, stated plainly. Section
   m-stimulants; pages ketamine, mdma, 2c-x, cocaine.
4. **Do ADHD medicines help children learn more at school?** pelham_2022 (PMC9443328). Triple-masked randomised crossover trial in 173
   children aged 7 to 12 with ADHD in a summer-camp classroom (mostly Hispanic, Miami): with methylphenidate (long-acting) children did more
   seatwork and behaved better every single day, yet they learned the same amount of science, social studies and vocabulary as on a dummy
   pill. Limits: one summer programme, three-week units, small-group teaching; it does not say the medicine is useless (behaviour and
   productivity improved); children: plain, kind words, no blame; no amount on any card. Related answer: cl_mph_relative_age. Section
   m-stimulants; pages methylphenidate.
5. **Do 'smart drugs' like Adderall or Ritalin make healthy people think better?** (patch to cl_amph_smart_drugs) bowman_2023 (PMC10266726).
   Randomised, double-blind, placebo-controlled trial in healthy young adults in Melbourne: methylphenidate, dextroamphetamine and modafinil
   made people work longer and harder on a complex problem (the 'knapsack' task) but the quality of their solutions fell, so productivity went
   down; people who did best on a dummy pill often ended up below average on the drugs. Limits: one task, single doses in a laboratory; no
   amount on any card. Section m-stimulants; pages amphetamine, methylphenidate.
6. **Is cutting down a pain patient's long-term opioids always the safe choice?** fenton_2022 (PMC9194670). US insurance records of 19,377
   patients on stable long-term opioids whose doses were tapered: one to two years after tapering began, overdose or withdrawal visits were
   about 1.6 times and mental health crises about 1.5 times as frequent as before; the risks did not fade over two years. Limits: records,
   not a trial; why doses were cut is not known; the paper does not say long-term opioids are safe, only that tapering carries its own risks;
   no amount on any card. Suicide's rules (the crisis outcome includes suicide attempts; where to get help); deaths' rules. Related answer:
   cl_opi_new_doctor_turned_away. Section m-opioids; pages prescription-opioids.
7. **Do more weed shops mean more opioid deaths?** (patch to cl_can_medical_laws_opioid_prescriptions) hsu_2021 (PMC7838036). 812 US
   counties in the 23 states with legal cannabis stores, 2014 to 2018: more storefront cannabis stores went with fewer opioid deaths, above
   all from fentanyl-type opioids (from one to two stores: about 17% lower opioid death rates). Limits: county records, not a cause (the
   authors say so); other changes at the same time cannot be ruled out. Deaths' rules. Section m-cannabis;
   pages cannabis, fentanyl-and-analogues.
8. **If you call for help at an overdose, does the law protect you from arrest?** hamilton_2021 (PMC9529169) and dicksongomez_2025
   (PMC12372395). Hamilton: 3,109 US counties, 2013 to 2018: overdose Good Samaritan laws that protect callers from arrest, passed with
   naloxone access laws, went with about 7% fewer overdose deaths two years later; laws that protect only from charges or prosecution went
   with no clear fall. Dickson-Gomez: interviews with 66 people who use drugs in Wisconsin: people were often arrested after overdoses because
   the law has many exceptions, so many feared calling. Limits: Hamilton links laws and deaths, not causes; Dickson-Gomez is one US state,
   interviews. Call for help still stands first: the answer never discourages calling emergency services. Deaths' rules. Section m-policy;
   pages general, heroin, fentanyl-and-analogues.
9. **Can drugs get into prison soaked into letters?** vaccaro_2025 (PMC12401647). Laboratory analysis of a sheet of paper seized in a UK prison:
   it was soaked with the synthetic cannabinoid 5F-MDMB-PINACA, a route the authors describe as a main way into prisons in the last decade;
   the amount differed hugely from one part of the same sheet to another, so a piece of it gives no way of knowing how much it holds. Limits:
   one sheet, one prison, a method paper; no concentration on any card. A real harm, stated plainly (unpredictable strength). Section m-policy;
   pages synthetic-cannabinoids.
10. **Is DXM only a cough medicine that people misuse?** ashwin_2025 (PMC12370225). Systematic review and network meta-analysis of two
   randomised trials: dextromethorphan (DXM, the cough-medicine ingredient) combined with bupropion (itself an antidepressant) brought remission of major depression in about 40-47% against about 16-17% on bupropion alone or a dummy pill; mild to moderate
   side effects were more common. Limits: two trials only (Tabuteau 2022, Iosifescu 2022; the writer reads the review's conflicts-of-interest section), short follow-up, a review in a smaller journal; it says nothing in
   favour of cough-syrup use; no amount on any card. Related answer: cl_dxm_otc_safe. Section m-everyday; pages dxm.
11. **Is the caffeine in headache pills just there to keep you awake?** lipton_2017 (PMC5655397). Review of placebo-controlled trials of
   over-the-counter headache medicines: adding caffeine to paracetamol (acetaminophen), aspirin or ibuprofen made them work better for
   tension-type headache and migraine than the painkiller alone, with side effects (nervousness, nausea, stomach discomfort, dizziness) in a few
   per cent. Limits: a narrative review (the writer reads its declarations on the journal's page: pmc.txt does not hold them); frequent use of headache
   pills can itself cause headaches (cl_caf_withdrawal_headache); no amount on any card. Section m-everyday; pages caffeine.
12. **Can one magic mushroom session stop people with alcohol problems from drinking again?** (patch to cl_psi_addiction) rieser_2025
   (PMC11937691). Phase 2 randomised, double-blind trial in Zurich: 37 people who had just finished alcohol withdrawal treatment got one
   psilocybin or dummy session with brief therapy: no difference in days without alcohol or in drinking at four weeks or six months, though
   both groups reported less craving. Limits: small, one centre, one session; it does not close the question (cl_psi_addiction's trial found a
   benefit); no amount on any card. Section m-psychedelics; pages psilocybin, alcohol.
13. **Does a single ecstasy or magic mushroom trip hurt your memory?** (patch to cl_mdma_memory) bailey_2026 (PMC13743730). Healthy adults in
   Melbourne tested before and after one psilocybin or one MDMA session (29 for each drug): working memory did not get worse; after MDMA
   accuracy was better a week or two later, and both groups were better at three months; brain waves changed. Limits: no control group, so
   practice at the task may explain the gains (the authors test this); people chose to take part; no amount on any card. Section
   m-stimulants; pages mdma, psilocybin.
14. **Does using weed as a teenager make you less smart?** (patch to cl_can_cognition_frequent_use) ross_2020 (PMC7179798). Colorado
   longitudinal twin study: cannabis users scored lower on thinking tests, but most links shrank once other drug use was counted, and twins
   who used more cannabis mostly did no worse than their own twin who used less; one exception: more frequent use at 17 went with slightly
   worse scores at 23. Limits: a community sample, few very heavy users; the exception stays in the answer. Teenagers: plain words, no blame.
   Section m-cannabis; pages cannabis.
15. **Does carrying naloxone make people take more risks with opioids?** (patch to cl_opi_naloxone_risk_compensation) elliott_2026
   (PMC13097714). 422 New York City residents using unprescribed opioids, surveyed monthly over two years: people who had naloxone and someone
   to give it with them at least three quarters of the time reported fewer risky behaviours and fewer overdoses, not more. Limits:
   self-report, one city, a link not a cause; the link differed by race and ethnicity (stays in the answer). Overdose and deaths' rules.
   Section m-opioids; pages heroin, fentanyl-and-analogues.
16. **Does prescribing heroin-like opioids to people who use them feed crime?** (patch to cl_opi_swiss_prescribed_heroin) dobischok_2023
   (PMC10657756). Police records of 192 people in a Vancouver clinical trial of injectable opioid treatment (SALOME: hydromorphone or
   diacetylmorphine, the medical name for heroin): before treatment they were about 2.6 times as likely to be charged with a crime as during
   it; a quarter had been victims of crime. Limits: one city, records of charges, a secondary analysis of a trial built for other questions;
   no amount on any card. Section m-opioids; pages heroin, methadone-buprenorphine.
17. **Are more and more young people starting to inject drugs?** (patch to cl_opi_heroin_starting_age) lewer_2022 (PMC9544601). UK surveys of
   79,900 people who injected drugs, 1990 to 2019: the middle age of people injecting rose from 27 to 40 and the middle age at first injection
   from 22 to 33; large groups started in the 1980s and 1990s and many still inject, while relatively few started in recent years. Limits:
   people reached through needle programmes; numbers of new starters are modelled. Section m-addiction; pages heroin.
18. **Do Valium-type pills cause dementia?** (patch to cl_benzo_dementia) hofe_2024 (PMC11218055). Rotterdam Study, 5,443 older adults with
   normal thinking at the start, pharmacy records over 15 years, followed about 11 years: benzodiazepine use overall was not linked to dementia
   (hazard ratio 1.06), whatever the total amount; the highest totals of anxiety-type benzodiazepines went with somewhat higher risk, which
   stays in the answer, as do the known short-term effects on thinking. Limits: observational; no amount on any card. Section m-everyday;
   pages benzodiazepines.
19. **Does weed heal Crohn's disease and colitis?** jugl_2026 (PMC13455333) and loeb_2025 (PMC12260159). Jugl: systematic review of four
   randomised trials and four observational studies of THC-containing cannabis in inflammatory bowel disease: bloating and appetite improved in
   one trial, but remission and the inflammation seen at endoscopy did not differ from control; the trials were small and at high risk of bias.
   Loeb: records of 124 patients at a US centre: those who used cannabis more often had inflammation at endoscopy and needed longer procedures.
   Limits: small, low-quality evidence; Loeb is a retrospective case-control study; patients keep their prescribed treatment. Section
   m-cannabis; pages cannabis.
20. **Can laughing gas damage your eyesight?** albou_2026 (PMC13665927). Ten young adults admitted to a French neurology department with
   nerve damage from nitrous oxide had full eye examinations: three had thinning of the optic nerve fibres; they had used far more, for far
   longer, than the others. Limits: ten patients, one centre, no comparison group, preliminary; no amount on any card. A real harm, stated
   plainly. Related answers: cl_n2o_nerve_damage, cl_n2o_harms_beyond_nerves. Section m-everyday; pages nitrous-oxide.
21. **Does it matter whether you call someone an 'addict'?** ashford_2018 (PMC6330014). Online experiment with 1,288 US adults (implicit
   association task and a short story): "substance abuser", "addict", "alcoholic" and "opioid addict" were strongly tied to negative words;
   "relapse" was tied to the negative more than "recurrence of use", and "pharmacotherapy" was seen more positively than "medication-assisted
   treatment". Limits: a volunteer research registry, not the general public; measures bias in a task, not behaviour. Section m-policy; pages
   general.

## For the editor

- Crossref's APA strings carry oddities a writer should not copy into prose: hofe_2024 reads "Hofe, I. v." (von Hofe); palamar_2025's title
  reads "New york". No override was made, as none has a cited source yet.
- PubMed lists an erratum for fenton_2022 (Crossref's record links none: the writer finds and reads the correction before quoting a number) and
  published comments on fenton_2022 and hsu_2021; no retraction or expression of concern for any paper.
- Patches: myths 5, 7 and 12 to 18. Myth 3 is filed on the ketamine page (tusi is usually ketamine-based); myth 9 on the synthetic
  cannabinoids page.
- Three DOIs appear in data/ but never as a source: fenton_2022 and hofe_2024 in the access-check lists (data/access/access-checked.tsv,
  data/verification/access-openalex-2026-10-16/), palamar_2025 in an instant-answer trial file (data/auto/instant/trial-20261120T0653-0031.json).
- This round has eleven new myths and ten patches (21 questions), short of the 25 to 30 new myths asked: the site already answers almost every
  classic surprise found (see below), and three good candidates had no body text in PMC. No alcohol or nicotine myth; MDMA only as a patch.
- The scratch folder also holds zhang_2026 (caffeine and mood, a meta-analysis of trials), fetched and not used (the myth "Is coffee bad for
  your mental health?" already stands in an earlier round).

## Left out after reading

- No body text in PMC (v65_pmc.py: "no body text in the PMC record"): opioid tapering and overdose within a year (Agnoli 2021, JAMA; its
  longer follow-up fenton_2022 stays), coffee against abstinence in atrial fibrillation (the DECAF trial, Wong 2026, JAMA: would have patched
  cl_caf_heart_rhythm), caffeine as an add-on to painkillers (Derry 2014, Cochrane; lipton_2017 stays).
- Already in data/ or on the site: coffee and hydration, sniffer dogs and handler beliefs, beer before wine, drug supply prices, MDMA for
  autistic adults' social anxiety, poppers and the retina, students' grades on stimulants (Arria 2017), mescaline in naturalistic use,
  psychedelics and mental health (Krebs 2013), microdosing self-blinding, co-twin cannabis decline (Meier 2018), remission from dependence,
  prenatal cocaine (Frank 2001), social choice in rats, the cannabis and diabetes meta-analysis, kratom deaths, benzodiazepines and dementia
  (other cohorts), caffeine and cardiac ectopy, MDMA for alcohol use disorder.
- Not a clean surprise, too thin or the same as an earlier round's myth: caffeine withdrawal headaches (confirms the belief), kava and the liver
  (not settled either way), fentanyl preference interviews, MDMA and later anxiety or depression (Bryant 2025: the 18i myth on lasting
  depression), college cocaine in wastewater against surveys, psychedelic users' thinking (Basedow 2021), at-home ketamine, nitrous oxide with
  normal B12 levels (one case), care navigation for methamphetamine.

## Writer shares (ten, one to three myths each, balanced by reading load in characters of PMC text)

- Share 1 (about 89k): myth 13 (bailey_2026, patch).
- Share 2 (about 105k): myths 19 (jugl_2026, loeb_2025), 10 (ashwin_2025).
- Share 3 (about 106k): myths 8 (hamilton_2021, dicksongomez_2025), 15 (elliott_2026, patch).
- Share 4 (about 88k): myths 3 (palamar_2025, vasquezrodriguez_2026), 6 (fenton_2022).
- Share 5 (about 89k): myths 1 (hernandezalvarez_2026), 20 (albou_2026).
- Share 6 (about 87k): myths 2 (winkler_2025), 18 (hofe_2024, patch).
- Share 7 (about 86k): myths 12 (rieser_2025, patch), 17 (lewer_2022, patch).
- Share 8 (about 106k): myths 4 (pelham_2022), 21 (ashford_2018), 9 (vaccaro_2025).
- Share 9 (about 105k): myths 7 (hsu_2021, patch), 5 (bowman_2023, patch), 16 (dobischok_2023, patch).
- Share 10 (about 76k): myths 11 (lipton_2017), 14 (ross_2020, patch).
