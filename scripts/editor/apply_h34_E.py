#!/usr/bin/env python3
"""h34 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h34/editor-full-E.md
to the answers of writer 1559 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h34"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
SRC = "PMC full text (PubMed Central HTML, fetched into the h34 scratch folder), read in full"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": SRC}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

W = INC / "v65_w1559.json"

C = {
 "cl_her_prison_jobs_taiwan": (W, {
   "statement": [
     ("also went with higher adjusted odds (1.31, 1.13 to 1.52), as did compulsory rehabilitation (15 people, 6 of them without a job salary).",
      "also went with higher adjusted odds (1.31, 1.13 to 1.52), though its unadjusted odds were not clearly higher (1.12, 0.99 to 1.28); the table also prints higher adjusted odds for compulsory rehabilitation, but that group had only 15 people (6 of them without a job salary) and its printed interval is too narrow for so few (see below)."),
     ("Overall, 47.79% of people without a job salary before were without one two years later,",
      "Overall, by the editors' reading of a mislabelled Table 1 row (see below), 47.79% of people without a job salary before were without one two years later,")],
   "plain": [
     ("In Taiwan's national records it went the other way.", "On jobs, Taiwan's national records point the other way.")]},
   [],
   "Editor's full read: observation and rehabilitation's odds were higher only after adjustment (unadjusted 1.12, 0.99 to 1.28, Table 2); the compulsory rehabilitation row is no longer stated as a finding (15 people, an interval too narrow for so few); the 47.79% and 16.01% marked as the editors' reading of a mislabelled Table 1 row; the plain keeps the surprise to jobs; a card says the observation gap was clear only after adjustment."),
 "cl_ket_ambulance_injury_pain": (W, {
   "statement": [
     ("emergence phenomena (the table counts unpleasant mood, agitation and hallucinations under this heading; 24 of 120,",
      "emergence phenomena (which, the table's note says, include symptoms such as unpleasant mood, agitation and hallucinations; 24 of 120,"),
     ("with morphine, nausea (12 of 113, 10.6%, against 8 of 120, 6.7%, with ketamine). No severe adverse event",
      "with morphine, nausea (12 of 113, 10.6%, against 8 of 120, 6.7%, with ketamine). Lowered consciousness (a score of 13 or less out of 15) was recorded in 8 of 120 (6.7%) with ketamine against 3 of 113 (2.7%), vomiting in 6 against 5 and high blood pressure in 5 against 1; none of these differences was clear (lowered consciousness: risk difference 4.0 points, −1.4 to 9.5). Side effects did not rise after the first 30 minutes among people with data (5 of 40 with ketamine, 9 of 49 with morphine). No severe adverse event"),
     ("At 15 minutes, pulse and blood pressure rose slightly with ketamine and fell with morphine (differences:",
      "At 15 minutes, pulse and blood pressure had changed little or risen slightly with ketamine and changed little or fallen slightly with morphine, so they were higher with ketamine (differences:"),
     ("follow-up ended on arrival in hospital, where people given ketamine may then have received opioids;",
      "side effects were recorded only until arrival in hospital (the authors call follow-up limited to the time before hospital, though the methods say it ended 24 hours after the last administration of the study drug), and people given ketamine may then have received opioids in hospital;")],
   "plain": [
     ("None was severe and none needed treatment.", "None led anyone to leave the study, and none needed treatment."),
     ("and people were followed only until they reached hospital.", "and side effects were recorded only until people reached hospital.")]},
   [anchor("lecornec_2024", "Table 3, rows 'Vomiting', 'Decreased consciousness (GCS score ≤13)' and 'Hypertension'",
           "Decreased consciousness (GCS score ≤13)a | 8 | 6.7 (2.2 to 11.2) | 3",
           "Ketamine (n = 120) against morphine (n = 113), adverse effects in the first 30 minutes: vomiting 6 (5.0%) against 5 (4.4%), risk difference 0.6 (−4.9 to 6.0); decreased consciousness (Glasgow Coma Scale score of 13 or less) 8 (6.7%) against 3 (2.7%), risk difference 4.0 (−1.4 to 9.5); hypertension 5 (4.2%) against 1 (0.9%), risk difference 3.3 (−0.7 to 7.3).",
           "qualifies"),
    anchor("lecornec_2024", "Results > Adverse Events Analysis, 1st paragraph",
           "We did not observe any increase in adverse events after 30 minutes",
           "Emergency physicians documented observed or reported adverse events at 15-minute intervals until arrival at the receiving emergency department; no increase in adverse events was observed after 30 minutes among patients with data available (5 of 40, 12.5%, with ketamine; 9 of 49, 18.4%, with morphine; P = .56).",
           "qualifies"),
    anchor("lecornec_2024", "Methods > Outcomes, 1st paragraph",
           "Follow-up ended 24 hours after the last administration of ketamine or morphine",
           "Methods: follow-up ended 24 hours after the last administration of ketamine or morphine for each patient, based on the half-time elimination of the study drugs; adverse events associated with either drug were actively sought.",
           "qualifies")],
   "Editor's full read: the other side effects in Table 3 added (lowered consciousness 8 of 120 against 3 of 113, vomiting, high blood pressure; none clearly different) with no rise after 30 minutes (new anchors); emergence phenomena 'include symptoms such as' (Table 3, note b); vital signs at 15 minutes worded by the within-group changes (several not clear alone); side effects were recorded only until hospital, while the methods give follow-up to 24 hours after the last administration (new anchor); plain: 'none led anyone to leave the study' (the paper's words, not 'none was severe'); a how-point says 'feeling sick'."),
}

LINES = {
 "w1559_simple.json": {
  "cl_ket_ambulance_injury_pain": {
    "how": [(1, "with morphine, sickness.", "with morphine, feeling sick (about 11 in 100)."),
            (3, "People were followed only until they reached hospital,", "Side effects were recorded only until people reached hospital,")]},
 },
}

TF = {
 "w1559_simple.json": [
  ("general", "In a Taiwan study, even a short observation stay for heroin use went with more joblessness than methadone treatment at home.",
   {"why": ("About 18 in 100 against 16 in 100 had no salaried job two years later; adjusted odds 1.31 times as high. A records study shows a link, not proof.",
            "About 18 in 100 against 16 in 100 had no salaried job two years later, a gap that was clear only after allowing for other differences (odds 1.31 times as high). A records study shows a link, not proof.")}),
 ],
}

out = {}
for cid, (p, fields, new, log) in C.items():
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
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
    for cid, L in d["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
