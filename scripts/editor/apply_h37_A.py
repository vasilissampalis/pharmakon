#!/usr/bin/env python3
"""h37 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h37/editor-full-A.md
to the part of cl_mdma_memory that writer 1701's patch and fix pass added (Bailey et al., 2026), to writer 1702's two
new answers (cl_can_ibd_remission, cl_dxm_depression_bupropion), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h37"; CL = R / "data/claims"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"
SRC = "PMC HTML full text (all sections; figures not read)"
T = pathlib.Path("/home/claude/v65-scratch/h37/text")


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    txt = (T / ref / "pmc.txt").read_text(encoding="utf-8")
    if locate not in txt: sys.exit(f"locate not in {ref}: {locate!r}")
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


C = {
 "cl_mdma_memory": (CL / "mdma.json", {
   "statement": [
    ("EEG recorded during the task showed more power across several brain-wave bands after both drugs, which the authors note may also be due to practice,",
     "EEG recorded during the task showed more power across several brain-wave bands after both drugs (in the main analysis significantly only after MDMA; after both once the background 'aperiodic' activity was subtracted), which the authors note may also be due to practice,"),
    ("and they conclude, at minimum, that one session seems unlikely to have impaired working memory.",
     "and they conclude, at minimum, that one session seems unlikely to have impaired working memory. They also argue, still without a control group, that the further gain at 3 months may fit a lasting drug effect better than familiarity alone."),
    ("Limits of that study: no control group;",
     "Limits of that study: no control group; fewer people than planned (48 dosed, against a goal of 100);"),
   ],
   "magnitude": [
    ("practice alone in an earlier study, computed by the authors, d = 0.599 (95% CI 0.203 to 1.099).",
     "practice alone in an earlier study, computed by the authors, d = 0.599 (95% CI 0.203 to 1.099). Task-EEG power within the significant cluster, before against after: MDMA p-holm < 0.001, d = 0.496; psilocybin p-holm = 1.0, d = −0.028."),
   ],
   "plain": [
    ("and 29 took psilocybin (the drug in magic mushrooms), once, with therapists present. On a hard memory task a week or two later, people did better than before after MDMA and about the same after psilocybin,",
     "and 29 took psilocybin (the drug in magic mushrooms), once, with therapists present (16 of them took both, months apart). On a hard memory task 5 to 16 days later, people did better than before after MDMA and not clearly differently after psilocybin,"),
   ]},
   [anchor("bailey_2026", "Results > EEG oscillatory activity, 2nd paragraph",
           "while the difference between sessions for the psilocybin condition was not significant",
           "Post hoc analysis of task-related frequency power within the significant cluster: higher after dosing overall (p = 0.004), with a session-by-drug interaction (p = 0.009) driven by the MDMA group (p-holm < 0.001, Cohen's d = 0.496, BF10 = 45.70); the change in the psilocybin group was not significant (p-holm = 1.0, Cohen's d = −0.028, BF10 = 0.203).",
           "qualifies"),
    anchor("bailey_2026", "Methods > Participants, 1st paragraph",
           "this is below our initial recruitment goal of 100 participants",
           "50 healthy people consented; one withdrew before dosing and one was excluded on the day of dosing for high blood pressure, leaving 48 who received a single dose of MDMA or psilocybin; this was below the initial recruitment goal of 100, recruitment being cut short by resource limitations.",
           "qualifies"),
    anchor("bailey_2026", "Discussion, 9th paragraph",
           "may therefore be more consistent with a sustained drug-related change than with familiarity alone",
           "While stating that without a control group they cannot conclude that the drugs caused the changes, the authors argue that, because practice gains are usually largest between the first and second exposure and then plateau, the persistence of gains at the 3-month follow-up may be more consistent with a sustained drug-related change than with familiarity alone, and that differing patterns between the two drugs may reflect their distinct pharmacology.",
           "qualifies")],
   "Editor's full read: the task-EEG power rise was significant in the main analysis only after MDMA (new anchor, Results > EEG oscillatory activity, 2nd paragraph; magnitude adds both groups' figures); the authors' second reading, that the further gain at 3 months may fit a lasting drug effect better than familiarity, added (new anchor, Discussion, 9th paragraph); the sample below the planned 100 added to the limits (new anchor, Methods > Participants, 1st paragraph); plain: 16 people took both drugs, the test was 5 to 16 days after the dose, and psilocybin scores 'not clearly different' rather than 'about the same'; lines: the short answer and two cards say 5 to 16 days, the brain-wave how-point names the MDMA-only main result, and the how-point on outside-clinic studies says almost every study, not all, tested people only after they started."),
 "cl_can_ibd_remission": (INC / "v65_w1702.json", {
   "statement": [
    ("did not bring more remission than a dummy (placebo) treatment, and did not change the inflammation seen at endoscopy, in the four small randomised trials",
     "did not bring significantly more remission than a dummy (placebo) treatment, nor significantly change the inflammation seen at endoscopy, in the small randomised trials"),
    ("The reviewers conclude that the evidence does not support using these products in place of approved treatments.",
     "The reviewers call the evidence inconclusive as to whether these products might have a positive effect in inflammatory bowel disease, and conclude that it does not support using them in place of approved treatments."),
    ("people with severe disease, other illnesses, or psychiatric or addiction diagnoses left out;",
     "most trials without people with moderate to severe disease or complex other illnesses, and people with psychiatric or addiction diagnoses left out; notable dropouts in some trials;"),
    ("and their procedures took longer (median 41 against 33.5 minutes),",
     "and their procedures took longer (median 41 against 33.5 minutes), with more of the sedative propofol given in total but not significantly more per minute of procedure (P = .082),"),
   ]},
   [anchor("jugl_2026", "Abstract, Conclusions",
           "Current evidence is inconclusive as to whether THC-containing cannabis products might have a positive effect",
           "Current evidence is inconclusive as to whether THC-containing cannabis products might have a positive effect in IBD, given heterogeneous findings and mostly low-to-moderate evidence quality; higher-quality cannabis research is needed.",
           "qualifies"),
    anchor("loeb_2025", "Results, 2nd paragraph, and Table 2",
           "There was a significant difference in the duration of endoscopy of any type",
           "Table 2: total propofol given during endoscopy was higher in those reporting cannabis use than in those not reporting it (P < .001), while propofol per minute of procedure did not differ significantly (P = .082); endoscopy took longer in those reporting cannabis use (median 41 against 33.5 minutes, P < .001).",
           "qualifies")],
   "Editor's full read: remission and endoscopy stated as not significantly different (remission in three trials, endoscopy in two, not 'the four'); the reviewers' overall verdict, evidence inconclusive, added (new anchor, Abstract, Conclusions); the limits say most trials left out moderate to severe disease (one enrolled it) and name the dropouts; Loeb's higher total propofol with no significant difference per minute added (new anchor, Results, 2nd paragraph, and Table 2); lines and a card: most trials, not all four, reported outcomes that did not match their plans (Discussion, 6th paragraph: three of the four); the rate line says remission did not clearly improve."),
 "cl_dxm_depression_bupropion": (INC / "v65_w1702.json", {
   "plain": [
    ("Side effects such as dizziness, nausea and dry mouth were more common on the combination,",
     "Side effects such as dizziness, nausea and dry mouth were more common on the combination (against bupropion alone, not by a statistically significant margin),"),
   ]},
   [],
   "Editor's full read: the short answer names both comparisons (bupropion alone or a dummy pill) and the combination, not DXM alone, as what brought remission; the plain says the side-effect gap against bupropion alone was not statistically significant; a card no longer says 'so far' of two trials one review found."),
}

LINES = {
 "w1701_simple.json": {
  "cl_mdma_memory": {
   "short": "In one clinic study, healthy adults scored no worse on a hard memory task 5 to 16 days after one dose of MDMA or psilocybin than before (29 people each).",
   "how": [(2, "Brain waves during the task were stronger after both drugs, which may also be practice.",
               "Some brain waves during the task were stronger after both drugs (in the main test, only after MDMA), which may also be practice."),
           (3, "and all were tested only after they started.",
               "and almost every study tested people only after they started.")]},
 },
 "w1702_simple.json": {
  "cl_can_ibd_remission": {
   "how": [(3, "All four trials were small, their reports did not match what they planned to measure,",
               "All four trials were small, most reported outcomes that did not match their plans,")],
   "rate": "Low: the trials agree that remission did not clearly improve, but there were few, they were small, and most reported outcomes that did not match their plans; the clinic study shows only a link and relied on what people said."},
  "cl_dxm_depression_bupropion": {
   "short": "No: DXM combined with the antidepressant bupropion brought depression remission to 40 to 47 in 100 adults in two trials, against 16 to 17 on bupropion alone or dummy pills."},
 },
}

TF = {
 "w1701_simple.json": [
  ("mdma", "In a clinic study, healthy adults did worse on a hard memory task a week or two after one dose of MDMA.",
   {"statement": ("a week or two after one dose of MDMA.", "5 to 16 days after one dose of MDMA.")}),
  ("psilocybin", "In a clinic study, one dose of psilocybin, the drug in magic mushrooms, was followed by worse scores on a hard memory task.",
   {"why": ("Scores a week or two later did not clearly change.", "Scores 5 to 16 days later did not clearly change.")}),
 ],
 "w1702_simple.json": [
  ("cannabis", "In small trials of adults with Crohn's disease or colitis, remission was not clearly more common on cannabis than on a dummy treatment.",
   {"why": ("They were small, and their reports did not match what they planned to measure.",
            "They were small, and most reported outcomes that did not match their plans.")}),
  ("dxm", "DXM, the cough-medicine ingredient, has been tested as part of a depression medicine in randomised trials.",
   {"why": ("Only two short trials so far.", "The review found only two short trials.")}),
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
    if new and c["verification"]["status"] == "ai-anchored":  # new anchors await a second reader
        c["verification"]["status"] = "metadata-verified"
        log += " Verification status back to metadata-verified until the new anchors are checked."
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

for fn in ("w1701_simple.json", "w1702_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "rate", len(L["rate"].split()), "words")

for p, d in out.items():
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", p.relative_to(R))
