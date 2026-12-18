#!/usr/bin/env python3
"""h32 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h32/editor-full-A.md
to the answers of writers 1451 and 1452, to cl_ghb_drink_spiking (data/claims/ghb-gbl.json, the part writer 1451's
patch added: Dalaker et al. 2024), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; CL = R / "data/claims"; H = R / "data/verification/v65/h32"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_TUC = "PubMed Central open-access full text, PMC6324457 (every section and the Table read)"
SRC_MAC = "PMC full text PMC4381278 (open access, all sections and Tables 1 to 5; figures and appendices not in the text)"
SRC_DAL = "PubMed Central open-access full text, PMC11236145 (version of record; every section, Tables 1 to 3 and their notes, and the funding statement read)"

# claim id -> (path, {field: [(old, new)]}, [new anchors], changelog)
C = {
 "cl_gen_tainted_supplements": (INC / "v65_w1451.json", {
   "statement": [
     ("California public health researchers counted every entry", "Researchers counted every entry"),
     ("supplements count as food and are not tested for safety or effectiveness before sale.",
      "supplements count as food and need not pass, before sale, the safety and effectiveness testing the FDA requires of drugs."),
     ("its sampling focused on online sales and international mail, so they say nothing of shops;",
      "its sampling focused on online sales and international mail, so they do not show how common such products are in shops;")],
   "plain": [
     ("weight loss products held sibutramine, a diet drug", "most weight loss products held sibutramine, a diet drug"),
     ("muscle products held steroids.", "most muscle products held steroids or steroid-like substances."),
     ("these drugs can be dangerous on their own or mixed with other medicines",
      "these drugs could cause harm on their own or mixed with other medicines")]},
   [anchor("tucker_2018", "Discussion > Limitations, 1st paragraph", "This analysis was performed independent of any FDA involvement",
           "The authors state that the analysis was performed independent of any FDA involvement, and that any assumptions made about the data while cleaning it are the researchers' alone.",
           "qualifies", SRC_TUC)],
   "Editor's full read: the authors' affiliation (not in the text read) taken out; the 1994 law worded as the paper words it (supplements need not pass the FDA's pre-sale testing for drugs); 'say nothing of shops' narrowed to 'do not show how common such products are in shops'; plain says 'most' weight loss and muscle products, 'steroids or steroid-like substances' and 'could cause harm'; new anchor for the study's independence from the FDA."),
 "cl_alc_bar_serves_drunk": (INC / "v65_w1451.json", {
   "statement": [
     ("Of the single signs, only bars with more seating and bars with older staff sold less often; bars with door staff sold more often (95.1 against 68.8 in 100).",
      "Of the single signs, only more seating and older staff went with fewer sales; more of the bars with door staff sold (95.1 against 68.8 in 100).")],
   "plain": [
     ("young actors trained with police to act very drunk, slurring and stumbling,",
      "young actors trained to act very drunk, in an act tested with police, slurring and stumbling,"),
     ("Bars with door staff served more often, not less.", "More of the bars with door staff served, not fewer.")]},
   [], "Editor's full read: each venue was tested once, so the door-staff and seating results are shares of bars that sold, not how often bars sold (statement, plain, a how-point, a card); the act, not the actors' training, was tested with police (plain)."),
 "cl_gen_marathon_painkillers": (INC / "v65_w1452.json", {
   "statement": [
     ("The painkillers brought no visible gain:", "Taking painkillers showed no visible gain:"),
     ("two for heart attacks after aspirin; all recovered, one with some heart damage.",
      "two for heart attacks after aspirin; one of the three with kidney failure reported ongoing kidney problems, the four with bleeding left hospital after a few days, and both with heart attacks recovered, one with some heart damage.")],
   "plain": [
     ("had taken one, mostly bought without a prescription.", "had taken one, mostly without a prescription."),
     ("Nine runners went to hospital, all of them painkiller takers:", "Nine runners reported a hospital stay, all of them painkiller takers:")]},
   [], "Editor's full read: not all nine hospital cases recovered (one of the three kidney cases reported ongoing kidney problems; anchor 6); the paper does not say the painkillers were bought; the hospital stays are reports to the study doctor; the short answer gives how many runners reported problems, not how often."),
 "cl_gen_paracetamol_back_pain": (INC / "v65_w1452.json", {
   "statement": [
     ("four of the review's authors declare support from a paracetamol maker (GlaxoSmithKline) for a trial of theirs called PACE;",
      "four of the review's authors declare support from GlaxoSmithKline for 'the PACE trial' (the text read does not say which included trial, if any, that is);")],
   "plain": [
     ("but in the trials it did no better than a dummy pill.", "but in trials in sudden low back pain it was no detectably better than a dummy pill."),
     ("by less than the smallest change patients notice.", "by less than the smallest change the reviewers count as mattering to patients."),
     ("their liver blood tests came back abnormal nearly four times as often,", "they were nearly four times as likely to have abnormal liver blood tests,"),
     ("some of the review's authors declare support from a paracetamol maker for a trial of theirs;",
      "four of the review's authors declare support from GlaxoSmithKline for a trial called PACE;")],
   "grade.risk_of_bias": [
     ("The decisive back-pain trial is large and was rated without a high-risk domain by the reviewers (high-quality GRADE for its outcomes);",
      "The decisive back-pain trial is large and the reviewers rated its outcomes high quality, so not downgraded for study design;")]},
   [anchor("machado_2015", "Introduction, 2nd paragraph", "guidelines consistently recommend the prescription of paracetamol (acetaminophen) as the first line analgesic",
           "Prescribing drugs is the most common approach general practitioners use for spinal pain and osteoarthritis, and guidelines consistently recommend the prescription of paracetamol (acetaminophen) as the first line painkiller for these conditions.",
           "qualifies", SRC_MAC)],
   "Editor's full read: the competing-interest line no longer calls GlaxoSmithKline a paracetamol maker or PACE a trial of the authors' own, which the text does not say (statement, plain, a how-point); the plain's first sentence keeps 'sudden low back pain' and 'no detectably better'; the smallest important change is the reviewers' threshold, not what patients notice; the liver result is how many people had abnormal tests ('as likely'), not how often (plain, a how-point); the risk-of-bias note rests on the reviewers' rating, not on a figure not in the text; new anchor for the guidelines' first-line advice."),
 "cl_gen_open_label_placebo_pain": (INC / "v65_w1452.json", {
   "statement": [
     ("almost all kept taking their usual pain medicines; everyone heard a warm, positive explanation of placebo effects, so the trial cannot separate the pill from that explanation;",
      "most (87 in 100) were taking usual pain medicines, kept unchanged during the trial; both groups first heard the same warm, positive explanation of placebo effects, so the trial cannot say whether the pills would help without it;"),
     ("The placebo pills were provided by a drug company (Bial),", "The placebo pills were provided by Bial (Porto, Portugal),")],
   "plain": [
     ("When the second group later got the same pills, they improved too.",
      "When the second group later got the same pills, they improved too, though with no group to compare them with.")]},
   [], "Editor's full read: both groups heard the explanation, so the trial can tell the pills from usual care but not whether they work without the explanation (statement); 87 in 100, not almost all, were taking pain medicines; Bial named as the paper names it; the group switched to the pills afterwards had no comparison group (plain); how bothersome the pain felt did not differ between groups, not 'did not change' (a how-point); a card no longer names the trial's length."),
 "cl_ghb_drink_spiking": (CL / "ghb-gbl.json", {
   "statement": [
     ("64 of the 100 went home without observation or treatment, 6 were sent to hospital for further treatment of poisoning, and nobody died.",
      "The symptoms reported most often were memory loss (63 of the 100), vomiting (20) and nausea (14). 64 of the 100 went home without observation or treatment, 30 were kept under observation for some hours, 10 were treated for their symptoms, 6 were sent to hospital for further treatment of poisoning, and nobody died.")],
   "plain": [
     ("such as clonazepam, MDMA or amphetamine, and 6 were sent to hospital for further treatment of poisoning;",
      "such as clonazepam, MDMA or amphetamine; most of the 100 reported memory loss, and 6 were sent to hospital for further treatment of poisoning;")],
   "magnitude": [
     ("64 discharged without observation or treatment, 6 transferred to hospital, no deaths.",
      "64 discharged without observation or treatment, 30 observed for some hours, 10 given symptomatic treatment, 6 transferred to hospital, no deaths; symptoms reported: memory loss 63, vomiting 20, nausea 14.")],
   "grade.reasoning": [
     ("Not used from it: its suggestion that people may suspect spiking",
      "Not used from the 2010 review (Németh et al.): its suggestion that people may suspect spiking")]},
   [anchor("dalaker_2024", "Results, 2nd paragraph", "The most commonly reported symptoms were amnesia (63%), vomiting (20%), nausea (14%)",
           "The most commonly reported symptoms were amnesia (63%), vomiting (20%), nausea (14%), feeling intoxicated or drunk (13%) and dizziness (12%), of 100 patients.",
           "supports", SRC_DAL),
    anchor("dalaker_2024", "Funding (the PMC record's funding statement)", "This work was supported by the Norwegian Research Fund for General Practice",
           "The work was supported by the Norwegian Research Fund for General Practice; the funder played no role in the research.",
           "qualifies", SRC_DAL)],
   "Editor's full read (the part added by writer 1451's patch, Dalaker et al. 2024): the symptoms people reported (memory loss in 63 of 100) and the 30 kept under observation and 10 treated added, so the Oslo figures do not read as if few were affected (statement, plain, magnitude, a card; new anchor); the funding the statement names gets its anchor; the grade reasoning's 'Not used from it', which the patch's new sentence made point to the Oslo study, again names the 2010 review it was written for; the short answer now leads with the sexual-assault series the question asks about, and a how-point carries the Oslo count of 15."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how
LINES = {
 "w1451_simple.json": {
  "cl_alc_bar_serves_drunk": {
    "how": [(2, "Bars with door staff served more often, not less: 95 in 100 against 69 in 100.",
                "More of the bars with door staff served, not fewer: 95 in 100 against 69 in 100 without.")]},
  "cl_ghb_drink_spiking": {
    "short": "Not in these studies. In 1,014 UK reported sexual assaults, GHB turned up twice, alcohol in almost half; none of 100 Oslo people fearing spiking had GHB.",
    "how": [(0, "In Oslo (a study that left out people who had been sexually assaulted), unreported drugs included clonazepam, MDMA and amphetamine; 6 of the 100 were sent to hospital.",
                "In Oslo (a study that left out people who had been sexually assaulted), 15 of 100 had a drug they had not said they took, such as clonazepam, MDMA or amphetamine; 6 were sent to hospital.")]},
 },
 "w1452_simple.json": {
  "cl_gen_marathon_painkillers": {
    "short": "Not in one big German race: more runners who took one reported stomach, urine or heart problems (16 in 100 against 4), with no less pain."},
  "cl_gen_paracetamol_back_pain": {
    "how": [(2, "Liver blood tests came back abnormal nearly four times as often as on a dummy pill, in three arthritis trials; what that means for health is not known.",
                "People on paracetamol were nearly four times as likely as those on a dummy pill to have abnormal liver blood tests, in three arthritis trials; what that means for health is not known."),
            (3, "four of the review's authors declare support from one of them for a trial of theirs.",
                "four of the review's authors declare support from GlaxoSmithKline for a trial called PACE.")]},
  "cl_gen_open_label_placebo_pain": {
    "how": [(1, "how bothersome the pain felt did not clearly change.", "how bothersome the pain felt did not clearly differ between the groups.")]},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)})]
TF = {
 "w1451_simple.json": [
  ("alcohol", "In an English test of bar staff, bars with door staff were less likely to serve actors playing very drunk.",
   {"why": ("Bars with door staff served more often: 95 in 100 against 69 in 100 without them.",
            "More of the bars with door staff served: 95 in 100, against 69 in 100 of those without.")}),
  ("ghb-gbl", "In an Oslo study of 100 people who feared their drink was spiked, GHB was found in none of them.",
   {"why": ("but the tests missed some drugs.", "but the tests did not look for some other drugs.")}),
  ("general", "In an Oslo study of feared drink spiking, most people who feared their drink was spiked needed hospital care.",
   {"why": ("64 of the 100 went home without observation or treatment; 6 were sent to hospital for further treatment of poisoning.",
            "6 of the 100 were sent to hospital for further treatment of poisoning and 30 were watched for some hours; 64 went home without observation or treatment.")}),
 ],
 "w1452_simple.json": [
  ("general", "In a small Lisbon trial, knowingly taking dummy pills for 3 weeks eased long-lasting back pain more than usual care alone.",
   {"statement": ("knowingly taking dummy pills for 3 weeks eased", "knowingly taking dummy pills eased")}),
 ],
}

out = {}
for cid, (p, fields, new, log) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
