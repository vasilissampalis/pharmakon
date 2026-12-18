#!/usr/bin/env python3
"""Writer 1554, batch h34: builds data/claims/_incoming/v65_w1554.json, the slim cards and w1554_simple.json.
Run from the repository root: python3 -I data/verification/v65/h34/w1554_make.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
W = "AI reader 1554 (v65 writer)"
SRC = "PMC full text (PubMed Central HTML, fetched into the h34 scratch folder), read in full; figures not available as text"


def a(ref, locator, locate, extracted, role="supports", quote=None):
    e = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate}
    if quote:
        e["quote"] = quote
    e.update({"extracted": extracted, "role": role, "anchor_status": "ai-located",
              "located_by": W + ", from the PDF", "located_on": D, "source_read": SRC})
    return e


def grade(start, rob, inc, ind, imp, certainty, reasoning):
    return {"starting_level": start, "domains": {
        "risk_of_bias": {"levels": rob[0], "note": rob[1]},
        "inconsistency": {"levels": inc[0], "note": inc[1]},
        "indirectness": {"levels": ind[0], "note": ind[1]},
        "imprecision": {"levels": imp[0], "note": imp[1]},
        "publication_bias": {"levels": 0},
        "large_effect": {"levels": 0, "note": "Not upgraded."},
        "dose_response": {"levels": 0},
        "plausible_confounding": {"levels": 0}},
        "certainty": certainty, "reasoning": reasoning}


VER = {"status": "draft", "drafted_by": W, "drafted_on": D}

# ---------------------------------------------------------------- myth 1: MDMA and methamphetamine, closeness
M = "molla_2023"
c1 = {
 "id": "cl_mdma_meth_connection",
 "substance": "mdma",
 "section": 5,
 "statement": (
  "In two separate placebo-controlled laboratory studies at the University of Chicago (Molla et al., 2023, Scientific Reports), "
  "healthy volunteers aged 18 to 35, most in their twenties, with at least some college and low-to-moderate past drug use, took a "
  "capsule on two days, the drug on one and a dummy pill (placebo) on the other, double blind and in random order, and then had a "
  "45-minute casual 'small talk' conversation with a different, previously unknown partner of the same sex each day; the partners did "
  "not know which capsule had been given and were trained to talk naturally. One study gave MDMA (18 people enrolled, 17 analysed at the "
  "end of the session and 16 a week later; all had used MDMA 1 to 40 times before), the other methamphetamine (19 people, almost none "
  "with past MDMA use); one dose each, as study conditions. At the end of the session (ratings from 0 to 9), compared with placebo, MDMA "
  "raised how much people liked their partner (8.1 against 6.2) and how enjoyable (7.6 against 6.2) and meaningful (6.0 against 4.2) "
  "they found the conversation, while 'how close did you feel to your partner' (6.4 against 4.9, p = 0.08) and an overlapping-circles "
  "scale of connection (4.0 against 3.0, p = 0.05, which the authors call a trend) did not clearly rise. Methamphetamine raised all of "
  "these: liking (8.1 against 6.7), enjoyment (7.9 against 6.2), meaning (6.3 against 5.1), feeling close (6.7 against 5.1) and the "
  "circles scale (4.9 against 3.9), and it lowered ratings of finding the partner boring, of finding it hard to communicate and of not "
  "being able to wait for the conversation to end. The authors had expected the effect only after MDMA and call the methamphetamine "
  "result surprising. One week later, MDMA conversations were still rated more meaningful (6.2 against 4.6), and methamphetamine "
  "conversations more enjoyable, more meaningful and closer (6.6 against 4.8); neither drug clearly raised the circles scale at one week. Both "
  "drugs raised salivary oxytocin, a hormone linked with social bonding, and oxytocin went with feeling closer after MDMA (p = 0.03) but "
  "not after methamphetamine (p = 0.8); but most placebo samples were below what the test could detect, there was one sample per session "
  "and none before the capsule, and the authors call the oxytocin findings preliminary. Both drugs raised blood pressure and heart rate "
  "and ratings of feeling 'high', of disliking the drug and of wanting more of it; only MDMA raised ratings of anxiety and confusion. "
  "Limits the authors name: the two studies used different people and one dose of each drug and cannot be compared directly, and the MDMA "
  "group had far more past drug use than the methamphetamine group. Further limits: small groups; feelings rated by the participants "
  "themselves after one laboratory conversation, not real relationships; each rating tested separately at p < 0.05, with no correction "
  "for the many tests reported; most participants named the drug they had as a stimulant (75% after MDMA, 74% after methamphetamine). "
  "The authors suggest the closeness may come from more or better talk rather than a deeper emotional bond, and note that in an earlier "
  "study from their laboratory, with no drug, a conversation on personal topics raised feelings of connection by a comparable amount. "
  "Certainty: very low. Status: single-study."),
 "plain": (
  "Is ecstasy the only drug that makes you feel close to someone you have just met? Not in this lab. In two small studies in Chicago, "
  "healthy young adults chatted for 45 minutes with a stranger after a capsule of ecstasy (MDMA) on one day, or of methamphetamine in the "
  "other study, and after a dummy pill on another day. Methamphetamine, better known as a stimulant than as a 'love drug', made people "
  "like their partner more, enjoy the chat more and feel closer to them, and ecstasy made them like their partner more and enjoy the "
  "chat more; ecstasy's rise in feeling close was smaller and not clear. The researchers had expected this only from ecstasy and called "
  "the result surprising. Both drugs raised blood pressure and heart rate and made people want more of the drug, and ecstasy also raised "
  "anxiety. Each drug was tested in different people, fewer than 20 each, so the two were not compared head to head, and the feelings "
  "were people's own ratings after one small-talk chat in a lab, not real friendships. In an earlier study by the same lab, talking about "
  "personal topics with no drug at all raised feeling connected by a similar amount."),
 "population": "Healthy, screened volunteers aged 18 to 35 at the University of Chicago, most in their twenties with low-to-moderate past drug use; MDMA study 18 enrolled (17 analysed; all with 1 to 40 past MDMA uses), methamphetamine study 19",
 "exposure": "One dose of MDMA (Study 1) or methamphetamine (Study 2) by mouth in a laboratory session (study conditions), before a 45-minute casual conversation with an unfamiliar same-sex partner",
 "comparator": "Placebo capsule in the same people on another day, double blind, random order, with a different partner",
 "outcome": "Self-rated liking, enjoyment, meaningfulness, closeness and connection after the conversation and one week later; salivary oxytocin; blood pressure, heart rate and subjective drug effects",
 "relation": "is-associated-with",
 "magnitude": ("End of session, 0 to 9 scale, placebo against drug (Table 2). MDMA (N = 17): liking 6.2 vs 8.1 (p = 0.01); enjoyable 6.2 vs 7.6 "
   "(p = 0.02); meaningful 4.2 vs 6.0 (p = 0.01); close 4.9 vs 6.4 (p = 0.08); circles scale (IOS, 1 to 7) 3.0 vs 4.0 (p = 0.05). "
   "Methamphetamine (N = 19): liking 6.7 vs 8.1 (p = 0.001); enjoyable 6.2 vs 7.9 (p = 0.002); meaningful 5.1 vs 6.3 (p = 0.02); "
   "close 5.1 vs 6.7 (p = 0.005); IOS 3.9 vs 4.9 (p = 0.01). One week (Table 4): MDMA meaningful 4.6 vs 6.2 (p = 0.03, N = 16); "
   "methamphetamine close 4.8 vs 6.6 (p = 0.003). Oxytocin-closeness correlation: MDMA p = 0.03, methamphetamine p = 0.8 (no coefficient "
   "in the text)."),
 "evidence": [
  a(M, "Methods and materials > Studies 1 and 2 > Study design, 1st paragraph",
    "The two studies were conducted in separate groups of participants, one with MDMA",
    "Two studies in separate groups of participants: MDMA (Study 1; N = 18) and methamphetamine (Study 2; N = 19). In both, participants "
    "received the drug and placebo in randomized order during two in-lab sessions, under double-blind conditions; at the expected peak "
    "effect they had a semi-structured conversation with a novel, same-sex partner, and rated their feelings of connectedness after the "
    "session and one week later."),
  a(M, "Methods and materials > Studies 1 and 2 > Participants, 1st paragraph",
    "participants also had to report having used MDMA 1 to 40 times in their lifetime",
    "Healthy male and female volunteers aged 18 to 35, screened by physical exam, ECG, psychiatric interview and drug use history; "
    "excluded: high blood pressure, medical conditions needing regular medication, current substance dependence, mood, anxiety or "
    "psychotic disorder, past treatment for drug or alcohol use disorders, pregnancy. For Study 1 only, participants had to have used "
    "MDMA 1 to 40 times in their lifetime with no history of adverse effects."),
  a(M, "Results, 1st paragraph; Results > Study demographics, 1st paragraph; Table 1",
    "Most participants in both studies were in their twenties, had at least some college",
    "Two participants were excluded from analysis of Study 1. Most participants in both studies were in their twenties, had at least "
    "some college and reported low-to-moderate prior drug use; Study 1 reported higher lifetime drug use. Table 1: Study 1 M/F 11/6, mean "
    "age 26.6; Study 2 M/F 8/11, mean age 22.1; median (range) lifetime MDMA use 5 (1–20) in Study 1 and 0 (0–3) in Study 2."),
  a(M, "Methods and materials > Procedure > Study sessions, 1st paragraph; Conversation task during study sessions, 1st paragraph",
    "The partners were blind to the drug identity, and were trained to engage",
    "At 10:40 am participants had a 45-min conversation with a previously unknown, same-sex partner; the partners were blind to the drug "
    "identity and were trained to engage in natural social interactions. Participants were given small talk topics (such as a favourite "
    "holiday), chosen to leave room to detect increases after the drug. Questionnaires on closeness and connection were completed at the "
    "end of the session and one week after the second session."),
  a(M, "Methods and materials > Data analysis, 1st paragraph",
    "Each question was analyzed separately because individual questions addressed different aspects of the interaction",
    "The two studies were analysed separately; each question of the conversation rating questionnaires was analysed separately by mixed "
    "model ANOVA, and the criterion for significance was p < 0.05; no correction for multiple tests is described.", role="qualifies"),
  a(M, "Results > Closeness and connection measures (end of session) > Study 1 (MDMA), 2nd and 3rd paragraphs; Table 2",
    "MDMA significantly increased ratings of liking the conversation partner",
    "Conversation Questionnaire (0 to 9), placebo against MDMA, N = 17 (Table 2): liking the partner 6.2 ± 0.6 against 8.1 ± 0.4 "
    "(P 0.01); enjoyable 6.2 ± 0.5 against 7.6 ± 0.3 (P 0.02); meaningful 4.2 ± 0.6 against 6.0 ± 0.4 (P 0.01); how close did you feel "
    "4.9 ± 0.6 against 6.4 ± 0.5 (P 0.08, not significant); IOS 3.0 ± 0.4 against 4.0 ± 0.3 (P 0.05), which the text calls a trend of "
    "greater connection."),
  a(M, "Results > Closeness and connection measures (end of session) > Study 2 (MA), 2nd and 3rd paragraphs; Table 2",
    "and how close they felt to their partner (F1,15 = 10.9, p = 0.005",
    "Conversation Questionnaire, placebo against methamphetamine, N = 19 (Table 2): enjoyable 6.2 ± 0.4 against 7.9 ± 0.2 (P 0.002); "
    "meaningful 5.1 ± 0.4 against 6.3 ± 0.4 (P 0.02); liking the partner 6.7 ± 0.4 against 8.1 ± 0.2 (P 0.001); thought the partner liked "
    "them 6.0 ± 0.4 against 7.0 ± 0.2 (P 0.009); how close 5.1 ± 0.4 against 6.7 ± 0.2 (P 0.005); IOS 3.9 ± 0.2 against 4.9 ± 0.3 "
    "(P 0.01)."),
  a(M, "Results > Closeness and connection measures (end of session) > Study 2 (MA), 4th paragraph; Table 3",
    "MA also significantly decreased conversation ratings for 4 of the statements",
    "On the CDCS (1 to 7), placebo against methamphetamine (Table 3): I thought they were boring 2.5 against 1.2 (P 0.002); hard to "
    "communicate 2.7 against 1.3 (P 0.001); couldn't wait for the interaction to end 2.8 against 1.1 (P 0.001); energy drained 2.8 against "
    "1.7 (P 0.03). Methamphetamine also raised feeling in sync, feeling the partner cared, and interest in the partner's thoughts and "
    "feelings."),
  a(M, "Discussion, 4th and 10th paragraphs",
    "This finding was contrary to our expectation that feelings of connectedness",
    "The authors found similar increases in closeness, connection and enjoyment after methamphetamine, contrary to their expectation that "
    "these effects would be specific to MDMA; prototypic stimulants are not typically thought to promote closeness. They raise the "
    "possibility that feelings of connectedness relate to the quantity or quality of verbal interaction rather than an underlying "
    "emotional connectedness. In conclusion they write that the effect was expected for MDMA but surprising for methamphetamine.",
    quote="it was surprising that MA produced similar effects"),
  a(M, "Results > Closeness and connection measures (follow-up) > Enjoyment and meaningfulness of the two conversations, 1st paragraph; Closeness with other, 1st paragraph; Table 4",
    "participants reported finding the conversation after MDMA to be more meaningful",
    "One week later (Table 4), placebo against drug: MDMA study (N = 16) meaningful 4.6 ± 0.7 against 6.2 ± 0.5 (P 0.03); "
    "methamphetamine study (N = 19) enjoyable 5.7 against 7.7 (P 0.0003), meaningful 4.9 against 6.5 (P 0.003), liking 6.7 against 7.8 "
    "(P 0.01), close 4.8 ± 0.4 against 6.6 ± 0.3 (P 0.003), in common 5.2 against 6.6 (P 0.02). At follow-up neither drug significantly "
    "increased closeness on the IOS."),
  a(M, "Results > Physiological measures > Studies 1 and 2 (MDMA; MA), 1st paragraph",
    "Both drugs also significantly increased mean salivary oxytocin levels relative to placebo",
    "Both drugs significantly increased systolic and diastolic blood pressure and heart rate relative to placebo, and mean salivary "
    "oxytocin. Salivary oxytocin was below detectable limits in a large proportion of samples: Study 1, 12 out of 17 placebo samples and "
    "1 out of 17 after MDMA; Study 2, 18 out of 19 placebo samples and 9 out of 19 after methamphetamine; these were recorded at the lower "
    "assay limit."),
  a(M, "Results > Oxytocin correlations, 1st paragraph; Discussion, 7th paragraph",
    "Oxytocin levels were positively correlated with closeness ratings in the MDMA study",
    "Oxytocin (drug minus placebo) was positively correlated with closeness ratings in the MDMA study (p = 0.03) but not in the "
    "methamphetamine study (p = 0.8). The authors call the oxytocin results difficult to interpret: one sample per session, no sample "
    "before the drug, and an assay not sensitive enough, with many samples below detectable limits.", role="qualifies"),
  a(M, "Results > Direct subjective drug effects, 1st, 3rd and 4th paragraphs",
    "Only MDMA increased ratings for anxiety and confusion",
    "Both MDMA and methamphetamine significantly increased DEQ ratings of feel drug, like drug, dislike drug, high and want more. On the "
    "POMS both increased elation, friendliness and vigor; only MDMA increased anxiety and confusion. At the end of the session 75 percent "
    "correctly identified MDMA as a stimulant and 74 percent identified methamphetamine as a stimulant."),
  a(M, "Discussion, 9th paragraph",
    "First, the two studies were not directly comparable.",
    "Limitations named: the two studies were not directly comparable; only a single dose of each drug was tested; all Study 1 participants "
    "had used MDMA whereas few Study 2 participants had, and it is not known whether this difference contributed; oxytocin samples often "
    "undetectable and collected once without a baseline, so those findings are considered preliminary.", role="qualifies"),
  a(M, "Discussion, 6th paragraph",
    "were comparable in magnitude to the increased reports of feeling connected after MDMA",
    "In an earlier study from the same laboratory, with no drugs given, deep conversations on personally significant topics increased "
    "reports of feeling connected relative to shallow conversations, by an amount the authors describe as comparable to the increases "
    "after MDMA and methamphetamine here.", role="qualifies"),
 ],
 "grade": grade("high",
   (1, "Feelings rated by the participants themselves, most of whom correctly named the drug as a stimulant; many items tested one by one at p < 0.05 with no correction reported; two exclusions in the MDMA study."),
   (0, "One paper; the two studies agree in direction."),
   (1, "The myth asks whether MDMA is unique, but the two drugs were tested in different people and never compared directly; one dose each, small talk in a laboratory with healthy volunteers in their twenties."),
   (1, "17 to 19 people per study; the closeness item after MDMA (p = 0.08) and the circles scale (p = 0.05) sit at or beyond the bar."),
   "very-low",
   "Randomized, double-blind, placebo-controlled within-person laboratory studies start high. Down one for risk of bias (self-rated outcomes by participants who mostly recognised a stimulant; many uncorrected tests), one for indirectness (the drugs were not compared directly) and one for imprecision (fewer than 20 people per study): very low. 'Is associated with' because the certainty is very low. Single study: one paper, one laboratory."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h34 (AI reader 1554, v65 writer), from Molla et al. (2023), read in full from PMC."}],
 "verification": VER,
}

# ---------------------------------------------------------------- myth 2: who prescribes benzodiazepines
G = "agarwal_2019"
c2 = {
 "id": "cl_benzo_who_prescribes",
 "substance": "benzodiazepines",
 "section": 10,
 "statement": (
  "In visits by adults to US office-based doctors outside federal services (the National Ambulatory Medical Care Survey, a nationally "
  "representative yearly survey of visits; 386 457 visits from 2003 to 2015; Agarwal & Landon, 2019, JAMA Network Open), primary care "
  "physicians (family, internal and geriatric medicine, and obstetrics and gynecology), not psychiatrists, accounted for about half of "
  "all visits at which a benzodiazepine (such as alprazolam, clonazepam, diazepam or lorazepam) was noted: 52.3% across the years (51.4% "
  "in 2003 and 47.7% in 2015), followed by medical specialists (22.0%), psychiatrists (16.6%) and surgeons (9.1%). The share of all "
  "visits with a benzodiazepine doubled, from 3.8% in 2003 to 7.4% in 2015 (27.6 million to 62.6 million visits nationally). Among visits "
  "to psychiatrists the share did not change (29.6% to 30.2%), while it rose among visits to primary care physicians (3.6% to 7.5%), "
  "surgeons (1.0% to 4.3%) and medical specialists (3.3% to 6.0%); the authors write that primary care may be the source of the "
  "plurality, if not most, of benzodiazepine prescriptions. By the complaints and diagnoses recorded at the visit, the share of visits "
  "with a benzodiazepine rose modestly for anxiety and depression (26.6% to 33.5%), more than doubled for back and chronic pain (3.6% to "
  "8.5%) and for other conditions the authors could not tie to a specific reason (1.8% to 4.4%), and did not change for insomnia (26.9% "
  "to 25.6%). In 2015, visits tied to anxiety or depression made up 23.7 million of the 62.6 million benzodiazepine visits, about 38% "
  "(editors' calculation; a visit could count under more than one reason). From 2005 to 2015 new prescriptions stayed at about 1% of "
  "visits, while continuing prescriptions rose from 4.2% to 6.4%. A benzodiazepine and an opioid noted at the same visit became four "
  "times as common (0.5% to 2.0% of all visits); in 2015 an opioid was also noted at 26.4% of visits with a benzodiazepine. The authors "
  "set these findings beside a rise in deaths from benzodiazepine overdose (0.6 to 4.4 per 100 000 adults from 1999 to 2016) and the "
  "greater risks when benzodiazepines are combined with alcohol, opioids or other sedating medicines, both cited from other studies, so "
  "second-hand. Limits: the survey counts visits, not people, and has no detail on dose, refills or long-term use; it covers office-based "
  "doctors outside federal services, not necessarily hospital outpatient clinics; the reason for a prescription was inferred from the "
  "complaints and diagnoses recorded, which the authors call imperfect; only the first eight medicines per visit were counted, which "
  "slightly underestimates use in later years; changes in the survey and the spread of electronic records may explain some of the "
  "trends; about half of the doctors asked took part (mean response rate 53.5%), with weights for non-response; the study does not "
  "separate appropriate from inappropriate prescribing; the data are from the US and end in 2015. Certainty: low. Status: single-study."),
 "plain": (
  "Are pills like Valium and Xanax mostly prescribed by psychiatrists, for anxiety? No. In a US survey of doctor visits from 2003 to "
  "2015, about half of all visits where one of these medicines (benzodiazepines) was prescribed or continued were with family doctors and "
  "other primary care doctors; psychiatrists accounted for about one in six. Over those years, visits with a benzodiazepine doubled, from "
  "about 4 to about 7 in 100 visits. At psychiatrists the share stayed the same; it rose with every other kind of doctor, surgeons "
  "included. Use linked with anxiety and depression rose a little, use for sleep problems did not change, and use linked with back and "
  "long-term pain more than doubled. A benzodiazepine and an opioid painkiller noted at the same visit became four times as common, a "
  "mix that the authors, citing other studies, say carries greater risks. The survey counts visits, not people, infers the reason for a "
  "prescription from what was recorded, covers only US office-based doctors, and ends in 2015."),
 "population": "Visits by adults (18 or older) to nonfederal, office-based physicians in the US, National Ambulatory Medical Care Survey, 2003 to 2015 (386 457 sampled visits, weighted to the nation)",
 "exposure": "Physician specialty and the reason for the visit (complaints and diagnoses recorded)",
 "comparator": "Other specialties; the same specialty or reason in 2003 against 2015",
 "outcome": "Share of visits with a benzodiazepine noted (new or continuing); the same visit with an opioid or other sedating medicine",
 "relation": "describes",
 "magnitude": ("Benzodiazepine visit rate 3.8% (95% CI 3.2-4.4) in 2003 to 7.4% (6.4-8.6) in 2015; adjusted OR 2.09 (1.67-2.62). Share of "
   "benzodiazepine visits by specialty, all years: primary care 52.3% (50.0-54.6), medical specialists 22.0%, psychiatrists 16.6%, "
   "surgeons 9.1%. Rate within specialty: psychiatry 29.6% to 30.2% (P = .90); primary care 3.6% to 7.5%; surgeons 1.0% to 4.3%; "
   "medical specialists 3.3% to 6.0%. By reason: anxiety and depression 26.6% to 33.5%; back and chronic pain 3.6% to 8.5%; insomnia "
   "26.9% to 25.6% (P = .72); other 1.8% to 4.4%. With an opioid at the same visit: 0.5% to 2.0% of all visits; opioid at 26.4% of "
   "benzodiazepine visits in 2015. Anxiety and depression 23.7 of 62.6 million benzodiazepine visits in 2015, about 38% (editors' "
   "calculation)."),
 "evidence": [
  a(G, "Methods > Primary Data Source, 1st paragraph",
    "The NAMCS is nationally representative of outpatient visits to nonfederal, office-based physicians.",
    "Patient visits from the National Ambulatory Medical Care Survey (NAMCS), January 1, 2003, through December 31, 2015: an annual "
    "cross-sectional survey of ambulatory care visits in the United States by the National Center for Health Statistics, nationally "
    "representative of outpatient visits to nonfederal, office-based physicians."),
  a(G, "Methods > Primary Data Source, 3rd paragraph",
    "From 2003 through 2015, the mean (SD) response rate among physicians was 53.5%",
    "Data per sampled visit on standard forms (demographics, chief complaints, ICD-9-CM diagnoses, medications); mean (SD) physician "
    "response rate 53.5% (12.2%) from 2003 through 2015, with survey weights applied to minimize nonresponse bias.", role="qualifies"),
  a(G, "Results, 1st and 2nd paragraphs; Table 1, row 'Overall'",
    "The benzodiazepine visit rate increased from 3.8% (95% CI, 3.2%-4.4%) to 7.4%",
    "386 457 visits from 2003 to 2015; 919 benzodiazepine visits in 2003 and 1672 in 2015, nationally representing 27.6 million and 62.6 "
    "million visits. The benzodiazepine visit rate rose from 3.8% (95% CI, 3.2%-4.4%) to 7.4% (6.4%-8.6%) (P < .001), adjusted OR 2.09 "
    "(1.67-2.62). From 2005 to 2015 new prescriptions stayed at about 1.0% of visits (0.9% to 1.1%; P = .64) while continuing prescriptions "
    "rose from 4.2% to 6.4% (P < .001)."),
  a(G, "Methods > Physician Specialty and Indication, 1st and 2nd paragraphs",
    "defined by NAMCS as family medicine, internal medicine, geriatric medicine, and obstetrics and gynecology",
    "Visits were grouped by the physician's specialty: primary care physicians (family medicine, internal medicine, geriatric medicine, "
    "and obstetrics and gynecology), surgical specialties, psychiatry and medical specialties. Potential indications (anxiety and "
    "depression; back and chronic pain; insomnia; neurologic conditions; other) were assigned from chief complaints and ICD-9-CM "
    "diagnoses recorded at the visit, first 3 positions of each; a benzodiazepine could be attributed to several indications."),
  a(G, "Results > Use by Physician Specialty and Indication, 1st paragraph",
    "visits to PCPs accounted for about half of all benzodiazepine visits (52.3%",
    "Share of benzodiazepine visits by specialty: primary care 52.3% (95% CI, 50.0%-54.6%; 51.4% in 2003 and 47.7% in 2015), medical "
    "specialists 22.0%, psychiatrists 16.6% (24.3% in 2003, 18.8% in 2015), surgeons 9.1%. Benzodiazepine visit rate within specialty: "
    "psychiatrists 29.6% to 30.2% (P = .90, no change); primary care 3.6% to 7.5%; surgeons 1.0% to 4.3%; medical specialists 3.3% to "
    "6.0% (all P < .001)."),
  a(G, "Discussion, 3rd paragraph",
    "primary care may be the source of the plurality, if not most, of benzodiazepine prescriptions",
    "The authors write that use has increased among all specialties except psychiatry, and that primary care may be the source of the "
    "plurality, if not most, of benzodiazepine prescriptions; use for back and chronic pain and undefined indications increased much "
    "more than for anxiety (modest) and insomnia (unchanged).", role="qualifies"),
  a(G, "Results > Use by Physician Specialty and Indication, 2nd paragraph; Table 2 with its notes",
    "but more so for back and chronic pain (3.6% [95% CI, 2.6%-4.9%] to 8.5%",
    "Benzodiazepine visit rate by indication, 2003 to 2015: anxiety and depression 26.6% to 33.5% (P = .003); neurologic 6.8% to 8.7%; "
    "back and chronic pain 3.6% to 8.5% (P < .001); other 1.8% to 4.4%; insomnia 26.9% to 25.6% (P = .72). Table 2, benzodiazepine visits "
    "in millions in 2015: anxiety and depression 23.7, back and chronic pain 15.1, insomnia 3.4, neurologic 5.0, other 24.5; a visit can "
    "be ascribed to multiple diagnoses. Editors' calculation: 23.7 of the 62.6 million benzodiazepine visits of 2015 is about 38%."),
  a(G, "Results > Coprescribing and Predictors Associated With Use, 1st paragraph",
    "the rate at which benzodiazepine and opioid prescriptions were noted in a single visit quadrupled",
    "Benzodiazepine and opioid noted at a single visit: 0.5% (95% CI, 0.3%-0.7%) to 2.0% (1.4%-2.7%) of visits (P < .001). In 2015, "
    "benzodiazepines were coprescribed at 19.2% of visits with an opioid, and opioids at 26.4% of visits with a benzodiazepine. With other "
    "CNS depressants: 0.7% to 1.5%."),
  a(G, "Introduction, 1st paragraph",
    "Benzodiazepine-related overdose mortality has risen dramatically, from 0.6 per 100 000 adults in 1999",
    "Background cited from other studies (second-hand): benzodiazepine-related overdose mortality rose from 0.6 per 100 000 adults in 1999 "
    "to 4.4 per 100 000 in 2016; benzodiazepines are involved in emergency department presentations, falls and fractures, motor vehicle "
    "crashes and cognitive impairment, and these risks are more pronounced when combined with alcohol, opioids or other CNS medications."),
  a(G, "Methods > Outcome Measures, 2nd and 3rd paragraphs",
    "we restricted our analyses to benzodiazepines that were coded within the first 8 medication positions",
    "Only benzodiazepines coded within the first 8 medication positions were counted, for consistency over time; in the most recent years "
    "this left out about 5% to 15% of visits with a benzodiazepine and so slightly underestimates the benzodiazepine visit rate. "
    "The benzodiazepines identified include alprazolam, clonazepam, diazepam and lorazepam, among others.",
    role="qualifies"),
  a(G, "Discussion > Limitations, 1st paragraph",
    "Third, the NAMCS is representative of visits, not patients.",
    "Limitations: minor yearly changes in survey design and secular trends such as electronic medical records could explain some "
    "trends; no detail on dosage, frequency, refills or long-term use; representative of visits, not patients; attribution of a "
    "prescription to an indication imperfect; generalizable to nonfederal office-based practices, not necessarily hospital-based "
    "outpatient clinics.", role="qualifies"),
  a(G, "Discussion, 4th paragraph",
    "Although our study does not separate appropriate vs inappropriate use",
    "The study does not separate appropriate from inappropriate use; the authors write that the risks of benzodiazepines more likely "
    "outweigh the benefits when used with other CNS depressants, and that CDC and FDA warnings on these risks were issued in 2016.",
    role="qualifies"),
 ],
 "grade": grade("low",
   (0, "A national probability survey with weights for non-response (mean physician response 53.5%); indications inferred from recorded complaints and diagnoses, worded as such."),
   (0, "One survey series."),
   (0, "Visits, not people; US office-based doctors 2003 to 2015, worded as such."),
   (0, "Large samples with narrow intervals for the main shares."),
   "low",
   "A descriptive claim from one nationally representative survey series: starts low, not rated down because the wording keeps to visits, US office-based doctors and 2003 to 2015, and the indications are stated as inferred: low. Descriptive claims are never upgraded."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h34 (AI reader 1554, v65 writer), from Agarwal & Landon (2019), read in full from PMC (tables as corrected by the published erratum)."}],
 "verification": VER,
}

# ---------------------------------------------------------------- myth 3: psilocybin and cocaine
H = "hendricks_2026"
c3 = {
 "id": "cl_psi_cocaine",
 "substance": "psilocybin",
 "section": 12,
 "statement": (
  "In adults with cocaine dependence (DSM-IV) who wanted to stop completely, one randomized, quadruple-blind trial at the University "
  "of Alabama at Birmingham, a medical research centre in the Deep South of the US (Hendricks et al., 2026, JAMA Network Open; recruited "
  "May 2015 to August 2023), compared one all-day session with psilocybin, the active compound of magic mushrooms, given by mouth in the "
  "clinic as a study condition, with one all-day session with diphenhydramine as an active placebo; both groups had the same manualized "
  "talking therapy, including cognitive-behavioural treatment, for about a month before and a month after the session. 40 people were "
  "randomized, 20 per group: 33 men, median age 50, 33 Black and 7 White, 26 (65%) with a yearly income of $20 000 or less; most smoked "
  "cocaine, and their use spanned more than two decades. Over the 180 days after treatment, with self-reports checked by urine tests, "
  "people given psilocybin reported more cocaine-free days than people given placebo (28.95 percentage points more; 95% CI 18.22 to "
  "39.67; 26.31 to 35.88 points more in the three periods after the session); 6 of 20 (30%) against 0 of 20 reported no cocaine at all "
  "from the integration period through day 180, with people lost to follow-up counted as using (odds ratio 18.37, 95% CI 1.92 to "
  "2468.17, an interval the authors say is wide because of the small sample); and their risk of a first lapse was lower (hazard ratio "
  "0.28, 95% CI 0.13 to 0.60; at 90 days, 55.0% against 21.05% had not yet lapsed). Before the session the two groups had cut their use "
  "alike. No serious treatment-related adverse events occurred; adverse events were more common with psilocybin (13 of 20 against 2 of "
  "20), mostly during the session: high blood pressure (6), emotional distress (5), crying (5) and, afterwards, headache (3); one person "
  "given psilocybin reported passive suicidal thoughts more than a month later, after a lapse to cocaine, which resolved and which the "
  "team did not count as related to the drug. Only potentially serious or drug-related events were systematically recorded, so milder "
  "ones may be under-reported. Limits the authors name: a small sample with wide intervals, so the findings are hypothesis-generating "
  "rather than confirmatory; participants and therapists could mostly tell who had psilocybin (18 of 20 psilocybin participants guessed "
  "right, and each therapist was right in 39 of 40 cases); the lead author was the main therapist; cocaine use was self-reported, though "
  "checked with urine tests; the therapy's fidelity was not monitored, so the effect cannot be fully separated from the therapy; trial "
  "participants are a selected group. Further: people with other current psychiatric disorders, high blood pressure or certain "
  "psychiatric medicines were excluded; psilocybin was given in a clinic with therapy, never on its own; the psilocybin group spent "
  "longer in the after-session therapy period and all completed it, against 15 of 20 on placebo. The authors note that cocaine use "
  "disorder has no approved medicine, and, citing a review, that people in US psychedelic trials have typically had higher socioeconomic status than the general population. Certainty: "
  "low. Status: single-study."),
 "plain": (
  "Could one magic mushroom session help people quit cocaine? In one small trial, it seemed to. In Alabama, 40 adults who wanted to stop "
  "using cocaine, most of them Black men around 50 on low incomes, had about two months of talking therapy, split before and after one "
  "all-day clinic session with either psilocybin (the active compound of magic mushrooms) or a comparison pill. In the six months after "
  "treatment, people given psilocybin reported more days without cocaine, and 6 of 20 stayed fully off cocaine against none of 20 on the "
  "comparison pill, with urine tests to check. No serious side effects happened, though more people on psilocybin had high blood "
  "pressure, distress or crying during the session. It was one small trial: most people could tell which pill they had had, the lead "
  "researcher was the main therapist, and the authors call the results a lead to test, not proof. Psilocybin was given in a clinic with "
  "therapy, not on its own. There is no approved medicine for cocaine use disorder."),
 "population": "Adults aged 25 or older with DSM-IV cocaine dependence who wanted to stop completely, without significant other psychiatric or medical illness, at one US centre in Alabama (40 randomized; 82.5% men, 82.5% Black, median age 50)",
 "exposure": "One all-day session with psilocybin by mouth in the clinic (study condition), within manualized psychotherapy about a month before and a month after",
 "comparator": "The same session and psychotherapy with diphenhydramine as an active placebo",
 "outcome": "Cocaine-free days, complete abstinence and time to first lapse through 180 days after treatment (self-report checked by urinalysis); adverse events",
 "relation": "is-associated-with",
 "magnitude": ("Percentage of cocaine-abstinent days, psilocybin minus placebo after randomization: β = 28.95 (95% CI 18.22 to 39.67); by "
   "period 26.31, 35.88 and 28.36 points. Complete abstinence through day 180: 6/20 (30%) vs 0/20; Firth OR 18.37 (1.92 to 2468.17); "
   "NNT 3.33 (2.0 to 10.1). Time to lapse: HR 0.28 (0.13 to 0.60); not lapsed at 90 days 55.0% vs 21.05%. Adverse events 13/20 vs 2/20; "
   "no serious treatment-related events."),
 "evidence": [
  a(H, "Methods > Study Design, 1st paragraph",
    "a major medical research center in the Deep South of the US, using a randomized",
    "Conducted at the University of Alabama at Birmingham (UAB), a major medical research center in the Deep South of the US, as a "
    "randomized, quadruple-blind, active placebo-controlled, parallel-group trial, approved by the UAB institutional review board."),
  a(H, "Methods > Participants, 2nd paragraph",
    "a desire to cease cocaine use as indicated by a goal of complete abstinence",
    "Eligible: aged 25 or older, DSM-IV cocaine dependence, cocaine use on at least 4 separate days in the past month, a goal of complete "
    "abstinence, no hallucinogen use in the past 3 years, good general health. Excluded: pregnancy or breastfeeding, current psychiatric "
    "disorders other than substance abuse or nicotine dependence, current hypertension, current use of certain psychotropic medications, "
    "personal or family history of psychotic or bipolar disorders."),
  a(H, "Methods > Randomization and Masking, 1st and 2nd paragraphs",
    "Allocation concealment was maintained without further study involvement by the UAB Investigational Drug Service",
    "Participants were randomized 1:1 by the UAB Investigational Drug Service to a single oral dose of psilocybin or diphenhydramine "
    "(the active placebo), in identical opaque capsules; participants, therapists, outcome assessors and independent statisticians were "
    "masked to group assignment."),
  a(H, "Methods > Procedures, 2nd and 3rd paragraphs",
    "1 all-day drug session preceded by 7 days of cocaine abstinence verified by urinalysis",
    "4 to 5 weekly preparation psychotherapy sessions of about 2 hours, 1 all-day drug session preceded by 7 days of cocaine abstinence "
    "verified by urinalysis, 5 weekly integration sessions of about 1 hour, and follow-up 90 and 180 days after the final integration "
    "session. Psychotherapy was manualized by P.S.H., combining a client-centered approach with cognitive-behavioral treatment; P.S.H. was "
    "the primary therapist."),
  a(H, "Results > Participants, 1st and 2nd paragraphs; Table 1",
    "Most participants had lower socioeconomic status, with 26 participants (65%) having",
    "Recruited May 26, 2015, to August 8, 2023; 40 randomized (20 per group), 4 lost to follow-up, 36 completed assessments through day "
    "180. 33 (82.5%) men; median age 50.0 years; 33 (82.5%) Black and 7 (17.5%) White; 26 (65%) with an annual income of $20 000 or less. "
    "Most smoked cocaine, with use spanning more than 2 decades."),
  a(H, "Results > Outcomes, 1st paragraph",
    "An MMRM comparing groups across postrandomization time periods demonstrated a main effect",
    "Before randomization there was no group difference in abstinent days (β = 0.94; P = .89), and both groups increased abstinence from "
    "baseline before drug administration. After randomization the psilocybin group reported more abstinence (β = 28.95; 95% CI, 18.22 to "
    "39.67; P < .001), with no group-by-period interaction; pairwise, 26.31, 35.88 and 28.36 more percentage points of abstinent days in "
    "the integration period, to day 90 and from day 90 to day 180."),
  a(H, "Results > Outcomes, 2nd paragraph; Methods > Outcomes, 1st paragraph",
    "Six of 20 psilocybin participants (30%) and 0 of 20 placebo participants reported complete abstinence",
    "Complete abstinence, urinalysis-verified, with participants lost to follow-up coded as nonabstinent: 6 of 20 psilocybin participants "
    "(30%) and 0 of 20 placebo participants from the integration period through day 180 (Fisher exact P = .02; Firth OR 18.37, 95% CI "
    "1.92-2468.17; number needed to treat 3.33). The authors say the wide CIs reflect the small sample size and data separation. During "
    "the preparation period, before the drug session, 2 of 20 and 3 of 20 reported complete abstinence."),
  a(H, "Results > Outcomes, 3rd paragraph",
    "Participants in the psilocybin group had a significantly reduced risk of lapse",
    "Kaplan-Meier survival probabilities at 90 days: 55.0% (psilocybin) and 21.05% (placebo); hazard ratio for lapse 0.28 (95% CI, "
    "0.13-0.60; P = .001)."),
  a(H, "Results > Outcomes, 4th paragraph; Table 3 with its note",
    "AEs occurred in 13 of 20 psilocybin participants (65%) and 2 of 20 placebo",
    "Adverse events in 13 of 20 psilocybin and 2 of 20 placebo participants; no serious treatment-related AEs; most during the all-day "
    "session, all resolved. Table 3, psilocybin: hypertension 6 (30.0), emotional distress 5 (25.0), crying 5 (25.0), headache after the "
    "session 3 (15.0), suicidal ideation 1 (5.0) with 0 judged related; placebo hypertension 2 (10.0). The note: passive suicidal ideation "
    "more than 1 month after the session, after a lapse to cocaine, resolved; only potentially serious or drug-related events were "
    "systematically documented, likely underreporting mild or unrelated events.", role="qualifies"),
  a(H, "Results > Blinding Integrity, 2nd paragraph",
    "Eighteen of 20 psilocybin participants (90%) correctly guessed their allocation",
    "18 of 20 psilocybin participants (90%) and 9 of 19 placebo participants (47%) correctly guessed their allocation; the primary and "
    "secondary therapists each correctly identified allocation in 39 of 40 cases (97.5%).", role="qualifies"),
  a(H, "Results > Treatment Process, 1st paragraph",
    "whereas all psilocybin participants completed integration psychotherapy, only 15 of 20 placebo participants",
    "Psilocybin participants spent more days in the integration period (mean 64.25 against 41.42); all psilocybin participants completed "
    "integration psychotherapy, against 15 of 20 placebo participants (75%).", role="qualifies"),
  a(H, "Discussion > Strengths and Limitations, 1st paragraph",
    "conceptualized as hypothesis-generating rather than confirmatory",
    "Limitations named: blinding challenged by salient drug effects; the lead author was the primary therapist (possible allegiance bias, "
    "mitigated by a manualized protocol); reliance on self-reported cocaine use, supplemented by urinalysis; fidelity of psychotherapy not "
    "monitored, hindering attribution of effects to psilocybin rather than psychotherapy; trial participants a selected subset; small "
    "sample and wide CIs.", role="qualifies",
    quote="findings should be interpreted with caution and conceptualized as hypothesis-generating rather than confirmatory"),
  a(H, "Discussion, 1st and 2nd paragraphs",
    "a condition for which there are no approved pharmacotherapies and limited psychosocial interventions",
    "The authors describe cocaine use disorder as a condition with no approved pharmacotherapies and limited psychosocial interventions; "
    "a recent systematic review they cite found that people in US psychedelic trials typically had higher socioeconomic status than the "
    "general population, and this trial included Black and socioeconomically disadvantaged people."),
 ],
 "grade": grade("high",
   (1, "Participants and therapists could mostly tell who had psilocybin; the lead author was the main therapist; cocaine use self-reported (checked by urine tests); more integration therapy time in the psilocybin group."),
   (0, "One trial."),
   (0, "Adults with cocaine use disorder who wanted to quit, without other serious illness, with psilocybin inside therapy, worded as such."),
   (1, "40 people at one centre; the interval for complete abstinence runs from 1.92 to 2468.17."),
   "low",
   "One randomized trial starts high; down one for risk of bias (unblinding, therapist allegiance, self-report) and one for imprecision (40 people, very wide intervals): low. 'Is associated with' because the certainty is low. Single study."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h34 (AI reader 1554, v65 writer), from Hendricks et al. (2026), read in full from PMC."}],
 "verification": VER,
}

claims = [c1, c2, c3]
(ROOT / "data/claims/_incoming/v65_w1554.json").write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, funding, settle, rob, kf):
    return {"id": "sc_" + ref, "reference": ref, "substance": sub, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison,
            "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap, "replication": {"status": "not-attempted"},
            "funding": funding, "what_would_settle_it": settle, "risk_of_bias": rob, "key_findings": kf,
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": SRC}}

cards = {
 ("mdma", M): card(M, "mdma", "crossover-rct",
   "Two separate double-blind, placebo-controlled within-person laboratory studies (MDMA, N = 18; methamphetamine, N = 19) with a 45-minute conversation with an unfamiliar partner; NCT05123716.",
   "Whether one dose of each drug, against placebo, changes self-rated connection with a stranger after small talk in the laboratory.",
   "Whether the two drugs differ (not compared directly), effects on real relationships, or the role of oxytocin (assay too insensitive).",
   {"n_total": 37, "recruitment": "Healthy volunteers aged 18 to 35 recruited by posters and social media, Chicago; MDMA study required 1 to 40 past MDMA uses.",
    "selection_effects": "Screened healthy young adults with low-to-moderate drug use; the MDMA group had much more past drug use."},
   {"measurement": "One dose given by researchers in the laboratory, double blind (study conditions).", "polysubstance": "Abstinence checked by urine and breath tests before sessions."},
   {"controls": "Placebo in the same people on another day, random order.", "unmeasured_premorbid": "Not applicable (within-person)."},
   {"instruments": "Conversation Questionnaire (0-9), Connection During Conversations Scale (1-7), Inclusion of Other in Self scale (1-7); salivary oxytocin; DEQ, VAS, POMS; blood pressure, heart rate.",
    "operationalization": "Ratings at the end of the session and one week later.", "n_outcomes_tested": None, "multiplicity_correction": "None described; each item tested at p < 0.05."},
   {"effect_sizes": "Means ± SEM with P values per item (Tables 2-4); partial eta squared in the text.", "preregistration": "registered"},
   {"results_show": "Both drugs raised several self-rated connection items against placebo; methamphetamine more consistently.",
    "claimed": "Both MDMA and methamphetamine increase feelings of connectedness with a stranger; methamphetamine's effect surprising.",
    "gap_assessment": "minor"},
   {"funder": "NIH award DA02812 (acknowledgments); oxytocin assays partly NIH P51OD011106.", "declared_conflicts": "No competing-interests statement in the PMC text read."},
   "A larger study giving both drugs and placebo to the same people, with conversations recorded and rated by others.",
   {"instrument": "RoB 2", "domains": [
     {"domain": "Randomization process", "judgment": "some-concerns", "note": "Randomized order; method not described."},
     {"domain": "Deviations from intended interventions", "judgment": "low", "note": "Double blind, laboratory administration."},
     {"domain": "Missing outcome data", "judgment": "some-concerns", "note": "Two exclusions in the MDMA study for reasons tied to the partner."},
     {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Self-rated; most participants recognised a stimulant."},
     {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Many items tested separately without correction."}],
    "overall": "some-concerns", "reasoning": "Well-controlled laboratory design; self-rated outcomes, many uncorrected tests, two separate samples."},
   [{"finding": "MDMA raised liking, enjoyment and meaningfulness; closeness p = 0.08, IOS p = 0.05.", "page": "PMC HTML", "locator": "Results > Study 1 (MDMA), 2nd and 3rd paragraphs; Table 2"},
    {"finding": "Methamphetamine raised liking, enjoyment, meaningfulness, closeness and IOS.", "page": "PMC HTML", "locator": "Results > Study 2 (MA), 2nd and 3rd paragraphs; Table 2"},
    {"finding": "Oxytocin rose after both; correlated with closeness only after MDMA; many samples undetectable.", "page": "PMC HTML", "locator": "Results > Physiological measures; Oxytocin correlations"}]),
 ("benzodiazepines", G): card(G, "benzodiazepines", "cross-sectional",
   "Serial cross-sectional analysis of the National Ambulatory Medical Care Survey, 2003-2015 (386 457 adult visits); an erratum (JAMA Netw Open 2019;2(3):e191203) corrected column headings in Tables 1 and 2 only.",
   "National trends in the share of US office-based visits with a benzodiazepine, by specialty and recorded reason, and coprescribing at the same visit.",
   "Numbers of people, doses, long-term use, appropriateness, or outcomes such as overdose.",
   {"n_total": 386457, "recruitment": "Multistage probability sample of nonfederal office-based physicians and their visits.",
    "selection_effects": "Mean physician response 53.5%, weighted; hospital outpatient clinics not covered."},
   {"measurement": "Benzodiazepine noted in the visit record (first 8 medication positions).", "polysubstance": "Coprescribing with opioids and other CNS depressants at the same visit."},
   {"controls": "Specialties and indications compared; 2003 against 2015.", "unmeasured_premorbid": "Not applicable (descriptive)."},
   {"instruments": "NAMCS visit forms: specialty, chief complaints, ICD-9-CM diagnoses, medications.",
    "operationalization": "Benzodiazepine visit rate; indication inferred from recorded complaints and diagnoses.", "n_outcomes_tested": None, "multiplicity_correction": "None for secondary outcomes (stated)."},
   {"effect_sizes": "Weighted percentages with 95% CIs; adjusted odds ratios.", "preregistration": "none"},
   {"results_show": "Benzodiazepine visits doubled; primary care accounted for about half; psychiatry stable; pain-related use more than doubled; coprescribing with opioids quadrupled.",
    "claimed": "Primary care may be the source of the plurality, if not most, of benzodiazepine prescriptions; prescribing patterns should be addressed.",
    "gap_assessment": "minor"},
   {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
   "Claims or prescription-monitoring data on people, with doses, duration and indications recorded at prescribing.",
   {"instrument": "JBI-prevalence", "domains": [
     {"domain": "Sample frame appropriate", "judgment": "yes"},
     {"domain": "Sampling appropriate", "judgment": "yes", "note": "Multistage probability sample."},
     {"domain": "Sample size adequate", "judgment": "yes"},
     {"domain": "Subjects and setting described", "judgment": "yes"},
     {"domain": "Coverage of the identified sample", "judgment": "partial-yes", "note": "Physician response about half; weighted."},
     {"domain": "Valid methods for identification", "judgment": "partial-yes", "note": "Indications inferred from records; first 8 medicines only."},
     {"domain": "Standard measurement", "judgment": "yes"},
     {"domain": "Appropriate statistical analysis", "judgment": "yes", "note": "Survey weights and design."},
     {"domain": "Response rate adequate", "judgment": "partial-yes"}],
    "overall": "low", "reasoning": "A national probability survey analysed with its design; weaknesses are inferred indications and visit-level data."},
   [{"finding": "Benzodiazepine visit rate 3.8% to 7.4%, 2003-2015.", "page": "PMC HTML", "locator": "Results, 2nd paragraph; Table 1"},
    {"finding": "Primary care 52.3% of benzodiazepine visits; psychiatry rate unchanged 29.6% to 30.2%.", "page": "PMC HTML", "locator": "Results > Use by Physician Specialty and Indication, 1st paragraph"},
    {"finding": "Back and chronic pain 3.6% to 8.5%; insomnia unchanged; anxiety and depression 26.6% to 33.5%.", "page": "PMC HTML", "locator": "Results > Use by Physician Specialty and Indication, 2nd paragraph; Table 2"},
    {"finding": "Benzodiazepine with opioid at the same visit 0.5% to 2.0%.", "page": "PMC HTML", "locator": "Results > Coprescribing and Predictors Associated With Use, 1st paragraph"}]),
 ("psilocybin", H): card(H, "psilocybin", "rct",
   "Randomized, quadruple-blind, active placebo-controlled parallel-group trial at one US centre (University of Alabama at Birmingham), 40 adults with cocaine use disorder, manualized psychotherapy in both arms; NCT02037126.",
   "Whether one psilocybin session within psychotherapy, against an active placebo, is followed by more cocaine abstinence over 180 days in this group.",
   "Psilocybin's effect without therapy, in other settings or populations, or confirmatory efficacy (small, unblinded in practice).",
   {"n_total": 40, "recruitment": "Media advertisements for people who use cocaine and want to quit, Birmingham, Alabama, 2015-2023.",
    "selection_effects": "Motivated to quit; without significant comorbidities; mostly Black men around 50 on low incomes."},
   {"measurement": "One oral dose in an all-day supervised session (study condition).", "polysubstance": "Tobacco, alcohol and cannabis use common at baseline (Table 2)."},
   {"controls": "Diphenhydramine active placebo with the same psychotherapy.", "unmeasured_premorbid": "Randomized; groups similar at baseline."},
   {"instruments": "Timeline followback interviews with urinalysis (benzoylecgonine); adverse events per MedDRA.",
    "operationalization": "Percentage of cocaine-abstinent days, complete abstinence through day 180, time to first lapse.", "n_outcomes_tested": 3, "multiplicity_correction": "None (stated)."},
   {"effect_sizes": "β = 28.95 percentage points; OR 18.37 (1.92-2468.17); HR 0.28 (0.13-0.60).", "preregistration": "registered"},
   {"results_show": "More abstinence after psilocybin than placebo, with very wide intervals and unblinding.",
    "claimed": "Psilocybin appeared safe and efficacious; findings hypothesis-generating, needing powered confirmatory trials.",
    "gap_assessment": "minor"},
   {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
   "Larger multicentre trials with blinding checks, independent therapists and fidelity monitoring.",
   {"instrument": "RoB 2", "domains": [
     {"domain": "Randomization process", "judgment": "low", "note": "Random number table; concealed by the Investigational Drug Service."},
     {"domain": "Deviations from intended interventions", "judgment": "some-concerns", "note": "More integration therapy completed in the psilocybin arm."},
     {"domain": "Missing outcome data", "judgment": "low", "note": "4 of 40 lost; coded nonabstinent."},
     {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Self-report checked by urine tests; participants mostly knew their allocation."},
     {"domain": "Selection of the reported result", "judgment": "low", "note": "Registered; outcomes as planned."}],
    "overall": "some-concerns", "reasoning": "Well-conducted small trial; functional unblinding and therapist allegiance are the main concerns."},
   [{"finding": "Abstinent days β = 28.95 (18.22-39.67).", "page": "PMC HTML", "locator": "Results > Outcomes, 1st paragraph"},
    {"finding": "Complete abstinence 6/20 vs 0/20; OR 18.37 (1.92-2468.17).", "page": "PMC HTML", "locator": "Results > Outcomes, 2nd paragraph"},
    {"finding": "HR for lapse 0.28 (0.13-0.60).", "page": "PMC HTML", "locator": "Results > Outcomes, 3rd paragraph"},
    {"finding": "AEs 13/20 vs 2/20; no serious treatment-related AEs.", "page": "PMC HTML", "locator": "Results > Outcomes, 4th paragraph; Table 3"}]),
}
for (folder, ref), cd in cards.items():
    p = ROOT / f"data/study-cards/_incoming/{folder}/sc_{ref}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cd, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
 "cl_mdma_meth_connection": {
  "q": "Does only ecstasy make you feel close to a stranger?",
  "topic": "Myths and facts", "myth_section": "m-stimulants",
  "pages": ["mdma", "methamphetamine"],
  "short": "No, not in one lab: methamphetamine also made healthy young adults like a stranger more and feel closer after small talk, in two small studies.",
  "but": "Each drug was tested in different people, under 20 each, against a dummy pill only; the feelings were their own ratings after one lab chat.",
  "how": [
   "After methamphetamine, feeling close to the partner rose from 5.1 to 6.7 out of 9; after MDMA, from 4.9 to 6.4, a rise too uncertain to count.",
   "Both drugs made people like their partner more and enjoy the chat more than after the dummy pill; the researchers called the methamphetamine result surprising.",
   "Both raised blood pressure, heart rate and wanting more of the drug; only MDMA raised anxiety.",
   "The authors suggest more talking, not a deeper bond, may explain the closeness."],
  "how_src": [[M], [M], [M], [M]],
  "rate": "Two small, well-controlled lab studies, but each drug was tested in different people with one dose, the two were not compared directly, and only feelings after one chat were measured."},
 "cl_benzo_who_prescribes": {
  "q": "Are pills like Valium and Xanax mostly prescribed by psychiatrists, for anxiety?",
  "topic": "Myths and facts", "myth_section": "m-everyday",
  "pages": ["benzodiazepines", "prescription-opioids"],
  "short": "No. In US doctor visits from 2003 to 2015, about half of benzodiazepine visits were with primary care doctors; psychiatrists, about 17 in 100.",
  "but": "It counts visits, not people, ends in 2015, covers only US office-based doctors, and infers each prescription's reason from what was recorded.",
  "how": [
   "Visits with a benzodiazepine doubled, from 3.8 to 7.4 in 100 visits; at psychiatrists the share did not change.",
   "Use linked with back and long-term pain more than doubled; for anxiety and depression it rose modestly, and for sleep problems it did not change.",
   "A benzodiazepine and an opioid painkiller noted at the same visit became four times as common, a mix the authors, citing other studies, call riskier."],
  "how_src": [[G], [G], [G]],
  "rate": "A large, nationally representative survey, but of visits rather than people, with reasons for prescriptions inferred from records, US office-based doctors only, and data ending in 2015."},
 "cl_psi_cocaine": {
  "q": "Could one magic mushroom session help people quit cocaine?",
  "topic": "Myths and facts", "myth_section": "m-psychedelics",
  "pages": ["psilocybin", "cocaine"],
  "short": "In one small trial, it seemed to: 6 of 20 adults given psilocybin with therapy stayed off cocaine through six months, against none of 20.",
  "but": "Most people could tell which pill they had, the trial was small, and the authors call it a lead to test, not proof.",
  "how": [
   "Over six months, the psilocybin group reported about 29 more cocaine-free days in every 100, checked with urine tests.",
   "Both groups had the same talking therapy before and after one all-day clinic session.",
   "No serious side effects; high blood pressure, distress and crying during the session were more common with psilocybin.",
   "Most were Black men around 50 on low incomes, a group under-studied in psychedelic research, the authors say."],
  "how_src": [[H], [H], [H], [H]],
  "rate": "A randomized trial with a comparison pill and urine checks, but only 40 people at one centre, very wide uncertainty, and most could tell which pill they got."},
},
 "tf": {
  "mdma": [
   {"claim": "cl_mdma_meth_connection", "statement": "In a lab study, ecstasy (MDMA) made healthy young adults enjoy small talk with a stranger more than a dummy pill did.",
    "answer": True, "why": "They liked their partner more and found the chat more enjoyable and meaningful. The study was small, and these were their own ratings."},
   {"claim": "cl_mdma_meth_connection", "statement": "Ecstasy is the only drug shown in the lab to make people feel closer to a stranger.",
    "answer": False, "why": "In a matching study, methamphetamine also raised feeling close to a stranger after small talk. The two drugs were tested in different people."}],
  "methamphetamine": [
   {"claim": "cl_mdma_meth_connection", "statement": "In a lab study, methamphetamine made healthy adults feel closer to a stranger they chatted with than a dummy pill did.",
    "answer": True, "why": "Feeling close rose from 5.1 to 6.7 out of 9 in 19 people. These were their own ratings after one 45-minute chat."},
   {"claim": "cl_mdma_meth_connection", "statement": "In that lab study, feeling closer after methamphetamine went along with more oxytocin, the hormone linked with bonding.",
    "answer": False, "why": "Oxytocin rose, but it went with feeling closer only after MDMA, not methamphetamine. Most samples were too low to measure, so this is preliminary."}],
  "benzodiazepines": [
   {"claim": "cl_benzo_who_prescribes", "statement": "In US doctor visits from 2003 to 2015, most visits with a benzodiazepine were with psychiatrists.",
    "answer": False, "why": "About half were with primary care doctors; psychiatrists accounted for about 17 in 100. The survey counted visits, not people."},
   {"claim": "cl_benzo_who_prescribes", "statement": "In US doctor visits, benzodiazepines for back and long-term pain more than doubled from 2003 to 2015.",
    "answer": True, "why": "Among visits for back and chronic pain, the share with a benzodiazepine rose from 3.6 to 8.5 in 100. The reason was inferred from records."}],
  "prescription-opioids": [
   {"claim": "cl_benzo_who_prescribes", "statement": "In US doctor visits from 2003 to 2015, a benzodiazepine and an opioid noted at the same visit became four times as common.",
    "answer": True, "why": "It rose from 0.5 to 2.0 in 100 visits. The authors, citing other studies, say this mix carries greater risks."},
   {"claim": "cl_benzo_who_prescribes", "statement": "In 2015, an opioid was noted at only a few US doctor visits that included a benzodiazepine.",
    "answer": False, "why": "An opioid was also noted at about 26 in 100 visits with a benzodiazepine. The survey counted visits, not people."}],
  "psilocybin": [
   {"claim": "cl_psi_cocaine", "statement": "In a small trial, people given one psilocybin session with therapy had more cocaine-free days than with a comparison pill.",
    "answer": True, "why": "Over six months they reported about 29 more cocaine-free days in every 100, checked with urine tests. It was one trial of 40 adults."},
   {"claim": "cl_psi_cocaine", "statement": "The trial of psilocybin for cocaine use showed that psilocybin works without therapy.",
    "answer": False, "why": "Everyone got the same talking therapy, and psilocybin was given only in a supervised clinic session. The trial cannot show what psilocybin does alone."}],
  "cocaine": [
   {"claim": "cl_psi_cocaine", "statement": "In one trial, 6 of 20 people given psilocybin with therapy stayed off cocaine for six months; none of 20 on a comparison pill did.",
    "answer": True, "why": "Both groups had the same therapy, and urine tests checked their reports. The trial was small, so the true difference is very uncertain."},
   {"claim": "cl_psi_cocaine", "statement": "In the trial of psilocybin for cocaine use, people given psilocybin had serious side effects.",
    "answer": False, "why": "No serious side effects occurred. High blood pressure, distress and crying during the session were more common with psilocybin."}]}}
(ROOT / "data/verification/v65/h34/w1554_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
