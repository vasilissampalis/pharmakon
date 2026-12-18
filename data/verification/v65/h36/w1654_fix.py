#!/usr/bin/env python3
"""Writer 1654, batch h36, fix pass after checker 1664. Run once with python3 -I from the repo root."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DAY = "2026-12-18"
BY = "AI reader 1654 (v65 writer), from the PMC full text"


def src(pmc):
    return f"PMC HTML full text, {pmc} (open access), every section and table read as prepared text; figures and supplements not in that text"


def rep(s, old, new):
    assert s.count(old) == 1, old[:70]
    return s.replace(old, new)


def save(p, obj):
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


# ---- cl_gen_deaths_excited_delirium, in data/claims/general.json
gp = ROOT / "data/claims/general.json"
G = json.load(open(gp, encoding="utf-8"))
c = next(x for x in G if x["id"] == "cl_gen_deaths_excited_delirium")
assert c["version"] == "0.5.1"
c["evidence"].append({
    "reference": "walsh_2023", "study_card": "sc_walsh_2023", "page": "PMC HTML",
    "locator": "Introduction > A Constructive Way Forward - Four Actions > 4. Consider Greater Professional and Racial Diversity in Future Panels, 1st paragraph",
    "locate": "It is possible that future evidence could support a distinct diagnostic label.",
    "extracted": "The authors write that further efforts by ACEP or other organizations to discuss the label should not be precluded, that it is possible future evidence could support a distinct diagnostic label, and that because of the issues of bias a wider range of perspectives should be represented on any future task force.",
    "role": "qualifies", "anchor_status": "ai-located", "located_by": BY, "located_on": DAY, "source_read": src("PMC10047747")})
c["plain"] = rep(c["plain"], "studies they cite found it given more often to Black people, though",
                 "in one city they cite, Black people were 56% of the cases given the label and White people 35%, though")
c["version"] = "0.5.2"
c["changelog"].append({"version": "0.5.2", "date": DAY, "change": "Fix pass after the check (writer 1654): the statement's 'future evidence could support a distinct diagnosis' re-anchored at its own paragraph of Walsh et al. (2023); the plain paragraph gives the cited shares of cases (56% Black, 35% White) instead of 'more often'. Verification status back to metadata-verified until the new anchor is checked."})
c["verification"]["status"] = "metadata-verified"
save(gp, G)

# ---- new answers, in data/claims/_incoming/v65_w1654.json
ip = ROOT / "data/claims/_incoming/v65_w1654.json"
C = json.load(open(ip, encoding="utf-8"))
br = next(x for x in C if x["id"] == "cl_psi_parkinsons_pilot")
br["evidence"].append({
    "reference": "bradley_2025", "study_card": "sc_bradley_2025", "page": "PMC HTML",
    "locator": "Acknowledgments, funding note",
    "locate": "An anonymous donor funded this project.",
    "extracted": "Funding: an anonymous donor funded the project.",
    "role": "qualifies", "anchor_status": "ai-located", "located_by": BY, "located_on": DAY, "source_read": src("PMC12170852")})
br["statement"] = rep(br["statement"], "with no comparison group, open label, so expectation and placebo effects, common in Parkinson's and psychedelic studies, cannot be separated",
                      "with no comparison group, open label, so placebo effects cannot be separated (the authors call positive expectancy a well-documented source of placebo response in psychedelic studies, and placebo effects common in Parkinson's treatment)")
br["statement"] = rep(br["statement"], "dementia, serious heart disease, a history", "dementia, significant cardiovascular disease, a history")
br["plain"] = ("Is a magic mushroom trip too risky for people with Parkinson's? In the one small clinic trial read here, 12 people with mild to moderate "
               "Parkinson's and depression or anxiety had two psilocybin sessions with a therapist, a doctor nearby and a night on the ward. None had a "
               "serious adverse event, and Parkinson's did not get worse on its rating scale: movement and other symptoms, some thinking tasks and "
               "depression scores improved, and mood stayed better three months later. But side effects were common: 10 of 12 had some on session days, "
               "mostly anxiety, nausea, headache and blood-pressure rises (the blood-pressure rises settled by themselves), and two had severe anxiety. "
               "One of them later reported worse movement for up to a month, which the ratings did not show, and, at one month, more thoughts about "
               "seeking assisted dying if Parkinson's disabled them in future, with no current wish to die; across the group, suicidal thoughts fell. "
               "There was no comparison group, people with dementia, heart disease, past psychosis or many common medicines were kept out, and hope "
               "can explain some gains.")
br["version"] = "0.1.2"
br["changelog"].append({"version": "0.1.2", "date": DAY, "change": "Fix pass after the check: funding re-anchored at the article's funding note; the placebo limit in the authors' words; plain paragraph says 'serious adverse event', keeps the assisted-dying report's conditions and the group-wide fall in suicidal thoughts."})
ka = next(x for x in C if x["id"] == "cl_psi_lifespan_mice")
ka["plain"] = rep(ka["plain"], "Old female mice given psilocybin once a month were more often", "Old female mice given psilocybin were more often")
ka["version"] = "0.1.2"
ka["changelog"].append({"version": "0.1.2", "date": DAY, "change": "Fix pass after the check: how often the mice were treated taken out of the plain paragraph."})
save(ip, C)

# ---- lines and cards
sp = ROOT / "data/verification/v65/h36/w1654_simple.json"
S = json.load(open(sp, encoding="utf-8"))
h = S["claims"]["cl_psi_parkinsons_pilot"]["how"]
h[0] = rep(h[0], "Parkinson's ratings did not get worse:", "Parkinson's ratings did not get worse, and neither did psychotic symptoms:")
cards = S["tf"]["psilocybin"]
assert not any("passed without anxiety" in x["statement"] for x in cards)
cards.insert(1, {"claim": "cl_psi_parkinsons_pilot",
                 "statement": "In a small trial of psilocybin therapy for people with Parkinson's, psychotic symptoms got worse.",
                 "answer": False,
                 "why": "Psychotic symptoms did not worsen in the 12 people. But people with past psychosis or mania had been kept out, and there was no comparison group."})
save(sp, S)
print("done")
