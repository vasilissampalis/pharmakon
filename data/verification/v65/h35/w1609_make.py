#!/usr/bin/env python3
"""Writer 1609, batch h35: builds the three answers, their slim cards and plain lines. Run: python3 -I <this file> (from the repo root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
W = "AI reader 1609 (v65 writer)"
DAY = "2026-12-18"


def A(ref, locator, locate, extracted, role="supports", pmc=""):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": W + ", from the PMC full text", "located_on": DAY,
            "source_read": f"PMC full text {pmc} (open access; all sections, tables and notes in the PMC record)"}


def grade(rob_note, others, reasoning):
    d = {"risk_of_bias": {"levels": 1, "note": rob_note}}
    for k in ("inconsistency", "indirectness", "imprecision", "publication_bias"):
        d[k] = {"levels": 0, "note": others[k]}
    d["large_effect"] = {"levels": 0, "note": others.get("large_effect", "Not applicable.")}
    d["dose_response"] = {"levels": 0}
    d["plausible_confounding"] = {"levels": 0}
    return {"starting_level": "low", "domains": d, "certainty": "very-low", "reasoning": reasoning}


def claim(cid, sub, sec, statement, population, exposure, comparator, outcome, relation, magnitude, ev, gr, plain, ref):
    return {"id": cid, "substance": sub, "section": sec, "statement": statement, "population": population,
            "exposure": exposure, "comparator": comparator, "outcome": outcome, "relation": relation,
            "magnitude": magnitude, "evidence": ev, "grade": gr, "status": "single-study", "version": "0.1.0",
            "changelog": [{"version": "0.1.0", "date": DAY,
                           "change": f"New answer drafted from the PMC full text of {ref} by the v65 writer (batch h35)."}],
            "verification": {"status": "draft", "drafted_by": W, "drafted_on": DAY}, "plain": plain}


# ---------------------------------------------------------------- 1. kratom colours
H = "huisman_2023"; HP = "PMC10379209"
kev = [
    A(H, "Abstract", "Most of the survey respondents were customers of the same kratom vendor",
      "Anonymous online survey of 644 current kratom users comparing self-reported effects of and motives for using products sold as red, green and white strains; most respondents were customers of the same vendor, whose products had been analysed for alkaloid content by an independent laboratory. The authors suggest the reported differences might be disproportionally influenced by marketing narratives and anecdotal reports, and that blinded experiments could test whether they stem from a placebo effect or from other factors such as minor alkaloids and terpenes.", pmc=HP),
    A(H, "2. Materials and Methods > 2.2. Participants, 1st paragraph",
      "The survey URL was distributed as part of newsletters sent to clientele of Super Speciosa.",
      "Target population: people who use kratom regularly. Recruitment in collaboration with the vendor Super Speciosa, whose newsletters carried the survey link; no incentives; responses from 22 July 2022 to 12 September 2022, 644 in all; approved by the Ethics Review Committee of Psychology and Neuroscience of Maastricht University.", pmc=HP),
    A(H, "2. Materials and Methods > 2.4. Questionnaire Design > 2.4.2. Block 2: Kratom Strain Color, 1st paragraph",
      "The subsequent blocks of questions were repeated once, twice, or thrice",
      "Respondents said which colours they generally consume, and answered the later questions once for each colour they used (one, two or all three), so one person could rate more than one colour.", role="qualifies", pmc=HP),
    A(H, "3. Results > 3.4. Self-Reported Subjective Effects of Different Kratom Strains, 1st paragraph",
      "Out of the 39 VAS items, only six showed statistical significance",
      "Effects were rated on a visual slider from 0 to 100 for each colour used; of 39 items only six differed across colours in the omnibus ANOVA: better able to concentrate, more energetic, more stimulated, more constipated than usual, better able to stay up all night (each p < 0.01) and better able to fall asleep (p = 0.0364). Editors' count: 33 of the 39 items showed no significant difference.", pmc=HP),
    A(H, "3. Results > 3.4. Self-Reported Subjective Effects of Different Kratom Strains, 2nd paragraph",
      "revealed significant differences between kratom strains for the following drug effects",
      "Pairwise tests (named Tukey's here): concentration white 69.42, green 60.98, red 49.79 (green and white above red, white above green); energetic white 66.5, green 64.46, red 52.93 (green and white above red); stimulated white 62.61, green 52.94, red 48.79 (white above both); constipated more than usual red 39.39, white 41.74, green 26.45 (green below both); able to stay up all night white 41.14, green 26.45 as printed, red 18.43 (white above both). No pairwise result is given for falling asleep.", pmc=HP),
    A(H, "3. Results > 3.3. Between-Strain Comparison of Motivations, 1st and 3rd paragraphs",
      "red kratom users ranked it highest (position 3.83, SD = 2.54)",
      "Thirteen reasons ranked from 1 (most applicable) to 13, answers for red (N = 184), green (N = 288) and white (N = 131). 'To help you relax or sleep': red 3.83, green 5.15, white 6.06. 'To help concentrate on work or study': white 5.30, green 5.72, red 6.97. 'To improve mood or feel less sadness/depression': green 5.28, white 5.45, red 6.34.", pmc=HP),
    A(H, "3. Results > 3.5. Certificates of Analyses (COAs), 1st paragraph",
      "the products did not differ significantly from one another in terms of their mitragynine",
      "Santé Laboratories, independent of Super Speciosa, analysed the vendor's products by LC-MS-QTOF for mitragynine, paynantheine, speciogynine and speciociliatine and total alkaloid content. Six products: White Maeng Da, Red Maeng Da, Green Bali, White Thai, Green Maeng Da and Red Bali (two of each colour, editors' count). One-way ANOVA: no significant difference in mitragynine (p = 0.362), paynantheine (p = 0.917), speciogynine (0.803), speciociliatine (p = 0.762) or total alkaloid content (0.500). Editors' note: 7-hydroxymitragynine is not among the compounds listed.", pmc=HP),
    A(H, "4. Discussion, 5th paragraph",
      "It is possible that the observed differences were caused by a placebo or expectancy effect",
      "The authors write that the differences in self-reported effects seem unlikely to be explained by alkaloid content and may come from a placebo or expectancy effect induced by marketing information or hearsay; alternatively they may be pharmacologically real, explained by alkaloids not measured or other constituents such as terpenes, or by differences between people in how kratom's compounds are metabolised, which has not been evaluated.", role="qualifies", pmc=HP),
    A(H, "4. Discussion, 6th paragraph (and 2nd paragraph)",
      "most respondents of this survey were clientele of the same online kratom vendor",
      "The authors name as limits that most respondents were customers of one online vendor (American-based, 2nd paragraph), which likely impairs generalisability to other vendors and products, and that the sample was mostly working, middle-aged, White, American people with some post-secondary education, lacking ethnic and national diversity.", role="qualifies", pmc=HP),
    A(H, "3. Results > 3.1. General Demographic Information, 2nd paragraph",
      "the survey population was overwhelmingly Caucasian (86.40%) and American (85.98%)",
      "Respondents were 86.40% Caucasian and 85.98% American; 64.00% employed for wages.", role="qualifies", pmc=HP),
    A(H, "1. Introduction, 1st paragraph",
      "no distinction is made between kratom strains of different colors",
      "The authors write, citing another source (their reference 7), that in kratom's native Southeast Asia no distinction is made between strains of different colours, nor are they advertised as having distinct effects (second-hand).", role="qualifies", pmc=HP),
    A(H, "5. Conclusions, 1st paragraph",
      "Controlled, double-blind clinical studies comparing the effects of well characterized kratom strains",
      "The authors conclude that user expectations and marketing claims may influence the experience of different colours, that minor alkaloids or non-alkaloid substances cannot be excluded as an explanation, and that controlled, double-blind studies of well characterised strains are needed.", role="qualifies", pmc=HP),
    A(H, "Acknowledgments; Funding",
      "we thank Santé Laboratories for providing us with the Certificates of Analysis (COAs)",
      "The authors thank Santé Laboratories for providing the certificates of analysis and Super Speciosa and other website hosts for helping distribute the survey; the research received no external funding.", role="qualifies", pmc=HP),
]
kst = ("In 644 people who use kratom (Mitragyna speciosa, a Southeast Asian plant) who answered an anonymous online survey from July to September 2022, most of them customers of one US online vendor, Super Speciosa, who received the link in its newsletters (Huisman et al., 2023, International Journal of Environmental Research and Public Health; no external funding; the vendor helped spread the survey and an independent laboratory, Santé Laboratories, provided its analyses of the vendor's products), the effects people reported for kratom sold as red, green and white 'strains' differed in the way the colours are marketed, while the laboratory found no significant difference between the colours in the compounds it measured. "
       "On 0 to 100 scales, white was rated highest for being better able to concentrate (mean 69.42, against 60.98 for green and 49.79 for red), for feeling stimulated (62.61, against 52.94 and 48.79) and for being able to stay up all night (41.14, against 26.45 for green as printed and 18.43 for red), and white and green were rated more energising than red (66.5 and 64.46, against 52.93). Red and white were rated more constipating than green (39.39 and 41.74, against 26.45). "
       "Only 6 of the 39 effects asked about differed between the colours (the sixth, being better able to fall asleep, with no pairwise result given); the other 33 showed no significant difference (editors' count). "
       "Reasons for use followed the same lines: 'to help you relax or sleep' was ranked highest for red (mean rank 3.83 of 13, against 5.15 for green and 6.06 for white) and 'to help concentrate on work or study' highest for white (5.30, against 5.72 for green and 6.97 for red), from 184 answers about red, 288 about green and 131 about white. "
       "The laboratory's certificates for six of the vendor's products, two of each colour (editors' count), showed no significant difference in mitragynine (p = 0.362), paynantheine (0.917), speciogynine (0.803), speciociliatine (0.762) or total alkaloid content (0.500); 7-hydroxymitragynine is not among the compounds listed (editors' note). "
       "The authors suggest that the reported differences may be shaped by expectations from marketing and hearsay, a placebo or expectancy effect, but name other explanations they could not test: compounds not measured, such as minor alkaloids or terpenes, and differences in how people's bodies process kratom. They write, citing another source, that in Southeast Asia, where kratom grows, colours are not told apart or sold as having different effects. "
       "Limits: one vendor's customers and products, so the results may not apply to other vendors; mostly White (86.40%) and American (85.98%) respondents; every effect was self-reported and recalled, without blinding, by people who chose which colours they buy, and one person could rate more than one colour, which the paper does not say how its comparisons handled (editors' note); the chemistry rests on six products and four named alkaloids, so 'no significant difference' cannot rule out real differences. The authors call for controlled, double-blind studies. "
       "This answer leans on the site's answer on who uses kratom and why, and does not repeat it. Certainty: very low. Status: single study.")
kplain = ("Kratom sellers in the West say red kratom calms you, while white and green give energy. In an online survey of 644 people who use kratom, mostly buyers from one US shop, people did describe the colours that way: white felt the most stimulating and red the least, and red was more often used to relax or sleep. But when an independent lab tested six of that shop's products, two of each colour, it found no clear difference between the colours in the four main compounds it measured. The researchers think marketing and expectations may shape what people feel, though compounds the lab did not measure, or differences between people's bodies, could also play a part. On 33 of the 39 effects asked about, people reported no clear difference between colours at all. Red and white were rated as more constipating than green. This is one shop's customers, remembering effects without any blind test, and six products are too few to rule out real differences, so it is a hint, not proof.")
kcl = claim("cl_kra_strain_colours", "kratom", 5, kst,
            "644 people who use kratom (anonymous online survey, July to September 2022), most of them customers of one US online vendor; mostly White and American adults; answers about red (184), green (288) and white (131) products",
            "Kratom products sold as white or green 'strains'",
            "Kratom products sold as red (and each colour against the others)",
            "Self-reported effects on 0 to 100 scales and ranked reasons for use; alkaloid content of six of the vendor's products measured by an independent laboratory",
            "describes",
            "Effects (0 to 100, means): concentration white 69.42, green 60.98, red 49.79; energetic 66.5, 64.46, 52.93; stimulated 62.61, 52.94, 48.79; stay up all night 41.14, 26.45 (as printed), 18.43; constipated red 39.39, white 41.74, green 26.45. 6 of 39 effects differed (33 did not, editors' count). Alkaloids in 6 products (two per colour): no significant difference, mitragynine p = 0.362, paynantheine 0.917, speciogynine 0.803, speciociliatine 0.762, total 0.500.",
            kev,
            grade("One vendor's customers recruited through its newsletter; effects self-reported and recalled, unblinded, by people who chose their colours and know the marketing; the same person could rate several colours with no stated handling; only six products and four alkaloids analysed.",
                  {"inconsistency": "One study.", "indirectness": "Rated as worded: one vendor's products and customers, as the answer says.",
                   "imprecision": "The 'no significant difference' in alkaloids rests on six products, which the answer states plainly; not rated down twice since very low is the floor.",
                   "publication_bias": "Not assessable for one study."},
                  "Observational evidence starts low; rated down once for risk of bias (self-report from one vendor's customers, no blinding, six products tested): very low. The answer says people reported differences and the laboratory found none it could detect; it does not say the colours are the same."),
            kplain, "Huisman et al. (2023)")

# ---------------------------------------------------------------- 2. GHB taper
B = "beurmanjer_2020"; BP = "PMC7275016"
gev = [
    A(B, "Methods > Participants, 1st paragraph",
      "Participants for pharmaceutical GHB tapering were selected from a historical sample (n = 229)",
      "Adults (over 18) with GHB dependence (DSM-IV-TR) with an indication for inpatient detoxification; people unable to complete the questionnaires or with a severe acute psychiatric condition needing immediate care (e.g. delirium, mania, psychosis or suicidal tendencies) were excluded. Benzodiazepine group: 42 admitted to the psychiatric ward of the Sint-Erasmus Hospital (Antwerp, Belgium) between October 2015 and May 2018. GHB group: drawn from a historical sample of 229 recruited between March 2011 and December 2012 at six Dutch addiction treatment centres; people outside the Belgian group's ranges of age, months of daily GHB use and daily amount before admission were excluded, and 42 were drawn at random.", pmc=BP),
    A(B, "Introduction, 4th paragraph; Methods > Study Design, 1st paragraph",
      "In Belgium, physicians cannot prescribe pharmaceutical GHB for GHB withdrawal",
      "Multicentre non-randomised indirect comparison of two treatments-as-usual: in Belgium physicians cannot prescribe pharmaceutical GHB for GHB withdrawal and benzodiazepine tapering is the standard of care; in the Netherlands tapering with pharmaceutical GHB is the preferred option, and its off-label use for GHB detoxification was approved by the Dutch Health Care Inspection and is now the standard there. No earlier study had compared the two methods.", pmc=BP),
    A(B, "Results > Patient Characteristics, 1st paragraph; Table 1",
      "The groups did not differ on demographic and GHB use characteristics.",
      "84 patients analysed, 42 per group; the groups did not differ on demographic and GHB use characteristics: men 29 (69.0%) and 31 (73.8%), mean age 30.5 and 28.7 years (benzodiazepine and GHB groups). All used several substances in the 30 days before admission, most often nicotine, stimulants and alcohol, with no difference between groups.", pmc=BP),
    A(B, "Results > Subjective Withdrawal Symptoms, 1st paragraph; Methods > Measurements > Withdrawal Symptoms, 1st paragraph",
      "Patients in the pharmaceutical GHB group had lower SOS scores",
      "Self-rated withdrawal (Subjective Withdrawal Scale, 33 items scored 0 to 4) fell over time in both groups and was lower with pharmaceutical GHB: mean 15.90 (SD 13.83) against 36.50 (SD 21.08) with benzodiazepines (main effect of group F(1,1688) = 42.336, p < 0.001), over the first 7 days; results did not differ when all 11 days of GHB tapering were included. Editors' calculation: the GHB group's mean is about 44% of the benzodiazepine group's.", pmc=BP),
    A(B, "Results > Objective Withdrawal Symptoms, 1st paragraph",
      "Patients in the pharmaceutical GHB group showed a lower severity of withdrawal symptoms",
      "Staff-rated withdrawal (Objective Withdrawal Scale) fell over time in both groups and was lower with pharmaceutical GHB: mean 3.72 (SD 2.56) against 8.05 (SD 4.68) (F(1,102) = 39.2, p < 0.001); the pattern over time differed, mainly through a rise on day 3 in the benzodiazepine group. Editors' calculation: about 46% of the benzodiazepine group's mean.", pmc=BP),
    A(B, "Results > Craving, 1st paragraph",
      "No differences in craving scores were found between BZD and GHB tapering.",
      "Craving (0 to 10 scale) fell over time in both groups, with no difference between benzodiazepine and GHB tapering.", pmc=BP),
    A(B, "Results > Adverse Events, 1st paragraph",
      "Two patients receiving BZD tapering were transferred to the intensive care unit",
      "Adverse events: 29% (n = 12) with benzodiazepines against 5% (n = 2) with pharmaceutical GHB (χ2(1) = 8.5714, p = 0.003), mostly delirium: 21% (n = 9) against 2% (n = 1) (p = 0.007). Two patients on benzodiazepines were transferred to intensive care after developing delirium, both with severe agitation. Other adverse events in the benzodiazepine group: latent suicidal thoughts, severe nightmares and memory problems.", pmc=BP),
    A(B, "Discussion, 3rd and 4th paragraphs",
      "Tapering with BZDs took on average 7 days and tapering with GHB took 11 days.",
      "Benzodiazepines were started when blood pressure or heart rate rose (symptom-triggered), while pharmaceutical GHB was given on a fixed schedule from the start, and the authors say this difference may have contributed to the difference in withdrawal; benzodiazepine tapering took on average 7 days and GHB tapering 11, so GHB detoxification was more gradual, which may also be linked to fewer withdrawal symptoms and adverse events.", role="qualifies", pmc=BP),
    A(B, "Discussion, 5th paragraph",
      "This is a demanding procedure for both the patient and staff.",
      "Tapering with GHB needs frequent doses through the day and often the night, which the authors call demanding for patients and staff. The Belgian sample used less GHB than commonly reported in the Netherlands, and the authors say the findings may underestimate the benefit of pharmaceutical GHB in people with more severe dependence.", role="qualifies", pmc=BP),
    A(B, "Discussion, 6th paragraph",
      "patients have to continue to use a substance that they are trying to quit",
      "With pharmaceutical GHB, people keep taking the substance they are trying to stop, which might reinforce use; craving did not differ between groups, and whether the method affects relapse after detoxification remains to be studied.", role="qualifies", pmc=BP),
    A(B, "Discussion, 8th paragraph",
      "pharmaceutical GHB is more expensive than BZDs",
      "The authors suggest benzodiazepines may be enough for people with relatively low GHB use and pharmaceutical GHB preferable for high use (a hypothesis for future research), and note that pharmaceutical GHB is more expensive.", role="qualifies", pmc=BP),
    A(B, "Discussion, 10th paragraph",
      "there is a risk for selection bias and procedural confounding, respectively",
      "Named limits: exploratory non-randomised design, each treatment in a different country and institution, so selection bias and procedural confounding cannot be fully ruled out, though the groups were matched and similar on key variables, both Dutch-speaking, and given no extra psychotherapy; delirium was judged from clinical observation in discharge summaries rather than a structured scale.", role="qualifies", pmc=BP),
    A(B, "Introduction, 1st paragraph",
      "Adverse events during withdrawal include hypertensive crisis, severe agitation, delirium and epileptic seizures",
      "Background, cited from other sources (second-hand): GHB has a very narrow margin between wanted effects and overdose, often temporary coma, and an overdose can be fatal, especially with other substances; GHB withdrawal often comes on fast and progresses swiftly, and its complications include hypertensive crisis, severe agitation, delirium and epileptic seizures.", role="qualifies", pmc=BP),
]
gst = ("In adults with GHB dependence admitted to hospital for detoxification, 42 treated in a Belgian psychiatric ward from 2015 to 2018 by tapering with benzodiazepines (diazepam, a sedative medicine), and 42 matched people drawn from 229 treated at six Dutch addiction centres in 2011 and 2012 by tapering with pharmaceutical GHB (GHB made as a medicine, its doses lowered step by step under medical care) (Beurmanjer et al., 2020, CNS Drugs; a non-randomised comparison of each country's usual treatment, since Belgian doctors cannot prescribe pharmaceutical GHB for withdrawal while in the Netherlands it is the standard, approved off-label by the Dutch Health Care Inspection), withdrawal was much milder and serious complications rarer with pharmaceutical GHB. "
       "The groups were matched on age, months of daily GHB use and daily amount used before admission, and did not differ on these or on sex (69.0% and 73.8% men) or other drug use. Over the first 7 days, self-rated withdrawal averaged 15.90 (SD 13.83) with GHB against 36.50 (21.08) with benzodiazepines, and staff-rated withdrawal 3.72 (2.56) against 8.05 (4.68), both clearly different (p < 0.001), each less than half (editors' calculation). Craving fell in both groups and did not differ. "
       "Adverse events affected 2 of 42 (5%) with GHB against 12 of 42 (29%) with benzodiazepines (p = 0.003), mostly delirium (a state of severe confusion): 1 (2%) against 9 (21%) (p = 0.007). Two people on benzodiazepines were moved to intensive care after delirium with severe agitation; the others' adverse events included latent suicidal thoughts, severe nightmares and memory problems. "
       "Limits named by the authors: not randomised, each treatment given in a different country, institution and period, so selection bias and confounding by procedure cannot be ruled out; benzodiazepines were given when blood pressure or heart rate rose, while GHB was given on a fixed schedule from the start, and benzodiazepine tapering lasted 7 days on average against 11 for GHB, either of which may explain part of the gap; delirium was judged from clinical notes, not a structured scale; relapse after leaving hospital was not studied. "
       "The Belgian group used less GHB than is usual in the Dutch treatment population, and the authors say the benefit may be larger in people with heavier dependence. Taking GHB to come off GHB means continuing the substance one is trying to stop, which might reinforce use, though craving was no higher; the method is demanding for patients and staff, with doses day and night, and pharmaceutical GHB costs more. "
       "This was treatment in hospital under medical care; the paper says nothing about stopping GHB outside such care. Its introduction notes, citing other sources, that GHB withdrawal often comes on fast and can bring hypertensive crisis, severe agitation, delirium and seizures, and that a GHB overdose can be fatal, especially with other substances (second-hand). "
       "This answer leans on the site's answer on GHB withdrawal and does not repeat it. Certainty: very low. Status: single study.")
gplain = ("Giving GHB to someone trying to come off GHB sounds backwards. But in hospital detox, the Dutch way of doing it, lowering doses of medical GHB step by step under medical care, went with a much milder withdrawal than the Belgian way, using benzodiazepines (sedative medicines such as diazepam). In a study comparing 42 people treated each way, matched on age and on how long and how much they had used GHB, withdrawal scores were less than half as high with medical GHB, both as people rated them and as nurses saw them. Serious problems were far rarer: 1 of 42 developed delirium (severe confusion), against 9 of 42 on benzodiazepines, two of whom went to intensive care. Craving was no stronger with GHB. This was not a trial: the two groups were treated in different countries, hospitals and years, on different schedules, so part of the gap may come from those differences rather than the medicine. It was hospital treatment under medical care; GHB withdrawal can turn severe fast.")
gcl = claim("cl_ghb_taper_with_ghb", "ghb-gbl", 12, gst,
            "84 adults with GHB dependence admitted for inpatient detoxification: 42 in a Belgian psychiatric ward (2015 to 2018) and 42 matched people from a historical sample of 229 in six Dutch addiction treatment centres (2011 to 2012)",
            "Tapering with pharmaceutical GHB in hospital (Netherlands), on average 11 days",
            "Tapering with benzodiazepines, mainly diazepam, in hospital (Belgium), on average 7 days",
            "Self-rated and staff-rated withdrawal and craving over the first 7 days; adverse events, including delirium, during detoxification",
            "is-associated-with",
            "Subjective Withdrawal Scale mean 15.90 (SD 13.83) GHB vs 36.50 (21.08) benzodiazepines; Objective Withdrawal Scale 3.72 (2.56) vs 8.05 (4.68); both p < 0.001. Craving: no difference. Adverse events 2/42 (5%) vs 12/42 (29%), p = 0.003; delirium 1 (2%) vs 9 (21%), p = 0.007; two transfers to intensive care, both in the benzodiazepine group.",
            gev,
            grade("Not randomised; each treatment in a different country, institution and period, with a historical matched sample; different start rules (fixed schedule against symptom-triggered) and lengths (11 against 7 days); delirium judged from clinical notes; outcome raters knew the treatment.",
                  {"inconsistency": "One study.", "indirectness": "Rated as worded: hospital detoxification in two countries' usual treatment.",
                   "imprecision": "84 people; the differences in withdrawal and adverse events are clear of no difference, but the delirium counts are small (1 and 9).",
                   "publication_bias": "Not assessable for one study.",
                   "large_effect": "The difference in delirium is large, but with serious risk of bias and small counts it does not warrant rating up."},
                  "Observational evidence starts low; rated down once for risk of bias (non-random, two countries and periods, different schedules): very low. The answer says 'went with', never that the medicine caused the difference."),
            gplain, "Beurmanjer et al. (2020)")

# ---------------------------------------------------------------- 3. supervised consumption sites and house prices
S = "schaefer_2024"; SP = "PMC11214419"
sev = [
    A(S, "Abstract, Background", "Opponents argued the sites would attract people who use drugs and reduce local real estate",
      "In 2017 three brick and mortar supervised consumption sites opened in Montreal, Canada; opponents argued they would attract people who use drugs and reduce local real estate prices.", pmc=SP),
    A(S, "Methods > Study design, 1st and 2nd paragraphs; Methods > Statistical analysis, 3rd paragraph",
      "We used a multiple-interventions interrupted times series study design with segmented regression",
      "Multiple-interventions interrupted time series with segmented regression (hedonic price model, semi-log form, estimates as percentage differences in closing price), with COVID-19 measures as a third interruption; sales of homes within 200 m of the three sites between 1 January 2014 and 31 December 2021. Sales near men's homeless shelters were considered as controls but their price trends before June 2017 and neighbourhood demographics were too different.", pmc=SP),
    A(S, "Results, 1st paragraph; Table 1",
      "there were 505 homes sold within 200 m of any SCS",
      "505 homes sold within 200 m of any site from January 2014 to December 2021; 4 (0.8%) were flips. Before June 2017 (87 sales, Table 1) the mean closing price was $275,819, homes averaged 1.83 bedrooms and 88.22 m2; in Table 1, 'Gentrified in 2016' has a mean of 0.26 and 'Gentrifiable in 2006' 0.40.", pmc=SP),
    A(S, "Results, 2nd paragraph; Table 2, Model 1",
      "incurred an immediate shock following the opening of the first two sites in June",
      "Primary model (home features, neighbourhood attributes, spatio-temporal price lag): within 200 m, an immediate drop after the first two sites opened in June 2017 (level effect −10.5%, 95% CI −19.1% to −1.1%), no immediate change after the third in November 2017 (2.4%, −10.4% to 17.0%); prices rose faster month to month than in the period before, after June (trend 1.1%, 0.7% to 1.6%) and after November (0.9%, 0.4% to 1.5%). After COVID-19 measures: no level effect (−0.3%) but a downturn in trend (−0.9%).", pmc=SP),
    A(S, "Results, 2nd paragraph; Table 2, Model 2",
      "When we replaced neighbourhood demographic covariates with site-specific dummy variables, we observed once more",
      "Model with a marker for each site in place of neighbourhood data: drop after June 2017 (level −9.6%, 95% CI −15.0% to −3.8%), no effect after November (4.9%, −7.3% to 18.6%); faster monthly rise after June (0.9%, 0.6% to 1.2%) and November (0.9%, 0.5% to 1.3%).", pmc=SP),
    A(S, "Results > Sensitivity analysis, 1st paragraph",
      "we observed similar patterns in price trends but immediate price shocks weakened",
      "Within 500 m, with neighbourhood data: no level effects (June −3.2%, 95% CI −8.1% to 2.0%; November 6.2%, −1.1% to 14.0%), trend effects persisted (June 0.9%, November 0.7%). Within 1000 m: no level effect (June 1.6%, −0.9% to 4.1%; November 0.7%, −2.6% to 4.1%), weaker trend effects (0.3% each). With site markers: within 500 m the June drop persisted (−7.0%, −11.0% to −2.8%; November 6.4%, −0.6% to 11.4%) with trends 1.0% and 0.8%; within 1000 m level effects were muted (June −2.3%, −4.7% to 0.1%; November 3.1%, −0.2% to 6.6%) and trends 0.3% and 0.2%.", pmc=SP),
    A(S, "Discussion, 2nd paragraph",
      "we also observed positive price trends sufficient to close the price gap within nine months",
      "The authors read the drop after the first two sites (which include the largest site, in the densest neighbourhoods) as a penalty similar to the 5 to 7% another study found after the first site in Victoria, Australia (second-hand), and write that the positive price trends were sufficient to close the price gap within nine months; they suggest the rise may reflect effects of sites on local crime and public nuisance summarised in a review (a suggestion, not measured here).", role="qualifies", pmc=SP),
    A(S, "Discussion, 5th paragraph",
      "only 237 (46.9%) were successfully linked with census tract and gentrification data",
      "Named limits: only 237 of 505 sales (46.9%) linked with census and gentrification data, so neighbourhood adjustment covers a subset (hence the site-marker model); no control neighbourhoods matched well enough, so the areas' own earlier trends served as controls; too few sales to analyse within 100 m; sales records from other cities could not be obtained, which may limit generalisability; the authors can only postulate why prices rose faster afterwards, noting that elsewhere sites have been shown to improve local surroundings through less public drug use and drug-related litter.", role="qualifies", pmc=SP),
    A(S, "Discussion, 6th paragraph",
      "more research is needed to understand the mechanisms behind this effect",
      "The authors conclude that sites can have a negative immediate effect on local residential prices that may correct over time, and that more research is needed on the mechanisms, on whether this is unique to Montreal, and on whether the later price trends last.", role="qualifies", pmc=SP),
    A(S, "Author disclosures, 'Role of funding source' (2nd statement); Declaration of Competing Interest",
      "This study was supported by an Insights Development Grant from the Social Sciences",
      "Funded by an Insights Development Grant from the Social Sciences and Humanities Research Council of Canada to the senior author (DP), who holds a Tier 2 Canada Research Chair in the Economics of Harm Reduction; the funders had no role in the study; the authors declare no competing interests.", role="qualifies", pmc=SP),
]
sst = ("In Montreal, Canada, where three supervised consumption sites (places where people use drugs they bring, under the watch of trained staff) opened in 2017, two in June and one in November, the prices of 505 homes sold within 200 m of the sites from 2014 to 2021 dipped right after the first two opened and then rose faster each month than before (Schaefer & Panagiotoglou, 2024, Drug and Alcohol Dependence Reports; interrupted time series with hedonic price models adjusting for home features, neighbourhood data and nearby sale prices, and for COVID-19 measures; funded by the Social Sciences and Humanities Research Council of Canada; the senior author holds a Canada Research Chair in the Economics of Harm Reduction; no competing interests declared). "
       "After the first two sites opened, prices of homes sold within 200 m dropped by 10.5% (95% CI 19.1% to 1.1% lower) and then rose about 1.1% a month faster than before (0.7% to 1.6%); after the third site there was no clear immediate change (+2.4%, −10.4% to +17.0%) and prices again rose faster (0.9% a month, 0.4% to 1.5%). A second model using a marker for each site in place of neighbourhood data gave the same pattern (−9.6%, −15.0% to −3.8%, then 0.9% a month faster). The authors write that the faster rise was enough to close the price gap within nine months. Before June 2017 the mean closing price was $275,819. "
       "Farther away the dip weakened: within 500 m, no clear drop in the model with neighbourhood data (−3.2%, −8.1% to +2.0%) but a smaller one in the site-marker model (−7.0%, −11.0% to −2.8%); within 1,000 m, no clear drop in either model, with smaller faster rises (0.2% to 0.3% a month). After COVID-19 measures, the monthly trend turned down. The authors compare the dip with a 5% to 7% fall another study reported after Victoria, Australia's first site (second-hand). "
       "Limits named by the authors: one city; no comparison neighbourhoods (sales near homeless shelters were too different), so the areas' own earlier trends served as the comparison; only 237 of the 505 sales (46.9%) could be linked to neighbourhood and gentrification data; too few sales to look within 100 m; and they can only postulate why prices rose faster, suggesting effects on public drug use and litter seen elsewhere. The estimates are model results for homes that sold, not measured values of every home. "
       "This answer leans on the site's answer on crime around supervised consumption sites and does not repeat it. Certainty: very low. Status: single study.")
splain = ("A common fear is that a supervised consumption site, a place where people use drugs they bring under the watch of trained staff, will sink house prices nearby. In Montreal, where three sites opened in 2017, researchers looked at 505 home sales within 200 metres from 2014 to 2021. The dip was real but short: prices of homes sold fell about 10% right after the first two sites opened. Then prices rose faster each month than before, and by the authors' reading closed the gap within about nine months. The third site brought no clear dip. Farther out the dip faded: at 1,000 metres there was no clear drop at all, and at 500 metres one of two models still showed a smaller one. This is one city, with no comparison neighbourhoods, and only about half the sales could be matched to neighbourhood data, so it cannot say why prices rose, or whether the same would happen elsewhere.")
scl = claim("cl_opi_sis_house_prices", "heroin", 11, sst,
            "505 homes sold within 200 m of Montreal's three supervised consumption sites, 1 January 2014 to 31 December 2021; 500 m and 1,000 m radii in sensitivity analyses",
            "Opening of the first two supervised consumption sites (June 2017) and the third (November 2017)",
            "The same areas' price level and trend before each opening (no comparison neighbourhoods)",
            "Closing prices of homes sold: immediate change in level and change in monthly trend",
            "is-associated-with",
            "Within 200 m, primary model: June 2017 level −10.5% (95% CI −19.1% to −1.1%), trend +1.1% a month (0.7% to 1.6%); November 2017 level +2.4% (−10.4% to 17.0%), trend +0.9% (0.4% to 1.5%). Site-marker model: June −9.6% (−15.0% to −3.8%), trend +0.9% (0.6% to 1.2%). 500 m: −3.2% (−8.1% to 2.0%) or −7.0% (−11.0% to −2.8%) by model; 1,000 m: 1.6% (−0.9% to 4.1%) or −2.3% (−4.7% to 0.1%).",
            sev,
            grade("No comparison neighbourhoods (before-and-after in the same areas, with other changes possible at the same time); neighbourhood data linked for only 46.9% of sales; model estimates for homes that sold.",
                  {"inconsistency": "One study; the immediate drop differs by site and by radius, as the answer states.",
                   "indirectness": "Rated as worded: one city, sale prices of homes that sold.",
                   "imprecision": "Intervals for the June drop are wide (−19.1% to −1.1%) but exclude no change; the third site's interval is wide and is stated as no clear change.",
                   "publication_bias": "Not assessable for one study."},
                  "Observational evidence starts low; rated down once for risk of bias (no comparison areas, half the sales without neighbourhood data): very low. The answer says prices dipped and then rose faster after the openings, never that the sites caused either."),
            splain, "Schaefer & Panagiotoglou (2024)")

claims = [kcl, gcl, scl]
(ROOT / "data/claims/_incoming/v65_w1609.json").write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
    "cl_kra_strain_colours": {
        "q": "Do red, green and white kratom really feel different?",
        "pages": ["kratom"],
        "short": "Maybe not by chemistry: a lab found no clear difference in four main compounds across one shop's red, green and white kratom, yet 644 people reported different effects.",
        "but": "Only six products, two of each colour, were tested for four compounds, and others such as minor alkaloids were not measured, so real differences cannot be ruled out.",
        "how": ["People rated white as the most stimulating and red the least, the way sellers advertise them; red was more often used to relax or sleep.",
                "On 33 of the 39 effects asked about, people reported no clear difference between the colours.",
                "Red and white were rated as more constipating than green.",
                "Most people were buyers from one US shop, remembering effects without a blind test, so expectations could not be told apart from the plant."],
        "how_src": [[H], [H], [H], [H]],
        "rate": "Very low: one survey of one shop's customers, effects remembered and never tested blind, and lab results for only six products.",
        "topic": "Myths and facts", "myth_section": "m-everyday"},
    "cl_ghb_taper_with_ghb": {
        "q": "Would doctors ever use GHB to help someone come off GHB?",
        "pages": ["ghb-gbl", "benzodiazepines"],
        "short": "Yes, in Dutch hospitals: in one study, 1 of 42 people slowly taken off medical GHB developed delirium, against 9 of 42 given benzodiazepines in Belgium.",
        "but": "Not a trial: the two groups were treated in different countries, years and hospitals on different schedules, so those differences, not only the medicine, may explain the gap.",
        "how": ["Withdrawal scores were less than half as high with medical GHB, both as people rated them and as nurses observed them.",
                "Craving was no stronger in the GHB group, though relapse after leaving hospital was not studied.",
                "Two people on benzodiazepines went to intensive care after delirium with severe agitation.",
                "This was hospital treatment under medical care; Belgian doctors cannot prescribe medical GHB for withdrawal, and it costs more."],
        "how_src": [[B], [B], [B], [B]],
        "rate": "Very low: one comparison of 84 people, not randomised, with each treatment given in a different country, period and hospital.",
        "topic": "Myths and facts", "myth_section": "m-addiction"},
    "cl_opi_sis_house_prices": {
        "q": "Do supervised injection sites drag down house prices nearby?",
        "pages": ["heroin", "general"],
        "short": "Only briefly, in Montreal: prices of homes sold within 200 metres dipped about 10% after two sites opened, then rose faster each month than before.",
        "but": "The dip was real; by the authors' reading prices caught up within about nine months, but this is one city with no comparison neighbourhoods.",
        "how": ["The third site, opened later in 2017, brought no clear dip, and prices rose faster after it too.",
                "At 1,000 metres no clear dip showed; at 500 metres one of two models still showed a smaller one.",
                "Only about half the sales could be matched to neighbourhood data, and homes within 100 metres were too few to study.",
                "Why prices rose faster is not known; the authors only suggest reasons, such as less drug use in public seen elsewhere."],
        "how_src": [[S], [S], [S], [S]],
        "rate": "Very low: one study in one city, comparing prices before and after the openings in the same streets, with no comparison neighbourhoods.",
        "topic": "Myths and facts", "myth_section": "m-policy"},
},
    "tf": {
        "kratom": [
            {"claim": "cl_kra_strain_colours", "statement": "Lab tests of one US shop's red, green and white kratom found clear differences between the colours in their main compounds.",
             "answer": False, "why": "An independent lab found no significant difference in four main compounds across six products, two of each colour. Compounds it did not measure could still differ."},
            {"claim": "cl_kra_strain_colours", "statement": "In a survey of 644 people who use kratom, white kratom was rated the most stimulating and red the least.",
             "answer": True, "why": "Their ratings matched how sellers advertise the colours. The researchers think expectations may shape this, but no blind test was done."},
        ],
        "ghb-gbl": [
            {"claim": "cl_ghb_taper_with_ghb", "statement": "In a study of hospital detox, people taken off GHB with medical GHB had milder withdrawal than people given benzodiazepines.",
             "answer": True, "why": "Withdrawal scores were less than half as high. The groups were treated in different countries, so it was not a trial."},
            {"claim": "cl_ghb_taper_with_ghb", "statement": "In a hospital study, people taken off GHB with medical GHB reported stronger craving than people given benzodiazepines.",
             "answer": False, "why": "Craving did not differ between the two groups. Relapse after leaving hospital was not studied."},
        ],
        "benzodiazepines": [
            {"claim": "cl_ghb_taper_with_ghb", "statement": "In a study of hospital GHB detox, delirium was rarer with benzodiazepines than with medical GHB.",
             "answer": False, "why": "Delirium came in 9 of 42 people given benzodiazepines, against 1 of 42 given medical GHB. The study was not randomised."},
            {"claim": "cl_ghb_taper_with_ghb", "statement": "Two people given benzodiazepines during GHB detox in a Belgian hospital went to intensive care after delirium.",
             "answer": True, "why": "Both had severe agitation. In the matched Dutch group given medical GHB, 1 of 42 developed delirium."},
        ],
        "heroin": [
            {"claim": "cl_opi_sis_house_prices", "statement": "In Montreal, prices of homes sold near new supervised sites for using drugs such as heroin dipped at first, then rose faster than before.",
             "answer": True, "why": "Within 200 metres prices fell about 10% after two sites opened, then rose faster each month. By the authors' reading the gap closed within about nine months."},
            {"claim": "cl_opi_sis_house_prices", "statement": "A Montreal study found that homes near supervised sites for using drugs such as heroin kept losing value for years.",
             "answer": False, "why": "The dip after two sites opened was followed by faster price rises each month. The third site brought no clear dip."},
        ],
        "general": [
            {"claim": "cl_opi_sis_house_prices", "statement": "When Montreal's first two supervised consumption sites opened, prices of homes sold within 200 metres dropped about 10%.",
             "answer": True, "why": "The drop came right after the openings. Prices then rose faster each month than before."},
            {"claim": "cl_opi_sis_house_prices", "statement": "In a Montreal study, homes sold within 1,000 metres of supervised consumption sites showed a clear price drop when the sites opened.",
             "answer": False, "why": "At 1,000 metres no clear immediate drop showed in either model. Prices rose a little faster afterwards."},
        ],
    }}
(ROOT / "data/verification/v65/h35/w1609_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, n, recruit, sel, expo, poly, ctrl, unm, instr, oper, nout, mult, eff, cov,
         interp, funder, coi, settle, rob, kf, pmc):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot,
            "sample": {"n_total": n, "recruitment": recruit, "selection_effects": sel},
            "exposure": {"measurement": expo, "polysubstance": poly},
            "comparison": {"controls": ctrl, "unmeasured_premorbid": unm},
            "outcomes": {"instruments": instr, "operationalization": oper, "n_outcomes_tested": nout, "multiplicity_correction": mult},
            "analysis": {"effect_sizes": eff, "covariates": cov, "preregistration": "none"},
            "interpretation_gap": interp, "replication": {"status": "not-attempted"},
            "funding": {"funder": funder, "declared_conflicts": coi}, "what_would_settle_it": settle,
            "risk_of_bias": rob, "key_findings": kf,
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": DAY,
                             "source_read": f"PMC full text {pmc} (open access; all sections, tables and notes)."}}


cards = {
    ("kratom", H): card(H, "kratom", "survey",
        "Anonymous online survey (July to September 2022) of people who use kratom, mostly one US vendor's customers, plus the vendor's independent laboratory certificates for six products.",
        "Whether people report different effects for kratom sold as red, green and white, and whether that vendor's products differ in four measured alkaloids.",
        "Whether the colours truly differ in effect (no blinding, self-report); other vendors' products; unmeasured compounds.",
        644, "Link in the newsletters of the vendor Super Speciosa; no incentives (2.2. Participants).",
        "Self-selected customers of one vendor, mostly White and American; people chose which colours they use.",
        "Self-reported colour(s) generally used; each block answered once per colour.", "Smoking, alcohol and medicines asked about; not used in the comparisons.",
        "Each colour against the others; the same person could rate several colours.", "Expectations from marketing; amounts and products used.",
        "39 effects on 0 to 100 visual analogue scales; 13 reasons ranked; laboratory certificates (LC-MS-QTOF).",
        "Mean rating per effect per colour; mean rank per reason; alkaloid content per product.", 52,
        "Post-hoc correction named (Bonferroni in Methods, Tukey's in Results); none across the 39 omnibus tests.",
        "Concentration white 69.42, green 60.98, red 49.79; 6 of 39 effects differed; alkaloids p = 0.362 to 0.917 across six products.",
        "None.",
        {"results_show": "Reported effects and reasons differed by colour in line with marketing on 6 of 39 effects; six products showed no significant alkaloid difference.",
         "claimed": "Reported differences might be disproportionally influenced by marketing narratives; minor alkaloids or terpenes not excluded.",
         "gap_assessment": "minor"},
        "No external funding; Santé Laboratories provided the certificates and the vendor helped distribute the survey (Acknowledgments).",
        "No competing-interests statement found in the PMC text read.",
        "A blinded, controlled study giving people red, green and white kratom of known composition from several vendors.",
        {"instrument": "ROBINS-E", "domains": [
            {"domain": "Selection of participants into the study", "judgment": "high", "note": "One vendor's newsletter readers."},
            {"domain": "Measurement of the outcome", "judgment": "high", "note": "Recalled, unblinded self-report by people who know the marketing."},
            {"domain": "Measurement of the exposure", "judgment": "some-concerns", "note": "Only six products and four alkaloids analysed."}],
         "overall": "high", "reasoning": "Self-selected, unblinded self-report; chemistry from six products."},
        [{"finding": "6 of 39 effects differed by colour; white rated most stimulating and concentrating, red least; red and white more constipating than green.", "page": "PMC HTML", "locator": "3. Results > 3.4, 1st and 2nd paragraphs"},
         {"finding": "Red ranked highest for relaxing or sleep, white for concentration (184, 288, 131 answers).", "page": "PMC HTML", "locator": "3. Results > 3.3, 1st and 3rd paragraphs"},
         {"finding": "No significant difference in mitragynine, paynantheine, speciogynine, speciociliatine or total alkaloids across six products.", "page": "PMC HTML", "locator": "3. Results > 3.5, 1st paragraph"}], HP),
    ("ghb-gbl", B): card(B, "ghb-gbl", "prospective-cohort",
        "Multicentre non-randomised indirect comparison of two treatments-as-usual: Belgian inpatients tapered with benzodiazepines (2015 to 2018) against a matched historical Dutch sample tapered with pharmaceutical GHB (2011 to 2012).",
        "Whether withdrawal, craving and adverse events differed between the two hospital tapering methods as used in each country.",
        "That the medicine itself, rather than country, period, schedule or length, caused the difference; relapse after detoxification.",
        84, "Belgian psychiatric ward admissions (42); 42 drawn at random from 229 Dutch patients within the Belgian ranges of age and GHB use (Methods > Participants).",
        "People with severe acute psychiatric conditions at entry excluded; historical comparison group.",
        "Treatment-as-usual by country: diazepam (or lorazepam) symptom-triggered, about 7 days; pharmaceutical GHB on a fixed schedule, about 11 days.",
        "All used several substances in the past 30 days, no difference between groups (Table 1).",
        "Benzodiazepine tapering in Belgium.", "Institution and period differences; severity beyond matched variables.",
        "Subjective and Objective Withdrawal Scales; craving visual analogue scale (0 to 10); adverse events from discharge questionnaires and summaries.",
        "Daily averages over the first 7 days; adverse events during detoxification.", 4, "None.",
        "SWS 15.90 vs 36.50; OWS 3.72 vs 8.05 (p < 0.001); adverse events 5% vs 29% (p = 0.003); delirium 2% vs 21% (p = 0.007).",
        "Matching on age, months of daily GHB use and daily amount; linear mixed models with day and method.",
        {"results_show": "Milder withdrawal and fewer adverse events with pharmaceutical GHB; no difference in craving.",
         "claimed": "Pharmaceutical GHB tapering could be considered, with potentially less severe withdrawal and fewer complications; both treatments were assessed in separate countries.",
         "gap_assessment": "minor"},
        "Dutch Ministry of Health, Welfare and Sport (funding note in the PMC record).",
        "No competing-interests statement found in the PMC text read.",
        "A randomised trial of the two tapering methods in one service (the authors say this may be hard for ethical and practical reasons), with relapse follow-up.",
        {"instrument": "ROBINS-I", "domains": [
            {"domain": "Bias due to confounding", "judgment": "serious", "note": "Country, institution and period coincide with the treatment."},
            {"domain": "Bias in selection of participants into the study", "judgment": "moderate", "note": "Historical matched sample."},
            {"domain": "Bias due to deviations from intended interventions", "judgment": "moderate", "note": "Different start rules and lengths of tapering."},
            {"domain": "Bias in measurement of outcomes", "judgment": "moderate", "note": "Unblinded staff ratings; delirium from clinical notes."}],
         "overall": "serious", "reasoning": "Treatment fully confounded with country and period."},
        [{"finding": "Withdrawal lower with pharmaceutical GHB: SWS 15.90 vs 36.50; OWS 3.72 vs 8.05.", "page": "PMC HTML", "locator": "Results > Subjective and Objective Withdrawal Symptoms, 1st paragraphs"},
         {"finding": "No difference in craving.", "page": "PMC HTML", "locator": "Results > Craving, 1st paragraph"},
         {"finding": "Adverse events 2 vs 12; delirium 1 vs 9; two intensive care transfers in the benzodiazepine group.", "page": "PMC HTML", "locator": "Results > Adverse Events, 1st paragraph"}], BP),
    ("heroin", S): card(S, "heroin", "retrospective-cohort",
        "Multiple-interventions interrupted time series with hedonic price models and a spatio-temporal price lag, home sales within 200 m (sensitivity 500 m, 1000 m) of Montreal's three supervised consumption sites, 2014 to 2021.",
        "Whether prices of homes sold near the sites changed in level or trend after the openings, against the same areas' earlier trend.",
        "Causation (no comparison areas); values of homes not sold; other cities; why prices changed.",
        505, "Centris records of residential sales within 200 m of the sites (Methods > Study design).",
        "Sales with missing data or under $20,000 removed; only 237 linked to census data.",
        "Sale date before or after June 2017 and November 2017 openings; COVID-19 measures.", "Not applicable.",
        "The same areas' pre-opening trends; shelters rejected as controls.", "Other neighbourhood changes at the same time; gentrification partly adjusted.",
        "Closing prices (log), home features, census tract data, gentrification indicators.",
        "Level and monthly trend change in closing price after each opening.", 2, "None.",
        "June 2017 level −10.5% (−19.1% to −1.1%), trend +1.1%/month; November level +2.4% (−10.4% to 17.0%), trend +0.9%/month.",
        "Home features, neighbourhood demographics or site markers, spatio-temporal price lag, COVID-19 period.",
        {"results_show": "An immediate drop after the first two openings within 200 m, faster monthly rises after each opening.",
         "claimed": "Homes near sites may experience a price shock with evidence of recovery in the months that follow.",
         "gap_assessment": "minor"},
        "Social Sciences and Humanities Research Council of Canada; senior author holds a Canada Research Chair in the Economics of Harm Reduction (Author disclosures).",
        "None declared.",
        "Price studies in several cities with comparison neighbourhoods and assessed values of all homes.",
        {"instrument": "ROBINS-I", "domains": [
            {"domain": "Bias due to confounding", "judgment": "serious", "note": "No comparison areas; neighbourhood data for 46.9% of sales."},
            {"domain": "Bias in measurement of outcomes", "judgment": "low", "note": "Recorded sale prices."},
            {"domain": "Bias in selection of the reported result", "judgment": "moderate", "note": "Several models and radii; results differ by model at 500 m."}],
         "overall": "serious", "reasoning": "Before-and-after in the same areas without comparison neighbourhoods."},
        [{"finding": "June 2017 drop −10.5% then +1.1%/month; no November drop; site-marker model −9.6%.", "page": "PMC HTML", "locator": "Results, 2nd paragraph; Table 2"},
         {"finding": "500 m and 1000 m: dips weakened, trends persisted.", "page": "PMC HTML", "locator": "Results > Sensitivity analysis, 1st paragraph"},
         {"finding": "Only 237 of 505 sales linked to census data; no control neighbourhoods.", "page": "PMC HTML", "locator": "Discussion, 5th paragraph"}], SP),
}
for (folder, ref), c in cards.items():
    p = ROOT / f"data/study-cards/_incoming/{folder}/sc_{ref}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
