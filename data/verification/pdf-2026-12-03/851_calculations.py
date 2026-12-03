#!/usr/bin/env python3
"""Editors' calculations of claim writer 851 (round pdf-2026-12-03), from numbers printed in the papers.

Run: python3 -I data/verification/pdf-2026-12-03/851_calculations.py [--measure]
Every input is a number printed on the page named beside it, or a figure reading (Leung et al. 2017, Figure 1; van Amsterdam et
al. 2010, Figure 2). With --measure, the two figures are measured again from the senior author's PDFs (pdftoppm, Pillow and
SciPy needed; the PDFs are read, never copied, and the renderings go to a temporary folder that is deleted).
"""
import sys
from math import atanh, tanh, sqrt

PDFS = "/mnt/user-data/uploads/DrugEncyclopedia/PDFs/"


def fisher(r, n, z=1.96):
    a, se = atanh(r), 1 / sqrt(n - 3)
    return tanh(a - z * se), tanh(a + z * se)


print("== Leung et al. 2017 (cl_opi_porter_jick_letter), Figure 1, p. 2195: citations by year, total (affirmational) ==")
years = list(range(1981, 2018))
total = [1, 6, 6, 7, 11, 6, 9, 6, 22, 21, 20, 19, 21, 16, 17, 33, 32, 27, 29, 23, 29, 25, 20, 20, 22, 19, 25, 14, 13, 12, 15, 9, 12, 13, 14, 11, 3]
affirm = [0, 5, 5, 7, 9, 4, 8, 2, 20, 20, 16, 16, 19, 14, 15, 28, 25, 23, 23, 19, 25, 20, 12, 13, 14, 12, 12, 6, 9, 8, 9, 6, 5, 5, 4, 1, 0]
negat = [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 2, 2, 3, 1, 0, 1, 0, 2, 4, 2, 2, 0, 3]
print(f"  sums: total {sum(total)} (text 608), affirmational {sum(affirm)} (text 439), negational {sum(negat)}, other {sum(total) - sum(affirm) - sum(negat)}")
print(f"  shares of 608: affirmational {100 * 439 / 608:.1f}% (text 72.2%), hospital not noted {100 * 491 / 608:.1f}% (text 80.8%), negational {100 * 26 / 608:.1f}%, other {100 * 143 / 608:.1f}%")


def period(a, b):
    i, j = years.index(a), years.index(b) + 1
    return sum(total[i:j]), sum(affirm[i:j])


for a, b in [(1981, 1988), (1989, 1995), (1981, 1995), (1996, 2001), (2002, 2007), (1996, 2007), (2008, 2017)]:
    t, f = period(a, b)
    print(f"  {a}-{b}: {t} citations, {f} affirmational ({100 * f / t:.1f}%)")
print(f"  1988: {total[years.index(1988)]}; 1989: {total[years.index(1989)]} (OxyContin came on the market in 1995, text p. 2194)")

print("\n== Best & Horiuchi 1985 (cl_gen_halloween_candy) ==")
table1 = {1958: 0, 1959: 1, 1960: 0, 1961: 0, 1962: 1, 1963: 1, 1964: 3, 1965: 1, 1966: 5, 1967: 4, 1968: 3, 1969: 7, 1970: 10, 1971: 14,
          1972: 1, 1973: 4, 1974: 1, 1975: 2, 1976: 2, 1977: 0, 1978: 0, 1979: 3, 1980: 0, 1981: 0, 1982: 12, 1983: 1, 1984: 0}  # Table 1, p. 490
print(f"  Table 1 sum {sum(table1.values())} (text 76); 1958-1966 {sum(v for k, v in table1.items() if k <= 1966)} and 1967-1984 "
      f"{sum(v for k, v in table1.items() if k >= 1967)} (footnote 8, p. 493: 12 and 64); 1969-1971 {table1[1969] + table1[1970] + table1[1971]} (text 31)")
print(f"  injuries 20 of 76 = {100 * 20 / 76:.1f}%; no injury 56 of 76 = {100 * 56 / 76:.1f}% (text: three-quarters, p. 491)")

