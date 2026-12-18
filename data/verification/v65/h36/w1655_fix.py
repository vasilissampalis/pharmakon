#!/usr/bin/env python3
"""Writer 1655, batch h36: fix pass after checker 1665 (edits the applied files in place; do not rerun w1655_make.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
CF = ROOT / "data/claims/_incoming/v65_w1655.json"
SF = ROOT / "data/verification/v65/h36/w1655_simple.json"
claims = json.load(open(CF, encoding="utf-8"))
simple = json.load(open(SF, encoding="utf-8"))
C = {c["id"]: c for c in claims}


def rep(obj, key, a, b):
    s = obj[key]
    assert s.count(a) == 1, (key, a[:70])
    obj[key] = s.replace(a, b)


# ---- overdose: base rate of methadone and tramadol
c1 = C["cl_opi_overdose_survivors_brain_hearing"]
rep(c1, "statement", "with both; of the 15 with hearing loss,",
    "with both. Methadone and tramadol were the drugs listed most often among the 15 people with hearing loss, and the "
    "authors single them out, but they were also 36 of the 60 opioid-only patients (18 each, 60%, editors' calculation), so "
    "their share among people with hearing loss does not show that they affect hearing more than other opioids (editors' note). "
    "Of the 15 with hearing loss,")
rep(c1, "plain", "it was 21.7% among those whose urine showed only opioids, mostly methadone and tramadol.",
    "it was 21.7% among those whose urine showed only opioids, mostly methadone and tramadol, which were also the drugs most "
    "common in that group as a whole.")
rep(c1, "plain", "the 17 who said they had survived an overdose", "the 17 who reported a past overdose")

# ---- cannabis: keep the authors' hedge
c2 = C["cl_can_immunotherapy_interaction"]
rep(c2, "plain", "and the authors call for larger, better-matched studies.",
    "and the authors write that larger studies accounting for confounders such as tobacco smoking may be warranted.")

# ---- cocaine: carry the trimmed anchor; saliva test, not known use; the 2 of 19 missed
c3 = C["cl_coc_fingerprint_contact"]
rep(c3, "statement",
    "In three people who touched pure cocaine powder and went about their day, cocaine stayed in "
    "their fingerprints for up to 48 hours and was not found later (up to 12 days in two people); a larger amount touched or "
    "washing hands before the print did not significantly change that window.",
    "In three people who touched pure cocaine powder and went about their day, giving prints from 3 to 48 hours later (and "
    "up to 12 days in two people), a larger amount touched or washing hands before the print did not significantly change the "
    "time window in which cocaine was found; the authors write that more than 48 hours after contact cocaine was no longer "
    "detected by this method.")
rep(c3, "magnitude", "touching cocaine: BZE in unwashed prints of 3 of 3; cocaine detected up to 48 hours.",
    "touching street cocaine: BZE in donors' unwashed prints; cocaine detected up to 48 hours after contact, not later.")
rep(c3, "magnitude", "17 of 19 saliva-positive patients detected (89.5%).",
    "17 of 19 patients with a positive saliva test detected (89.5%; 2 missed).")
rep(c3, "plain",
    "Cocaine stayed on the fingertips of people who had touched it for up to 48 "
    "hours, even when they washed their hands before giving the print. Only when hands were washed first did benzoylecgonine "
    "show up solely in people who had used cocaine, so a carefully taken fingerprint test could tell touching from using in "
    "this study.",
    "Cocaine stayed on the fingertips of three people who had touched it for up to 48 "
    "hours, and washing their hands just before giving the print did not clearly change that. When hands were washed first, "
    "benzoylecgonine showed up only in people whose saliva test was positive for cocaine, though the fingerprint test missed 2 "
    "of 19 of them.")

for c in claims:
    c["version"] = "0.1.1"
    c["changelog"].append({"version": "0.1.1", "date": "2026-12-18", "change":
        "Fix pass after checker 1665 (AI reader 1655): corrections carried through the statement, magnitude and plain paragraph; "
        "two weak myth-or-fact cards replaced."})

# ---- lines
L1 = simple["claims"]["cl_opi_overdose_survivors_brain_hearing"]
L1["how"][1] = ("It was 21.7% among those whose urine showed only opioids, mostly methadone and tramadol, so their share among "
                "people with hearing loss does not single them out; almost all of it was mild and unnoticed.")
L1["how"][2] = ("Case reports describe injury to the hippocampus after fentanyl overdose; the 49 people scanned, who used heroin "
                "or other opioids, were recruited before fentanyl largely replaced heroin, and the authors expect, without "
                "measuring it, larger effects with fentanyl.")

# ---- cards: reported, not survived; replacements for the two weak ones
tf = simple["tf"]
h = tf["heroin"]
h[0]["statement"] = ("In a US brain-scan study of people who used heroin or other opioids, those who reported a past overdose "
                     "had a smaller hippocampus, the brain's memory hub.")
h[0]["why"] = ("The 17 who reported a past overdose had a smaller hippocampus than the 32 who did not. The scans were taken once, "
               "so the difference may have come first.")
h[1]["statement"] = ("A US brain-scan study found that people who reported surviving an overdose of heroin or other opioids had "
                     "memory tests showing damage.")
tf["fentanyl-and-analogues"].insert(0, {
    "claim": "cl_opi_overdose_survivors_brain_hearing",
    "statement": "The authors of a US brain-scan study expect that overdoses may harm the memory hub more in people who use fentanyl, though they did not measure it.",
    "answer": True,
    "why": "Their 49 people were recruited before fentanyl largely replaced heroin. Larger effects with fentanyl are the authors' expectation, not a finding."})
tf["methadone-buprenorphine"].insert(0, {
    "claim": "cl_opi_overdose_survivors_brain_hearing",
    "statement": "In a Tehran overdose study, methadone being common among people with hearing loss shows it harms hearing more than other opioids.",
    "answer": False,
    "why": "Methadone and tramadol were also most of the opioids found in the whole opioid-only group. The study cannot show any drug caused the loss."})

CF.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
SF.write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for pg, cs in tf.items():
    for c in cs:
        print(pg, len(c["statement"].split()), c["statement"][:60])
