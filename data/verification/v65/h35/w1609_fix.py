#!/usr/bin/env python3
"""Writer 1609, batch h35, fix pass after checker 1619 and the editor's points. Edits the staged files in place
(never the checked anchors' text). Run once: python3 -I <this file> (from the repo root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
CF = ROOT / "data/claims/_incoming/v65_w1609.json"
SF = ROOT / "data/verification/v65/h35/w1609_simple.json"
DAY = "2026-12-18"
claims = json.load(open(CF, encoding="utf-8"))
simple = json.load(open(SF, encoding="utf-8"))
C = {c["id"]: c for c in claims}


def rep(obj, key, old, new):
    assert obj[key].count(old) == 1, (key, old)
    obj[key] = obj[key].replace(old, new)


# ---------------- kratom: no 'US' (trimmed from anchor 9); red against green on stimulation not significant
k = C["cl_kra_strain_colours"]
rep(k, "statement", "most of them customers of one US online vendor, Super Speciosa,", "most of them customers of one online vendor, Super Speciosa,")
rep(k, "statement", "and for being able to stay up all night (41.14, against 26.45 for green as printed and 18.43 for red), and white and green were rated more energising than red (66.5 and 64.46, against 52.93).",
    "and for being able to stay up all night (41.14, against 26.45 for green as printed and 18.43 for red), and white and green were rated more energising and more helpful for concentration than red (66.5 and 64.46, against 52.93). For feeling stimulated and staying up all night only white stood apart: no significant difference between red and green is reported.")
rep(k, "plain", "mostly buyers from one US shop, people did describe the colours that way: white felt the most stimulating and red the least, and red was more often used to relax or sleep.",
    "mostly buyers from one online shop, people did describe the colours that way: white was rated the most stimulating, red was rated less energising than green or white, and red was more often used to relax or sleep.")
k["magnitude"] = k["magnitude"].replace("stay up all night 41.14, 26.45 (as printed), 18.43;", "stay up all night 41.14, 26.45 (as printed), 18.43 (red against green not reported as significant for stimulated or staying up);")
k["changelog"].append({"version": "0.1.1", "date": DAY, "change": "Fix pass after checker 1619 (AI reader 1609): the vendor is no longer called US (not in the corrected anchor); red against green is not stated as a difference where the paper reports none (stimulation, staying up); one myth-or-fact card replaced."})
k["version"] = "0.1.1"
sk = simple["claims"]["cl_kra_strain_colours"]
sk["how"][0] = "People rated white as the most stimulating, and red as less energising than green or white, the way sellers advertise them; red was more often used to relax or sleep."
sk["how"][3] = "Most people were buyers from one online shop, remembering effects without a blind test, so expectations could not be told apart from the plant."

# ---------------- GHB: no duration, schedule, step or interval anywhere; no Inspection approval; 'inpatient', not 'hospital' for the Dutch group
g = C["cl_ghb_taper_with_ghb"]
rep(g, "statement", "In adults with GHB dependence admitted to hospital for detoxification,", "In adults with GHB dependence admitted for inpatient detoxification,")
rep(g, "statement", "(GHB made as a medicine, its doses lowered step by step under medical care)", "(GHB made as a medicine, tapered under medical care)")
rep(g, "statement", "since Belgian doctors cannot prescribe pharmaceutical GHB for withdrawal while in the Netherlands it is the standard, approved off-label by the Dutch Health Care Inspection), withdrawal was much milder and serious complications rarer with pharmaceutical GHB.",
    "since Belgian doctors cannot prescribe pharmaceutical GHB for withdrawal while in the Netherlands it is the preferred option, based on the literature and national guidelines), withdrawal was much milder and adverse events rarer with pharmaceutical GHB.")
rep(g, "statement", "Over the first 7 days, self-rated withdrawal", "During detoxification, self-rated withdrawal")
rep(g, "statement", "benzodiazepines were given when blood pressure or heart rate rose, while GHB was given on a fixed schedule from the start, and benzodiazepine tapering lasted 7 days on average against 11 for GHB, either of which may explain part of the gap;",
    "benzodiazepines were started only when blood pressure or heart rate rose, while GHB was started straight away, and GHB tapering was more gradual, either of which may explain part of the gap;")
rep(g, "statement", "relapse after leaving hospital was not studied.", "relapse after detoxification was not studied.")
rep(g, "statement", "the method is demanding for patients and staff, with doses day and night, and pharmaceutical GHB costs more. This was treatment in hospital under medical care;",
    "the authors call the method demanding for patients and staff, and pharmaceutical GHB costs more. This was inpatient treatment under medical care;")
g["plain"] = ("Giving GHB to someone trying to come off GHB sounds backwards. But in inpatient detox, the Dutch way of doing it, tapering with medical GHB under medical care, went with a much milder withdrawal than the Belgian way, using benzodiazepines (sedative medicines such as diazepam). In a study comparing 42 people treated each way, matched on age and on how long and how much they had used GHB, withdrawal scores were less than half as high with medical GHB, both as people rated them and as staff saw them. Problems during detox were far rarer: 1 of 42 developed delirium (severe confusion), against 9 of 42 on benzodiazepines, two of whom went to intensive care. Craving was no stronger with GHB. This was not a trial: the two groups were treated in different countries, places and years, and the two methods were run differently, so part of the gap may come from those differences rather than the medicine. It was inpatient treatment under medical care; GHB withdrawal can turn severe fast.")
g["exposure"] = "Tapering with pharmaceutical GHB in inpatient care (Netherlands)"
g["comparator"] = "Tapering with benzodiazepines, mainly diazepam, in a hospital psychiatric ward (Belgium)"
g["outcome"] = "Self-rated and staff-rated withdrawal and craving during detoxification; adverse events, including delirium, during detoxification"
g["grade"]["domains"]["risk_of_bias"]["note"] = "Not randomised; each treatment in a different country, institution and period, with a historical matched sample; the two methods were started and run differently; delirium judged from clinical notes; outcome raters knew the treatment."
g["changelog"].append({"version": "0.1.1", "date": DAY, "change": "Fix pass after checker 1619 (AI reader 1609): no taper length, schedule or step in any field; the Dutch Health Care Inspection approval removed (not in the corrected anchor; preferred option by literature and national guidelines instead); 'serious complications' made 'adverse events'; the Dutch group's care called inpatient, not hospital."})
g["version"] = "0.1.1"
sg = simple["claims"]["cl_ghb_taper_with_ghb"]
sg["short"] = "Yes, in Dutch inpatient care: in one study, 1 of 42 people taken off GHB with medical GHB developed delirium, against 9 of 42 given benzodiazepines in Belgium."
sg["but"] = "Not a trial: the two groups were treated in different countries, years and places, and the methods were run differently, so those differences, not only the medicine, may explain the gap."
sg["how"][1] = "Craving was no stronger in the GHB group, though relapse after detox was not studied."
sg["rate"] = "Very low: one comparison of 84 people, not randomised, with each treatment given in a different country, period and place."

# ---------------- supervised sites: the dip and the rise are the models' estimates; no 'no competing interests'
s = C["cl_opi_sis_house_prices"]
rep(s, "statement", "the prices of 505 homes sold within 200 m of the sites from 2014 to 2021 dipped right after the first two opened and then rose faster each month than before (",
    "the authors' models of 505 home sales within 200 m of the sites from 2014 to 2021 estimate that prices dipped right after the first two opened and then rose faster each month than before (")
rep(s, "statement", "the senior author holds a Canada Research Chair in the Economics of Harm Reduction; no competing interests declared).",
    "the senior author holds a Canada Research Chair in the Economics of Harm Reduction).")
rep(s, "statement", "After the first two sites opened, prices of homes sold within 200 m dropped by 10.5%", "By the primary model's estimate, after the first two sites opened prices of homes sold within 200 m dropped by 10.5%")
rep(s, "statement", "The authors write that the faster rise was enough to close the price gap within nine months.",
    "The authors write that these homes potentially incurred a price shock, and that the faster rise was enough to close the price gap within nine months.")
s["plain"] = ("A common fear is that a supervised consumption site, a place where people use drugs they bring under the watch of trained staff, will sink house prices nearby. In Montreal, where three sites opened in 2017, researchers modelled 505 home sales within 200 metres from 2014 to 2021. Their models estimate a dip followed by a catch-up: prices of homes sold fell about 10% right after the first two sites opened, though the estimate is wide (from about 1% to 19%). Then prices rose faster each month than before, and by the authors' reading closed the gap within about nine months. The third site brought no clear dip. Farther out the dip faded: at 1,000 metres there was no clear drop at all, and at 500 metres one of two models still showed a smaller one. This is one city, with no comparison neighbourhoods, and only about half the sales could be matched to neighbourhood data, so it cannot say why prices rose, or whether the same would happen elsewhere.")
s["changelog"].append({"version": "0.1.1", "date": DAY, "change": "Fix pass after checker 1619 (AI reader 1609): the dip and the faster rise are stated as the models' estimates, with the authors' 'potentially'; 'no competing interests declared' removed (not in the corrected anchor); one myth-or-fact card replaced."})
s["version"] = "0.1.1"

# ---------------- cards
tf = simple["tf"]
tf["kratom"][0]["statement"] = "Lab tests of one shop's red, green and white kratom found clear differences between the colours in their main compounds."
tf["kratom"].append({"claim": "cl_kra_strain_colours",
                     "statement": "In a survey of 644 people who use kratom, most of the 39 effects asked about showed no clear difference between red, green and white.",
                     "answer": True,
                     "why": "Only 6 of the 39 effects differed between the colours. The answers came mostly from one shop's customers, remembered without a blind test."})
tf["ghb-gbl"][0]["statement"] = "In a study of inpatient detox, people taken off GHB with medical GHB had milder withdrawal than people given benzodiazepines."
tf["ghb-gbl"][1]["statement"] = "In a study of inpatient detox, people taken off GHB with medical GHB reported stronger craving than people given benzodiazepines."
tf["ghb-gbl"][1]["why"] = "Craving did not differ between the two groups. Relapse after detox was not studied."
tf["benzodiazepines"][0]["statement"] = "In a study of inpatient GHB detox, delirium was rarer with benzodiazepines than with medical GHB."
tf["heroin"][0] = {"claim": "cl_opi_sis_house_prices",
                   "statement": "A Montreal study's models estimated that prices of homes sold near new supervised sites for using drugs such as heroin dipped, then rose faster.",
                   "answer": True,
                   "why": "Within 200 metres the estimated dip after two sites opened was about 10%, a wide estimate. By the authors' reading prices caught up within about nine months."}
tf["heroin"][1]["why"] = "By the models' estimates, the dip after two sites opened was followed by faster price rises each month. The third site brought no clear dip."
tf["general"][0]["why"] = "At 1,000 metres no clear immediate drop showed in either model. By the models' estimates, prices rose a little faster afterwards."
tf["general"].append({"claim": "cl_opi_sis_house_prices",
                      "statement": "In a Montreal study, the third supervised consumption site, opened in November 2017, was followed by no clear dip in nearby home prices.",
                      "answer": True,
                      "why": "The models' estimate was +2.4%, with a range from −10.4% to +17.0%. Prices then rose faster each month, by the same estimates."})

CF.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
SF.write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("fixed")
# (applied once afterwards by hand-run snippet: GHB indirectness note 'hospital' -> 'inpatient'; kratom population 'one US online vendor' -> 'one online vendor')
