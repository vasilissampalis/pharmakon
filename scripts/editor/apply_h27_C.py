#!/usr/bin/env python3
"""h27 editor's full read, group C (17 December 2026): apply the fixes in data/verification/v65/h27/editor-full-C.md
to five answers (w1206: cl_nic_polonium, cl_nic_quit_unaided, cl_nic_roll_your_own; w1207: cl_gen_27_club,
cl_alc_centenarians_drink) and their lines and cards. Never cl_gen_bronze_age_hair. Every replacement must match exactly
once, or the script stops before writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h27"
DATE = "2026-12-17"; WHO = "AI reader (v65 editor's full read, group C)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


# claim id -> (file, {field: [(old, new)]}, new anchors, changelog text)
C = {
 "cl_nic_polonium": ("v65_w1206.json", {
   "statement": [("that a 1980 memo named calcium phosphate fertilisers as the main cause and called a switch to ammonium phosphate 'an expensive point', and that",
                  "that a 1980 memo named calcium phosphate fertilisers as the main cause, that the manufacturers knew of studies on lowering the radioactivity with ammonium phosphate fertiliser instead, a change they judged expensive, and that")],
   "plain": [("ordinary filters stop less than 5 in 100 of it.", "ordinary filters stop on average less than 5 in 100 of it.")]},
   [], "Editor's full read: one quotation per answer (the 'expensive point' is paraphrased and, as the review says, credited to the manufacturers, not to the 1980 memo); filters' 4.6% kept 'on average' in the plain and lines; the card 'Tar is the only thing that causes cancer' replaced (the lines put polonium on the tar particles, so they do not carry it) by one on filters."),
 "cl_nic_quit_unaided": ("v65_w1206.json", {
   "statement": [("stopped unaided ('cold turkey', or cutting down and then stopping)",
                  "stopped unaided (cold turkey, or cutting down and then stopping)"),
                 ("53% said stopping was 'not at all difficult', 27% 'fairly difficult' and the rest",
                  "53% said stopping was 'not at all difficult', 27% fairly difficult and the rest"),
                 ("and report that studies of whole populations found no lasting effect of nicotine replacement sales on how many people smoke:",
                  "and report that studies of whole populations failed to show a significant, lasting effect of nicotine replacement and other medicines on how many people smoke:")],
   "magnitude": [("53% 'not at all difficult', 27% 'fairly difficult', about 20% very difficult",
                  "53% 'not at all difficult', 27% fairly difficult, about 20% very difficult")],
   "plain": [("A 2010 article by two Australian public health researchers gathers earlier studies:",
              "A 2010 article in a medical journal gathers earlier studies:")]},
   [], "Editor's full read: population studies 'failed to show' a lasting effect of medicines (not 'found no effect'); one quotation per answer; the authors' affiliation, which the text read does not give, taken out of the plain; the unplanned-quit line names its group."),
 "cl_nic_roll_your_own": ("v65_w1206.json", {
   "statement": [("and the authors' conclusions report no significant differences.",
                  "and the authors' conclusions report no significant differences. Per gram of tobacco smoked, though, 10 of the 11 brands gave less carbon monoxide than the reference (16.9 to 27.6 mg against 27.9; one brand 32.1; editors' count from Table 3).")],
   "magnitude": [("against 17.4 for 3R4F (text: lowest 15.4).",
                  "against 17.4 for 3R4F (text: lowest 15.4); per gram of tobacco smoked 16.9 to 32.1 against 27.9, 10 of 11 brands lower (editors' count).")],
   "plain": [("It gave about as much carbon monoxide, and smoke from every brand carried more nicotine past the filter.",
              "It gave about as much carbon monoxide per cigarette (less per gram of tobacco for most brands), and smoke from every brand carried more nicotine past the filter."),
             ("On average the filters caught about three times as much of the tar chemicals from the roll-your-own tobacco. The authors conclude it is not less hazardous, against popular belief.",
              "On average the filters caught about three times as much of the tar chemicals from the roll-your-own tobacco as from the standard one. The authors conclude it is not less hazardous than the standard tobacco, which may go against popular belief.")]},
   [anchor("marcilla_2014", "sc_marcilla_2014", "Results and discussion > Preliminary analysis, 6th paragraph; Table 3",
           "the results obtained for the yield of CO expressed as mg/g of smoked tobacco",
           "Carbon monoxide per gram of smoked tobacco (Table 3): 3R4F 27.9; A 25.6, B 27.0, C 19.7, D 23.8, E 26.7, F 27.3, G 27.6, H 32.1, I 22.5, J 16.9, K 24.5. Editors' count: per gram, 10 of the 11 brands below the reference, brand H above.",
           "qualifies", "PMC HTML full text, PMC5598218 (all sections and Tables 1 to 9; figures are not in the text)")],
   "Editor's full read: carbon monoxide per gram of tobacco, lower than the reference for 10 of 11 brands, added (new anchor, Table 3); the short answer says 'per cigarette'; the filters' factor of three and the authors' conclusion name their comparison (the research tobacco) and keep 'may'; the carbon monoxide card replaced by one on nicotine only."),
 "cl_gen_27_club": ("v65_w1207.json", {
   "statement": [("114 musicians with no recorded date of birth (10%) were left out;",
                  "114 musicians with no recorded date of birth (10%) were left out (likely less famous; if they were more likely to be alive, the musicians' death rate is too high, the authors note);")]},
   [anchor("wolkewitz_2011", "sc_wolkewitz_2011", "Discussion > Limitations, 2nd paragraph",
           "then our estimated musicians' death rate will be too high",
           "The 114 (10%) musicians with no recorded date of birth were likely less famous; the authors write that if they were more likely to be alive than the musicians with recorded dates, the estimated musicians' death rate would be too high.",
           "qualifies", "PMC HTML full text, PMC3243755 (all sections; the three figures are not in the text and were not read)")],
   "Editor's full read: the short answer and a card say the rate at 27 was about the same as at 25 and 32 (0.57 against 0.56 and 0.54, so not 'no higher'); the authors' note that the excluded musicians could make the death rate too high added to the limits (new anchor, Limitations, 2nd paragraph)."),
 "cl_alc_centenarians_drink": ("v65_w1207.json", {
   "statement": [("More than a third of the long-lived credited family history or good genes for their long life, and 14.7% credited less smoking and drinking.",
                  "Of the 293 who answered an open question, more than a third credited family history or good genes for their long life, and 14.7% credited less smoking and drinking.")],
   "plain": [("the same share as other Americans of their generation.", "about the same share as white Americans of their generation.")]},
   [], "Editor's full read: the reasons the long-lived gave are shares of the 293 who answered; the plain says 'about the same share' (23.9 against 22.4, 12.1 against 11.3) and names the comparison group as white Americans of their generation."),
}

# lines: file -> claim -> field -> whole new value, or for "how" a list of (index, old or None, new)
LINES = {
 "w1206_simple.json": {
   "cl_nic_polonium": {"how": [(1, "ordinary filters cut polonium by less than 5 in 100.", "ordinary filters cut polonium by less than 5 in 100 on average.")]},
   "cl_nic_quit_unaided": {"how": [(3, "and most used no help.", "and most unplanned quitters used no help.")]},
   "cl_nic_roll_your_own": {
     "short": "Not by its smoke: in a Spanish lab, 11 roll-your-own tobaccos gave about as much carbon monoxide per cigarette as a standard research tobacco, and more nicotine past the filter.",
     "how": [(2, "On average the filters caught about three times as much of the tar chemicals.", "On average the filters caught about three times as much of the tar chemicals as with the standard tobacco."),
             (3, None, "The authors conclude these tobaccos are not less hazardous than the research tobacco, and call the belief that fewer additives make them safer an error.")]}},
 "w1207_simple.json": {
   "cl_gen_27_club": {"short": "No special 27. Among 1,046 musicians with a UK number one album, the death rate at 27 was about the same as at 25 and 32."},
   "cl_alc_centenarians_drink": {"how": [(0, "with about 3,000 Americans", "with about 3,000 white Americans"),
                                         (2, "More than a third thought", "Of those who answered, more than a third thought")]}},
}

# cards: file -> page -> [(claim, old statement, new item or None to keep)]
TF = {
 "w1206_simple.json": {"nicotine": [
   ("cl_nic_polonium", "Tar is the only thing in cigarette smoke that causes cancer.",
    {"claim": "cl_nic_polonium", "statement": "An ordinary cigarette filter stops most of the radioactive polonium in tobacco smoke.", "answer": False,
     "why": "A review of earlier studies says ordinary filters cut polonium by less than 5 in 100 on average. The figure comes from a study the review cites."}),
   ("cl_nic_roll_your_own", "In a Spanish lab test, roll-your-own tobacco gave less carbon monoxide and less nicotine than a standard research tobacco.",
    {"claim": "cl_nic_roll_your_own", "statement": "In a Spanish lab test, smoke from roll-your-own tobacco carried less nicotine past the filter than a standard research tobacco.", "answer": False,
     "why": "Smoke from all 11 brands carried more, from about a tenth more to nearly twice as much per gram of tobacco. A machine did the smoking."})]},
 "w1207_simple.json": {"general": [
   ("cl_gen_27_club", "In a study of 1,046 musicians with a UK number one album, death rates at 27 were no higher than at 25 or 32.",
    {"claim": "cl_gen_27_club", "statement": "In a study of 1,046 musicians with a UK number one album, death rates at 27 were about the same as at 25 or 32.", "answer": True,
     "why": "Three died at 27 out of 522 at that age, a rate like those at 25 and 32. The study covers musicians famous in the UK only."})]},
}

ALLOWED = {"cl_nic_polonium", "cl_nic_quit_unaided", "cl_nic_roll_your_own", "cl_gen_27_club", "cl_alc_centenarians_drink"}
out = {}
for cid, (fn, fields, new, log) in C.items():
    assert cid in ALLOWED
    p = INC / fn; d = out.get(p) or json.load(open(p, encoding="utf-8")); out[p] = d
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, cl in LINES.items():
    p = H / fn; d = out.get(p) or json.load(open(p, encoding="utf-8")); out[p] = d
    for cid, fs in cl.items():
        assert cid in ALLOWED
        L = d["claims"][cid]
        for f, v in fs.items():
            if f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                L[f] = v

for fn, pages in TF.items():
    p = H / fn; d = out.get(p) or json.load(open(p, encoding="utf-8")); out[p] = d
    for page, items in pages.items():
        for cid, old, item in items:
            assert cid in ALLOWED
            hits = [k for k, x in enumerate(d["tf"][page]) if x["claim"] == cid and x["statement"] == old]
            if len(hits) != 1: sys.exit(f"card {cid} {old[:50]!r}: {len(hits)} matches")
            d["tf"][page][hits[0]] = item

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
