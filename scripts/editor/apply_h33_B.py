#!/usr/bin/env python3
"""h33 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h33/editor-full-B.md
to the answers of writers 1503 and 1504 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h33"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"
W3 = INC / "v65_w1503.json"; W4 = INC / "v65_w1504.json"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_SHAO = "PMC full text PMC12923706"
SRC_YIP = "PMC full text PMC7440116"
SRC_VOL = "PubMed Central open-access full text, PMC13400010 (every section and all five tables read)"
SRC_ENG = "PubMed Central open-access full text, PMC10156730 (every section and Table 1 read; appendix not read)"

C = {
 "cl_gen_betel_nut_harms": (W3, {
   "statement": [
    ("Lime added to the chew makes the nut's compounds form reactive molecules that damage DNA,",
     "With lime added to the chew, the nut's compounds can form reactive molecules that damage DNA,"),
    ("with chronic kidney disease and protein in the urine,",
     "with chronic kidney disease (of which chewing may be one possible cause, the review says) and, in middle-aged men, protein in the urine,"),
    ("irritability and poorer thinking, and the level of dependence",
     "irritability and poorer thinking, use is linked with more depressive symptoms, and the level of dependence"),
    ("that whether it brings on psychotic symptoms is unclear, some studies cited suggesting it may even ease symptoms of schizophrenia;",
     "that long-term, heavy use may be linked with psychotic symptoms that went away after stopping and came back on using again, though large studies of this are lacking and some studies cited suggest it may even ease symptoms of schizophrenia in some settings;")]},
   [anchor("shao_2026", "The prevalence and harm of betel nut addiction > Health hazards > Nervous system and psychological effects, 3rd paragraph",
           "betel nut use is positively correlated with depressive symptoms",
           "Betel nut use is positively correlated with depressive symptoms, with people who use it generally reporting more negative emotions and less extraversion (cited, second-hand).",
           "supports", SRC_SHAO)],
   "Editor's full read: the psychotic symptoms the review links with long-term heavy use (going away on stopping, returning on use) stated, not 'unclear'; the link with depressive symptoms added (new anchor); lime 'can' form DNA-damaging molecules (the review's hedge); chewing 'may be one possible' cause of chronic kidney disease, and the protein-in-urine finding was in middle-aged men.",
   {}),
 "cl_kra_product_contamination": (W3, {
   "plain": [("while the concentrated extract held neither,", "while the concentrated extract held no measurable amount of either,")]},
   [], "Editor's full read: the concentrated extract held no measurable metals or germs (below the tests' detection), not 'none' (plain, a how-point, a card).",
   {}),
 "cl_alc_hand_sanitiser_methanol": (W3, {},
   [anchor("yip_2020", "Summary box, 'What is already known about this topic?'",
           "some products imported into the United States have been found to contain methanol",
           "Alcohol-based hand sanitisers should only contain ethanol or isopropanol, but some products imported into the United States have been found to contain methanol.",
           "supports", SRC_YIP)],
   "Editor's full read: 'imported' products now rest on an anchor (the report's summary box); a card no longer calls the 67 products 'US hand sanitisers'; the short answer says 'by early July' (as of 8 July).",
   {}),
 "cl_can_opioids_after_injury": (W4, {
   "statement": [
    ("People who used cannabis did not need less opioid painkiller after an injury or an operation in the two US studies read here,",
     "People who used cannabis were not given or prescribed less opioid painkiller after an injury or an operation in the two US studies read here,")]},
   [anchor("volaski_2026", "Discussion, 1st paragraph",
           "with cannabis users experiencing a longer postoperative average",
           "The Discussion states that the study found notable differences in the duration of opioid use, with people who used cannabis having a longer average after surgery, and no notable differences in other pain management factors or in postoperative outcomes (infections, delayed unions, unplanned emergency department visits and unplanned revision surgeries).",
           "supports", SRC_VOL)],
   "Editor's full read: the Discussion's statement that opioid use lasted longer with cannabis, named in the statement, now rests on its own anchor (the abstract anchor was narrowed at re-check); 'were not given or prescribed less' in place of 'did not need less' (what was measured); a how-point says the ankle study could miss smaller differences, not 'real differences'.",
   {}),
 "cl_can_cbd_no_shield": (W4, {
   "statement": [
    ("THC levels in the blood did not differ significantly with CBD, while CBD levels rose with the amount given.",
     "THC levels in the blood did not differ significantly with CBD, while CBD levels rose with the amount given. Higher CBD ratios took longer to inhale and brought more coughing, and at those ratios longer inhaling went with lower blood levels of THC and CBD."),
    ("Of 64 people randomised, 18 did not finish, 12 of them because of unpleasant drug effects; only the 46 who finished were analysed.",
     "Of 64 people randomised, 18 did not finish, 12 of them because of unpleasant drug effects; of those who dropped out at their first visit, significantly more had been given the highest CBD ratio, which the authors think unlikely to be an effect of CBD because there was no dose response; only the 46 who finished were analysed.")]},
   [anchor("englund_2023", "Methods > Psychological measures > Community assessment of Psychic Experiences—state (CAPE-state), 1st paragraph",
           "The CAPE-state is a self-rated scale and was used to assess psychotic-like experiences",
           "The CAPE-state is a self-rated scale, used to assess psychotic-like experiences.",
           "qualifies", SRC_ENG),
    anchor("englund_2023", "Results > Cognitive effects > Spatial N-Back, 1st paragraph",
           "There were no significant differences between baseline and 0:1, or between CBD:THC ratios",
           "On the spatial N-back task there were no significant differences between baseline and THC alone (0:1), or between CBD:THC ratios (p > 0.008).",
           "supports", SRC_ENG),
    anchor("englund_2023", "Results > Participants and demographics, 1st paragraph; Discussion, 2nd paragraph",
           "on their first visit significantly more dropped out after receiving 3:1",
           "Of the participants who dropped out on their first visit, significantly more dropped out after receiving the 3:1 ratio, although there was no statistical difference between the number of sessions stratified by visit and CBD:THC ratio; as no dose response was seen, the authors find a specific CBD effect on drop-outs unlikely.",
           "qualifies", SRC_ENG),
    anchor("englund_2023", "Results > Physiological effects > Inhalation and coughing, 1st paragraph",
           "greater CBD:THC ratios increasing inhalation time and coughing in a dose responsive manner",
           "Greater CBD:THC ratios increased inhalation time and coughing in a dose-responsive manner; greater inhalation time was correlated with lower peak and area-under-the-curve concentrations of cannabinoids at higher CBD:THC ratios.",
           "qualifies", SRC_ENG)],
   "Editor's full read: 'CAPE, a self-rated scale' and the N-back result (among 'the other memory and attention tasks') now rest on anchors of their own (the re-check had narrowed the anchors that carried them); the paper's report that more first-visit drop-outs had the highest CBD ratio, and that higher CBD ratios brought longer inhaling and more coughing, with lower blood levels as inhaling lengthened, added (new anchors).",
   {}),
 "cl_opi_pseudoaddiction": (W4, {
   "statement": [
    ("the term has been used as a justification for opioid therapy in patients who may appear addicted.",
     "the term has been used as a justification for opioid therapy for pain that is not terminal in patients who may appear addicted.")]},
   [], "Editor's full read: the abstract's justification is for opioid therapy for non-terminal pain, as the abstract and its anchor say.",
   {}),
}

LINES = {
 "w1503_simple.json": {
  "cl_kra_product_contamination": {"how": [(0, "The concentrated extract held no metals or germs;", "The concentrated extract held no measurable metals or germs;")]},
  "cl_alc_hand_sanitiser_methanol": {"short": [(None, "4 had died by July.", "4 had died by early July.")]},
 },
 "w1504_simple.json": {
  "cl_can_opioids_after_injury": {"how": [(3, "too small to rule out real differences.", "too small to rule out smaller differences.")]},
 },
}

TF = {
 "w1503_simple.json": [
  ("kratom", "In a test of eight kratom products from shops near Chicago, seven held measurable metals and six held bacteria or fungi.",
   {"why": ("The concentrated extract held neither.", "The concentrated extract held no measurable amount of either.")}),
  ("alcohol", "In 2020 the FDA found 67 US hand sanitisers containing methanol, a toxic alcohol, and a US report described 15 adults poisoned by methanol after swallowing alcohol-based sanitiser; 4 had died by early July.",
   {"statement": ("the FDA found 67 US hand sanitisers containing methanol,", "the FDA found 67 hand sanitiser products containing methanol,")}),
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
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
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
