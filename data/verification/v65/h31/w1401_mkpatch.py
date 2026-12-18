import json, glob
c = [c for f in glob.glob('data/claims/*.json') for c in json.load(open(f)) if c['id'] == 'cl_gen_drug_busts_overdoses'][0]
old = c['statement']
ind = old.replace(' Certainty: very low. Status: single study.', '')
assert ind != old
assert "Limits: one observational" in ind
ind = ind.replace("Limits: one observational study in one city; the authors state", "Limits for Indianapolis: the authors state")
sf = ("In two US cities studied by different teams, more overdose deaths, not fewer, followed police drug seizures nearby in the days after. "
 "In San Francisco, from January 2020 to August 2023 (Kral et al., 2025; JAMA Network Open; a cross-sectional space-time study of medical examiner records and public police crime records), "
 "2,653 police drug seizure events with a drug-selling (distribution) charge (the abstract's count; the results section gives 2,674 seizure events) and 1,833 overdose deaths in which an opioid was found (1,686 with fentanyl or a fentanyl analog) were analysed in a model that took account of the yearly trend, the COVID-19 shelter-in-place period, neighbourhood deprivation and population density. "
 "Within 100 metres of a seizure, the risk of a fatal opioid overdose was raised on the day after (relative risk 1.74, 95% CI 1.06 to 2.83) and stayed raised for 7 days, though smaller (day 2: 1.55; day 3: 1.45; day 7: 1.27, 1.11 to 1.46); the same pattern held within 250 metres (day 1: 1.39; day 7: 1.18) and 500 metres (day 1: 1.29; day 7: 1.12), weaker further away in time and distance. "
 "For deaths with fentanyl found, the results within 100 metres were similar in size but not statistically significant (the model for day 1 did not converge, too few deaths), and significant at 250 and 500 metres. "
 "The authors suggest that enforcing drug-selling laws may be having the unintended effect of more overdose deaths; their proposed reason, not tested in the study, is that arrests remove sellers and push people to new sources whose drugs are unpredictable. "
 "Limits for San Francisco: records only, so a link and not a cause; drug markets are not randomly placed in a city, and where people died may not be where they bought drugs; seizures involving opioids are likely undercounted because police do not test every seizure, and what was seized could not be compared with what was found in the people who died; it is not known whether those arrested were in fact selling; policing in one city may not apply elsewhere. "
 "In Indianapolis: ")
newst = sf + ind[0].lower() + ind[1:] + " Neither study found fewer overdose deaths near seizures at any distance or time it tested. Certainty: very low. Status: replicated in two cities by different teams; both observational."
newst = newst.replace("In Indianapolis: in Marion County", "In Marion County")
plain = ("Do police drug busts make the streets safer from overdose? Two studies in two US cities found the opposite pattern. "
 "In San Francisco (2020 to 2023), the risk of dying of an opioid overdose within 100 metres of a police drug seizure was 1.74 times the expected risk the next day, and stayed raised for a week, fading with time and distance. "
 "In Indianapolis (2020 and 2021), there were 3 overdose deaths within 100 metres in the week after every 100 opioid seizures, where chance alone would predict less than 1, and overdoses treated by ambulance crews and their use of naloxone, the overdose-reversing medicine, also went up. "
 "Neither study found fewer overdose deaths near seizures at any distance or time tested. "
 "The San Francisco authors think arrests may push people to new sellers whose drugs are unpredictable, but they did not test this. "
 "Both studies use records, so they show that deaths rose near seizures, not that the seizures caused them: police may also work more where drug markets and overdoses are already busy.")
A = dict(study_card="sc_kral_2025", page="PMC HTML", anchor_status="ai-located", located_by="AI reader 1401 (v65 writer), from the PMC full text",
         located_on="2026-12-18", source_read="PMC full text PMC11923703 (JAMA Network Open), all sections and Tables 1 and 2; figures not read")
def an(locator, locate, extracted, role="supports"):
    d = dict(reference="kral_2025"); d.update(A); d.update(locator=locator, locate=locate, extracted=extracted, role=role); return d
