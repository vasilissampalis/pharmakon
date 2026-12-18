#!/usr/bin/env python3
"""Writer 1455 (v65 h32): builds data/claims/_incoming/v65_w1455.json from the drafted fields below."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
D = "2026-12-18"
BY = "AI reader 1455 (v65 writer), from the PMC full text"
PMC = {"lagisetty_2019": "PMC6628590", "bauer_2015": "PMC4364984", "gabriel_2015": "PMC4633177",
       "kypri_2011": "PMC3041930", "rossow_2012": "PMC3380552"}

def A(ref, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
            "source_read": f"PMC full text {PMC[ref]}"}

def G(start, dom, cert, reasoning):
    base = {k: {"levels": 0} for k in ["risk_of_bias", "inconsistency", "indirectness", "imprecision",
                                         "publication_bias", "large_effect", "dose_response", "plausible_confounding"]}
    for k, v in dom.items():
        base[k] = {"levels": v[0], "note": v[1]}
    return {"starting_level": start, "domains": base, "certainty": cert, "reasoning": reasoning}

def V(change):
    return {"version": "0.1.0", "changelog": [{"version": "0.1.0", "date": D, "change": change}],
            "verification": {"status": "draft", "drafted_by": "AI reader 1455 (v65 writer)", "drafted_on": D}}

claims = []

# ---------- Myth 1: opioids and a new family doctor ----------
c = {
 "id": "cl_opi_new_doctor_turned_away",
 "substance": "prescription-opioids",
 "section": 10,
 "statement": "In a simulated-patient ('secret shopper') telephone study of primary care clinics in Michigan, US, called from 22 June to 30 October 2018 (Lagisetty et al., 2019), trained research assistants followed a fixed script, posing as the son or daughter of an older woman who needed a new primary care appointment and asking whether it was all right that their mother took opioids for pain (long-term opioid treatment for chronic back pain). Of 667 randomly chosen clinics screened, 219 took new patients with both Medicaid and private insurance and were eligible, so a refusal could not be due to the clinic not taking new patients or not taking her insurance; 194 completed the call (94 randomized to a caller with Medicaid, 100 to private insurance). Of the 194, 79 (40.7%) said their practitioners would not accept a new patient on long-term opioids for pain, 81 (41.8%) were willing to schedule a first appointment and 33 (17.0%) asked for more information first; of these 33, after hearing it, 1 accepted, 4 refused, 20 said the practitioner would decide about opioids after the first visit, 7 said they would refer her to a pain clinic and 1 asked for faxed records. Clinics with more than 3 practitioners were more likely than one-practitioner clinics to accept (odds ratio 2.99, 95% CI 1.48 to 6.04), and community health centres more likely than other clinics (odds ratio 3.10, 1.11 to 8.65); insurance (Medicaid against private, odds ratio 0.92, 0.52 to 1.64), offering treatment with medicines for opioid use disorder (1.10, 0.45 to 2.69) and being urban (0.65, 0.37 to 1.16) showed no clear difference. The share turning the patient away was higher than the 13% of practitioners who, in an earlier North Carolina Medical Board survey the authors cite, said they had stopped accepting such new patients (a second-hand figure). Limits: one US state; many screened clinics could not be included; the answers came from front-desk staff on the telephone and may not show what the doctors themselves would decide or do in the room, though they are what a patient meets first; the study did not ask whether the clinics would see her for other health problems; it is one study. The authors suggest, without measuring it, that being turned away could push people towards illegal opioids and leave other illnesses less well cared for; they cite earlier studies estimating that fewer than 10% of people on long-term opioid treatment develop an opioid use disorder (second-hand). Certainty: very low. Status: single study.",
 "plain": "Can someone on long-term opioid painkillers easily find a new family doctor? In Michigan in 2018, researchers phoned 194 family-doctor clinics that were taking new patients with the caller's insurance, posing as the son or daughter of an older woman who takes opioids for long-term back pain. About 4 in 10 clinics said their doctors would not take her on, and only about 4 in 10 offered her a first appointment; the rest wanted more details first. Bigger clinics and community health centres were more willing; the kind of insurance made no clear difference. The answers came from front-desk staff on the phone, so they may not match what a doctor would decide face to face, and this was one state and one study. The authors worry, without having measured it, that people turned away could end up buying opioids on the street or going without care for other illnesses.",
 "population": "Primary care clinics serving adults in Michigan, US, that took new patients with both Medicaid and private insurance (194 clinics completing a scripted call, of 667 randomly selected and 219 eligible), June to October 2018",
 "exposure": "A request for a new primary care appointment for a simulated older woman taking long-term opioids for chronic pain (caller randomized to Medicaid or private insurance)",
 "comparator": "None for the main figure (descriptive); acceptance compared by clinic size, community health centre status, insurance, urban setting and offering treatment for opioid use disorder",
 "outcome": "Whether the clinic said its practitioners would accept the patient (would not accept, willing to schedule, or more information requested), as stated by clinic staff on the telephone",
 "relation": "describes",
 "magnitude": "Of 194 clinics: would not accept 79 (40.7%); willing to schedule a first appointment 81 (41.8%); asked for more information 33 (17.0%), of which afterwards 1 accepted, 4 refused, 20 left the opioid decision to after the first visit, 7 would refer to a pain clinic, 1 asked for records. Odds ratios for acceptance: more than 3 against 1 practitioner 2.99 (95% CI 1.48 to 6.04); community health centre 3.10 (1.11 to 8.65); Medicaid against private insurance 0.92 (0.52 to 1.64); offers treatment for opioid use disorder 1.10 (0.45 to 2.69); urban 0.65 (0.37 to 1.16). Second-hand, cited by the authors: 13% of practitioners in a North Carolina Medical Board survey had stopped accepting new patients with chronic pain on opioids; fewer than 10% of people on long-term opioid treatment develop opioid use disorder.",
 "evidence": [
  A("lagisetty_2019", "Methods, 3rd and 4th paragraphs",
    "pose as the child of an adult woman who needed a new primary care appointment",
    "Four trained research assistants followed a standardized script, posing as the child of an adult woman who needed a new primary care appointment; they gave the patient's insurance and asked whether it was okay that the mother takes opioids for pain; the scenario was meant to simulate an older adult needing long-term opioid treatment for chronic pain; if asked, they described daily tablets for back pain after a remote car accident (amount not given here)."),
  A("lagisetty_2019", "Methods, 2nd paragraph",
    "This method ensured that none of the denials that we received were because",
    "Only clinics accepting new patients with both Medicaid and private insurance were eligible and received the second, simulated-patient call, randomized to Medicaid or Blue Cross Blue Shield, so no denial was due to the clinic not accepting new patients or the patient's insurance."),
  A("lagisetty_2019", "Results, 1st paragraph",
    "Of the 667 clinics screened, 219 (32.8%) were eligible for study inclusion",
    "667 clinics screened, 219 (32.8%) eligible, 194 (88.6%) completed the scripted call; 94 (48.4%) Medicaid and 100 (51.5%) Blue Cross Blue Shield. 79 (40.7%) stated their practitioners were not willing to provide care for new patients taking opioids; 81 (41.8%) were willing to schedule an initial appointment; 33 (17.0%) requested more information, after which 1 accepted, 4 did not accept, 20 said the practitioner would decide about opioid prescribing after the first visit, 7 would refer to a pain clinic and 1 requested faxed medical records."),
  A("lagisetty_2019", "Abstract, Key Points, Findings",
    "stated that their practitioners would not accept new patients receiving opioid therapy for pain",
    "In this survey study of Michigan primary care clinics, 79 clinics contacted (40.7%) stated that their practitioners would not accept new patients receiving opioid therapy for pain; there was no difference based on insurance type."),
  A("lagisetty_2019", "Results, 2nd paragraph; Table",
    "clinics that were community health centers were more likely to accept new patients",
    "Clinics with more than 3 practitioners were more likely than single-practitioner clinics to accept new patients taking opioids (OR 2.99, 95% CI 1.48-6.04); community health centers more likely (OR 3.10, 1.11-8.65); no difference by insurance status (OR 0.92, 0.52-1.64), offering OUD treatment (OR 1.10, 0.45-2.69) or urban location (OR 0.65, 0.37-1.16)."),
  A("lagisetty_2019", "Discussion, 2nd paragraph",
    "Our findings showed a higher prevalence of practices not willing to accept new patients",
    "The share of practices not willing to accept new patients was higher than in the North Carolina Medical Board Survey (13%), cited by the authors; the findings may reflect frontline staff bias and may not indicate prescriber decision-making or clinic-level policies."),
  A("lagisetty_2019", "Discussion > Limitations, 1st paragraph",
    "Study limitations include a single-state sample, which may reduce generalizability",
    "Limits named by the authors: single state; many clinics excluded because the screening call could not be completed; they did not probe whether practitioners would provide primary care apart from prescribing opioids; frontline staff may not reflect prescriber practices, though the first-line interaction reflects what patients experience.", role="qualifies"),
  A("lagisetty_2019", "Discussion, 5th paragraph",
    "it may lead to unintended adverse health outcomes, including increased transition to illicit opioid use",
    "Prior studies cited by the authors estimate that less than 10% of patients undergoing long-term opioid therapy develop opioid use disorders; the authors suggest that reluctance to schedule such patients may lead to unintended adverse outcomes, including increased transition to illicit opioid use and reduced access to treatment for other medical and psychiatric conditions (not measured in this study).", role="qualifies"),
 ],
 "grade": G("low", {"indirectness": (1, "Front-desk staff answered a telephone script; what doctors would decide in person, and what happened to real patients, were not measured; one US state in 2018.")},
   "very-low",
   "A descriptive audit of clinics (not a trial) starts low; rated down one level because the answers are staff statements on the telephone in one state, not doctors' decisions or patients' outcomes, giving very low. The finding that many clinics refused is direct for what a caller meets; the harms the authors fear are their reading, not measured."),
 "status": "single-study",
}
c.update(V("New answer, round v65 h32 (AI reader 1455, v65 writer): clinics turning away a new patient on long-term opioids, from Lagisetty et al. (2019), read in PMC."))
claims.append(c)

# ---------- Myth 2: cannabis grows and wildlife ----------
c = {
 "id": "cl_can_grows_wildlife",
 "substance": "cannabis",
 "section": 10,
 "statement": "Two California studies find real harm to wildlife from how cannabis was grown there, through water taken from streams and rat poisons, not from the plant being used. (1) Bauer et al. (2015), a remote-sensing and modelling study of four forested watersheds in north-western California, where cultivation is widespread and largely unregulated (sites on private land appear legal under the state's 1996 medical-cannabis law, while 'trespass grows' on public land are illegal), counted outdoor plants and measured greenhouses on aerial images, with assumptions checked on site visits with law enforcement: about 23,000 to 32,000 plants per watershed. Assuming each plant uses a fixed amount of water a day through the dry growing season (taken from a county ordinance draft, in the middle of a published range whose top is about fifteen times its bottom, editors' calculation) and that all of it is drawn from streams, the estimated demand equalled 2% to 23% of the stream's lowest seven-day flow of the year in the least affected watershed, depending on the year, 34% to 165% and 36% to 173% in two others, and more than all of it in dry years in the fourth, where the stream stopped flowing measurably in 9 of 38 years; had today's demand existed through the gauge records, it would have taken over half the low flow in most years in two watersheds. These are estimates, not measured withdrawals: the authors judge the plant counts minimum values (small and indoor grows are missed), but the water per plant is uncertain and the model assumes even, all-surface-water use. They conclude that lower flows are likely to have lethal or sub-lethal effects on salmon and steelhead trout listed as threatened and to push sensitive amphibians further down; they report having seen fish stranded and killed just downstream of diversions at a number of grow sites (their observation, not counted). Registered water diversions numbered fewer than half of the land parcels with grows, as low as 6% in some watersheds. A correction to the paper fixes its flow equations and, the journal notes, does not change the results. (2) Gabriel et al. (2015) examined 167 fishers (a rare forest carnivore proposed for protection as threatened) found dead in two California populations in 2007-2014, by necropsy, toxicology and genetic tests. Of 129 radio-collared fishers with a known cause of death, predators killed 70% and natural disease 16%, while 10% (13) died of poisoning, 2% (3) of vehicle strikes and 2% (2) of other human causes. All 13 poisoned fishers had illegal 'trespass' cannabis grows and their poisons within their home ranges; anticoagulant rat poisons caused 11 deaths, another rodent poison was the assumed contributing cause in one and one was suspected poisoning. The yearly rate of poisoning cases rose from an average of 5.6% in 2007-2011 (the period of the team's earlier study) to 18.7% in 2012-2014, and exposure to these poisons from 79% to 85% of fishers tested; each additional kind of anticoagulant poison a fisher carried went with higher odds of dying of poisoning rather than disease (odds ratio 2.75). That the poisons came from the grows rests on their presence in the home ranges, not on tracing; the authors add that most grow sites are never cleaned up, so the poisons stay. Both studies are about one state's outdoor grows of a few years, many illegal or unregulated, and about animals; neither measured regulated farms or indoor growing. Certainty: very low. Status: single study (each finding rests on one study).",
 "plain": "Is growing weed natural and harmless to wildlife? Not the way it was grown in the hills of northern California. One study counted cannabis plants from the air in four river valleys and estimated that watering them could take up to about a quarter of a stream's lowest summer flow in the least affected valley, and more water than the streams carry in dry years in the others; the authors expect this to kill or harm threatened salmon and trout and frogs, and say they have seen fish stranded and dead below grow sites. A second study looked at 167 dead fishers, a rare forest carnivore: 1 in 10 of those whose cause of death was known died of poisoning, mostly from rat poison, and every one had illegal grow sites with poisons in its home range. The water figures are estimates, not measurements, and the link between the poisons and the grows comes from where the animals lived. Both studies are about grows in one US state more than a decade ago, many of them illegal or unregulated, and about animals, not people.",
 "population": "Four forested watersheds in Humboldt and Mendocino Counties, north-western California (aerial images 2011-2012); and 167 fishers (Pekania pennanti), a forest carnivore, found dead in two California populations, 2007-2014 (129 radio-collared with a known cause of death)",
 "exposure": "Outdoor and greenhouse cannabis cultivation, largely unregulated (water drawn from streams; estimated); illegal 'trespass' grows with rodent poisons within fishers' home ranges",
 "comparator": "Streams' own lowest seven-day flows of the year (gauge records); other causes of death among the same fishers",
 "outcome": "Estimated irrigation demand as a share of the stream's annual lowest seven-day flow; causes of death of fishers by necropsy and toxicology",
 "relation": "describes",
 "magnitude": "Bauer et al. (2015), estimates: about 23,000 to 32,000 plants per watershed; demand as a share of the annual seven-day low flow: Upper Redwood Creek 2% to 23%; Redwood Creek South 34% to 165%; Salmon Creek 36% to 173%; Outlet Creek 17% in the wettest year and more than 100% when flow was unmeasurably low (9 of 38 years); over 50% of low flow in most years of record in Redwood Creek South and Salmon Creek had current demand existed. Registered diversions: fewer than half of grow parcels, as low as 6% in some watersheds. Gabriel et al. (2015): 129 collared fishers with known cause, predation 70% (90), disease 16% (21), poisoning 10% (13), vehicle 2% (3), other human 2% (2); all 13 poisoned with trespass grows in home range; anticoagulant rodenticides 11; poisoning incidence per year 5.6% (SE 3.1%) in 2007-2011 and 18.7% (SE 2.9%) in 2012-2014; exposure 79% (46 of 58) then 85% (86 of 101); each additional anticoagulant type, odds ratio 2.75 (95% CI 1.25 to 6.07) for poisoning against disease and 2.56 (1.25 to 5.25) against predation.",
 "evidence": [
  A("bauer_2015", "Abstract",
    "with an estimated flow reduction of up to 23% of the annual seven-day low flow",
    "From high-resolution aerial imagery of four north-western California watersheds, validated by low-altitude flights and search warrants with law enforcement, the authors estimated plant numbers and water demand: an estimated flow reduction of up to 23% of the annual seven-day low flow in the least impacted watershed; in the others demand exceeds streamflow during the low-flow period."),
  A("bauer_2015", "Abstract",
    "steelhead trout and to cause further decline of sensitive amphibian species",
    "In the most impacted watersheds, diminished streamflow is likely to have lethal or sub-lethal effects on state- and federally-listed salmon and steelhead trout and to cause further decline of sensitive amphibian species (the authors' conclusion)."),
  A("bauer_2015", "Introduction, 3rd paragraph",
    "MCSs on private lands appear to be legal under state law, pursuant to Proposition 215",
    "'Trespass grows' are illicit cultivation on public land; in contrast with many sites on public lands, cultivation sites on private lands appear to be legal under state law (Proposition 215); the extent of cultivation on private lands is poorly understood."),
  A("bauer_2015", "Methods > Plant Abundance and Water Use Estimates, 2nd paragraph",
    "Water use data for marijuana cultivation are virtually nonexistent in the published literature",
    "Water demand was based on a 2010 Humboldt County ordinance draft, 22.7 liters per plant per day over a 150-day season; published and unpublished sources range from 3.8 to 56.8 liters per plant per day; plants in areas served by municipal water were excluded.", role="qualifies"),
  A("bauer_2015", "Results, 1st paragraph; Table 3",
    "Estimated plant totals ranged from approximately 23,000 plants to approximately 32,000 plants per watershed",
    "Cultivation sites were widespread and clustered in all four watersheds; estimated plant totals ranged from approximately 23,000 to approximately 32,000 per watershed (Table 3: 23,046 Upper Redwood Creek; 30,137 Salmon Creek; 27,252 Redwood Creek South; 31,895 Outlet Creek)."),
  A("bauer_2015", "Results, 3rd paragraph; Table 4",
    "estimated water demand for marijuana cultivation is 34–165% of the annual seven-day low flow",
    "Demand as a share of the annual seven-day low flow: Upper Redwood Creek 2-23% depending on the water year; Redwood Creek South 34-165%; Salmon Creek 36-173%; Outlet Creek 17% of the maximum low flow, and greater than 100% of the minimum, which was undetectable at the gage in nine of 38 years."),
  A("bauer_2015", "Results, 4th paragraph",
    "this demand would have accounted for over 50% of streamflow during the annual seven-day",
    "Had the same demand been present over the gauge records, it would have accounted for over 50% of streamflow during the annual seven-day low flow period in the majority of years in Redwood Creek South and Salmon Creek; in three of four watersheds demand exceeds streamflow during low-flow periods."),
  A("bauer_2015", "Discussion > Aerial Imagery Limitations and Water Demand Assumptions, 1st paragraph",
    "it is likely our results underestimate the total number of plants currently grown",
    "Plant counts from aerial imagery are likely minimum values: canopy and shadows hide small plots, some growers plant to avoid detection, large indoor facilities cannot be seen, and all sites visited in 2013 were new or had expanded since the previous year.", role="qualifies"),
  A("bauer_2015", "Discussion > Aerial Imagery Limitations and Water Demand Assumptions, 5th paragraph",
    "Our calculations of water demand as a percentage of stream flow assume that all",
    "The calculations assume that all potential water users divert surface water or connected subsurface flow; field inspections support this, but there are few hard data; the next paragraph adds the assumption of an even pumping rate through the day and season.", role="qualifies"),
  A("bauer_2015", "Discussion > Aerial Imagery Limitations and Water Demand Assumptions, 4th paragraph",
    "The total number of registered, active diversions on file with the SWRCB accounted less",
    "Registered, active water diversions on file with the State Water Resources Control Board accounted for less than half the number of parcels with visible cultivation sites, as low as 6% in some watersheds; whether the registered diversions belong to those parcels is unknown."),
  A("bauer_2015", "Discussion > Impacts to Fish, 5th paragraph",
    "which has been observed by the authors at a number of MCSs just downstream",
    "Reduced flows can have lethal and sub-lethal effects on salmonids; complete dewatering of stream reaches would strand and kill salmonids, which the authors have observed at a number of cultivation sites just downstream of their water diversions (an observation, not a count)."),
  A("gabriel_2015", "Abstract",
    "was proposed for threatened status protection in late 2014 under the United States",
    "The fisher, a North American mid-sized carnivore whose range in the western Pacific US has retracted considerably, was proposed for threatened status under the US Endangered Species Act in late 2014 in its West Coast Distinct Population Segment."),
  A("gabriel_2015", "Abstract",
    "We investigated mortality in 167 fishers from two genetically and geographically distinct sub-populations",
    "Mortality was investigated in 167 fishers from two distinct California sub-populations by gross necropsy, histology, toxicology and molecular methods."),
  A("gabriel_2015", "Results > Necropsy-determined causes of mortality, 1st paragraph",
    "Of the 129 collared fishers for which cause of death was determined, predation",
    "Of the 129 collared fishers with a determined cause of death, predation 70% (n = 90), natural disease 16% (n = 21), poisoning 10% (n = 13), vehicular strike 2% (n = 3) and human-caused 2% (n = 2); opportunistically collected road-killed fishers, kits and undetermined causes were excluded."),
  A("gabriel_2015", "Results > Poisoning, 1st and 2nd paragraphs",
    "Thirteen fishers in the two populations died of toxicosis, all of which had trespass marijuana",
    "Thirteen fishers died of toxicosis, all with trespass marijuana cultivation and associated toxicants within their home ranges; anticoagulant rodenticides caused 11 deaths; cholecalciferol, another rodenticide found at cultivation sites, was assumed the contributing cause in one male; one more male near an illegal cultivation site was classified as suspected toxicosis."),
  A("gabriel_2015", "Discussion, 5th paragraph",
    "However, in the final three years (2012–2014) of our study, we detected an increase",
    "Average incidence of toxicosis cases per year was 5.6% (SE = 3.1%) in 2007-2011 and 18.7% (SE = 2.9%) in 2012-2014; exposure rose from 79% (46 of 58) to 85% (86 of 101); the authors say this could mean more cultivation sites or area, or more toxicants being dispersed in fisher home ranges."),
  A("gabriel_2015", "Results > Multinomial logistic regression, 2nd paragraph",
    "For every additional AR type to which a fisher was exposed, its likelihood",
    "For every additional anticoagulant rodenticide type a fisher was exposed to, the odds of dying of poisoning versus disease rose almost 3-fold (OR 2.75, 95% CI 1.25-6.07) and of poisoning versus predation about 2.5-fold (OR 2.56, 1.25-5.25)."),
  A("gabriel_2015", "Discussion, 14th paragraph",
    "Most sites are not remediated, thus toxicants associated with these sites are a continuing threat",
    "The authors recommend complete removal of toxicants left at current and historical trespass grow sites; most sites are not remediated, so their toxicants remain a continuing threat (the authors' statement).", role="qualifies"),
 ],
 "grade": G("low", {"indirectness": (1, "Bauer's figures are model estimates of water demand from plant counts and an assumed use per plant, not measured withdrawals or measured harm to fish; Gabriel ties poisons to grows by their presence in the home ranges, not by tracing; one region's grows of the early 2010s, many illegal or unregulated.")},
   "very-low",
   "Observational and modelling studies start low; rated down one level for indirectness (estimates rather than measured diversions, and a link to the grows by place), giving very low. The two studies are independent and point the same way, harm to wildlife from unregulated grows, but measure different things, so each finding rests on one study. Animal findings, said as such."),
 "status": "single-study",
}
c.update(V("New answer, round v65 h32 (AI reader 1455, v65 writer): cannabis grows, stream water and wildlife poisoning in California, from Bauer et al. (2015, with its correction) and Gabriel et al. (2015), read in PMC."))
claims.append(c)

# ---------- Myth 3: bar closing hours ----------
c = {
 "id": "cl_alc_closing_hours_violence",
 "substance": "alcohol",
 "section": 10,
 "statement": "Two studies of real changes in bar hours find that later closing goes with more night-time violence and earlier closing with less, not the calmer streets the 'spread the drinkers out' argument expects; both are observational, from police records. (1) In 18 Norwegian cities that changed their latest permitted hour of on-premise alcohol sales by 2 hours or less between 2000 and 2010, within 1 a.m. to 3 a.m. (10 cities closed earlier, 3 later and 5 first later then earlier; Rossow & Norström, 2012), each extra hour of opening went with 4.8 more police-recorded assaults per 100,000 people per quarter in the city centre at weekend nights (95% CI 2.60 to 6.99), about 16% more (9% to 24%) against the average rate, allowing for each city's own level and for assaults outside the centre at the same hours, which hours should not touch; two other methods gave 22% and 13%. Extensions and restrictions moved violence by a similar amount in opposite directions (about 19% to 21% per hour in one method, 22% to 24% in another, not statistically different), though the estimate for restrictions was less precise. Local informants reported no other licensing changes that would explain it; the hours contained some estimated values, only police data were available, and drinkers' intoxication was not measured. (Its Methods counts 10 cities as having extended and 3 as having restricted hours, the reverse of its Results and Table 2.) (2) In Newcastle, New South Wales, Australia (Kypri et al., 2011), 14 city-centre pubs were made to close at 3 a.m. instead of 5 a.m. from March 2008, relaxed to 3.30 a.m. that July, with a lockout of new patrons and other rules (no shots after 10 p.m., an officer for responsible service, stopping sales 30 minutes before closing). Police-recorded night-time assaults (10 p.m. to 6 a.m.) fell from 99.0 to 67.7 a quarter in the city centre (rate ratio 0.66, 0.55 to 0.80) while staying about level in Hamilton, a nearby nightlife area left unchanged (23.4 to 25.5); the relative fall was 37% (rate ratio 0.63, 0.49 to 0.81 in the table; the abstract prints 0.47 to 0.81), about 33 assaults fewer a quarter. The fall was largest from 3 a.m. to 6 a.m. (67%) but also seen from 10 p.m. to 2.59 a.m. (26%); assaults in the early evening did not rise significantly, and the share of the night's assaults after 3 a.m. dropped from 27% to 12% in the city centre while Hamilton's stayed at 21% and 20%, with no sign of violence moving to Hamilton (other parts of the city could not be checked). Limits: one city against one control area whose drinkers were about 5 years older; the fall showed only after two quarters; the closing time came with a lockout and other rules, so its own share cannot be separated; Hamilton's pubs reportedly took up some of the rules voluntarily. Certainty: low. Status: replicated.",
 "plain": "Does letting bars stay open later spread drinkers out and calm the streets? These studies found the opposite. In 18 Norwegian cities that moved their bar closing time by up to two hours between 2000 and 2010, each extra hour of opening went with about 16 in 100 more assaults recorded by police in the city centre at weekend nights, and each hour cut went with about as many fewer. In Newcastle, Australia, when city-centre pubs had to close one and a half to two hours earlier, together with other rules such as no new customers after a set time, night-time assaults fell by about a third compared with a nearby nightlife area that kept its hours, and violence did not simply move there. Both studies use police records and compare places over time, so other changes could play a part; in Newcastle the earlier closing came with other rules, so its own share cannot be pulled apart.",
 "population": "Weekend night-time city-centre assaults recorded by police in 18 Norwegian cities, 2000-2010 (774 city-quarters); night-time assaults recorded by police in Newcastle, New South Wales, city centre and the comparison area Hamilton, 2001-2009",
 "exposure": "Later closing hours for bars and pubs (changes of up to 2 hours; in Newcastle, closing moved from 5 a.m. to 3 or 3.30 a.m. together with a lockout and service rules)",
 "comparator": "Each city's own earlier period, with assaults outside the city centre as control (Norway); a nearby nightlife area without the change (Newcastle)",
 "outcome": "Police-recorded assaults at night",
 "relation": "is-associated-with",
 "magnitude": "Rossow & Norström (2012), fixed-effects model: +4.8 assaults per 100,000 inhabitants per quarter per extra hour (95% CI 2.60 to 6.99), 16% of the mean rate of 29.2 (9% to 24%); pooled ARIMA 22%, change model 13%; extended hours 6.22 (3.42 to 9.02) and restricted hours 5.53 (0.51 to 10.55) per hour, 19% to 21% (fixed effects) and 22% to 24% (ARIMA), not significantly different. Kypri et al. (2011): city centre 99.0 to 67.7 assaults per quarter (IRR 0.66, 0.55 to 0.80); Hamilton 23.4 to 25.5 (1.02, 0.79 to 1.31); relative reduction 37% (IRR 0.63, 0.49 to 0.81 in Table 2; 0.47 to 0.81 in the abstract; bootstrapped 0.40 to 0.99), about 33 assaults prevented per quarter; 3 a.m. to 6 a.m. 67% (IRR 0.33, 0.19 to 0.56); 10 p.m. to 2.59 a.m. 26% (IRR 0.74, 0.56 to 0.89); share of assaults after 3 a.m. 27% to 12% (city centre), 21% to 20% (Hamilton).",
 "evidence": [
  A("rossow_2012", "Methods, 4th paragraph",
    "This left us with 18 cities for the analyses, and with the data spanning",
    "Of the 31 largest Norwegian cities, 13 were excluded (no information, unreliable data, changes outside the centre, or no change), leaving 18 cities, Q1 2000 to Q3 2010, 774 observations."),
  A("rossow_2012", "Methods, 3rd paragraph",
    "the number of assaults reported to the police that occurred in the city centre",
    "Outcome: assaults reported to the police in the city centre at night (10 p.m. to 5 a.m.) at weekends; assaults outside the city centre in the same window were included as a control variable, as a proxy for potential confounders; rates per 100 000 inhabitants."),
  A("rossow_2012", "Results, 1st paragraph; Table 2",
    "In 10 of these cities the closing hours were restricted at one time-point",
    "Closing hours were restricted in 10 cities, extended in three and first extended then restricted in five (Table 2: all changes 0.5 to 2 hours, between 1.00 and 3.00); the premises affected were mainly pubs, bars and nightclubs; there were no indications of other changes in on-premise licences likely to affect the outcome; restrictions were generally to curb violence and nuisance, often on police initiative."),
  A("rossow_2012", "Results, 2nd paragraph; Table 3",
    "each 1 hour of extension of closing hours was associated with a statistically significant increase",
    "Fixed-effects model: each 1-hour extension of closing hours was associated with an increase of 4.8 assaults per 100 000 inhabitants per quarter (95% CI 2.60-6.99); with a mean rate of 29.2, a relative increase of 16% per extra hour (95% CI 9-24%); sensitivity analyses 22% (pooled ARIMA) and 13% (change model), both statistically significant."),
  A("rossow_2012", "Results, 3rd paragraph; Table 4",
    "the estimated effects of both extended and restricted closing hours were statistically significant",
    "Extended and restricted closing hours both had statistically significant effects of the same magnitude: 19-21% per hour in the fixed-effects models and 22-24% in the ARIMA models, not significantly different (t = 0.25 and 0.14); Table 4, fixed effects: extended 6.22 (3.42, 9.02), restricted 5.53 (0.51, 10.55)."),
  A("rossow_2012", "Discussion > Strengths and limitations, 2nd paragraph",
    "the input series (closing hours) comprised some interpolations and thus imprecise measures",
    "Closing hours included some interpolations, likely to deflate the estimates; no emergency-room data to check the police data; no information on intoxication of bar patrons or whether assaults occurred inside licensed premises.", role="qualifies"),
  A("kypri_2011", "Introduction, 5th and 6th paragraphs",
    "restricted opening hours of 14 pubs in the CBD from 5 a.m. to 3 a.m.",
    "In 2008 the Liquor Administration Board restricted the opening hours of 14 pubs in the Newcastle CBD from 5 a.m. to 3 a.m., with a 1 a.m. lockout, from 21 March 2008; after a legal challenge, from 29 July 2008 it was relaxed to 3.30 a.m. closing with a 1.30 a.m. lockout."),
  A("kypri_2011", "Methods > The intervention, 1st paragraph",
    "had to have a dedicated responsible service of alcohol officer from 11 p.m.",
    "Besides the closing hours, licensees had to adopt a plan of management, were audited, had a dedicated responsible service of alcohol officer from 11 p.m., could not serve shots after 10 p.m., stopped selling 30 minutes before closing and could not permit stockpiling; Hamilton pubs reportedly began adopting most elements voluntarily from November 2008, with doubts about compliance.", role="qualifies"),
  A("kypri_2011", "Results > Test of primary hypothesis, 1st paragraph; Table 2",
    "there was a 34% reduction in assault incidence in the intervention area",
    "A 34% reduction in the CBD (99.0 to 67.7 assaults per quarter; Table 2 IRR 0.66, 0.55-0.80) and a non-significant 2% increase in Hamilton (23.4 to 25.5; IRR 1.02, 0.79-1.31); relative reduction 37% (IRR 0.63; Table 2 CI 0.49, 0.81), about 33 assaults prevented per quarter; bootstrapped GEE estimate identical (0.63) with 95% CI 0.40-0.99."),
  A("kypri_2011", "Results > Test of primary hypothesis, 2nd paragraph",
    "effect estimates were markedly larger for assaults occurring between 3 a.m. and 6 a.m.",
    "Relative reduction 67% for assaults between 3 a.m. and 6 a.m. (IRR 0.33, 0.19-0.56) and 26% between 10 p.m. and 2.59 a.m. (IRR 0.74, 0.56-0.89); from 6 p.m. to 9.59 p.m. a non-significant increase in the CBD (15 to 17.5 per quarter) and no change in Hamilton."),
  A("kypri_2011", "Results > Test of secondary hypothesis, 1st paragraph",
    "In the CBD before the intervention 27% of assaults occurred after 3 a.m.",
    "In the CBD 27% of assaults occurred after 3 a.m. before the intervention and 12% after (P < 0.0001); in Hamilton 21% and 20% (P = 0.65), suggesting fewer assaults overall without displacement to Hamilton."),
  A("kypri_2011", "Discussion, 1st paragraph",
    "Displacement to other areas of Newcastle cannot be ruled out",
    "No geographic displacement to Hamilton appeared; displacement to other areas of Newcastle cannot be ruled out, though there are no other entertainment precincts with clusters of late trading pubs.", role="qualifies"),
  A("kypri_2011", "Discussion, 13th paragraph",
    "There are several reasons to be cautious about these results",
    "Reasons for caution: the two areas may not be comparable (perpetrators in Hamilton about 5 years older); the effect was only seen after a two-quarter lag; an effect, smaller, was also present at earlier times.", role="qualifies"),
  A("kypri_2011", "Discussion, 12th paragraph",
    "it is possible that aspects of the intervention other than the restriction in closing times",
    "Assaults after 3 a.m. fell by two-thirds; the 26% fall between 10 p.m. and 2.59 a.m. suggests fewer people visiting the CBD may explain part of it; aspects of the intervention other than the closing time may have affected patron behaviour.", role="qualifies"),
 ],
 "grade": G("low", {},
   "low",
   "Observational studies of policy changes start low. Not rated down: both use controls (areas or hours that should not be affected), Rossow pools 18 cities with three methods that agree, and the two independent studies point the same way; not rated up, since neither design rules out other changes at the same time, and in Newcastle the closing time came bundled with a lockout and service rules. Low."),
 "status": "replicated",
}
c.update(V("New answer, round v65 h32 (AI reader 1455, v65 writer): bar closing hours and night-time assaults, from Rossow & Norström (2012) and Kypri et al. (2011), read in PMC."))
claims.append(c)

out = ROOT / "data/claims/_incoming/v65_w1455.json"
out.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out, len(claims))
