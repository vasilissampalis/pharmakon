#!/usr/bin/env python3
"""Editors' calculations of claim writer 855 (round pdf-2026-12-03), from numbers printed in the papers.

Run: python3 -I data/verification/pdf-2026-12-03/855_calculations.py
Every input is a number printed on the page named beside it; nothing here comes from outside the five PDFs
(Johansen & Krebs 2015; Hendricks et al. 2015; Carbonaro et al. 2016; Muthukumaraswamy et al. 2021; Cole 2014).
"""


def pct(k, n):
    return 100 * k / n


print("== Johansen & Krebs 2015 (sc_johansen_2015): unadjusted, UNWEIGHTED rates (the paper prints none) ==")
used, never = 19299, 115796  # Table 1, Total row, N columns (p. 273)
rows = [  # Table 3, N columns (p. 274): people with each past-year indicator
    ("serious psychological distress (K6)", 4165, 15525),
    ("inpatient treatment", 694, 1349),
    ("outpatient treatment", 3108, 8343),
    ("psychiatric medication", 3472, 11282),
    ("needed but did not receive treatment", 2534, 6990),
    ("thought about killing self", 1748, 5533),
    ("planned to kill self", 527, 1654),
    ("attempted to kill self", 266, 904),
    ("symptoms of a major depressive episode", 2446, 8178),
    ("diagnosis of depression", 2352, 7648),
    ("diagnosis of an anxiety disorder", 2095, 5747),
]
ratios = []
for label, a, b in rows:
    r = pct(a, used) / pct(b, never)
    ratios.append(r)
    print(f"  {label}: {pct(a, used):.1f}% against {pct(b, never):.1f}%  ratio {r:.2f}")
print(f"  range of ratios: {min(ratios):.2f} to {max(ratios):.2f}  (claim: 1.6 to 3.1 times)")
print(f"  aged 18-25, unweighted: {pct(8609, used):.1f}% and {pct(58284, never):.1f}% (weighted 13.8% and 14.9%, Table 1)")
print(f"  editors' check: 19,299 + 115,796 = {used + never} (printed sample 135,095)")
print("  Table 4 (p. 275): 11 indicators x 5 columns =", 11 * 5, "estimates; p < 0.05: LSD 1 + psilocybin 4 + mescaline/peyote 2"
      " + peyote 1 + past-year LSD 3 =", 1 + 4 + 2 + 1 + 3, "(10 lower, 1 higher)")
print("  Table 5 (p. 275): 9 stratified associations listed; the text (p. 272) says eight")

print("\n== Hendricks et al. 2015 (sc_hendricks_2015) ==")
print(f"  comparison group: 191,382 - 27,235 = {191382 - 27235} (PDF p. 3)")
print(f"  psychedelic group with no other illicit drug: 240 of 27,235 = {pct(240, 27235):.1f}% unweighted (printed 0.9% weighted, PDF p. 5)")
print(f"  comparison group with no illicit drug: 85,601 of 164,147 = {pct(85601, 164147):.1f}% unweighted (printed 58.2% weighted)")

print("\n== Overlap of survey years (count overlapping samples once) ==")
print("  Krebs & Johansen 2013: NSDUH 2001-2004 (half of 2004 left out); Johansen & Krebs 2015: 2008-2011 (half of 2008 left out), p. 271;")
print("  Hendricks et al. 2015: 2008-2012 (all of 2008), PDF p. 3. So 2013 shares no year with the 2015 papers; the two 2015 papers share 2008-2011.")

print("\n== Carbonaro et al. 2016 (sc_carbonaro_2016): shares turned into approximate counts ==")
for label, p, n, page in [
    ("put self or others at risk of physical harm", 10.7, 1993, "p. 1274"),
    ("physically aggressive or violent", 2.6, 1993, "p. 1274"),
    ("help at a hospital or emergency department", 2.7, 1993, "p. 1274"),
    ("benefited from the challenging parts", 84, 1993, "p. 1271"),
    ("well-being or life satisfaction increased", 76, 1993, "p. 1271"),
    ("well-being decreased", 8, 1993, "p. 1271"),
    ("symptoms lasting a week or longer, attributed (of 1,339)", 24, 1339, "p. 1274"),
    ("symptoms lasting 12 months or longer (of 1,339)", 10, 1339, "p. 1274"),
    ("sought professional treatment afterwards (of 1,339)", 7.6, 1339, "p. 1274"),
    ("all four laboratory-like conditions", 2.1, 1993, "p. 1277"),
]:
    print(f"  {label}: {p}% of {n} = about {p * n / 100:.0f} people [{page}]")
