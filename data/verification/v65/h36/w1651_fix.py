#!/usr/bin/env python3
"""Writer 1651, batch h36: fix pass after checker 1661 (edits the staged answer, the alcohol answer in place, and the lines)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DATE = "2026-12-18"
LOC = "AI reader 1651 (v65 writer), from the PMC HTML full text"
SR = {
    "deen_2021": "PMC HTML full text, PMC8600590 (all sections, Tables 1 and 2; figures not read for values)",
    "rock_2026": "PMC HTML full text, PMC12894293 (all sections, Tables 1 to 3; figures not read for values)",
    "bala_2014": "PMC HTML full text, PMC4020790 (all sections and figure legends; figures not read for values)",
}


def A(ref, locator, locate, extracted, role="qualifies"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LOC,
            "located_on": DATE, "source_read": SR[ref]}


def rep(obj, field, old, new):
    assert obj[field].count(old) == 1, (field, old[:70])
    obj[field] = obj[field].replace(old, new)


def bump(v):
    a, b, c = (int(x) for x in v.split("."))
    return f"{a}.{b + 1}.0"


# ------------------------------------------------------------------ the legal-highs answer
pf = ROOT / "data/claims/_incoming/v65_w1651.json"
cl = json.load(open(pf, encoding="utf-8"))
c = cl[0]
assert c["id"] == "cl_gen_psa_legal_highs_deaths" and len(c["evidence"]) == 19

c["evidence"] += [
    A("deen_2021", "Discussion > Displacing and replacing NPS, 1st paragraph",
      "points to the potential for the PSA to have contributed to users turning or returning",
      "The authors write that the post-Act fall in NPS stimulant deaths and rise in MDMA and cocaine deaths is multi-factorial: MDMA "
      "became more readily available, and cocaine both cheaper and purer, over the 6-year study period; evidence of NPS displacing "
      "these drugs before the Act and the rise in MDMA and cocaine deaths after points to the potential for the Act to have "
      "contributed to users turning or returning to established stimulants."),
    A("rock_2026", "Abstract (Findings)",
      "peaked in 2017, NPS stimulants–notably cathinones–in 2015, and synthetic cannabinoid receptor agonists in 2018",
      "Detections of NPS opioids (primarily fentanyl analogues) peaked in 2017, NPS stimulants (notably cathinones) in 2015, and "
      "synthetic cannabinoid receptor agonists in 2018 and 2021.", role="supports"),
    A("rock_2026", "Introduction, 1st paragraph",
      "China has long been recognised as a primary source of NPS",
      "The authors write that there is very little evidence that NPS are made in the UK, the UK market instead being supplied by "
      "imports, and that China has long been recognised as a primary source of NPS."),
    A("rock_2026", "Discussion > Unanticipated consequences of NPS controls on market shifts, 1st paragraph",
      "Following the ban of stimulant NPS under the PSA, stimulant users appear to have returned",
      "The authors suggest that after the ban of stimulant NPS under the Act, stimulant users appear to have returned to classical "
      "substances, in particular cocaine, followed by a sharp rise in cocaine detections in deaths; that restrictions on one substance "
      "may be leading unintentionally to increased harms by steering users towards more potent alternatives; and that, while "
      "prohibition can reduce NPS availability, it may also drive people towards more harmful substances, so harm reduction is needed "
      "alongside legislative controls."),
]

rep(c, "statement",
    "Most NPS detected after the Act were of substances later also banned one by one under the older Misuse of Drugs Act (261 of the "
    "338 detections of such substances came after the Act).",
    "Of the 338 detections of substances first covered by the Act and later also banned one by one under the older Misuse of Drugs "
    "Act, 261 came after the Act; the paper prints these 338 as 86.0% of all 363 NPS detections, though 338 of 363 is 93.1% "
    "(editors' calculation).")
rep(c, "statement", "Over the same years, deaths with cocaine found rose", "Over the same years, deaths in which cocaine was found rose")
rep(c, "statement", "Deaths with synthetic cannabinoids found went from 38 to 157",
    "Deaths in which synthetic cannabinoids were found went from 38 to 157")
rep(c, "statement", "Synthetic cannabinoids, first detected in 2012, were detected 488 times, peaking at 87 detections in 2018 and 112 in "
    "2021, and fell to 14 (in 12 deaths) in 2022,",
    "Synthetic cannabinoids, first detected in deaths in 2012, were detected 488 times (detections, not deaths: one death can hold "
    "several), peaking at 87 detections in 2018 and 112 in 2021, and fell to 14 detections, in 12 deaths, in 2022,")

rep(c, "plain", "deaths where they were found more than doubled", "deaths in which they were found more than doubled")
rep(c, "plain", "Deaths with cocaine found rose too", "Deaths in which cocaine was found rose too")
rep(c, "plain", "found that synthetic cannabinoid deaths peaked in 2018 and 2021, years after the UK ban, and almost vanished in 2022,",
    "found that synthetic cannabinoids were found in deaths most often in 2018 and 2021, years after the UK ban, and almost vanished "
    "from deaths in 2022,")

rep(c, "magnitude", "Deen 2021: NPS deaths 91 (3 years before)", "Deen 2021: deaths in which NPS were found 91 (3 years before)")
rep(c, "magnitude", "Cocaine deaths 1,346 and 2,393", "Deaths in which cocaine was found 1,346 and 2,393")
rep(c, "magnitude", "no history of drug misuse 20.9% and 6.9%.",
    "no history of drug misuse 20.9% and 6.9%. Substances first under the Act, later under the older law: 77 detections before, 261 "
    "after, of 338 (printed as 86.0% of 363; 93.1% by editors' calculation).")

c["version"] = bump(c["version"])
c["changelog"].append({"version": c["version"], "date": DATE, "change":
    "Fix pass after checker 1661 (writer 1651): the trimmed anchors carried through; four anchors added at the source (Deen et al.'s "
    "Discussion on cocaine and MDMA; Rock et al.'s abstract on cathinones, introduction on China as a source, and Discussion on "
    "stimulant users returning to cocaine); the paper's 86.0% for 338 of 363 detections named as a mismatch (93.1%); 'most NPS "
    "detected after the Act' replaced by the counts; detections kept apart from deaths ('deaths in which these drugs were found'). "
    "Certainty and status unchanged."})
json.dump(cl, open(pf, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ------------------------------------------------------------------ the alcohol answer, in place
af = ROOT / "data/claims/alcohol.json"
al = json.load(open(af, encoding="utf-8"))
a = [x for x in al if x["id"] == "cl_alc_heart_heavy_days"][0]
assert len(a["evidence"]) == 24

a["evidence"].append(A("bala_2014",
    "Discussion, 2nd paragraph; Results > Induction of bacterial DNA after an acute binge drink in healthy humans, 1st paragraph",
    "indicating transient gut-derived microbial translocation as a likely mechanism for the serum LPS increase",
    "Endotoxin (LPS) is a component of Gram-negative bacteria, and raised serum LPS is thought to result from microbial translocation "
    "from the gut; the rise in 16S rDNA after the binge indicates transient gut-derived microbial translocation as a likely mechanism "
    "for the serum LPS increase."))

rep(a, "statement", "and two proteins the body makes in response to endotoxin, which bind it (LBP and soluble CD14), rose quickly and "
    "stayed up (21 people)",
    "and two acute-phase proteins (LBP and soluble CD14) rose quickly and stayed up (21 people)")
rep(a, "statement", "The authors suggest that repeated binges might keep bacterial products raised and so start inflammation and "
    "alcohol-related liver disease, and speculate from mouse studies that the endotoxin rise could feed the desire to drink, neither "
    "tested here; they read the results as suggesting",
    "The authors suggest the bacterial products might contribute to immune responses and potentially to the behavioural effects of "
    "binge drinking, and read the results as suggesting")
rep(a, "statement", "Serum endotoxin, a toxin from the walls of some gut bacteria,",
    "Serum endotoxin, a toxin from some bacteria, thought to come from the gut,")

old_plain = a["plain"]
head = old_plain.split("For the heart: ", 1)
assert len(head) == 2
heart = head[1]
a["plain"] = (
    "Is a weekend binge harmless if you stay dry all week? Maybe not, for the heart, though the studies show a link, not a cause. "
    + heart +
    " A small lab study adds short-term blood markers, with no heart outcome: in healthy US adults, after one heavy session, bacterial "
    "toxins rose in the blood within 30 minutes, likely leaking from the gut, and bacterial DNA was still raised the next day; women "
    "had higher levels than men. These were short-term signs in a small group, not illness, and the toxin was back below its starting "
    "level by the next day."
)
a["version"] = bump(a["version"])
a["verification"]["status"] = "metadata-verified"
a["changelog"].append({"version": a["version"], "date": DATE, "change":
    "Fix pass after checker 1661 (writer 1651): the plain paragraph now leads with the heart reviews ('Maybe not'), with Bala et al. "
    "(2014) after them as short-term blood markers with no heart outcome; the statement drops what the trimmed anchors no longer carry "
    "(the binding role of LBP and sCD14; the repeated-binge liver and mouse speculation) and keeps the authors' own conclusion; one "
    "anchor added at the source for the gut as the likely origin of the toxin. Certainty and status unchanged. Verification status "
    "back to metadata-verified until the new anchor is checked."})
json.dump(al, open(af, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ------------------------------------------------------------------ lines and cards
sf = ROOT / "data/verification/v65/h36/w1651_simple.json"
s = json.load(open(sf, encoding="utf-8"))
n = s["claims"]["cl_gen_psa_legal_highs_deaths"]
n["short"] = ("No. In UK death records, deaths in which 'legal highs' were found more than doubled in the three years after the 2016 "
              "ban: 202, against 91 before.")
n["but"] = ("The records count deaths in which these drugs were found, not always the cause, and better testing may explain part of "
            "the rise.")
n["how"][1] = n["how"][1].replace("Deaths with cocaine found rose too", "Deaths in which cocaine was found rose too")
n["how"][2] = n["how"][2].replace("found synthetic cannabinoids in deaths peaked", "found that detections of synthetic cannabinoids in deaths peaked")

h = s["claims"]["cl_alc_heart_heavy_days"]
h["how"] = [
    "The 1.45 comes from a 2010 review of 14 studies, mostly of men, that defined heavy occasions in different ways.",
    "A 2014 review by the same two researchers, of people with a low daily average, linked heavy occasions to about 1.75 times the "
    "heart disease risk; drinkers without them had lower risk than lifelong non-drinkers, those with them no lower risk.",
    "In a small US lab study with no heart outcome, healthy adults had more bacterial toxin in their blood from 30 minutes to 3 hours "
    "after one heavy session; women had higher levels than men.",
    "In test tubes, blood exposed to similar toxin levels made more inflammation signals; this was not measured in the drinkers themselves.",
]
h["how_src"] = [["roerecke_2010"], ["roerecke_2014"], ["bala_2014"], ["bala_2014"]]

tf = s["tf"]
tf["general"][0]["statement"] = "After the UK banned all 'legal highs' in 2016, UK deaths in which they were found fell."
tf["synthetic-cannabinoids"][1]["statement"] = ("Synthetic cannabinoids were almost never found in UK drug deaths in 2022, after China, a "
                                               "main source, banned whole families of them.")
tf["synthetic-cathinones"][0]["statement"] = "After 2015, new stimulants such as cathinones were detected less often in UK drug deaths."
tf["synthetic-cathinones"][1]["statement"] = ("When new stimulants such as cathinones turned up less in UK drug deaths, fewer deaths "
                                             "involved stimulants of any kind.")
tf["synthetic-cathinones"][1]["why"] = ("Deaths in which cocaine was found rose after the 2016 ban. The authors think the ban may have "
                                       "pushed some people back to older drugs.")
tf["cocaine"][0]["statement"] = "In UK death records, deaths in which cocaine was found rose after the 2016 ban on 'legal highs'."
assert len(tf["cocaine"]) == 1
tf["cocaine"].append({"claim": "cl_gen_psa_legal_highs_deaths",
    "statement": "By 2022, cocaine was 86 in 100 of the stimulants found in UK drug deaths, up from 59 in 100 in 2014.",
    "answer": True,
    "why": "That is what 15 years of UK death records show. They count drugs found, not always the cause of death."})
json.dump(s, open(sf, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("fixed")
