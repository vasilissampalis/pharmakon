"""Writer 1703, batch h37: fix pass after checker 1713. Run once: python3 -I data/verification/v65/h37/w1703_fix.py"""
import json

D = "2026-12-18"
BY = "AI reader 1703 (v65 writer), from the PMC full text"


def anchor(ref, card, locator, locate, extracted, src, role="qualifies"):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY,
            "located_on": D, "source_read": src}


def rep(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old, new)


def dump(path, data):
    with open(path, "w") as f:
        f.write(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


# 1. cl_gen_good_samaritan_arrest (staged answer)
P = "data/claims/_incoming/v65_w1703.json"
cs = json.load(open(P))
c = next(x for x in cs if x["id"] == "cl_gen_good_samaritan_arrest")
HSRC = c["evidence"][0]["source_read"]
DSRC = c["evidence"][11]["source_read"]
s = c["statement"]
s = rep(s, "compared with each state's rates before it and with states without these laws,",
        "compared with each state's own rates before it and with rates in states without these laws,")
s = rep(s, "but this rests on 2% of state-years in six states, which the authors say to read cautiously.",
        "but this rests on 2% of state-years in six states, most with that combination for under a year, and the authors offer as "
        "one possible explanation that these years came near the start of the fentanyl epidemic, before its sharpest rise.")
s = rep(s, "though adjusted for county population characteristics and other state drug laws;",
        "though major county characteristics and key policies were controlled for;")
s = rep(s, " The text read is the accepted manuscript, and its tables are not in it.", "")
s = rep(s, "being on probation or parole and having an outstanding warrant;", "being on probation or parole and having a warrant for one's arrest;")
c["statement"] = s
c["comparator"] = rep(c["comparator"], "adjusted for county characteristics and other state drug laws (Hamilton)",
                      "with major county characteristics and key policies controlled for (Hamilton)")
g = c["grade"]["domains"]["imprecision"]
g["note"] = rep(g["note"], "reported with the authors' caution.",
                "reported with the authors' note that it rests on 2% of state-years.")
c["evidence"] += [
    anchor("hamilton_2021", "sc_hamilton_2021", "Abstract, Methods",
           "Using national county-level overdose mortality data from 3109 US counties",
           "The abstract gives the analysis as county-level overdose death data from 3109 US counties, 2013-2018 (the methods give 3190).",
           HSRC),
    anchor("hamilton_2021", "sc_hamilton_2021", "Abstract, Results",
           "10% lower rates in opioid overdose deaths (RR: 0.90; CI: 0.85–0.95)",
           "The abstract gives opioid overdose deaths 10% lower two years after arrest-protection laws enacted with naloxone access laws "
           "(rate ratio 0.90, credible interval 0.85-0.95), compared to rates in states without these laws.",
           HSRC, role="supports"),
    anchor("dicksongomez_2025", "sc_dicksongomez_2025",
           "Results > 1. Post-overdose responses seldom follow “best practices” when it comes to harm reduction, 7th paragraph",
           "Having the warrant for his arrest was one of the many exceptions",
           "Having a warrant for one's arrest was one of the many exceptions participants mentioned for not being covered by the Good Samaritan law.",
           DSRC, role="supports"),
]
c["version"] = "0.2.1"
c["changelog"].append({"version": "0.2.1", "date": D, "change":
    "v65 h37 fix pass (writer 1703) after checker 1713: the abstract's 3,109 counties and 0.85-0.95 interval re-anchored at the abstract; "
    "a warrant as an exception re-anchored at its own paragraph; the laws without a naloxone law worded as the authors give them (2% of "
    "state-years and their possible explanation, no 'read cautiously'); the controls worded as the authors give them; the note on the text read removed."})
dump(P, cs)

# 2. cl_opi_naloxone_risk_compensation (published, heroin.json): only this claim changes
H = "data/claims/heroin.json"
hs = json.load(open(H))
n = next(x for x in hs if x["id"] == "cl_opi_naloxone_risk_compensation")
ESRC = n["evidence"][42]["source_read"]
n["evidence"] += [
    anchor("elliott_2026", "sc_elliott_2026", "Methods > Measures > Additional Time-varying Covariates, 1st paragraph",
           "Follow-up surveys included seven questions about their past 30-day drug overdose experience",
           "Follow-up surveys asked seven questions about past 30-day drug overdose experience, combined into one variable: any drug overdose experience (yes) or none (no).",
           ESRC),
    anchor("elliott_2026", "sc_elliott_2026", "Abstract, Results",
           "Race/ethnicity, but not gender, was found to be a significant effect modifier",
           "Race and ethnicity, but not gender, was a significant modifier of the link with naloxone protection.",
           ESRC),
    anchor("elliott_2026", "sc_elliott_2026", "Acknowledgments",
           "contributions to participant engagement. Findings are exploratory and not preregistered.",
           "The authors state that the findings are exploratory and not preregistered; the study was funded by NIH/NIDA.",
           ESRC),
]
n["version"] = "0.10.1"
n["changelog"].append({"version": "0.10.1", "date": D, "change":
    "v65 h37 fix pass (writer 1703) after checker 1713: the overdose question, 'race and ethnicity, but not gender', and 'exploratory and "
    "not preregistered' re-anchored at their own places in Elliott et al. (2026); statement unchanged."
    " Verification status back to metadata-verified until the three new anchors are checked."})
n["verification"]["status"] = "metadata-verified"
dump(H, hs)
print("ok")
