# Writer 1702, h37: fix pass after checker 1712 (run once from the repository root with python3 -I).
import json
CF = "data/claims/_incoming/v65_w1702.json"
SF = "data/verification/v65/h37/w1702_simple.json"
cl = json.load(open(CF))
sm = json.load(open(SF))
by = {c["id"]: c for c in cl}

def A(ref, card, loc, locate, ext, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": "qualifies", "anchor_status": "ai-located",
            "located_by": "AI reader 1702 (v65 writer), from the PMC full text", "located_on": "2026-12-18",
            "source_read": src}

def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old)
    c[field] = c[field].replace(old, new)

# ---- cl_can_ibd_remission
c = by["cl_can_ibd_remission"]
JS = "PMC full text PMC13455333 (Journal of Cannabis Research), all sections and Tables 1 to 3"
c["evidence"] += [
 A("jugl_2026", "sc_jugl_2026", "Results > Qualitative evidence synthesis for randomized clinical trials, 1st paragraph",
   "Each of these outcomes were evaluated once: sleep, appetite, bloating, general satisfaction, mood",
   "Outcomes evaluated once each: sleep, appetite, bloating, general satisfaction and mood (Naftali 2021) and subject global impression of change (Irving 2018); cannabis exposure was linked with improvement in all of them compared with the control group.", JS),
 A("jugl_2026", "sc_jugl_2026", "Results > Characteristics of non-interventional studies, 1st paragraph, and Table 2",
   "while all others used diagnosis codes to identify cannabis dependence or nondependent cannabis abuse",
   "All four non-interventional studies used US electronic healthcare data and cross-sectional designs; one assessed cannabis by survey, all others used diagnosis codes for cannabis dependence or nondependent cannabis abuse; control groups were people not using cannabis. Table 2: three drew on the Nationwide Inpatient Sample (hospitalised adults), one on an IBD registry (Coates 2022).", JS),
 A("jugl_2026", "sc_jugl_2026", "Results > Risk of bias in non-interventional studies, 1st paragraph",
   "Reviewers assigned three studies a critical level of bias, and one study",
   "Three non-interventional studies were rated at critical risk of bias and one (Coates 2022) at serious risk; bias from confounding was rated serious or critical in all of them.", JS),
 A("jugl_2026", "sc_jugl_2026", "Results > Evidence ratings, 1st paragraph",
   "consequently, these studies were not included in quality of evidence ratings",
   "All non-interventional studies were judged at high or critical risk of bias and so were not included in the quality-of-evidence ratings.", JS),
 A("jugl_2026", "sc_jugl_2026", "Results > Qualitative evidence synthesis for non-interventional studies, 1st paragraph",
   "length of stay appeared in four assessments, partial or total colectomy in two",
   "People coded as exposed to cannabis were linked with more favourable outcomes for length of hospital stay (four assessments) and partial or total colectomy (two), and, in single assessments, arthralgia, colorectal cancer, current extraintestinal manifestations, gas, postoperative wound complications or infections and tenesmus.", JS),
 A("jugl_2026", "sc_jugl_2026", "Results > Qualitative evidence synthesis for non-interventional studies, 4th paragraph",
   "Active fistulizing disease and intra-abdominal abscess were associated with more favorable outcomes once",
   "Active fistulising disease and intra-abdominal abscess were linked with more favourable outcomes once (Mbachi 2019) and worse outcomes twice (Desai 2019); fluid and electrolyte disorders, and unspecified lower gastrointestinal bleeding, showed no significant difference once and worsening once (Desai 2019); anemia favoured cannabis-exposed patients once and showed no significant difference three times.", JS),
]
rep(c, "statement",
    "One trial of 56 people found less bloating and better appetite (both low-quality evidence), and single trials also found better sleep, mood and general satisfaction;",
    "One trial of 56 people found less bloating and better appetite (both low-quality evidence), and that trial also reported better sleep, mood and general satisfaction, each measured once;")
rep(c, "statement",
    "Four US hospital-records studies linked cannabis use (mostly diagnosis codes for cannabis dependence or abuse) with some better outcomes, such as shorter hospital stays and fewer bowel removals, and with more dehydration-type fluid loss (hypovolemia), but the reviewers judged them at serious or critical risk of bias and left them out of their ratings.",
    "Four US studies of health records (three of hospital admissions, where cannabis use meant diagnosis codes for cannabis dependence or abuse, and one patient-registry survey) linked cannabis with some better outcomes, such as shorter hospital stays (four assessments) and fewer colon removals (two), and with some worse ones: low blood fluid volume (hypovolemia, two assessments in one study) and, in two of three assessments, more fistulising disease or abscess. The reviewers judged three of these studies at critical and one at serious risk of bias, and left them out of their ratings.")
