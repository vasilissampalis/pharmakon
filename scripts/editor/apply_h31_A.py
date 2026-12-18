#!/usr/bin/env python3
"""h31 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h31/editor-full-A.md
to the answers of writers 1401 and 1402, to cl_gen_drug_busts_overdoses (data/claims/general.json, the part writer 1401's
patch added), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; CL = R / "data/claims"; H = R / "data/verification/v65/h31"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_YAK = "PMC full text PMC9639061 (BMJ Open), all sections; the online supplement was not read"
SRC_FRI = "PMC full text PMC11681375 (JAMA Health Forum), all sections and the record's funding list; the supplement was not read"

# claim id -> (path, {field: [(old, new)]}, [new anchors], changelog, {top-level field: new value})
C = {
 "cl_fent_stimulant_lacing_myth": (INC / "v65_w1401.json", {
   "statement": [("no one said they had added fentanyl to cocaine or methamphetamine, and no one reported",
                  "no one said they had added fentanyl to cocaine or methamphetamine on purpose, and no one reported")],
   "plain": [("None said they had added fentanyl to cocaine or meth, and none knew first-hand",
              "None said they had put fentanyl in cocaine or meth on purpose, and none knew first-hand")]},
   [], "Editor's full read: 'on purpose' restored where the answer says no participant had added fentanyl to stimulants (statement, plain, a how-point), as the paper says ('no participant reported intentionally adding'; anchor 6); the short answer no longer states the myth false in general ('Not that these sellers knew of'); a cocaine card names the study's group.",
   {}),
 "cl_opi_marketing_children": (INC / "v65_w1401.json", {
   "statement": [("the youth plans and campaigns found are Janssen's (one with Janus).",
                  "the company plans and the two youth campaigns described are Janssen's (one with Janus), and a June 2006 briefing to members of the US Congress by the Pain Care Forum, a coalition of drug makers and advocacy groups, with the American Pain Foundation, also argued for pain treatment in young patients.")],
   "plain": [("such as sports coaches.", "such as coaches."),
             ("presented to the public as fighting prescription drug abuse among teenagers",
              "presented to the public as raising awareness of prescription drug abuse among teenagers")]},
   [anchor("yakubi_2022", "Results > Opioid industry targeting of children > Advocacy to policy makers, 1st and 2nd paragraphs",
           "Pain Care Forum advocated for pain treatment in young patients",
           "The Pain Care Forum, a coalition of pharmaceutical companies and advocacy organisations, and the American Pain Foundation presented a June 2006 briefing on the 'Epidemic of Pain in America' to members of Congress; its supporting material showed that the Forum advocated for pain treatment in young patients, stressing that pain affects people at all stages of life, including infants and children.",
           "supports", SRC_YAK)],
   "Editor's full read: the statement no longer says that all youth plans found are Janssen's: the Pain Care Forum's 2006 briefing to Congress also argued for pain treatment in young patients (new anchor); 'coaches', not 'sports coaches' (plain, a how-point, a card); the school-nurse programme was presented as 'raising awareness of' teenage prescription drug abuse, not 'fighting' it (plain, a how-point, a card).",
   {}),
 "cl_gen_drug_busts_overdoses": (CL / "general.json", {
   "statement": [("In two US cities studied by different teams, more overdose deaths",
                  "In two US cities, studied by two research teams with one author in common (Bradley Ray, first author of the Indianapolis study and last author of the San Francisco one, by the Crossref records; editors' note), more overdose deaths"),
                 ("Status: replicated in two cities by different teams; both observational.",
                  "Status: replicated by the same team (two cities, but the studies share an author); both observational.")],
   "grade.inconsistency": [("Two studies in two cities, by different teams, with different methods",
                            "Two studies in two cities, by teams with one author in common (so not independent replication), with different methods")],
   "grade.reasoning": [("which is why the status is replicated, but",
                        "which is why the status is replicated by the same team (the two studies share an author, Bradley Ray), but")]},
   [], "Editor's full read (the part added by writer 1401's patch): the two studies share an author (Bradley Ray, first author of Ray et al. 2023 and last author of Kral et al. 2025, by the Crossref records), so they are not by different teams: status replicated to replicated-same-team, as METHODS §6.4 defines it; statement and grade notes reworded; a general card no longer calls Indianapolis's overdose deaths opioid deaths (they were not split by substance).",
   {"status": "replicated-same-team"}),
 "cl_can_secondhand_smoke_arteries": (INC / "v65_w1402.json", {}, [],
   "Editor's full read: the short answer no longer states the myth false in general from a rat study ('Not shown to be', as the statement says).",
   {}),
 "cl_nic_vape_bans_taxes_smoking": (INC / "v65_w1402.json", {
   "statement": [("funders listed: the NIH and the US Food and Drug Administration's Center for Tobacco Products)",
                  "funders listed: the NIH, the US Food and Drug Administration's Center for Tobacco Products and the US National Institute on Drug Abuse)"),
                 ("went with less vaping (1.1 points) and, the authors write, less smoking too.",
                  "went with less vaping (1.1 points) and, the authors write, less smoking too (their Conclusions say only that the rise in smoking was not evident with it).")],
   "plain": [("went with less vaping and, the authors write, less smoking too.",
              "went with less vaping and no rise in smoking.")]},
   [anchor("friedman_2024", "Funding (the PMC record's funding list)", "[FUNDING] US National Institute on Drug Abuse",
           "The PMC record's funding list also names the US National Institute on Drug Abuse.", "qualifies", SRC_FRI)],
   "Editor's full read: the 2024 study's third listed funder (the US National Institute on Drug Abuse) added, on a new anchor; Maryland's rule is said to go with no rise in smoking in the plain and a how-point, which both the Discussion and the Conclusions carry, and the statement notes that the Conclusions say only that.",
   {}),
 "cl_her_prison_heroin_treatment": (INC / "v65_w1402.json", {
   "statement": [("and saw the prison psychiatrist far more often (22.7 in 100 against 1.5)",
                  "and were far more likely to have seen the prison's psychiatric service (at least once: 22.7 in 100 against 1.5)")],
   "plain": [("(half the men stayed about seven months or less)", "(half the treated men stayed about seven months or less)")]},
   [], "Editor's full read: the psychiatric figures are shares of men with at least one consultation, not how often they were seen (statement; anchor 10); the median stay of 7.3 months is the treated men's (plain).",
   {}),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1401_simple.json": {
  "cl_fent_stimulant_lacing_myth": {
    "short": "Not that these sellers knew of. None of 30 people in prison in Rhode Island for making or selling drugs knew of it first-hand; most blamed accidents.",
    "how": [(0, "but nobody had done it or knew first-hand", "but nobody said they had done it or knew first-hand")]},
  "cl_opi_marketing_children": {
    "how": [(0, "such as sports coaches.", "such as coaches."),
            (1, "presented as fighting prescription drug abuse among teenagers", "presented as raising awareness of prescription drug abuse among teenagers")]},
 },
 "w1402_simple.json": {
  "cl_can_secondhand_smoke_arteries": {
    "short": "Not shown to be. In rats, brief exposure to cannabis smoke weakened how arteries widen as much as tobacco smoke did, and for longer."},
  "cl_nic_vape_bans_taxes_smoking": {
    "how": [(2, "went with less vaping and, the authors write, less smoking too.", "went with less vaping and no rise in smoking.")]},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)})]
TF = {
 "w1401_simple.json": [
  ("cocaine", "People who knew both the cocaine and opioid trades thought big suppliers were unlikely to lace cocaine with fentanyl on purpose.",
   {"statement": ("People who knew both the cocaine and opioid trades thought big suppliers were unlikely",
                  "In a Rhode Island prison study, sellers who knew both the cocaine and opioid trades thought big suppliers were unlikely")}),
  ("prescription-opioids", "An opioid painkiller maker planned to bring its message about pain to children through trusted adults such as sports coaches.",
   {"statement": ("such as sports coaches.", "such as coaches.")}),
  ("prescription-opioids", "A programme run with US school nurses, presented as fighting teen prescription drug abuse, had no link to opioid painkiller marketing.",
   {"statement": ("presented as fighting teen prescription drug abuse", "presented as raising awareness of teen prescription drug abuse")}),
  ("general", "In two US cities, more opioid overdose deaths than expected followed police drug seizures nearby, not fewer.",
   {"statement": ("more opioid overdose deaths than expected", "more overdose deaths than expected"),
    "why": ("both showed more opioid overdose deaths nearby", "both showed more overdose deaths nearby")}),
 ],
}

out = {}
for cid, (p, fields, new, log, top) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for k, v in top.items():
        c[k] = v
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
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
