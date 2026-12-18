#!/usr/bin/env python3
"""Writer 1451, fix pass after checker 1461 (batch h32). Run from the repository root.
1. Patch for cl_ghb_drink_spiking in data/claims/ghb-gbl.json (applied with scripts/claim_patch.py).
2. Wording fixes in the staged bar answer (data/claims/_incoming/v65_w1451.json).
3. Lines: five how-points merged to four; the removed benzodiazepines card replaced."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"

patch = [{
    "claim": "cl_ghb_drink_spiking",
    "expect": {"version": "0.6.1"},
    "replace": [
        ["statement", "could also have been added to their drink; on the other hand, some people may not have wanted to say which drugs they had taken.",
         "could also have been added to their drink."],
        ["statement", "In 1,014 cases of claimed drug-facilitated sexual assault", "In 1,014 cases of reported drug-facilitated sexual assault"],
        ["statement", "and 35 in 100 still believed they had been spiked whatever the results.", "and 35 in 100 still believed they had been spiked."],
        ["population", "1,014 complainants of claimed drug-facilitated sexual assault", "1,014 people reporting drug-facilitated sexual assault"],
        ["plain", "and 6 were sent to hospital for further treatment of poisoning.",
         "and 6 were sent to hospital for further treatment of poisoning; that study left out people who had been sexually assaulted, and its authors think spiking was probably undercounted, since some drugs were not tested for."],
    ],
    "bump": "patch",
    "change": "Fix pass after checker 1461 (writer 1451): the clause on people not wanting to say which drugs they took dropped (its words were cut from the anchor); 'claimed' and 'whatever the results' made neutral; the plain text keeps the Oslo study's exclusion of sexual assault and its authors' view that spiking was probably undercounted.",
}]
(ROOT / "data/claims/_incoming/patch_v65_w1451_fix.json").write_text(json.dumps(patch, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# 2. the staged bar answer
p = ROOT / "data/claims/_incoming/v65_w1451.json"
cs = json.load(open(p, encoding="utf-8"))
for c in cs:
    if c["id"] != "cl_alc_bar_serves_drunk":
        continue
    rep = [
        ("statement", "The actors' notes say staff often saw the drunkenness and served anyway, most sales came without hesitation,",
         "The actors' notes suggest staff often saw the drunkenness and served anyway; most sales came without hesitation,"),
        ("plain", "In one English city, mostly not.", "In one English city, mostly they didn't."),
        ("plain", "Even the best-run bars served two in three times, staff often saw the signs and served anyway, and almost 1 in 5 times they offered a double.",
         "Even bars with none of ten signs of a poorly run venue served two in three times; the actors' notes suggest staff often saw the signs and served anyway, and in almost 1 in 5 sales they tried to sell a double."),
    ]
    for f, a, b in rep:
        if c[f].count(a) != 1:
            sys.exit(f"not found once in {f}: {a[:50]}")
        c[f] = c[f].replace(a, b)
    v = c["version"].split(".")
    c["version"] = f"{v[0]}.{v[1]}.{int(v[2]) + 1}"
    c["changelog"].append({"version": c["version"], "date": D, "change": "Fix pass after checker 1461 (writer 1451): 'actors' notes suggest' kept for what staff saw; 'best-run' replaced by 'none of ten signs of a poorly run venue'; the double offered in 18 in 100 sales, not attempts."})
p.write_text(json.dumps(cs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# 3. lines and cards
sp = ROOT / "data/verification/v65/h32/w1451_simple.json"
s = json.load(open(sp, encoding="utf-8"))
g = s["claims"]["cl_ghb_drink_spiking"]
g["how"] = [
    "In Oslo (a study that left out people who had been sexually assaulted), unreported drugs included clonazepam, MDMA and amphetamine; 6 of the 100 were sent to hospital.",
    "Alcohol turned up in 69 of the 100; the authors could not tell whether some was added to drinks or taken knowingly.",
    "A 2010 review of studies of people reporting sexual assault found GHB in under 5 in 100 samples, alcohol in about 4 in 10.",
    "In Perth, researchers judged 9 of 97 suspected drink spikings plausible, 5 involving alcohol; this rested on people's own accounts, so it cannot show the others were not spiked.",
]
g["how_src"] = [["dalaker_2024"], ["dalaker_2024"], ["nemeth_2010"], ["quigley_2009"]]
s["tf"]["benzodiazepines"].insert(0, {
    "claim": "cl_ghb_drink_spiking",
    "statement": "In an Oslo study of feared drink spiking, the benzodiazepine clonazepam was among the drugs counted as possible spiking.",
    "answer": True,
    "why": "It was found in 3 of 100 people who had not reported taking it. The authors count such drugs as possibly used to spike a drink.",
})
sp.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("fix files written")