rep(c, "plain",
    "One trial found less bloating and better appetite, and some trials found better symptom and quality-of-life scores while others did not; but the high can give away who got cannabis, and all four trials were at high risk of bias. Hospital-record studies looked kinder to cannabis, but the reviewers judged them too flawed to rate. In a separate study at one US medical centre, 69 in 100 people with Crohn's or colitis who said they used cannabis had inflammation at endoscopy, against 50 in 100 matched people who did not.",
    "One trial found less bloating and better appetite, and some trials found better symptom and quality-of-life scores while others did not; but the high can give away who got cannabis, and all four trials had flaws, such as reports that did not match what they planned to measure. US health-record studies linked cannabis with some better outcomes, such as shorter hospital stays, and some worse ones, such as low blood fluid volume, but the reviewers judged them too flawed to rate. In a separate study at one US medical centre, among people with Crohn's or colitis having a gut scope for new symptoms, 69 in 100 who said they used cannabis had inflammation, against 50 in 100 matched people who did not.")
rep(c, "plain", "cannabis brought no more remission than a dummy treatment, and in two, the inflammation doctors saw inside the gut did not differ either.",
    "remission was not clearly more common on cannabis than on a dummy treatment, and in two, the inflammation doctors saw inside the gut did not clearly differ either.")
rep(c, "magnitude", "no meta-analytic pooling (too few studies).",
    "no meta-analytic pooling (too few studies); health-record studies (left out of the ratings): shorter stays in 4 assessments, fewer colectomies in 2, hypovolemia worse in 2, fistulising disease or abscess worse in 2 of 3.")
c["version"] = "0.2.1"
c["changelog"].append({"version": "0.2.1", "date": "2026-12-18",
  "change": "Fix pass after checker 1712: the single-trial sleep, mood and satisfaction findings and the health-record studies (sources, risk of bias, better and worse outcomes, including hypovolemia and fistulising disease) re-anchored at their own paragraphs; plain names the group scoped and the worse record outcomes; 'not clearly' for non-significant differences."})

# ---- cl_dxm_depression_bupropion
d = by["cl_dxm_depression_bupropion"]
d["evidence"].append(A("ashwin_2025", "sc_ashwin_2025", "Supplementary Table 3 (whole table: rows for both trials and all four groups)",
   "Placebo | 45.1% | 0.6% | Headache, dry mouth, diarrhoea, insomnia",
   "Supplementary Table 3, any adverse event and adverse events leading to discontinuation: Tabuteau, combination 72.9% and 12.5%, bupropion 64.6% and 12.5%; Iosifescu, combination 61.7% and 6.2%, placebo 45.1% and 0.6%. Most common side effects (over 3%) on the combination: dizziness, nausea, dry mouth, anxiety and decreased appetite (Tabuteau); dizziness, nausea, headache, diarrhoea, dry mouth, somnolence, anxiety, decreased appetite, constipation and insomnia (Iosifescu).",
   "PMC full text of Ashwin et al. (2025), Indian Journal of Pharmacology, all sections and Supplementary Tables 1 to 3"))
src0 = d["evidence"][0].get("source_read")
if src0: d["evidence"][-1]["source_read"] = src0
d["version"] = "0.2.1"
d["changelog"].append({"version": "0.2.1", "date": "2026-12-18",
  "change": "Fix pass after checker 1712: stopping because of side effects in the bupropion and placebo groups (12.5%, 0.6%) and anxiety, sleepiness and trouble sleeping re-anchored at Supplementary Table 3; no wording changed."})

# ---- lines and cards
L = sm["claims"]["cl_can_ibd_remission"]
L["short"] = "Not as the story goes: in three small trials of 150 adults with Crohn's or colitis, remission was not clearly more common on cannabis than on a dummy treatment."
L["how"][0] = "In two trials that looked inside the gut, the inflammation doctors saw did not clearly differ between cannabis and the dummy treatment."
t = sm["tf"]["cannabis"]
t[0]["statement"] = "In small trials of adults with Crohn's disease or colitis, remission was not clearly more common on cannabis than on a dummy treatment."
t[0]["why"] = "Three trials with 150 adults in all found no meaningful difference. They were small, and their reports did not match what they planned to measure."
t[1]["why"] = t[1]["why"].replace("did not differ from a dummy treatment", "did not clearly differ from a dummy treatment")
assert "clearly" in t[1]["why"]
D = sm["claims"]["cl_dxm_depression_bupropion"]
D["how"][2] = "In the dummy-pill trial, 62 in 100 had side effects on the combination against 45 in 100 on the dummy pill; 6 in 100 against under 1 in 100 stopped because of them."

json.dump(cl, open(CF, "w"), indent=1, ensure_ascii=False); open(CF, "a").write("\n")
json.dump(sm, open(SF, "w"), indent=1, ensure_ascii=False); open(SF, "a").write("\n")
print("done")
