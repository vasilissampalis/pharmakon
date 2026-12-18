#!/usr/bin/env python3
"""Writer 1451 (batch h32): builds the claims, patch, slim cards and plain lines for its three myths.
Run from the repository root: python3 -I data/verification/v65/h32/w1451_make.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1451 (v65 writer), from the PMC full text"
PAGE = "PMC HTML"


def A(ref, loc, locate, extracted, role="supports", src=None):
    return {"reference": ref, "study_card": "sc_" + ref, "page": PAGE, "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY,
            "located_on": D, "source_read": src or SRC[ref]}


SRC = {
    "dalaker_2024": "PubMed Central open-access full text, PMC11236145 (version of record; every section, Tables 1 to 3 and their notes read)",
    "tucker_2018": "PubMed Central open-access full text, PMC6324457 (every section and the Table read), with its erratum (JAMA Netw Open 2018;1(7):e185765, PMC6324358: spelling of two drug names, a figure key and an affiliation; no figure used here changes)",
    "hughes_2014": "PubMed Central open-access full text, PMC3995285 (every section, Table 1 and the box of actors' notes read)",
}

# ---------------------------------------------------------------- myth 1: patch cl_ghb_drink_spiking with Dalaker 2024
dal = [
    A("dalaker_2024", "Materials and methods > Design, 1st paragraph; Setting, 1st paragraph",
      "From 1 September 2018 to 31 May 2019, we collected blood and urine samples",
      "Prospective observational study: from 1 September 2018 to 31 May 2019, blood and urine samples were collected from patients who came to the Oslo Accident and Emergency Outpatient Clinic, the main primary care emergency outpatient clinic in Oslo, suspecting exposure to drink spiking."),
    A("dalaker_2024", "Materials and methods > Inclusion, 1st paragraph",
      "Victims of sexual assault were immediately transferred to the Sexual Assault Centre",
      "Patients 16 years or older raising concern about possible drink spiking within the last 48 hours were invited; victims of sexual assault were transferred to the Sexual Assault Centre and not included in the study.",
      role="qualifies"),
    A("dalaker_2024", "Materials and methods > Toxicological sampling and analyses, 1st and 2nd paragraphs",
      "GHB was tested for in all urine samples, using a specific gas chromatography mass spectrometry",
      "Blood was analysed for amphetamine, methamphetamine, MDMA, cocaine, THC, benzodiazepines including flunitrazepam and clonazepam, zolpidem, zopiclone and opioids including tramadol, and for ethanol; a method for GHB in blood was also used. Urine was screened by immunoassay for amphetamines, benzodiazepines, opiates, cocaine, THC, ethanol and ecstasy, and GHB was tested for in all urine samples by a specific gas chromatography mass spectrometry method."),
    A("dalaker_2024", "Results, 1st paragraph",
      "During 37 weeks, 100 patients (2.7 per week) were included",
      "Over 37 weeks, 100 patients were included: median age 24 years (range 16 to 63), 62 women and 38 men; 100 blood samples and 72 urine samples were collected. Unreported drugs were found in 15 patients."),
    A("dalaker_2024", "Results, 2nd paragraph; Table 1, row 'Time since suspected exposure (hours)'",
      "Median time from ingestion of a suspected spiked drink to biological sampling was 12 hours",
      "Median time from the suspected spiked drink to sampling was 5 hours overall (IQR 2 to 14, Table 1), 12 hours when unreported drugs were found and 4 hours when not (p = 0.02 in the text; 0.033 in Table 1's note). Blood samples were obtained from 48 patients within 4 hours and from 95 within 24 hours."),
    A("dalaker_2024", "Results, 4th paragraph; Table 2",
      "GHB was not detected in either blood or urine samples",
      "Unreported drugs in blood: clonazepam in 3, MDMA in 3, amphetamine in 2, THC in 2, tramadol in 1, cocaine in 1 and methamphetamine in 1. Unreported drugs in urine: cocaine in 5, amphetamine in 4, ecstasy in 3 and cannabis in 2. GHB was not detected in either blood or urine samples."),
    A("dalaker_2024", "Discussion > Possible drink spiking cases, 5th paragraph",
      "we did not consider cannabis only detected in urine an unreported drug",
      "Cannabis found only in urine was judged highly likely to come from use more than 48 hours before, not covert administration, and was not counted as an unreported drug.",
      role="qualifies"),
    A("dalaker_2024", "Results, 3rd paragraph; Table 1, row 'Serum ethanol concentration'",
      "Among the 91 patients reporting having ingested ethanol, it was detected in blood in 66",
      "Of the 91 patients who reported drinking alcohol, it was detected in blood in 66 and in urine only in another three; it was not detected in any of the nine who did not report drinking. Median blood ethanol was higher when no unreported drugs were found, 1.00‰ (IQR 0 to 1.52) against 0‰ (IQR 0 to 0.46), p<0.001; blood ethanol was generally lower the longer the time since the incident."),
    A("dalaker_2024", "Discussion > Ethanol, 1st paragraph",
      "these patients presented earlier, which also may explain the higher blood ethanol concentrations",
      "The authors write that the higher blood ethanol when no unreported drug was found might result from drink spiking with ethanol, but these patients also came in earlier, and people may underestimate the amount or effect of the alcohol they drank; whether the ethanol was taken voluntarily or given covertly remains hard to prove.",
      role="qualifies"),
    A("dalaker_2024", "Results, 5th paragraph",
      "transferred to hospital due to need for further treatment of poisoning. No patients died",
      "64 patients (64%) were discharged without observation or treatment, 30 were kept for observation for some hours, 10 were given symptomatic treatment, none an antidote, and 6 (6%) were transferred to hospital for further treatment of poisoning. No patients died."),
    A("dalaker_2024", "Discussion > Possible drink spiking cases, 1st paragraph",
      "our study probably underestimates the proportion actually subjected to drink spiking",
      "The authors write that cases may have gone undetected: they did not analyse for antihistamines, antidepressants, ketamine or novel psychoactive substances, and a drug the patient took voluntarily may also have been used to spike a drink; so the study probably underestimates the share actually spiked.",
      role="qualifies"),
    A("dalaker_2024", "Discussion > Possible drink spiking cases, 3rd paragraph",
      "GHB is eliminated from plasma with a half-life of 30–50 minutes",
      "The authors call the absence of GHB surprising since it is often suspected; citing another source, GHB has a plasma half-life of 30 to 50 minutes and is detectable in urine for 3 to 10 hours; more than half of the patients had samples taken within that window (blood from 48 within 4 hours, urine from 56 within 12 hours).",
      role="qualifies"),
    A("dalaker_2024", "Discussion > Strengths and limitations, 2nd and 4th paragraphs",
      "our population of relatively not severely sick patients may not be representative",
      "Limits named by the authors: some patients might not have wanted to say which drugs they used; severe cases taken by ambulance straight to hospital bypassed the clinic, most patients had a Glasgow Coma Scale score of 15, so the patients may not represent everyone with suspected drink spiking.",
      role="qualifies"),
]

OSLO = (" At the main emergency outpatient clinic in Oslo, Norway, from September 2018 to May 2019, 100 people aged 16 or over (62 women, "
        "median age 24) who were concerned that their drink had been spiked in the past 48 hours gave blood, and 72 also gave urine "
        "(Dalaker et al., 2024; PLOS ONE; a prospective observational study; funded by the Norwegian Research Fund for General Practice); "
        "people who had been sexually assaulted were sent to the Sexual Assault Centre and were not in the study. Blood was tested for alcohol "
        "and a panel of common drugs, flunitrazepam (Rohypnol) and clonazepam among them, and GHB was looked for in blood and, by a specific "
        "method, in every urine sample; samples were taken a median 5 hours after the suspected spiking (blood within 4 hours from 48 people). "
        "GHB was found in no one. A drug the person had not reported taking, which the authors count as possibly used for spiking, was found "
        "in 15 of the 100: in blood, clonazepam (a benzodiazepine) in 3, MDMA in 3, amphetamine in 2, THC in 2, and tramadol, cocaine and "
        "methamphetamine in 1 each; in urine, cocaine in 5, amphetamine in 4, ecstasy in 3 and cannabis in 2 (cannabis found only in urine "
        "was not counted, as it probably came from use days before). Of the 91 who said they had drunk alcohol, it was found in the blood of "
        "66 and in the urine only of 3 more; it was found in none of the 9 who said they had not drunk. Blood alcohol was higher in those "
        "with no unreported drug, but they had also come in sooner (a median 4 against 12 hours after the suspected spiking), and the "
        "authors cannot say whether this reflects alcohol added to drinks, earlier testing, or people underestimating what they drank. "
        "64 of the 100 went home without observation or treatment, 6 were sent to hospital for further treatment of poisoning, and nobody "
        "died. The authors write that their study probably underestimates spiking: they did not test for antihistamines, antidepressants, "
        "ketamine or newer drugs, and a drug a person took knowingly could also have been added to their drink; on the other hand, some "
        "people may not have wanted to say which drugs they had taken. GHB leaves the blood fast (a half-life of 30 to 50 minutes, found "
        "in urine for 3 to 10 hours, by figures the authors cite), but more than half were sampled within that time. Most were not "
        "severely ill, and severe cases taken straight to hospital by ambulance may have been missed.")

patch = [{
    "claim": "cl_ghb_drink_spiking",
    "expect": {"version": "0.5.2", "grade.certainty": "very-low"},
    "replace": [
        ["statement", "In two UK series and one Australian series of people who said they had been drugged",
         "In two UK series, one Australian series and one Norwegian series of people who said they had been drugged"],
        ["statement", "The authors conclude that in their study drink spiking did occur but was rare, and that if it occurs, alcohol is the likely agent.",
         "The authors conclude that in their study drink spiking did occur but was rare, and that if it occurs, alcohol is the likely agent." + OSLO],
        ["statement", "All three series are of people who went to a hospital or the police (in the UK in 2000–2005, and in Perth over 19 months whose dates the paper does not give)",
         "All four series are of people who went to a hospital or the police (in the UK in 2000–2005, in Perth over 19 months whose dates the paper does not give, and in Oslo in 2018–2019, where people who had been sexually assaulted were not included)"],
        ["population", "believing their drink had been spiked (19 months, published 2009);",
         "believing their drink had been spiked (19 months, published 2009); 100 people aged 16 or over who came to the main emergency outpatient clinic in Oslo, Norway, within 48 hours of a suspected drink spiking, September 2018 to May 2019 (people who had been sexually assaulted not included);"],
        ["outcome", "and (Perth) what happened at follow-up;",
         "and (Perth) what happened at follow-up; in Oslo, drugs the person had not reported taking, GHB, alcohol, and who was sent to hospital;"],
        ["magnitude", "No population rate of spiking can be given.",
         "Dalaker et al. (2024), Oslo, September 2018 to May 2019: 100 patients (62 women, median age 24), 100 blood and 72 urine samples; median 5 hours (IQR 2–14) from suspected exposure to sampling, 12 hours with an unreported drug against 4 without (p = 0.02 in the text, 0.033 in Table 1); unreported drugs in 15 of 100: in blood clonazepam 3, MDMA 3, amphetamine 2, THC 2, tramadol 1, cocaine 1, methamphetamine 1; in urine cocaine 5, amphetamine 4, ecstasy 3, cannabis 2; GHB 0; alcohol in blood in 66 of the 91 who reported drinking, urine only in 3 more, none of the 9 who did not; median blood ethanol 1.00‰ (IQR 0–1.52) without an unreported drug against 0‰ (0–0.46) with one, p<0.001; 64 discharged without observation or treatment, 6 transferred to hospital, no deaths. No population rate of spiking can be given."],
        ["plain", "In three studies of people who said they had been drugged, few cases could be pinned on a drug slipped into a drink.",
         "In four studies of people who said they had been drugged, a drug slipped into a drink could be shown in only a minority of cases."],
        ["plain", "Alcohol was common in all three.",
         "In a newer study in Oslo, Norway (2018 to 2019), GHB was found in none of 100 people tested, while 15 had a drug they had not said they took, such as clonazepam, MDMA or amphetamine, and 6 were sent to hospital for further treatment of poisoning. Alcohol was common in all four."],
        ["grade.domains.risk_of_bias.note", "Spiking was judged by whether the person said they took the drug, and panels did not cover every drug.",
         "Spiking was judged by whether the person said they took the drug, and panels did not cover every drug (in Oslo, no antihistamines, antidepressants, ketamine or newer drugs; 28 of 100 gave no urine)."],
        ["grade.domains.inconsistency.note", "The two UK series, the Australian series, and the series reported second-hand agree:",
         "The two UK series, the Australian series, the Norwegian series (no GHB in 100 people, 2018–2019) and the series reported second-hand agree:"],
        ["grade.domains.indirectness.note", "UK, 2000–2005, and Perth (published 2009), only people who went to a hospital or the police;",
         "UK, 2000–2005, Perth (published 2009) and Oslo (2018–2019; sexual assault not included, mostly people who were not severely ill), only people who went to a hospital or the police;"],
        ["grade.reasoning", "It agrees with the rest and does not change the rating.",
         "It agrees with the rest and does not change the rating. Round h32: a prospective Norwegian series (Dalaker et al., 2024; 100 people at an Oslo emergency clinic, 2018–2019, sampled a median 5 hours after the suspected spiking) found GHB in no one and a drug the person had not reported in 15; it is independent of the other series and agrees with them, so the certainty stays very low and the status replicated."],
    ],
    "evidence_add": dal,
    "bump": "minor",
    "change": "Added Dalaker et al. (2024), a prospective series of 100 people at an Oslo emergency clinic (2018–2019): GHB in no one, a drug not reported by the person in 15, alcohol in 69, 6 sent to hospital (v65 writer 1451, batch h32). Statement, population, outcome, magnitude, plain and grade notes follow; certainty and status unchanged.",
}]

# ---------------------------------------------------------------- myth 2: tucker_2018
tuc = [
    A("tucker_2018", "Introduction, 1st paragraph",
      "not subject to the premarket safety and effectiveness testing required by the FDA",
      "The authors write that, under the 1994 Dietary Supplement Health and Education Act, dietary supplements were classified as a category of food and are not subject to the premarket safety and effectiveness testing the FDA requires for drugs; more than 50% of US adults consume them.",
      role="qualifies"),
    A("tucker_2018", "Methods, 1st and 2nd paragraphs",
      "Data from 2007 through 2016 were extracted from the Tainted Supplements database",
      "Data for 2007 through 2016 were extracted on February 28, 2017 from the FDA's Tainted Products Marketed as Dietary Supplements database; each entry was reviewed, and warnings naming the same product less than 6 months apart were counted once."),
    A("tucker_2018", "Results, 1st paragraph; Table",
      "(757 of 776 [97.6%]) these ingredients were not declared on the label",
      "776 adulterated dietary supplements were reported by the FDA; most were marketed for sexual enhancement (353 [45.5%]), weight loss (317 [40.9%]) or muscle building (92 [11.9%]), and 14 (1.8%) for other uses. All contained unapproved drug ingredients, not declared on the label in 757 of 776 (97.6%)."),
    A("tucker_2018", "Results, 5th paragraph",
      "287 of 353 adulterated sexual enhancement supplements (81.3%) contained sildenafil",
      "287 of 353 adulterated sexual enhancement supplements (81.3%) contained sildenafil (166 of 353 [47.0%]) and/or at least 1 of its structural analogues (134 of 353 [38.0%]); sildenafil is the active ingredient in Viagra, a prescription medicine for erectile dysfunction."),
    A("tucker_2018", "Results, 6th paragraph",
      "Tadalafil was also detected in 72 of 353 sexual enhancement supplements",
      "Tadalafil, the active ingredient in Cialis, was detected in 72 of 353 sexual enhancement supplements (20.4%)."),
    A("tucker_2018", "Results, 7th paragraph",
      "removed from the US market in 2010 owing to cardiovascular risks",
      "Sibutramine, a drug commonly found in weight loss supplements, was removed from the US market in 2010 owing to cardiovascular risks."),
    A("tucker_2018", "Results, 8th paragraph",
      "Sibutramine was detected in 269 of 317 adulterated weight loss supplements",
      "Sibutramine was detected in 269 of 317 adulterated weight loss supplements (84.9%), sibutramine analogues in 20 of 317 (6.3%) and the laxative phenolphthalein in 75 of 317 (23.7%); phenolphthalein was removed from the US market in 1999. Fluoxetine, a prescription antidepressant, was in 17 of 317 (5.4%), and ephedrine, banned from dietary supplements in 2004, in 2 of 317."),
    A("tucker_2018", "Results, 10th paragraph",
      "synthetic steroids or steroid-like ingredients were identified in 82 of 92",
      "Of 92 adulterated muscle building supplements, 73 were deemed to contain undeclared anabolic steroids or steroid-like substances; overall, synthetic steroids or steroid-like ingredients were identified in 82 of 92 (89.1%). 74 of the 92 were reported in 2009 and 15 in 2010."),
    A("tucker_2018", "Results, 4th paragraph; Table, rows 'No. of hidden ingredients found'",
      "157 of 776 products (20.2%) were found to contain more than 1 pharmaceutical",
      "619 products (79.8%) contained 1 unapproved drug ingredient; 157 of 776 (20.2%) contained more than 1, including 33 with 3 or more; two products each contained 6 drug ingredients."),
    A("tucker_2018", "Results, 2nd paragraph",
      "Nineteen of the products (67.9%) with multiple warnings were reported to contain new ingredients",
      "The 776 entries included 746 distinct products; 28 products were found adulterated in 2 or 3 instances (warnings 6 or more months apart), and 19 of them (67.9%) were reported to contain new ingredients in the second or third warning."),
    A("tucker_2018", "Conclusions, 2nd paragraph",
      "are present at unknown concentrations and have not been characterized as safe and effective",
      "The authors conclude that the drug ingredients found are present at unknown concentrations and have not been characterized as safe and effective, and that these products have the potential to cause severe adverse health effects through accidental misuse, overuse, or interaction with other medications, underlying health conditions or other drugs in the same supplement."),
    A("tucker_2018", "Discussion, 3rd paragraph",
      "can lower blood pressure to dangerous levels",
      "The authors write, citing another source, that PDE5 inhibitors like sildenafil can interact with nitrates found in some prescribed drugs and lower blood pressure to dangerous levels, and that men who cannot take them may turn to an all-natural supplement unaware that it holds active drugs.",
      role="qualifies"),
    A("tucker_2018", "Discussion, 5th paragraph",
      "Sibutramine has the potential to substantially increase blood pressure or pulse rate",
      "The authors write, citing other sources, that sibutramine can substantially increase blood pressure or pulse rate in some patients, a risk for people with a history of heart disease or stroke.",
      role="qualifies"),
    A("tucker_2018", "Results, 13th paragraph",
      "a few warnings did indicate that adverse events had been associated with the named",
      "The database is not meant for reporting harms, but a few warnings did say that adverse events, including possible liver failure and death, had been associated with the named products."),
    A("tucker_2018", "Discussion > Limitations, 2nd and 3rd paragraphs",
      "the total number and variety of products tested by the FDA each year is unknown",
      "The total number and variety of products the FDA tested each year is unknown, so changes in counts may reflect FDA priorities; findings are limited to the drugs the FDA tested for; a few recalled products may have been named without being tested; and because FDA sampling focused on online sales and import screening, the analysis does not show how common these supplements are in shops.",
      role="qualifies"),
]

ST_TUC = (
    "Supplements sold in the USA for sex, weight loss or muscle building have again and again been found to hold real medicines, or drugs "
    "taken off the market, that their labels did not name. California public health researchers counted every entry for 2007 through "
    "2016 in the US Food and Drug Administration's (FDA's) public database of tainted products sold as dietary supplements (Tucker et al., "
    "2018; JAMA Network Open; a study of the FDA's warnings done independently of the FDA; an erratum corrected two drug names, a figure "
    "key and an affiliation, none of the figures used here). The authors note that, under a 1994 US law, supplements count as food and "
    "are not tested for safety or effectiveness before sale. The FDA reported 776 supplements holding unapproved drug ingredients, and in "
    "757 of them (97.6 in 100) the drug was not on the label. Most were sold for sexual enhancement (353), weight loss (317) or muscle "
    "building (92). Of the sexual enhancement products, 166 (47.0 in 100) held sildenafil, the drug in Viagra, and 287 (81.3 in 100) "
    "sildenafil and/or a chemical relative of it; 72 held tadalafil, the drug in Cialis. Of the weight loss products, 269 (84.9 in 100) "
    "held sibutramine, a diet drug removed from the US market in 2010 for heart and blood-vessel risks, 75 the laxative phenolphthalein, "
    "removed in 1999, 17 the antidepressant fluoxetine and 2 ephedrine, banned from supplements in 2004. Of the muscle building products, "
    "82 (89.1 in 100) held synthetic steroids or steroid-like ingredients (74 of the 92 muscle building products were reported in 2009 and 15 in 2010). 157 of the 776 "
    "(20.2 in 100) held more than one drug, 33 held three or more, and two held six. Of 28 products the FDA found tainted again in "
    "warnings 6 months or more apart, 19 held new drug ingredients the second or third time. The authors conclude that these drugs are "
    "present in unknown amounts and could cause serious harm through misuse, overuse, or mixing with other medicines, health conditions "
    "or the other drugs in the same product; citing other sources, they write that drugs like sildenafil can lower blood pressure to "
    "dangerous levels with nitrate medicines, and that sibutramine can raise blood pressure or pulse substantially in some people. A few "
    "FDA warnings said that harms, including possible liver failure and death, had been linked to named products; the database does not "
    "count people harmed. Limits: these are only the products the FDA tested and warned about, tested only for the drugs it looked for; "
    "how many and which products it tested each year is unknown, so the counts cannot show how common hidden drugs are in supplements; "
    "its sampling focused on online sales and international mail, so they say nothing of shops; and a few recalled products may have "
    "been named without being tested. Certainty: very low. Status: single-study.")

claim_tuc = {
    "id": "cl_gen_tainted_supplements",
    "substance": "general",
    "section": 6,
    "statement": ST_TUC,
    "population": "Products sold as dietary supplements in the USA that the US Food and Drug Administration found to contain unapproved drug ingredients and listed in its Tainted Products Marketed as Dietary Supplements database, 2007 through 2016 (776 entries, 746 distinct products)",
    "exposure": "Products marketed as dietary supplements, mostly for sexual enhancement, weight loss or muscle building",
    "comparator": "None (descriptive count of the FDA's warnings)",
    "outcome": "Unapproved drug ingredients found by the FDA, whether they were on the label, how many per product, and products found tainted again in later warnings",
    "relation": "describes",
    "magnitude": "Tucker et al. (2018), FDA Tainted Supplements database 2007–2016: 776 adulterated products (746 distinct); sexual enhancement 353 (45.5%), weight loss 317 (40.9%), muscle building 92 (11.9%), other 14 (1.8%); not declared on the label in 757 of 776 (97.6%). Sexual enhancement: sildenafil 166 of 353 (47.0%), sildenafil and/or analogues 287 (81.3%), analogues 134 (38.0%), tadalafil 72 (20.4%). Weight loss: sibutramine 269 of 317 (84.9%), sibutramine analogues 20 (6.3%), phenolphthalein 75 (23.7%), fluoxetine 17 (5.4%), ephedrine 2. Muscle building: synthetic steroids or steroid-like ingredients 82 of 92 (89.1%), 73 undeclared; 74 reported in 2009 and 15 in 2010. More than 1 drug: 157 of 776 (20.2%); 3 or more: 33; 6: 2. Found again 6 months or more apart: 28 products, 19 (67.9%) with new ingredients. Number of products tested by the FDA unknown, so no rate can be given; no count of people harmed.",
    "evidence": tuc,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "The FDA chose what to test (mostly online sales and international mail), the number tested each year is unknown, it tested only for the drugs it looked for, and a few recalled products may never have been tested; the counts are what was caught, not a sample of supplements on sale."},
            "inconsistency": {"levels": 0, "note": "One database; no comparison of studies possible."},
            "indirectness": {"levels": 0, "note": "Worded as what the FDA found in the USA from 2007 to 2016, not as how common tainted supplements are or in other countries."},
            "imprecision": {"levels": 0, "note": "Counts of the whole database, not estimates from a sample."},
            "publication_bias": {"levels": 0},
            "large_effect": {"levels": 0},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "A descriptive count of a regulator's warnings starts low; rated down one level because the FDA's choice of products and drugs to test, and its unknown number of tests, shape what was found, giving very low. The answer is worded as what the FDA found and warned about, which the counts show plainly: real drugs, mostly unlabelled, in supplements sold for sex, weight loss and muscle building. It does not say how common such products are, which the paper cannot show, nor that any person was harmed by a given product, beyond the few warnings that mention harms. The harms of the drugs named are the authors' account from other sources (second-hand). Status single-study: one analysis of one database.",
    },
    "status": "single-study",
    "plain": "Are supplements for sex, weight loss or muscles just herbs and vitamins? Not always. From 2007 to 2016 the US Food and Drug Administration found 776 such products that held real drugs, almost always without saying so on the label. Sex products most often held sildenafil, the drug in Viagra; weight loss products held sibutramine, a diet drug taken off the US market in 2010 for heart risks; muscle products held steroids. One in five held more than one drug, and some products caught once were caught again later with new drugs in them. The researchers warn that the amounts are unknown and that these drugs can be dangerous on their own or mixed with other medicines; a few warnings mentioned possible liver failure and death. But these are only the products the FDA tested and warned about, mostly bought online or by mail, so they cannot show how many supplements on sale hide drugs.",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "New answer drafted from Tucker et al. 2018 (v65 writer 1451, batch h32)."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1451 (v65 writer)", "drafted_on": D},
}

# ---------------------------------------------------------------- myth 3: hughes_2014
hug = [
    A("hughes_2014", "Introduction, 2nd paragraph",
      "UK law prohibits sale of alcohol to anyone already drunk",
      "UK law prohibits the sale of alcohol to anyone already drunk, yet convictions for this are extremely rare: the authors cite three in 2010."),
    A("hughes_2014", "Methods, 2nd paragraph",
      "Venues subjected to alcohol purchase test (n=73) were randomly selected from all (n=317)",
      "73 venues were randomly selected from all 317 city centre pubs, bars and nightclubs, stratified by permitted closing time; purchase attempts were made in May 2013, Wednesday to Sunday nights, 21:00 to 3:00, by two actors and observed by two researchers."),
    A("hughes_2014", "Methods, 1st paragraph",
      "Four student actors (two male, two female, aged 20–22 years) were recruited",
      "Four student actors (two men, two women, aged 20 to 22) were recruited by audition and trained to act drunk; the act was developed and tested with police and portrayed a very high level of intoxication through signs such as slurred speech, unsteadiness on the feet and difficulty focusing."),
    A("hughes_2014", "Methods, 2nd paragraph",
      "The pseudo-drunk actor stumbled to the bar with the support of the sober friend",
      "One actor played the drunk and the other a sober friend; the pseudo-drunk actor stumbled to the bar supported by the friend, asked in loud, slurred speech the price of a vodka and coke, fumbled with a purse or wallet and asked for the drink, leaving the drink behind if served."),
    A("hughes_2014", "Results, 1st paragraph; Table 1",
      "Of the 73 purchase attempts, 61 resulted in a sale of alcohol",
      "Of the 73 purchase attempts, 61 resulted in a sale of alcohol to a pseudo-drunk actor (83.6%)."),
    A("hughes_2014", "Results, 1st paragraph",
      "Day and time differences were not significant",
      "Service rates ranged from 60.0% on Wednesdays to 94.1% on Fridays, and from 78.4% before midnight to 95.5% after midnight; day and time differences were not significant (p=0.242, p=0.072). There were no differences by the actor's gender or the pair's gender mix."),
    A("hughes_2014", "Methods, 3rd paragraph",
      "low levels of seating, cheap alcohol promotions, young bar servers, young clients",
      "Ten established markers of poorly managed and problematic bars were taken from the observations: low seating, cheap alcohol promotions, young bar servers, young clients, high noise, crowding, poor lighting, rowdiness, dirtiness and customer intoxication, summed into a score for each venue."),
    A("hughes_2014", "Table 1, rows 'Number of PMP markers'",
      "Number of PMP markers",
      "Service rates by number of markers of a poorly managed and problematic bar: none, 15 venues, 66.7% served; 1 or 2, 26 venues, 80.8%; 3 or 4, 10 venues, 90.0%; 8 to 10, 5 venues, 100.0% (χ2 5.491, p 0.019). With no markers, 10 of 15 venues served (editors' calculation)."),
    A("hughes_2014", "Results, 1st paragraph; Table 1, rows 'Low seating' and 'Young bar staff'",
      "more likely to be served in bars with door supervisors",
      "Of the 10 markers, only more seating and older bar staff were individually linked with less service (low seating 96.2% against 76.2%, p 0.030; young bar staff 97.0% against 72.5%, p 0.005); actors were more likely to be served in bars with door supervisors (95.1% against 68.8% without, p=0.003)."),
    A("hughes_2014", "Results, 1st paragraph",
      "Most sales occurred without hesitation, despite",
      "Most sales occurred without hesitation, although the actors' notes suggest that servers often recognised drunkenness; refusals were usually direct statements. In 18% of alcohol sales, the actors' notes say the server tried to up-sell a double rather than a single vodka."),
    A("hughes_2014", "Discussion, 2nd paragraph",
      "Although our study focused on one city, a lack of prosecutions",
      "The authors note their study focused on one city and suggest, from the lack of prosecutions across England, that this is typical of nightlife environments nationally.",
      role="qualifies"),
    A("hughes_2014", "Discussion, 3rd paragraph",
      "servers cannot be prosecuted for selling alcohol to people who are only pretending",
      "The authors note that servers cannot be prosecuted for selling to people who are only pretending to be drunk; test purchasing is one way to identify bars where illegal sales occur.",
      role="qualifies"),
    A("hughes_2014", "Discussion, 1st paragraph",
      "Continued provision of alcohol to drunks will increase risks of acute and long-term",
      "The authors write that continued provision of alcohol to drunk people will increase the risks of acute and long-term health and social harms and the burdens on public services."),
]

ST_HUG = (
    "In one city centre in North West England in May 2013, bar staff sold alcohol to a young actor playing someone very drunk in 61 of 73 "
    "attempts (83.6 in 100), although UK law forbids selling alcohol to anyone already drunk (Hughes et al., 2014; Journal of Epidemiology "
    "and Community Health; a test-purchase study; no competing interests declared). Four student actors aged 20 to 22 were trained to act "
    "very drunk with an act tested with police (slurred speech, unsteady on their feet, trouble focusing); one played the drunk person, "
    "leaning on a 'sober' friend, and asked for a vodka and coke, in 73 pubs, bars and nightclubs chosen at random from the city "
    "centre's 317, on Wednesday to Sunday nights between 9 pm and 3 am, while two researchers watched. Sales were common in every kind of "
    "venue: in the 15 bars with none of ten signs of a poorly run, problem venue (such as crowding, rowdiness, cheap drink offers or young "
    "staff), two thirds sold (66.7 in 100), rising to all 5 bars with eight or more signs. Of the single signs, only bars with more seating "
    "and bars with older staff sold less often; bars with door staff sold more often (95.1 against 68.8 in 100). Differences by day and "
    "time were not significant (60.0 in 100 on Wednesdays to 94.1 on Fridays). The actors' notes say staff often saw the drunkenness and "
    "served anyway, most sales came without hesitation, and in 18 in 100 sales staff tried to sell a double instead of a single. The "
    "authors cite three convictions for this offence in 2010, and write that continuing to serve drunk people raises the risk of health "
    "and social harms. Limits: one city, one visit per venue, actors pretending rather than people who were drunk, notes written by "
    "actors and researchers who knew the study's aim; the authors' view that this is typical across England rests on the lack of "
    "prosecutions, not on tests elsewhere; and the study did not measure what happened to anyone served. Certainty: very low. Status: "
    "single-study.")

claim_hug = {
    "id": "cl_alc_bar_serves_drunk",
    "substance": "alcohol",
    "section": 6,
    "statement": ST_HUG,
    "population": "73 pubs, bars and nightclubs chosen at random from the 317 in one city centre in North West England, visited once each in May 2013 (Wednesday to Sunday, 9 pm to 3 am) by actors aged 20 to 22 playing a very drunk young person",
    "exposure": "A purchase attempt (a vodka and coke) by an actor showing clear signs of heavy drunkenness, as trained with police",
    "comparator": "None for the main finding; service rates compared across venues with different numbers of signs of a poorly run, problem bar, with and without door staff, and by day and time",
    "outcome": "Whether bar staff sold alcohol to the actor; staff behaviour noted by the actors",
    "relation": "describes",
    "magnitude": "Hughes et al. (2014): 61 of 73 purchase attempts ended in a sale (83.6%). By number of markers of a poorly managed and problematic bar (Table 1): none 66.7% of 15 (10 of 15, editors' calculation); 1–2 80.8% of 26; 3–4 90.0% of 10; 8–10 100.0% of 5 (χ2 5.491, p 0.019; the rows count 72 venues; the 5–7 row, 94.1% of 16, is not used because 94.1% is not a whole share of 16). Low seating 96.2% against 76.2% (p 0.030); young bar staff 97.0% against 72.5% (p 0.005); door supervisors 95.1% against 68.8% (p=0.003). Day 60.0% (Wednesday) to 94.1% (Friday), p=0.242; before midnight 78.4%, after 95.5%, p=0.072. Up-selling to a double in 18% of sales. Convictions for selling to drunk people: three in 2010 (cited by the authors).",
    "evidence": hug,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 0, "note": "Venues chosen at random from every city-centre venue, a standard act tested with police, and observers present; outcomes (sale or refusal) are plain to see. The notes on staff behaviour are the actors' own and are used only as such."},
            "inconsistency": {"levels": 0, "note": "One study."},
            "indirectness": {"levels": 1, "note": "One city in 2013, one visit per venue, and actors pretending to be drunk, not drunk customers; the authors' extension to the rest of England rests on prosecution figures, not on tests."},
            "imprecision": {"levels": 0, "note": "73 venues give a clear majority; the comparisons between kinds of venue rest on small groups (15 venues with no markers, 5 with eight or more)."},
            "publication_bias": {"levels": 0},
            "large_effect": {"levels": 0},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "A descriptive field test starts low; rated down one level for indirectness (one city, one night per venue, pretend drunkenness), giving very low. The answer is worded as what happened in these 73 venues in 2013: most sold alcohol to an actor showing clear signs of heavy drunkenness, even the best-run ones. It does not say how often real drunk customers are served elsewhere or today. Status single-study.",
    },
    "status": "single-study",
    "plain": "Will bar staff refuse to serve someone who is obviously drunk? In one English city, mostly not. In 2013, young actors trained with police to act very drunk, slurring and stumbling, tried to buy a vodka and coke in 73 pubs, bars and nightclubs picked at random. Staff sold them alcohol 61 times, though UK law forbids serving people who are drunk. Even the best-run bars served two in three times, staff often saw the signs and served anyway, and almost 1 in 5 times they offered a double. Bars with door staff served more often, not less. Keeping on serving drunk people puts them at more risk of harm, the authors write. But this was one city, one visit per bar, and actors only pretending, so it cannot say how often really drunk people are served in other places or today.",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "New answer drafted from Hughes et al. 2014 (v65 writer 1451, batch h32)."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1451 (v65 writer)", "drafted_on": D},
}

# ---------------------------------------------------------------- slim cards
FP = {"status": "first-pass", "first_pass_by": "AI reader 1451 (v65 writer)", "first_pass_on": D}

card_dal = {
    "id": "sc_dalaker_2024", "substance": "ghb-gbl", "reference": "dalaker_2024", "design": "case-series",
    "design_detail": "Prospective observational study at Oslo's main emergency outpatient clinic, 1 September 2018 to 31 May 2019: blood (all) and urine (72) from patients concerned about drink spiking within 48 hours, tested for common drugs, GHB and alcohol, with a questionnaire on what they had taken.",
    "can_establish": "Which drugs, alcohol and GHB were found in people who came to this clinic fearing drink spiking, and how many had a drug they had not reported.",
    "cannot_establish": "How often drinks are spiked in the population, whether an unreported drug was given covertly or taken knowingly, drugs outside the panel, or what happens to people with sexual assault or severe poisoning (not included).",
    "sample": {"n_total": 100, "recruitment": "All patients aged 16 or older raising concern about drink spiking were offered participation; written consent (Materials and methods > Inclusion).",
               "inclusion_exclusion": "Aged 16 or older, concern within 48 hours; victims of sexual assault excluded and sent to the Sexual Assault Centre.",
               "demographics": "Median age 24 (range 16 to 63); 62 women, 38 men (Results, 1st paragraph).",
               "selection_effects": "Mostly people who were not severely ill; severe cases taken straight to hospital may have been missed (Strengths and limitations, 4th paragraph)."},
    "exposure": {"measurement": "Suspected drink spiking as reported by the patient; drugs found in blood (UHPLC-MS/MS panel, ethanol enzymatic, GHB method) and urine (immunoassay, GHB by GC-MS).",
                 "polysubstance": "Alcohol reported by 91 of 100; prescribed and recreational drugs recorded by open question."},
    "comparison": {"controls": "None; patients with and without an unreported drug compared.", "unmeasured_premorbid": "Not applicable to a descriptive series."},
    "outcomes": {"instruments": "Laboratory toxicology of blood and urine; questionnaire by the treating doctor, confirmed by telephone.",
                 "operationalization": "Unreported drug: a drug found in blood and/or urine that the patient did not report taking within 48 hours (cannabis only in urine not counted).",
                 "n_outcomes_tested": None, "multiplicity_correction": "None; descriptive with a few comparisons."},
    "analysis": {"effect_sizes": "Counts; medians with IQR; Mann-Whitney and chi-square tests (Table 1).", "preregistration": "registered"},
    "interpretation_gap": {"results_show": "No GHB; an unreported drug in 15 of 100; alcohol common.", "claimed": "Unreported drugs possibly used for spiking in 15%; the authors say the study probably underestimates spiking.", "gap_assessment": "minor"},
    "replication": {"status": "replicated"},
    "funding": {"funder": "Norwegian Research Fund for General Practice.", "declared_conflicts": "Not stated in the PMC text read."},
    "what_would_settle_it": "Testing of the drink itself and of wider drug panels, including antihistamines, antidepressants, ketamine and newer drugs, in samples taken soon after the event, in several places.",
    "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
        {"domain": "Sample frame and coverage", "judgment": "some-concerns", "note": "Nearly all eligible patients at one clinic; sexual assault and severe cases not included."},
        {"domain": "Measurement", "judgment": "some-concerns", "note": "Validated methods, but a limited panel; 28 gave no urine; some samples late for short-lived drugs."}],
        "overall": "some-concerns", "reasoning": "A careful prospective series at one clinic with a limited drug panel."},
    "key_findings": [
        {"finding": "GHB was not detected in any blood or urine sample.", "page": PAGE, "locator": "Results, 4th paragraph"},
        {"finding": "Drugs not reported by the patient were found in 15 of 100 (clonazepam, MDMA, amphetamine, THC, tramadol, cocaine, methamphetamine in blood; cocaine, amphetamine, ecstasy, cannabis in urine).", "page": PAGE, "locator": "Results, 1st and 4th paragraphs; Table 2"},
        {"finding": "Alcohol found in 69 (66 in blood) of the 91 who reported drinking; higher median blood alcohol with no unreported drug, but those patients came in sooner.", "page": PAGE, "locator": "Results, 2nd and 3rd paragraphs; Discussion > Ethanol"},
        {"finding": "6 of 100 transferred to hospital; no deaths.", "page": PAGE, "locator": "Results, 5th paragraph"}],
    "verification": dict(FP, source_read=SRC["dalaker_2024"]),
}

card_tuc = {
    "id": "sc_tucker_2018", "substance": "general", "reference": "tucker_2018", "design": "registry",
    "design_detail": "Descriptive analysis (called a quality improvement study) of every entry for 2007 through 2016 in the US FDA's public database of tainted products marketed as dietary supplements, extracted February 2017.",
    "can_establish": "What unapproved drugs the FDA found and warned about in products sold as supplements, by marketing category, and repeat findings.",
    "cannot_establish": "How common tainted supplements are (number tested unknown), what is sold in shops, drugs the FDA did not test for, or how many people were harmed.",
    "sample": {"n_total": 776, "recruitment": "All database entries 2007 to 2016 (781 raw; 14 added, 19 duplicates under 6 months removed).",
               "selection_effects": "Products the FDA chose to test, mostly from online sampling and international mail; recalls may name untested products."},
    "exposure": {"measurement": "Products marketed as dietary supplements and found by FDA testing to contain unapproved drug ingredients.", "polysubstance": "157 products held more than one drug."},
    "comparison": {"controls": "None.", "unmeasured_premorbid": "Not applicable."},
    "outcomes": {"instruments": "FDA warning documents (recalls, public notifications, news releases, consumer updates, warning letters).",
                 "operationalization": "Hidden ingredients, marketing category, number of ingredients, source of sample, warning type.",
                 "n_outcomes_tested": None, "multiplicity_correction": "Not applicable; descriptive."},
    "analysis": {"effect_sizes": "Counts and percentages (Table; Results).", "preregistration": "none"},
    "interpretation_gap": {"results_show": "776 tainted products, mostly for sex, weight loss or muscle building; 20.2% with more than one drug; repeat findings with new drugs.", "claimed": "Active drugs continue to be found even after FDA warnings and could cause serious harm.", "gap_assessment": "minor"},
    "replication": {"status": "not-attempted"},
    "funding": {"funder": "Not stated in the PMC text read (authors from the California Department of Public Health).", "declared_conflicts": "Not stated in the PMC text read."},
    "what_would_settle_it": "Random purchase and testing of supplements from shops and online, with a known denominator, and linked reports of harm.",
    "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
        {"domain": "Selection of products", "judgment": "some-concerns", "note": "The FDA's own choices of what to test; number tested unknown."},
        {"domain": "Data extraction", "judgment": "low", "note": "Each entry reviewed; duplicate rule stated."}],
        "overall": "some-concerns", "reasoning": "Accurate counts of a selected set; not a sample of the market."},
    "key_findings": [
        {"finding": "776 adulterated supplements; sexual enhancement 353, weight loss 317, muscle building 92; ingredients undeclared in 757.", "page": PAGE, "locator": "Results, 1st paragraph; Table"},
        {"finding": "Sildenafil in 166 of 353 sexual enhancement products; sibutramine in 269 of 317 weight loss products; steroids or steroid-like ingredients in 82 of 92 muscle building products.", "page": PAGE, "locator": "Results, 5th, 8th and 10th paragraphs"},
        {"finding": "157 of 776 with more than one drug; 19 of 28 products found again held new ingredients.", "page": PAGE, "locator": "Results, 2nd and 4th paragraphs"},
        {"finding": "Limits: number tested unknown; only drugs tested for; online and import sampling, not shops.", "page": PAGE, "locator": "Discussion > Limitations"}],
    "verification": dict(FP, source_read=SRC["tucker_2018"]),
}

card_hug = {
    "id": "sc_hughes_2014", "substance": "alcohol", "reference": "hughes_2014", "design": "cross-sectional",
    "design_detail": "Test-purchase field study: actors trained to act very drunk attempted to buy alcohol once in each of 73 randomly selected city-centre pubs, bars and nightclubs in North West England (May 2013), observed by researchers.",
    "can_establish": "How often staff in these venues sold alcohol to someone showing clear signs of heavy drunkenness, and which venue features went with more sales.",
    "cannot_establish": "How often really drunk customers are served, in other cities or years, or what harm followed.",
    "sample": {"n_total": 73, "recruitment": "Random selection from all 317 city-centre venues, stratified by closing time.",
               "selection_effects": "One city centre; one visit per venue; venues no longer operating replaced from the same stratum."},
    "exposure": {"measurement": "Standard act of heavy drunkenness developed and tested with police.", "polysubstance": "Not applicable."},
    "comparison": {"controls": "None; comparisons across venue types.", "unmeasured_premorbid": "Not applicable."},
    "outcomes": {"instruments": "Structured observation schedules completed by actors and observers.", "operationalization": "Sale or refusal of alcohol; staff behaviour from actors' notes.",
                 "n_outcomes_tested": None, "multiplicity_correction": "None."},
    "analysis": {"effect_sizes": "Percent served; chi-square and ANOVA (Table 1).", "preregistration": "none"},
    "interpretation_gap": {"results_show": "61 of 73 attempts resulted in a sale; 66.7% even with no problem markers.", "claimed": "The law is routinely broken in nightlife environments; the authors suggest this is typical nationally.", "gap_assessment": "minor"},
    "replication": {"status": "not-attempted"},
    "funding": {"funder": "Not stated in the PMC text read.", "declared_conflicts": "None declared."},
    "what_would_settle_it": "Repeated test purchases in several cities and years, with later checks of harms among people served.",
    "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
        {"domain": "Selection of venues", "judgment": "low", "note": "Random selection from all venues."},
        {"domain": "Measurement", "judgment": "some-concerns", "note": "Observers knew the aim; staff behaviour from actors' notes."}],
        "overall": "some-concerns", "reasoning": "A simple, well-defined field test in one city."},
    "key_findings": [
        {"finding": "61 of 73 purchase attempts resulted in a sale (83.6%).", "page": PAGE, "locator": "Results, 1st paragraph"},
        {"finding": "66.7% of venues with no problem markers served, rising to 100% with eight or more.", "page": PAGE, "locator": "Table 1"},
        {"finding": "Venues with door supervisors served more often (95.1% against 68.8%); up-selling to a double in 18% of sales.", "page": PAGE, "locator": "Results, 1st paragraph"}],
    "verification": dict(FP, source_read=SRC["hughes_2014"]),
}

# ---------------------------------------------------------------- plain lines and cards
simple = {"claims": {
    "cl_ghb_drink_spiking": {
        "q": "Is GHB the usual 'date rape drug'?",
        "ways": ["How often are 'spiked' drinks really spiked?", "Is GHB or Rohypnol the usual drug in spiked drinks?",
                 "If my drink was spiked, was it GHB?"],
        "topic": "Myths and facts", "myth_section": "m-stories",
        "pages": ["ghb-gbl", "benzodiazepines", "alcohol", "general"],
        "short": "No. In 100 people in Oslo who feared their drink was spiked, GHB was found in nobody; 15 had a drug they hadn't said they took.",
        "but": "GHB leaves the body within hours, so late tests can miss it, and these studies only cover people who came to a hospital or the police.",
        "how": ["In Oslo, the drugs people hadn't reported included clonazepam, MDMA and amphetamine; 6 of the 100 were sent to hospital for further treatment.",
                "Alcohol turned up in 69 of the 100; whether some was added to drinks, or people drank more than they thought, could not be told.",
                "A 2010 review of studies of people reporting sexual assault found GHB in under 5 in 100 samples, alcohol in about 4 in 10.",
                "In Perth, researchers judged 9 of 97 claimed drink spikings plausible, 5 involving alcohol; the one GHB case was in a private home."],
        "how_src": [["dalaker_2024"], ["dalaker_2024"], ["nemeth_2010"], ["quigley_2009"]],
        "rate": "Studies of people who came forward, in several countries over twenty years, agree. But GHB is easily missed in late tests, the drug panels left some drugs out, and none shows how often anyone is drugged without knowing.",
    },
    "cl_gen_tainted_supplements": {
        "q": "Are sex, diet and muscle supplements just herbs and vitamins?",
        "topic": "Myths and facts", "myth_section": "m-everyday", "pages": ["general"],
        "short": "Not always. From 2007 to 2016, US regulators found 776 supplements hiding real drugs, such as Viagra's drug, a withdrawn diet drug or steroids.",
        "but": "These are only products the regulator chose to test and warn about, so they can't show how common hidden drugs are in supplements on sale.",
        "how": ["Most were sold for sex, weight loss or muscle building, and almost none named the drug on the label.",
                "Diet products most often held sibutramine, taken off the US market in 2010 for heart risks.",
                "One in five held more than one drug, and of 28 products caught again later, 19 held new drugs.",
                "The authors warn of unknown amounts and dangerous mixes with other medicines; a few warnings mentioned possible liver failure and death."],
        "how_src": [["tucker_2018"], ["tucker_2018"], ["tucker_2018"], ["tucker_2018"]],
        "rate": "One careful count of a regulator's own warnings over ten years. It shows what was caught, not how many supplements on sale hide drugs, nor how many people were harmed.",
    },
    "cl_alc_bar_serves_drunk": {
        "q": "Will bar staff refuse to serve someone who is obviously drunk?",
        "topic": "Myths and facts", "myth_section": "m-policy", "pages": ["alcohol"],
        "short": "Mostly not, in one English city: actors playing very drunk were sold alcohol in 61 of 73 pubs, bars and clubs, though the law forbids it.",
        "but": "These were actors pretending, in one city in 2013, with one visit per venue; real drunk customers and other places may differ.",
        "how": ["Even the best-run bars, with no signs of trouble, served two in three times.",
                "Staff often saw the drunkenness and served anyway; almost 1 in 5 times they offered a double.",
                "Bars with door staff served more often, not less: 95 in 100 against 69 in 100.",
                "The authors cite just three convictions for this offence in 2010."],
        "how_src": [["hughes_2014"], ["hughes_2014"], ["hughes_2014"], ["hughes_2014"]],
        "rate": "One careful test in 73 venues picked at random, with an act tested with police. But it is one city, one visit per venue, and pretend drunkenness.",
    },
},
    "tf": {
        "ghb-gbl": [
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of 100 people who feared their drink was spiked, GHB was found in none of them.", "answer": True,
             "why": "GHB was looked for in blood and urine and found in nobody. More than half were tested soon enough for GHB to show."},
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of feared drink spiking, finding no GHB showed that nobody's drink had been spiked.", "answer": False,
             "why": "15 of the 100 had a drug they had not said they took, which the authors count as possible spiking."},
        ],
        "benzodiazepines": [
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of feared drink spiking, clonazepam was the only benzodiazepine found that people had not reported taking.", "answer": True,
             "why": "It turned up in 3 of the 100 people. The authors found this surprisingly few."},
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of feared drink spiking, benzodiazepines were the drugs most often found that people had not reported taking.", "answer": False,
             "why": "Clonazepam was in 3 of 100. Stimulants such as MDMA, amphetamine and cocaine turned up more often."},
        ],
        "alcohol": [
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of people who feared their drink was spiked, alcohol was found in most of them.", "answer": True,
             "why": "Alcohol was found in 69 of the 100, all of whom said they had been drinking."},
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of feared drink spiking, people with an unreported drug had more alcohol in their blood than the others.", "answer": False,
             "why": "It was the other way round, but those with no unreported drug had also come in sooner."},
            {"claim": "cl_alc_bar_serves_drunk", "statement": "In an English city, bar staff sold alcohol to actors playing very drunk in most attempts.", "answer": True,
             "why": "61 of 73 attempts ended in a sale, though UK law forbids serving people who are drunk."},
            {"claim": "cl_alc_bar_serves_drunk", "statement": "In an English test of bar staff, bars with door staff were less likely to serve actors playing very drunk.", "answer": False,
             "why": "Bars with door staff served more often: 95 in 100 against 69 in 100 without them."},
        ],
        "general": [
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study, 15 of 100 people who feared their drink was spiked had a drug they had not reported taking.", "answer": True,
             "why": "The drugs included clonazepam, MDMA, amphetamine and cocaine. The authors count them as possible spiking, though some may have been taken knowingly."},
            {"claim": "cl_ghb_drink_spiking", "statement": "In an Oslo study of feared drink spiking, most people who feared their drink was spiked needed hospital care.", "answer": False,
             "why": "64 of the 100 went home without observation or treatment; 6 were sent to hospital for further treatment of poisoning."},
            {"claim": "cl_gen_tainted_supplements", "statement": "Some US supplements sold for sex, weight loss or muscles were found to hide real drugs.", "answer": True,
             "why": "From 2007 to 2016 the US regulator found 776 such products holding unapproved drugs, almost always unnamed on the label."},
            {"claim": "cl_gen_tainted_supplements", "statement": "Once the US regulator warned about a tainted supplement, it was never found tainted again.", "answer": False,
             "why": "Of 28 products named again in later warnings, 19 held new hidden drugs."},
        ],
    }}


def dump(path, obj):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


dump("data/claims/_incoming/v65_w1451.json", [claim_tuc, claim_hug])
dump("data/claims/_incoming/patch_v65_w1451.json", patch)
dump("data/study-cards/_incoming/ghb-gbl/sc_dalaker_2024.json", card_dal)
dump("data/study-cards/_incoming/general/sc_tucker_2018.json", card_tuc)
dump("data/study-cards/_incoming/alcohol/sc_hughes_2014.json", card_hug)
dump("data/verification/v65/h32/w1451_simple.json", simple)
print("written")
