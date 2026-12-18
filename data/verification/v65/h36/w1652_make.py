#!/usr/bin/env python3
"""Writer 1652, batch h36: builds data/claims/_incoming/v65_w1652.json (run: python3 -I this file, from the repo root)."""
import json

D = "2026-12-18"
BY = "AI reader 1652 (v65 writer), from the PDF"
SRC_M = "PMC full text (open access), https://pmc.ncbi.nlm.nih.gov/articles/PMC10467359/, read in the prepared text pmc.txt"
SRC_E = "PMC full text (open access), https://pmc.ncbi.nlm.nih.gov/articles/PMC12920121/, read in the prepared text pmc.txt"


def a(ref, loc, locate, extracted, src, role="supports", quote=None):
    e = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
         "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
         "source_read": src}
    if quote:
        e["quote"] = quote
    return e


def dom(levels, note=None):
    d = {"levels": levels}
    if note:
        d["note"] = note
    return d


M = "mcgraw_2023"
metals = {
    "id": "cl_can_metals_blood",
    "substance": "cannabis",
    "section": 9,
    "statement": (
        "In a US national survey with blood and urine tests (NHANES, seven cycles from 2005 to 2018; 7,254 adults; McGraw et al., 2023), "
        "the 358 adults who said they had used marijuana in the past 30 days and showed no sign of tobacco use (not smoking cigarettes by their own "
        "report, or blood cotinine at or below 10 ng/mL) had higher blood cadmium and blood lead than the 4,666 adults who used neither "
        "(no marijuana in the past 30 days and no tobacco), after adjustment for age, sex, race and ethnicity, education, kidney function and survey cycle. "
        "The paper prints the adjusted estimates as 1.22 μg/L higher blood cadmium (95% CI 1.11 to 1.34; p<0.001) and 1.27 μg/dL higher blood lead "
        "(1.07 to 1.50; p=0.006); urine cadmium was also higher (1.18 μg/g, 1.06 to 1.31; p=0.004), while the rise in urine lead (1.21 μg/g, 0.99 to 1.50; "
        "p=0.06) was not statistically significant, although the authors describe it as consistent. The models use a log link and the intervals sit around 1, "
        "so these figures read as ratios, that is, averages about a fifth and a quarter higher, not differences in micrograms (editors' reading; the typical "
        "blood cadmium in both groups was 0.22 μg/L). Blood mercury, measured only in women of childbearing age, was also higher (1.34, 1.03 to 1.73; p=0.03), "
        "but no longer significantly so once seafood eating was allowed for. Among people who had used marijuana in the past 7 days, compared with people who "
        "had not used it for over a year (people who used tobacco left out), blood cadmium (1.23, 1.12 to 1.35) and lead (1.39, 1.11 to 1.75) and urine cadmium "
        "(1.20, 1.03 to 1.39) and lead (1.31, 1.01 to 1.70) were all higher, and levels were lower the longer it had been since last use; people reporting "
        "more joints or pipes a day also had higher levels. Adding blood cotinine to the models did not change the results for marijuana-only use. "
        "Before adjustment the picture differs: the groups' median blood cadmium (0.22 against 0.22 μg/L) and blood lead (0.81 against 0.82 μg/dL) were "
        "almost the same, and most metals were lower in the marijuana-only group; that group was younger (mean age 34.9 against 40.0), more often men "
        "(57.8% against 44.7%) and more often former cigarette smokers (40.2% against 22.6%), and among people who had never smoked cigarettes the urine "
        "estimates weakened while the blood ones held. The authors suggest that marijuana is an important and underrecognized source of cadmium and lead "
        "exposure, independent of tobacco, and that long-term use may contribute to the health effects of low-level metal exposure; they note that the "
        "cannabis plant is known to take up metals from water, soil, fertilizers and pesticides, that health organizations acknowledge no safe level of lead, "
        "and that a laboratory study found no lead in smoke from marijuana grown under contaminant controls, suggesting not all marijuana is grown that way. "
        "Limits: a cross-sectional survey, so a link and not a cause; a small marijuana-only group; use self-reported, with possible recall and social "
        "desirability bias and under-reporting where use is criminalized; no record of the product, its origin, or whether it was smoked, vaped or eaten; "
        "and metal levels measured, not illness. Funded by the US National Institutes of Health; the authors declare nothing to disclose. "
        "Certainty: very low. Status: single study."
    ),
    "plain": (
        "Is cannabis free of toxic metals? A large US survey with blood and urine tests suggests not. It compared 358 adults who had used cannabis in the "
        "past month, with no tobacco, against 4,666 who used neither. After allowing for age, sex, education and other differences, people who used "
        "cannabis had more cadmium and lead in their blood, and more cadmium in their urine; the rise in urine lead was not statistically clear. Levels were "
        "highest in people who had used in the past week. The authors think the plant may soak up metals from soil, water and fertilizers, and lead has no "
        "known safe level. But this was a one-time snapshot: it shows a link, not that cannabis caused it. Before those allowances, the typical levels in "
        "both groups were almost the same, the survey relied on what people said, and it did not record what products people used or whether they smoked, "
        "vaped or ate them. It measured metal levels, not illness."
    ),
    "population": "US adults aged 18 or over in NHANES 2005–2018 with blood and urine metals and drug-use answers (7,254)",
    "exposure": "Marijuana use in the past 30 days with no current cigarette smoking and blood cotinine at or below 10 ng/mL (358); recency of use",
    "comparator": "Adults with no marijuana use in the past 30 days and no tobacco use (4,666); for recency, no marijuana for over a year",
    "outcome": "Blood cadmium, lead, mercury, manganese and selenium; 15 urinary metals adjusted for creatinine",
    "relation": "is-associated-with",
    "magnitude": (
        "Adjusted estimates as printed (read as ratios, editors' reading): blood cadmium 1.22 (1.11 to 1.34), blood lead 1.27 (1.07 to 1.50), urine cadmium "
        "1.18 (1.06 to 1.31), urine lead 1.21 (0.99 to 1.50, not significant); use in the past 7 days: blood cadmium 1.23, blood lead 1.39, urine cadmium "
        "1.20, urine lead 1.31. Unadjusted medians almost the same."
    ),
    "evidence": [
        a(M, "Methods > Marijuana and Tobacco Use Categorization, 2nd paragraph",
          "exclusive marijuana use (current marijuana use who had used within the last 30 d",
          "Marijuana-only use: used marijuana within the last 30 days and self-reported not currently smoking cigarettes or serum cotinine of 10 ng/mL or less. "
          "Reference group: never used marijuana or not in over 30 days, and no tobacco use or serum cotinine 10 ng/mL or less. Use was self-reported.", SRC_M),
        a(M, "Table 1, rows 'Age', 'Male', 'Ever smoker: Yes' and the title",
          "non-marijuana/non-tobacco use (n=4,666), exclusive marijuana use (n=358)",
          "7,254 NHANES participants (2005–2018): 4,666 with neither marijuana nor tobacco use, 358 with marijuana-only use. Mean age 40.0 against 34.9; "
          "men 44.7% against 57.8%; ever smoked at least 100 cigarettes 22.6% against 40.2% (weighted percentages).", SRC_M),
        a(M, "Results, 2nd paragraph",
          "We found 1.22μg/L (95% CI: 1.11, 1.34; p<0.001) higher blood Cd levels",
          "Fully adjusted (age, sex, race and ethnicity, education, NHANES cycle year), marijuana-only use against neither: blood cadmium 1.22 μg/L higher "
          "(95% CI 1.11 to 1.34; p<0.001), blood lead 1.27 μg/dL higher (1.07 to 1.50; p=0.006), urinary cadmium 1.18 μg/g higher (1.06 to 1.31; p=0.004), "
          "urinary lead 1.21 μg/g higher (0.99 to 1.50; p=0.06), as printed; total blood mercury 1.34 μg/L higher (1.03 to 1.73; p=0.03). The authors write "
          "that the results were confirmed in urine.", SRC_M),
        a(M, "Methods > Statistical Analysis, 1st paragraph",
          "we built generalized linear models with the gamma distribution and log link function",
          "Arithmetic mean differences were estimated with generalized linear models using a gamma distribution and log link; adjustments chosen in advance: "
          "age, sex, race and ethnicity, education, eGFR (kidney function) and NHANES cycle year.", SRC_M),
        a(M, "Results, 1st paragraph; Table 2, rows 'Cadmium' and 'Lead' under 'Blood metals'",
          "In unadjusted analysis, blood and urinary metals were lower, except for Cd and Hg",
          "Unadjusted, blood and urinary metals were lower in marijuana-only use than in neither, except blood cadmium and mercury and urinary strontium and "
          "thallium. Table 2 medians, neither against marijuana-only: blood cadmium 0.22 (0.14–0.31) against 0.22 (0.14–0.32) μg/L; blood lead 0.82 "
          "(0.55–1.30) against 0.81 (0.55–1.28) μg/dL.", SRC_M, role="qualifies"),
        a(M, "Results, 3rd paragraph",
          "individuals who had used marijuana within the last 7 d had higher Cd",
          "Restricted to marijuana use in the past year (n=569) and neither (n=4,455): use within the last 7 days against no use or none for over a year: "
          "blood cadmium 1.23 μg/L higher (1.12 to 1.35; p<0.001), blood lead 1.39 μg/dL higher (1.11 to 1.75; p=0.005), urinary cadmium 1.20 μg/g higher "
          "(1.03 to 1.39; p=0.02), urinary lead 1.31 μg/g higher (1.01 to 1.70; p=0.045). Mean cadmium and lead were lower as time since last use increased.", SRC_M),
        a(M, "Results, 4th paragraph",
          "effect estimates among never cigarette smokers were attenuated for urinary metals",
          "Sensitivity analyses: similar patterns for the number of joints or pipes smoked a day; adding cotinine to the models attenuated associations only "
          "for tobacco and dual use, with no changes for recent marijuana-only use; among never cigarette smokers the urinary estimates were attenuated but "
          "blood results remained consistent; adjustment for seafood attenuated the mercury association.", SRC_M),
        a(M, "Discussion, 4th paragraph",
          "Total blood Hg levels were measured only in women of childbearing age",
          "Total blood mercury was measured only in women of childbearing age (16–49); fish eating may confound the result; adjusting for seafood attenuated "
          "the estimates, which were no longer significant but still positive.", SRC_M, role="qualifies"),
        a(M, "Discussion, 1st paragraph",
          "marijuana use is an important and underrecognized source of Cd and Pb exposure",
          "The authors' reading: the observations suggest that marijuana use is an important and underrecognized source of cadmium and lead exposure "
          "independent of tobacco use, and that chronic marijuana use may contribute to adverse health effects of chronic, low-level metal exposure.", SRC_M),
        a(M, "Introduction, 2nd paragraph",
          "is a known hyperaccumulator of metals present in water, soil, fertilizers, and pesticides",
          "Background stated by the authors, citing earlier work: the cannabis plant is a known hyperaccumulator of metals in water, soil, fertilizers and "
          "pesticides; contamination can occur in growth, production and consumption.", SRC_M),
        a(M, "Discussion, 3rd paragraph",
          "health organizations acknowledge that there is no safe level of Pb exposure",
          "The authors note lead is linked to harm to child development and to heart and blood vessel disease in adults, and that health organizations "
          "acknowledge no safe level of lead exposure; a laboratory study of marijuana grown in a controlled, contaminant-regulated environment found no lead "
          "in its smoke, which they read as suggesting not all marijuana is grown that way; method of use was not collected in NHANES.", SRC_M),
        a(M, "Discussion, 7th paragraph",
          "Limitations of the study include the cross-sectional design, small sample of exclusive marijuana users",
          "Limitations named by the authors: cross-sectional design (associations, not causation), small marijuana-only group, recall and social "
          "desirability bias, possible misclassification; people may under-report use where it is criminalized; the questionnaire did not record method of use "
          "(vape, smoking, edibles).", SRC_M, role="qualifies"),
    ],
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": dom(1, "Cross-sectional, self-reported use; the raised levels appear only after adjustment (unadjusted medians almost equal), so residual confounding by age, past smoking or diet cannot be ruled out."),
            "inconsistency": dom(0, "Blood and urine cadmium and blood lead agree, and recency of use points the same way; urine lead not significant overall."),
            "indirectness": dom(0, "Measures metal levels in the body, which is the question; not illness."),
            "imprecision": dom(1, "Only 358 people in the marijuana-only group; the urine lead interval includes no difference."),
            "publication_bias": dom(0),
            "large_effect": dom(0),
            "dose_response": dom(0, "Higher levels with more recent use and more joints a day, but not used to raise the rating given the confounding concerns."),
            "plausible_confounding": dom(0),
        },
        "certainty": "very-low",
        "reasoning": "One cross-sectional survey starts low; rated down one level for risk of bias and one for imprecision, to very low. Single study as read here.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1652 (v65 writer), batch h36, myth 'Is smoking weed free of toxic metals like lead?', from the PMC full text of McGraw et al. (2023); anchors ai-located."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1652 (v65 writer)", "drafted_on": D},
}

