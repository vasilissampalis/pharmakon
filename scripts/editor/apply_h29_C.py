#!/usr/bin/env python3
"""h29 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h29/editor-full-C.md
to six answers (w1305: three; w1306: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h29"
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
 "cl_bup_video_visits": ("v65_w1305.json", {
   "plain": [(", with no clear difference between towns and the country. Video visits were rare",
              "; the link was much the same in towns and in the country. Video visits were rare")]},
   {}, [],
   "Editor's full read: 'no clear difference between towns and the country' could read as rural and urban veterans stopping alike (rural veterans stopped less, Table 1); it is the link that did not differ (Results, Evaluation of Effect Modification), in the plain and how; 'but' gives video visits as about 3 to 5 in 100 (substance use and mental health care)."),
 "cl_opi_takehome_deaths": ("v65_w1305.json", {
   "statement": [("no clear change in the trend, and no rise linked to the change.",
                  "no clear change in the trend, and no rise in the monthly trend after the change.")]},
   {}, [],
   "Editor's full read: 'no rise linked to the change' contradicted the April 2020 jump stated below it, which this design cannot separate from the change; now 'no rise in the monthly trend after the change'. How: the differences between all six groups, not only the men's, were unplanned and exploratory (Methods, 3rd paragraph)."),
 "cl_psi_arrests_race": ("v65_w1305.json", {
   "plain": [("The link was clear in White, Indigenous, Asian and multiracial adults,",
              "Lower odds of at least one kind of arrest were clear in White, Indigenous, Asian and multiracial adults,"),
             ("This was one survey at one point in time, so it shows a link,",
              "Each person answered the survey once, so it shows a link,")]},
   {2: [("serious violence 0.57 (0.41, 0.79), p 0.0009;", "serious violence 0.57 (0.41, 0.79), p 9e-04 as printed;")]}, [],
   "Editor's full read: the short answer said people 'reported lower odds' (a statistical result read as what people said): now they were less likely to report an arrest; the plain says the lower odds were clear for at least one kind of arrest in each of those groups (Table 4: in White adults only property crime and serious violence), and that each person answered once (the survey pooled 2002 to 2020, not one point in time; also in the rate line). Anchor 2: the serious-violence P value given as Table 2 prints it (9e-04)."),
 "cl_xc_first_psychedelic_later_drinking": ("v65_w1306.json", {
   "statement": [(" As a rough editors' calculation, if about 59 in 100 of the men who did not use psychedelics drank heavily at 25, an odds ratio of 0.54 would correspond to about 44 in 100 of those who did; the paper gives no rates by group.",
                  " The paper gives no rates by group.")],
   "magnitude": [("No rates by exposure group are given; rough editors' calculation: with about 59 in 100 in the unexposed, OR 0.54 corresponds to about 44 in 100 in the exposed.",
                  "No rates by exposure group are given.")]},
   {}, [],
   "Editor's full read: the editors' calculation (about 44 in 100 of the men who used psychedelics drinking heavily at 25) removed: it applied the fully adjusted odds ratio to the whole sample's crude rate, an absolute figure the paper does not give and the unadjusted odds ratio (0.82, interval including no difference) does not show."),
 "cl_xc_teen_psychedelics_psychosis": ("v65_w1306.json", {
   "statement": [("Within 119 pairs of identical twins where only one had used psychedelics, the twin who had used",
                  "Within pairs of identical twins where only one had used psychedelics (119 such pairs; 103 to 105 pairs with both twins' answers in the models), the twin who had used")]},
   {}, [anchor("simonsson_2024", "sc_simonsson_2024",
               "Table 3, rows 'Co-twin control' and note a; Results > Descriptive Statistics, 1st paragraph",
               "pairs of monozygotic twins where both individuals were included in the analysis",
               "Co-twin control models (Table 3) used the pairs of identical twins in which both twins were included in the analysis: 104, 103 and 104 pairs for self-reported psychotic symptoms (unadjusted, substance-specific, substance-aggregated) and 105 pairs in each model for self-reported manic symptoms; 119 identical twin pairs differed in psychedelic use (Results > Descriptive Statistics).",
               "qualifies", "PMC full text PMC10938246")],
   "Editor's full read: the co-twin analyses used 103 to 105 of the 119 identical pairs that differed in use (Table 3, new anchor), not all 119 (statement, how); the LSD page's first card led with the raw link (slightly more psychosis-like experiences) and the page had no card of the main finding: now it states the myth (more after other drugs were counted) as false, with the raw link in the why."),
 "cl_psi_therapy_side_effect_reporting": ("v65_w1306.json", {
   "statement": [("so what is known about the side effects of psilocybin therapy rests on thin evidence (Marinis",
                  "so what is known about the side effects of psilocybin therapy remains uncertain, as the authors conclude (Marinis"),
                 ("As described from the same group's earlier reviews (second-hand), median adherence was similar",
                  "As described from other reviews (second-hand: the MDMA figure from the same group's earlier review, the esketamine and SSRI figures from reviews the authors cite), median adherence was similar"),
                 ("with some indication in one trial that it rose with dose, and that the review",
                  "with some indication in one trial that it rose with dose, which the authors read as suggesting a causal effect of the treatment itself, and that the review")],
   "plain": [("it found no sign that the published papers left out side effects;",
              "it found small mismatches but no sign that the published papers systematically left out side effects;"),
             ("The authors note that suicidality was recorded as a side effect in some trials.",
              "The authors note that suicidality was recorded as a side effect in some trials, and that one trial gave some sign it rose with the dose, which they read as a sign the treatment itself may cause it.")]},
   {8: [("As described from the group's earlier reviews (second-hand): none of 13 MDMA-assisted therapy trials met adequate adherence, median 50%; esketamine 48%; SSRIs 50%;",
         "Second-hand: from the group's earlier review, none of 13 MDMA-assisted therapy trials met adequate adherence, median 50%; from other reviews the authors cite, esketamine 48% and SSRIs 50%;")]},
   [anchor("marinis_2025", "sc_marinis_2025",
           "Discussion, 6th paragraph; Abstract, Conclusions",
           "patients should be informed of the relative uncertainty of existing evidence on potential side-effects",
           "The authors conclude that the overall quality of side-effect reporting was inadequate (median adherence 50%), with an apparent improvement in trials published since 2020, and that patients considering psilocybin-assisted psychotherapy should be informed of the relative uncertainty of existing evidence on potential side-effects, given the risk of bias in existing studies (Abstract, Conclusions: discussions with patients should emphasise the current uncertainty regarding side-effects).",
           "supports", "PMC full text PMC12641409")],
   "Editor's full read: 'rests on thin evidence' replaced by the authors' own conclusion, uncertainty (new anchor); the esketamine and SSRI figures come from reviews the authors cite, not their own earlier work (statement, how, anchor 8 narrowed); the authors' reading that the dose-related suicidality in one trial suggests a causal effect of the treatment is stated (statement, plain, how), a harm the lines had left out; the registry comparison found small mismatches, not 'no sign' of left-out side effects (plain)."),
}

LINES = {
 "w1305_simple.json": {
  "cl_bup_video_visits": {
    "but": [("Few veterans had video visits, about 3 in 100,", "Few veterans had video visits, about 3 to 5 in 100,")],
    "how": [(1, "There was no clear difference between towns and the country.", "The link was much the same in towns and in the country.")]},
  "cl_opi_takehome_deaths": {
    "how": [(3, "and the findings for men were not predicted in advance.", "and the differences between groups were not predicted in advance.")]},
  "cl_psi_arrests_race": {
    "short": "Not in this survey: among 734,061 US adults, those who had ever used magic mushrooms were less likely to report a past-year arrest than those who never had.",
    "rate": [("Very low: one survey at one point in time shows a link, not a cause.",
              "Very low: one survey, in which each person answered once, shows a link, not a cause.")]},
 },
 "w1306_simple.json": {
  "cl_xc_teen_psychedelics_psychosis": {
    "how": [(1, "In 119 pairs of identical twins where only one had used LSD or magic mushrooms, that twin reported",
                "Comparing identical twins where only one had used LSD or magic mushrooms, that twin reported")]},
  "cl_psi_therapy_side_effect_reporting": {
    "how": [(2, "The authors note that suicidality was recorded as a side effect in some trials.",
                "Suicidality was recorded as a side effect in some trials; one trial gave some sign it rose with the dose, which the authors read as a sign the treatment itself may cause it."),
            (3, "about the same as trials of common antidepressants (SSRIs) in the authors' earlier work.",
                "about the same as trials of common antidepressants (SSRIs) in another review the authors cite.")]},
 },
}

# whole-card replacements: (file, page, claim, old statement, new item)
CARDS = [
 ("w1306_simple.json", "lsd", "cl_xc_teen_psychedelics_psychosis",
  "Before other drug use was counted, teens who had used LSD or magic mushrooms reported slightly more psychosis-like experiences.",
  {"claim": "cl_xc_teen_psychedelics_psychosis",
   "statement": "Once their other drug use was counted, Swedish teens who had used LSD or magic mushrooms reported more psychosis-like experiences than other teens.",
   "answer": False,
   "why": "They reported fewer. Only before other drugs were counted did they report slightly more, and almost all had used other drugs too. They answered once, at 15, so cause cannot be shown."}),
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
