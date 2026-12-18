#!/usr/bin/env python3
"""Writer 1602, batch h35, fix pass after checker 1612: carries the corrections through statements, plain paragraphs,
magnitudes, lines and cards; adds new anchors for what the trimmed anchors no longer carry."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TXT = pathlib.Path("/home/claude/v65-scratch/h35/text")
D, W = "2026-12-18", "AI reader 1602 (v65 writer)"
SRC = {"bot_2026": "PMC HTML full text, PMC13327237 (all sections and Tables 1 and 2; figures and supporting information not in the text)",
       "friedman_2026": "PMC HTML full text, PMC13486926 (journal version; all sections; Figures 1 to 3 are not in the text)"}
CF = ROOT / "data/claims/_incoming/v65_w1602.json"
SF = ROOT / "data/verification/v65/h35/w1602_simple.json"


def A(ref, locator, locate, extracted, role="supports"):
    assert locate in (TXT / ref / "pmc.txt").read_text(encoding="utf-8"), locate
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": W + ", from the PMC HTML full text",
            "located_on": D, "source_read": SRC[ref]}


def rep(obj, key, pairs):
    s = obj[key]
    for a, b in pairs:
        if s.count(a) != 1: sys.exit(f"{obj.get('id', '')} {key}: not found once: {a[:70]}")
        s = s.replace(a, b)
    obj[key] = s


cl = {c["id"]: c for c in json.load(open(CF, encoding="utf-8"))}

# ---- catatonia and brain injury
c = cl["cl_benzo_catatonia_awakening"]
rep(c, "statement", [
    ("and the related sleeping pill zolpidem, do not only sedate: in two kinds of hospital patients some people came out of catatonia or became more alert on them,",
     "and the related medicine zolpidem (not formally a benzodiazepine, but acting on the same GABA-A receptor), do not only sedate: in two kinds of hospital patients some people came out of catatonia or became more alert after them,"),
    ("that, untreated, can lead to fatal complications", "that, if not adequately treated, can lead to fatal complications"),
    ("found that on average 77% of people responded and 53% were free of catatonia (55% in the abstract), averaged across studies without weighting by size; most treatment lasted no more than a week. ",
     "found that the studies' own rates averaged 77% for response and 53% for remission (free of catatonia): an average of study rates that does not take study size into account, not a share of all the people treated; most studies did not go beyond a week of treatment. "),
    ("(95% CI −14.11 to −8.89; Cohen's d about 3, a very large change within the treated groups; −11.88 and d = −3.15 in the abstract), and no clear link was found between how much was given and how much people improved. ",
     "(95% CI −14.11 to −8.89; Cohen's d about 3, which the authors call a very large effect within the treated groups and say should be read with caution; they also give d = −3.15). "),
    ("only English and Dutch studies were read;", "only English and Dutch studies were included, which the authors say may add publication bias;"),
    ("Between 23% and 45% of people did not respond, or not enough, and non-responders often received ECT. ",
     "The authors state that 23% to 45% of people in the included studies did not respond, or not enough; non-responders often received ECT. "),
])
rep(c, "plain", [("found that on average about 3 in 4 people improved on medicines of this family,",
                  "found that in the average study about 3 in 4 people improved on medicines of this family,")])
rep(c, "magnitude", [("unweighted average response 77%, remission 53% (55% in the abstract);", "unweighted average of the studies' rates: response 77%, remission 53%;"),
                     ("Cohen's d about 3 (abstract −11.88, d −3.15);", "Cohen's d about 3 (also given as −3.15);")])
c["evidence"] += [
    A("bot_2026", "Methods > Search Strategy, 3rd paragraph",
      "Although zolpidem and zopiclone do not formally belong to the benzodiazepine group",
      "Zolpidem and zopiclone are not formally benzodiazepines but were included because their action is relatively similar: they bind the GABA-A receptor, at different subunits, with comparable central nervous system depressant (calming) effects."),
    A("bot_2026", "Discussion > Strengths and Limitations, 1st paragraph",
      "we only included studies published in the English or Dutch language",
      "Only studies published in English or Dutch were included; the authors say leaving out other languages may cause publication bias, as positive findings may be published in English more often.",
      "qualifies"),
    A("bot_2026", "Results > Duration of Treatment, 1st paragraph",
      "Non responders often received ECT treatment that was described as successful in most studies",
      "Non-responders often received ECT, described as successful in most studies; its results are outside the review's scope.",
      "qualifies"),
]
c["changelog"].append({"version": "0.1.1", "date": D, "change": "Fix pass after checker 1612 (AI reader 1602): the abstract's 55% and −11.88 dropped; the 77% and 53% stated as an unweighted average of study rates; 'if not adequately treated'; the dose sentence dropped; three new anchors (zolpidem not formally a benzodiazepine; English and Dutch only; non-responders often given ECT)."})
c["version"] = "0.1.1"

# ---- US overdose deaths
c = cl["cl_fent_deaths_fall_2024"]
rep(c, "statement", [
    ("the overdose death rate fell to 23.7 per 100,000 in 2024, 24.4% lower than in 2023, after many years of increases. ",
     "the overdose death rate, averaged across racial groups, fell to 23.7 per 100,000 in 2024, 24.4% lower than in 2023, after many years of increases, as the authors put it. "),
    ("The fall was driven mainly by fewer deaths involving illicitly made fentanyl:", "Most of the fall was in deaths involving illicitly made fentanyl:"),
    ("Deaths involving prescription opioids and heroin without fentanyl had been falling since 2017 and 2016, and those involving fentanyl without stimulants since 2022. ",
     "Deaths involving prescription opioids and heroin without fentanyl (the crisis's first and second 'waves') had been falling since 2017 and 2016, and those involving fentanyl without stimulants since 2022; the authors conclude that all four waves appear to be in decline. "),
    ("(by 29.3%, to 36.0 per 100,000)", "(by 29.3%, to 35.99 per 100,000)"),
    ("(a smaller at-risk population, a drop in fentanyl supply or purity,", "(a drop in fentanyl supply or purity,"),
])
rep(c, "plain", [("the overdose death rate fell 24.4% from 2023 to 2024, mostly because fewer deaths involved illegally made fentanyl.",
                  "the overdose death rate fell 24.4% from 2023 to 2024, with most of the fall in deaths involving illegally made fentanyl.")])
rep(c, "magnitude", [("National rate 23.7 per 100,000", "National rate (averaged across racial groups) 23.7 per 100,000")])
c["evidence"] += [
    A("friedman_2026", "Abstract, Findings",
      "After many years of increases, the US overdose death rate dropped 24.4%",
      "After many years of increases, the US overdose death rate dropped 24.4% between 2023 and 2024."),
    A("friedman_2026", "Abstract, Conclusions",
      "All four previously defined waves of the US overdose crisis appear to be in decline",
      "The authors conclude that all four previously defined waves of the US overdose crisis appear to be in decline, as deaths involving illicit fentanyl, with and without stimulants, dropped sharply between 2023 and 2024."),
]
c["changelog"].append({"version": "0.1.1", "date": D, "change": "Fix pass after checker 1612 (AI reader 1602): 'averaged across racial groups' for the national rate; no 'because' for the breakdown of deaths; 'smaller at-risk population' dropped; 35.99 as in Results; two new anchors (the abstract's 'after many years of increases' and its four-waves conclusion)."})
c["version"] = "0.1.1"

# ---- cannabis worker
c = cl["cl_can_worker_fatal_asthma"]
rep(c, "statement", [("She was taken to an emergency department in November with breathlessness, and in January 2022 she died after a severe asthma attack at work. ",
                      "She was taken to an emergency department in November with breathlessness. On 4 January 2022 she had an asthma attack at work, while filling prerolls, that the report calls fatal: she did not regain consciousness, and on 7 January brain death was diagnosed and care was withdrawn. ")])
rep(c, "plain", [("In January 2022 she died after a severe asthma attack at work. ",
                  "In January 2022 she had an asthma attack at work; she did not regain consciousness, and three days later brain death was diagnosed and care was withdrawn. ")])
rep(c, "magnitude", [("One death (January 2022) from an asthma attack at work,", "One fatal asthma attack at work (January 2022; brain death diagnosed and care withdrawn three days later),")])
c["changelog"].append({"version": "0.1.1", "date": D, "change": "Fix pass after checker 1612 (AI reader 1602): her death worded as the paper words it (a fatal asthma attack; brain death diagnosed and care withdrawn)."})
c["version"] = "0.1.1"

json.dump(list(cl.values()), open(CF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- lines and cards
S = json.load(open(SF, encoding="utf-8"))
b = S["claims"]["cl_benzo_catatonia_awakening"]
b["how"][0] = ("A 2026 review of 53 studies, mostly small with no comparison group and mostly using lorazepam, found that the studies' response rates "
               "averaged 77% and their rates of freedom from catatonia 53%; treatment mostly lasted a week or less.")
f = S["claims"]["cl_fent_deaths_fall_2024"]
f["how"][3] = ("The study did not test why: the authors list possible reasons from other research, such as less or weaker fentanyl for sale, "
               "more naloxone and the pandemic's effects fading.")
k = S["claims"]["cl_can_worker_fatal_asthma"]
k["short"] = ("Not always: a 27-year-old Massachusetts cannabis worker with no known asthma developed asthma that investigators linked to her work, "
              "and had a fatal asthma attack at work.")
tf = S["tf"]
tf["benzodiazepines"][0]["why"] = ("The 53 mostly small studies' response rates averaged about 3 in 4. Almost none had a comparison group, "
                                   "and the one controlled trial found no clear effect.")
tf["cannabis"][0]["statement"] = ("A legal cannabis worker in Massachusetts had a fatal asthma attack at work in 2022 that investigators judged "
                                  "consistent with a cannabis allergy.")
FC = "cl_fent_deaths_fall_2024"
tf["fentanyl-and-analogues"].append({"claim": FC,
    "statement": "The animal sedative xylazine turned up in a growing share of US fentanyl overdose deaths in 2024.",
    "answer": True,
    "why": "National death records found it in 12.6% of fentanyl-involved deaths in 2024, up from 8.3% in 2023. The 2024 figures are provisional."})
tf["heroin"].insert(0, {"claim": FC,
    "statement": "In 2024, US overdose deaths from heroin without fentanyl were in decline, while deaths from stimulants without fentanyl kept rising.",
    "answer": True,
    "why": "The authors conclude that all four waves of the crisis, heroin's included, appear to be declining. Deaths involving cocaine or methamphetamine without fentanyl rose from 18,142 to 18,907."})
tf["prescription-opioids"].insert(0, {"claim": FC,
    "statement": "By 2024, all four 'waves' of the US overdose crisis, starting with prescription painkillers, appeared to be in decline.",
    "answer": True,
    "why": "The authors conclude this from national death records, as deaths involving illicit fentanyl dropped sharply. The 2024 figures are provisional."})
json.dump(S, open(SF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fixed")
