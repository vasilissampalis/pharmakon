#!/usr/bin/env python3
"""Writer 1605, batch h35: builds data/claims/_incoming/v65_w1605.json (three new answers). Run with python3 -I from the repo root."""
import json

D = "2026-12-18"
WHO = "AI reader 1605 (v65 writer), from the PDF"
VERIF = {"status": "draft", "drafted_by": "AI reader 1605 (v65 writer)", "drafted_on": D}


def a(ref, card, locator, locate, extracted, role, src, quote=None):
    e = {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": locator, "locate": locate,
         "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": WHO.replace("from the PDF", "from the PMC full text"),
         "located_on": D, "source_read": src}
    if quote:
        e["quote"] = quote
    return e


def dom(levels, note):
    return {"levels": levels, "note": note}


V = ("vanamsterdam_2020", "sc_vanamsterdam_2020")
VS = "PMC full text PMC7249611"
M = ("matsukubo_2025", "sc_matsukubo_2025")
MS = "PMC full text PMC11962669"
K = ("laup_2022", "sc_laup_2022")
KS = "PMC full text PMC9124704"

mdma = {
 "id": "cl_mdma_party_risk",
 "substance": "mdma",
 "section": 6,
 "statement": (
  "In the Netherlands and Great Britain, a risk-assessment review (van Amsterdam, Pennings & van den Brink, 2020; Journal of Psychopharmacology; no "
  "funding) estimated how often taking ecstasy is followed by a health incident or a recorded death, by dividing national counts by survey estimates of "
  "how many people used each drug and how often. Finding no usable data in peer-reviewed studies, it used government monitoring reports, so its counts are "
  "second-hand and its risks are the authors' calculations under stated assumptions. Non-fatal incidents, Netherlands, 2017: the Monitor Drug Incidents "
  "recorded 1,747 ecstasy-related incidents from first aid posts at parties and festivals, emergency departments, ambulances and forensic doctors; 662 "
  "(38 in 100) were moderate or severe, meaning the person was insufficiently responsive or not responsive (below 15 on the Glasgow Coma Scale), and 1,201 "
  "(69 in 100) involved ecstasy only. Assuming that the monitor saw a third of all incidents (a deliberately cautious figure: the authors' own estimate of "
  "its coverage was 70 in 100), 370,000 people who used ecstasy in the past year and 4.8 pills per person per year (medians from Dutch surveys of "
  "party-goers, students and pub and coffee-shop visitors), the authors estimate one moderate or severe incident per 900 pills (0.11 in 100), against "
  "one per 1,600 doses of cocaine (0.06 in 100) and one per 95 doses of GHB (1.05 in 100), worked out the same way: per dose, the estimated risk after "
  "GHB was about 10 times that after an ecstasy pill, and after cocaine about half. Per person, they estimate that in a year about 1 in 70 people who used "
  "ecstasy had an incident of any severity, most of them mild, and about 1 in 700 a severe one. Deaths, Great Britain, 2017: 56 deaths in England and Wales "
  "in which ecstasy was mentioned on the death certificate (other drugs could be mentioned too), among about 550,000 people who used it in the past year, "
  "give about 1 in 10,000 people per year (0.010 in 100); in Scotland, 27 deaths among about 45,000 give 0.060 in 100, six times higher; counting only "
  "deaths in which MDMA was the only drug named (35 and 3), the estimate is about one death per 33,000 pills in both, assuming two pills a year. In England "
  "and Wales the same year, recorded deaths per person who used the drug in the past year were 0.35 in 100 for heroin and morphine, 0.05 in 100 for cocaine "
  "and 0.005 in 100 for amphetamine. The abstract and the Discussion's summary call 0.01 to 0.06 in 100 the risk of ecstasy alone, but the paper's Table 4 "
  "shows that those figures count all ecstasy-related deaths, other drugs included; this answer follows the table. Harms the paper states plainly: the "
  "authors conclude that ecstasy is not a safe substance and that its use still implies a considerable health risk; overheating is the most commonly "
  "reported harm, overheating and low blood sodium were the most severe signs in emergency reports, and a considerable number of deaths have been "
  "described after a single pill. 546 of the 1,747 incidents (31 in 100) involved ecstasy with other substances, mostly alcohol and GHB, and these were "
  "more often moderate or severe than ecstasy alone (57 against 29 in 100; with alcohol, 35 against 21 in 100), which the authors say does not by itself "
  "show that the combination caused the difference; they add that stimulants such as amphetamine and cocaine may substantially increase ecstasy's acute "
  "toxicity, and that pills sold as ecstasy have occasionally contained PMA or PMMA, which are substantially more dangerous. People with an ecstasy-only "
  "incident were younger than people with a cocaine incident (62 against 24 in 100 under 25). The authors note that cocaine's reputation as the more "
  "harmful drug rests mainly on long-term use and dependence, which these figures of acute harm do not cover. Limits: the counts come from a monitor that "
  "covers only part of the Netherlands and from death registers; how many people used each drug and how often are survey estimates and assumptions; use "
  "was self-reported in the incident data; deaths are not routinely tested after death, under-reporting is likely, and when tests are done MDMA is rarely "
  "(at most 28 in 100 cases) the only drug found; one year of data from two countries; the paper does not adjust for age, setting or amounts, and it covers "
  "acute harm only. The authors call their figures just the best estimates currently available. The answer on the horse-riding comparison covers the "
  "editorial behind that popular claim, and the answer on ecstasy deaths covers which other drugs are found."),
 "plain": (
  "Is ecstasy the most dangerous drug at parties? Not by these estimates. Using Dutch health-service records from 2017, researchers estimated that a "
  "moderate or severe health incident (the person could not respond normally) followed about 1 in 900 ecstasy pills, against about 1 in 95 doses of GHB, "
  "roughly 10 times higher, and about 1 in 1,600 doses of cocaine, about half. In British death records, deaths linked to ecstasy came to about 1 in "
  "10,000 people who used it in a year in England and Wales (about 1 in 1,660 in Scotland), close to cocaine and far below heroin and morphine (about 1 "
  "in 290). That does not make ecstasy safe, and the authors say so: about 1 in 70 people who used it had some incident in a year, mostly mild; "
  "overheating is the commonest harm; deaths have followed a single pill; and incidents involving other drugs too, mostly alcohol and GHB, were more often "
  "serious. These are rough sums: the records miss many cases, deaths are not always tested, and how many pills people take was estimated from surveys."),
 "population": "People in the Netherlands with an ecstasy-, cocaine- or GHB-related incident reported to the national Monitor Drug Incidents in 2017 (1,747 ecstasy-related), and deaths in England and Wales (56) and Scotland (27) in 2017 in which ecstasy was mentioned or implicated, set against survey estimates of people who used each drug in the past year (370,000 in the Netherlands; about 550,000 in England and Wales and 45,000 in Scotland)",
 "exposure": "Recreational ecstasy (MDMA) use, as reported by the person or recorded by the service or death register",
 "comparator": "Cocaine and GHB incidents from the same Dutch monitor; recorded deaths related to heroin and morphine, cocaine and amphetamine in England and Wales",
 "outcome": "Estimated yearly risk of a moderate or severe acute health incident per pill or dose, and of a recorded drug-related death per person who used the drug in the past year",
 "relation": "describes",
 "magnitude": "Netherlands 2017 (Table 3; coverage assumed 33%, 4.8 ecstasy pills a year): moderate to severe incident per pill 0.11% (1 in 900); cocaine per dose 0.06% (1 in 1600); GHB per dose 1.05% (1 in 95); severe per pill 0.03% (1 in 3400), cocaine 0.02% (1 in 6000), GHB 0.47% (1 in 212); any incident per person 1.4% (1 in 70); severe per person 0.14% (1 in 700). Deaths 2017 (Table 4): England and Wales 0.010% per person (1 in 10,000), Scotland 0.060% (1 in 1660); MDMA alone 0.003% per pill (1 in 33,000) in both; heroin and morphine 0.35% (1 in 290), cocaine 0.05% (1 in 2000), amphetamine 0.005% (1 in 20,000). Non-fatal incidents with other substances 546 of 1747 (31%, Table 2), moderate to severe 57% against 29% for ecstasy alone.",
 "evidence": [
  a(*V, "Data, data quality and confounding variables, 1st paragraph", "no eligible data were available in the scientific studies retrieved via PubMed",
    "Most information on ecstasy intoxication comes from case reports, case series and emergency-department audits without the number of people using ecstasy, so no eligible data came from peer-reviewed studies; usable information came from governmental and non-governmental organisations found via Google Scholar.",
    "qualifies", VS),
  a(*V, "Data, data quality and confounding variables, 2nd paragraph", "Insufficiently responsive or non-responsive was defined by a cut-off <15 using the Glasgow Coma Scale",
    "Non-fatal incidents come from the Dutch Monitor Drug Incidents (first aid posts at large parties and festivals, emergency departments, ambulance posts, forensic doctors, plus further emergency-department data). Incidents are graded light (mild, well responsive), moderate (insufficiently responsive) or severe (non-responsive, sub-comatose or aggressive); the cut-off is below 15 on the Glasgow Coma Scale. Incidents involving foreign tourists were removed.",
    "supports", VS),
  a(*V, "Results > Ecstasy-related non-fatal incidents, 2nd paragraph; Table 2", "1201 out of 1747 cases (69%) referred to use of only ecstasy",
    "In 2017 the monitor reported 5905 drug-related incidents, 1747 ecstasy-related; 1201 (69%) involved ecstasy only and 546 ecstasy with other substances, mostly alcohol (43%) and GHB (36%). Of all ecstasy-related incidents 62% were light, 28% moderate and 10% severe (moderate to severe 662, 38%, Table 2). Moderate to severe: 57% with other substances against 29% ecstasy alone; 35% against 21% with and without alcohol.",
    "supports", VS),
  a(*V, "Results > Ecstasy-related non-fatal incidents, 3rd paragraph; Table 1", "we applied a conservative estimate of the coverage by MDI of 33%",
    "The authors estimated that the monitor covers 70% of incidents but applied a conservative 33% (multiplier 3.0). With 370,000 last-year ecstasy users and a median of 1.2 pills per session on 4.0 days a year (4.8 pills per year per user), about 1.8 m pills a year give 1 incident in 340 pills (0.3%), 1 moderate to severe incident in 896 pills (0.11%) and 1 severe incident per 717 users (0.14%); most incidents (62%) are mild.",
    "supports", VS),
  a(*V, "Table 3", "Moderate to severe incidents per pill | 0.11 | 1 in 900 pills",
    "Table 3: ecstasy, all incidents per user 1.4% (1 in 70 users), all incidents per pill 0.3% (1 in 340 pills), moderate to severe per pill 0.11% (1 in 900 pills), severe per pill 0.03% (1 in 3400 pills), severe per user 0.14% (1 in 700 users); cocaine, moderate to severe per dose 0.06% (1 in 1600 doses), severe per dose 0.02% (1 in 6000 doses); GHB, moderate to severe per dose 1.05% (1 in 95 doses), severe per dose 0.47% (1 in 212 doses). Footnote: four sessions yearly for cocaine, 2.5 for GHB.",
    "supports", VS),
  a(*V, "Results > Ecstasy-related non-fatal incidents, 5th paragraph", "gives a two-fold lower and 10-fold higher risk for a moderate to severe incident",
    "Cocaine (250,000 last-year users) and GHB risks were estimated the same way, with 30% coverage and 4 and 2.5 yearly sessions: 0.06% and 1.05% per dose, so one dose of cocaine gives a two-fold lower and one dose of GHB a 10-fold higher risk of a moderate to severe incident than one ecstasy pill.",
    "supports", VS),
  a(*V, "Results > Ecstasy-related fatal incidents, 2nd paragraph; Data, data quality and confounding variables > Items B-D, 2nd paragraph; Table 4", "the number of 56 MRDs gives an estimate of 0.01% per year",
    "In England and Wales in 2017 the Office for National Statistics reported 56 ecstasy-related deaths (ecstasy mentioned on the death certificate, other drugs may be mentioned as well), with MDMA solely implicated in 35. With 550,000 last-year ecstasy users (prevalence 1.7%, ages 16-59), that is 0.01% per year, one per 10,000 users; assuming two pills a year, 0.005% per pill, and 0.003% per pill (1 in 33,000) for MDMA alone.",
    "supports", VS),
  a(*V, "Results > Ecstasy-related fatal incidents, 3rd paragraph; Table 4", "the rate of MRD per ecstasy user in Scotland is six times higher",
    "In Scotland 27 ecstasy-related deaths in 2017, 3 with MDMA alone, among 45,000 last-year users (1.3%): 0.06% per user, six times England and Wales; 0.003% per session for MDMA alone. Yearly death risk per user in England and Wales: heroin and morphine 0.35%, cocaine 0.05%, amphetamine 0.005%.",
    "supports", VS),
  a(*V, "Table 4, rows 'England and Wales', 'Scotland', 'Opiates (heroin and morphine)', 'Cocaine', 'Amphetamine', and note c", "Opiates (heroin and morphine) | 0.35 | 1 in 290 users",
    "Table 4: England and Wales 0.010% (1 in 10,000 users); Scotland 0.060% (1 in 1660 users); solely MDMA 0.003% (1 in 33,000 pills) in both; opiates (heroin and morphine) 0.35% (1 in 290 users); cocaine 0.05% (1 in 2000 users); amphetamine 0.005% (1 in 20,000 users). Note c: in 2017 in England and Wales 1164, 432 and 91 deaths related to heroin+morphine, cocaine and amphetamine, among 335,000, 875,000 and 1.7 m users.",
    "supports", VS),
  a(*V, "Abstract, Results; Discussion > Summary, 1st paragraph; compared with Table 4", "the estimated risk of ecstasy alone per user is 0.01–0.06%",
    "The abstract and the Discussion's summary describe 0.01-0.06% per user as the risk of ecstasy alone, but in Table 4 the 0.010% and 0.060% rows are all ecstasy-related deaths in England and Wales and Scotland, and the solely-MDMA rows are 0.003% per pill (editors' reading: the table is followed).",
    "qualifies", VS),
  a(*V, "Abstract, Conclusion; Conclusion, 1st paragraph", "The few data that are available show that ecstasy is not a safe substance",
    "The authors conclude that almost no data are available on ecstasy's health risks, that the few available show it is not a safe substance, and that, compared with heroin and morphine, the acute risk per user and per session is relatively low; the Conclusion adds that ecstasy use still implies a considerable health risk that should not be underestimated.",
    "qualifies", VS, quote="ecstasy is not a safe substance"),
  a(*V, "Discussion > Relative risk, 1st paragraph; Introduction, 4th paragraph; Discussion > Data quality, 1st paragraph", "fatal cases have been described following the consumption of one ecstasy pill",
    "A considerable number of fatal cases have been described after one ecstasy pill, which may partly be caused by unfavourable circumstances leading to hyperthermia; the extent and duration of hyperthermia, not the dose, predicts severity in case studies. Hyperthermia is the most commonly reported adverse effect; in emergency-department reports the most severe clinical signs were hyperthermia and hyponatraemia.",
    "qualifies", VS),
  a(*V, "Discussion > Non-fatal incidents, 4th paragraph", "stimulants (notably amphetamine and cocaine) may substantially enhance",
    "The higher share of moderate to severe incidents when ecstasy was combined with other substances (57% against 29%) does not necessarily imply that the combination creates a higher harm level, the authors write; stimulants (notably amphetamine and cocaine) may substantially enhance ecstasy's acute toxicity, and people who use several drugs may behave more riskily.",
    "qualifies", VS),
  a(*V, "Discussion > Non-fatal incidents, 2nd paragraph", "the relatively higher harm of cocaine is mainly based on the effects of chronic use",
    "The per-dose risk of cocaine appeared about two times lower than ecstasy's, which the authors find surprising because cocaine is often regarded as more harmful; that view rests mainly on chronic use and higher dependence potential. People with an ecstasy-only incident were younger (62% under 25) than those with a cocaine incident (24%).",
    "qualifies", VS),
  a(*V, "Discussion > Limitations of this study, 1st paragraph", "the risk rates presented in this paper are just the best estimates currently available",
    "Use in the monitor data is self-reported and liable to bias; registration can be incorrect; the 33% coverage is a conservative and indicative estimate; Global Drug Survey data were not eligible (selected samples with many clubbers); death figures may be under-reported and ecstasy may be used more often than assumed.",
    "qualifies", VS),
  a(*V, "Discussion > Limitations of this study, 2nd paragraph", "MDMA is rarely (up to 28% of cases) the only drug found in the blood",
    "Fatal cases are not routinely autopsied and fully screened, so post-mortem toxicology is not always available; under-reporting in the Netherlands is evident; most ecstasy use involves other substances, and when autopsies are done MDMA is rarely (up to 28% of cases) the only drug found; contaminated or false pills, including PMA and PMMA, which are substantially more dangerous than MDMA, may affect the risk.",
    "qualifies", VS),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": dom(1, "Counts from a monitor covering part of the Netherlands and from death registers without routine toxicology; denominators from surveys and assumed uses per year (coverage set at 33% against the authors' own 70%); self-reported use; under-reporting acknowledged (card sc_vanamsterdam_2020)."),
   "inconsistency": dom(0, "One paper; the per-pill incident estimate agrees with a Dutch Global Drug Survey self-report (0.125%) cited in the paper; internal inconsistencies between text and tables are handled by following the tables."),
   "indirectness": dom(0, "Worded for the Netherlands and Great Britain in 2017 and for acute harm only."),
   "imprecision": dom(0, "No intervals can be given; the answer uses orders of magnitude only."),
   "publication_bias": dom(0, "Not applicable to national register counts."),
   "large_effect": {"levels": 0},
   "dose_response": {"levels": 0},
   "plausible_confounding": {"levels": 0}
  },
  "certainty": "very-low",
  "reasoning": "Descriptive estimates from register counts start low and are rated down one level for the rough denominators, assumed uses per year, partial coverage and untested deaths, giving very low. Rated as worded: in these Dutch and British estimates for 2017, an ecstasy pill carried a smaller estimated acute risk per dose than a dose of GHB and a larger one than cocaine, and recorded ecstasy-related deaths per person were near cocaine's and far below heroin and morphine's; the answer does not say ecstasy is safe."
 },
 "status": "single-study",
 "verification": VERIF,
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h35 (AI reader 1605, v65 writer): van Amsterdam et al. 2020 read in full from PMC."}]
}

