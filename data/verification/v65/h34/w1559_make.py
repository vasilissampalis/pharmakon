#!/usr/bin/env python3
"""Writer 1559, batch h34: builds the two answers, their slim cards and plain lines (run with python3 -I from the repo root)."""
import json, pathlib

D = "2026-12-18"
W = "AI reader 1559 (v65 writer)"
LB = W + ", from the PMC full text"
SR_LEE = "PMC full text PMC7552449 (open access; all sections and Tables 1 to 5)"
SR_KET = "PMC full text PMC10825723 (open access; all sections and Tables 1 to 3; Figures 1 and 2 and Supplements 1 and 2 not in the text)"


def A(ref, card, loc, locate, ext, role="supports", sr=None):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate, "extracted": ext,
            "role": role, "anchor_status": "ai-located", "located_by": LB, "located_on": D, "source_read": sr}


def lee(loc, locate, ext, role="supports"):
    return A("lee_2020b", "sc_lee_2020b", loc, locate, ext, role, SR_LEE)


def ket(loc, locate, ext, role="supports"):
    return A("lecornec_2024", "sc_lecornec_2024", loc, locate, ext, role, SR_KET)


def grade(start, rob, inc, ind, imp, pub, cert, reasoning, large=None):
    g = {"starting_level": start, "domains": {
        "risk_of_bias": {"levels": rob[0], "note": rob[1]}, "inconsistency": {"levels": inc[0], "note": inc[1]},
        "indirectness": {"levels": ind[0], "note": ind[1]}, "imprecision": {"levels": imp[0], "note": imp[1]},
        "publication_bias": {"levels": pub[0], "note": pub[1]},
        "large_effect": {"levels": 0, "note": large or "Not large enough to rate up."}, "dose_response": {"levels": 0},
        "plausible_confounding": {"levels": 0}}, "certainty": cert, "reasoning": reasoning}
    return g


