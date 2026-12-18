#!/usr/bin/env python3
"""Writer 1707, batch h37: fix pass after checker 1717. Writes data/claims/_incoming/patch_v65_w1707_fix.json."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1707 (v65 writer), from the PMC full text"
SR_R = "PMC full text PMC11937691 (eClinicalMedicine 2025;82:103149), all sections and Table 1; supplements not read"
SR_L = "PMC full text PMC9544601 (Addiction 2022;117(9)), all sections and Table 1; figures and Supporting information not read"

def A(ref, sr, locator, locate, extracted, role="qualifies"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D, "source_read": sr}

R = lambda *a, **k: A("rieser_2025", SR_R, *a, **k)
psi = {
 "claim": "cl_psi_addiction",
 "expect": {"version": "0.6.0"},
 "replace": [
  ["statement", "from timeline follow-back interviews checked with urine ethyl glucuronide.",
   "from timeline follow-back interviews; the self-reports before the session and at four weeks were checked with urine ethyl glucuronide, which the authors say confirmed abstinence."],
  ["statement", "two authors sit on the Board of Directors of the Heffter Research Institute, one of them an employee of Boehringer Ingelheim, and another author is an employee of and owns stock in Reconnect Labs AG)",
   "two authors sit on the Board of Directors of the Heffter Research Institute, one of them an employee of Boehringer Ingelheim; another author has received consulting fees from Boehringer Ingelheim, and another is an employee of and owns stock in Reconnect Labs AG)"],
  ["plain", "In Zurich, 37 adults who had just been through alcohol withdrawal treatment",
   "In Zurich, 37 adults who had recently been through alcohol withdrawal treatment"],
  ["plain", "Craving and the pull to drink fell in both groups after the session, a little more with psilocybin, for a short time;",
   "Craving and the pull to drink fell in both groups after the session, with a further fall in the psilocybin group that the authors call short-lived;"],
  ["plain", "Heavy drinking had already more than halved in both groups during the first 4 weeks of therapy, before any pill.",
   "By people's own report, heavy-drinking days had already more than halved in both groups during the first 4 weeks of therapy, before any pill."],
 ],
 "evidence_add": [
  R("Methods > Study design, 1st paragraph",
    "The study was conducted at the Psychiatric University Hospital Zurich, Switzerland",
    "Conducted at the Psychiatric University Hospital Zurich, Switzerland, as a randomized, double-blind, placebo-controlled, parallel-group trial; psilocybin was provided by the Usona Institute, Wisconsin; registered at ClinicalTrials.gov (NCT04141501)."),
  R("Acknowledgments",
    "the Swiss Neuromatrix Foundation (Grant No: 2023-2-01), and the Heffter Young Investigator",
    "The study was funded by the Swiss National Science Foundation under the framework of Neuron Cofund, the Swiss Neuromatrix Foundation and the Heffter Young Investigator Fellowship Award."),
  R("Methods > Role of funding source, 1st paragraph",
    "The funder of the study had no role in study design",
    "The funder had no role in study design, data collection, data analysis, data interpretation or writing of the report."),
  R("Declaration of interests, 1st and 2nd paragraphs",
    "Katrin H. Preller is currently an employee of Boehringer Ingelheim",
    "Declarations: one author (Preller) is an employee of Boehringer Ingelheim, Chief Scientist and on the Board of Directors of the Heffter Research Institute, and scientific advisor for the MIND Foundation; another (Herdener) has received consulting fees from Boehringer-Ingelheimer (as printed)."),
  R("Methods > Assessment of outcomes, 1st paragraph",
    "validated using urine samples, specifically measuring Ethylglucuronide",
    "Self-reported alcohol use before the dosing visit and at the 4-week follow-up was validated with urine ethyl glucuronide; the authors write that these findings confirmed abstinence and supported the accuracy of the self-reports. Blood markers (ASAT, ALAT, Gamma-GT), craving (PACS) and self-efficacy (AASE) were further measures."),
  R("Results, 1st paragraph",
    "Sixty-five participants consented to participate in the study between June 8, 2020",
    "65 consented between June 8, 2020, and August 16, 2023, and 46 were enrolled; 9 were excluded or dropped out, leaving 37 who completed the 4-week follow-up and were analysed, printed here as psilocybin 19 and placebo 18 (Table 1 and the abstract give 18 and 19)."),
  R("Abstract › Interpretation",
    "may not be sufficient to reduce relapse rates and alcohol use",
    "Authors' interpretation: a single dose of psilocybin combined with five psychotherapy sessions may not be sufficient to reduce relapse rates and alcohol use in severely affected people with alcohol use disorder after withdrawal treatment; given the limited sample size, larger trials are needed to confirm these findings."),
  R("Discussion, 1st paragraph",
    "placebo in combination with 5.5 h of psychotherapy",
    "37 participants received a single dose of psilocybin (25 mg) or placebo in combination with 5.5 h of psychotherapy; no significant differences in abstinence, mean alcohol use or percentage of heavy drinking days at 4 weeks or 6 months."),
 ],
 "bump": "patch",
 "change": "Fix pass after checker 1717 (writer 1707): the facts the checker cut from five anchors (the Zurich hospital, the funders and the funder's role, the Usona supply, two further declarations, the urine ethyl glucuronide check, the first paragraph of the Results, the abstract's interpretation, 5.5 hours of therapy) re-anchored at the source in eight tight anchors (ai-located); the statement names the Boehringer Ingelheim consulting fees as the paper does; the plain text says 'recently', carries the further craving fall as the authors' short-lived one, and says heavy-drinking days were self-reported.",
}

L = lambda *a, **k: A("lewer_2022", SR_L, *a, **k)
her = {
 "claim": "cl_opi_heroin_starting_age",
 "expect": {"version": "0.2.1"},
 "replace": [
  ["statement", "the Chief Scientist Office and the Medical Research Council; no interests declared). Two recurring surveys",
   "the Chief Scientist Office and the Medical Research Council). Two recurring surveys"],
  ["plain", "Are more and more young people starting to inject drugs? In the UK, surveys show the opposite. Among people who inject drugs, mostly heroin, reached through needle and syringe programmes and other services, the typical age",
   "Are more and more young people starting to inject drugs? Not in UK surveys of people who inject drugs, mostly heroin, reached through needle and syringe programmes and other services. There, the typical age"],
  ["plain", "such as lung disease in about 1 in 3 clients", "such as a long-term lung disease (COPD) in about 1 in 3 clients"],
 ],
 "evidence_add": [
  L("METHODS > Analysis, 3rd paragraph",
    "The analysis plan was not pre‐registered and results should be considered exploratory",
    "The analysis plan was not pre-registered and the results should be considered exploratory."),
 ],
 "bump": "patch",
 "change": "Fix pass after checker 1717 (writer 1707): 'not pre-registered, exploratory' re-anchored at the source (Methods > Analysis, 3rd paragraph; ai-located); 'no interests declared' for Lewer et al. dropped, its words having been cut from the anchor; the plain text opens as the checker's short line does ('Not in UK surveys'), and names the lung disease as COPD.",
}
out = ROOT / "data/claims/_incoming/patch_v65_w1707_fix.json"
out.write_text(json.dumps([psi, her], indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(out)
