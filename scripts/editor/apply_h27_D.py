#!/usr/bin/env python3
"""h27 editor's full read, group D (17 December 2026): apply the fixes in data/verification/v65/h27/editor-full-D.md to six of
seven answers (cl_gen_older_adult_overdoses needed none). Every replacement must match exactly once, or the script stops
before writing anything. Only these answers, their lines and their cards are touched."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h27"
DATE = "2026-12-17"; WHO = "AI reader (v65 editor's full read, group D)"
MINE = {"cl_alc_lawyers", "cl_gen_sport_youth_drinking", "cl_opi_ost_prison_deaths", "cl_gen_incarceration_overdose_deaths",
        "cl_gen_older_adult_overdoses", "cl_alc_red_wine_headache", "cl_alc_sexual_dysfunction"}

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

C = {
 "cl_alc_lawyers": ("v65_w1208.json", {
   "plain": [("The authors set this above what other studies found in other highly educated workers and in doctors.",
              "The authors set their figures above what other studies found in other highly educated workers and, on the test's first three questions alone, in doctors.")]},
   [], "Editor's full read: the plain's comparison with doctors named as one made on the test's first three questions (AUDIT-C), as the paper makes it."),
 "cl_gen_sport_youth_drinking": ("v65_w1208.json", {
   "statement": [("(in one, male hockey and female soccer players used the most cannabis and runners the least)",
                  "(in the same college study, male hockey and female soccer players used the most cannabis and runners the least)")]},
   [anchor("lisha_2010", "sc_lisha_2010", "4. Discussion, 8th paragraph",
           "Ford (2007) determined that in college athletes there is a difference in substance used",
           "Ford (2007), a study of college athletes, found substance use differed by type of sport: male hockey players and female soccer athletes showed the highest levels of marijuana use, and cross-country and track athletes the lowest rates of marijuana and other illicit drug use.",
           "qualifies", "PMC HTML full text, PMC3134407 (all sections and notes; its tables are not in the text and were not read)")],
   "Editor's full read: the hockey, soccer and running finding for cannabis named as the same college study (Ford, 2007) as for alcohol, with the players' sexes (new anchor, Discussion, 8th paragraph)."),
 "cl_opi_ost_prison_deaths": ("v65_w1209.json", {}, [],
   "Editor's full read: the short answer narrowed from 'Australian prisons' to one Australian state's prisons (New South Wales), as studied."),
 "cl_gen_incarceration_overdose_deaths": ("v65_w1209.json", {
   "statement": [("and no other individual or county factor was linked with a higher overdose risk; the hazard",
                  "and no other individual or county factor was linked with a higher overdose risk than being in a correctional facility; the hazard")]},
   [], "Editor's full read: the statement no longer says no other factor was linked with a higher overdose risk at all (the paper: none higher than incarceration); the short answer and a card name the comparison (other adults)."),
 "cl_alc_red_wine_headache": ("v65_w1210.json", {
   "statement": [("found in red wine at much higher levels than in white (about ten times, second-hand),",
                  "found in red wine at much higher levels than in white (for flavonols as a whole, about ten times, second-hand),")]},
   [anchor("devi_2023", "sc_devi_2023", "Abstract",
           "Red wine contains much higher levels of quercetin and its glycosides than white wine",
           "The authors write that red wine contains much higher levels of quercetin and its glycosides than white wine or other alcoholic beverages.",
           "supports", "PMC HTML full text, PMC10662156 (all sections and notes; Figure 1 is not in the text and was not read)")],
   "Editor's full read: the tenfold figure given for flavonols as a whole, as the cited studies measured it, not for quercetin alone (statement and a how line; new anchor, Abstract)."),
 "cl_alc_sexual_dysfunction": ("v65_w1210.json", {
   "statement": [("and wives not wanting sex with them, or being afraid to share a bed, when they were drunk.",
                  "and wives not wanting sex with them when they were drunk, or being afraid to share a bed with them when they were drunk because of the men's tendency to sexual aggression."),
                 ("and a single point in time, so it shows a link, not a cause;",
                  "and a single point in time, so it shows a link, not a cause; the answers were given early in recovery, and the authors cannot say how far that affected them;"),
                 ("of men who drink heavily over long periods", "of men with long-term alcohol use")],
   "plain": [("or because their wives did not want sex with them, or were afraid to share a bed, when they were drunk.",
              "or because their wives did not want sex with them when they were drunk, or were afraid to share a bed with them when they were drunk because they could be sexually aggressive.")]},
   [], "Editor's full read: the wives' fear of the men's sexual aggression when drunk, a harm the paper reports, restored (statement and plain); the authors' doubt about early recovery added to the limits; the earlier studies' 'chronic alcohol use' no longer called heavy drinking."),
}

LINES = {  # file -> claim -> field -> whole new value, or for how: [(index, old, new)]
 "w1208_simple.json": {"cl_gen_sport_youth_drinking": {"how": [(2,
    "; in one study of cannabis, hockey and soccer players used most and runners least.",
    "; the same study found male hockey and female soccer players used the most cannabis and runners the least.")]}},
 "w1209_simple.json": {
   "cl_opi_ost_prison_deaths": {"short": "Not for deaths, in this study. In one Australian state's prisons, people dependent on opioids were about three quarters less likely to die on methadone or buprenorphine than off it."},
   "cl_gen_incarceration_overdose_deaths": {"short": "Not in this study. US adults in a jail, prison or similar place in 2008 were about three times as likely as others to die of an overdose by 2019."}},
 "w1210_simple.json": {"cl_alc_red_wine_headache": {"how": [(1,
    "Red wine holds about ten times more quercetin than white wine, the authors write, citing other studies.",
    "Red wine holds much more quercetin than white wine; the group of plant substances it belongs to is about ten times higher, the authors write, citing other studies.")]}},
}

CARDS = {  # file -> [(claim, old statement, new statement)]
 "w1209_simple.json": [("cl_gen_incarceration_overdose_deaths",
    "In a large US study, adults in a jail, prison or similar facility in 2008 were about three times as likely to die of an overdose later.",
    "In a large US study, adults in a jail, prison or similar facility in 2008 were about three times as likely as other adults to die of an overdose later.")],
}

out = {}
def load(p):
    if p not in out: out[p] = json.load(open(p, encoding="utf-8"))
    return out[p]

for cid, (fn, fields, new, log) in C.items():
    assert cid in MINE
    d = load(INC / fn); c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, cl in LINES.items():
    d = load(H / fn)
    for cid, fs in cl.items():
        assert cid in MINE
        L = d["claims"][cid]
        for f, v in fs.items():
            if f == "how":
                for i, o, n in v: L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                L[f] = v

for fn, items in CARDS.items():
    d = load(H / fn)
    for cid, o, n in items:
        hits = [it for pg in d["tf"].values() for it in pg if it["claim"] == cid and it["statement"] == o]
        if len(hits) != 1: sys.exit(f"card {cid}: {len(hits)} matches")
        hits[0]["statement"] = n

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