# ---------------------------------------------------------------- 1. Prison and jobs (lee_2020b)
c1 = {
    "id": "cl_her_prison_jobs_taiwan",
    "substance": "heroin",
    "section": 12,
    "statement": (
        "In Taiwan, among the 9,120 people sentenced or diverted for illegal heroin use in 2011, found in the national prison register and the "
        "deferred prosecution system (Lee et al., 2020, Substance Abuse Treatment, Prevention, and Policy; population-based cohort from national "
        "records; funded by the Taiwan Food and Drug Administration), those sentenced to prison were more often without a job salary two years "
        "after release than those given deferred prosecution, which in Taiwan means staying in the community and completing methadone "
        "maintenance treatment: 596 of 1,958 (30.44%) against 393 of 2,406 (16.33%) (about 1.9 times the share, editors' calculation). After "
        "adjusting for sex, age, place of residence, earlier employment, education, marital status, drug-use criminal record, schizophrenia, "
        "depression, bipolar disorder and general health, the odds of being without a job salary were 2.30 times as high after prison (95% CI "
        "1.97 to 2.65). Observation and rehabilitation (a stay of under two months; 4,741 people; 17.99% without a job salary) also went with "
        "higher adjusted odds (1.31, 1.13 to 1.52), as did compulsory rehabilitation (15 people, 6 of them without a job salary). The link "
        "depended on whether people had a job before (interaction P < 0.001): among the 7,900 with a job salary in the two years before, prison "
        "went with higher odds of being without one afterwards (the paper reports 4.63, 95% CI 1.22 to 17.57); among the 1,220 without one "
        "before, the type of sentence made no significant difference (prison 1.04, 0.68 to 1.60). Overall, 47.79% of people without a job "
        "salary before were without one two years later, against 16.01% of those who had one. Men, older people, people divorced or widowed and "
        "people with three or more earlier drug-use records were also more often without a job; diagnoses of schizophrenia, depression or "
        "bipolar disorder were not significantly linked. Limits: a records study, not a trial. Prosecutors chose who got deferred prosecution: it "
        "goes to people who tell the prosecutor they intend to stop and whom the prosecutor finds suitable to stay in the community, while "
        "people with a record in the past five years may be prosecuted, so the groups may differ in ways the adjustment does not reach; the "
        "authors name severity of drug use, family income and social support as not measured, nor lower education's role, discouragement and "
        "employers' reluctance to hire people released from prison. A job was judged from national health insurance records (a premium paid "
        "on a salary), so work without a declared salary is not counted. The two years started at deferred prosecution for one group and at "
        "release for the prison group, and employment was measured at one point only; one country's system in 2011. The authors say a causal "
        "link between deferred prosecution and unemployment still has to be shown by other methods. In the paper's Table 2, the unadjusted odds "
        "printed for prison (3.41, 1.21 to 9.65) and for compulsory rehabilitation (2.24, 1.94 to 2.59) each match the other group's counts in "
        "Table 1 (editors' calculation from Table 1: 2.24 for prison, 3.41 for compulsory rehabilitation), and a narrow interval is printed for "
        "the 15-person compulsory group while a very wide one is printed for prison among people with a job before (Table 4), so rows may be "
        "swapped there too: the raw shares above come from the counts, but the exact adjusted sizes, the 4.63 above most of all, are "
        "uncertain. Table 1 also labels the earlier-employment rows 'at two years after index date', though their totals (7,900 and 1,220) are "
        "the before-sentence groups of Tables 3 and 4. This answer leans on the site's answer on compulsory drug treatment and does not repeat "
        "it. Certainty: very low. Status: single study."),
    "population": "Taiwan: 9,120 people in the national prison register and deferred prosecution system who received a sentence or deferred prosecution for illegal heroin use from 1 January to 31 December 2011",
    "exposure": "Prison sentence (1,958); also observation and rehabilitation (4,741) and compulsory rehabilitation (15)",
    "comparator": "Deferred prosecution with a requirement to complete methadone maintenance treatment in the community (2,406)",
    "outcome": "No job salary in national health insurance records two years after the index date (deferred prosecution, or release from prison or a treatment centre)",
    "relation": "is-associated-with",
    "magnitude": ("Without a job salary at two years: prison 30.44%, deferred prosecution 16.33%, observation and rehabilitation 17.99%, compulsory "
                  "rehabilitation 6 of 15. Adjusted odds ratios against deferred prosecution: prison 2.30 (1.97 to 2.65); observation and "
                  "rehabilitation 1.31 (1.13 to 1.52); compulsory rehabilitation 1.87 (1.59 to 2.20) as printed. With a job before: prison 4.63 "
                  "(1.22 to 17.57) as printed; without a job before: prison 1.04 (0.68 to 1.60). Table rows for prison and compulsory "
                  "rehabilitation appear swapped in the unadjusted column (editors' calculation), so adjusted sizes are uncertain."),
    "evidence": [
        lee("Method > Sample, 1st paragraph",
            "There were 2406 deferred prosecutions with MMT requirement, 4741 observation and rehabilitation",
            "Population-based cohort: people with illegal heroin use in the national prison register and deferred prosecution system who "
            "received a sentence from January 1 to December 31, 2011: 2406 deferred prosecutions with a methadone maintenance treatment (MMT) "
            "requirement, 4741 observation and rehabilitation, 15 compulsory rehabilitation and 1958 prison sentences; all followed until 2 "
            "years after the index date, which is the date of deferred prosecution, release from prison or release from the treatment centres."),
        lee("Background, 4th paragraph",
            "the prosecutor thought that he / she was suitable to stay in the community",
            "A person first seized who tells the prosecutor of an intention to quit, and whom the prosecutor finds suitable to stay in the "
            "community, receives deferred prosecution and must complete MMT; one who does not express that intention receives observation and "
            "rehabilitation of less than 2 months; one judged after evaluation to tend to continue using receives compulsory rehabilitation of "
            "more than 6 months, at most 1 year. People reoffending within 5 years may be prosecuted, though prosecutors can still give deferred "
            "prosecution if they state an intention to quit.", "qualifies"),
        lee("Method > National Health Insurance in Taiwan, 1st paragraph",
            "The insurance premium was used as a proxy indicator of employment status",
            "Employment was judged from National Health Insurance premium data, classed as with or without a job salary; people with a fixed "
            "premium (social welfare recipients, including low-income people and veterans) or insured as dependants of family members were "
            "counted as without a job salary. The insurance covered 99.6% of people by December 2010.", "qualifies"),
        lee("Table 1, rows 'Type of sentencing'",
            "Sentenced to prison | 596 (30.44) | 1362 (69.56)",
            "No job salary two years after the index date, by type of sentencing (of 9120; 1848 without a job salary in all): deferred "
            "prosecution 393 (16.33%), with 2013 (83.67%); observation and rehabilitation 853 (17.99%); compulsory rehabilitation 6 (40.00%), "
            "with 9; prison 596 (30.44%), with 1362 (69.56%); P < 0.001. Prison 1958 and deferred prosecution 2406 in all (editors' "
            "calculation: 30.44 / 16.33 = about 1.9 times the share)."),
        lee("Results > Risk factors associated with unemployment status among illegal heroin users, 1st paragraph; Table 2, rows 'Type of sentencing'",
            "the unemployment rate at 2 years of those sentenced to prison was 2.30 times",
            "Adjusted for gender, age, type of residence, previous employment status, education, marital status, drug-use criminal record, "
            "schizophrenia, depression, bipolar and Charlson comorbidity score: prison against deferred prosecution, adjusted odds ratio 2.30 "
            "(95% CI 1.97–2.65), P < 0.001; observation and rehabilitation and compulsory rehabilitation also higher (Table 2 adjusted: 1.31, "
            "1.13–1.52; 1.87, 1.59–2.20). Males, older people, those without a job before, divorced or widowed and those with more earlier "
            "drug-use records were at higher risk; mental illnesses and the comorbidity score were not significantly associated (all p > 0.05)."),
        lee("Results > Stratified analysis by prior unemployment status, 1st paragraph; Tables 3 and 4, rows 'Sentenced to prison'",
            "There was a significant interaction between prior employment status and type of sentence",
            "Interaction between prior employment and type of sentence, P < 0.001. Among those without a job before (Table 3, n = 1220) the "
            "type of sentence made no significant difference (prison adjusted odds ratio 1.04, 0.68–1.60, P = 0.849). Among those with a job "
            "before (Table 4, n = 7900), prison against deferred prosecution adjusted odds ratio 4.63 (95% CI 1.22–17.57), P = 0.024."),
        lee("Table 1, rows 'Insurance premium at two years after index date'",
            "Without job salary | 583 (47.79) | 637 (52.21)",
            "Rows labelled 'Insurance premium at two years after index date' in Table 1: with job salary, 1265 (16.01%) without a job salary at "
            "two years and 6635 (83.99%) with one; without job salary, 583 (47.79%) and 637 (52.21%). Their totals, 7900 and 1220, are the "
            "sizes of the groups employed and unemployed before sentencing in Tables 3 and 4 (editors' reading: the label should read 'before').",
            "qualifies"),
        lee("Table 2, rows 'Type of sentencing' (un-adjusted column)",
            "Sentenced to prison | 3.41 (1.21–9.65) | 0.021 | 2.30 (1.97–2.65)",
            "Table 2 unadjusted odds ratios against deferred prosecution: observation and rehabilitation 1.12 (0.99–1.28); compulsory "
            "rehabilitation 2.24 (1.94–2.59); prison 3.41 (1.21–9.65). Adjusted: compulsory rehabilitation 1.87 (1.59–2.20), prison 2.30 "
            "(1.97–2.65). Table 4 (with a job before): compulsory rehabilitation adjusted 2.07 (1.73–2.47), prison 4.63 (1.22–17.57). Editors' "
            "calculation from Table 1 counts: crude odds ratio prison (596/1362)/(393/2013) = 2.24; compulsory rehabilitation (6/9)/(393/2013) "
            "= 3.41; observation (853/3888)/(393/2013) = 1.12; so the unadjusted rows for prison and compulsory rehabilitation appear swapped, "
            "and the narrow intervals for a 15-person group suggest the other columns may be too.", "qualifies"),
        lee("Discussion, 7th paragraph",
            "Several crucial confounding factors could not be included in this study",
            "Limits named by the authors: severity of the substance use disorder, family income and social support could not be included; "
            "employment was tracked only at 2 years after release; lower education, discouraged workers and social discrimination (employers "
            "prefer someone with no criminal record to a released prisoner) were not in the database; results to be read with caution.",
            "qualifies"),
        lee("Conclusion, 1st paragraph",
            "such a conclusion of the causal relationship between the deferred prosecution policy",
            "The authors write that a causal relationship between the deferred prosecution policy and the risk of unemployment should be proved "
            "by social experiments or other methods; for people unemployed before arrest, the four types of sentence made no significant "
            "difference.", "qualifies"),
        lee("Acknowledgments",
            "This research was supported by the Taiwan Food and Drug Administration",
            "Funded by the Taiwan Food and Drug Administration (105TFDA-N-005)."),
    ],
    "grade": grade(
        "low",
        (1, "Records study in which prosecutors chose the sentence, partly on the person's stated intention to stop and on earlier records; "
            "severity of drug use, family income and social support unmeasured; employment judged from insurance premiums; follow-up starts at "
            "different events for different groups; rows in Tables 2 and 4 appear mislabelled."),
        (0, "One cohort; rated as worded, with the subgroup difference by earlier employment stated."),
        (0, "Rated as worded: Taiwan's sentencing system in 2011, salaried employment only."),
        (0, "Large national cohort; the overall interval is clear of no difference. The subgroup figure of 4.63 is imprecise and possibly "
            "mislabelled, and is stated as such."),
        (0, "Not assessable for one study."),
        "very-low",
        "Observational evidence starts low; rated down once for risk of bias (sentence chosen by prosecutors on grounds linked to the outcome, "
        "unmeasured severity and support, table inconsistencies): very low for the link between a prison sentence and being without a job "
        "salary two years later. The answer says 'went with', never 'caused'.",
        large="An adjusted odds ratio of 2.30, with doubt over the printed rows, does not warrant rating up."),
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D,
                   "change": "New answer drafted from the PMC full text of Lee et al. (2020) by the v65 writer (batch h34)."}],
    "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
    "plain": (
        "Many people think prison sets people who use heroin straight. In Taiwan's national records it went the other way. Among about 9,100 "
        "people whose heroin-use cases were settled in 2011, 30 in 100 of those sent to prison had no salaried job two years after release, "
        "against 16 in 100 of those whose prosecution was put off on condition that they finish methadone treatment while living at home. "
        "The gap held after the researchers allowed for age, earlier jobs, earlier drug records and health. It showed among people who had a "
        "job before; for people who had no job before, the kind of sentence made no clear difference. This is a records study, not a trial: "
        "prosecutors chose who went to prison, and how heavy someone's drug use was went unmeasured, so it shows a link, not proof that prison "
        "caused the lost jobs. Jobs were judged from health insurance records, so work without a declared salary was missed, and some figures "
        "in the paper's tables look mislabelled, so the exact size of the gap is uncertain."),
}

