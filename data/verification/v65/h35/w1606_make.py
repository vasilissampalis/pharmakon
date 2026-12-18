#!/usr/bin/env python3
"""Writer 1606, batch h35: builds v65_w1606.json (2 new answers), patch_v65_w1606.json (cl_can_fentanyl_laced),
w1606_simple.json and three slim cards. Run from the repository root: python3 -I data/verification/v65/h35/w1606_make.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DATE = "2026-12-18"
WHO = "AI reader 1606 (v65 writer)"
TEXT = pathlib.Path("/home/claude/v65-scratch/h35/text")


def A(ref, locator, locate, extracted, role="supports", quote=None, src=None):
    e = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate}
    if quote: e["quote"] = quote
    e.update({"extracted": extracted, "role": role, "anchor_status": "ai-located",
              "located_by": WHO + ", from the PMC full text", "located_on": DATE,
              "source_read": src or SRC[ref]})
    # the locate words must stand in the paper's text exactly
    t = (TEXT / ref / "pmc.txt").read_text(encoding="utf-8")
    assert locate in t, (ref, locate)
    if quote: assert quote in t, (ref, quote)
    return e


SRC = {
    "chiu_2023": "PMC HTML full text, PMC10713840 (open access), every section, Table 1 and its note read as prepared text; figures and the supplement not in that text",
    "subramaniam_2025": "PMC HTML full text, PMC12515467 (open access), every section and Tables 1 to 5 read as prepared text; figures and supplementary tables not in that text",
    "andersano_2026": "PMC HTML full text, PMC13534965 (open access), every section and Tables 1 and 2 read as prepared text; figures and supporting information not in that text",
}

# ---------------------------------------------------------------- myth 1: pharmacies and the opioid crisis (chiu_2023)
C1 = "chiu_2023"
ev1 = [
    A(C1, "Methods, 1st to 3rd paragraphs",
      "Collectively, these three collections contained 630 documents, excluding duplicates, and a total of 46,345 pages",
      "Observational, retrospective content analysis of the opioid dispensing practices of one retail pharmacy chain, Walgreens, using industry documents released in litigation, dated 1997 to 2020, from the Opioids Industry Document Archive at the University of California, San Francisco (with Johns Hopkins University). Three collections searched with the term 'Walgreen': Florida Walgreens Litigation Documents, Ohio Pharmacy Litigation Documents (which also covers CVS and Walmart pharmacies) and San Francisco Walgreens Litigation Documents: 630 documents without duplicates, 46,345 pages, all reviewed by four authors in the second year of PharmD training; at least 2 of the 4 reviewed each document before it was included or excluded. Research conducted January to April 2023."),
    A(C1, "Results, 1st and 2nd paragraphs",
      "21 documents were directly relevant to the research question",
      "One of the 630 documents was excluded; of the remaining 629, 21 were directly relevant (corporate correspondence, DEA orders to show cause, opioid dispensing data). Findings grouped under four factors: store-level procedures (3 documents), management pressure (10), distribution center activities (5) and pharmaceutical company sponsorship (4). Dispensing data for Walgreens pharmacies in Florida and Ohio were not in the archive at the time."),
    A(C1, "Results > Store-level procedures, 1st paragraph; Table 1 and its note",
      "The DEA found that six Walgreens locations consistently failed to exercise their responsibility",
      "Stores that filled more prescriptions recurrently dispensed opioids with unresolved red flags (for example recurring identical prescriptions from the same prescribers, prescribers or customers far from the pharmacy, cash or discount-card payment, early refills). Table 1 (DEA orders to show cause and immediate suspension of registration, Florida stores, 2012-2013): one store filled 354 controlled prescription drugs from a doctor whose office was over 300 miles away; another repeatedly filled prescriptions for customers from AL, KY, OH and TN who traveled a minimum of 1,500 miles round trip; another continued to fill oxycodone prescriptions to regular customers after the Oviedo Police Chief notified Walgreens Corporate Headquarters and the store of their arrests for illegal distribution of oxycodone. Table note: the DEA found that six Walgreens locations consistently failed to ensure that controlled substances were dispensed for legitimate medical purposes."),
    A(C1, "Results > Store-level procedures, 2nd paragraph",
      "lacked a prescriber DEA number or a unique prescriber DEA number",
      "In San Francisco Walgreens stores, between 2005 and 2020 nearly 20% of all opioid prescriptions dispensed lacked a prescriber DEA number (legally required) or a unique one, and over 97% lacked a diagnosis code; the paper says these rates were higher than in stores outside San Francisco, citing its supplement (not read here)."),
    A(C1, "Results > Store-level procedures, 3rd paragraph",
      "some stores sought to increase narcotics inventory as much as 8-fold in 24-hour stores",
      "Emails sent within the company in 1997 show that some stores sought to increase narcotics inventory as much as 8-fold in 24-hour stores, informed high prescribers in the area that those stores always had adequate inventory, and allowed select stores to accept call-in orders for Schedule II drugs; the strategy was referred to positively because doctors would be assured of a pharmacist less likely to question their prescribing."),
    A(C1, "Results > Management pressure, 2nd paragraph",
      "managers indicated to pharmacists that the prescriptions they did not fill should have been filled",
      "Internal investigation forms from the Walgreens employee hotline, 2010 to 2018, record disagreements between pharmacists and district and store managers over appropriate opioid dispensing, most often about when to dispense: managers told pharmacists that prescriptions they had not filled should have been filled, particularly after customer complaints. A district supervisor told a pharmacist worried about Board of Pharmacy inspectors that she was a pharmacist, not the police for Schedule II drugs. Pharmacists reported that management viewed refusal as poor customer service and did not defer to their clinical judgment."),
    A(C1, "Results > Management pressure, 3rd and 4th paragraphs",
      "certain Florida stores were filling lower amounts of oxycodone prescriptions and proposed investigating these stores",
      "A 2010 email from the Walgreens corporate office noted that certain Florida stores were filling lower amounts of oxycodone prescriptions, proposed investigating them and asked whether they were turning away good customers. The corporate office had an incentive program raising pharmacy managers' compensation in stores that filled more prescriptions; a 2010 document shows bonuses calculated from 12-month prescription sales. In 2013 a DEA-Walgreens agreement had Walgreens exclude controlled substance prescriptions from compensation calculations. A 2014 hotline report from Orlando describes a pharmacist pressured by a manager to fill more opioid prescriptions, perceived as linked to managers' higher pay.",
      quote="Are we turning away good customers?"),
    A(C1, "Results > Distribution center activities, 1st and 2nd paragraphs; Discussion, 2nd paragraph",
      "Within three years, that number rose to 44 and Jupiter was deemed",
      "Audits and investigations showed that Walgreens' Jupiter distribution center in Florida failed to implement needed improvements in monitoring suspicious orders. As of 2009 Jupiter was the largest distributor of oxycodone products in Florida, supplying 3 of the top 100 oxycodone purchasers; within three years the number was 44, and the DEA deemed Jupiter an imminent danger to public health and safety and suspended its DEA registration, stopping it from distributing controlled substances; the Discussion dates the suspension to 2012. Data on the Ohio and California distribution centers were limited."),
    A(C1, "Results > Distribution center activities, 3rd paragraph",
      "the average retail pharmacy in the US was purchasing approximately 73,000 dosage units of oxycodone",
      "Between November 2010 and March 2011 the Police Chief of Oviedo, Florida, wrote 16 letters to Walgreens pharmacists and corporate executives about over 120 arrests for diversion and illicit use of oxycodone, the majority made at two Oviedo Walgreens pharmacies; distribution data show high-quantity orders kept being shipped, and one Oviedo store's monthly oxycodone orders rose from 75,300 to 145,300 dosage units over five months. In 2011 the average US retail pharmacy purchased approximately 73,000 dosage units of oxycodone, while Jupiter distributed between 1.19 million and 2.21 million dosage units to six of its Florida pharmacies; at least 43 Walgreens pharmacies in Florida purchased over 500,000 dosage units that year. Editors' calculation: 1.19 to 2.21 million is about 16 to 30 times 73,000, reading the range as per pharmacy (store #03836 alone received 1406,000, as printed, in 2011; next paragraph)."),
    A(C1, "Results > Distribution center activities, 4th paragraph",
      "Walgreens Loss Prevention tried to enact an order limit of 100 bottles",
      "In January 2011 internal emails expressed concern about the validity of orders from several stores, including store #03836 in Port Richey, which had ordered an average of 362 bottles of oxycodone a week over 13 weeks; that store still received 1406,000 (as printed) dosage units of oxycodone in 2011. In August 2011 Walgreens Loss Prevention tried to set an order limit of 100 bottles for the Hudson store, but it was not enforced: from September to December 2011 Jupiter shipped five orders of 113 to 331 bottles to that store."),
    A(C1, "Results > Pharmaceutical company sponsorship, 1st paragraph",
      "Purdue partnered with Walgreens and sponsored Walgreens\u2019 continuing education (CE) programs for its pharmacists",
      "Purdue sponsored Walgreens' continuing education programs for its pharmacists from 1997 through 2001, with Purdue medical liaisons training pharmacists on pain management topics. In a 2000 email a Purdue corporate leader wrote that in exchange for sponsoring, Purdue got exclusive promotion rights and what he called guaranteed stocking of future products at key stores; in a 2001 email Purdue leaders wrote that the last thing they needed was a retail pharmacist refusing to fill or questioning a prescription their representatives had worked to generate."),
    A(C1, "Discussion, 4th paragraph",
      "our findings suggest that some problematic practices persisted until at least 2020",
      "The authors write that, despite concerns from pharmacists and law enforcement, Walgreens management did not change these dispensing practices in response to rising overdoses until 2011; around 2011 to 2012 Walgreens updated and reinforced its Good Faith Dispensing policy; their findings suggest some problematic practices persisted until at least 2020."),
    A(C1, "Discussion, 6th paragraph",
      "These findings do not imply that Walgreens singlehandedly contributed to the opioid epidemic",
      "Limits stated by the authors: observational research can only identify associations; the findings do not imply that Walgreens singlehandedly contributed to the epidemic, as legislation, regulation, prescriber behavior and opioid manufacturer practices likely influenced outcomes; some archive documents lacked clear context and could be open to interpretation, and some withheld key information as confidential business practice; the documents were only those identified as relevant to litigation, about a single company, likely an incomplete and non-representative sample.",
      role="qualifies"),
    A(C1, "Abstract, Conclusions; Discussion > Conclusions",
      "Walgreens may have contributed to the early prescription opioid epidemic through improper opioid dispensing",
      "The authors conclude that their findings suggest Walgreens may have contributed to the early prescription opioid epidemic through improper opioid dispensing, and that retail pharmacies under other ownership may also have engaged in similar practices (not studied here).",
      role="qualifies"),
    A(C1, "Funding; Declaration of Competing Interest",
      "This research received no specific grant from any funding agency",
      "No specific grant from any funding agency in the public, commercial or not-for-profit sectors; the authors declare no actual or potential competing financial interests."),
]

claim1 = {
    "id": "cl_opi_pharmacy_chain_dispensing",
    "substance": "prescription-opioids",
    "section": 10,
    "statement": "In internal documents of one US retail pharmacy chain, Walgreens, released in lawsuits and held in the Opioids Industry Document Archive (University of California, San Francisco, with Johns Hopkins University), four authors in their second year of pharmacy (PharmD) training reviewed all 630 documents (46,345 pages) of three collections (Florida Walgreens, Ohio pharmacy and San Francisco Walgreens litigation documents; the Ohio collection also covers CVS and Walmart) from January to April 2023, at least two of them reading each; 21 documents, dated between 1997 and 2020, were directly relevant (Chiu et al., 2023; Drug and Alcohol Dependence Reports; a qualitative content analysis; no specific funding; no competing interests declared). The authors group what the documents show under four factors: store-level procedures (3 documents), management pressure (10), distribution center activities (5) and drug company sponsorship (4). Stores: DEA orders against six Florida stores in 2012 and 2013 list prescriptions filled despite warning signs (red flags), such as 354 controlled-drug prescriptions from a doctor whose office was over 300 miles away, customers from four other states who travelled at least 1,500 miles round trip, and one store that kept filling oxycodone for regular customers after the local police chief told the store and headquarters of their arrests for illegally distributing it; the DEA found the six stores consistently failed in their duty to make sure such drugs were dispensed for legitimate medical purposes. In San Francisco stores, from 2005 to 2020, nearly 20 in 100 opioid prescriptions lacked a prescriber DEA number (legally required) or a unique one, and over 97 in 100 lacked a diagnosis code, which the paper reports as higher than in stores elsewhere (from a supplement not read here). Emails from 1997 show some stores sought to raise their stock of narcotics as much as 8-fold in 24-hour stores and told high prescribers nearby that stock was always on hand. Management: employee hotline reports from 2010 to 2018 describe managers telling pharmacists that prescriptions they had refused should have been filled, often after customer complaints, and treating refusal as poor customer service; a district supervisor told a pharmacist worried about inspectors that she was a pharmacist, not the police for Schedule II drugs. A 2010 email from the corporate office noted that some Florida stores were filling less oxycodone and proposed investigating them, asking whether they were turning away good customers; a corporate incentive programme raised pharmacy managers' pay in stores that filled more prescriptions (a 2010 bonus formula based on 12 months of prescription sales), until a 2013 agreement with the DEA in which Walgreens agreed to leave controlled-substance prescriptions out of pay calculations. Distribution: Walgreens' distribution centre in Jupiter, Florida, supplied 3 of Florida's top 100 oxycodone buyers in 2009 and 44 within three years; the DEA deemed it an imminent danger to public health and safety and suspended its registration to distribute controlled substances (in 2012). Between November 2010 and March 2011 the police chief of Oviedo, Florida, wrote 16 letters to Walgreens pharmacists and executives about more than 120 arrests over the diversion and illicit use of oxycodone, most of them at two Oviedo Walgreens, yet high-quantity orders kept being shipped: one Oviedo store's monthly oxycodone orders rose from 75,300 to 145,300 dosage units over five months. In 2011 the average US retail pharmacy bought about 73,000 dosage units of oxycodone, while Jupiter supplied between 1.19 million and 2.21 million to six of its Florida pharmacies, about 16 to 30 times as much (editors' calculation, reading the range as per pharmacy; one of these stores alone received 1,406,000 that year), and at least 43 Walgreens pharmacies in Florida bought over 500,000. In August 2011 Walgreens' loss prevention team tried to cap one store's orders, but the cap was not enforced. Drug company sponsorship: Purdue sponsored Walgreens' continuing education for its pharmacists from 1997 to 2001, on topics such as pain management; in emails, a Purdue leader wrote that in exchange Purdue got exclusive promotion rights and what he called guaranteed stocking of future products at key stores, and Purdue leaders wrote that the last thing they needed was a pharmacist refusing to fill or questioning a prescription. The authors write that Walgreens management did not change these practices in response to rising overdoses until 2011, updated its Good Faith Dispensing policy around 2011 to 2012, and that their findings suggest some problematic practices persisted until at least 2020; they conclude that Walgreens may have contributed to the early prescription opioid epidemic through improper dispensing, and that pharmacies under other ownership may also have done similar things (not studied). Limits, as the authors state them: observational research that can show associations only; the findings do not mean Walgreens alone drove the epidemic, since laws, regulation, prescribers and opioid makers likely played parts; the documents are only those found relevant to lawsuits, about one company, likely incomplete and not representative, some lacking clear context and some withholding key information as confidential; dispensing data for Florida and Ohio stores, and most records of the Ohio and California distribution centres, were not in the archive. The documents show practices; they do not show how many overdoses or deaths followed. Certainty: very low. Status: single study.",
    "plain": "Were pharmacies just innocent middlemen in the opioid crisis? Not at Walgreens, going by its papers released in lawsuits. In staff hotline reports, pharmacists described managers pushing them to fill opioid prescriptions they had refused; a 2010 corporate email asked whether Florida stores filling less oxycodone were turning away good customers; and store managers' bonuses rose with prescriptions filled until a 2013 agreement with the DEA. In 2011 the chain's Florida warehouse supplied six of its stores with 16 to 30 times the oxycodone an average US pharmacy bought, after a police chief had written about more than 120 arrests, and the DEA later suspended its licence to ship such drugs. OxyContin's maker paid for the chain's pharmacist training and, by its own email, got promotion rights in return. This is one chain, and only documents picked for lawsuits, read by one team: it shows what was done, not how common it was in other pharmacies or how many deaths followed, and the authors say Walgreens did not drive the crisis alone.",
    "population": "Walgreens, a US retail pharmacy chain (its stores, distribution centres and corporate office), as seen in 630 documents, 21 of them directly relevant, released in litigation and dated 1997 to 2020",
    "exposure": "The chain's opioid dispensing and distribution practices, its managers' pay incentives, and a drug maker's sponsorship of its pharmacists' training",
    "comparator": "None (qualitative content analysis); for volumes, the average US retail pharmacy in 2011, as the documents give it",
    "outcome": "Practices that the authors judge contributed to improper opioid dispensing; no measure of harm",
    "relation": "describes",
    "magnitude": "Documents: 630 reviewed (46,345 pages), 21 directly relevant (store-level 3, management pressure 10, distribution 5, sponsorship 4). Jupiter distribution centre: supplied 3 of Florida's top 100 oxycodone buyers in 2009, 44 within three years. 2011: average US retail pharmacy about 73,000 dosage units of oxycodone; six Florida Walgreens pharmacies 1.19 to 2.21 million, about 16 to 30 times as much (editors' calculation, per pharmacy). One Oviedo store's monthly orders 75,300 to 145,300 dosage units over five months, after 16 police letters about more than 120 arrests. San Francisco stores, 2005 to 2020: nearly 20% of opioid prescriptions without a (unique) prescriber DEA number, over 97% without a diagnosis code. No measure of overdoses or deaths caused.",
    "evidence": ev1,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "A qualitative reading of documents chosen because they were relevant to lawsuits, about one company, likely incomplete, some lacking context and some withholding key information; the themes are the authors' reading, by one team (agreement between reviewers not reported)."},
            "inconsistency": {"levels": 0, "note": "One study; the DEA orders, internal emails and hotline reports point the same way."},
            "indirectness": {"levels": 0, "note": "Rated as worded: what one chain's documents show. Not a statement about pharmacies in general, nor about how many overdoses or deaths followed."},
            "imprecision": {"levels": 0, "note": "Not applicable to a description of documents."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one study."}
        },
        "certainty": "very-low",
        "reasoning": "A qualitative content analysis of documents starts low and is rated down one level for risk of bias: the documents were selected by litigation, concern one company and are likely incomplete, and the themes are one team's reading. Rated as worded: what the documents show at one chain from 1997 to 2020 (DEA findings, internal emails, hotline reports, sponsorship emails), not how common such practices were across pharmacies or how much harm they caused; the authors themselves say Walgreens did not singlehandedly drive the epidemic. Status single study."
    },
    "status": "single-study",
    "verification": {"status": "draft", "drafted_by": WHO, "drafted_on": DATE},
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DATE, "change": "New answer, round v65 h35 (AI reader 1606, v65 writer), from Chiu et al. (2023), read in full (PMC HTML)."}],
}

# ---------------------------------------------------------------- myth 2: full moon and overdose (subramaniam_2025)
S = "subramaniam_2025"
ev2 = [
    A(S, "Methods > Study design and participants, 1st paragraph",
      "We performed a retrospective cohort study using individual patient data from 172 ICUs",
      "Retrospective cohort study of individual patient data from 172 ICUs in Australia and New Zealand: all adults (16 and older) admitted to an ICU after an overdose of prescription or non-prescription drugs (APACHE-III diagnostic code 703) from 1 January 2018 to 31 December 2023; transfers from another ICU, readmissions, palliative or organ donation admissions, missing postcodes and missing hospital mortality were excluded."),
    A(S, "Methods > Data sources, definition and collection, 1st paragraph",
      "contains information on all admissions to 98% of adult ICUs in Australia and 67%",
      "The ANZICS Adult Patient Database, a bi-national clinical quality registry, contains information on all admissions to 98% of adult ICUs in Australia and 67% of ICUs in New Zealand, collected with a standardised data dictionary, training, quality reviews and automated checks."),
    A(S, "Methods > Definitions > Full moon day; Prescription and non-prescription drugs",
      "we defined the \u2018Full Moon Day\u2019 as the actual Full Moon Day \u00b12 days",
      "Full moons mapped from the lunar calendar; 'Full Moon Day' defined as the actual full moon day plus or minus 2 days, as previously published. Prescription-drug overdoses: sedatives, analgesics and antidepressants; non-prescription: alcohol, street drugs and other toxins."),
    A(S, "Results > Patient demographics, 1st paragraph",
      "A chi\u2010square test comparing observed and expected frequencies revealed no statistically significant difference",
      "Of 795 169 ICU admissions in the registry over the period, 25 577 patients from 172 ICUs were included. 864 (3.4%) were admitted on the full moon day itself and 4426 (17.3%) on Full Moon Day plus or minus 2 days, against expected frequencies of 3.6% and 17.9% for a 28-day lunar cycle; chi-square test of observed against expected, P = 0.68, no evidence of more overdose-related ICU admissions at full moon. No baseline differences between patients admitted on Full Moon Day and on other days. Editors' note: the paper gives 17.9% as three of 28; 17.9% is five of 28, the five-day window (editors' calculation)."),
    A(S, "Table 1, rows 'Prescription drugs', 'Non\u2010prescription drugs', 'Male sex', 'Age (years)'",
      "Prescription drugs | 10 202 (48.2%) | 2132 (48.2%) | 0.94",
      "Table 1 (other days against Full Moon Day plus or minus 2 days): 21 151 (82.7%) and 4426 (17.3%) patients; prescription-drug overdoses 48.2% and 48.2%, non-prescription 51.8% and 51.8% (P = 0.94); men 48.0% and 46.8% (P = 0.14); mean age 41.2 and 41.5 years (P = 0.43)."),
    A(S, "Results > Outcomes, 1st paragraph",
      "was no different to the other days in the lunar cycle (mean: 1.4%",
      "The prevalence of overdose-related ICU admissions among the registry's admissions in the corresponding calendar month was no different for Full Moon Day and other days of the lunar cycle (mean 1.4%, SD 0.6%, against 1.4%, SD 0.2%), and was comparable by sex and in all four seasons."),
    A(S, "Methods > Statistical analysis, 1st paragraph",
      "adjusting for age, sex, comorbidities, acute illness severity at ICU admission",
      "Logistic regression of hospital mortality on overdose at Full Moon Day, adjusting for age, sex, comorbidities, illness severity at ICU admission (SOFA score), hospital type, socioeconomic status, pandemic period (March 2020 to March 2022) and admission year and month; sensitivity analyses with the actual full moon day and with the ANZROD severity score; two-sided P < 0.05 for significance."),
    A(S, "Results > Hospital mortality, 1st paragraph; Table 2",
      "there was no association between Full Moon Day overdose\u2010related ICU admission and hospital mortality",
      "Hospital mortality comparable (1.3% against 1.3%; P = 0.99); adjusted OR for death after overdose admission on Full Moon Day 1.10 (95% CI 0.77 to 1.57; P = 0.60); on the actual full moon day 1.19 (0.59 to 2.42; P = 0.63); with another illness severity score 1.10 (0.77 to 1.56; P = 0.62); in men 1.13 (0.70 to 1.84; P = 0.62); no association in any season."),
    A(S, "Table 3, row 'Overdose on Full Moon Day'; Results > Hospital mortality, 1st paragraph",
      "Overdose on Full Moon Day | 1.13 (0.70\u20131.84) | 0.62 | 1.13 (0.67\u20131.91) | 0.65",
      "Table 3: adjusted OR for hospital death after overdose admission on Full Moon Day, men 1.13 (0.70 to 1.84; P = 0.62), women 1.13 (0.67 to 1.91; P = 0.65). The text gives women 1.12 (0.66 to 1.90; P = 0.68); the table is used.",
      role="supports"),
    A(S, "Table 5, rows 'ICU mortality', 'Hospital mortality', 'Discharged home'; Results > The other secondary outcomes, 1st paragraph",
      "The only difference observed was that the patients admitted to the ICU",
      "Table 5 (other days against Full Moon Day): ICU mortality 190/21 151 (0.9%) and 37/4426 (0.8%), P = 0.69; hospital mortality 268/21 151 (1.3%) and 56/4426 (1.3%), P = 0.99; discharged home 81.2% and 79.6%, P = 0.030 (the only difference observed); no differences in ICU, post-ICU or hospital length of stay, organ support (mechanical ventilation 58.8% and 58.5%) or ICU complications (delirium 5.9% and 6.5%)."),
    A(S, "Discussion > Strengths and limitations, 1st paragraph",
      "the findings from this dataset cannot be generalised to non\u2010critically ill populations",
      "Limits named by the authors: retrospective registry data, effect of coding errors not assessable; associations only, no causal inferences; no data on baseline psychiatric conditions, prior treatment, the trigger of the overdose or individual management; overdose quantity and whether it was intentional unknown; no information on patients referred for and denied ICU admission or on complications such as rhabdomyolysis; context-specific data needing replication in other national registries; findings cannot be generalised to people not critically ill.",
      role="qualifies"),
    A(S, "Introduction, 2nd paragraph",
      "A study in 1980 assessed the relationship between the phase of the full moon",
      "Background from the authors (cited, second-hand): mental health professionals, dementia care nurses, emergency department staff and university students are often the most convinced of a link between unusual behaviour and the full moon; a 1980 study of overdoses in five hospitals over 15 months found no significant difference between the full moon phase and other times.",
      role="qualifies"),
]

claim2 = {
    "id": "cl_gen_full_moon_overdose",
    "substance": "general",
    "section": 10,
    "statement": "In adults aged 16 and over admitted to intensive care after an overdose of prescription or non-prescription drugs in Australia and New Zealand from 1 January 2018 to 31 December 2023 (25,577 patients in 172 intensive care units, from 795,169 admissions in a national registry covering 98 in 100 adult units in Australia and 67 in 100 in New Zealand; Subramaniam et al., 2025; Internal Medicine Journal; a retrospective registry cohort; the full text read carries no funding or competing-interest statement), admissions on full-moon days, defined as the full moon and two days either side, were as common as the lunar calendar predicts: 4,426 (17.3 in 100) against 17.9 in 100 expected, and 864 (3.4 in 100) on the full-moon day itself against 3.6 in 100 expected (chi-square test, P = 0.68, not significant). The paper prints the expected share for the five-day window as three of 28 days; 17.9 in 100 is five of 28 (editors' calculation). Patients admitted on full-moon days did not differ at the start from the others: in both groups about half had overdosed on prescription medicines (sedatives, painkillers, antidepressants) and half on non-prescription substances (alcohol, street drugs, other toxins). As a share of each calendar month's intensive care admissions, overdose admissions averaged 1.4 in 100 on full-moon days and on other days. Hospital deaths were 1.3 in 100 in both groups (56 of 4,426 against 268 of 21,151; P = 0.99); after adjustment for age, sex, other illnesses, severity of illness on admission, hospital type, social and economic status, the pandemic period and year and month of admission, the odds of dying were not significantly different (adjusted odds ratio 1.10, 95% CI 0.77 to 1.57), nor were they using the full-moon day alone (1.19, 0.59 to 2.42), another illness-severity score (1.10, 0.77 to 1.56), in men (1.13, 0.70 to 1.84) or in women (1.13, 0.67 to 1.91 in Table 3; the text prints 1.12, 0.66 to 1.90; the table is used); these intervals are wide enough that a modest difference in deaths cannot be ruled out. Deaths in intensive care (0.8 against 0.9 in 100), length of stay, organ support such as ventilation and complications such as delirium did not differ; the one difference found was that fewer patients admitted on full-moon days went home from hospital (79.6 against 81.2 in 100; P = 0.030). The authors note, as background from other studies, that health staff and students are often the most convinced of a full-moon effect on behaviour, and that a 1980 study of overdoses in five hospitals over 15 months also found no difference. Limits, as the authors state them: registry data, with possible coding errors whose effect could not be assessed; associations only; no data on psychiatric conditions, earlier treatment, what triggered the overdose, how much was taken or whether it was intentional; no count of people refused intensive care; one region, needing replication in other registries; and the findings cannot be applied to people whose overdose did not need intensive care. Certainty: low. Status: single study.",
    "plain": "Do more people overdose on a full moon? Not in intensive care units in Australia and New Zealand. Of 25,577 adults admitted to intensive care after an overdose from 2018 to 2023, 17.3 in 100 came in on full-moon days (the full moon and two days either side), close to the 17.9 in 100 expected if the moon made no difference. In hospital, 1.3 in 100 died in both groups, and allowing for age, illness and other factors showed no clear link, in men or in women, though a modest difference in deaths cannot be ruled out. The one difference found was that slightly fewer full-moon patients went home from hospital (79.6 against 81.2 in 100). This covers only overdoses serious enough for intensive care, in two countries; the records did not say why people overdosed, whether on purpose, or how much they took, and the authors say the results need checking in other countries and may not apply to milder overdoses.",
    "population": "Adults aged 16 and over admitted to 172 intensive care units in Australia and New Zealand after an overdose of prescription or non-prescription drugs, 2018 to 2023 (25,577 patients)",
    "exposure": "Admission on a full-moon day (the full moon plus or minus 2 days; 4,426 patients)",
    "comparator": "Admission on other days of the lunar cycle (21,151 patients), and the share expected by the calendar",
    "outcome": "Number of overdose admissions to intensive care against the number expected; death in hospital",
    "relation": "does-not-detectably-change",
    "magnitude": "Admissions on full-moon days (plus or minus 2 days) 17.3% observed against 17.9% expected; on the full-moon day itself 3.4% against 3.6% (P = 0.68). Hospital deaths 1.3% against 1.3% (56/4,426 and 268/21,151; P = 0.99); adjusted OR 1.10 (95% CI 0.77 to 1.57); men 1.13 (0.70 to 1.84), women 1.13 (0.67 to 1.91; Table 3). Discharged home 79.6% against 81.2% (P = 0.030).",
    "evidence": ev2,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 0, "note": "A near-complete national registry with standard data collection and adjustment for the main factors; coding errors possible but unlikely to differ by moon phase."},
            "inconsistency": {"levels": 0, "note": "One study; results agree across the full-moon day alone, another severity score, sex and season."},
            "indirectness": {"levels": 0, "note": "Rated as worded: overdoses serious enough for intensive care in Australia and New Zealand; not milder overdoses, deaths before hospital, or other countries."},
            "imprecision": {"levels": 0, "note": "Admissions: 25,577 people and observed shares close to expected. The interval for deaths is wide (0.77 to 1.57), so the answer does not say deaths were the same after adjustment, only that no link was found."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one study."}
        },
        "certainty": "low",
        "reasoning": "A retrospective registry cohort starts low; large, near-complete and consistent across its checks, it is not rated down when worded narrowly: overdoses needing intensive care in Australia and New Zealand were not more common on full-moon days, and no link with hospital death was found (the death estimate is wide). It cannot speak to milder overdoses, other countries, or why people overdosed. A 1980 study described by the authors points the same way but was not read, so the status stays single study."
    },
    "status": "single-study",
    "verification": {"status": "draft", "drafted_by": WHO, "drafted_on": DATE},
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DATE, "change": "New answer, round v65 h35 (AI reader 1606, v65 writer), from Subramaniam et al. (2025), read in full (PMC HTML)."}],
}

# ---------------------------------------------------------------- myth 3: patch to cl_can_fentanyl_laced (andersano_2026)
N = "andersano_2026"
ev3 = [
    A(N, "MATERIALS AND METHODS > Cannabis acquisition and extraction, 1st paragraph",
      "were collected in 37 seizures by the HIDTA Task Force in Arizona",
      "Seized dried cannabis flower collected from November 21st, 2023, to June 4th, 2024: seventy-nine samples from 37 seizures by the High-Intensity Drug Trafficking Areas Task Force of the Maricopa County Sheriff's Office in Arizona, and 39 samples from 24 inspections by the US Postal Inspection Service in California and Arizona; within each seizure, cannabis of different sources was marked as separate batches, and one dried flower bud was randomly pulled from each batch."),
    A(N, "INTRODUCTION, 3rd paragraph; MATERIALS AND METHODS > Liquid chromatography sample preparation and analysis",
      "with the addition of fentanyl, LSD, and psilocybin",
      "The 118 samples were analysed by LC-MS-MS (Agilent 6495) for 16 illicit drugs: a panel based on the US Department of Transportation's 5-panel drug testing notice with fentanyl, LSD and psilocybin added; the calibration standards included fentanyl. Samples were described as black- and gray-market cannabis."),
    A(N, "RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 1st paragraph; Table 2",
      "Notably, fentanyl was not detected in any of the 118 samples.",
      "Twenty-five of 118 samples (21.2%) had detectable illicit drugs, from different seizures; only 3 of the 16 drugs were found: cocaine (20.3%; 24 samples), methamphetamine (3.4%; 4) and MDMA (0.9%; 1); benzoylecgonine, the breakdown product of cocaine, in four cocaine samples; three methamphetamine samples and the MDMA sample also contained cocaine. The highest concentration was cocaine at 12,000 ppm (1.2% by weight). One positive sample (2.6%) came from the Postal Inspection Service and 24 from the Sheriff's Office (detection rate 27.8%). Fentanyl was not detected in any of the 118 samples. Table 2: cocaine median 133 ppm, range 3.38 to 12,000; methamphetamine median 20.77, range 4.48 to 131; MDMA 4.75."),
    A(N, "RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 2nd paragraph",
      "The contamination by cocaine most likely arose from poorly cleaned preparation areas and equipment",
      "The authors read the results as widespread contamination of black- and gray-market cannabis with other illicit drugs: approximately 20% held cocaine, which most likely came from poorly cleaned preparation areas and equipment used to weigh and package the cannabis (illustrated by photos of clandestine processing areas from the Sheriff's Office); MDMA powder can contaminate the scales the same way."),
    A(N, "RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 3rd paragraph",
      "this sample might have been deliberately spiked with cocaine",
      "The authors calculate that at the median cocaine level, a typical portion of cannabis would give over two orders of magnitude less cocaine than the lowest observed effect level, assuming the cocaine is not destroyed, which would likely occur if the cannabis was smoked. One sample held 1.2% cocaine by weight, which the authors find difficult to explain by cross-contamination: it might have been deliberately spiked, and the amount from a typical portion would approach the biological effect level for cocaine, assuming the cocaine is not destroyed in consumption."),
    A(N, "RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 4th paragraph",
      "Assessing potential fentanyl contamination was one of the primary reasons for this research",
      "Assessing possible fentanyl contamination was one of the primary reasons for the study, but none was found. The authors suggest that fentanyl is typically pressed into pills, which local distributors need not weigh and which shed less mass than loose powders like cocaine; deliberate spiking with fentanyl might occur, but they cite an analysis of the National Forensic Laboratory Information System in which fentanyl and cannabinoids occurred together in about 0.2% of substance samples (second-hand).",
      role="qualifies"),
    A(N, "MATERIALS AND METHODS > Spike sample preparation, 1st paragraph; Table 1; RESULT AND DISCUSSION > Spike recovery, 1st paragraph",
      "The spike recovery trial was conducted on the most commonly detected compounds, namely cocaine",
      "The spike recovery trial, run after illicit drugs were first detected, used cocaine, MDMA and amphetamine (as a stand-in for methamphetamine) added to hemp flower: recoveries 79.8%, 77.5% and 71.1% (acceptable range 70% to 130%); blanks had no detectable analytes. The extraction was a generalist method designed for many kinds of analytes and not optimised for any; better recovery could be obtained with a method tuned to amine-containing drugs. Fentanyl was not part of the spike recovery trial.",
      role="qualifies"),
    A(N, "INTRODUCTION, 2nd paragraph",
      "No systematic study has examined the prevalence of fentanyl contamination in cannabis",
      "Background from the authors (cited, second-hand): rapid tests such as fentanyl test strips were not validated for plant materials and were unreliable for cannabis flower; unregulated cannabis is not routinely tested by law enforcement; there have only been individual case reports of fentanyl-laced cannabis exposure, and no systematic study had examined the prevalence of fentanyl contamination in US illicit cannabis.",
      role="qualifies"),
    A(N, "CONCLUSION, 1st paragraph; Abstract",
      "this study finds no evidence of widespread fentanyl contamination in illicit cannabis",
      "The authors call the study a pilot (Abstract) and conclude that intentional spiking of cannabis with illicit drugs appears rare, that cocaine spiking could pose a health risk to unsuspecting consumers, and that the study finds no evidence of widespread fentanyl contamination in illicit cannabis; further studies are needed to survey contaminants of black- and gray-market cannabis nationwide.",
      role="qualifies"),
    A(N, "FUNDING INFORMATION; CONFLICT OF INTEREST STATEMENT",
      "Funding provided by Arizona State University.",
      "Funded by Arizona State University; the authors declared no conflict of interest. The samples came from the Maricopa County Sheriff's Office and the US Postal Inspection Service, whom the authors thank."),
]

ADD = ("A laboratory pilot study read here tested the cannabis itself (Andersano et al., 2026; Journal of Forensic Sciences; "
       "funded by Arizona State University; no conflicts declared). One dried flower bud from each batch of cannabis seized "
       "from 21 November 2023 to 4 June 2024 was tested: 79 samples from 37 seizures by a drug task force of the Maricopa County "
       "Sheriff's Office in Arizona and 39 from 24 inspections by the US Postal Inspection Service in California and Arizona, 118 "
       "in all, black- or grey-market flower. Liquid chromatography with tandem mass spectrometry looked for 16 drugs, a standard "
       "workplace drug-test panel with fentanyl, LSD and psilocybin added. No sample contained fentanyl. 25 of 118 (21.2 in 100) "
       "contained another illegal drug, and only 3 of the 16 drugs were found: cocaine in 24 samples (20.3 in 100), "
       "methamphetamine in 4 (3.4 in 100) and MDMA in 1 (0.9 in 100), the methamphetamine and MDMA samples also holding cocaine; "
       "24 of the 25 came from the sheriff's seizures (27.8 in 100 of those samples) and 1 from the postal inspections (2.6 in 100). "
       "Cocaine levels ranged from 3.38 to 12,000 parts per million (median 133). The authors think most of the cocaine came from "
       "poorly cleaned areas and equipment where the cannabis was weighed and packed, and calculate that at the median level a "
       "person would take in over a hundred times less cocaine than the lowest level seen to have an effect, assuming none were "
       "destroyed by smoking (which they say would likely happen). One sample was 1.2 in 100 cocaine by weight, which they find "
       "hard to explain by contamination: it might have been spiked on purpose, and could approach a level with effects on the "
       "body, a possible health risk to people who did not know it was there. They conclude that intentional spiking appears rare. "
       "They suggest fentanyl may be missing because it usually comes pressed into pills, which are not weighed out like loose "
       "powders, and cite a national forensic-laboratory analysis in which fentanyl and cannabinoids occurred together in about "
       "0.2 in 100 samples (second-hand). Limits: a pilot of seized flower from two states, which may not reflect what people buy; "
       "one bud per batch; a general extraction method, not tuned to these drugs, which recovered 71 to 80 in 100 of the cocaine, "
       "MDMA and amphetamine added to plant samples in a test that did not include fentanyl. In their background the authors write "
       "that fentanyl test strips were not validated for plant material and were unreliable on cannabis flower, and that no "
       "systematic study had examined fentanyl in US illicit cannabis before theirs (second-hand). Certainty: very low. Status: single study.")

patch = [{
    "claim": "cl_can_fentanyl_laced",
    "expect": {"version": "0.3.2"},
    "replace": [["statement", "Certainty: very low. Status: single study.", ADD]],
    "set": {
        "plain": "Is weed being laced with fentanyl? In the one lab test of seized weed read here, no. Researchers tested 118 cannabis buds seized in Arizona and California in 2023 and 2024 for 16 drugs: none held fentanyl. But one in five held cocaine, mostly in tiny amounts that the authors think rubbed off dirty scales and benches where the weed was packed; one sample held so much cocaine that it may have been spiked on purpose, which could harm someone who did not know. A few held meth or MDMA. This was a small pilot of seized black-market flower from two states, and the lab's check of its method did not include fentanyl. Two US case reports describe fentanyl in men who said they used only cannabis; in neither was the cannabis tested, so the link rests on what the men said. Together, these cannot show how often weed holds fentanyl.",
        "population": "118 samples of black- or grey-market cannabis flower seized in Arizona and California, 2023 to 2024 (Andersano et al., 2026); and two adult men in the United States: a 50-year-old man in office-based opioid treatment at a Baltimore clinic, and a 31-year-old man brought to an emergency room in Springfield",
        "exposure": "Seized illicit cannabis flower, tested in a laboratory for 16 drugs; in the two case reports, cannabis bought outside regulated dispensaries, as reported by each man, not tested",
        "comparator": "None (laboratory testing and case reports); in the first case, the time before and after he changed where he bought cannabis",
        "outcome": "Fentanyl and other drugs found in the cannabis (laboratory study); fentanyl in urine or serum, and the second man's lung bleeding and recovery (case reports)",
        "magnitude": "Andersano et al. (2026): fentanyl in 0 of 118 seized samples; any of 16 drugs in 25 of 118 (21.2%): cocaine 24 (20.3%; 3.38 to 12,000 ppm, median 133), methamphetamine 4 (3.4%), MDMA 1 (0.9%). Hopwood et al. (2020): urine fentanyl positive at visits 4 to 7 after detoxification, negative from visit 8 after a change of cannabis source, sustained at least 6 months. Le et al. (2023): serum fentanyl 2.3 ng/mL, norfentanyl 1.45 ng/mL; urine screen positive only for marijuana. No frequency can be given for the US as a whole.",
        "grade.domains.risk_of_bias.note": "Two case reports in which the cannabis was not tested and the link rests on each man's account and timing (the first man had a recent history of using fentanyl sold as heroin); and one laboratory pilot of seized samples, one bud per batch, whose check of its method (spike recovery) did not include fentanyl.",
        "grade.domains.indirectness.note": "The question is how often cannabis people buy holds fentanyl; single cases cannot speak to frequency, and the laboratory pilot tested seized black- and grey-market flower from two US states only.",
        "grade.domains.imprecision.note": "No estimate of frequency is possible from two cases; 0 of 118 in the pilot cannot rule out rare contamination; counted under indirectness.",
        "grade.reasoning": "Two single case reports, neither testing the cannabis, and one laboratory pilot of 118 seized samples that found no fentanyl (but cocaine in one in five): very low, worded as insufficient evidence on how often cannabis holds fentanyl. The pilot found none, which argues against fentanyl being common in the seized flower it tested, but a sample of 118 from two states, with a method not checked for fentanyl recovery, cannot rule out rare cases. Status single study: one systematic test; the case reports do not test the cannabis and are not counted as replication. A retracted report on this question is not used.",
    },
    "evidence_add": ev3,
    "bump": "minor",
    "change": "Round v65 h35 (AI reader 1606, v65 writer): added Andersano et al. (2026), a laboratory pilot of 118 seized cannabis samples from Arizona and California (no fentanyl; cocaine in 20.3%, methamphetamine 3.4%, MDMA 0.9%; one sample possibly spiked with cocaine), read in full (PMC HTML); statement, plain, population, exposure, comparator, outcome, magnitude and grade notes updated; certainty (very low), relation and status unchanged.",
}]

# ---------------------------------------------------------------- lines and myth-or-fact cards
simple = {
    "claims": {
        "cl_opi_pharmacy_chain_dispensing": {
            "q": "Were pharmacies just innocent middlemen in the opioid crisis?",
            "topic": "Myths and facts", "myth_section": "m-opioids",
            "pages": ["prescription-opioids", "general"],
            "short": "Not at Walgreens, by papers from lawsuits: pharmacists reported managers pushing them to fill more opioids; in 2011 six Florida stores got 16 to 30 times an average pharmacy's oxycodone.",
            "but": "One chain, and only documents picked for lawsuits: they show what was done, not how common it was elsewhere or how many deaths followed.",
            "how": [
                "In 2010 a corporate email asked of Florida stores filling less oxycodone: \"Are we turning away good customers?\" Store managers' bonuses rose with prescriptions filled until a 2013 agreement with the DEA.",
                "The chain's Florida warehouse went from supplying 3 to 44 of the state's top 100 oxycodone buyers in three years; large orders kept shipping after a police chief wrote 16 letters about more than 120 arrests, and the DEA then suspended its licence to ship such drugs.",
                "OxyContin's maker paid for the chain's pharmacist training from 1997 to 2001 and, by its own email, got promotion rights in return.",
                "The authors say Walgreens did not drive the crisis alone: laws, prescribers and drug makers likely played parts too.",
            ],
            "how_src": [["chiu_2023"], ["chiu_2023"], ["chiu_2023"], ["chiu_2023"]],
            "rate": "Very low: one chain's documents, chosen for lawsuits and partly withheld, read by one team. They show what happened at some stores and offices, not how common it was or how much harm followed.",
        },
        "cl_gen_full_moon_overdose": {
            "q": "Do more people overdose on a full moon?",
            "topic": "Myths and facts", "myth_section": "m-stories",
            "pages": ["general"],
            "short": "No sign of it: of 25,577 adults admitted to intensive care after an overdose in Australia and New Zealand, full-moon days had just their expected share, and hospital deaths matched.",
            "but": "Only overdoses serious enough for intensive care, in two countries; the authors say it may not hold for milder overdoses.",
            "how": [
                "Full-moon days (the full moon and two days either side) are about 18 in 100 days; they had 17.3 in 100 of the admissions, a gap small enough to be chance.",
                "1.3 in 100 died in hospital either way; allowing for age, illness and other factors showed no clear link, in men or women.",
                "The one difference found: slightly fewer full-moon patients went home from hospital (79.6 against 81.2 in 100).",
                "The records did not say why people overdosed, whether on purpose, or how much they took.",
            ],
            "how_src": [["subramaniam_2025"], ["subramaniam_2025"], ["subramaniam_2025"], ["subramaniam_2025"]],
            "rate": "Low: one large, careful records study, with the same result in every check, but only of overdoses needing intensive care in two countries; records can hold coding errors.",
        },
        "cl_can_fentanyl_laced": {
            "q": "Is weed being laced with fentanyl?",
            "topic": "Myths and facts", "myth_section": "m-cannabis",
            "pages": ["cannabis", "fentanyl-and-analogues", "cocaine"],
            "short": "Not found in the one lab test read here: none of 118 seized US cannabis samples held fentanyl, but one in five held cocaine, mostly tiny amounts.",
            "but": "A small pilot of seized black-market flower from two states; it cannot rule out rare cases.",
            "how": [
                "Buds seized in Arizona and California in 2023 and 2024 were tested for 16 drugs; only cocaine, meth and MDMA turned up.",
                "The authors think most cocaine rubbed off dirty scales and benches where weed was packed; one sample held so much it may have been spiked, which could harm someone unaware.",
                "The lab's check of its method used cocaine, MDMA and amphetamine, not fentanyl.",
                "Two US case reports describe fentanyl in men who said they used only cannabis; in neither was the cannabis tested.",
            ],
            "how_src": [["andersano_2026"], ["andersano_2026"], ["andersano_2026"], ["hopwood_2020", "le_2023"]],
            "rate": "Very low: one small lab pilot of seized cannabis from two states, and two case reports that did not test the cannabis; together they cannot show how often weed holds fentanyl.",
        },
    },
    "tf": {
        "prescription-opioids": [
            {"claim": "cl_opi_pharmacy_chain_dispensing",
             "statement": "Walgreens papers released in lawsuits show a corporate email asking whether Florida stores filling less oxycodone were turning away good customers.",
             "answer": True,
             "why": "The 2010 email proposed looking into those stores. Store managers' bonuses also rose with prescriptions filled, until a 2013 agreement with the DEA."},
            {"claim": "cl_opi_pharmacy_chain_dispensing",
             "statement": "After a police chief warned Walgreens about oxycodone arrests, its Florida warehouse stopped shipping large oxycodone orders.",
             "answer": False,
             "why": "Large orders kept being shipped after 16 letters about more than 120 arrests. The DEA later suspended the warehouse's licence to ship such drugs."},
        ],
        "general": [
            {"claim": "cl_opi_pharmacy_chain_dispensing",
             "statement": "Walgreens pharmacists reported managers telling them that opioid prescriptions they had refused should have been filled.",
             "answer": True,
             "why": "Staff hotline reports from 2010 to 2018 describe this. They come from one chain's documents, picked for lawsuits."},
            {"claim": "cl_opi_pharmacy_chain_dispensing",
             "statement": "The Walgreens documents show the chain alone caused the US opioid crisis.",
             "answer": False,
             "why": "The authors say Walgreens did not drive the crisis alone. Laws, regulators, prescribers and opioid makers likely played parts too."},
            {"claim": "cl_gen_full_moon_overdose",
             "statement": "In Australia and New Zealand, more people were admitted to intensive care after an overdose around a full moon.",
             "answer": False,
             "why": "Full-moon days had about their expected share of 25,577 overdose admissions, 2018 to 2023. Hospital deaths were 1.3 in 100 either way."},
            {"claim": "cl_gen_full_moon_overdose",
             "statement": "Adults in intensive care after an overdose at full moon died in hospital about as often as those admitted on other days.",
             "answer": True,
             "why": "1.3 in 100 in both groups, in Australia and New Zealand. Only overdoses needing intensive care were studied."},
        ],
        "cannabis": [
            {"claim": "cl_can_fentanyl_laced",
             "statement": "In a lab test of 118 cannabis samples seized in Arizona and California in 2023 and 2024, none held fentanyl.",
             "answer": True,
             "why": "One in five held cocaine, a few meth or MDMA. It was a small pilot of seized black-market flower from two states."},
            {"claim": "cl_can_fentanyl_laced",
             "statement": "In the two reported US cases of fentanyl blamed on weed, lab tests confirmed fentanyl in the cannabis.",
             "answer": False,
             "why": "In both, fentanyl was found in the men, not in the cannabis, which was not tested."},
        ],
        "fentanyl-and-analogues": [
            {"claim": "cl_can_fentanyl_laced",
             "statement": "A lab test of seized illicit weed from Arizona and California found fentanyl in many samples.",
             "answer": False,
             "why": "None of 118 samples held fentanyl. The authors note fentanyl usually comes pressed into pills, which are not weighed out like powders."},
            {"claim": "cl_can_fentanyl_laced",
             "statement": "A man in opioid treatment stopped testing positive for fentanyl after he changed where he bought cannabis.",
             "answer": True,
             "why": "His tests were negative from the next visit on. The cannabis itself was not tested."},
        ],
        "cocaine": [
            {"claim": "cl_can_fentanyl_laced",
             "statement": "In seized illicit cannabis from Arizona and California, about one sample in five held cocaine.",
             "answer": True,
             "why": "Mostly tiny amounts, which the authors think rubbed off dirty scales and benches. One sample held enough that it may have been spiked."},
            {"claim": "cl_can_fentanyl_laced",
             "statement": "The cocaine found in seized cannabis from Arizona and California was mostly added on purpose.",
             "answer": False,
             "why": "The authors think most came from dirty scales and benches where cannabis is packed. Only one sample held enough to suggest spiking."},
        ],
    },
}

# ---------------------------------------------------------------- slim cards
def V(src):
    return {"status": "first-pass", "first_pass_by": WHO, "first_pass_on": DATE, "source_read": src}

card_chiu = {
    "id": "sc_chiu_2023", "substance": "prescription-opioids", "reference": "chiu_2023", "design": "qualitative",
    "design_detail": "Retrospective content analysis (modified grounded theory) of 630 Walgreens-related documents (46,345 pages) released in litigation, Opioids Industry Document Archive, 1997 to 2020; 21 directly relevant.",
    "can_establish": "What these litigation documents record about one chain's dispensing, distribution, pay incentives and drug-maker sponsorship.",
    "cannot_establish": "How common such practices were across pharmacies, or how many overdoses or deaths they caused.",
    "sample": {"n_total": 630, "recruitment": "Documents: three archive collections (Florida Walgreens, Ohio pharmacy, San Francisco Walgreens litigation).",
               "selection_effects": "Only documents relevant to lawsuits, about one company; likely incomplete, some redacted; Florida and Ohio dispensing data absent."},
    "exposure": {"measurement": "Documents read and coded by four PharmD students, at least two per document.", "polysubstance": "Not applicable."},
    "comparison": {"controls": "None; volumes compared with the average US pharmacy in 2011 as the documents give it.", "unmeasured_premorbid": "Not applicable."},
    "outcomes": {"instruments": "Thematic coding of documents.", "operationalization": "Practices judged to contribute to improper opioid dispensing.", "n_outcomes_tested": 4, "multiplicity_correction": "Not applicable (qualitative)."},
    "analysis": {"effect_sizes": "None (qualitative); counts quoted from DEA orders and internal data.", "preregistration": "none"},
    "interpretation_gap": {"results_show": "DEA findings, emails and hotline reports of unresolved red flags, pressure to fill, pay tied to prescriptions, very large shipments, and Purdue-sponsored training.",
                           "claimed": "Walgreens may have contributed to the early prescription opioid epidemic (Abstract); the Discussion says the factors 'likely worsened' it.", "gap_assessment": "minor"},
    "replication": {"status": "not-attempted", "where_it_stands": "The paper cites one earlier study of CVS testimony; no other study read here."},
    "funding": {"funder": "No specific grant.", "declared_conflicts": "None declared."},
    "what_would_settle_it": "Dispensing data across chains and independent pharmacies linked to local overdose trends, and documents not selected by litigation.",
    "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
        {"domain": "Sampling", "judgment": "high", "note": "Documents selected by litigation; one company; partly redacted."},
        {"domain": "Rigour of analysis", "judgment": "some-concerns", "note": "Two of four reviewers per document; agreement not reported."},
        {"domain": "Grounding of findings", "judgment": "low", "note": "Findings quoted from named documents and DEA orders."}],
        "overall": "high", "reasoning": "Sound as a record of what the documents say; weak as a picture of the industry."},
    "key_findings": [
        {"finding": "630 documents, 21 directly relevant; four factors (3, 10, 5, 4 documents).", "page": "PMC HTML", "locator": "Methods; Results, 1st and 2nd paragraphs"},
        {"finding": "DEA found six Florida stores consistently failed to ensure legitimate dispensing (2012-2013).", "page": "PMC HTML", "locator": "Table 1 and note"},
        {"finding": "2010 email: 'Are we turning away good customers?'; bonuses on 12-month prescription sales; 2013 DEA agreement excluded controlled drugs.", "page": "PMC HTML", "locator": "Results > Management pressure, 3rd and 4th paragraphs"},
        {"finding": "Jupiter: 3 then 44 of top 100 Florida oxycodone buyers; 2011 six pharmacies 1.19 to 2.21 million dosage units against about 73,000 average; DEA suspension.", "page": "PMC HTML", "locator": "Results > Distribution center activities, 2nd and 3rd paragraphs"},
        {"finding": "Purdue sponsored pharmacist training 1997-2001 for exclusive promotion rights.", "page": "PMC HTML", "locator": "Results > Pharmaceutical company sponsorship"},
        {"finding": "Limits: associations only; not singlehanded; litigation-selected, incomplete documents.", "page": "PMC HTML", "locator": "Discussion, 6th paragraph"}],
    "reporting_issues": [{"issue": "Store #03836's 2011 total is printed as '1406,000' dosage units.", "page": "PMC HTML"}],
    "verification": V(SRC["chiu_2023"]),
}

card_sub = {
    "id": "sc_subramaniam_2025", "substance": "general", "reference": "subramaniam_2025", "design": "registry",
    "design_detail": "Retrospective cohort from the ANZICS Adult Patient Database: 25,577 adults admitted to 172 ICUs after an overdose, 2018-2023; full moon day plus or minus 2 days against other days.",
    "can_establish": "Whether overdose admissions to intensive care, and hospital deaths among them, differed by moon phase in Australia and New Zealand.",
    "cannot_establish": "Anything about milder overdoses, deaths outside hospital, other countries, or why people overdosed.",
    "sample": {"n_total": 25577, "n_by_group": {"Full Moon Day (plus or minus 2 days)": 4426, "other days": 21151},
               "recruitment": "Registry: all eligible ICU overdose admissions (98% of adult ICUs in Australia, 67% in New Zealand).",
               "selection_effects": "Only overdoses admitted to intensive care; people refused ICU not recorded."},
    "exposure": {"measurement": "Admission date against the lunar calendar.", "polysubstance": "Overdose type only as prescription or non-prescription; quantities unknown."},
    "comparison": {"controls": "Admissions on other lunar days; expected calendar shares.", "unmeasured_premorbid": "Psychiatric history, triggers, intent not recorded."},
    "outcomes": {"instruments": "Registry records.", "operationalization": "Share of overdose admissions; hospital death.", "n_outcomes_tested": 2, "multiplicity_correction": "None."},
    "analysis": {"effect_sizes": "Observed 17.3% against expected 17.9% (P = 0.68); hospital death 1.3% against 1.3%; adjusted OR 1.10 (0.77-1.57).",
                 "covariates": "Age, sex, comorbidities, SOFA, hospital type, socioeconomic status, pandemic period, admission year and month.", "preregistration": "none"},
    "interpretation_gap": {"results_show": "No excess of ICU overdose admissions on full-moon days; no link with hospital death (wide interval).",
                           "claimed": "Reinforces that the full moon's influence on overdose admissions to the ICU is a myth (Conclusions).", "gap_assessment": "minor"},
    "replication": {"status": "not-attempted", "where_it_stands": "A 1980 five-hospital study is cited as also null; not read here."},
    "funding": {"funder": "No funding statement in the text read (open access via Monash University).", "declared_conflicts": "No statement in the text read."},
    "what_would_settle_it": "The same analysis in other national registries, including emergency visits and deaths before hospital.",
    "risk_of_bias": {"instrument": "ROBINS-E", "domains": [
        {"domain": "Confounding", "judgment": "low", "note": "Moon phase is not plausibly linked to patient traits; adjusted anyway."},
        {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Registry coding errors could not be assessed."},
        {"domain": "Selection of participants", "judgment": "some-concerns", "note": "Only ICU admissions; refusals not recorded."}],
        "overall": "some-concerns", "reasoning": "A large near-complete registry; scope limited to intensive care."},
    "key_findings": [
        {"finding": "25,577 patients; 4426 (17.3%) on Full Moon Day plus or minus 2 days against 17.9% expected; 864 (3.4%) on the day against 3.6%; P = 0.68.", "page": "PMC HTML", "locator": "Results > Patient demographics, 1st paragraph"},
        {"finding": "Hospital mortality 1.3% against 1.3% (P = 0.99); adjusted OR 1.10 (0.77-1.57).", "page": "PMC HTML", "locator": "Results > Hospital mortality; Tables 2 and 5"},
        {"finding": "Women adjusted OR 1.13 (0.67-1.91) in Table 3.", "page": "PMC HTML", "locator": "Table 3", "note": "The text prints 1.12 (0.66-1.90), P = 0.68."},
        {"finding": "Discharged home 79.6% against 81.2% (P = 0.030), the only difference.", "page": "PMC HTML", "locator": "Table 5"},
        {"finding": "Limits: registry, associations only, no intent or quantity, not generalisable to non-critically ill.", "page": "PMC HTML", "locator": "Discussion > Strengths and limitations"}],
    "reporting_issues": [
        {"issue": "The expected 17.9% is described as 'three of 28'; it is five of 28.", "page": "PMC HTML"},
        {"issue": "Women's OR in the text (1.12, 0.66-1.90) differs from Table 3 (1.13, 0.67-1.91).", "page": "PMC HTML"}],
    "verification": V(SRC["subramaniam_2025"]),
}

card_and = {
    "id": "sc_andersano_2026", "substance": "cannabis", "reference": "andersano_2026", "design": "cross-sectional",
    "design_detail": "Laboratory testing (LC-MS-MS, 16 drugs) of 118 dried cannabis flower samples seized in Arizona and California, November 2023 to June 2024.",
    "can_establish": "Which of 16 drugs were present in these seized samples, and at what levels.",
    "cannot_establish": "How often cannabis people buy elsewhere holds fentanyl or other drugs; how contamination happened.",
    "sample": {"n_total": 118, "n_by_group": {"Maricopa County Sheriff's Office": 79, "US Postal Inspection Service": 39},
               "recruitment": "Law enforcement seizures; one bud per batch, randomly pulled.",
               "selection_effects": "Seized black- and grey-market flower only; two states; seizures may not reflect retail supply."},
    "exposure": {"measurement": "LC-MS-MS against calibration standards for 16 drugs.", "polysubstance": "Co-occurrence reported (meth and MDMA samples also held cocaine)."},
    "comparison": {"controls": "None.", "unmeasured_premorbid": "Not applicable."},
    "outcomes": {"instruments": "Agilent 6495 LC-MS-MS.", "operationalization": "Detectable drug in a sample; concentration in ppm.", "n_outcomes_tested": 16, "multiplicity_correction": "Not applicable."},
    "analysis": {"effect_sizes": "Any drug 25/118 (21.2%); cocaine 20.3%, methamphetamine 3.4%, MDMA 0.9%; fentanyl 0/118.", "preregistration": "none",
                 "selective_reporting": "Spike recovery tested for cocaine, MDMA and amphetamine only, not fentanyl."},
    "interpretation_gap": {"results_show": "No fentanyl; cocaine in a fifth, mostly low levels, one sample at 1.2% by weight.",
                           "claimed": "Contamination largely from unkempt preparation areas; intentional spiking appears rare; evidence of polydrug preparation facilities (Abstract, Conclusion).", "gap_assessment": "minor"},
    "replication": {"status": "not-attempted", "where_it_stands": "Described by the authors as a pilot; no other systematic test read here."},
    "funding": {"funder": "Arizona State University.", "declared_conflicts": "None declared."},
    "what_would_settle_it": "Testing of cannabis bought by people in many places, with a method checked for fentanyl recovery.",
    "risk_of_bias": {"instrument": "JBI-prevalence", "domains": [
        {"domain": "Sample frame appropriate to the population", "judgment": "no", "note": "Seized samples, not purchases."},
        {"domain": "Valid methods for identifying the condition", "judgment": "partial-yes", "note": "LC-MS-MS; recovery checked for three drugs, not fentanyl."},
        {"domain": "Adequate sample size", "judgment": "no", "note": "118 samples, two states."}],
        "overall": "high", "reasoning": "A useful first test, but small and not representative of what people buy."},
    "key_findings": [
        {"finding": "79 samples from 37 Sheriff's seizures and 39 from 24 postal inspections; one bud per batch.", "page": "PMC HTML", "locator": "Methods > Cannabis acquisition and extraction"},
        {"finding": "Fentanyl in 0 of 118; any drug 25 (21.2%); cocaine 24 (20.3%), MAMP 4 (3.4%), MDMA 1 (0.9%); cocaine up to 12,000 ppm.", "page": "PMC HTML", "locator": "Results > Detections, 1st paragraph; Table 2"},
        {"finding": "Cocaine most likely from poorly cleaned areas and scales; one sample possibly spiked.", "page": "PMC HTML", "locator": "Results > Detections, 2nd and 3rd paragraphs"},
        {"finding": "Spike recovery: cocaine 79.8%, MDMA 77.5%, amphetamine 71.1%.", "page": "PMC HTML", "locator": "Table 1"}],
    "reporting_issues": [{"issue": "No limit of detection or recovery is given for fentanyl.", "page": "PMC HTML"}],
    "verification": V(SRC["andersano_2026"]),
}

def W(path, obj):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

W("data/claims/_incoming/v65_w1606.json", [claim1, claim2])
W("data/claims/_incoming/patch_v65_w1606.json", patch)
W("data/verification/v65/h35/w1606_simple.json", simple)
W("data/study-cards/_incoming/prescription-opioids/sc_chiu_2023.json", card_chiu)
W("data/study-cards/_incoming/general/sc_subramaniam_2025.json", card_sub)
W("data/study-cards/_incoming/cannabis/sc_andersano_2026.json", card_and)

# word counts of lines and cards
for cid, c in simple["claims"].items():
    print(cid, "q", len(c["q"].split()), "short", len(c["short"].split()), "rate", len(c["rate"].split()))
for pg, l in simple["tf"].items():
    for x in l:
        n = len(x["statement"].split())
        if n > 25: print("TF too long", pg, n)
print("done")
