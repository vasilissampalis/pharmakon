"""Writer 1509, batch h33, fix pass after checker 1519 (run once from the repo root: python3 -I <this file>).
Works on the files as the checker's verdicts were applied (48f01d7a); w1509_make.py is the first draft and is not to be run again."""
import json, pathlib

D = "2026-12-18"
LOC = "AI reader 1509 (v65 writer), from the PMC full text"
SR = {"hobin_2020": "PMC full text PMC7201213 (Journal of Studies on Alcohol and Drugs), all sections and Tables 1 to 3 read as prepared text",
      "haghpanahan_2019": "PMC full text PMC6346081 (The Lancet), all sections and Tables 1 and 2 read as prepared text",
      "mills_2017": "PMC full text PMC5566379 (Scientific Reports), all sections and Table 1 read as prepared text"}


def A(ref, locator, locate, extracted, role="qualifies"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LOC, "located_on": D,
            "source_read": SR[ref]}


def rep(s, old, new):
    assert old in s, old[:80]
    return s.replace(old, new)


p = pathlib.Path("data/claims/_incoming/v65_w1509.json")
claims = json.loads(p.read_text(encoding="utf-8"))
C = {c["id"]: c for c in claims}

# ---------------- cancer warning labels
c = C["cl_alc_cancer_warning_labels"]
c["evidence"] += [
 A("hobin_2020", "Acknowledgments, funding note",
   "This research was supported by a Health Canada–Substance Use and Addictions Program grant",
   "The research was supported by a Health Canada Substance Use and Addictions Program grant; the views expressed do not necessarily represent "
   "Health Canada's."),
 A("hobin_2020", "Method > Timing of data collections, 1st paragraph",
   "approximately 4 months before the labels were implemented in the intervention site",
   "Wave 1 surveys were conducted in both sites over a 6-week period starting May 2017, approximately 4 months before the labels were "
   "implemented in the intervention site."),
 A("hobin_2020", "Discussion, 3rd paragraph",
   "The surge in knowledge in the comparison site can likely be explained",
   "Differences in knowledge between the sites were attenuated by a sudden increase in knowledge in the comparison site during the intervention "
   "period, which the authors say can likely be explained by substantial national and international media coverage of the alcohol industry's "
   "efforts to stop the label intervention, specifically the cancer warning; the coverage may also have raised interest at the intervention site."),
]
s = c["statement"]
s = rep(s, "Knowledge that drinking alcohol can cause breast cancer was low", "Knowledge that alcohol can cause cancer (asked as one question, about breast cancer) was low")
s = rep(s, "a difference that did not reach statistical significance. The authors attribute that to the shortened labelling, small samples and "
           "national and international media coverage of the industry's efforts to stop the labels, which likely raised knowledge in the comparison city.",
        "a difference that did not reach statistical significance. The authors say this is likely because of small samples, and that the shortened "
        "labelling and media contamination of the comparison site also pushed the difference toward none; they write that the sudden rise in "
        "knowledge in the comparison city can likely be explained by national and international media coverage of the industry's efforts to stop "
        "the labels.")
s = rep(s, "and from April 2018, before the six-month survey, guidelines and standard-drink labels without the cancer warning were back on the bottles,",
        "and from April 2018 the guidelines and standard-drink labels, without the cancer warning, were back on the bottles,")
c["statement"] = s
c["plain"] = rep(c["plain"], "perhaps because news of the industry's push reached both.",
                 "which the authors think likely came, in the city without labels, from news coverage of the industry's push.")
c["population"] = rep(c["population"], "; 1,056 male)", ")")

# ---------------- drink-drive limit
c = C["cl_alc_drink_drive_limit"]
c["evidence"] += [
 A("haghpanahan_2019", "Introduction, 2nd paragraph",
   "An exception to this law exists in Scotland, where the BAC limit was reduced",
   "The British Road Safety Act introduced a legal limit of 0.08 g/dL in 1967, still in effect; in Scotland the limit was reduced to 0.05 g/dL "
   "on Dec 5, 2014."),
 A("haghpanahan_2019", "Introduction, 3rd paragraph (Research in context, Implications of all the available evidence)",
   "occurred in the context of a lack of additional police enforcement",
   "The drink-drive limit change occurred in the context of a lack of additional police enforcement and without random breath testing measures "
   "in place; the authors say their finding of no effect supports the hypothesis that enhanced enforcement might be necessary, and that further "
   "research is required to test it."),
 A("haghpanahan_2019", "Methods > Procedures and outcomes, 2nd paragraph",
   "serious and fatal RTAs are more likely to result from drink driving",
   "Serious or fatal accident rates were a secondary outcome because, the authors write, it can be argued that serious and fatal accidents are "
   "more likely to result from drink driving; single-vehicle night-time accidents were an additional outcome likely to result from drink driving."),
 A("haghpanahan_2019", "Acknowledgments (funding)",
   "project was funded by the National Institute for Health Research Public Health Research Programme",
   "Funded by the National Institute for Health Research Public Health Research Programme."),
 A("haghpanahan_2019", "Acknowledgments (declaration of interests)",
   "MR reports grants from the Scottish Government during the conduct of the study",
   "One author (MR) reports grants from the Scottish Government during the conduct of the study; another (NF) personal fees from World Health "
   "Organization-Europe outside the submitted work; one (EM) is a member of the funder's board."),
]
s = c["statement"]
s = rep(s, "one author reports grants from the Scottish Government during the study)",
        "one author reports grants from the Scottish Government during the study, another is a member of the funder's board)")