ev = [
 an("Abstract, Design, Setting, and Participants; Exposures",
    "location- and time-stamped overdose mortality data from the Office of the Chief Medical Examiner",
    "Cross-sectional study using location- and time-stamped overdose mortality data from San Francisco's Office of the Chief Medical Examiner and publicly available crime data from the San Francisco Police Department, 2020 to 2023, to assess whether the location and time of law enforcement drug seizures involving a drug distribution charge were associated with subsequent opioid-involved overdose mortality; data analysed from January 2020 to September 2023."),
 an("Methods > Data Sources, 1st paragraph",
    "2181 deaths in San Francisco that were determined to be caused by drug toxicity",
    "Overdose deaths from January 1, 2020, to August 31, 2023: 2181 deaths caused by drug toxicity, of which 1833 tested positive for any opioid or synthetic opioid, including heroin and fentanyl analogs, and 1686 for any fentanyl analog; the medical examiner tests every decedent's blood for a large panel of drugs, and every death had a time and an address where the person was found."),
 an("Abstract, Results",
    "There were 2653 drug seizure crime events that involved any drug distribution charge",
    "There were 2653 drug seizure crime events that involved any drug distribution charge and 1833 overdose deaths that tested positive for any opioid or synthetic opioid."),
 an("Results, 1st paragraph",
    "During the study period, 2674 drug seizure crime events occurred",
    "The results section gives 2674 drug seizure crime events during the study period (the abstract gives 2653 events involving a distribution charge); monthly seizures ranged from 16 to 106 and rose from January 2022, when the Mayor declared a state of emergency; most opioid-involved deaths were in the Tenderloin and adjacent South of Market neighborhoods.",
    role="qualifies"),
 an("Methods > Statistical Analyses, 3rd paragraph",
    "Population density at the block group-level was log-transformed and used as an offset endemic term",
    "The background (endemic) part of the model included a centered time trend, an indicator for the COVID-19 shelter-in-place period and the Neighborhood Deprivation Index, with population density as an offset; race and ethnicity measures were dropped as highly collinear with the deprivation index, and percentage of males for lack of variation."),
 an("Table 2, rows '100 m', '250 m' and '500 m', Day 1 to Day 7, any opioid",
    "Day 7 | 1.27 (1.11-1.46) | .001",
    "Risk ratios of police drug distribution charge seizures with any-opioid overdose mortality (n = 1833), RR (95% CI): 100 m Day 1 1.74 (1.06-2.83), Day 2 1.55 (1.09-2.21), Day 3 1.45 (1.08-1.93), Day 7 1.27 (1.11-1.46); 250 m Day 1 1.39 (1.15-1.68), Day 7 1.18 (1.14-1.22); 500 m Day 1 1.29 (1.20-1.39), Day 7 1.12 (1.10-1.14); all statistically significant."),
 an("Results > Epidemic Model, 2nd paragraph; Table 2, fentanyl analog column and note a",
    "While the effect sizes were similar for fatal fentanyl overdoses in the 100-meter bandwidth",
    "For fatal fentanyl overdoses (n = 1686), effect sizes in the 100-meter bandwidth were similar but not statistically significant (Day 2 1.47 (0.87-2.50), Day 3 1.25 (0.81-1.93), Day 7 1.20 (0.96-1.49)), and the model for 1 day and 100 meters did not converge because of a low number of exposed deaths; at 250 m and 500 m all fentanyl results were statistically significant (e.g., 250 m Day 1 1.42 (1.08-1.86)).",
    role="qualifies"),
 an("Methods > Data Sources, 2nd paragraph",
    "thereby making people procure drugs from new sources with unpredictable drug solutions",
    "The hypothesized mechanism was that law enforcement removes people who provide drugs from the community by arresting them for distribution, making people procure drugs from new sources with unpredictable contents; this mechanism was not measured in the study.",
    role="qualifies"),
 an("Abstract, Conclusions and Relevance",
    "may be having an unintended negative consequence of increasing opioid overdose mortality",
    "The authors conclude that the findings suggest that enforcement of drug distribution laws to increase public safety in San Francisco may be having an unintended negative consequence of increasing opioid overdose mortality."),
 an("Discussion > Limitations, 1st paragraph",
    "Drug markets are not randomly located in a city, and where people overdose",
    "Limitations named by the authors: possible misclassification of the time and place of deaths and of seizures; seizures involving opioids are likely undercounted because police do not test every drug they seize, so seized drugs cannot be compared with those in decedents; drug markets are not randomly located and where people overdose may not be where they buy; it is unknown whether those arrested were actually distributing, for how long or to how many; San Francisco policing may not generalize.",
    role="qualifies"),
]
grade_set = {
 "grade.domains.risk_of_bias.note": "Two observational space–time studies (sc_ray_2023, ROBINS-E high; sc_kral_2025): neither can separate seizures causing overdoses from police working where drug markets and overdoses are already concentrated; the San Francisco model adjusts for neighbourhood deprivation, population density, trend and the COVID-19 period, but drug markets are not randomly placed and where people died may not be where they bought. Substances were identified by officers or not tested, and in Indianapolis overdoses without a call to emergency services are missing.",
 "grade.domains.inconsistency.note": "Two studies in two cities, by different teams, with different methods (a Knox-type test in Indianapolis; an endemic–epidemic model in San Francisco), point the same way: more overdose deaths near seizures in the following days, weaker further away; in San Francisco fentanyl deaths within 100 metres were similar in size but not statistically clear.",
 "grade.domains.indirectness.note": "Worded for two US cities in 2020–2023, with fentanyl-dominated supplies, and for the police seizures each study counted (opioid or stimulant seizures in Indianapolis; seizures with a selling charge in San Francisco); no claim that the pattern holds elsewhere.",
 "grade.domains.imprecision.note": "Intervals for the opioid results at 100 metres exclude no effect in both cities, though the San Francisco day-1 interval is wide (1.06 to 2.83); the wider-radius excesses are small.",
 "grade.domains.publication_bias.note": "Not assessable with two studies.",
 "grade.reasoning": "Two observational studies, starting low, rated down one level for risk of bias because place-and-time records cannot separate seizures causing deaths from police working where overdoses are already likely, giving very low. The two cities agree, which is why the status is replicated, but agreement between studies with the same weakness does not lift the certainty. Rated as worded: more overdose deaths followed police seizures nearby than expected, most clearly within 100 metres and a few days; neither study shows that seizures cause deaths, and neither found a setting where seizures were followed by fewer deaths. The Indianapolis abstract's two-fold example is not used because the article's figures do not show it.",
}
patch = [{
 "claim": "cl_gen_drug_busts_overdoses",
 "expect": {"version": "0.1.2", "status": "single-study"},
 "set": dict({
   "statement": newst, "plain": plain, "status": "replicated",
   "population": "Residents of two US cities: San Francisco, January 2020 to August 2023 (1,833 opioid-involved overdose deaths from medical examiner records), and Marion County, Indiana (Indianapolis; population of nearly 1 million), 2020–2021: 1,171 fatal overdoses from coroner records and nonfatal overdoses and naloxone administrations recorded by Indianapolis Emergency Medical Services",
   "exposure": "Police drug seizures: in San Francisco, seizure events with a drug distribution charge from public police crime data (2,653 per the abstract); in Indianapolis, seizures from the Indianapolis Metropolitan Police Department property room, judged disruptive and in the community, logged as opioid-related (2,110 events) or stimulant-related (3,039 events); substances identified by officers, not by laboratory test",
   "comparator": "San Francisco: the background rate of overdose deaths in a space-time model (yearly trend, COVID-19 period, neighbourhood deprivation, population density); Indianapolis: overdose counts expected by chance (seizure dates shuffled 200 times with overdose places and dates kept), and counts in the same radius and number of days before each seizure",
   "outcome": "Fatal opioid (and fentanyl) overdoses within 100, 250 and 500 metres and 1, 2, 3 and 7 days of a seizure (San Francisco); fatal overdoses, nonfatal overdoses attended by EMS, and EMS naloxone administrations within 100, 250 and 500 metres and 7, 14 and 21 days, per 100 seizure events (Indianapolis)",
   "magnitude": "Kral et al. (2025), San Francisco, Table 2, any-opioid deaths (n = 1833), RR (95% CI): 100 m day 1 1.74 (1.06–2.83), day 2 1.55 (1.09–2.21), day 3 1.45 (1.08–1.93), day 7 1.27 (1.11–1.46); 250 m day 1 1.39 (1.15–1.68), day 7 1.18 (1.14–1.22); 500 m day 1 1.29 (1.20–1.39), day 7 1.12 (1.10–1.14). Fentanyl deaths (n = 1686), 100 m: day 2 1.47 (0.87–2.50), day 3 1.25 (0.81–1.93), day 7 1.20 (0.96–1.49), day 1 not estimable; 250 m and 500 m all significant. " + c["magnitude"],
 }, **grade_set),
 "evidence_add": ev,
 "bump": "minor",
 "change": "Second city added by AI reader 1401 (v65 writer, batch h31): Kral et al. (2025), San Francisco, read in full from the PMC full text (10 new anchors, ai-located); statement, plain, population, exposure, comparator, outcome, magnitude and grade notes widened to two cities; status single-study to replicated (two cities, different teams); certainty unchanged (very low)."
}]
json.dump(patch, open('data/claims/_incoming/patch_v65_w1401.json', 'w'), indent=1, ensure_ascii=False)
print(newst[:300]); print(len(newst))