E = "erritzoe_2026"
dmt = {
    "id": "cl_dmt_depression_iv_trial",
    "substance": "dmt-ayahuasca",
    "section": 12,
    "statement": (
        "In a phase IIa randomized, double-blind, placebo-controlled trial at UK sites (Erritzoe et al., 2026; screening October 2021 to follow-up "
        "December 2022), 34 adults with moderate to severe major depression (at least two earlier treatments that had not worked; mean age 32.8; 29.4% "
        "women; 88.2% white; depression for 10.5 years on average) were assigned 17 to one session of DMT (DMT fumarate, 21.5 mg, given into a vein over "
        "10 minutes; study conditions) and 17 to a placebo, each with preparation, two therapists present and integration sessions, in an inpatient ward; "
        "8 had stopped antidepressants beforehand. Two weeks later, on the clinician-rated MADRS (baseline mean 25.9), scores had fallen by 11.0 points "
        "with DMT and 3.6 with placebo: a difference of 7.35 points (95% CI 1.08 to 13.62; P = 0.023; d = 0.82), smaller than the 12.5-point difference "
        "the trial was powered to detect; at one week the difference was 10.75 points (4.55 to 16.95; P = 0.002). Response (scores at least halved) at two "
        "weeks was 35% with DMT against 12% with placebo (difference 23.5 percentage points, −3.9 to 50.9) and remission 29% against 12% (−8.9 to 44.2), "
        "neither difference statistically clear. In the open-label phase that followed, everyone was offered DMT and knew it: scores stayed lower up to "
        "three months, with no significant difference between one and two doses (at three months the one-dose group was 7.03 points lower, −1.04 to "
        "15.11; P = 0.08); across all participants the mean fall at three months was 11.8 points and 46.7% met the response mark (30 assessed); 9 of 34 "
        "dropped out of later assessments, and the authors call this phase hypothesis-generating. Harms: 25 of 34 people (73.5%) had 47 side effects judged "
        "possibly related to treatment, 15 of them mild and 10 moderate, mostly resolving during the dosing visit; after a first DMT dose 64.7% (stage 1) "
        "and 62.5% (stage 2) had one, against 23.5% after placebo. Most common were pain at the infusion site (15 people), nausea (6) and anxiety (5); one "
        "person had visual snow syndrome, and blood pressure and heart rate rose briefly after dosing; there were no serious adverse events or deaths, and "
        "one person regretted their second dose. Limits named by the authors: blinding and expectation were not assessed, although they expected that "
        "participants and investigators could tell DMT from placebo; the sample was not ethnically diverse; people with serious past suicide attempts, a "
        "personal or family history of psychosis, or psychedelic use in the past 6 months were excluded; and whether the result holds with minimal "
        "psychological support is unclear. Participants were paid. The trial was sponsored, designed and financed by Small Pharma (now Cybin UK), which "
        "supplied the DMT, reviewed the data and ran post hoc analyses; ratings were made by independent raters unaware of group; the authors' competing "
        "interests are not in the text read. Certainty: low. Status: single study."
    ),
    "plain": (
        "Can one short DMT trip ease depression? One small trial says it might. In the UK, 34 adults with depression that earlier treatments had not "
        "helped got either DMT, given into a vein in a clinic, or a dummy, both with therapists' support. Two weeks later, depression scores had fallen "
        "about 11 points after DMT and about 4 after the dummy; the share who improved a lot was higher with DMT, but not by a statistically clear margin. "
        "When everyone was later offered DMT, knowing they got it, scores stayed lower for up to three months, with no comparison group by then. Side effects "
        "linked to treatment were common, 25 of 34 people, mostly mild: pain where the drip went in, nausea and short-lived anxiety; none were serious. "
        "People could probably tell DMT from the dummy, which nobody checked; the company that makes this DMT ran and paid for the trial; and people with "
        "psychosis in the family or serious past suicide attempts were left out."
    ),
    "population": "Adults with moderate to severe major depressive disorder and at least two unsuccessful earlier treatments (34, UK)",
    "exposure": "One session of intravenous DMT fumarate with preparation, therapist presence and integration (study conditions); open-label second dose two weeks later",
    "comparator": "Placebo infusion with the same psychological support (blinded phase only)",
    "outcome": "Change in MADRS depression score at 2 weeks; response and remission; adverse events",
    "relation": "is-associated-with",
    "magnitude": (
        "At 2 weeks: MADRS fell 7.35 points more with DMT than placebo (95% CI 1.08 to 13.62; d = 0.82); response 35% against 12% and remission 29% against "
        "12%, not statistically clear. Treatment-related side effects in 73.5%, none serious."
    ),
    "evidence": [
        a(E, "Methods > Participants, 1st paragraph",
          "a history of at least two prior unsuccessful treatment attempts (pharmacological or/and psychotherapeutic)",
          "Adults 18 or over with moderate-to-severe major depression and at least two prior unsuccessful treatment attempts; excluded: personal or immediate "
          "family history of psychosis, serious suicide attempts, serotonergic psychedelic use in the previous 6 months, and other listed conditions.", SRC_E),
        a(E, "Results > Patient disposition, 1st paragraph",
          "Thus, 34 participants were enrolled and underwent randomization",
          "34 participants randomized: 17 to placebo then DMT (PA) and 17 to DMT twice (AA); two withdrew; four in the AA group did not receive their second dose "
          "but remained in the trial.", SRC_E),
        a(E, "Results > Patient disposition, 2nd paragraph",
          "mean age of 32.8 years (±9.1), of whom 29.4% were women",
          "Mean age 32.8; 29.4% women; 88.2% self-identified as white; depression for 10.5 years on average; 8 taking psychiatric medications stopped them at "
          "least 14 days before dosing; 11 reported prior psychedelic use. Screening began 7 October 2021; last follow-up 21 December 2022.", SRC_E),
        a(E, "Methods > Trial design, 2nd to 4th paragraphs",
          "it was likely that both participants and investigators could determine whether a participant",
          "1:1 randomization by an independent statistician; second, open-label dose of DMT two weeks later. Because of DMT's noticeable psychedelic effects, "
          "participants and investigators were likely able to tell DMT from placebo. Study conditions: 21.5 mg DMT fumarate infused over 10 minutes; "
          "inpatient setting with a 90-minute preparation session with two therapists, two therapists present during the session.", SRC_E),
        a(E, "Results > Primary outcome, 1st paragraph",
          "mean difference = −7.35 points; 95% CI = −13.62 to −1.08",
          "Primary outcome, MADRS change at 2 weeks, DMT against placebo: mean difference −7.35 points (95% CI −13.62 to −1.08; P = 0.023; d = 0.82). At 1 week: "
          "−10.75 (−16.95 to −4.55; P = 0.002; d = 1.09). Open-label phase: no significant differences between one and two doses at any time point; at week 14 "
          "(day 105) 7.03 points (−1.04 to 15.11; P = 0.08).", SRC_E),
        a(E, "Table 2, rows 'Day 14' (placebo and DMT, stage 1) and 'Day 105' (all participants)",
          "Day 14 | 17 | 15.3 (10.20) | –11.0 (10.11) | −1.35 | 35.3",
          "MADRS at day 14: placebo mean change −3.6 (n=17, response 11.8%); DMT mean change −11.0 (n=17, response 35.3%). All participants at day 105 after one "
          "or two DMT doses: n=30, mean change −11.8, response 46.7%. Baseline means 25.5 (placebo group) and 26.3 (DMT group).", SRC_E),
        a(E, "Table 1, row 'MADRS score day −1'",
          "MADRS score day −1 | Mean (s.d.) | 26.3 (6.1) | 25.5 (7.2) | 25.9",
          "Baseline MADRS, all 34 participants: mean 25.9 (s.d. 6.6), range 12–38.", SRC_E),
        a(E, "Results > Secondary outcomes, 2nd paragraph",
          "At 2 weeks, response rates were 12% for PA and 35% for AA",
          "At 2 weeks: response 12% placebo against 35% DMT (difference 23.5 percentage points; 95% CI −3.9 to 50.9); remission 12% against 29% (17.7; −8.9 to "
          "44.2). At 1 week: response 6% against 44% (37.5; 10.5 to 64.6). No significant differences between groups in the open-label phase.", SRC_E,
          role="qualifies"),
        a(E, "Methods > Power calculations, 1st paragraph",
          "power to detect a 12.5-point mean difference in MADRS score change from baseline",
          "A sample of 28 to 36 gave 80% to 90% power to detect a 12.5-point mean difference in MADRS change.", SRC_E, role="qualifies"),
        a(E, "Discussion, 2nd paragraph",
          "where participant dropouts exceeded 10% (9 of 34 participants)",
          "In part B (the later phase), participant dropouts exceeded 10% (9 of 34), reducing power to detect between-group differences at later time points; "
          "at 3 months the one-dose group had a numerically greater reduction, not significant (P = 0.08).", SRC_E, role="qualifies"),
        a(E, "Results > Safety, 1st paragraph; Table 3, rows 'Total', 'Infusion site pain', 'Anxiety', 'Nausea', 'Visual snow syndrome'",
          "with 25 individuals (73.5%) reporting 47 TEAEs deemed possibly related to treatment",
          "25 participants (73.5%) had 47 adverse events possibly related to treatment; mild in 15 participants, moderate in 10; mostly resolved over the dosing "
          "visit. Incidence 64.7% (stage 1 DMT) and 62.5% (stage 2 DMT after placebo) against 23.5% after placebo. Table 3, all participants: infusion site pain "
          "15 (44.1%), nausea 6 (17.6%), anxiety 5 (14.7%), visual snow syndrome 1 (2.9%).", SRC_E, role="qualifies"),
        a(E, "Results > Safety, 2nd to 4th paragraphs",
          "there were no serious adverse events related to treatment, no deaths",
          "No serious adverse events related to treatment, no deaths, no withdrawals for adverse events; transient increases in blood pressure and heart rate "
          "immediately after DMT; one participant expressed regret after their second dose; no meaningful or concerning changes in suicidal ideation.", SRC_E,
          role="qualifies"),
        a(E, "Discussion, 6th paragraph",
          "we did not assess blinding integrity or participant expectancy, which may have influenced outcomes",
          "Limitations named by the authors: sample not ethnically diverse; people with serious past suicide attempts excluded; blinding integrity and "
          "expectancy not assessed; the open-label second phase must be read as hypothesis-generating; unclear whether results hold with minimal "
          "psychological support; quality of integration not measured.", SRC_E, role="qualifies"),
        a(E, "Methods > Trial oversight, 1st and 2nd paragraphs",
          "The sponsor, Small Pharma (now Cybin UK), designed and supported the trial",
          "Sponsor Small Pharma (now Cybin UK) designed and supported the trial and provided its proprietary DMT fumarate; data management and analysis by "
          "Hammersmith Medicines Research, reviewed by the sponsor and supplemented with post hoc analyses by the sponsor; independent site raters, unaware "
          "of group, made the ratings.", SRC_E, role="qualifies"),
    ],
    "grade": {
        "starting_level": "high",
        "domains": {
            "risk_of_bias": dom(1, "Blinding likely broken by DMT's obvious effects and never checked; expectancy not measured; sponsor reviewed data and ran post hoc analyses; the three-month results are open-label without a comparison group."),
            "inconsistency": dom(0, "One trial."),
            "indirectness": dom(0, "Adults with depression in a clinical setting with therapy; does not extend to DMT outside such a setting."),
            "imprecision": dom(1, "34 people; the interval runs from 1 to nearly 14 points, and response and remission differences were not statistically clear."),
            "publication_bias": dom(0),
            "large_effect": dom(0),
            "dose_response": dom(0),
            "plausible_confounding": dom(0),
        },
        "certainty": "low",
        "reasoning": "Randomized trial starts high; rated down one level for risk of bias (likely unblinding, sponsor involvement) and one for imprecision (34 people, wide interval), to low. The lasting effect rests on an open-label phase and is weaker than that. Single study.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1652 (v65 writer), batch h36, myth 'Can a short DMT trip ease depression?', from the PMC full text of Erritzoe et al. (2026); anchors ai-located."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1652 (v65 writer)", "drafted_on": D},
}

json.dump([metals, dmt], open("data/claims/_incoming/v65_w1652.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
