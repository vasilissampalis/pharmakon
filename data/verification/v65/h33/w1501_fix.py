#!/usr/bin/env python3
"""Writer 1501, batch h33: fix pass after checker 1511. Edits the staged claims and lines in place (checked anchors untouched).
Run once from the repository root: python3 -I data/verification/v65/h33/w1501_fix.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
CF = ROOT / "data/claims/_incoming/v65_w1501.json"
SF = ROOT / "data/verification/v65/h33/w1501_simple.json"
claims = {c["id"]: c for c in json.load(open(CF, encoding="utf-8"))}


def rep(c, field, old, new):
    assert old in c[field], (c["id"], field, old)
    c[field] = c[field].replace(old, new)


def log(c, ver, text):
    c["version"] = ver
    c["changelog"].append({"version": ver, "date": D, "change": text})


# ---- claim 1
c = claims["cl_xc_brain_growth_people"]
rep(c, "statement", "funders include Innovation Fund Denmark, Rigshospitalet, the Swedish Research Council, the Lundbeck Foundation and COMPASS Pathways, which the paper says had no other relation to the study",
    "funders include the Swedish Research Council, the Lundbeck Foundation and COMPASS Pathways, which the paper says had no other relation to the study")
rep(c, "statement", "but not clearly in the hippocampus (p = 0.09)", "but not significantly in the hippocampus (p = 0.09)")
c["grade"]["domains"]["dose_response"]["note"] = "Not assessable: the studies varied little in dose, especially for ketamine."
c["evidence"].append({
    "reference": "johansen_2026", "study_card": "sc_johansen_2026", "page": "PMC HTML",
    "locator": "Methods › Participants, 1st and 2nd paragraphs",
    "locate": "Fifteen healthy volunteers were recruited from a local database of individuals",
    "extracted": "Fifteen healthy volunteers were recruited from a local database of people interested in psilocybin studies and screened "
                 "(medical and psychiatric history, examination, blood tests, ECG) to exclude major physical or psychiatric disorder. "
                 "The study was approved by the Danish Medicines Agency and the ethics committee for the Capital Region of Denmark, and "
                 "pre-registered at ClinicalTrials.gov (NCT03289949).",
    "role": "supports", "anchor_status": "ai-located", "located_by": "AI reader 1501 (v65 writer), from the PDF", "located_on": D,
    "source_read": "PMC full text (PubMed Central HTML, fetched by scripts/editor/v65_pmc.py into the h33 scratch folder), read in full"})
log(c, "0.2.1", "Fix pass after checker 1511 (AI reader 1501): funders limited to those anchored; the hippocampus difference (p = 0.09) "
    "stated as not significant; healthy volunteers in Denmark re-anchored at Methods › Participants (new anchor, ai-located); dose note "
    "narrowed to ketamine.")

# ---- claim 2
c = claims["cl_alc_covid_methanol_iran"]
rep(c, "statement", "(Aghababaeian et al., 2020; no funding statement; the authors declare no conflicts of interest)", "(Aghababaeian et al., 2020)")
log(c, "0.1.2", "Fix pass after checker 1511 (AI reader 1501): funding and conflict-of-interest wording dropped (no longer anchored).")

# ---- claim 3
c = claims["cl_nic_heated_tobacco_biomarkers"]
rep(c, "statement", "funded by the US National Cancer Institute and the FDA Center for Tobacco Products, which the paper says played no role; no competing interests declared)",
    "funded by the US National Cancer Institute and the FDA Center for Tobacco Products, which the paper says played no role)")
rep(c, "statement", "so 9 of 13 showed no detectable difference; the abstract says 10 of 13 and the table's summary row counts 3 (the text and the intervals win)",
    "so 9 of 13 showed no detectable difference; the table's summary row counts 3 improved (the text and the intervals win)")
rep(c, "magnitude", "0.65 expected by chance; abstract 10 of 13 not different, table summary 3 improved.", "0.65 expected by chance; table summary row 3 improved.")
log(c, "0.2.1", "Fix pass after checker 1511 (AI reader 1501): the abstract's 10 of 13 and 'no competing interests' dropped (no longer anchored).")

CF.write_text(json.dumps(list(claims.values()), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---- cards replacing the three weak ones
S = json.load(open(SF, encoding="utf-8"))
S["tf"]["ketamine"].append({"claim": "cl_xc_brain_growth_people",
    "statement": "In rodents, ketamine raised BDNF, a 'brain growth' protein, in the blood without raising it in the brain.", "answer": True,
    "why": "A 2025 review of human studies cites this animal finding. It is one reason the authors doubt blood BDNF as a window on the brain."})
S["tf"]["mdma"].append({"claim": "cl_xc_brain_growth_people",
    "statement": "Blood platelets hold 100 to 1,000 times more BDNF than brain tissue, so blood tests after MDMA may say little about the brain.", "answer": True,
    "why": "A 2025 review of 29 human studies, two of them with MDMA, gives this as a reason to doubt blood BDNF as a sign of brain growth."})
S["tf"]["nicotine"].append({"claim": "cl_nic_heated_tobacco_biomarkers",
    "statement": "By Philip Morris International's own tests, 56 toxicants were higher in IQOS aerosol than in a reference cigarette's smoke.", "answer": True,
    "why": "Many other toxicants were lower, and 22 of the 56 were more than twice as high. A 2018 paper reports these company figures."})
SF.write_text(json.dumps(S, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("fixed")
