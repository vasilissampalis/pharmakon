#!/usr/bin/env python3
"""Writer 1606, h35 fix pass after checker 1616. Run once from the repository root."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
TEXT = pathlib.Path("/home/claude/v65-scratch/h35/text")
DATE = "2026-12-18"
WHO = "AI reader 1606 (v65 writer)"
SRC = {
    "chiu_2023": "PMC HTML full text, PMC10713840 (open access), every section, Table 1 and its note read as prepared text; figures and the supplement not in that text",
    "subramaniam_2025": "PMC HTML full text, PMC12515467 (open access), every section and Tables 1 to 5 read as prepared text; figures and supplementary tables not in that text",
    "andersano_2026": "PMC HTML full text, PMC13534965 (open access), every section and Tables 1 and 2 read as prepared text; figures and supporting information not in that text",
}


def A(ref, locator, locate, extracted, role="supports"):
    t = (TEXT / ref / "pmc.txt").read_text(encoding="utf-8")
    assert locate in t, (ref, locate)
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": WHO + ", from the PMC full text", "located_on": DATE, "source_read": SRC[ref]}


def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old[:60])
    c[field] = c[field].replace(old, new)


def bump(c, change):
    a, b, _ = (int(x) for x in c["version"].split("."))
    c["version"] = f"{a}.{b + 1}.0"
    c["changelog"].append({"version": c["version"], "date": DATE, "change": change})


# ------------------------------------------------------------ staged answers
p = ROOT / "data/claims/_incoming/v65_w1606.json"
cs = json.load(open(p, encoding="utf-8"))
ph, fm = cs
assert ph["id"] == "cl_opi_pharmacy_chain_dispensing" and fm["id"] == "cl_gen_full_moon_overdose"

ph["evidence"] += [
    A("chiu_2023", "Declaration of Competing Interest, 1st paragraph",
      "The authors declare that they have no actual or potential competing financial interests.",
      "The authors declare that they have no actual or potential competing financial interests."),
    A("chiu_2023", "Discussion, 2nd paragraph",
      "After the suspension of Jupiter's distribution center license in 2012",
      "The Discussion states that the DEA found inadequate systems to detect and deter suspicious orders at the Florida distribution center in 2012, and refers to the suspension of Jupiter's distribution center license in 2012 and the imposition of large fines, after which the DEA investigated other distribution centers and issued more fines."),
]
rep(ph, "statement", "and treating refusal as poor customer service; a district supervisor told a pharmacist worried about inspectors that she was a pharmacist, not the police for Schedule II drugs.",
    "and, by the pharmacists' account, treating refusal as poor customer service and not deferring to their clinical judgment.")
rep(ph, "statement", "a corporate incentive programme raised pharmacy managers' pay in stores that filled more prescriptions (a 2010 bonus formula based on 12 months of prescription sales), until a 2013 agreement with the DEA in which Walgreens agreed to leave controlled-substance prescriptions out of pay calculations.",
    "a corporate incentive programme raised pharmacy managers' pay in stores that filled more prescriptions (a 2010 bonus formula based on 12 months of prescription sales); in a 2013 agreement with the DEA, Walgreens agreed to leave controlled-substance prescriptions out of these pay calculations.")
rep(ph, "statement", "about 16 to 30 times as much (editors' calculation, reading the range as per pharmacy; one of these stores alone received 1,406,000 that year), and at least 43",
    "about 16 to 30 times as much (editors' calculation, reading the range as per pharmacy), and at least 43")
rep(ph, "statement", "In August 2011 Walgreens' loss prevention team",
    "A Port Richey store whose orders had raised concern in internal emails received 1406,000 dosage units of oxycodone in 2011 (as printed). In August 2011 Walgreens' loss prevention team")
rep(ph, "statement", "and told high prescribers nearby that stock was always on hand.",
    "and told high prescribers nearby that stock was always on hand; an email spoke of this positively because doctors would be assured of a pharmacist less likely to question their prescribing.")
rep(ph, "statement", " through improper dispensing, and that pharmacies under other ownership may also have done similar things (not studied).",
    " through improper dispensing.")
rep(ph, "plain", "a 2010 corporate email asked whether Florida stores filling less oxycodone were turning away good customers; and store managers' bonuses rose with prescriptions filled until a 2013 agreement with the DEA.",
    "a 2010 corporate email asked whether Florida stores filling less oxycodone were turning away good customers; and a pay plan raised pharmacy managers' bonuses when stores filled more prescriptions, until in 2013 Walgreens agreed with the DEA to leave controlled drugs out of it.")
rep(ph, "plain", "supplied six of its stores with 16 to 30 times the oxycodone an average US pharmacy bought",
    "supplied six of its stores with about 16 to 30 times the oxycodone an average US pharmacy bought (our calculation)")
rep(ph, "plain", "Not at Walgreens, going by its papers released in lawsuits.",
    "At Walgreens, papers released in lawsuits suggest not; the authors conclude the chain may have contributed to the crisis.")
assert "16 to 30" not in ph["magnitude"].replace("about 16 to 30 times as much (editors' calculation, per pharmacy)", "")
bump(ph, "Fix pass after checker 1616 (AI reader 1606): the supervisor's reply is no longer given as pressure (it went on to tell the pharmacist to use her professional judgment); 'pharmacies under other ownership' dropped; the 1997 email's reason added from anchor 5 for a new card; the 2013 DEA agreement said to cover controlled-substance prescriptions only; the printed 1406,000 given for the Port Richey store, no longer as one of the six; 16 to 30 times marked as our calculation in plain; 'may have contributed' kept in plain; competing interests and the 2012 suspension re-anchored (anchors 16 and 17). Verification back to draft until the new anchors are checked.")

fm["evidence"].append(A("subramaniam_2025", "Methods > Definitions > Prescription and non\u2010prescription drugs, 1st paragraph",
    "Overdoses on prescription drugs include sedatives (APACHE\u2010III diagnostic subcode: 703.08)",
    "Overdoses on prescription drugs include sedatives (subcode 703.08), analgesics (703.05) and antidepressants (703.06); non-prescription drugs include alcohol (702.04), street drugs (703.09) and other toxins (703.07)."))
bump(fm, "Fix pass after checker 1616 (AI reader 1606): the drug classes, cut from anchor 3 by the checker, re-anchored at the Methods definitions (anchor 13); no change of text, rating or status.")
p.write_text(json.dumps(cs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ------------------------------------------------------------ the published cannabis answer
q = ROOT / "data/claims/cannabis.json"
allc = json.load(open(q, encoding="utf-8"))
fc = next(c for c in allc if c["id"] == "cl_can_fentanyl_laced")
fc["evidence"].append(A("andersano_2026", "CONFLICT OF INTEREST STATEMENT, 1st paragraph",
    "The authors declared no conflict of interest.", "The authors declared no conflict of interest."))
rep(fc, "plain", "mostly in tiny amounts", "mostly at low levels")
bump(fc, "Fix pass after checker 1616 (AI reader 1606): 'tiny amounts' became 'at low levels' in plain; the statement's 'no conflicts declared' for Andersano et al. re-anchored at the paper's conflict-of-interest statement (anchor 22); the calibration standards are no longer cited. Verification back to draft until the new anchor is checked.")
fc["verification"] = {"status": "draft", "drafted_by": fc["verification"].get("drafted_by", WHO), "drafted_on": fc["verification"].get("drafted_on", DATE)}
q.write_text(json.dumps(allc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ------------------------------------------------------------ lines and cards
s = ROOT / "data/verification/v65/h35/w1606_simple.json"
d = json.load(open(s, encoding="utf-8"))
for x in d["tf"]["cocaine"]:
    x["why"] = x["why"].replace("Mostly small amounts,", "Mostly at low levels,")
d["tf"]["general"].insert(1, {
    "claim": "cl_opi_pharmacy_chain_dispensing",
    "statement": "In 1997 some Walgreens 24-hour stores sought up to 8 times more narcotics stock and told big prescribers it was always on hand.",
    "answer": True,
    "why": "An email spoke well of this: doctors would get a pharmacist less likely to question their prescribing. These are one chain's documents, picked for lawsuits."})
s.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("fixed")
