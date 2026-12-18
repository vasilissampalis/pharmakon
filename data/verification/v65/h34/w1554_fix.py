#!/usr/bin/env python3
"""Writer 1554, h34 fix pass after checker 1564: edits the staged files in place (never re-run w1554_make.py after the checks)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
CF = ROOT / "data/claims/_incoming/v65_w1554.json"
SF = ROOT / "data/verification/v65/h34/w1554_simple.json"
D = "2026-12-18"
W = "AI reader 1554 (v65 writer)"
SRC = "PMC full text (PubMed Central HTML, fetched into the h34 scratch folder), read in full; figures not available as text"


def a(ref, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": W + ", from the PDF",
            "located_on": D, "source_read": SRC}


def rep(s, old, new):
    assert s.count(old) == 1, old[:60]
    return s.replace(old, new)


C = json.load(open(CF, encoding="utf-8"))
by = {c["id"]: c for c in C}

# ---------------- MDMA and methamphetamine
c = by["cl_mdma_meth_connection"]
M = "molla_2023"
c["evidence"] += [
 a(M, "Results, 1st paragraph", "Two participants were excluded from analysis of Study 1, one because",
   "Two participants were excluded from analysis of Study 1: one because he expressed strong negative feelings about a conversation "
   "partner, and another because he socialized with his study partner after the in-lab sessions, before the follow-up.", role="qualifies"),
 a(M, "Methods and materials > Conversation task during study sessions, 1st paragraph",
   "Small talk topics were chosen to increase the potential to detect increases after drug administration",
   "During the 45 min conversations participants were given small talk topics to discuss, such as their favourite holiday, a different "
   "set of eight questions every 15 min; small talk was chosen to increase the potential to detect increases after the drug and to "
   "minimize ceiling effects in connectedness ratings."),
 a(M, "Results > Closeness and connection measures (end of session) > Study 1 (MDMA), 3rd paragraph",
   "On the IOS scale, MDMA elicited a trend of greater connection toward their partner",
   "On the IOS scale, MDMA elicited what the authors call a trend of greater connection toward the partner compared with placebo "
   "(F1,13 = 4.7, p = 0.05).", role="qualifies"),
 a(M, "Results > Direct subjective drug effects, 1st paragraph",
   "Both MDMA (Study 1) and MA (Study 2) significantly increased ratings of",
   "On the Drug Effects Questionnaire, both MDMA (Study 1) and methamphetamine (Study 2) significantly increased ratings of feel drug, "
   "like drug, dislike drug, high and want more, compared with placebo."),
 a(M, "Discussion, 10th paragraph",
   "Although this effect was expected for MDMA, it was surprising that MA produced similar effects",
   "In conclusion, relative to placebo both MDMA and methamphetamine promoted feelings of connectedness to strangers during controlled "
   "social interactions; the authors write that this was expected for MDMA but surprising for methamphetamine, which is known mainly as a "
   "treatment for ADHD and obesity and for its abuse liability."),
]
s = c["statement"]
s = rep(s, "each rating tested separately at p < 0.05, with no correction for the many tests reported;",
        "each rating tested separately at p < 0.05, and the analysis section mentions no correction for the many tests;")
c["statement"] = s
g = c["grade"]["domains"]["risk_of_bias"]
g["note"] = ("Feelings rated by the participants themselves, most of whom correctly named the drug as a stimulant; many items tested one "
             "by one at p < 0.05, with no correction for multiple tests mentioned in the analysis; two exclusions in the MDMA study.")
c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], "many uncorrected tests", "many tests with no correction mentioned")
c["version"] = "0.2.1"
c["changelog"].append({"version": "0.2.1", "date": D, "change": "Fix pass after checker 1564 (AI reader 1554): new anchors for the two exclusions, the small-talk topics, the 'trend' wording, the drug-effect ratings and the authors' conclusion; the multiple-testing limit now says the analysis section mentions no correction."})

# ---------------- benzodiazepines
c = by["cl_benzo_who_prescribes"]
p = c["plain"]
p = rep(p, "Use linked with anxiety and depression rose a little, use for sleep problems did not change, and use linked with back and "
           "long-term pain more than doubled.",
        "At visits for anxiety and depression, the share with a benzodiazepine rose a little; at visits for sleep problems it did not "
        "change; and at visits for back and long-term pain it more than doubled.")
c["plain"] = p
c["version"] = "0.1.2"
c["changelog"].append({"version": "0.1.2", "date": D, "change": "Fix pass after checker 1564 (AI reader 1554): the plain paragraph gives use by reason as a share of visits for that reason."})

# ---------------- psilocybin and cocaine
c = by["cl_psi_cocaine"]
H = "hendricks_2026"
c["evidence"] += [
 a(H, "Methods > Outcomes, 1st paragraph", "complete cocaine abstinence, a dichotomous outcome defined as no use of cocaine whatsoever",
   "Primary outcomes: urinalysis-verified percentage of cocaine abstinent days across 6 time periods; complete cocaine abstinence, defined as "
   "no use of cocaine whatsoever after the all-day drug session through day 180, verified by urinalysis, with participants lost to "
   "follow-up coded as nonabstinent; and time to cocaine lapse, days until first reported cocaine use after the session."),
 a(H, "Results > Participants, 2nd paragraph", "Most participants smoked cocaine, with cocaine use spanning more than 2 decades.",
   "Most participants smoked cocaine, with cocaine use spanning more than 2 decades; about half reported daily tobacco use, heavy drinking "
   "and cannabis use in the past 90 days."),
]
s = c["statement"]
s = rep(s, "Over the 180 days after treatment, with self-reports checked by urine tests,",
        "Up to 180 days after the end of treatment, by their own reports checked by urine tests,")
c["statement"] = s
p = c["plain"]
p = rep(p, "most of them Black men around 50 on low incomes,",
        "most of them men and most of them Black, with a median age of 50 and most on low incomes,")
p = rep(p, "In the six months after treatment, people given psilocybin reported more days without cocaine, and 6 of 20 stayed fully off "
           "cocaine against none of 20 on the comparison pill, with urine tests to check.",
        "Up to six months after treatment ended, people given psilocybin reported more days without cocaine, and 6 of 20 reported no "
        "cocaine use at all against none of 20 on the comparison pill, with urine tests to check their reports.")
p = rep(p, "No serious side effects happened, though more people on psilocybin",
        "No serious treatment-related side effects happened, though more people on psilocybin")
c["plain"] = p
c["version"] = "0.2.1"
c["changelog"].append({"version": "0.2.1", "date": D, "change": "Fix pass after checker 1564 (AI reader 1554): new anchors for the outcome definitions (urine checks, lost to follow-up counted as using) and for smoking and years of use; the plain paragraph keeps self-report, the six-month window, 'treatment-related' and the group as the paper names it."})

CF.write_text(json.dumps(C, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------- lines and cards
S = json.load(open(SF, encoding="utf-8"))
tf = S["tf"]
for card in tf["benzodiazepines"]:
    if card["statement"].startswith("In US doctor visits, benzodiazepines for back"):
        card["statement"] = "In US doctor visits for back and long-term pain, the share with a benzodiazepine more than doubled from 2003 to 2015."
assert any(x["statement"].startswith("In US doctor visits for back") for x in tf["benzodiazepines"])
tf["mdma"].insert(0, {"claim": "cl_mdma_meth_connection",
  "statement": "In the same lab, a talk about personal topics with no drug raised feeling connected about as much as MDMA did.",
  "answer": True,
  "why": "The authors compare an earlier drug-free study of theirs with this one; the two were not tested side by side."})
SF.write_text(json.dumps(S, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("fixed")
