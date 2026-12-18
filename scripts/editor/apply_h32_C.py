#!/usr/bin/env python3
"""h32 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h32/editor-full-C.md
to the answers of writers 1455 and 1456, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h32"
DATE = "2026-12-18"
BY = "AI reader (v65 editor's full read C), from the PMC HTML full text"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

def anchor(ref, pmc, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": DATE,
            "source_read": f"PMC open-access full text, {pmc} (pmc.txt: every section and table; figures and supplements not in the text)"}

C = {
 "cl_opi_new_doctor_turned_away": ("v65_w1455.json", {
   "statement": [("asking whether it was all right that their mother took opioids for pain (long-term opioid treatment for chronic back pain).",
                  "asking whether it was all right that their mother took opioids for pain (the scenario was meant to simulate an older adult on long-term opioid treatment for chronic pain; back pain after an old car accident was described only to clinics that asked for more).")],
   "plain": [("posing as the son or daughter of an older woman who takes opioids for long-term back pain.",
              "posing as the son or daughter of an older woman who takes opioids for long-term pain."),
             ("could end up buying opioids on the street or going without care for other illnesses.",
              "could end up buying opioids on the street or getting less care for other illnesses.")]},
   [],
   "Editor's full read: the back pain was described only to clinics that asked for more (Methods, 4th paragraph), so the statement and plain no longer put it in the first question; the authors' worry is 'reduced access to treatment for other medical and psychiatric comorbidities' (Discussion, 5th paragraph), so the plain and a how-point say 'less care', not 'going without care'."),
 "cl_can_grows_wildlife": ("v65_w1455.json", {
   "statement": [("in the middle of a published range whose top is about fifteen times its bottom",
                  "near the middle of a range from published and unpublished sources whose top is about fifteen times its bottom"),
                 ("They conclude that lower flows are likely to have lethal",
                  "They conclude that in the most affected watersheds lower flows are likely to have lethal"),
                 (" A correction to the paper fixes its flow equations and, the journal notes, does not change the results.", "")],
   "plain": [("Not the way it was grown in the hills of northern California.",
              "Not the way it was grown in California's forests."),
             ("One study counted cannabis plants from the air in four river valleys and used",
              "One study counted cannabis plants from the air in four river valleys in the north of the state and used"),
             ("the authors judge this likely to kill or harm threatened salmon and trout and sensitive amphibians,",
              "the authors judge that in the worst-hit valleys this is likely to kill or harm threatened salmon and trout and to push sensitive amphibians further into decline,")]},
   [],
   "Editor's full read: the fishers came from two California populations, one in the southern Sierra Nevada (Gabriel, Methods), so the short answer and plain no longer place them in northern California; the authors' judgement on salmon, trout and amphibians is for 'the most impacted' watersheds and is 'further decline' for amphibians (Bauer, Abstract); the water-use range is from published and unpublished sources (Bauer, Methods). The sentence on Bauer's correction rested on no anchor and was taken out: the correction (PLoS One 2015;10(9):e0137935, PMC4559473), read by the editor, corrects only the equations of the Methods' hydrologic subsection and says the errors do not affect the results. The fix-pass line above (0.1.1) also lists fixes made to the other answers of writer 1455."),
 "cl_alc_closing_hours_violence": ("v65_w1455.json", {},
   [anchor("rossow_2012", "PMC3380552", "Methods > Statistical analyses, 1st paragraph; Results, 1st paragraph; Table 2",
           "separate analyses of the set of cities that had extended (n = 10) or restricted",
           "To assess symmetry, the Methods describe separate analyses of the set of cities that had extended (n = 10) or restricted (n = 3) the closing hours; the Results and Table 2 give closing hours restricted in 10 cities, extended in 3 and first extended then restricted in 5 (editors' reading: the Methods' two counts are the reverse of the Results and Table 2).",
           "qualifies")],
   "Editor's full read: the short answer no longer says 'No, the opposite' for an association, and is 28 words (it was 31); a how-point no longer reads as if the city centre had a third fewer assaults than the nearby area (it fell by about a third while the nearby area stayed about level); the statement's note that the Methods' counts of extending and restricting cities are the reverse of the Results and Table 2 now rests on a new anchor. The fix-pass line above (0.2.0) also lists fixes made to the other answers of writer 1455."),
 "cl_xc_dmn_ego_network": ("v65_w1456.json", {
   "statement": [("partly the same original datasets, and one author is shared with the 2026 analysis)",
                  "partly the same original datasets, and two of its authors, Timmermann and Nutt, are also authors of the 2026 analysis, an editors' note from the reference records)"),
                 ("but that it is unclear how central the network is to any therapeutic benefit, that the direction of causality is difficult to ascertain,",
                  "but that it is unclear how central the network is to any therapeutic benefit; it sees clear associations between reduced connectivity within the network, altered states of consciousness and therapeutic outcomes, but writes that the direction of causality is difficult to ascertain,")],
   "grade.reasoning": [("The two papers overlap in data and share an author,", "The two papers overlap in data and share two authors,")]},
   [],
   "Editor's full read: the 2023 review shares two authors with the 2026 analysis (Timmermann and Nutt, by the reference records), not one; the statement gives the review's own reading of 'clear associations' with altered states and therapeutic outcomes beside its caution on causality (anchor 15); the mescaline card on what one review did not include was taken off (a review's silence, not a fact worth telling)."),
 "cl_alc_brain_recovery": ("v65_w1456.json", {
   "statement": [("More past-year binge episodes went with smaller volumes, falling faster over time, in 13 of 42 brain regions tested after correction for multiple tests: 12 grey matter regions (frontal, parietal, temporal and occipital) and the corpus callosum, the main bridge between the brain's halves, although for the corpus callosum Table 2 prints a positive main coefficient (0.090) beside a negative one over time (−0.005), so the paper's own figures leave the direction there unclear.",
                  "Past-year binge episodes were significantly linked with volume in 13 of 42 brain regions tested after correction for multiple tests: with smaller volumes in 12 grey matter regions (frontal, parietal, temporal and occipital; the text adds faster decline over time in the superior frontal and rostral middle frontal regions), and with the corpus callosum, the main bridge between the brain's halves, where Table 2 prints a positive main coefficient (0.090) beside a negative one over time (−0.005), so the paper's own figures leave the direction unclear. (Table 2's test column as printed puts 13 grey matter regions under the bar, four temporal and two occipital, where the text counts 12, with two temporal and one occipital; editors' reading.)"),
                 ("which Table 2 as printed does not show passing the paper's bar).",
                  "which Table 2 as printed does not show passing the paper's bar; Table 2 as printed also puts other regions under the bar in this analysis that the text does not name, among them the precentral, postcentral, inferior parietal and precuneus regions, and its lower rows may be misaligned).")],
   "magnitude": [("with accelerated decline (interaction p < 0.001 for each);",
                  "with accelerated decline (interaction p < 0.001 for each in the text; Table 2 prints 0.003 and < 0.001);"),
                 ("pass the Bonferroni bar (0.05/42 = 0.0012) on likelihood ratio tests,",
                  "pass the Bonferroni bar (0.05/42 = 0.0012) on likelihood ratio tests by the text (Table 2's column as printed puts 13 grey matter regions under it, lingual at 0.001),")],
   "plain": [("In a US study that followed 690 young people with yearly scans for up to ten years, more binge drinking went with smaller brain volumes in 13 of the 42 brain areas tested.",
              "In a US study that followed 690 young people with up to ten yearly scans, more binge drinking went with smaller volumes in 12 of the 42 brain areas tested, and was also linked with a 13th, the corpus callosum (the bridge between the brain's halves), in a direction the paper's own figures leave unclear."),
             ("had a larger bridge between the brain's halves (the corpus callosum) than those who kept going",
              "had a larger corpus callosum than those who kept going")]},
   [anchor("gonzalez_2026", "PMC12765173", "Table 2, column 'LRT (P value)' of both models, rows 'Superior frontal' to 'Pericalcarine'",
           "Lingual | 0.001 | -0.132 | 0.119",
           "Table 2 as printed, past-year binge model, likelihood ratio test P values under the Bonferroni bar of 0.0012 for grey matter: superior frontal, rostral middle frontal, caudal middle frontal, superior parietal, inferior parietal, supramarginal, precuneus, superior temporal, inferior temporal, banks of the superior temporal sulcus, fusiform and lateral occipital (each < 0.001) and lingual (0.001). Within-person model: under the bar also medial orbitofrontal, precentral, postcentral, precuneus and transverse temporal (< 0.001) and inferior parietal (0.001), regions the Results text does not name. Editors' count: 13 grey matter regions in the past-year model, four temporal and two occipital, against the text's 12 (two temporal, one occipital); from the 'Cingulate' heading row down the table's columns may be misaligned.",
           "qualifies")],
   "Editor's full read: the statement no longer says that more binges went with a smaller corpus callosum (Table 2's coefficients leave the direction unclear) and gives faster decline over time only for the two regions the text names (Table 2 prints 0.003 for one); Table 2 as printed puts 13 grey matter regions, not 12, under the bar in the first model and more regions than the text names in the within-person model (new anchor); the plain says 'up to ten yearly scans', not 'for up to ten years', and names the corpus callosum's unclear direction; a how-point likewise."),
}

LINES = {
 "w1455_simple.json": {
  "cl_opi_new_doctor_turned_away": {
    "how": [(3, "may turn to street opioids or go without care for other illnesses.",
                "may turn to street opioids or get less care for other illnesses.")]},
  "cl_can_grows_wildlife": {
    "short": "Not as grown in California: poisons killed 1 in 10 fishers (a rare forest animal) with a known cause of death, and every poisoned one lived near illegal grows.",
    "how": [(3, "The authors judge this likely to harm threatened salmon, trout and sensitive amphibians;",
                "The authors judge that in the worst-hit watersheds this is likely to harm threatened salmon and trout and further reduce sensitive amphibians;")]},
  "cl_alc_closing_hours_violence": {
    "short": "Not in these studies. In 18 Norwegian cities, each extra hour bars could stay open went with about 16 in 100 more police-recorded city-centre assaults on weekend nights.",
    "how": [(1, "In Newcastle, Australia, earlier closing for city-centre pubs, with other rules, went with about a third fewer night-time assaults than in a nearby nightlife area.",
                "In Newcastle, Australia, after city-centre pubs had to close earlier, with other rules, night-time assaults there fell by about a third, while in a nearby nightlife area they stayed about level.")]},
 },
 "w1456_simple.json": {
  "cl_alc_brain_recovery": {
    "how": [(0, "In the US study (yearly scans), more binge drinking went with smaller volumes in 13 of the 42 brain areas tested: 12 grey matter areas and the corpus callosum, where the paper's own table leaves the direction unclear.",
                "In the US study (yearly scans), more binge drinking went with smaller volumes in 12 of the 42 brain areas tested; it was also linked with the corpus callosum, but the paper's own table leaves that direction unclear.")]},
 },
}

# cards to take off: file -> [(page, claim, statement)]
DROP = {
 "w1456_simple.json": [("mescaline", "cl_xc_dmn_ego_network", "A 2023 review of default mode network studies in humans included none on mescaline.")],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("evidence["):
                i = int(f[9:f.index("]")]); e = c["evidence"][i]
                e["extracted"] = rep(e["extracted"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for a in new:
        if any(x.get("locate") == a["locate"] for x in c["evidence"]): sys.exit(f"{cid}: anchor already present")
        c["evidence"].append(a)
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

for fn, items in DROP.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, cid, st in items:
        hits = [t for t in d["tf"][page] if t["claim"] == cid and t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {cid} on {page}: {len(hits)} matches")
        d["tf"][page].remove(hits[0])

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