psi = {
 "id": "cl_psi_canada_dispensaries",
 "substance": "psilocybin",
 "section": 10,
 "statement": (
  "Psilocybin is illegal in Canada under the Controlled Drugs and Substances Act; legal access is only through clinical trials or Health Canada's Special "
  "Access Program, and psilocybin products remain unlicensed (Matsukubo et al., 2025; JAMA Network Open; a cross-sectional study). Yet searching Google, "
  "Google Maps and media reports for every one of Canada's 42 major urban areas and their surroundings, in November 2023 and May 2024, and checking each "
  "store against a second source, the researchers identified 68 shops advertising psilocybin for sale at a physical address; 11 closed between the two "
  "searches, leaving 57 open in May 2024 (0.18 per 100,000 people aged 15 or older) in 15 of the 42 major cities, all in 4 of 13 provinces and territories, "
  "38 in Ontario and 17 in British Columbia. 35 of the 57 (61 in 100) belonged to chains, one national chain running 18, and 52 had an online presence. "
  "About 815,628 people (2.6 in 100 of those aged 15 or older) lived within 1 km of one; in the city of Vancouver, 37.9 in 100. Of the 50 store websites "
  "(a chain's website counted for each of its stores), 44 (88 in 100) offered delivery; 24 (48 in 100) had an age check, a pop-up box to tick, and none "
  "asked for identification; 45 (90 in 100) made health claims and 45 gave at least one health warning; half also sold other substances, most often DMT "
  "(23 of 25) and cannabis (20 of 25). Of the 46 stores whose products could be listed, all sold dried mushrooms, 45 microdosing capsules, 43 gummies and "
  "42 chocolate, and 30 (65 in 100) sold psilocybin products made to look like brand-name snack foods, such as a spread mimicking Nutella. Among the 22 "
  "different websites, 19 (86.4 in 100) claimed mental health benefits, most often for anxiety (81.8 in 100), depression (77.3) and post-traumatic stress "
  "disorder (72.7); 5 (22.7 in 100) placed such benefits in psychedelic-assisted therapy, the setting of most trials, and only 2 (9.1 in 100) cited a study. "
  "19 of 22 gave at least one warning, but 7 (31.8 in 100) warned people with a history of psychosis, bipolar disorder or schizophrenia, 3 (13.6 in 100) "
  "warned about pregnancy or breastfeeding, and 2 (9.1 in 100) about driving or other risky activities; 9 (40.9 in 100) claimed product safety or quality "
  "testing, with no details given. The authors note that such health claims would breach the rules for advertising prescription drugs and for promoting "
  "cannabis, that one website called a strain an excellent treatment for bipolar disorder although no study has tested that, and that the safety and "
  "contents of the products are unverified; they suggest that regional differences in police enforcement may explain where the shops are, citing anecdotal "
  "reports, and raise concern, not measured here, that snack look-alikes could be eaten by accident, as with cannabis edibles. Limits: two snapshots six "
  "months apart in a market that changes quickly; only shops with a physical address and a web or media presence (online-only sellers, street sales and "
  "home growing not counted), so some shops may have been missed and some closed shops may have looked open; what the websites said was read, not what the "
  "products contained; Canada only; no data on purchases or harm. The answer on shop 'magic mushroom' sweets in Oregon covers what such products were found "
  "to contain."),
 "plain": (
  "Are the magic mushroom shops in Canada legal? No. Selling psilocybin, the active compound of magic mushrooms, is illegal in Canada outside clinical "
  "trials and a special access scheme for patients. Yet in May 2024 researchers found 57 shops advertising magic mushrooms at street addresses, in 15 of "
  "Canada's 42 major cities, most of them in Ontario and British Columbia and most belonging to chains. Nearly all had websites, most offered delivery, "
  "fewer than half had even a tick-box age check, and none asked for ID. Most websites claimed the mushrooms help with anxiety, depression or PTSD, but "
  "only 2 of 22 cited any research, and few mentioned that trials gave psilocybin with therapy. Warnings that matter were rare: about a third warned people "
  "with a history of psychosis or bipolar disorder, and fewer warned about pregnancy or driving. Two in three shops sold mushroom sweets made to look like "
  "famous snack brands. The researchers read the websites, not the products, so this shows what was sold and said, not what was in the products or who "
  "was harmed."),
 "population": "Shops advertising psilocybin products at a physical address in Canada found by systematic web and map searches and media reports in November 2023 and May 2024 (68 identified, 57 open in May 2024; 50 store websites, 22 unique websites)",
 "exposure": "Unlicensed retail sale of psilocybin products",
 "comparator": "None (descriptive); independent stores compared with chains",
 "outcome": "Number and location of shops, products sold, delivery and age checks, and health claims and warnings on their websites",
 "relation": "describes",
 "magnitude": "57 stores open May 2024 (68 identified; 11 closed), 0.18 per 100,000 aged 15 or older, in 15 of 42 major urban centres (35.7%); 35 (61.4%) in chains; 815,628 people (2.6%) within 1 km. Of 50 store websites: delivery 44 (88.0%), age gate 24 (48.0%), none requiring ID, health claims 45 (90.0%), warnings 45 (90.0%), other substances 25 (50.0%; DMT 23, cannabis 20). Of 46 with product data: brand look-alike edibles 30 (65.2%). Of 22 unique websites: mental health claims 19 (86.4%), therapy context 5 (22.7%), academic study cited 2 (9.1%); warnings on psychosis, bipolar disorder or schizophrenia history 7 (31.8%), pregnancy or breastfeeding 3 (13.6%), driving or risky activity 2 (9.1%); product safety claims 9 (40.9%).",
 "evidence": [
  a(*M, "Discussion, 3rd paragraph; Introduction, 2nd paragraph", "While psilocybin is illegal in Canada under the Controlled Drugs and Substances Act",
    "Psilocybin is illegal in Canada under the Controlled Drugs and Substances Act; psilocybin products remain unlicensed, and the two routes to legal access authorized by Health Canada are clinical trials and the Special Access Program. The authors call the retail market a gray market and suggest that regional variation in enforcement may explain where stores are, with anecdotal reports that many municipal police forces do not make enforcement a priority.",
    "supports", MS),
  a(*M, "Methods > Data Collection and Sources > Psilocybin Stores, 1st and 2nd paragraphs", "at 2 time points, in November 2023 and May 2024",
    "Stores were found at 2 time points, November 2023 and May 2024, by Google and Google Maps searches in the 42 census metropolitan areas (search areas expanded to surrounding and rural regions) and by media reports, each validated by a second source; a store had to advertise selling psilocybin products at a physical location. Website content was dual extracted; chain websites were extracted once and applied to every location.",
    "supports", MS),
  a(*M, "Results > Description of Psilocybin Stores, 1st paragraph; Table 1", "From November 2023 to May 2024, we identified 68 psilocybin stores operating in Canada",
    "68 stores identified from November 2023 to May 2024; 11 closed between the extractions, leaving 57; 35 (61.4%) of those open were part of a chain, including 1 large national chain operating 18 (31.6%) stores; 52 (91.2%) had an online presence.",
    "supports", MS),
  a(*M, "Results > Description of Psilocybin Stores, 1st paragraph; Table 1", "none required identification or registration for age confirmation",
    "Of stores with a website (n = 50): age verification 48.0% (24), all pop-ups asking to check a box if older than 19, none requiring identification; delivery 88.0% (44); health claims 90.0% (45); health warnings 90.0% (45); half sold substances other than psilocybin, and among those 25 the most common were DMT (92.0%, 23) and cannabis (80.0%, 20).",
    "supports", MS),
  a(*M, "Results > Access to Psilocybin Retail Stores, 1st paragraph; Table 2", "psilocybin dispensaries were located within only 4 provinces",
    "As of May 2024, 0.18 stores per 100 000 people aged 15 or older (57 stores), in 15 of 42 major urban centres (35.7%); 815 628 people (2.6%) within 1 km of a store; stores in only 4 of 13 provinces and territories, Ontario 38 and British Columbia 17 (96.5%), Quebec 1 and Manitoba 1; within 1 km of a store lived 15.8% of the Toronto and 37.9% of the Vancouver census subdivision population aged 15 or older.",
    "supports", MS),
  a(*M, "Results > Psilocybin Products Sold, 1st paragraph; Table 1", "specifically designed to mimic a common brand-name snack food item",
    "Product data from 46 of the 50 stores with a website: dried mushrooms 100.0%, microdosing capsules 97.8%, chocolate 91.3%, gummies 93.4%, tea 56.5%, other infused products 34.8%; 65.2% offered at least one product designed to mimic a brand-name snack food, such as Mushtella, a Nutella spread mimic.",
    "supports", MS),
  a(*M, "Results > Health Benefit Claims, 1st and 2nd paragraphs; Results > Health Claims and Health Warnings, 1st paragraph; Table 3", "Overall, only 2 websites (9.1%) referenced academic studies as supportive evidence for a health claim",
    "Among the 22 unique websites, 86.4% made at least 1 mental health claim, most often anxiety (81.8%), depression (77.3%) and PTSD (72.7%); only 22.7% mentioned the benefits in the context of psychedelic-assisted therapy; 86.4% made nonmedical claims; physical claims included pain relief (36.4%); only 2 websites (9.1%) referenced academic studies.",
    "supports", MS),
  a(*M, "Results > Health Warnings, 1st and 3rd paragraphs; Table 3", "only 9.1% of websites stated the dangers of driving, operating heavy machinery",
    "86.4% of the 22 websites made at least 1 health warning; 54.5% warned about specific risk populations: children 31.8%, pregnancy or breastfeeding 13.6%, history of psychosis, bipolar disorder or schizophrenia 31.8%, other mental health conditions 50.0%. Only 9.1% stated the dangers of driving, operating heavy machinery or risky behaviour; 40.9% made product safety claims.",
    "supports", MS),
  a(*M, "Discussion, 4th and 5th paragraphs", "the safety and contents of products offered on websites are unverified",
    "The authors write that health and wellness claims on these websites violate the standards for advertising prescription drugs and differ from the rules for cannabis promotion; one website called a strain an excellent medical strain for bipolar disorder although, to their knowledge, no study has looked at efficacy for it; websites rarely said that benefits were found with psychotherapy; product safety claims gave no details and contents are unverified. They call for research on whether accidental ingestion of look-alike edibles will rise, as with cannabis edibles.",
    "qualifies", MS),
  a(*M, "Discussion > Limitations, 1st paragraph", "this study focused on brick-and-mortar psilocybin retailers, representing just one of several access points",
    "Limits stated: two cross-sectional time points 6 months apart in a changing market (11 stores closed); brick-and-mortar retailers only, not online-only delivery, street dealers or home cultivation; stores found through web or media presence, so some may have been missed and closed ones may have appeared active.",
    "qualifies", MS),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": dom(0, "A careful, dual-extracted census; stores without web or media presence may be missed, which would undercount, not overcount (card sc_matsukubo_2025)."),
   "inconsistency": dom(0, "One study; Table 3 rows whose percentages do not match their counts are not used."),
   "indirectness": dom(0, "Worded for shops with a physical address in Canada in 2023-24 and for what their websites said, not what products held."),
   "imprecision": dom(0, "Counts of a whole set of shops, not a sample."),
   "publication_bias": dom(0, "Not applicable.")
  },
  "certainty": "low",
  "reasoning": "A descriptive cross-sectional census starts low and is not rated down: the shops were searched systematically in every major city and checked against a second source, and the answer is worded for what was found and said, not for product contents or harm. Low, not higher, because it rests on one study at two points in a fast-changing market and on online visibility."
 },
 "status": "single-study",
 "verification": VERIF,
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h35 (AI reader 1605, v65 writer): Matsukubo et al. 2025 read in full from PMC."}]
}

