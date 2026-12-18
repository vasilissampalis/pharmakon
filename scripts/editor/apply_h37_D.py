#!/usr/bin/env python3
"""h37 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h37/editor-full-D.md
to writer 1708's three new answers (data/claims/_incoming/v65_w1708.json) and to their lines and myth-or-fact cards
(data/verification/v65/h37/w1708_simple.json). Every replacement must match exactly once, or the script stops without
writing anything. Writer 1705's answers are not touched."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
CL = R / "data/claims/_incoming/v65_w1708.json"; SIMPLE = R / "data/verification/v65/h37/w1708_simple.json"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read D)"
SRC = "PMC HTML full text (all sections; figures not read)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


C = {
 "cl_mph_school_learning": ({
   "statement": [
    ("They also scored slightly higher on the tests themselves, already before the teaching (0.6 more of 20 vocabulary questions",
     "They also scored slightly higher on the tests themselves, at the start of each unit as at its end (on average 0.6 more of 20 vocabulary questions"),
    ("Limits: one study at one specialised summer research classroom, with short units,",
     "Limits: one study at one specialised summer research classroom, which left out children known not to tolerate methylphenidate or not helped by an earlier full trial of it, with short units,")],
   "population": [
    ("taught in small groups in a school classroom",
     "taught in small groups in a school classroom; children with an IQ below 80, documented intolerance to methylphenidate or a failed earlier trial of it were excluded")],
   "grade.indirectness": [
    ("and mostly the lowest amount tried:",
     "mostly the lowest amount tried, and children who had not tolerated or not been helped by methylphenidate before left out:")],
   "plain": [
    ("broke about half as many class rules than on the dummy pill, every day.",
     "broke about half as many class rules as on the dummy pill, every day.")]},
   [anchor("pelham_2022", "Method > Participants, 3rd paragraph",
           "documented intolerance to methylphenidate or a failed trial of sustained release methylphenidate",
           "Exclusion criteria of the larger trial included full-scale IQ below 80; psychotropic medication for conditions other than ADHD; active medical or psychiatric conditions that stimulant treatment could worsen; documented intolerance to methylphenidate or a failed trial of sustained-release methylphenidate at full therapeutic doses; autism or Asperger's disorder; or conditions needing emergent treatment.",
           "qualifies")],
   "Editor's full read: the higher test scores on the medicine are said to show at the start of each unit as at its end (the paper's 0.2 and 0.6 are averages over both tests), not 'already before the teaching'; the exclusion of children known not to tolerate methylphenidate or not helped by an earlier trial of it added to the limits, population and indirectness note (new anchor, Method > Participants, 3rd paragraph); 'half as many ... as', not 'than' (plain, a how-point)."),
 "cl_gen_addict_word_snap_judgments": ({
   "statement": [
    ("'Relapse' and 'recurrence of use' were both tied to 'bad' about equally, but",
     "'Relapse' and 'recurrence of use' were both tied most strongly to 'bad', not significantly differently, but"),
    ("'pharmacotherapy' was tied to 'good' more strongly than 'medication-assisted treatment' (1.990 against 1.701), and",
     "'pharmacotherapy' was tied to 'good' more strongly than 'medication-assisted treatment' (1.990 against 1.701), though 'medication-assisted treatment' itself was not tied to 'bad' significantly more than to 'good', and")],
   "plain": [
    ("But when the same volunteers read a short story about a woman, swapping 'addict' for person-first words made no clear difference to how close they were willing to be to her;",
     "But when each volunteer read one short story about a woman, picked at random, the wording (a label such as 'addict' or person-first words) made no clear difference to how close they were willing to be to her;")]},
   [anchor("ashford_2018", "Discussion, 4th paragraph",
           "was not significantly different among the positive or negative",
           "The authors write that the association of 'medication-assisted treatment' was not significantly different between the positive and the negative, so the results do not support that it elicits stronger negative implicit bias, while 'pharmacotherapy' in its place is more likely to elicit stronger positive implicit bias.",
           "qualifies")],
   "Editor's full read: 'relapse' and 'recurrence of use' were both most strongly tied to 'bad' and did not differ significantly (not 'about equally'); 'medication-assisted treatment' itself was not tied to 'bad' more than to 'good', added to the statement and a how-point (new anchor, Discussion, 4th paragraph); the plain no longer says the same volunteers swapped wordings (each read one story, assigned at random); the but keeps the authors' view that the story test may have been too small; a general card says 'clearly less distance', the claim the study did not support."),
 "cl_scb_prison_paper": ({
   "statement": [
    ("and the richest square held about 212 times as much as the poorest (editors' calculation",
     "and the richest square held more than 200 times as much as the poorest (editors' calculation"),
    ("so pieces of the same sheet can hold very different amounts;",
     "so pieces of the same sheet can hold very different amounts; with this uneven spread and the different strengths of such drugs, they write, the effects can vary greatly and be unpredictable;")],
   "exposure": [
    ("5F-MDMB-PINACA, sent into prison", "5F-MDMB-PINACA, seized in a prison (how it came in is not reported)")],
   "magnitude": [
    ("the highest square about 212 times the lowest", "the highest square more than 200 times the lowest")],
   "plain": [
    ("with one square holding about 200 times as much as another.",
     "with one square holding more than 200 times as much as another."),
    ("so pieces of the same sheet can hold very different amounts of the drug.",
     "so pieces of the same sheet can hold very different amounts of the drug, and its effects can vary greatly and be unpredictable.")]},
   [anchor("vaccaro_2025", "Results and Discussion > 5F-MDMB-PINACA Quantification > Seized Paper Analysis, 2nd paragraph",
           "the psychoactive effects can vary greatly and be unpredictable",
           "The authors write that, because of the uneven distribution on the paper and the different potency of the synthetic cannabinoids used, the psychoactive effects can vary greatly and be unpredictable.",
           "supports")],
   "Editor's full read: the harm the authors draw from the uneven spread (effects can vary greatly and be unpredictable) added to the statement, plain, short answer's lead, a how-point and a card (new anchor, Results and Discussion > Seized Paper Analysis, 2nd paragraph); the exposure no longer says the sheet was sent into prison (the paper does not say how it came in); the ratio of the richest to the poorest square given as 'more than 200 times' (55.13 against 0.2591 is nearly 213, not 212 or 'about 200'); the short answer leads with the uneven spread."),
}

LINES = {
 "cl_mph_school_learning": {
  "how": [(1, "broke about half as many class rules than on the dummy pill, every single day.",
           "broke about half as many class rules as on the dummy pill, every single day.")]},
 "cl_gen_addict_word_snap_judgments": {
  "but": [(None, "the authors think any drug-problem label may push people away.",
           "the authors think any drug-problem label may push people away, and that the story test may have been too small.")],
  "how": [(2, "and 'pharmacotherapy' more than 'medication-assisted treatment'.",
           "and 'pharmacotherapy' more than 'medication-assisted treatment', though 'medication-assisted treatment' itself did not lean clearly to 'bad'.")]},
 "cl_scb_prison_paper": {
  "short": [(None, "Yes. A sheet seized in a UK prison carried a synthetic cannabinoid on every square tested, and one square held about 200 times as much as another.",
             "Yes, and unevenly: on a sheet seized in a UK prison, every square tested held a synthetic cannabinoid, but one held more than 200 times as much as another.")],
  "how": [(2, "So pieces of the same sheet can hold very different amounts of the drug.",
           "So pieces of the same sheet can hold very different amounts of the drug, and the authors say its effects can vary greatly and be unpredictable.")]},
}

TF = [
 ("general", "In one US study, a short story with person-first words made readers keep less distance than one with 'addict' did.",
  {"statement": ("made readers keep less distance", "made readers keep clearly less distance")}),
 ("synthetic-cannabinoids", "On a drug-soaked sheet seized in a UK prison, every piece held about the same amount of the drug.",
  {"why": ("One square held about 200 times as much as another. The authors say such papers are not made in a controlled way.",
           "One square held more than 200 times as much as another. The authors say such papers are not made in a controlled way, so the effects can be unpredictable.")}),
]

d = json.load(open(CL, encoding="utf-8"))
for cid, (fields, new, log) in C.items():
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    if any(e.get("locate") == a["locate"] for a in new for e in c["evidence"]): sys.exit(f"{cid}: anchor already added")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

s = json.load(open(SIMPLE, encoding="utf-8"))
for cid, fs in LINES.items():
    L = s["claims"][cid]
    for f, v in fs.items():
        for i, o, n in v:
            if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
            else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
for page, st, fs in TF:
    hits = [i for i, t in enumerate(s["tf"][page]) if t["statement"] == st]
    if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
    for f, (o, n) in fs.items():
        s["tf"][page][hits[0]][f] = rep(s["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for cid, L in s["claims"].items():
    print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))
open(CL, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
open(SIMPLE, "w", encoding="utf-8").write(json.dumps(s, ensure_ascii=False, indent=1) + "\n")
print("wrote", CL.relative_to(R), SIMPLE.relative_to(R))
