#!/usr/bin/env python3
"""Writer 1552, batch h34: fix pass after checker 1562 (edits the applied files in place)."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"; LB = "AI reader 1552 (v65 writer), from the PMC full text"
CF = R / "data/claims/_incoming/v65_w1552.json"; SF = R / "data/verification/v65/h34/w1552_simple.json"
cl = {c["id"]: c for c in json.load(open(CF, encoding="utf-8"))}
S = json.load(open(SF, encoding="utf-8"))

def rep(obj, key, a, b):
    assert obj[key].count(a) == 1, (key, a); obj[key] = obj[key].replace(a, b)

def new(c, ref, loc, locate, ext, role, src):
    c["evidence"].append({"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
        "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": LB, "located_on": D, "source_read": src})

def bump(c, text):
    c["version"] = "0.2.1"; c["changelog"].append({"version": "0.2.1", "date": D, "change": text})

# ---- cocaine in river shrimp ----
c = cl["cl_coc_river_shrimp"]; src = c["evidence"][0]["source_read"]
new(c, "miller_2019b", "Materials and methods > Sample collection, 1st paragraph",
    "G. pulex was present at all sites except the River Box in the Stour catchment",
    "Samples were collected in July 2018. The freshwater shrimp Gammarus pulex was present at all sites except the River Box (Stour catchment) and one site on the River Waveney, where mayfly larvae (Ephemera vulgata) and the water louse Asellus aquaticus were sampled instead; at the site on the river Gipping G. pulex numbers were low and caddis fly larvae were also sampled.",
    "supports", src)
rep(c, "statement", "In July 2018, at 15 sites in 5 river catchments, mostly the freshwater shrimp Gammarus pulex was collected (mayfly larvae and water lice at two sites, caddis fly larvae also at one), 66 pooled samples in all, with river water.",
    "In July 2018, at 15 sites in 5 river catchments, mostly the freshwater shrimp Gammarus pulex was collected (mayfly larvae and water lice at two sites, caddis fly larvae also at one), 66 animal samples in all, with river water.")
rep(c, "statement", "Average cocaine levels did not differ significantly between the five catchments, which the authors call widespread contamination; ketamine was also often found in the water, and diazepam and temazepam in the animals.",
    "Average cocaine levels did not differ significantly between the five catchments, which the authors call widespread contamination; ketamine was also often found in the water, and the authors know of no earlier report of ketamine in water animals; diazepam and temazepam were also found in the animals.")
rep(c, "statement", "a model setting each level against the human treatment level, which assumes drug targets are the same across species, gave cocaine a low potential for an effect (several medicines, such as haloperidol and other antipsychotics, scored higher)",
    "a model based on the blood levels of human treatment, whose authors note that a treatment effect is not necessarily a harmful one and that drug targets are not always the same across species, gave cocaine a low potential for an effect, while several medicines scored higher, mainly haloperidol and other antipsychotics, and alprazolam, lorazepam, citalopram and buspirone also showed higher values")
rep(c, "statement", "Limits: one county, sampled once, in July after a record 55 days without rain; the animals were pooled; spot water samples swing over time.",
    "Limits: one county, sampled once, in July after the driest period on record, with no rain in the previous 55 days, which the authors say suggested that run-off into the rivers was likely minimal.")
rep(c, "plain", "This was one county, sampled once, after a long dry spell.", "This was one county, sampled once, after a record dry spell, when little was likely washing into the rivers from the land.")
bump(c, "Fix pass after checker 1562 (AI reader 1552): July 2018 and the animals sampled re-anchored at Sample collection, 1st paragraph (new anchor, ai-located); 'pooled' and the spot-sampling limit dropped; the effect model described as the corrected anchor; the dry spell stated as the corrected anchor; ketamine's first report in water animals and the medicines scored higher added from checked anchors; two cards replaced. The new anchor awaits a check.")
L = S["claims"]["cl_coc_river_shrimp"]
L["how"][1] = "Lidocaine, a numbing medicine also used to cut cocaine, was in 95 in 100 samples, alprazolam in 88 and ketamine in 76; the authors know of no earlier report of ketamine in water animals."
L["how"][3] = "A model gave cocaine a low chance of affecting the creatures, lower than medicines such as alprazolam; the authors say nothing about harm can be concluded without more work."
L["but"] = "This was one county, sampled once after a record dry spell. The amounts were tiny, and harm to the creatures was not measured, only estimated by a model."
S["tf"]["ketamine"].append({"claim": "cl_coc_river_shrimp", "statement": "A Suffolk river study was, as far as its authors knew, the first to report ketamine inside water animals.", "answer": True,
    "why": "The authors knew of no earlier report. Ketamine was in 76 in 100 samples of tiny river creatures there."})
S["tf"]["benzodiazepines"].append({"claim": "cl_coc_river_shrimp", "statement": "In a Suffolk river study, a model rated cocaine more likely than alprazolam to affect tiny river creatures.", "answer": False,
    "why": "Cocaine was the most widespread, but its modelled chance of an effect was low, lower than alprazolam's. Harm was only estimated, not measured."})

# ---- heroin and epigenetic ageing ----
c = cl["cl_her_epigenetic_ageing"]; src = c["evidence"][0]["source_read"]
new(c, "jones_2023c", "Results > Participants, 1st paragraph",
    "There were no statistically significant differences were observed between the two groups",
    "The Results state that no statistically significant differences were observed between the two groups in their demographics (shown in Table 1, not in the PMC text); both groups had equivalent numbers of smokers and ranked in the lowest social position on the Hollingshead scale; the control group had fewer women, not significantly.",
    "qualifies", src)
rep(c, "statement", "(Jones et al., 2023, Addiction Neuroscience; funded by the US National Institute on Drug Abuse; two authors declare funding from or consulting for drug companies)",
    "(Jones et al., 2023, Addiction Neuroscience; funded by the US National Institute on Drug Abuse, which had no role in the analysis or publication)")
rep(c, "statement", "The authors conclude, with reservation, that opioids may not add measurable epigenetic ageing beyond what smoking does in this group.",
    "The authors write, with reservation, that opioids may not be particularly genotoxic, or may not add measurable risk to epigenetic ageing beyond what smoking confers.")
rep(c, "statement", "which the authors say may have contributed to the null finding", "which the authors say may have contributed to their null findings")
rep(c, "statement", "Studies the paper cites, not read here, found shorter telomeres in people using various drugs and faster epigenetic ageing with alcohol use disorder, and link non-medical opioid use with a higher risk of early death from natural causes.",
    "Studies the paper cites, not read here, found shorter telomeres in people using drugs of various types and a 2-year epigenetic age acceleration with alcohol use disorder; this study did not test those.")
c["plain"] = ("Does years of heroin use make your body age faster? One small New York study looked for signs in DNA. It measured a 'DNA ageing clock' in 64 adults of African ancestry and low social and economic standing who had used heroin for 18 years on average, and in 32 people of the same background who did not use heroin. The clock did not run fast in the heroin group: it read them about half a year older than their real age, against about five years older for the comparison group. Among people who used heroin, using longer or using more was not clearly linked with a faster clock. The authors say, with reservation, that opioids may not add to this kind of ageing. But this does not settle it. The heroin group was about 12 years older, and in this study the clock ran slower in older people, which the authors say may have affected the result. The clock also matched real age poorly here, the study was small, and people with HIV, long-term pain or some long-term illnesses were left out. The authors mention earlier studies that found shorter telomeres, another sign of ageing, in people using various drugs; this study did not test that.")
bump(c, "Fix pass after checker 1562 (AI reader 1552): the conflicting Results sentence on group differences re-anchored at Results > Participants, 1st paragraph (new anchor, ai-located); the competing-interest and early-death sentences dropped; the authors' own hedge used; the cited studies stated as the corrected anchor; plain, short line and cards matched. The new anchor awaits a check.")
L = S["claims"]["cl_her_epigenetic_ageing"]
L["short"] = "Not on one DNA clock: in 64 New York adults of African ancestry who used heroin for about 18 years, it ran no faster than in 32 who did not."
for t in S["tf"]["heroin"]:
    if t["answer"] is True:
        t["statement"] = "In a small New York study, a DNA ageing clock ran no faster in 64 people of African ancestry who had long used heroin."
    else:
        t["why"] = "It was one small study with one clock, and the heroin group was about 12 years older, which the authors say may have affected the result."

# ---- teen overdose deaths ----
c = cl["cl_fent_teen_overdose_deaths"]; src = c["evidence"][0]["source_read"]
new(c, "tanz_2022", "Main text, footnote ††† (definition of potential bystander)",
    "a potential bystander is defined as a person aged ≥11 years who was physically nearby",
    "In SUDORS a potential bystander is a person aged 11 or older who was physically nearby during or shortly before the overdose and potentially had an opportunity to respond, including anyone in the same room or the same building; people in a different apartment of the same building are not counted.",
    "qualifies", src)
rep(c, "statement", "deaths rose while, by surveys the report cites, fewer school students were using drugs.",
    "deaths rose although, by surveys the report cites, fewer school students were using drugs in 2019–2020.")
rep(c, "statement", "(in the same room or building, with a possible chance to respond, not necessarily a witness), though in 67.8% of these no response was documented, mostly because they were elsewhere in the building or did not know drug use was happening",
    "(someone aged 11 or older in the same room or building who potentially had a chance to respond, not necessarily a witness), though in 67.8% of these no response was recorded, mostly because they were not with the young person or did not know they were using drugs")
rep(c, "plain", "but usually did not respond, mostly because", "but usually no response was recorded, mostly because")
bump(c, "Fix pass after checker 1562 (AI reader 1552): the definition of a potential bystander re-anchored at footnote ††† (new anchor, ai-located); the survey decline dated 2019–2020; 'no response was recorded'. The new anchor awaits a check.")
L = S["claims"]["cl_fent_teen_overdose_deaths"]
L["short"] = "Not in recent US records. Overdose deaths of 10- to 19-year-olds about doubled from late 2019 to late 2021, while surveys found fewer school students using drugs in 2019–2020."
S["claims"]["cl_her_epigenetic_ageing"]["how"][3] = S["claims"]["cl_her_epigenetic_ageing"]["how"][3]

json.dump(list(cl.values()), open(CF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open(SF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in S["claims"].items():
    print(k, "short", len(v["short"].split()), "but", len(v["but"].split()), "rate", len(v["rate"].split()), [len(h.split()) for h in v["how"]])
for p, cs in S["tf"].items():
    print(p, [len(t["statement"].split()) for t in cs])