s = rep(s, "Their most plausible explanation is that the lower limit was not enforced or publicised enough: English police data show 25% fewer breath "
           "tests in 2015 than in 2011, and Scotland's initial public education and media campaign was not kept up; they also suggest that most "
           "drink-driving accidents may be caused by people who ignore the law whatever the limit, and that large effects are harder to obtain now "
           "that roads are safer and drink driving is less socially acceptable.",
        "The authors' most plausible explanation, not tested here, is that the lower limit was not enforced or publicised enough: English police "
        "data show 25% fewer breath tests in 2015 than in 2011, and Scotland's initial public education and media campaign was not kept up; they "
        "also suggest that most drink-driving accidents might be caused by people who keep ignoring the law, or by people who changed their "
        "behaviour but cause only a small share of accidents, and that larger effects might be harder to achieve now that roads are safer and drink "
        "driving is less socially acceptable.")
s = rep(s, "and the result does not show what a lower limit with enforcement such as random breath testing would do.",
        "and the result does not show what a lower limit with enforcement such as random breath testing would do, which the authors say needs "
        "further research.")
c["statement"] = s
c["plain"] = rep(c["plain"], "Not on its own, in Scotland.", "Not in Scotland.")
c["plain"] = rep(c["plain"], "and the researchers think that is the most likely reason it did not work.",
                 "and the researchers' most plausible explanation is that the limit was not enforced or publicised enough.")
c["population"] = ("All road traffic accidents reported to the police in Scotland and in England and Wales, weekly, 1 January 2013 to "
                   "31 December 2016; per-capita alcohol sales")

# ---------------- caffeine withdrawal and belief
c = C["cl_caf_withdrawal_belief"]
c["evidence"] += [
 A("mills_2017", "Methods > Procedure > Delivery of 'Results' of Genetic Test, 1st paragraph",
   "Prior to delivery of the bogus test results participants were randomly assigned",
   "Before the bogus test results were delivered, participants were randomly assigned to the gene-positive or gene-negative group. Researchers "
   "read the results from a pre-written script over the phone: positive or negative for the A1 allele; those told they were gene-positive were "
   "told they may be at heightened risk for caffeine withdrawal symptoms, those told gene-negative that they were unlikely to have a "
   "genetically heightened risk."),
 A("mills_2017", "Acknowledgments",
   "were no conflicts of interests involved in conducting this study",
   "No conflicts of interest; supported by two Australian Research Council Discovery Projects and an Australian Research Council Discovery Early "
   "Career Research Award."),
]
s = c["statement"]
s = rep(s, "A fake genetic test made no difference: people told by phone that they carried a gene variant linked to worse withdrawal",
        "A fake genetic test made no detectable difference: people told by phone, at random, that they carried a gene variant putting them at "
        "heightened risk of withdrawal symptoms")
s = rep(s, " Blood pressure and a concentration test showed no effects.", "")
s = rep(s, "symptoms self-reported once, 45 minutes after a single cup;", "symptoms self-reported before and 45 minutes after a single cup;")
s = rep(s, "The authors report that an earlier study of theirs found the same effect of being told about caffeine (not read here).",
        "The authors report an earlier study of theirs in which abstinent coffee drinkers given decaf also reported a greater fall in symptoms "
        "when told it was caffeinated (same team; not read here).")
c["statement"] = s
c["plain"] = rep(c["plain"], "Not only, in one experiment.", "Belief seems to matter, in one experiment.")
c["plain"] = rep(c["plain"], "changed nothing. Caffeine withdrawal is real, and this study gave nobody real caffeine,",
                 "made no detectable difference. The paper describes caffeine withdrawal as an established syndrome; this study gave nobody real caffeine,")
c["plain"] = rep(c["plain"], "with symptoms people reported themselves, 45 minutes after one cup.",
                 "with symptoms people reported themselves, before and 45 minutes after one cup.")
c["outcome"] = "Self-reported caffeine withdrawal symptoms (Caffeine Withdrawal Symptom Questionnaire, 0 to 128) before and 45 minutes after the coffee"
c["population"] = "80 regular coffee drinkers in Sydney, Australia (of 93 recruited; aged 18 to 64, average 29.9)"
c["magnitude"] = rep(c["magnitude"], "45.45 (SD 14.74), F = 0.004, p = 0.950", "45.45 (SD 14.74), p = 0.950")

for c in claims:
    c["version"] = "0.2.1"
    c["changelog"].append({"version": "0.2.1", "date": D, "change": (
        "AI reader 1509 (v65 writer) fix pass after checker 1519: corrections carried through statement, plain, population and magnitude; "
        "trimmed facts re-anchored at the source (new anchors ai-located) or dropped.")})
p.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------- lines and cards
q = pathlib.Path("data/verification/v65/h33/w1509_simple.json")
d = json.loads(q.read_text(encoding="utf-8"))
L = d["claims"]
L["cl_alc_cancer_warning_labels"]["short"] = ("Yes, for remembering it. Two months after a month-long label trial in one Canadian liquor store, about 1 in 4 "
                                              "surveyed drinkers recalled the warning unprompted, far more than elsewhere.")
L["cl_alc_drink_drive_limit"]["short"] = ("No, not in Scotland. When it lowered its limit in 2014, with no extra police checks, police-recorded road "
                                          "accidents did not fall over two years, compared with England and Wales.")
L["cl_caf_withdrawal_belief"]["but"] = ("Nobody got real caffeine, so the study cannot say how belief compares with caffeine itself; symptoms were "
                                        "self-reported, before and 45 minutes after one cup.")
d["tf"]["alcohol"].append({"claim": "cl_alc_drink_drive_limit",
   "statement": "After Scotland lowered its drink-drive limit, slightly less alcohol was sold in its bars and restaurants.",
   "answer": True,
   "why": "Bar and restaurant sales fell by under 1%; sales from shops and supermarkets, about three quarters of all alcohol sold, did not change detectably."})
q.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("fixed")