print("\n== Anderson 2010 (cl_gen_scare_campaigns), 95% intervals as estimate +/- 1.96 SE, percentage points ==")
for label, b, se, page in [
    ("first difference with controls (Table 3, col. 2)", -0.041, 0.003, "p. 738"),
    ("first difference with a linear trend (Table 3, col. 3)", -0.009, 0.006, "p. 738"),
    ("difference-in-differences, no trends (Table 3, col. 4)", -0.015, 0.004, "p. 738"),
    ("difference-in-differences, state trends (Table 3, col. 5)", 0.005, 0.008, "p. 738"),
    ("North Dakota and Wyoming as controls (text)", -0.008, 0.009, "p. 740"),
    ("nonwhite students (Table 5)", 0.010, 0.003, "p. 739"),
    ("students under 17 (Table 5)", 0.011, 0.005, "p. 739"),
]:
    print(f"  {label}: {100 * b:+.1f} ({100 * (b - 1.96 * se):+.1f} to {100 * (b + 1.96 * se):+.1f}) [{page}]")
print(f"  4.1 points of the pre-campaign mean 10.7% = {100 * 0.041 / 0.107:.0f}% (text: about 38%); 1.5 points = {100 * 0.015 / 0.107:.0f}% (text: roughly 14%)")

print("\n== Werb et al. 2011 (cl_gen_scare_campaigns), Figure 2, p. 838: an interval the samples allow ==")
p1, p2, n = 0.242, 0.330, 1550
d, se = p1 - p2, sqrt(p1 * (1 - p1) / n + p2 * (1 - p2) / n)
print(f"  Palmgreen 2002, high sensation seekers, Knox: {100 * d:.1f} points, 95% CI {100 * (d - 1.96 * se):.1f} to {100 * (d + 1.96 * se):.1f} (printed -8.9 to -8.2)")

print("\n== van Amsterdam et al. 2010 (cl_gen_harm_ranking), Table 1, p. 204 ==")
names = ["crack cocaine", "heroin", "tobacco", "alcohol", "methamphetamine", "cocaine", "methadone", "amphetamine", "GHB", "benzodiazepines",
         "buprenorphine", "cannabis", "ketamine", "ecstasy", "methylphenidate", "anabolic steroids", "khat", "LSD", "magic mushrooms"]
ind = [2.63, 2.53, 2.20, 2.16, 2.06, 2.06, 1.94, 1.84, 1.53, 1.33, 1.31, 1.19, 1.07, 1.06, 0.85, 0.78, 0.66, 0.65, 0.40]
pop = [2.41, 2.30, 2.27, 2.36, 1.67, 1.93, 1.68, 1.64, 1.32, 1.36, 1.00, 1.26, 0.82, 1.03, 0.69, 0.67, 0.52, 0.46, 0.31]
phys = [2.51, 2.20, 1.71, 2.18, 2.11, 2.00, 1.68, 1.80, 1.32, 0.87, 0.99, 1.18, 1.24, 1.34, 0.88, 0.84, 0.67, 1.08, 0.51]
dep = [2.82, 2.89, 2.82, 2.13, 2.24, 2.13, 2.68, 1.95, 1.71, 1.89, 1.71, 1.13, 0.84, 0.61, 0.86, 0.71, 0.76, 0.03, 0.03]
si = [2.55, 2.50, 2.06, 2.16, 1.84, 2.05, 1.42, 1.76, 1.55, 1.24, 1.24, 1.26, 1.13, 1.24, 0.81, 0.79, 0.55, 0.84, 0.66]
sp = [1.89, 1.78, 2.28, 2.76, 0.56, 1.66, 0.68, 1.18, 0.92, 1.32, 0.29, 1.47, 0.39, 1.13, 0.33, 0.45, 0.13, 0.26, 0.39]
for k, nm in enumerate(names):
    ci, cp = (phys[k] + dep[k] + si[k]) / 3, (phys[k] + dep[k] + sp[k]) / 3
    # the parts are printed to 2 decimals, so their mean can sit up to 0.005 from the true mean; printed means are rounded too
    if abs(ci - ind[k]) > 0.0105 or abs(cp - pop[k]) > 0.0105:
        print(f"  {nm}: means from the printed parts {ci:.3f} and {cp:.3f}, printed {ind[k]} and {pop[k]}")