# ---------------------------------------------------------------- 2. Ketamine against morphine in ambulances (lecornec_2024)
c2 = {
    "id": "cl_ket_ambulance_injury_pain",
    "substance": "ketamine",
    "section": 12,
    "statement": (
        "In France, among 251 adults with injury pain rated 5 or more out of 10, treated by 11 emergency medical services whose mobile teams "
        "include an emergency doctor (KETAMORPH trial, November 2017 to November 2022; Le Cornec et al., 2024, JAMA Network Open; randomized, "
        "single-blind: patients did not know which drug they got, the doctors did; no funding or conflict-of-interest statement in the PMC "
        "text read), ketamine into a vein at a sub-dissociative amount eased pain about as much as morphine into a vein over 30 minutes. Pain "
        "scores fell by a mean of 3.7 points out of 10 with ketamine and 3.8 with morphine in the per-protocol analysis (109 and 105 patients; "
        "difference 0.1, 95% CI −0.7 to 0.9) and by 3.6 against 3.8 among all 251 as randomized (difference 0.2, −0.5 to 0.9); both stayed "
        "inside the trial's pre-set margin of 1.3 points, so ketamine was shown not to be worse (noninferior), not better. Rescue pain relief "
        "was given to 5 of 120 (4.2%) with ketamine and 4 of 113 (3.5%) with morphine (P = .80). Ketamine brought more side effects in the "
        "first 30 minutes: 49 of 120 people (40.8%) against 19 of 113 (16.8%) (risk difference 24.0 percentage points, 12.8 to 35.2). The most "
        "common with ketamine were emergence phenomena (the table counts unpleasant mood, agitation and hallucinations under this heading; 24 "
        "of 120, 20.0%, against 1 of 113) and visual disturbance (21 of 120, 17.5%, against 5 of 113, 4.4%); with morphine, nausea (12 of 113, "
        "10.6%, against 8 of 120, 6.7%, with ketamine). No severe adverse event led to withdrawal from the study and no adverse event needed "
        "treatment. At 15 minutes, pulse and blood pressure rose slightly with ketamine and fell with morphine (differences: systolic 6.5 mm "
        "Hg, 1.2 to 11.9; diastolic 4.6, 0.2 to 9.1; pulse 3.4 beats a minute, 0.3 to 6.5) and the consciousness score fell slightly more with "
        "ketamine (−0.2 against −0.02 on a scale of 3 to 15), although the text reports no significant differences in vital signs and the "
        "abstract none that are clinically meaningful. Limits: one trial in one country, with a doctor in every ambulance team, which the "
        "authors say makes it less relevant to services without one; morphine was given in the small starting amounts of French "
        "recommendations, which may give slower relief; the doctors knew which drug they gave, which could bias care; the trial was built to "
        "show ketamine is not worse, and it was not shown better on any secondary measure (its faster fall in pain was not significant, P = "
        ".14); follow-up ended on arrival in hospital, where people given ketamine may then have received opioids; people with unstable vital "
        "signs, head injury with raised pressure in the skull, pregnancy, acute psychiatric illness and several heart, kidney and liver "
        "conditions were excluded. The trial did not study addiction or use outside medicine: the authors' remark that ketamine has low "
        "addiction liability rests on an animal study they cite. Amounts were given by doctors as medical treatment and are study conditions "
        "only. Certainty: moderate. Status: single study."),
    "population": "251 adults (median age 51) with acute injury pain rated 5 or more of 10, fully conscious and with stable vital signs, treated by 11 physician-staffed out-of-hospital emergency medical services in France, 2017 to 2022",
    "exposure": "Ketamine into a vein at sub-dissociative amounts, repeated until relief, a serious adverse event or arrival in hospital (128 randomized)",
    "comparator": "Morphine into a vein in the small repeated amounts of French recommendations (123 randomized)",
    "outcome": "Change in self-rated pain (0 to 10) from before the drug to 30 minutes later; rescue pain relief; vital signs; adverse events until arrival in hospital",
    "relation": "does-not-detectably-change",
    "magnitude": ("Mean pain change at 30 minutes: ketamine −3.7, morphine −3.8 (per protocol; difference 0.1, 95% CI −0.7 to 0.9); all randomized "
                  "−3.6 against −3.8 (difference 0.2, −0.5 to 0.9); noninferiority margin 1.3. Adverse events in 30 minutes: ketamine 40.8%, "
                  "morphine 16.8% (risk difference 24.0 points, 12.8 to 35.2); emergence phenomena 20.0% against 0.9%; visual disturbance "
                  "17.5% against 4.4%; nausea 6.7% against 10.6%. None needed treatment."),
    "evidence": [
        ket("Methods > Study Design, 1st paragraph",
            "involved 11 out-of-hospital emergency medical services (EMS) centers in France",
            "Prospective, multicentre, single-blind, noninferiority randomized clinical trial, November 23, 2017 to November 26, 2022, in 11 "
            "out-of-hospital emergency medical services centres in France; each mobile intensive care unit has at least an ambulance driver, a "
            "nurse and an emergency physician. Participants were blinded to the study arm; the physicians managing pain were not."),
        ket("Methods > Patient Population, 1st paragraph",
            "reporting acute traumatic pain with a verbal numeric rating scale pain score of 5",
            "Eligible: aged 18 or older, Glasgow Coma Scale 15, acute traumatic pain scored 5 or more on an 11-point scale (0 to 10). Excluded: "
            "unstable vital signs, pregnancy, breast-feeding, allergy to either drug, acute pulmonary oedema or heart failure, acute coronary "
            "syndrome or unstable ischaemic heart disease, renal or hepatic insufficiency, morphine already received for the same pain or acute "
            "psychiatric illness, need for emergency fracture or joint reduction, head injury with acute intracranial hypertension, or taking "
            "buprenorphine, nalbuphine, pentazocine or naltrexone.", "qualifies"),
        ket("Results > Baseline Characteristics, 1st paragraph; Table 1, rows 'Sex' and 'Age, y'",
            "The population of the per-protocol analysis consisted of 109 patients",
            "251 enrolled (median age 51, IQR 34–69); of 247 with data, 111 women (44.9%) and 136 men (55.1%); 128 in the ketamine group and "
            "123 in the morphine group; per-protocol population 109 ketamine and 105 morphine. Groups well balanced except history of diabetes "
            "and coronary heart disease."),
        ket("Results > Primary Outcome, 1st paragraph; Methods > Statistical Analysis, 1st paragraph",
            "the mean change in pain score between drug administration and 30 minutes later",
            "Per protocol: mean pain change at 30 minutes −3.7 (95% CI −4.2 to −3.2) with ketamine and −3.8 (−4.2 to −3.4) with morphine, "
            "difference 0.1 (−0.7 to 0.9); upper limit below the noninferiority threshold. Intention to treat: −3.6 against −3.8, difference "
            "0.2 (−0.5 to 0.9); noninferiority also shown. Noninferiority accepted if the upper limit of the CI of the difference was lower "
            "than 1.3 (Methods > Statistical Analysis)."),
        ket("Results > Secondary Outcomes, 1st and 2nd paragraphs",
            "The incidence of rescue analgesia was low and did not differ",
            "Faster pain reduction with ketamine (−0.09 against −0.07 points per minute; difference 0.02, P = .14, not significant). No "
            "significant difference at 45 or 60 minutes (few patients). Text: no significant differences in vital signs between groups. Rescue "
            "analgesia: ketamine 5 of 120 (4.2%), morphine 4 of 113 (3.5%), P = .80."),
        ket("Table 2, rows 'Pulse rate', 'Systolic blood pressure', 'Diastolic blood pressure' and 'GCS score', T15 mean change",
            "3.2 (−1.1 to 7.4) | −3.4 (−6.6 to −0.2) | 6.5 (1.2 to 11.9)",
            "Mean change from enrolment to 15 minutes, ketamine against morphine (difference, P): pulse 0.85 against −2.6 beats a minute (3.4, "
            "0.3 to 6.5, P = .03); systolic pressure 3.2 against −3.4 mm Hg (6.5, 1.2 to 11.9, P = .02); diastolic pressure 3.6 against −1.0 "
            "(4.6, 0.2 to 9.1, P = .04); Glasgow Coma Scale −0.2 against −0.02 (−0.2, −0.3 to −0.1, P = .01). At 30 minutes none of these "
            "differences was significant.", "qualifies"),
        ket("Results > Adverse Events Analysis, 1st paragraph; Table 3",
            "the ketamine group had adverse events reported in 49 of 120 patients",
            "Thirty minutes after the study drug: adverse events in 49 of 120 with ketamine (40.8%, 32.0%–49.6%) and 19 of 113 with morphine "
            "(16.8%, 10.4%–25.0%); risk difference 24.0% (12.8%–35.2%). Most common: emergence phenomenon with ketamine (24 of 120, 20.0%), "
            "nausea with morphine (12 of 113, 10.6%). No severe adverse event requiring withdrawal; no patient required intervention for an "
            "adverse event."),
        ket("Table 3, rows 'Nausea', 'Visual disturbance' and 'Emergence phenomenon', and note b",
            "Emergence phenomenonb | 24 | 20.0 (12.8 to 27.2) | 1",
            "Ketamine (n = 120) against morphine (n = 113): nausea 8 (6.7%) against 12 (10.6%); visual disturbance 21 (17.5%) against 5 "
            "(4.4%), risk difference 13.1 (5.3 to 20.9); emergence phenomenon 24 (20.0%) against 1 (0.9%), risk difference 19.1 (11.7 to "
            "26.5). Note b: emergence phenomenon includes symptoms such as dysphoria, agitation and hallucinations."),
        ket("Discussion > Limitations, 1st paragraph",
            "the presence of a physician in the ambulance team may make the results",
            "Limits named by the authors: a physician in the ambulance team makes the results less relevant for US services; morphine amounts "
            "followed French recommendations with a small starting amount that may give less rapid relief; single-blind design could have "
            "introduced performance bias; noninferiority design, with no superiority shown on secondary clinical end points; follow-up limited "
            "to the out-of-hospital period, and people in the ketamine arm may have received opioids in hospital.", "qualifies"),
        ket("Discussion, 4th paragraph",
            "In an animal model, ketamine administration did not establish key addictionlike behavior",
            "The authors' statement that ketamine has low addiction liability rests, in this paragraph, on a cited animal study in which ketamine "
            "did not establish addiction-like behaviour; the trial itself measured no addiction outcome.", "qualifies"),
    ],
    "grade": grade(
        "high",
        (1, "Single-blind: the doctors who chose and adjusted amounts knew the drug (the authors name possible performance bias); the primary "
            "analysis is per protocol (214 of 251), though the intention-to-treat result agrees."),
        (0, "One trial; rated as worded."),
        (0, "Rated as worded: French physician-staffed ambulances, morphine in small starting amounts, adults with stable vital signs, 30 "
            "minutes of pain relief and side effects until hospital arrival."),
        (0, "The interval of the difference (−0.7 to 0.9) lies inside the 1.3-point margin; the difference in side effects is clear."),
        (0, "Registered trial (NCT03236805); not assessable for one trial."),
        "moderate",
        "Randomized evidence starts high; rated down once for risk of bias (clinicians unblinded): moderate that ketamine eased injury pain about "
        "as much as morphine over 30 minutes in this setting and brought more short-lived side effects. Not shown better; nothing about "
        "addiction or use outside medicine."),
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D,
                   "change": "New answer drafted from the PMC full text of Le Cornec et al. (2024) by the v65 writer (batch h34)."}],
    "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
    "plain": (
        "Many people know ketamine only as a party drug. In a French trial, it eased injury pain in the ambulance about as well as morphine. "
        "Among 251 adults hurt badly enough to rate their pain 5 or more out of 10, pain fell by almost 4 points out of 10 within half an hour "
        "with either drug. Ketamine was shown not to be worse, not to be better. It did bring more side effects: 41 in 100 people given "
        "ketamine had one in the first half hour, against 17 in 100 given morphine. With ketamine these were most often unpleasant feelings, "
        "agitation or hallucinations, and disturbed vision; with morphine, sickness. None was severe and none needed treatment. This was one "
        "trial, in ambulances with a doctor on board, where the doctors knew which drug they gave, and people were followed only until they "
        "reached hospital. It says nothing about ketamine outside medical care."),
}

