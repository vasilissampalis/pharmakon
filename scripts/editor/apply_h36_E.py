#!/usr/bin/env python3
"""h36 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h36/editor-full-E.md
to writer 1659's answers: the two new ones (cl_nic_smokefree_heart_attacks, cl_can_glaucoma_eye_pressure, in
data/claims/_incoming/v65_w1659.json) and what his patches added this batch to cl_can_sleep_midlife_actigraphy
(data/claims/cannabis.json, xu_2025) and cl_inh_sudden_collapse (data/claims/alkyl-nitrites-and-inhalants.json, tucci_2017),
with their lines and myth-or-fact cards (data/verification/v65/h36/w1659_simple.json).
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
SRC = "PMC HTML full text (all sections; figures not read)"
INC = R / "data/claims/_incoming/v65_w1659.json"
CAN = R / "data/claims/cannabis.json"
INH = R / "data/claims/alkyl-nitrites-and-inhalants.json"
SIMPLE = R / "data/verification/v65/h36/w1659_simple.json"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


# claim id -> (file, {field: [(old, new)]}, {anchor index: [(old, new)]}, new anchors, changelog)
C = {
 "cl_nic_smokefree_heart_attacks": (INC, {
   "statement": [
    ("were followed by fewer hospital admissions for heart attack, and the fall grew the longer a law had been in force, in a meta-analysis",
     "were followed by fewer hospital admissions for heart attack, with larger falls in studies that looked longer after a law, in a meta-analysis"),
    ("the length of follow-up after the law accounted for 76% of that difference, the rate falling further with every month a law had been in force (log rate ratio down 0.0113 a month, P < .0005), and the fitted line started at no change (intercept not significantly different from zero), so the fall built up over time rather than appearing at once.",
     "the length of follow-up after the law accounted for 76% of that difference: studies that looked longer after a law found larger falls (log rate ratio down 0.0113 per month of follow-up, P < .0005), and the fitted line's starting point did not differ significantly from no change (intercept −0.046, P = 0.242), which the authors read, with a large New York study that found no immediate shift, as a fall that builds up over time rather than appearing at once."),
    ("most closely with a relative risk of about 1.95 from a study that measured cotinine,",
     "most closely with a relative risk of about 1.95 (8 of 48 modelled scenarios gave estimates within the pooled range, all of them with that risk) from a study that measured cotinine,")],
   "plain": [
    ("The studies say it was followed by fewer of them, and quickly.",
     "The studies say it was followed by fewer of them within a year."),
    ("A year after a law, admissions were about 17 in 100 lower, and the fall kept growing the longer the law was in place: by the review's trend line, about 36 in 100 by three years, as far as the data went.",
     "A year after a law, admissions were about 17 in 100 lower than before, and studies that looked longer after a law found bigger falls: by the review's trend line, about 36 in 100 by three years, as far as the data went."),
    ("The authors' computer model found a fall this size fits what is known about the heart risk of breathing other people's smoke.",
     "The authors' computer model found a fall this size fits best with the higher heart risk from breathing other people's smoke seen in a study that measured exposure with a blood test, rather than the lower risk of studies that asked people.")]},
   {}, [],
   "Editor's full read: the growth of the fall with time is a comparison across studies (studies that looked longer after a law found larger falls), not one place followed month by month; the 'no immediate shift' reading is the authors', resting on a non-significant intercept and a New York study; the model fits best only with the higher, blood-test-based risk (8 of 48 scenarios within the pooled range), not 'what is known'; the plain says 'within a year' for 'quickly' and names the comparison for 17 in 100."),
 "cl_can_glaucoma_eye_pressure": (INC, {
   "statement": [
    ("one person had a short, mild panic-like reaction with THC.",
     "one person had a short, mild panic-like reaction with THC; in all, 3 of the 6 had side effects with THC (among them dizziness, low blood pressure, nausea, panic and flashes of light), as did some with CBD and with the dummy spray, most of them mild and none serious."),
    ("and 9 red eyes and drooping eyelids.",
     "and 9 red eyes and drooping eyelids. In people with raised eye pressure given a single dose by mouth of one of two lab-made THC-like compounds, one compound lowered eye pressure; side effects included light-headedness, dizziness, nausea, constipation, sleepiness, a fainting episode, a drop in blood pressure on standing and a slightly fast heartbeat."),
    ("both ruling out long-term use;", "both ruling out long-term clinical use;"),
    ("seems to hold good today. The studies measured",
     "seems to hold good today; the review leaves open whether cannabinoids could help as an add-on in glaucoma that resists treatment, or to lower eye pressure quickly in angle-closure glaucoma, both still to be tested, and calls their role in glaucoma currently uncertain. The studies measured"),
    ("This answer is about cannabinoids as a glaucoma treatment; it does not show that cannabis harms the eyes.",
     "This answer is about cannabinoids as a glaucoma treatment, not about whether cannabis harms sight; the review lists eye side effects that early studies of marijuana or THC noted (red eyes, fewer tears, double vision, trouble focusing, sensitivity to light, flickering eye movements and eyelid spasm), and it set aside possible harms of non-medical use, such as poor working of nerve cells in the eye (ganglion cells), which it names without studying.")],
   "plain": [
    ("worked within an hour, and after two hours the difference had gone.",
     "worked within an hour, and after two hours the treated eye no longer clearly differed from the untreated one."),
    ("A 2024 review concludes the evidence is not good enough to recommend them for routine glaucoma treatment.",
     "A 2024 review concludes the evidence is not good enough to recommend them for routine glaucoma treatment, and calls their role uncertain. Early studies also noted side effects in the eyes themselves, such as red eyes and double vision.")]},
   {}, [
    anchor("joshi_2024", "Discussion > Safety Data from Clinical Studies, 4th paragraph",
           "photopsia with the former (3 patients)",
           "Tomida et al. reported, with sublingual THC, oral pain or discomfort, dizziness, hypotension, nausea, panic and photopsia (3 patients); with the lower CBD strength, raised diastolic pressure, dizziness and disturbed attention (2 patients); with the higher CBD strength, oral pain or discomfort, pharyngitis, bad taste, feeling hot and throat irritation (5 patients); with placebo, oral pain or discomfort, raised diastolic pressure, headache and hypoesthesia (2 patients). Most events were mild, and there were no serious or severe adverse events.",
           "qualifies"),
    anchor("joshi_2024", "Discussion > Safety Data from Clinical Studies, 3rd paragraph; Table 1, row 'Tiedeman et al. [38] (1981)'",
           "syncopal episode, orthostatic blood pressure drop, slight tachycardia",
           "Tiedeman et al. (1981), single oral doses of two THC derivatives in ocular hypertensive patients (randomised, double-blind): BW146Y had a significant IOP-lowering effect (Table 1); reported effects were lightheadedness, constipation and drowsiness with BW29Y, and feeling lightheaded, dizzy, disoriented or 'drugged', nausea, constipation, mild sleepiness, a syncopal episode, an orthostatic blood pressure drop, slight tachycardia and slightly raised body temperature with BW146Y.",
           "qualifies"),
    anchor("joshi_2024", "Discussion > Safety Data from Clinical Studies, 2nd paragraph (1st sentence); 1st paragraph",
           "conjunctival hyperemia, decreased lacrimation, diplopia, impairment of accommodation, photophobia, nystagmus",
           "Early studies in the 1970s identified conjunctival hyperemia, decreased lacrimation, diplopia, impairment of accommodation, photophobia, nystagmus and blepharospasm as adverse effects of topical, oral, systemic and inhalational use of marijuana or THC. The review's safety section excludes the possible harmful consequences, such as ganglion cell dysfunction, of cannabis in non-medical use.",
           "qualifies"),
    anchor("joshi_2024", "Discussion > Status of Cannabinoid Use in Glaucoma, 2nd paragraph; Conclusion, 1st paragraph",
           "it is to be assessed whether cannabinoids would be useful as an add-on drug",
           "The authors write that it is to be assessed whether cannabinoids would be useful as an add-on drug in resistant glaucoma, and that their potential usefulness for acutely reducing eye pressure in angle-closure glaucoma is also to be evaluated, the acute effect needing to be further established; they conclude that the evidence to make it part of treatment guidelines, even as an add-on drug, is inadequate and that the potential role of cannabinoids in glaucoma is currently uncertain.",
           "qualifies")],
   "Editor's full read: harms the review reports added (3 of 6 with side effects on THC in Tomida's trial, most mild, none serious; a fainting episode and a drop in blood pressure on standing with an oral THC derivative in Tiedeman's study; eye side effects noted in early studies), so the answer no longer says it does not show cannabis harms the eyes but that it is not about sight, naming the eye side effects and the non-medical harm the review set aside; the authors' open questions (add-on use in resistant glaucoma, acute use in angle-closure glaucoma) and 'currently uncertain' added; 'long-term clinical use' as the paper says; the plain keeps the eye drop's 'no clear difference' at two hours; the short answer and a card give 'short-lived' as the review's word; four new anchors."),
 "cl_can_sleep_midlife_actigraphy": (CAN, {
   "statement": [
    ("A second study, of laws rather than of people, points the same way (Xu & Sturman, 2025,",
     "A second study, of laws rather than of people, measured something else, how long people said they slept (Xu & Sturman, 2025,"),
    ("and was 6.21 minutes in men against 4.36 in women (not significant);",
     "and was 6.21 minutes in men against 4.36 in women (the women's figure not significant);"),
    ("only eating and drinking changed, by 1.90 minutes more", "only eating and drinking changed significantly, by 1.90 minutes more"),
    ("its conclusion calls the size (about 38 minutes a week) small and not clinically significant.",
     "its conclusion calls the size (about 38 minutes a week) small and not clinically significant, while its discussion adds that a modest loss may still be meaningful for a person over time."),
    ("The authors cite one study suggesting that up to 80%", "The authors write that reported rates vary and cite one study suggesting that up to 80%")],
   "plain": [
    ("A second, national study points the same way for whole populations: in a US survey",
     "A second, national study looked at whole states rather than people, and at how long people said they slept: in a US survey")],
   "grade.reasoning": [
    ("A national study of state laws points the same way (slightly less sleep after recreational laws), but it did not measure cannabis use, so it supports the direction without counting as replication.",
     "A national study of state laws found slightly less reported sleep after recreational laws; it measured laws, not cannabis use, and how long people said they slept, not broken sleep (the cohort's recent users slept longer), so it neither replicates the cohort nor counts against it.")]},
   {16: [("cannabis is commonly used as a sleep therapy, one study suggesting up to 80%",
          "although reported prevalence rates vary, cannabis is commonly used as a sleep therapy, one study suggesting up to 80%")]},
   [anchor("xu_2025", "DISCUSSION, 3rd paragraph",
           "Although the observed reduction in sleep is modest, it may still be meaningful",
           "Although the observed reduction in sleep is modest, the authors write that it may still be meaningful at an individual level over time, citing reductions in earnings, more fatal car crashes and more heart attacks with sleep deterioration (second-hand).",
           "qualifies")],
   "Editor's full read (Xu & Sturman part): the laws study no longer 'points the same way' (it measured reported sleep length, while the cohort's recent users slept longer but more brokenly; plain and grade reasoning reworded); the women's figure, not a men-against-women test, is the non-significant one; 'changed significantly' for eating and drinking; the authors' note that a modest loss may still matter for a person over time added beside 'not clinically significant' (new anchor, Discussion 3rd paragraph); the 80% figure keeps the paper's 'reported prevalence rates vary' (anchor narrowed to the paper's words); a how-point and a card name the comparison (states without such laws)."),
 "cl_inh_sudden_collapse": (INH, {
   "statement": [
    ("Six months after he stopped, fluoride in his blood and urine was still raised.",
     "Six months after he reportedly stopped, fluoride in his blood and urine was still raised; by February 2014 his blood fluoride was within the normal range."),
    ("(the authors' bone-strength model suggests the bone's material was not normal despite its density; a model, not a measurement)",
     "(with that fracture, the authors' bone-strength model suggests the bone's material was likely not normal despite its density; a model, not a measurement)"),
    ("and in a 72-year-old man who inhaled Freon gas for two years (second-hand).",
     "and in a 72-year-old man who inhaled Freon gas for two years, and reports of serious and fatal car crashes after drivers lost consciousness from inhaling a difluoroethane duster (second-hand). The duster's maker told the authors that difluoroethane is poorly broken down in the body, and not entirely into fluoride, and that after a typical short inhalation it is breathed out unchanged; the authors still conclude that he apparently had fluorosis from the sniffing.")]},
   {}, [
    anchor("tucci_2017", "III) Case Report, 8th paragraph",
           "In February 2014, serum chemistry profile included serum ALP of 31 U/L",
           "In February 2014, serum alkaline phosphatase was 31 U/L (normal 42 to 121), PTH 21 pg/ml (normal 12 to 88), 25(OH)D 37 ng/ml and serum fluoride 2.9 umol/L (normal 0 to 4); urine NTx/Cr was normal at 55 nmol/mmol.",
           "qualifies"),
    anchor("tucci_2017", "V) Discussion, 7th paragraph; V) Discussion, 6th paragraph (1st sentence)",
           "their toxicologists indicated that the difluoroethane was poorly metabolized",
           "Asked about urinary fluoride in people inhaling Dust-Off, the maker's toxicologists indicated that difluoroethane is poorly metabolized, and the small amount that might be metabolized is not metabolized entirely to fluoride; with a typical short inhalation it is eliminated by rapid exhalation unmetabolized. The authors write that their patient apparently had skeletal fluorosis due to inhalation abuse of a duster containing difluoroethane.",
           "qualifies")],
   "Editor's full read (Tucci part): 'reportedly' kept for when he stopped; his blood fluoride back in the normal range by February 2014 added (new anchor, Case Report 8th paragraph); the bone-strength model's 'likely' restored and tied to the fracture; the duster maker's statement that difluoroethane is poorly broken down and mostly breathed out unchanged added beside the authors' 'apparently' (new anchor, Discussion 7th paragraph); the fatal car crashes from losing consciousness after inhaling a duster, which the paper cites, added (anchor 14)."),
}

LINES = {
 "cl_nic_smokefree_heart_attacks": {
   "short": "Yes, it seems so: a year after strong smoke-free laws, hospital admissions for heart attack were about 17 in 100 lower than before, in studies from five countries.",
   "how": [(0, "The fall grew the longer a law was in place:", "Studies that looked longer after a law found bigger falls:"),
           (2, "The fall built up month by month rather than appearing the day a law began,",
               "The review's trend line suggests the fall built up over time rather than appearing the day a law began,"),
           (3, "a fall this size fits what is known about the heart risk of breathing other people's smoke;",
               "a fall this size fits best with the higher heart risk from other people's smoke seen in a blood-test study;")]},
 "cl_can_glaucoma_eye_pressure": {
   "short": "Not as the story goes: cannabis compounds lowered eye pressure in small glaucoma studies, but a 2024 review says the effect is short-lived, with side effects, and evidence inadequate.",
   "but": "The studies were tiny, 6 to 28 people each, and measured eye pressure, not whether people kept their sight; early studies also noted eye side effects, such as red eyes."},
 "cl_can_sleep_midlife_actigraphy": {
   "how": [(3, "recreational weed laws went with about 5 minutes less sleep a night and falling asleep 7 minutes later;",
               "recreational weed laws went with about 5 minutes less sleep a night and falling asleep 7 minutes later, against states without such laws;")]},
}

# cards: (page, exact current statement, {field: (old, new)})
TF = [
 ("nicotine", "A year after strong smoke-free laws, hospital admissions for heart attack were about 17 in 100 lower, in studies from five countries.",
  {"statement": ("were about 17 in 100 lower, in studies", "were about 17 in 100 lower than before, in studies")}),
 ("nicotine", "After strong smoke-free laws, the fall in heart attack admissions kept growing the longer the laws were in place.",
  {"statement": ("After strong smoke-free laws, the fall in heart attack admissions kept growing the longer the laws were in place.",
                 "Studies that looked longer after strong smoke-free laws found bigger falls in heart attack admissions."),
   "why": ("About 17 in 100 fewer after a year", "About 17 in 100 fewer at a year")}),
 ("cannabis", "In small studies of glaucoma, cannabis compounds lowered the pressure in the eye, but the effect wore off quickly.",
  {"statement": ("but the effect wore off quickly.", "but a 2024 review says the effect is short-lived.")}),
 ("cannabis", "After US states legalized weed for recreational use, adults there reported slightly less sleep a night, not more.",
  {"why": ("About 5 minutes less a night, in a national survey", "About 5 minutes less a night, against states without such laws, in a national survey")}),
]

out = {}
for cid, (p, fields, aedits, new, log) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for i, pairs in aedits.items():
        for o, n in pairs:
            c["evidence"][i]["extracted"] = rep(c["evidence"][i]["extracted"], o, n, f"{cid}.evidence[{i}]")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

s = out.setdefault(SIMPLE, json.load(open(SIMPLE, encoding="utf-8")))
for cid, fs in LINES.items():
    L = s["claims"][cid]
    for f, v in fs.items():
        if isinstance(v, str): L[f] = v
        else:
            for i, o, n in v: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
for page, st, fs in TF:
    hits = [i for i, t in enumerate(s["tf"][page]) if t["statement"] == st]
    if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
    for f, (o, n) in fs.items():
        s["tf"][page][hits[0]][f] = rep(s["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for cid, L in s["claims"].items():
    print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
