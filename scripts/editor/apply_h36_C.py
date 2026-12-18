#!/usr/bin/env python3
"""h36 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h36/editor-full-C.md
to five new answers (w1655: three; w1656: two), to the part of cl_mdma_lasting_depression that writer 1656's patch added
(jones_2022c; data/claims/mdma.json), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h36"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


SRC = "PMC HTML full text (all sections; figures not read)"

# claim id -> (file path, {field: [(old, new)]}, new anchors, changelog)
C = {
 "cl_opi_overdose_survivors_brain_hearing": (INC / "v65_w1655.json", {
   "statement": [
    ("Surviving an opioid overdose was linked with differences in the brain and in hearing in two small cross-sectional studies,",
     "Surviving an opioid overdose was linked with differences in the brain, and surviving an overdose of illicit drugs, mostly opioids, with hearing loss, in two small cross-sectional studies,"),
    ("but they were also 36 of the 60 opioid-only patients (18 each, 60%, editors' calculation), so their share among people with hearing loss does not show that they affect hearing more than other opioids (editors' note).",
     "but they were also 36 of the 60 opioid-only patients (18 each, 60%, editors' calculation), and the paper reports no test comparing them with other opioids (editors' note)."),
    ("The patients were younger (28.9 against 37.0 years) and smoked far more often (64.2% against 9.1%) than the controls.",
     "The patients were younger (28.9 against 37.0 years), more often men (60 of 95 against 19 of 44) and smoked far more often (64.2% against 9.1%) than the controls. Their average hearing thresholds and speech reception thresholds were higher (worse) than the controls' in both ears, and a test of the inner ear (otoacoustic emissions) gave no response more often (72.6% of patients on each side, against 33.3% and 37.0% of controls as printed).")],
   "magnitude": [
    ("14 of 15 cases mild (editors' count).",
     "14 of 15 cases mild (editors' count); mean pure tone threshold right 14.3 against 10.6, left 14.1 against 10.5 dB (patients against controls).")]},
   [anchor("mokhtarinejad_2021", "Results > Comparison Between Patients and Control Group, 1st and 2nd paragraphs; Table 1",
           "The mean of pure tone threshold was statistically higher in the patient group",
           "Patients were more often men than controls (60:35, ratio 1.71, against 19:25, ratio 0.76; p = 0.027). The mean pure tone threshold was statistically higher in patients than controls in both ears (right 14.3 against 10.6, left 14.1 against 10.5), as was the speech reception threshold (right 13.6 against 11.4, left 13.2 against 11.4); the otoacoustic emission response was absent in 69 patients (72.6%) on each side, against 9 (33.3%) right and 10 (37.0%) left in controls, as Table 1 prints them.",
           "supports", "PMC HTML full text, PMC8271270 (all sections and Tables 1 to 4; figures not read)")],
   "Editor's full read: the lead says the hearing link is with an overdose of illicit drugs, mostly opioids (the patient group was not opioid-only); the editors' note on methadone and tramadol now says only that the paper reports no test against other opioids (its Table 3 does not bear out that their share among people with hearing loss merely mirrors the group); the harm left out added: patients' hearing thresholds and speech reception thresholds were worse in both ears and the inner-ear test failed more often, and the controls were more often women (new anchor, Mokhtarinejad, Results > Comparison Between Patients and Control Group with Table 1); a how-point and two cards follow."),
 "cl_can_immunotherapy_interaction": (INC / "v65_w1655.json", {
   "statement": [
    ("the two Israeli observational reports behind the warning could largely not be verified when their published numbers were rechecked,",
     "many of the published numbers of the two Israeli observational reports behind the warning could not be verified when they were rechecked, especially in the second (prospective) report,"),
    ("Limits: only published numbers could be rechecked, because the raw data were not available (a request to the corresponding author was not answered);",
     "Limits: only published numbers could be rechecked, because the raw data were not available (a request to the corresponding author was not answered), and some results counted as unverified may instead have been rounded down, that is misreported rather than unverifiable;")],
   "plain": [
    ("A warning that cannabis stops cancer immunotherapy from working rests mainly on two Israeli studies,",
     "A warning that cannabis makes cancer immunotherapy work less well draws on two Israeli studies,"),
    ("That means cannabis may have been a sign of sicker patients rather than the cause of worse results.",
     "The recheck's authors suggest cannabis use may have been a sign of sicker patients rather than the cause of worse results.")]},
   [],
   "Editor's full read: 'could largely not be verified' narrowed to many numbers, especially in the prospective report (the retrospective one had two misreported p-values and an unreported age gap); 'most numbers' in the short answer likewise; the plain no longer says the original studies found that cannabis 'stops' immunotherapy working or that the warning 'rests mainly' on them, and gives the sign-of-sicker-patients reading as the recheck's authors' suggestion; the authors' floor-rounding limit added; a how-point says 'with any of three tests'."),
 "cl_coc_fingerprint_contact": (INC / "v65_w1655.json", {
   "magnitude": [
    ("After touching street cocaine: BZE in donors' unwashed prints; cocaine detected up to 48 hours after contact, not later.",
     "After touching street cocaine: BZE in donors' unwashed prints. After touching pure cocaine powder: cocaine detected up to 48 hours after contact, not later.")]},
   [],
   "Editor's full read: the 48-hour persistence is placed with the pure cocaine powder experiment (magnitude), the short answer cut to 30 words, and the card on unwashed hands says the street powder itself held traces of the breakdown product."),
 "cl_n2o_blood_clots": (INC / "v65_w1656.json", {
   "statement": [
    ("half had damage to the brain tissue, such as bleeding or strokes, and four had seizures.",
     "half had damage to the brain tissue, such as bleeding or areas of tissue starved of blood, four had seizures, and a few also had damage to the spinal cord and nerves from nitrous oxide (myeloneuropathy); the first local man had had passing tingling in his arms while using it."),
    ("The authors cite, second-hand, an academic centre's records in which 5% of people who used nitrous oxide had a clotting event.",
     "The authors cite, second-hand, a study of one large academic medical centre's records of people who used nitrous oxide, in which the share with a clotting event was estimated at 5%.")],
   "plain": [
    ("mostly people around 21, mostly using it often for months or years.",
     "mostly young adults aged 16 to about 30, most using it often for months or years. Half of those 12 had damage to the brain tissue, four had seizures, and a few also had nerve damage from the gas.")]},
   [],
   "Editor's full read: the harms the review reports added to the plain (brain tissue damage in half, seizures in four, nerve damage in a few) and nerve damage to the statement (anchors 3 and 6); ages given as 16 to about 30, not 'around 21'; the short answer no longer says all 12 used regularly; the 5% from one centre's records stated as that study's estimate."),
 "cl_meth_heart_failure_recovery": (INC / "v65_w1656.json", {
   "statement": [
    ("The harm did not vanish: emergency visits and hospital admissions stayed more common in those who stopped than in the controls,",
     "The harm did not vanish: emergency visits, hospital admissions and heart failure admissions stayed more common in those who stopped than in the controls,"),
    ("and no difference in hospital visits in the main analysis",
     "and no significant difference in emergency visits or admissions in the main analysis"),
    ("Limits named by the authors: a retrospective chart review in one health system; who stopped was not random and was judged from urine tests that may not reflect long-term use, and three (37.5%) of those who stopped had a positive test in the second year; only people with repeated heart scans were included, so those who died or were lost to follow-up were left out; medicine use could not be confirmed; the small numbers limit the adjusted analyses.",
     "Limits named by the authors: a retrospective chart review in one health system; stopping was judged from urine tests that may not reflect long-term use, and three of those who stopped had a positive test in the second year (given as 37.5%, so a share of those with later results; urine results at 24 months were available for 19 of the 28), a high rate of return to use that in their view likely pushed the results towards finding no difference; only people with repeated heart scans were included, so those who died or were lost to follow-up were left out; many people using methamphetamine were likely enrolled during emergency visits or hospital stays; medicine use could not be confirmed; the small numbers limit the adjusted analyses. Who stopped was also not decided at random (editors' note).")]},
   [],
   "Editor's full read: heart failure admissions added to what stayed more common after stopping than in controls; preserved-ejection-fraction visits 'no significant difference' in the main analysis; the 37.5% given with its denominator problem (of those with later results, not of all 14); the limits list keeps only the authors' own (return to use likely biasing towards no difference, enrolment during emergency visits or stays added) and marks 'not random' as the editors'; a how-point says 'on average'."),
}

# the published answer patched this batch (jones_2022c part only)
P = {
 "cl_mdma_lasting_depression": (R / "data/claims/mdma.json", {
   "plain": [
    ("Does ecstasy leave people depressed or suicidal? Not in the largest study read here.",
     "Does ecstasy leave people depressed or suicidal? In the largest study read here, people who had used it were not more likely to report serious distress or suicidal thoughts.")]},
   [],
   "Editor's full read of the Jones & Nock (2022) addition: the plain's 'Not in the largest study read here' (a no-harm verdict from one survey of lifetime use) becomes what the survey found, that people who had used it were not more likely to report serious distress or suicidal thoughts; the question no longer names 'Suicide Tuesday', the comedown days after use, which none of the three studies measured."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1655_simple.json": {
  "cl_opi_overdose_survivors_brain_hearing": {
    "how": [(1, "These two were also most of that group, so the study cannot single them out.",
                "These two were also 36 of the 60 in that group, and the paper reports no test of them against other opioids.")]},
  "cl_can_immunotherapy_interaction": {
    "short": "Not shown: a recheck of the two Israeli studies behind this warning (140 and 102 patients) found their groups differed at the start and many numbers could not be verified.",
    "how": [(2, "and 4 could not be reproduced at all.", "and 4 could not be reproduced with any of three tests.")]},
  "cl_coc_fingerprint_contact": {
    "short": "Not from unwashed hands: in a UK lab study, three people who only touched cocaine had its breakdown product, often taken as a sign of use, in their fingerprints."},
 },
 "w1656_simple.json": {
  "cl_n2o_blood_clots": {
    "short": "It has been linked to them. Doctors have reported clots in brain veins in 12 mostly young people, most using it regularly, and a large lung clot in another man."},
  "cl_meth_heart_failure_recovery": {
    "how": [(0, "pumping strength rose about 11 points in those who stopped", "pumping strength rose about 11 points on average in those who stopped")]},
  "cl_mdma_lasting_depression": {
    "q": "Does ecstasy cause lasting depression or suicidal thoughts?"},
 },
}

# cards: file -> [(page, exact statement, {field: (old, new)})]
TF = {
 "w1655_simple.json": [
  ("prescription-opioids", "In a Tehran hospital, about one in five people treated for an overdose of opioids such as methadone or tramadol had hearing loss.",
   {"statement": ("people treated for an overdose of opioids such as methadone or tramadol had hearing loss.",
                  "people treated for a drug overdose whose urine showed only opioids, such as methadone or tramadol, had hearing loss.")}),
  ("methadone-buprenorphine", "In a Tehran overdose study, methadone being common among people with hearing loss shows it harms hearing more than other opioids.",
   {"why": ("Methadone and tramadol were also most of the opioids found in the whole opioid-only group. The study cannot show any drug caused the loss.",
            "The paper reports no test of methadone against other opioids, and methadone and tramadol were 36 of the 60 people whose urine showed only opioids. A one-time study cannot show any drug caused the loss.")}),
  ("cocaine", "Finding cocaine's breakdown product in a fingerprint from unwashed hands proves the person took cocaine.",
   {"why": ("people who only touched street cocaine had the breakdown product in prints from unwashed hands.",
            "people who only touched street cocaine, which itself held traces of the breakdown product, had it in prints from unwashed hands.")}),
 ],
}

out = {}
for cid, (p, fields, new, log) in {**C, **P}.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1655_simple.json", "w1656_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