# ---------------------------------------------------------------- plain lines and cards
simple = {
    "claims": {
        "cl_her_prison_jobs_taiwan": {
            "q": "Does prison help people who use heroin get back on their feet?",
            "pages": ["heroin", "general"],
            "short": "Not in Taiwan's records: two years on, 30 in 100 people jailed for heroin use had no salaried job, against 16 in 100 sent to methadone treatment instead.",
            "but": "This is a records study, not a trial: prosecutors chose who went to prison, so the people jailed may have differed in ways the researchers could not measure.",
            "how": [
                "The gap held after allowing for age, earlier jobs, earlier drug records and health: the odds of having no salaried job were about 2.3 times as high after prison.",
                "It showed among people who had a job before; for those with no job before, the type of sentence made no clear difference.",
                "Jobs were judged from health insurance records, so work without a declared salary was not counted.",
                "Some figures in the paper's tables look mislabelled, so the exact size of the gap is uncertain; the raw shares come from the counts.",
            ],
            "how_src": [["lee_2020b"], ["lee_2020b"], ["lee_2020b"], ["lee_2020b"]],
            "rate": "Very low: one records study in one country, where prosecutors chose who went to prison, how heavy people's drug use was went unmeasured, and some table figures look mislabelled.",
            "topic": "Myths and facts",
            "myth_section": "m-policy",
        },
        "cl_ket_ambulance_injury_pain": {
            "q": "Can ketamine ease injury pain in an ambulance as well as morphine?",
            "pages": ["ketamine", "prescription-opioids"],
            "short": "Yes, in one French trial: among 251 injured adults, pain fell almost 4 points out of 10 in half an hour with either drug.",
            "but": "Ketamine brought more side effects: 41 in 100 had one in the first half hour, against 17 in 100 on morphine, though none needed treatment.",
            "how": [
                "Ketamine was shown not to be worse than morphine, not to be better.",
                "With ketamine the most common side effects were unpleasant feelings, agitation or hallucinations (20 in 100) and disturbed vision (about 18 in 100); with morphine, sickness.",
                "Every ambulance team had a doctor, and the doctors knew which drug they gave.",
                "People were followed only until they reached hospital, where some may then have been given opioids.",
            ],
            "how_src": [["lecornec_2024"], ["lecornec_2024"], ["lecornec_2024"], ["lecornec_2024"]],
            "rate": "Moderate: a randomized trial of 251 people, but only one, in French ambulances with a doctor on board, where the doctors knew which drug they gave.",
            "topic": "Myths and facts",
            "myth_section": "m-psychedelics",
        },
    },
    "tf": {
        "heroin": [
            {"claim": "cl_her_prison_jobs_taiwan",
             "statement": "In Taiwan's records, people jailed for heroin use more often lacked a salaried job two years later than those sent to methadone treatment.",
             "answer": True,
             "why": "30 in 100 against 16 in 100. It is a records study, so it shows a link, not proof that prison caused it."},
            {"claim": "cl_her_prison_jobs_taiwan",
             "statement": "In Taiwan's records, people with no job before their heroin case did worse after prison than after methadone treatment.",
             "answer": False,
             "why": "For people with no job before, the type of sentence made no clear difference. The gap showed among those who had a job before."},
        ],
        "general": [
            {"claim": "cl_her_prison_jobs_taiwan",
             "statement": "In a Taiwan study, a prison sentence for heroin use went with better job chances than methadone treatment in the community.",
             "answer": False,
             "why": "It went the other way: 30 in 100 jailed had no salaried job two years later, against 16 in 100 sent to methadone treatment. A link, not proof."},
            {"claim": "cl_her_prison_jobs_taiwan",
             "statement": "In a Taiwan study, the job gap after prison for heroin use held after allowing for age, earlier jobs and drug records.",
             "answer": True,
             "why": "The odds of having no salaried job were about 2.3 times as high after prison. Prosecutors chose who went to prison, so other differences may remain."},
        ],
        "ketamine": [
            {"claim": "cl_ket_ambulance_injury_pain",
             "statement": "In a French ambulance trial, ketamine eased injury pain about as much as morphine.",
             "answer": True,
             "why": "Pain fell almost 4 points out of 10 in half an hour with either drug. Ketamine was shown not worse, not better."},
            {"claim": "cl_ket_ambulance_injury_pain",
             "statement": "In a French ambulance trial, ketamine caused no more side effects than morphine.",
             "answer": False,
             "why": "41 in 100 people given ketamine had a side effect in the first half hour, against 17 in 100 given morphine. None needed treatment."},
        ],
        "prescription-opioids": [
            {"claim": "cl_ket_ambulance_injury_pain",
             "statement": "In a French ambulance trial, morphine eased injury pain clearly better than ketamine.",
             "answer": False,
             "why": "Pain fell almost 4 points out of 10 with either drug, a difference of about a tenth of a point. It was one trial, in ambulances with a doctor."},
            {"claim": "cl_ket_ambulance_injury_pain",
             "statement": "In a French ambulance trial, sickness was the most common side effect of morphine.",
             "answer": True,
             "why": "About 11 in 100 people given morphine felt sick. Side effects were more common overall with ketamine."},
        ],
    },
}