m_i, m_p = sum(ind) / 19, sum(pop) / 19
r = sum((a - m_i) * (b - m_p) for a, b in zip(ind, pop)) / sqrt(sum((a - m_i) ** 2 for a in ind) * sum((b - m_p) ** 2 for b in pop))
print(f"  individual against population means: Pearson {r:.3f} (paper 0.98)")
print("  population order: " + ", ".join(f"{nm} {v}" for v, nm in sorted(zip(pop, names), reverse=True)))
sd = sqrt(sum((a - m_i) ** 2 for a in ind) / 18)
print(f"  all 19 individual means: mean {m_i:.3f}, SD {sd:.3f} (text: 1.49 +/- 0.68 for the Dutch panel)")
lo, hi = fisher(0.87, 16)
print(f"  Dutch against British, r = 0.87 over 16 drugs: 95% CI {lo:.2f} to {hi:.2f} (Fisher z)")
print("  Figure 2, p. 205, editors' reading at 300 dpi (British minus Dutch): LSD about +0.71 (text +0.55), ketamine about +0.64 (text +0.47); "
      "benzodiazepines +0.35, cannabis +0.30; tobacco -0.36, GHB and amphetamine -0.27, alcohol -0.07 (text +0.35, +0.26, +0.26, +0.06 Dutch higher)")


def measure():
    import os, subprocess, tempfile
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    with tempfile.TemporaryDirectory() as tmp:
        # Leung Figure 1: axis 0 at y 1260.5 and 35 at y 293.5 on the 300-dpi rendering of PDF page 2
        subprocess.run(["pdftoppm", "-r", "300", "-f", "2", "-l", "2", "-png", PDFS + "Prescription-opioids/leung_2017_NEJMc1700150.pdf",
                        os.path.join(tmp, "leung")], check=True)
        im = Image.open(os.path.join(tmp, "leung-2.png")).convert("RGB"); px = im.load()
        zero, unit = 1260.5, (1260.5 - 293.5) / 35
        y = int(zero - 6); bars, inbar = [], False
        for x in range(400, 1920):
            c = px[x, y]; nonwhite = not (c[0] > 240 and c[1] > 240 and c[2] > 240)
            if nonwhite and not inbar: start, inbar = x, True
            if not nonwhite and inbar: bars.append((start, x - 1)); inbar = False
        bars = [b for b in bars if b[1] - b[0] > 10]
        tot = aff = 0
        for (a, b), yr in zip(bars, years):
            xc = (a + b) // 2
            top = next(yy + 1 for yy in range(int(zero) - 3, 250, -1) if all(v > 240 for v in px[xc, yy]) and all(v > 240 for v in px[a + 6, yy]))
            t = round((zero - top) / unit); f = round(sum(1 for yy in range(top, int(zero)) if sum(px[xc, yy]) < 330) / unit - 0.07)
            tot += t; aff += f
            print(f"  Leung {yr}: {t} ({f})")
        print(f"  Leung measured sums: {tot} ({aff})")
        # van Amsterdam Figure 2: axes at x 386 (0) and y 862 (0); 1.0 = 259.8 px across and 160.67 px up, PDF page 4 at 300 dpi
        subprocess.run(["pdftoppm", "-r", "300", "-f", "4", "-l", "4", "-png", PDFS + "General/vanamsterdam_2010_000317249.pdf",
                        os.path.join(tmp, "va")], check=True)
        g = np.array(Image.open(os.path.join(tmp, "va-4.png")).convert("L"))
        lab, n = ndimage.label(g[360:860, 390:1180] < 100)
        for i, sl in enumerate(ndimage.find_objects(lab)):
            area = (lab[sl] == i + 1).sum(); h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
            if area > 200 and 10 <= h <= 40 and 10 <= w <= 45:
                cx = (sl[1].start + sl[1].stop) / 2 + 390; cy = (sl[0].start + sl[0].stop) / 2 + 360
                xd, yb = (cx - 386) / 259.8, (862 - cy) / 160.67
                print(f"  van Amsterdam point: Dutch {xd:.2f}, British {yb:.2f}, difference {yb - xd:+.2f}")


if "--measure" in sys.argv:
    print("\n== Figures measured again from the PDFs ==")
    measure()
