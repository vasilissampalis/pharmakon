#!/usr/bin/env python3
"""h30 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h30/editor-full-C.md
to the answers of writers 1355 and 1356, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h30"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id: (file, {field: [(old, new)]}, {anchor index: [(old, new)]} (narrowing only), [new anchors], changelog)
C = {
 "cl_benzo_fish_pollution": ("v65_w1355.json", {
   "statement": [("In the newer, larger one, a field experiment (Brand et al., 2024),",
                  "In the newer one, a field experiment in a natural river and lake system (Brand et al., 2024),"),
                 ("in the laboratory the difference was clear in the first 10 hours but gone by 60 to 70 hours,",
                  "in the laboratory the difference was clear in the first 10 hours but no longer clear at 60 to 70 hours,")]},
   {}, [],
   "Editor's full read: 'the newer, larger one' removed (Brand released 90 trout; Hellstrom used about 200 salmon in the laboratory and 200 in the stream): now 'a field experiment in a natural river and lake system'; the laboratory difference in Hellstrom was not significant at 60 to 70 hours (P = 0.53), 'no longer clear' rather than 'gone'."),
 "cl_can_covid_outcomes": ("v65_w1355.json", {
   "statement": [("and so was former smoking (1.27, 1.25 and 1.42), the odds of death being as high in people who had quit as in people who still smoked.",
                  "and so was former smoking (1.27, 1.25 and 1.42), with no clear difference in the odds of death between people who still smoked and people who had quit (0.99, 0.86 to 1.14).")],
   "magnitude": [("1.37 (1.20 to 1.57).; former against never:", "1.37 (1.20 to 1.57); former against never:")]},
   {}, [],
   "Editor's full read: 'the odds of death being as high in people who had quit' stated a null comparison as equality (current against former smoking, OR 0.99, 0.86 to 1.14, Results, Comparing Current and Former Smoking): now 'no clear difference', in the statement and the nicotine card; the short answer said people using cannabis were 'more often' in intensive care, where the crude shares barely differ (6.8% against 6.5%, Table 1) and the finding is the adjusted odds (1.27): now 'higher odds ... after allowances'."),
 "cl_gen_antidepressant_response": ("v65_w1355.json", {
   "statement": [("functional unblinding (people guessing from side effects that they had the drug) cannot be fully ruled out;",
                  "functional unblinding (people guessing from side effects that they had the drug) cannot be fully ruled out, though the authors report that the response patterns it would be expected to produce were not seen;")]},
   {}, [],
   "Editor's full read: the limit 'functional unblinding cannot be fully ruled out' now carries the authors' own counter-evidence beside it (the response patterns expected from unblinding were not seen, Discussion, Strengths and limitations, 3rd paragraph; anchor 6)."),
 "cl_gen_reboxetine_hidden_trials": ("v65_w1356.json", {
   "population": [("trials completed from 1990 to 2003)", "trials completed up to 2003)")]},
   {}, [],
   "Editor's full read: population: the trials were completed up to 2003 (Table 1 dates one trial only 'before 1996', so 'from 1990' is not given); card: reboxetine was compared with a dummy pill in 8 of the 13 trials, so 'with all 13 trials counted' is now 'with all its trials against a dummy pill counted, published or not'."),
 "cl_gen_gabapentinoids_back_pain": ("v65_w1356.json", {
   "statement": [("No deaths or hospital stays were reported.",
                  "No deaths or hospital stays were reported. The authors also note, citing other sources, that these medicines carry a potential for misuse, about which the National Health Service in England has issued advice (second-hand)."),
                 ],
   "plain": [("A 2017 review found only eight small trials, of different kinds,",
              "A 2017 review found only eight trials, most of them small and of different kinds,")]},
   {}, [anchor("shanthanna_2017", "sc_shanthanna_2017",
               "Discussion, 3rd paragraph; Introduction, 1st paragraph",
               "and potential for misuse",
               "The authors write, citing other sources, that the use of pregabalin or gabapentin is associated with significant adverse effects, cost and potential for misuse (Discussion, 3rd paragraph), and that concerns over excessive off-label use of gabapentin led the National Health Service in the United Kingdom to issue advisory guidance on the risk of misuse of gabapentinoids (Introduction, 1st paragraph) (second-hand).",
               "qualifies", "PMC full text PMC5557428")],
   "Editor's full read: the potential for misuse that the authors name, citing other sources (Discussion, 3rd paragraph; Introduction, 1st paragraph), was left out: added to the statement as second-hand (new anchor); plain: 'eight small trials' is now 'eight trials, most of them small' (the largest, Baron et al., had 313 people)."),
 "cl_can_sleep_midlife_actigraphy": ("v65_w1356.json", {
   "plain": [("Yet on a questionnaire, people rated their sleep the same whatever their weed use:",
              "Yet on a questionnaire, people's ratings of their own sleep showed no link with their weed use:")]},
   {}, [],
   "Editor's full read: plain: 'people rated their sleep the same whatever their weed use' stated a finding of no association as sameness: now 'ratings showed no link with their weed use' (Results, Primary Associations, 2nd paragraph; Table 3, OR 1.01, 0.98 to 1.04)."),
}

LINES = {
 "w1355_simple.json": {
  "cl_can_covid_outcomes": {
    "short": "No sign of it. In 72,501 US COVID-19 patients, recorded cannabis use went with higher odds of hospital and intensive care admission, after allowances, and no clear difference in deaths."},
 },
}

# whole-card replacements: (file, page, claim, old statement, new item)
CARDS = [
 ("w1355_simple.json", "nicotine", "cl_can_covid_outcomes",
  "In a US study of COVID-19 patients, people who had quit smoking tobacco still had higher odds of dying than people who never smoked.",
  {"claim": "cl_can_covid_outcomes",
   "statement": "In a US study of COVID-19 patients, people who had quit smoking tobacco still had higher odds of dying than people who never smoked.",
   "answer": True,
   "why": "After allowing for age, vaccination and other illnesses, their odds of death were not clearly different from those of people still smoking. It shows a link, not a cause."}),
 ("w1356_simple.json", "general", "cl_gen_reboxetine_hidden_trials",
  "When the unpublished trials of the antidepressant reboxetine were added, it still clearly beat a dummy pill for depression.",
  {"claim": "cl_gen_reboxetine_hidden_trials",
   "statement": "When the unpublished trials of the antidepressant reboxetine were added, it still clearly beat a dummy pill for depression.",
   "answer": False,
   "why": "With all its trials against a dummy pill counted, published or not, reboxetine was not clearly better. Only its published trials had made it look better."}),
]

out = {}
for cid, (fn, fields, anch, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for i, pairs in anch.items():
        for o, n in pairs: c["evidence"][i]["extracted"] = rep(c["evidence"][i]["extracted"], o, n, f"{cid}.evidence[{i}]")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn in set(LINES) | {x[0] for x in CARDS}:
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            elif f == "how":
                for i, o, n in v:
                    L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for f2, page, cid, old, item in CARDS:
        if f2 != fn: continue
        hits = [k for k, it in enumerate(d["tf"][page]) if it.get("claim") == cid and it["statement"] == old]
        if len(hits) != 1: sys.exit(f"card {page} {cid}: {len(hits)} matches")
        d["tf"][page][hits[0]] = item
        print("card", page, cid)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