# ---------------------------------------------------------------- slim cards
card_lee = {
    "id": "sc_lee_2020b", "substance": "heroin", "reference": "lee_2020b", "design": "retrospective-cohort",
    "design_detail": "Taiwanese national population-based cohort from linked records (prison register, deferred prosecution system, health insurance, population and police registers), sentences of 2011, outcome two years after the index date.",
    "can_establish": "Whether the type of sentence for heroin use goes with being without a salaried job two years later in Taiwan's records.",
    "cannot_establish": "That prison causes unemployment (prosecutors chose sentences; severity, income and support unmeasured); work without a declared salary.",
    "sample": {"n_total": 9120,
               "recruitment": "Everyone in the national prison register and deferred prosecution system sentenced or diverted for illegal heroin use in 2011 (Method > Sample).",
               "selection_effects": "Deferred prosecution given to people stating an intention to quit and judged suitable by the prosecutor; recidivists may be prosecuted."},
    "exposure": {"measurement": "Type of sentence from the registers: deferred prosecution with methadone maintenance (2406), observation and rehabilitation (4741), compulsory rehabilitation (15), prison (1958).",
                 "polysubstance": "Not recorded."},
    "comparison": {"controls": "Deferred prosecution with methadone maintenance treatment.",
                   "unmeasured_premorbid": "Severity of drug use, family income, social support, employers' discrimination (Discussion, 7th paragraph)."},
    "outcomes": {"instruments": "National Health Insurance premium category as a proxy for a job salary.",
                 "operationalization": "Without a job salary two years after the index date (deferred prosecution or release).",
                 "n_outcomes_tested": 1, "multiplicity_correction": "None."},
    "analysis": {"effect_sizes": "Prison vs deferred prosecution AOR 2.30 (1.97–2.65); with a job before 4.63 (1.22–17.57); without a job before 1.04 (0.68–1.60), as printed.",
                 "covariates": "Sex, age, residence, earlier employment, education, marital status, drug-use criminal record, schizophrenia, depression, bipolar, Charlson score.",
                 "preregistration": "none"},
    "interpretation_gap": {"results_show": "Prison went with more people without a job salary two years later, among those employed before; the unadjusted rows for prison and compulsory rehabilitation in Table 2 appear swapped.",
                           "claimed": "The title says prison sentencing 'increases' the risk; the conclusion says causation still has to be proved.",
                           "gap_assessment": "minor"},
    "replication": {"status": "not-attempted"},
    "funding": {"funder": "Taiwan Food and Drug Administration (105TFDA-N-005) (Acknowledgments).", "declared_conflicts": "None found in the PMC text read."},
    "what_would_settle_it": "Studies where sentencing varies for reasons unrelated to the person (e.g. by judge or policy change), with employment from tax or work records.",
    "risk_of_bias": {"instrument": "ROBINS-E", "domains": [
        {"domain": "Confounding", "judgment": "high", "note": "Sentence chosen by prosecutors on stated intention and records; severity and support unmeasured."},
        {"domain": "Measurement of outcomes", "judgment": "some-concerns", "note": "Insurance premium as a proxy for a salaried job."},
        {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Table rows for prison and compulsory rehabilitation appear swapped (editors' calculation)."}],
        "overall": "high", "reasoning": "Confounding by the grounds of sentencing, plus reporting errors in the tables."},
    "key_findings": [
        {"finding": "Without a job salary at two years: prison 596 (30.44%), deferred prosecution 393 (16.33%).", "page": "PMC HTML", "locator": "Table 1, rows 'Type of sentencing'"},
        {"finding": "Adjusted odds ratio prison vs deferred prosecution 2.30 (1.97–2.65).", "page": "PMC HTML", "locator": "Results > Risk factors associated with unemployment status (2nd subsection of Results), 1st paragraph; Table 2"},
        {"finding": "Interaction with earlier employment; no difference by sentence among those without a job before; 4.63 among those with one (as printed).", "page": "PMC HTML", "locator": "Results > Stratified analysis by prior unemployment status, 1st paragraph; Tables 3 and 4"},
        {"finding": "Table 2 unadjusted rows for prison and compulsory rehabilitation match each other's Table 1 counts (editors' calculation).", "page": "PMC HTML", "locator": "Table 2, rows 'Type of sentencing'; Table 1"}],
    "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": SR_LEE + "."},
}
card_ket = {
    "id": "sc_lecornec_2024", "substance": "ketamine", "reference": "lecornec_2024", "design": "rct",
    "design_detail": "KETAMORPH: multicentre, single-blind (patients blinded), noninferiority randomized trial in 11 French physician-staffed out-of-hospital emergency services, 2017–2022; NCT03236805.",
    "can_establish": "Whether ketamine into a vein relieves injury pain over 30 minutes about as well as morphine into a vein in this setting, and how side effects compare until hospital arrival.",
    "cannot_establish": "Superiority; effects after hospital arrival; services without a physician; addiction or use outside medicine.",
    "sample": {"n_total": 251,
               "recruitment": "Adults with acute traumatic pain scored 5 or more, GCS 15, attended by 11 French EMS centres (Methods > Patient Population).",
               "selection_effects": "Unstable vital signs, head injury with raised intracranial pressure, pregnancy, acute psychiatric illness and several organ conditions excluded."},
    "exposure": {"measurement": "Ketamine into a vein in repeated sub-dissociative amounts, adjusted by the physician, until relief, a serious adverse event or hospital arrival.",
                 "polysubstance": "12.6% reported use of another psychoactive drug (Table 1)."},
    "comparison": {"controls": "Morphine into a vein in small repeated amounts per French recommendations.",
                   "unmeasured_premorbid": "Randomized; diabetes and coronary heart disease history more frequent in the ketamine group."},
    "outcomes": {"instruments": "Self-rated verbal numeric pain scale 0–10; vital signs; adverse events recorded by physicians every 15 minutes.",
                 "operationalization": "Mean change in pain from before the drug to 30 minutes; noninferiority margin 1.3.",
                 "n_outcomes_tested": 6, "multiplicity_correction": "None (secondary outcomes)."},
    "analysis": {"effect_sizes": "Per protocol −3.7 vs −3.8, difference 0.1 (−0.7 to 0.9); ITT difference 0.2 (−0.5 to 0.9). Adverse events 40.8% vs 16.8%.",
                 "covariates": "Centre as random effect.", "preregistration": "registered"},
    "interpretation_gap": {"results_show": "Ketamine not worse than morphine for pain at 30 minutes; more adverse events, none needing treatment; small vital-sign differences at 15 minutes in Table 2.",
                           "claimed": "Ketamine is an opioid-reduction alternative with 'low addiction liability' (the latter from an animal study); text says vital signs did not differ.",
                           "gap_assessment": "minor"},
    "replication": {"status": "not-attempted"},
    "funding": {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
    "what_would_settle_it": "Double-blind trials in services without physicians, with follow-up through hospital care and of later opioid use.",
    "risk_of_bias": {"instrument": "RoB 2", "domains": [
        {"domain": "Randomization process", "judgment": "low", "note": "Computer list, stratified by centre, sealed envelopes."},
        {"domain": "Deviations from intended interventions", "judgment": "some-concerns", "note": "Clinicians unblinded and dosed by judgment."},
        {"domain": "Missing outcome data", "judgment": "some-concerns", "note": "Per-protocol 214 of 251; ITT result agrees."},
        {"domain": "Measurement of the outcome", "judgment": "low", "note": "Patient-rated pain, patients blinded."}],
        "overall": "some-concerns", "reasoning": "Open to clinicians; patient-rated primary outcome."},
    "key_findings": [
        {"finding": "Pain change at 30 minutes −3.7 vs −3.8 (per protocol), −3.6 vs −3.8 (ITT); noninferior.", "page": "PMC HTML", "locator": "Results > Primary Outcome, 1st paragraph"},
        {"finding": "Rescue analgesia 4.2% vs 3.5%; faster pain fall not significant (P = .14).", "page": "PMC HTML", "locator": "Results > Secondary Outcomes, 1st and 2nd paragraphs"},
        {"finding": "Adverse events 49/120 (40.8%) vs 19/113 (16.8%); emergence 20.0% vs 0.9%; visual 17.5% vs 4.4%; nausea 6.7% vs 10.6%; none needed intervention.", "page": "PMC HTML", "locator": "Results > Adverse Events Analysis, 1st paragraph; Table 3"},
        {"finding": "At 15 minutes, small higher pulse and blood pressure and lower GCS with ketamine (P .01 to .04).", "page": "PMC HTML", "locator": "Table 2"}],
    "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": SR_KET + "."},
}

R = pathlib.Path(".")
(R / "data/claims/_incoming/v65_w1559.json").write_text(json.dumps([c1, c2], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(R / "data/verification/v65/h34/w1559_simple.json").write_text(json.dumps(simple, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for sub, card in (("heroin", card_lee), ("ketamine", card_ket)):
    p = R / f"data/study-cards/_incoming/{sub}/{card['id']}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(card, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("written")