kra = {
 "id": "cl_kra_metabolic_syndrome",
 "substance": "kratom",
 "section": 9,
 "statement": (
  "In one community in southern Thailand where possession and traditional use of kratom leaves are allowed under official supervision (Nam Phu "
  "sub-district, Surat Thani province, with a local charter for personal use), people who used kratom had metabolic syndrome less often than neighbours "
  "who did not, in a cross-sectional study (La-up et al., 2022; Heliyon; funded by the Centre for Addiction Studies, Thailand's Office of the Narcotics "
  "Control Board and Walailak University). The study took fasting blood and measurements from 285 adults who had used kratom in the past 12 months and were "
  "registered under the charter and 296 age-matched adults from the same area who had not (mean age about 55.8 and 55.7); pregnant women and people with a "
  "history of illicit drug abuse were excluded. These are the same community and the same numbers of people as the answer on kratom and the liver. "
  "Metabolic syndrome means at least three of five: a large waist, high triglycerides (a blood fat), low HDL ('good') cholesterol, high blood pressure "
  "and high fasting blood sugar (or medicines for them). It was found in 11.9 in 100 people who used kratom (95% CI 8.4 to 16.3) against 21.6 in 100 who "
  "did not (17.1 to 26.8); after adjusting for sex, age group, smoking, drinking and exercise, the odds were about half (adjusted odds ratio 0.56, 95% CI "
  "0.33 to 0.96; p = 0.035), and similar within drinkers and non-drinkers (0.57). Fewer people who used kratom were above the cut-offs for waist (35.4 "
  "against 61.8 in 100) and triglycerides (20.0 against 29.1 in 100), and fewer had low HDL (17.5 against 33.1 in 100); high fasting blood sugar (23.9 "
  "against 29.7) and high blood pressure (16.5 against 16.2) did not differ significantly. On average, people who used kratom had smaller waists (83.4 "
  "against 86.1 cm), lower BMI (23.1 against 25.2) and higher HDL (56.7 against 53.6 mg/dL), but their average triglycerides did not differ "
  "significantly (114.6 against 125.5 mg/dL, p = 0.077), although the abstract says 'lower triglycerides'; their average diastolic blood pressure was "
  "slightly higher (72.4 against 70.5 mmHg, p = 0.049). More kratom leaves a day did not go with less metabolic syndrome (5.0, 16.2, 7.2 and 9.6 in 100 by "
  "quarter of daily leaves; p = 0.363). The groups differed in other ways: people who used kratom were mostly men (78.6 against 29.7 in 100), smoked more "
  "(54.0 against 13.2 in 100), drank more (26.0 against 7.8 in 100) and less often exercised actively (28.1 against 38.5 in 100); in this study drinking "
  "was itself linked with less metabolic syndrome. The authors' abstract calls this a potential protective effect and the Discussion attributes it to "
  "kratom's effects, with suggested mechanisms that were not tested, but their Limitations state that the cross-sectional design means the link cannot be "
  "interpreted as causal; they name the sex imbalance (women in Thailand are more likely to be obese) and that diet and other possible confounders were "
  "not adjusted for. Harm the paper cites: other researchers found a fast heartbeat and high blood pressure to be common heart side effects of kratom "
  "(second-hand; this study found no difference in high blood pressure). Limits: one community, one point in time, traditional use of fresh leaves "
  "(chewing is the traditional method), registered people who used kratom; the leaves were not tested; it does not speak to kratom powders, extracts or "
  "products sold elsewhere (editors' note), nor to dependence, which the answer on whether kratom is addictive covers."),
 "plain": (
  "Is kratom bad for your waistline and cholesterol? In one community in southern Thailand where people use kratom leaves by tradition, it went the other "
  "way. Among 285 people who used kratom and 296 neighbours of the same ages who did not, metabolic syndrome (at least three of: a large waist, high blood "
  "fats, low 'good' HDL cholesterol, high blood pressure, high blood sugar) was found in about 12 in 100 people who used kratom against about 22 in 100 who "
  "did not. Even after allowing for sex, age, smoking, drinking and exercise, their odds were about half. They less often had a large waist or low HDL, "
  "and fewer were above the cut-off for blood fats, though average blood fats did not clearly differ, and their blood sugar and blood pressure were about "
  "the same. But this was a single snapshot: the people who used kratom were mostly men and smoked and drank more, diet was not measured, and more leaves "
  "a day did not mean less syndrome. So it shows a link, not that kratom protects anyone, and it covers fresh leaves in one place, not kratom products "
  "sold elsewhere. Other researchers have reported a fast heartbeat and high blood pressure as common side effects of kratom."),
 "population": "Adults aged 18 or older resident at least a year in Nam Phu sub-district, Surat Thani, southern Thailand: 285 who had used kratom in the past 12 months and were registered under the community charter (78.6% men) and 296 age-matched people who had not (29.7% men); mean age about 55.8 and 55.7",
 "exposure": "Traditional use of kratom (Mitragyna speciosa) leaves in the past 12 months",
 "comparator": "Neighbours of the same age group who had not used kratom in the past 12 months",
 "outcome": "Metabolic syndrome (joint interim statement criteria: at least three of waist, triglycerides, HDL, blood pressure, fasting glucose) and each criterion",
 "relation": "is-associated-with",
 "magnitude": "Metabolic syndrome 11.9% (95% CI 8.4-16.3) vs 21.6% (17.1-26.8); adjusted OR 0.56 (0.33-0.96), p = 0.035; Mantel-Haenszel OR by drinking 0.57 (0.36-0.90). Elevated waist 35.4% vs 61.8% (OR 0.4, 0.2-0.5); elevated triglycerides 20.0% vs 29.1% (OR 0.6, 0.4-0.9); reduced HDL 17.5% vs 33.1% (OR 0.4, 0.3-0.6); elevated fasting glucose 23.9% vs 29.7% (OR 0.7, 0.5-1.1, p = 0.111); elevated BP 16.5% vs 16.2% (OR 1.0). Means: waist 83.41 vs 86.11 cm; BMI 23.09 vs 25.24; HDL 56.68 vs 53.56 mg/dL; triglycerides 114.57 vs 125.48 mg/dL (p = 0.077); diastolic BP 72.38 vs 70.49 mmHg (p = 0.049). By quartile of leaves a day: 5.0%, 16.2%, 7.2%, 9.6% (p = 0.363).",
 "evidence": [
  a(*K, "Materials and methods > Study design and study setting, 1st paragraph; Subjects, 1st paragraph", "where possession and traditional use of kratom is permitted",
    "Cross-sectional study in Nam Phu sub-district, Surat Thani, southern Thailand, a jurisdiction where possession and traditional use of kratom is permitted under the supervision of the Office of Narcotics Control Board, with the Nam Phu Charter (2017) guiding personal use. The kratom group had used it in the past 12 months and were registered under the charter; the comparison group had not used it in the past 12 months; both at least 18 and resident at least one year; pregnant women and people with a history of illicit drug abuse excluded; groups matched by age group.",
    "supports", KS),
  a(*K, "Results, 1st paragraph; Table 1", "Kratom users drank and smoked more than non-users, and exercised less",
    "285 users and 296 non-users (11 users excluded for missing the blood collection). Men 78.6% vs 29.7%; mean age 55.77 vs 55.73; waist 83.41 vs 86.11 cm (p = 0.001); BMI 23.09 vs 25.24; diastolic BP 72.38 vs 70.49 (p = 0.049); systolic BP 116.95 vs 116.42 (p = 0.670); HDL 56.68 vs 53.56 (p = 0.013); triglycerides 114.57 vs 125.48 (p = 0.077); fasting glucose 95.49 vs 96.60; current smokers 54.0% vs 13.2%; current drinkers 26.0% vs 7.8%; active exercise 28.1% vs 38.5%.",
    "supports", KS),
  a(*K, "Materials and methods > Measurement > Metabolic syndrome diagnosis, 1st paragraph", "at least three of the following five criteria must be met",
    "Metabolic syndrome by the joint interim statement: at least three of waist over 90 cm (men) or 80 cm (women); triglycerides 150 mg/dL or on medication; HDL below 40 (men) or 50 mg/dL (women) or on medication; blood pressure 130 systolic and/or 85 diastolic or on medication; fasting glucose 100 mg/dL or on medication.",
    "supports", KS),
  a(*K, "Abstract, Results; Table 2, row 'Total'", "MetS prevalence in kratom users and non-users was 11.9%",
    "Metabolic syndrome in 11.9% of kratom users (95% CI 8.4-16.3%) and 21.6% of non-users (95% CI 17.1-26.8%); 16.9% overall in 581.",
    "supports", KS),
  a(*K, "Results, 4th and 6th paragraphs; Table 4", "After adjustment for sex, age group, smoking status, alcohol drinking, and exercise",
    "Adjusted for sex, age group, smoking status, alcohol drinking and exercise, the odds ratio for kratom use was 0.56 (95% CI 0.33-0.96; p = 0.035); alcohol drinking was linked to a decreased risk and physical inactivity to a greater likelihood of metabolic syndrome. Stratified by drinking, metabolic syndrome was less prevalent in users among drinkers (4.1% vs 13.0%) and non-drinkers (14.7% vs 22.3%); Mantel-Haenszel OR 0.57 (0.36-0.90).",
    "supports", KS),
  a(*K, "Results, 3rd paragraph; Table 3", "elevated FG and elevated BP did not differ among kratom users and non-users",
    "Elevated waist 35.4% vs 61.8% (OR 0.4, 0.2-0.5); elevated triglycerides 20.0% vs 29.1% (OR 0.6, 0.4-0.9, p = 0.012); reduced HDL 17.5% vs 33.1% (OR 0.4, 0.3-0.6); elevated fasting glucose 23.9% vs 29.7% (OR 0.7, 0.5-1.1, p = 0.111); elevated BP 16.5% vs 16.2% (OR 1.0, 0.7-1.6, p = 0.929). Table 3 does not state that these odds ratios were adjusted.",
    "supports", KS),
  a(*K, "Results, 5th paragraph", "The association between kratom leaves consumed per day and MetS was explored",
    "Metabolic syndrome by quartile of kratom leaves consumed per day: 5.0% (Q1), 16.2% (Q2), 7.2% (Q3), 9.6% (Q4); the association was not statistically significant (p = 0.363).",
    "qualifies", KS),
  a(*K, "Abstract, Conclusions; Discussion > Conclusion, 1st paragraph", "The current study demonstrated a potential protective effect of kratom use against MetS",
    "The abstract concludes that the study demonstrated a potential protective effect of kratom use against metabolic syndrome, and the Discussion attributes the link to kratom's effects on waist, triglycerides and HDL; the mechanisms suggested (COX-2, opioid receptors, phenolic compounds) come from other studies and were not tested here.",
    "qualifies", KS),
  a(*K, "Discussion > Limitations, 1st paragraph", "observed in this study cannot be interpreted as causal",
    "The major limitation is the cross-sectional design, so the association cannot be interpreted as causal; there was a sex imbalance (users mostly men, non-users mostly women; Thai women are more likely to be obese) handled by regression; some potential confounders such as dietary behaviour were not adjusted for; prospective research is called for.",
    "qualifies", KS),
  a(*K, "Discussion > MetS prevalence in kratom users, 2nd paragraph; Discussion > Association between kratom use and MetS, 3rd paragraph", "tachycardia and hypertension are common adverse cardiovascular effects of kratom consumption",
    "The study found no difference in blood pressure between the groups, whereas another study it cites (Abdullah and Singh, 2021) found tachycardia and hypertension to be common adverse cardiovascular effects of kratom (second-hand). In Thailand kratom is primarily consumed by chewing fresh leaves, the traditional method permitted under the Nam Phu Charter.",
    "qualifies", KS),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": dom(1, "Groups differ greatly in sex, smoking, drinking and exercise; diet and physical work not measured; drinking itself linked with less metabolic syndrome here, a sign of residual confounding; leaves not tested (card sc_laup_2022)."),
   "inconsistency": dom(0, "One study."),
   "indirectness": dom(0, "Worded for traditional leaf use in one Thai community."),
   "imprecision": dom(0, "Adjusted interval 0.33 to 0.96 excludes no difference, but only just; counted with the risk of bias rather than twice."),
   "publication_bias": dom(0, "Cannot be assessed for one study."),
   "large_effect": {"levels": 0},
   "dose_response": {"levels": 0, "note": "No dose-response: more leaves a day did not go with less metabolic syndrome."},
   "plausible_confounding": {"levels": 0}
  },
  "certainty": "very-low",
  "reasoning": "One cross-sectional study starts low and is rated down one level for confounding (sex, smoking, drinking, exercise, unmeasured diet), giving very low. Rated as worded: a link, in one traditional-use community, between kratom use and less metabolic syndrome, with no dose-response; it does not show that kratom prevents metabolic syndrome."
 },
 "status": "single-study",
 "verification": VERIF,
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h35 (AI reader 1605, v65 writer): La-up et al. 2022 read in full from PMC."}]
}

import re
SUBS = [(r"\blast-year ecstasy users\b", "people who used ecstasy in the last year"), (r"\blast-year users\b", "people who used it in the last year"),
        (r"\bkratom users\b", "people who used kratom"), (r"\bnon-users\b", "people who did not use it"), (r"\bper user\b", "per person"),
        (r"\b(\d[\d,.]*(?: m)?) users\b", r"\1 people"), (r"\bUsers had used\b", "People who used kratom had used"),
        (r"\busers mostly men\b", "people who used kratom mostly men"), (r"\bin users among\b", "in people who used kratom among"),
        (r"\b285 people and 296 people who did not use it \(11 people\b", "285 people who used kratom and 296 who did not (11 people who used kratom")]
for c in (mdma, psi, kra):
    for e in c["evidence"]:
        for p, r in SUBS:
            e["extracted"] = re.sub(p, r, e["extracted"])
        assert not re.search(r"\busers?\b", e["extracted"], re.I), (c["id"], e["extracted"])

json.dump([mdma, psi, kra], open("data/claims/_incoming/v65_w1605.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