print(f"  28 with no earlier symptoms or treatment: 28/1339 = {pct(28, 1339):.1f}% (printed 2.1%) [p. 1274]")
print(f"  eligible starters: 5850 - 1074 = {5850 - 1074}; analysed 1993/4776 = {pct(1993, 4776):.1f}%; "
      f"did not complete 2691/4776 = {pct(2691, 4776):.1f}% [p. 1270]")
print(f"  three psychosis cases: 3/1993 = {pct(3, 1993):.2f}% (not an incidence) [p. 1275]")

print("\n== Muthukumaraswamy et al. 2021 (sc_muthukumaraswamy_2021) ==")
ket = ["Arabzadeh", "Berman", "Burger", "Canuso", "Cao", "Chen", "Daly", "Diazgranados", "Domany", "Downey", "Fava",
       "Fedgchin", "Grunebaum", "Hu", "Ionescu 2019", "Ionescu 2020", "Jafarinia", "Lai", "Lapidus", "Li", "Loo",
       "Murrough 2013", "Murrough 2015", "Nugent", "Phillips", "Popova", "Singh", "Sumner", "Xu", "Zarate"]  # Table 2, PDF pp. 33-35
classic_rct = ["Gasser", "Grob", "Griffiths 2016", "Moreno", "Palhano-Fontes", "Ross"]  # Table 3, PDF p. 36
open_label = ["Bogenschutz", "Carhart-Harris 2016", "Davis", "Johnson 2014", "Osorio", "Sanches", "Thomas"]  # Table 4, PDF p. 37
print(f"  trials: ketamine {len(ket)}, classic-psychedelic RCTs {len(classic_rct)}, open-label {len(open_label)}, "
      f"total {len(ket) + len(classic_rct) + len(open_label)} (printed 43)")
ket_masking = ["Berman (in-text: unsuccessful)", "Fava (numbers)", "Grunebaum (numbers; maintained)",
               "Jafarinia (no results reported)", "Sumner (numbers)"]
classic_masking = ["Gasser (participants and raters)", "Grob (unmasking; no results)", "Palhano-Fontes (participants only)",
                   "Ross (raters only)", "Griffiths 2016 (raters only; some trial-design masking maintained)"]
n_rct = len(ket) + len(classic_rct)
print(f"  randomized trials with any masking check: {len(ket_masking)} + {len(classic_masking)} = "
      f"{len(ket_masking) + len(classic_masking)} of {n_rct}")
print(f"  authors' own trial: 24/27 = {pct(24, 27):.1f}% (printed 88%; Table 2 prints participants 86, raters 88)")
drop_small, drop_all = 21.4 - 10.7, 21.4 - 7.4
print(f"  open-label psilocybin: fall after first dose {drop_small:.1f} of {drop_all:.1f} = {pct(drop_small, drop_all):.0f}% (printed 76%)")
print(f"  ayahuasca trial, placebo group 66% of 15 = {0.66 * 15:.1f} people (10 of 15 is {pct(10, 15):.1f}%)")

print("\n== Cole 2014 (sc_cole_2014) ==")
print(f"  hair tests: 59/100 = 59%; 99/154 = {pct(99, 154):.1f}% [p. 50]")
print(f"  UK seized tablets, mean MDMA 102 mg (1991, n=36) to 66 mg (2005, n=203): fall of {pct(102 - 66, 102):.0f}% [Table 1, p. 47]")
print(f"  Severity of Dependence Scale above 4: 15% of 1,106 = about {0.15 * 1106:.0f} people [p. 52]")
print(f"  Winstock purchase-for-a-friend: 1,039/1,106 = {pct(1039, 1106):.1f}% (printed 90%) [p. 47]")
