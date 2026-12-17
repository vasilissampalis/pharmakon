#!/usr/bin/env python3
"""h27 editor's sample (17 December 2026): apply the fixes proposed in data/verification/v65/h27/editor-sample.md
to six answers. Every replacement must match exactly once, or the script stops without writing."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h27"
DATE = "2026-12-17"; WHO = "AI reader (v65 editor's sample)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:60]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old,new)]}, new anchors, changelog text)
C = {
 "cl_gen_bronze_age_hair": ("v65_w1207.json", {
   "plain": [("the authors take this as a sign that people in Bronze Age Europe took these plants",
              "the authors take this as a sign that people on Bronze Age Menorca took these plants"),
             ("Because drugs get into hair from the blood,", "Because drugs are thought to get into hair from the blood,")],
   "statement": [("or, as they ask without evidence of their own, ceremonies led by shamans",
                  "or, as they ask, drawing on carvings from a nearby cave, ceremonies led by shamans")]},
   [anchor("guerra-doce_2023", "sc_guerra-doce_2023", "Methods > Preparation of extracts and chemical analysis, 2nd paragraph",
           "A lock of hair strands was minced with the use of scissors",
           "One lock of hair strands was minced, and three replicate samples taken from it were each extracted and analysed.",
           "qualifies", "PMC HTML full text, PMC10079862 (all sections and Table 1; figures not in the text and not read)")],
   "Editor's sample read: plain narrowed to the people of Menorca and the hair route hedged ('are thought to'); the shamanic-ceremony question credited to the nearby cave's carvings; the three samples named as portions of one lock (new anchor, Methods > Preparation of extracts, 2nd paragraph)."),
 "cl_benzo_hypnotic_mortality": ("v65_w1210.json", {
   "statement": [("cause of death was not available;",
                  "cause of death was not available; the authors note that more medical care could have found more cancers in those prescribed sleeping pills, though they doubt this explains the cancer link;")]},
   [anchor("kripke_2012", "sc_kripke_2012", "Discussion, 6th paragraph",
           "patients receiving hypnotics experienced more medical care than non-users",
           "The authors write that patients receiving hypnotics may have had more medical care than non-users, giving greater surveillance and potential cancer detection; they find it hard to imagine this explaining two- to threefold higher hazards for some cancers with no excess for others.",
           "qualifies", "PMC HTML full text, PMC3293137 (all sections and notes; figures and the supplemental files are not in the text and were not read)")],
   "Editor's sample read: the short answer names its comparison (matched patients prescribed none); the authors' note that more medical care could have found more cancers added to the limits and the cancer line (new anchor, Discussion, 6th paragraph)."),
 "cl_gen_born_painless": ("v65_w1201.json", {
   "statement": [("In two rare cases of people born feeling little or no pain, the painlessness went with more of the body's own painkilling chemicals, in one case report and in one laboratory study in mice that also tested one person;",
                  "In two rare conditions of people born feeling little or no pain, the painlessness went with the body's own painkilling chemicals: raised in one woman's blood (a case report), and, in mice and one woman, an opioid system that an opioid blocker undid (a laboratory study in mice that also tested one person; in her, levels were not measured);")]},
   [], "Editor's sample read: the first sentence and the short answer no longer say both people had more painkilling chemicals (levels were measured in one woman's blood and in mice; in the second woman only an opioid blocker's effect); the burning-skin line credited to Habib alone."),
 "cl_opi_nfl_players": ("v65_w1203.json", {
   "statement": [("which the authors compare with 12.7% lifetime misuse in the US general population aged 26 and older (2.9 times).",
                  "which the authors compare with 12.7% lifetime non-medical use in the US general population of a comparable age (2.9 times; the national survey's narrower definition applies here too).")],
   "plain": [("the authors put this at about three times the rate for men their age in a national survey, which counted misuse more narrowly.",
              "against 2.5 in 100 of men their age in a national survey, which counted misuse more narrowly.")]},
   [], "Editor's sample read: the 12.7% comparison given for 'a comparable age', as the paper says, with the narrower national definition; the plain gives the 2.5 in 100 of men their age instead of crediting the authors with 'three times'."),
 "cl_alc_women_men_gap": ("v65_w1208.json", {
   "statement": [("the gap between men and women in drinking and its harms narrowed steadily from people born around 1900 to people born in the 1990s.",
                  "the gap between men and women in drinking and its harms narrowed from people born around 1900 to people born in the 1990s, little until the cohorts born in the late 1960s and fast after them."),
                 ("and the most recent cohorts were at most 15 to 25 years old when measured,",
                  "the risky-drinking ratio for those born 1991 to 2000 rests on 4 estimates from 3 studies; and the most recent cohorts were at most 15 to 25 years old when measured,")],
   "plain": [("found that the gap has nearly closed; 50 of them were pooled.",
              "found that the gap has nearly closed among people born in the 1990s; 50 of them were pooled.")]},
   [], "Editor's sample read: the short answer leads with risky drinking (3 times to 1.2 times), as the question asks; 'narrowed steadily' replaced by the paper's slow-then-fast decline; the 1990s risky-drinking ratio's 4 estimates from 3 studies added to the limits."),
}

LINES = {  # w file -> claim -> field -> new value (whole field) or (old,new) list for list fields
 "w1207_simple.json": {"cl_gen_bronze_age_hair": {"how": [(1, "in all three samples tested.", "in all three portions of the lock that were tested.")]}},
 "w1210_simple.json": {"cl_benzo_hypnotic_mortality": {
    "short": "Not clearly. In US records, even people prescribed the fewest sleeping pills were linked with about 3.6 times the risk of dying of matched patients prescribed none.",
    "how": [(3, "those prescribed the fewest showed no clear increase.", "those prescribed the fewest showed no clear increase. More check-ups could have found more cancers, which the authors doubt explains it.")]}},
 "w1201_simple.json": {"cl_gen_born_painless": {
    "short": "Not always. One painless woman had 70% more of the body's own cannabis-like chemical in her blood; in another, blocking the body's own opioids brought pain back.",
    "how_src": [["habib_2019"], ["minett_2015"], ["minett_2015"], ["habib_2019"]]}},
 "w1208_simple.json": {"cl_alc_women_men_gap": {
    "short": "Less and less. Pooling 50 population studies, men born around 1900 were 3 times as likely as women to drink in risky ways; men born in the 1990s, 1.2 times.",
    "how": [(0, None, "Drinking at all: men born around 1900 were 2.2 times as likely as women, those born in the 1990s 1.1 times.")]}},
}

for cid, (fn, fields, new, log) in C.items():
    p = INC / fn; d = json.load(open(p, encoding="utf-8"))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, cl in LINES.items():
    p = H / fn; d = json.load(open(p, encoding="utf-8"))
    for cid, fs in cl.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                L[f] = v
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("lines", fn)
