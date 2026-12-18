#!/usr/bin/env python3
"""Writer 1659 fix pass after checker 1669 (batch h36). Run from the repository root with python3 -I."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1659 (v65 writer), from the PMC full text (fix pass)"
SRC = {
    "lightwood_2009": "PMC full text PMC2967202 (Circulation; author manuscript), all sections and Table 1",
    "joshi_2024": "PMC full text PMC11521503 (Medical Cannabis and Cannabinoids), all sections and Table 1",
    "tucci_2017": "PMC full text PMC5977397 (Journal of Bone and Mineral Research; author manuscript), all sections",
}


def a(ref, loc, locate, ext, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
            "source_read": SRC[ref]}


def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old[:60])
    c[field] = c[field].replace(old, new)


def bump(c, change):
    ma, mi, pa = (int(x) for x in c["version"].split("."))
    c["version"] = f"{ma}.{mi}.{pa + 1}"
    c["changelog"].append({"version": c["version"], "date": D, "change": change})


def load(p):
    return json.load(open(ROOT / p, encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


# ---------- staged new answers
P = "data/claims/_incoming/v65_w1659.json"
st = load(P)
for c in st:
    if c["id"] == "cl_nic_smokefree_heart_attacks":
        rep(c, "plain", "Did banning smoking in pubs and workplaces cut heart attacks?", "Did banning smoking in public places and workplaces cut heart attacks?")
        rep(c, "magnitude", "; Begg's test P = .09.", ".")
        c["grade"]["domains"]["publication_bias"]["note"] = "A funnel plot and Begg's test did not suggest it."
        c["evidence"].append(a("lightwood_2009", "DISCUSSION > Limitations, 4th paragraph",
            "The parameters in our model were treated as independently distributed even though some may covary",
            "The model's parameters were treated as independently distributed although some may covary (such as the relative risks of current and former smokers, and the prevalence of current smoking with exposure to passive smoking); the parameter distributions came from observational studies and may be subject to their biases.",
            role="qualifies"))
        bump(c, "Fix pass after checker 1669 (AI reader 1659): Begg's P value dropped from magnitude and grade (trimmed from its anchor); the model-input limit re-anchored at the source (Discussion > Limitations, 4th paragraph; ai-located); plain asks about public places, not pubs.")
    if c["id"] == "cl_can_glaucoma_eye_pressure":
        rep(c, "statement", "; one person had a short, mild panic-like reaction with THC; most side effects were mild and none serious.",
            "; one person had a short, mild panic-like reaction with THC.")
        rep(c, "statement", " and 9 red eyes and drooping eyelids; the review explains the fall in eye pressure after smoking by the fall in blood pressure.",
            " and 9 red eyes and drooping eyelids.")
        c["evidence"].append(a("joshi_2024", "Conflict of Interest Statement, 1st paragraph",
            "The authors have no conflicts of interest to declare.",
            "The authors declare no conflicts of interest."))
        bump(c, "Fix pass after checker 1669 (AI reader 1659): 'most side effects mild, none serious' and the review's blood-pressure explanation removed (trimmed from their anchors); the conflict-of-interest statement re-anchored at the source (Conflict of Interest Statement; ai-located).")
save(P, st)

# ---------- patched answers in the monographs
P = "data/claims/cannabis.json"
cs = load(P)
for c in cs:
    if c["id"] == "cl_can_sleep_midlife_actigraphy":
        rep(c, "statement", "The abstract calls this a negative effect of recreational laws on sleep, but the paper's limits say it does not establish cause, and its conclusion",
            "The paper's limits say it does not establish cause, and its conclusion")
        bump(c, "Fix pass after checker 1669 (AI reader 1659): the abstract's 'negative effect' wording removed (trimmed from its anchor); the limits and conclusion stand on their checked anchors.")
save(P, cs)

P = "data/claims/alkyl-nitrites-and-inhalants.json"
cs = load(P)
for c in cs:
    if c["id"] == "cl_inh_sudden_collapse":
        rep(c, "statement", "Kidney Diseases; no disclosures) describes", "Kidney Diseases) describes")
        rep(c, "statement", "skeletal fluorosis, which the authors attribute to the sniffing;", "skeletal fluorosis, which the authors link to the sniffing;")
        rep(c, "statement", "By 2014 he no longer sniffed, walked more normally and was working out, but his bone density was unchanged three years after he stopped, and the bony growths on his hands had shrunk without disappearing.",
            "By 2014 he no longer sniffed, walked more normally and was working out, but his bone density was essentially unchanged from 2011 and 2012 and, the authors write, still markedly raised at the spine and hip three years after he stopped; the bony growths on his hands became smaller and smoother on later X-rays, but none disappeared.")
        rep(c, "plain", "The review calls it uncommon, but nobody knows", "The review calls it likely uncommon, but nobody knows")
        rep(c, "plain", "who had sniffed a computer duster spray for 3 to 4 years got fluoride poisoning of his bones. They grew abnormally dense,",
            "who had sniffed a computer duster spray for 3 to 4 years was found to have fluoride poisoning of his bones, which the authors link to the sniffing. His bones grew abnormally dense,")
        c["evidence"] += [
            a("tucci_2017", "V) Discussion, 8th paragraph (last sentence)",
              "BMD remained markedly elevated at his spine and hip three years after",
              "In this patient, bone mineral density remained markedly elevated at the spine and hip three years after the huffing stopped."),
            a("tucci_2017", "IV) Results > A) Radiographic Features of Skeletal Fluorosis, 2nd paragraph",
              "These periosteal bony proliferations were decreased and smoother on later radiographs",
              "The bony proliferations of the hands (periostitis deformans) were decreased and smoother on later radiographs, but none disappeared."),
        ]
        bump(c, "Fix pass after checker 1669 (AI reader 1659): 'no disclosures' removed (trimmed from its anchor); the bone harm worded as what the authors link to the sniffing; the review's 'likely' kept in plain; bone density three years on and the hand growths re-anchored at the source (Discussion, 8th paragraph; Results > A), 2nd paragraph; ai-located).")
save(P, cs)

# ---------- lines and cards
P = "data/verification/v65/h36/w1659_simple.json"
s = load(P)
s["claims"]["cl_nic_smokefree_heart_attacks"]["q"] = "Did banning smoking in public places and workplaces cut heart attacks?"
s["tf"]["nicotine"].append({
    "claim": "cl_nic_smokefree_heart_attacks",
    "statement": "After strong smoke-free laws, the fall in heart attack admissions kept growing the longer the laws were in place.",
    "answer": True,
    "why": "About 17 in 100 fewer after a year and about 36 in 100 by three years, by the review's trend line. The studies compared before and after, not like a trial."})
s["tf"]["cannabis"].insert(1, {
    "claim": "cl_can_glaucoma_eye_pressure",
    "statement": "In 9 people whose glaucoma did not respond to usual treatment, THC helped 4 reach their target eye pressure, but all had side effects.",
    "answer": True,
    "why": "From the patients' point of view, the side effects masked the benefit. It was a small study with no comparison group."})
save(P, s)
print("fix pass written")
