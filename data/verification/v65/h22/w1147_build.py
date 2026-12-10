#!/usr/bin/env python3
"""Writer 1147 (batch h22): builds the patch for cl_opi_long_term_pain_relief and the new claim cl_opi_oxycontin_reformulation."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-10"
BY = "AI reader 1147 (v65 writer), from the PDF"
CH_SRC = "PDF PDFs/Prescription-opioids/chang_2017_jama_2017_16190.pdf (JAMA 2017;318(17):1661-1667, 7 PDF pages, read as prepared page text; Tables 2 to 4 checked on the page picture; PDF pages cited)"
CI_SRC = "PDF PDFs/Prescription-opioids/cicero_2015_jamapsychiatry_2014_3043.pdf (JAMA Psychiatry 2015;72(5):424-429, 6 PDF pages, read as prepared page text; PDF pages cited)"


def anc(ref, card, page, locator, locate, extracted, role, src, quote=None):
    a = {"reference": ref, "study_card": card, "page": page, "locator": locator, "locate": locate}
    if quote: a["quote"] = quote
    a.update({"extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D, "source_read": src})
    return a


cur = None
for c in json.load(open(ROOT / "data/claims/prescription-opioids.json", encoding="utf-8")):
    if c["id"] == "cl_opi_long_term_pain_relief": cur = c

ch = lambda *a, **k: anc("chang_2017b", "sc_chang_2017b", *a, src=CH_SRC, **k)
chang = [
    ch("PDF p. 1", "Abstract (Design, Settings, and Participants; Interventions; Main Outcomes and Measures; Results)",
       "included 416 patients aged 21 to 64 years with moderate to severe",
       "Randomized clinical trial at 2 urban EDs in the Bronx, New York; 416 patients aged 21 to 64 years with moderate to severe acute extremity pain, enrolled July 2015 to August 2016; 104 per group. Four oral combination analgesics: ibuprofen and acetaminophen; oxycodone and acetaminophen; hydrocodone and acetaminophen; codeine and acetaminophen. Primary outcome: between-group difference in decline in pain 2 hours after ingestion on an 11-point numerical rating scale (0 no pain, 10 worst possible pain); predefined minimum clinically important difference 1.3. Of 416 randomized, 411 analysed (mean age 37 years; 199 [48%] women; 247 [60%] Latino); baseline mean pain 8.7 (SD 1.3). At 2 hours pain decreased by 4.3 (95% CI 3.6 to 4.9) with ibuprofen and acetaminophen, 4.4 (3.7 to 5.0) with oxycodone, 3.5 (2.9 to 4.2) with hydrocodone and 3.9 (3.2 to 4.5) with codeine (P = .053). Largest difference 0.9 (99.2% CI -0.1 to 1.8), oxycodone against hydrocodone, less than 1.3. Adverse events were not assessed.",
       "supports"),
    ch("PDF p. 2", "Methods > Overview; Study Setting; Participant Selection",
       "report of any prior use of recreational narcotics",
       "Randomized double-blind trial in 2 EDs of the Montefiore Medical Center, Bronx. Adults aged 21 years through 64 years presenting with acute extremity pain (from the shoulder joint or hip joint outward) with a clinical indication for radiological imaging, judged by the attending physician. Excluded: past methadone use; chronic conditions requiring frequent pain management (sickle cell disease, fibromyalgia, any neuropathy); opioids within the past 24 hours; ibuprofen or acetaminophen within the past 8 hours; pregnancy; breastfeeding; peptic ulcer disease; any prior use of recreational narcotics; conditions affecting metabolism of the study drugs; interacting medicines.",
       "qualifies"),
    ch("PDF p. 3", "Randomization and Blinding; Outcome Measures; Analysis; Results, 1st paragraph",
       "Of the remaining 411, 48% were female, 60% were Latino, and 31% were black",
       "All patients received 3 identical opaque capsules prepared by a research pharmacist who had no role in dispensing. Minimum clinically important difference defined as 1.3 on the NRS. Intention-to-treat analysis; missing NRS data imputed; Bonferroni adjustment gave 99.2% CIs for pairwise comparisons. 416 randomized during 13 months from July 2015; 5 excluded for nonopioid analgesia within the past 8 hours; of the remaining 411, 48% female, 60% Latino, 31% black; baseline mean NRS 8.7 (SD 1.3), not different between groups.",
       "supports"),
    ch("PDF p. 4", "Figure (flow of patients); Table 1 (diagnosis); Results, 2nd and 3rd paragraphs",
       "Seventy-three patients (17.8%) received rescue analgesics within the 2-hour period",
       "Flow: 2302 assessed, 1886 excluded (843 with pain duration of 7 days or more), 416 randomized. Table 1 diagnosis by group: sprain or strain 63%, 64%, 57%, 65%; extremity fracture 21%, 22%, 20%, 23%. The overall test of no difference in change in pain to 2 hours was not statistically significant (P = .053); no significant difference at 1 hour (P = .13). None of the pairwise differences was statistically significant or met the 1.3 minimally clinically important difference. Seventy-three patients (17.8%) received rescue analgesics within the 2-hour period; distribution not significant.",
       "supports"),
    ch("PDF p. 5", "Table 3 and Table 4 (read on the page picture); Results text below them",
       "There were no clinically important or statistically significant differences in efficacy",
       "Table 3, between-group difference in mean change, baseline to 2 hours (99.2% CI; first minus second, positive favours the first): ibuprofen and acetaminophen against oxycodone and acetaminophen -0.1 (-1.0 to 0.8); against hydrocodone and acetaminophen 0.8 (-0.2 to 1.7); against codeine and acetaminophen 0.4 (-0.6 to 1.3); oxycodone against hydrocodone 0.9 (-0.1 to 1.8). Table 4, received rescue analgesic: 18 (17.8), 14 (13.5), 18 (17.5), 23 (22.3), P = .42. Post hoc analyses imputing pain scores for patients given rescue analgesics were nearly identical, with no clinically important or statistically significant differences; a post hoc subset with initial pain of 10 or a documented fracture gave similar results.",
       "supports"),
    ch("PDF p. 6", "Discussion, 1st and 4th paragraphs; Limitations, 1st to 4th",
       "First, the follow-up time was limited to 2 hours",
       "The authors: no clinically meaningful differences between the 4 analgesics; ibuprofen with acetaminophen an alternative to oral opioids for acute extremity pain in the ED; the WHO pain ladder distinctions are not supported for acute extremity pain. Limitations: follow-up limited to 2 hours; only one amount of each opioid was given, the equivalent of 1 tablet, though they may be dispensed as 1 or 2; approximately 18% received rescue analgesia, which may have driven results toward the null, though imputation showed no difference; adverse effect information was not collected.",
       "qualifies"),
]

old_open = "For long-term back pain or hip or knee osteoarthritis pain, opioids did not beat other pain medicines in a year-long randomized trial, and in shorter trials against dummy pills they helped by less than the change the reviewers count as important. "
new_open = ("For sudden pain from an arm or leg injury, one dose of ibuprofen with acetaminophen (paracetamol) eased pain as much as each of three opioid combinations in a randomized emergency-department trial; for long-term back pain or hip or knee osteoarthritis pain, opioids did not beat other pain medicines in a year-long randomized trial, and in shorter trials against dummy pills they helped by less than the change the reviewers count as important. "
            "Sudden pain: in a double-blind trial in two emergency departments of one medical centre in the Bronx, New York (Chang et al., 2017; July 2015 to August 2016), 416 adults aged 21 to 64 with moderate to severe pain from an arm or leg injury less than 7 days old, for which the doctor wanted imaging, were randomly given one dose, in identical capsules, of ibuprofen with acetaminophen, or of oxycodone, hydrocodone or codeine, each with acetaminophen; 411 were analysed (mean age 37; 48% women; 60% Latino and 31% Black; in each group 57% to 65% had a sprain or strain and 20% to 23% a fracture). "
            "Pain, 8.7 out of 10 on average at the start, fell over 2 hours by 4.3 points with ibuprofen and acetaminophen, 4.4 with oxycodone, 3.5 with hydrocodone and 3.9 with codeine (overall test P = .053). Ibuprofen and acetaminophen against oxycodone differed by 0.1 point in oxycodone's favour (99.2% confidence interval -1.0 to 0.8), and against hydrocodone by 0.8 (-0.2 to 1.7) and codeine by 0.4 (-0.6 to 1.3) in the non-opioid pair's favour; the largest gap between any two, 0.9 (oxycodone against hydrocodone), was below the 1.3 points the trial set beforehand as the smallest difference that matters. "
            "73 people (17.8%) were given extra pain medicine within the 2 hours (17.8% with the non-opioid pair; 13.5%, 17.5% and 22.3% with the opioids; not significantly different); allowing for this, and looking only at people with a fracture or pain of 10, gave the same result. "
            "Limits of that trial: one dose, pain followed for 2 hours only, side effects not recorded, only one amount of each medicine tested, people with a chronic pain condition, opioids in the past day or any past recreational use of narcotics left out, and one medical centre. "
            "Long-term pain: ")

plain = ("Are opioids the strongest painkillers? Not in these trials. In a US emergency department trial of 411 adults with a painful arm or leg injury, one dose of ibuprofen with paracetamol eased pain over two hours as much as each of three opioid painkillers taken with paracetamol: no gap between them reached the size the trial counted as important. That trial followed people for two hours only and did not record side effects. "
         "For long-term pain, a year-long US trial of 240 veterans with back pain or hip or knee arthritis pain found that people given opioids managed their daily activities no better than people given other pain medicines such as paracetamol or anti-inflammatories; their pain was slightly worse and they had more side effects. A review of 96 shorter trials found that opioids eased pain a little more than dummy pills, by less than the smallest change patients count as important, and about as much as other pain medicines, though those comparisons were few and small. No trial in the review lasted more than 6 months, and people with drug or mental health problems were mostly left out. Opioids did help some people; they were simply not stronger than the alternatives tested.")

g = cur["grade"]
patch = [{
    "claim": "cl_opi_long_term_pain_relief",
    "expect": {"version": "0.2.3"},
    "replace": [["statement", old_open, new_open]],
    "set": {
        "plain": plain,
        "population": "Chang et al. (2017): 411 adults aged 21 to 64 (mean age 37; 48% women; 60% Latino) with moderate to severe acute arm or leg pain needing imaging, in two Bronx emergency departments, without chronic pain conditions, recent opioid use or any past recreational narcotic use. " + cur["population"],
        "exposure": "Chang: one dose by mouth of oxycodone, hydrocodone or codeine, each with acetaminophen. " + cur["exposure"],
        "comparator": "Chang: one dose of ibuprofen with acetaminophen, double-blind. " + cur["comparator"],
        "outcome": "Decline in pain over 2 hours on a 0 to 10 scale, against a minimum clinically important difference of 1.3 (Chang); " + cur["outcome"],
        "magnitude": "Chang et al. (2017), decline in pain to 2 hours (95% CI): ibuprofen and acetaminophen 4.3 (3.6 to 4.9), oxycodone 4.4 (3.7 to 5.0), hydrocodone 3.5 (2.9 to 4.2), codeine 3.9 (3.2 to 4.5), overall P = .053; pairwise (99.2% CI): ibuprofen and acetaminophen against oxycodone -0.1 (-1.0 to 0.8), against hydrocodone 0.8 (-0.2 to 1.7), against codeine 0.4 (-0.6 to 1.3); largest, oxycodone against hydrocodone, 0.9 (-0.1 to 1.8); MCID 1.3; rescue analgesia 17.8%, 13.5%, 17.5%, 22.3%, P = .42. " + cur["magnitude"],
        "grade.domains.risk_of_bias.note": g["domains"]["risk_of_bias"]["note"] + " Chang: double-blind with identical capsules and intention-to-treat analysis; 17.8% were given rescue medicine, and imputing their scores gave nearly identical results.",
        "grade.domains.indirectness.note": "Rated as worded: sudden arm or leg injury pain over 2 hours after one dose in two Bronx emergency departments (Chang), back and hip or knee osteoarthritis pain over 12 months in veterans not on opioids (Krebs), and chronic noncancer pain over 1 to 6 months in trials that mostly excluded people with substance use or mental health conditions (Busse); the claim states these limits rather than extending them.",
        "grade.domains.imprecision.note": g["domains"]["imprecision"]["note"] + " Chang's pairwise intervals all exclude a 1.3-point advantage of any opioid over the non-opioid pair (editors' reading of Table 3).",
        "grade.reasoning": g["reasoning"] + " Round v65 h22: a double-blind emergency-department trial of sudden arm or leg pain (Chang et al., 2017) was added; it points the same way (no clinically important difference between ibuprofen with acetaminophen and three opioid combinations over 2 hours), so the rating stays moderate, and the question now covers sudden as well as long-term pain. Not used from it: the study amounts, side effects (not recorded), and anything beyond one dose and 2 hours.",
    },
    "evidence_add": chang,
    "bump": "minor",
    "change": "Round v65 h22, AI reader 1147 (v65 writer): question widened from long-term pain to painkillers in general; added Chang et al. (2017), a double-blind emergency-department trial of sudden arm or leg pain (6 new anchors, ai-located): statement, plain, population, exposure, comparator, outcome, magnitude and grade notes updated; rating unchanged (moderate).",
}]
json.dump(patch, open(ROOT / "data/claims/_incoming/patch_v65_w1147.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

ci = lambda *a, **k: anc("cicero_2015", "sc_cicero_2015", *a, src=CI_SRC, **k)
cic = [
    ci("PDF p. 1", "Abstract (Importance; Design, Setting, and Participants; Results)",
       "patients with a DSM-V diagnosis of opioid use disorder and primary drug of abuse",
       "An abuse-deterrent formulation of OxyContin was introduced in 2010. Survey study within the RADARS Survey of Key Informants' Patients program: patients with a DSM-V diagnosis of opioid use disorder whose primary drug was a prescription opioid or heroin (N = 10 784), at entry to 1 of 150 drug treatment programs in 48 states, completed an anonymous structured survey (January 1, 2009, through June 30, 2014); a subset (n = 244) was interviewed. Past-month OxyContin abuse fell from 45.1% (95% CI 41.2%-49.1%) in January to June 2009 to 26.0% (23.6%-28.4%) in July to December 2012 (P < .001), apparently owing to a migration to other opioids, particularly heroin; 25% to 30% persisted from 2012 to 2014 (January to June 2014, 26.7% [23.7%-29.6%]). Among 88 with experience of both formulations: 38 (43%) moved from nonoral routes to oral use; 30 (34%) defeated the formulation and continued inhaled or injected use; 20 (23%) used it orally throughout.",
       "supports"),
    ci("PDF p. 2", "Introduction, 2nd paragraph; Methods > Study Sample",
       "We attained an 82.0% response rate",
       "The 2010 reformulation makes crushing and solvent extraction difficult. Key informants at more than 150 treatment centres in 48 states recruited clients older than 18 years entering treatment with a primary diagnosis of opioid abuse by DSM-V criteria; anonymous paper survey with an 82.0% response rate; data analysed January 1, 2009, through June 30, 2014. The interview programme (RAPID), May 1 through June 30, 2014: an online survey with open-ended questions and e-mail follow-up; 244 of 439 treatment clients consented (response rate 55.6%). 82.3% of heroin users also had past-month abuse of prescription opioids.",
       "qualifies"),
    ci("PDF p. 3", "Table (demographics); Results > Impact of ADF and Residual Abuse; Route of Administration",
       "51 respondents (33.3%) indicated that the ADF had no effect on drug selection",
       "Of 244 interviewed, 153 (62.7%) reported any lifetime abuse of the original OxyContin. Asked whether the formulation change influenced the drugs they chose: 51 (33.3%) no effect, continued to abuse OxyContin; 51 (33.3%) replaced OxyContin with other drugs; 5 (3.3%) stopped abusing drugs altogether; 46 (30.1%) did not use OxyContin enough to change. Of Eighty-eight who used both formulations to get high: Thirty-eight (43%) switched from injecting or inhaling to swallowing; 30 (34%) defeated the formulation and continued to inject or inhale; 20 (23%) swallowed both. The demographic Table heads the survey column n = 11 782 (data analysed January 1, 2009, through May 1, 2014), against N = 10 784 in the text.",
       "supports"),
    ci("PDF p. 3", "Results > Transitions to Other Drugs",
       "26 of 37 with codable responses (70%) indicated heroin",
       "Of 51 who shifted drug choices, 26 of 37 with codable responses (70%) named heroin as the replacement; far fewer shifted to other prescription opioids; only 1 (2%) to a nonopioid drug (crack/cocaine). Past-month heroin use in the survey increased steadily and significantly over the 4 years after the reformulation (P < .001), with a greater rate of increase in the year after (11.0% increase in 2011) than from 2012 through 2014 (mean change per half-year, 2.5%).",
       "supports"),
    ci("PDF p. 4", "Results > Transitions to Other Drugs, continued; Figure 1 legend",
       "by far the most common response (17 of 26 [65%])",
       "Other than a slight increase in hydromorphone use, no other significant changes in any other opioid class. Of 26 who moved to heroin, 10 (38%) said the move was motivated by a desire for a more intense high given tolerance to prescription opioids; 17 (65%) said heroin was more readily available and cheaper. Figure 1: the reformulation was released in August 2010.",
       "supports"),
    ci("PDF p. 5", "Discussion, 1st to 3rd paragraphs and start of limitations",
       "may have hastened this transition in some individuals",
       "The authors: the reformulation reduced abuse of OxyContin, particularly in those who tampered with it to inject or inhale, but 25% to 30% of those entering treatment persisted in abusing the new formulation. They write that their data show heroin use increased among respondents as a direct result of the reformulation, but that the wider increase in heroin cannot be related solely to it: after a sharp rise in the year after (11.0%), heroin use kept rising (mean 2.5% per half-year from 2012 through 2014) even when OxyContin abuse levelled off, suggesting some independence, and that the reformulation may have hastened the transition to heroin in some individuals. Limitation: a treatment-based sample with unknown generalizability to people not seeking treatment or using recreationally.",
       "qualifies", quote="may have hastened this transition in some individuals"),
    ci("PDF p. 6", "Limitations, continued; Conflict of Interest Disclosures; Funding/Support",
       "which collects subscription fees from 14 pharmaceutical firms",
       "Further limitations: possible self-selection of the treatment centres that took part; only participants whose primary drug was an opioid; the interview sample was limited to people with an Internet connection and much smaller. Funding: the national survey was part of RADARS, funded through an unrestricted research grant from Denver Health and Hospital Authority, which collects subscription fees from 14 pharmaceutical firms; the first author serves as a consultant on the scientific advisory board of RADARS.",
       "qualifies"),
]

stmt = ("Among people entering treatment for opioid use disorder in the United States, misuse of OxyContin fell sharply after its maker released a version that is hard to crush or dissolve in August 2010, but few of the people it touched stopped using drugs: of 153 interviewed people who had misused the old pill, 5 said the change made them stop, a third said they switched to other drugs, mostly heroin by those who said which, and a third said they kept using OxyContin. "
        "In anonymous surveys of 10,784 people entering one of more than 150 treatment programmes in 48 states (Cicero & Ellis, 2015; January 2009 to June 2014; response rate 82.0%; all with a DSM-V diagnosis of opioid use disorder and a prescription opioid or heroin as their main drug), 45.1 in 100 said they had misused OxyContin in the past month in January to June 2009 (95% confidence interval 41.2 to 49.1), against 26.0 in 100 (23.6 to 28.4) in July to December 2012; it then levelled off at 25 to 30 in 100, with 26.7 (23.7 to 29.6) in January to June 2014. "
        "Past-month heroin use rose steadily and significantly over the same years, fastest in the year after the change (an increase of 11.0% in 2011, as printed), then by a mean 2.5% per half-year from 2012 to 2014, while OxyContin misuse stayed level; other opioids showed no significant change apart from a slight rise in hydromorphone. "
        "In May and June 2014, 244 of 439 treatment clients asked (55.6%) answered an online questionnaire with follow-up by e-mail; 153 had ever misused the original OxyContin. Asked whether the change affected which drugs they used to get high, 51 (33.3%) said they replaced OxyContin with other drugs, 51 (33.3%) that it made no difference and they kept using it, 46 (30.1%) that they had not used it enough for it to matter, and 5 (3.3%) that they stopped using drugs altogether. "
        "Of the 37 who switched and named what they switched to in a way that could be coded, 26 (70%) named heroin and 1 a non-opioid drug (crack or cocaine); of the 26 who named heroin, 17 (65%) said heroin was easier to get and cheaper, and 10 (38%) that they wanted a stronger high because they had grown used to prescription opioids. Of 88 who had used both versions to get high, 38 (43%) said they moved from injecting or snorting it to swallowing it, 30 (34%) that they got past the barrier and kept injecting or snorting, and 20 (23%) that they had always swallowed it. "
        "What the authors make of it: the new pill cut its own misuse, above all among people who injected or snorted it, but its effect had clear limits; they write that heroin use rose among their respondents as a direct result of the change, yet also that the wider rise in heroin cannot be put down to it alone, since heroin kept rising after OxyContin misuse levelled off, and that the change may have hastened a move to heroin in some people. "
        "The direction is the respondents' own account, not a measurement: surveys and self-reports show timing and people's stated reasons, not cause and effect. "
        "Limits: only people entering treatment with an opioid as their main drug, at programmes that chose to take part, so the findings may not apply to people not in treatment or who use opioids now and then; the interview group was small, needed internet access and answered at 55.6%; the reasons rest on 37 coded answers; the paper's table gives 11,782 survey respondents against 10,784 in its text; the survey system was paid for through a grant from Denver Health and Hospital Authority, which collects subscription fees from 14 pharmaceutical companies, and the first author advises it. "
        "How many people who use painkillers go on to heroin in general is covered by cl_opi_painkillers_to_heroin, and the three waves of US overdose deaths by cl_opi_three_waves. Certainty: very low. Status: single study.")

claim = {
    "id": "cl_opi_oxycontin_reformulation",
    "substance": "prescription-opioids",
    "section": 10,
    "statement": stmt,
    "plain": ("Did making OxyContin harder to crush push people to heroin? For some, by their own account. Among people entering US treatment for opioid use, past-month OxyContin misuse fell from 45 in 100 in early 2009 to 26 in 100 in late 2012, after a version that is hard to crush or dissolve came out in 2010, while heroin use rose. "
              "In interviews with 153 people who had misused the old pill, only 5 said the change made them stop using drugs. A third said they switched to other drugs, and most of those who said which named heroin, mainly because it was cheaper and easier to get. Another third kept using OxyContin, many by swallowing it or getting past the barrier. "
              "These are people in treatment describing their own choices: it shows a link and their reasons, not that the change caused the heroin rise, which the authors say had other drivers too."),
    "population": "Cicero & Ellis (2015): 10,784 people with a DSM-V diagnosis of opioid use disorder and a prescription opioid or heroin as main drug, entering more than 150 US treatment programmes in 48 states, January 2009 to June 2014; an interview subset of 244 (May to June 2014), 153 of whom had misused the original OxyContin",
    "exposure": "Release in August 2010 of an abuse-deterrent OxyContin, made hard to crush or dissolve",
    "comparator": "The same survey before the change (from January 2009); for the interviews, people's own account of before and after",
    "outcome": "Self-reported past-month misuse of OxyContin and heroin; self-reported effect of the change on drug choice, reasons for switching and route of use",
    "relation": "is-associated-with",
    "magnitude": "Past-month OxyContin misuse 45.1% (95% CI 41.2-49.1) January to June 2009, 26.0% (23.6-28.4) July to December 2012, 26.7% (23.7-29.6) January to June 2014; heroin rising (11.0% increase in 2011; mean 2.5% per half-year 2012-2014; P < .001 for trend). Interviews (n = 153): replaced OxyContin 51 (33.3%), continued 51 (33.3%), did not use enough 46 (30.1%), stopped all drugs 5 (3.3%); of 37 coded replacements, heroin 26 (70%); reasons among 26: cheaper and more available 17 (65%), more intense high 10 (38%). Of 88 using both versions: to swallowing 38 (43%), defeated the barrier 30 (34%), swallowed throughout 20 (23%).",
    "evidence": cic,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Self-reported use and recalled reasons; the interview subset answered at 55.6%, needed internet access and gave codable reasons in only 37 cases; no comparison group without the change, and heroin was already becoming cheaper and easier to get, so the timing cannot separate the reformulation from other causes; survey system funded through fees from pharmaceutical companies."},
            "inconsistency": {"levels": 0, "note": "One study; the survey trend and the interviews point the same way."},
            "indirectness": {"levels": 0, "note": "Rated as worded: people entering US treatment with an opioid as main drug, 2009 to 2014; the claim does not extend to everyone who uses opioids."},
            "imprecision": {"levels": 0, "note": "Survey figures rest on about 600 to 1,300 people per half-year; the interview shares rest on small numbers (153, 51, 37, 26), which the claim gives as counts."},
            "publication_bias": {"levels": 0},
            "large_effect": {"levels": 0},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "Observational surveys start low and are rated down one level for self-report, a small, self-selected interview subset and no comparison group, giving very low. Rated as worded: among people entering treatment, OxyContin misuse fell after the reformulation and levelled off; few of the people it affected said it made them stop; of those who switched and said to what, most named heroin, mainly for price and availability, by their own account. Not used: the authors' phrase that heroin rose as a direct result of the change (the design cannot show cause, and the authors themselves say heroin kept rising independently), and any claim about people not in treatment.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1147 (v65 writer), batch h22, from Cicero & Ellis (2015), read page by page from the prepared page text; anchors ai-located."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1147 (v65 writer)", "drafted_on": D},
}
json.dump([claim], open(ROOT / "data/claims/_incoming/v65_w1147.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
