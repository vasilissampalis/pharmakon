#!/usr/bin/env python3
"""h29 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h29/editor-full-B.md
to five of six answers (w1303: three; w1304: two), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h29"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog); field "grade.risk_of_bias" edits that domain's note
C = {
 "cl_opi_infections_pneumococcal": ("v65_w1303.json", {
   "statement": [("to explain the whole link; weaker hidden factors could explain part of it.",
                  "to explain away even the lower end of the link's confidence interval (1.36); weaker hidden factors could explain part of it.")],
   "plain": [("In Tennessee's Medicaid public health plan from 1995 to 2014, 1,233 people who got invasive pneumococcal disease",
              "In Tennessee's Medicaid public health plan from 1995 to 2014, among people who had filled an opioid prescription at some point, 1,233 who got invasive pneumococcal disease")]},
   [], "Editor's full read: the short answer, the plain and a card say that everyone studied had filled an opioid prescription at some point (the 25 against 14 in 100 are shares within that group, not of all people with the infection); the hidden-factor check is stated as what would explain away the lower end of the confidence interval, as the paper says, not 'the whole link'."),
 "cl_opi_testosterone": ("v65_w1303.json", {
   "statement": [("and in 24% (16% to 33%) in the 2 studies that used the insulin tolerance test; the authors note",
                  "and in 24% (16% to 33%) in the 2 studies that used the insulin tolerance test, one of which also found an inadequate cortisol response in 22% of its control subjects, against 33% and 50% of its people on opioids; of 21 studies of this hormone system, 9 found it suppressed, 4 stimulated and 8 unaffected (the two largest found lower cortisol than in controls); the authors note"),
                 ("In single included studies, impotence and erectile dysfunction",
                  "Data on symptoms were limited, and one included study found no link between sexual dysfunction and opioid use; in single included studies, impotence and erectile dysfunction"),
                 ("in which 78% reported sexual dysfunction (both second-hand)",
                  "in which 78% reported sexual dysfunction while 19% had low testosterone (both second-hand; the review notes that chronic pain itself can affect sexual function)"),
                 ("it calls the condition reversible, with testosterone normalising within a month",
                  "it calls the condition reversible, saying testosterone may normalise within a month")],
   "plain": [("turned up in about 15 to 24 in 100 people.",
              "turned up in about 15 to 24 in 100 people, though studies of it disagreed and in one small study about 1 in 5 people not on opioids also tested low."),
             ("In two small studies most men reported less sex drive or erection problems,",
              "In two small studies most men reported less sex drive or erection problems (another found no link),")]},
   [anchor("devries_2020", "sc_devries_2020",
           "Results > Systematic review of all hypothalamus–pituitary–end organ axes > Hypothalamic–pituitary–adrenal axis, 1st paragraph",
           "inadequate cortisol peaks 22% (n = 4) of the control subjects",
           "21 studies (1,095 patients) described the effects of opioid use on the adrenal (HPA) axis: 9 reported an inhibitory effect, 4 a stimulatory effect and 8 no effect; the 2 largest (176 and 170 people) showed lower blood cortisol and ACTH in people using opioids than in controls. Of the 2 studies using the insulin tolerance test, one reported inadequate cortisol peaks in 22% (4) of control subjects, against 33% (6) of patients on intrathecal opioids and 50% (9) of those on oral opioids; in the other, 15% of the people using opioids had an insufficient cortisol response.",
           "qualifies", "PMC HTML full text, PMC7054712 (all sections; figures and supplement not read)")],
   "Editor's full read: the low-cortisol figure gets its context (studies of this hormone system disagreed: 9 of 21 found it suppressed, 8 no effect; in one insulin tolerance test study 22% of control subjects also responded inadequately; new anchor, de Vries, Results > Hypothalamic–pituitary–adrenal axis, 1st paragraph) in the statement, plain and a how-point; the one study finding no link with sexual dysfunction is named; the 78% with sexual dysfunction stands beside the 19% with low testosterone in the same study; the review's 'may normalise' keeps its hedge; the spread of results is no longer said to depend on the test used (de Vries says only that tests and cut-offs differed)."),
 "cl_lsd_microdosing_adhd": ("v65_w1303.json", {}, [],
   "Editor's full read: a how-point no longer says the gap in improvement between people who believed they had LSD and those who did not was 'not tested for chance' (the paper calls it nominal and explored it); it says the paper does not show it to be more than chance."),
 "cl_bup_care_home_rejection": ("v65_w1304.json", {
   "plain": [("Do nursing homes and rehab facilities take people treated for opioid addiction like anyone else?",
              "Do nursing homes take people treated for opioid addiction like anyone else?")]},
   [], "Editor's full read: the question and the plain name nursing homes only (the study kept skilled and subacute nursing facilities and left out acute rehabilitation facilities and rest homes), not 'care homes' or 'rehab facilities'."),
 "cl_opi_sis_treatment_entry": ("v65_w1304.json", {
   "statement": [("Within 24 months 57.21% (95% CI 50.9 to 63.5) of them had entered treatment (",
                  "By the study's estimate (cumulative incidence, which allows for people followed for less time; 261 entries among the 621 were seen during follow-up), 57.21% (95% CI 50.9 to 63.5) of them would have entered treatment within 24 months ("),
                 ("reached 23.06% (16.2 to 29.9) of the 902 within 24 months (95 events)",
                  "had an estimated cumulative incidence of 23.06% (16.2 to 29.9) at 24 months (95 events among the 902 during follow-up)")],
   "magnitude": [("57.21% (50.9 to 63.5) within 24 months among 621.",
                  "cumulative incidence at 24 months 57.21% (50.9 to 63.5) among 621 (261 entries seen during follow-up)."),
                 ("23.06% (16.2 to 29.9) within 24 months among 902, 95 events.",
                  "cumulative incidence at 24 months 23.06% (16.2 to 29.9) among 902, 95 events seen during follow-up.")],
   "plain": [("Within two years, about 57 in 100 of those not in treatment at the start had entered it, and about 23 in 100 of everyone said they had gone at least six months without injecting, which was linked with methadone and other treatment.",
              "The study estimated that within two years about 57 in 100 of those not in treatment at the start would enter it, and about 23 in 100 would go at least six months without injecting (people were followed for different lengths of time; 261 entries into treatment and 95 stops were actually seen); stopping was linked with methadone and other treatment.")]},
   [anchor("debeck_2011", "sc_debeck_2011", "2. METHODS > 2.3. Statistical Analyses, 1st paragraph",
           "participants who remained persistent active injectors were censored as of their last study follow-up",
           "Cox regression with time zero at recruitment; the event date was the first questionnaire at which a participant reported injection cessation in the previous six months or engagement in addiction treatment; participants without the event were censored at their last study follow-up or June 2006, whichever came first.",
           "qualifies", "PMC HTML full text, PMC5590717 (all sections; figures not read)")],
   "Editor's full read: the 57 and 23 in 100 are the study's estimates of cumulative incidence at 24 months, which allow for people followed for different lengths of time (new anchor, Methods 2.3), not shares of everyone who said so: 261 entries into treatment among 621 and 95 stops among 902 were actually seen; statement, magnitude, plain, a how-point and two cards say so. The short answer leads with treatment entry, not 'Many did move on'."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how, or [(old, new)] for str fields
LINES = {
 "w1303_simple.json": {
  "cl_opi_infections_pneumococcal": {
    "short": "Yes, a link: in one US study of people ever prescribed opioids, 25 in 100 with a serious bacterial infection were taking them, against 14 in 100 without it."},
  "cl_opi_testosterone": {
    "how": [(0, "depending on the test and cut-off used.", "and studies used different tests and cut-offs."),
            (2, None, "About 15 to 24 in 100 people had low cortisol, a hormone the body needs under stress; but studies of it disagreed, and in one small study about 1 in 5 people not on opioids also tested low.")]},
  "cl_lsd_microdosing_adhd": {
    "how": [(1, "a gap not tested for chance.", "a gap the paper does not show to be more than chance.")]},
 },
 "w1304_simple.json": {
  "cl_bup_care_home_rejection": {
    "q": "Do nursing homes take people treated for opioid addiction like anyone else?"},
  "cl_opi_sis_treatment_entry": {
    "short": "Many entered addiction treatment. At one Vancouver site, weekly visitors did so at 1.33 times the rate of less frequent visitors, and treatment was linked with quitting injecting.",
    "how": [(0, None, "The study estimated that within two years about 57 in 100 of those not in treatment at the start would enter it, and about 23 in 100 would go at least six months without injecting.")]},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim (all pages) whose field holds old
TF = {
 "w1303_simple.json": [
  ("cl_opi_infections_pneumococcal", "why", "25 in 100 were, against 14 in 100.",
   "Among people who had been prescribed opioids at some point, 25 in 100 were, against 14 in 100."),
  ("cl_opi_testosterone", "why", "It depended on the test and the cut-off each study used.",
   "Studies used different tests and cut-offs."),
 ],
 "w1304_simple.json": [
  ("cl_opi_sis_treatment_entry", "statement",
   "more than half of the supervised injection site's visitors not in treatment entered addiction treatment within two years.",
   "more than half of the supervised injection site's visitors not in treatment were estimated to enter addiction treatment within two years."),
  ("cl_opi_sis_treatment_entry", "why", "About 57 in 100 of them entered treatment within two years.",
   "The study estimated about 57 in 100, allowing for people followed for different lengths of time."),
  ("cl_opi_sis_treatment_entry", "statement",
   "about 23 in 100 people at the site said they went six months or more without injecting within two years.",
   "about 23 in 100 people at the site were estimated to go six months or more without injecting within two years."),
  ("cl_opi_sis_treatment_entry", "why", "Stopping was by their own report.",
   "This is an estimate allowing for different lengths of follow-up, and stopping was by their own report."),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn in set(LINES) | set(TF):
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            elif f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for cid, f, o, n in TF.get(fn, []):
        hits = 0
        for page, items in d["tf"].items():
            for it in items:
                if it.get("claim") == cid and o in it[f]:
                    it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if not hits: sys.exit(f"tf {cid}.{f}: no card holds {o[:60]!r}")
        print("card", cid, f, hits)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
