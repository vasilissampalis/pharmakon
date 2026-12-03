#!/usr/bin/env python3
"""Editors' calculations of first reader 837 (round pdf-2026-12-03b), from numbers printed in the papers.

Run: python3 -I data/verification/pdf-2026-12-03b/837_calculations.py
Every input is a number printed on the page named beside it; nothing here comes from outside the four PDFs.
"""
from math import sqrt
from statistics import median


def wilson(k, n, z=1.96):
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return 100 * (centre - half), 100 * (centre + half)


def pct(k, n):
    return 100 * k / n


print("== Shewan & Dalgarno 2005 (sc_shewan_2005) ==")
for label, k, n, page in [
    ("entered specialist treatment by follow-up", 6, 85, "p. 42"),
    ("serious breathing difficulty involving heroin between interviews", 4, 85, "p. 41"),
    ("not used heroin between interviews", 17, 85, "p. 39"),
    ("'might' use heroin again (printed 15%)", 15, 85, "p. 39"),
    ("non-opiate drugs named as a factor in health problems (printed 20%)", 24, 126, "p. 40"),
    ("regular exercise at Phase 1 (printed 69%)", 85, 126, "p. 40"),
    ("very good or good self-rated health (9 + 57 of 119)", 66, 119, "p. 40"),
    ("ever drug-related health problem", 38, 126, "p. 39"),
    ("heavy group share of the 123 grouped", 29, 123, "p. 42"),
    ("moderate-heavy and heavy groups (25 + 29 of 123)", 54, 123, "p. 42"),
    ("followed up", 85, 126, "p. 36"),
]:
    lo, hi = wilson(k, n)
    print(f"  {label}: {k}/{n} = {pct(k, n):.1f}% (Wilson 95% {lo:.1f}% to {hi:.1f}%) [{page}]")
print("  Table 3 'use now' counts 52+28+28+8 =", 52 + 28 + 28 + 8, "against the printed denominator 115 [p. 39]")
print("  Table 3 'use heaviest' counts 46+14+53+0 =", 46 + 14 + 53 + 0, "(first row over 113, the others over 112) [p. 39]")
print("  Table 3 'use typically' counts 64+24+24+0 =", 64 + 24 + 24 + 0, "; 'use lightest' 51+38+10+11 =", 51 + 38 + 10 + 11, "[p. 39]")
print("  Groups 35+34+25+29 =", 35 + 34 + 25 + 29, "= 126 - 2 never used heroin - 1 missing [p. 42, footnote 5]")
print("  Phase 1 regression: adjusted r2 .564 + .005 =", round(.564 + .005, 3), "against the stated 61.4%; .564 + .05 =", round(.564 + .05, 3), "[p. 44]")
print("  Follow-up regression: .577 + .099 + .024 =", round(.577 + .099 + .024, 3), "against the stated 70.0% [p. 44]")
print("  Heavy group mean 536.3 days in 2 years =", round(536.3 / 730 * 100, 1), "% of days; light group mean 13.1 days in 2 years [p. 42]")
print("  SDS group means: heavy - light =", round(8.9 - 1.8, 1), "(printed 7.1); moderate-heavy - light =", round(5.8 - 1.8, 1), "(printed 4.1) [p. 43]")

print("\n== Werb et al. 2011 (sc_werb_2011) ==")
rct_n = [207, 3608, 338, 418, 535, 229, 65, 28]  # Table 1, p. 836 (Wagner and Sundar's two trials as two samples)
print("  RCT samples sum =", sum(rct_n), "(abstract: 5428) [Table 1, p. 836]")
s = sorted(rct_n)
print("  RCT samples sorted", s, "median =", median(s), "(printed 284; IQR printed 47-80) [p. 835]")
q1 = median(s[:4]); q3 = median(s[4:])
print(f"  quartiles as medians of lower and upper halves: Q1 = {q1}, Q3 = {q3}")
obs_all = [3174, 3197, 3142, 1490, 4795, 4803]  # Table 1, p. 836 (Pennay post-test sample)
print("  observational samples sum (all six, Pennay post-test) =", sum(obs_all), "; without Palmgreen 2002 Knox (3197) =", sum(obs_all) - 3197, "(abstract: 17 404)")
print("  observational samples median =", median(sorted(obs_all)), "(printed 3186) [p. 836]")
print("  Figure 1 participants: PSA", 71 + 68 + 278 + 107 + 36 + 14, "control", 71 + 68 + 143 + 119 + 29 + 14, "(printed 574 and 444) [p. 837]")


def diff_ci(p1, n1, p2, n2, z=1.96):
    d = p1 - p2
    se = sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return 100 * d, 100 * (d - z * se), 100 * (d + z * se)


for label, p1, n1, p2, n2, printed in [
    ("Palmgreen 2002 HSS Knox", .242, 1550, .330, 1550, "-8.8% (-8.9% to -8.2%)"),
    ("Palmgreen 2007 HSS", .123, 4912, .188, 4912, "-6.5% (-6.53% to -6.50%)"),
    ("Pennay 2006", .140, 1490, .170, 1400, "3.0% (2.1% to 3.9%)"),
    ("Orwin 2004", .082, 3298, .078, 3142, "0.4% (3.8% to 4.2%)"),
]:
    d, lo, hi = diff_ci(p1, n1, p2, n2)
    print(f"  {label}: difference {d:.1f} points, 95% CI {lo:.1f} to {hi:.1f} (independent samples); printed {printed} [Figure 2, p. 838]")

print("\n== Anderson 2010 (sc_anderson_2010) ==")
for label, b, se, page in [
    ("first difference with linear trend (Table 3, col. 3)", -0.009, 0.006, "p. 738"),
    ("difference-in-differences baseline (Table 3, col. 4)", -0.015, 0.004, "p. 738"),
    ("difference-in-differences with state trends (Table 3, col. 5)", 0.005, 0.008, "p. 738"),
    ("North Dakota and Wyoming comparison (text)", -0.008, 0.009, "p. 740"),
    ("nonwhite youths (Table 5)", 0.010, 0.003, "p. 739"),
    ("youths under 17 (Table 5)", 0.011, 0.005, "p. 739"),
]:
    print(f"  {label}: {100 * b:.1f} points, 95% CI {100 * (b - 1.96 * se):.1f} to {100 * (b + 1.96 * se):.1f} [{page}]")
for label, b, se in [("TEDS 15-17", 0.040, 0.228), ("TEDS 18-20", -0.141, 0.235), ("TEDS 21-29", -0.102, 0.235)]:
    from math import exp
    lo, hi = b - 1.96 * se, b + 1.96 * se
    print(f"  {label}: log coefficient {b} (95% {lo:.2f} to {hi:.2f}); as a ratio {exp(lo):.2f} to {exp(hi):.2f} [Table 8, p. 741]")
print("  Montana pre-campaign mean 0.107: 1.5-point DD = ", round(0.015 / 0.107 * 100, 1), "% (printed roughly 14%); 4.1-point FD =", round(0.041 / 0.107 * 100, 1), "% (printed 38%) [pp. 736-737]")
print("  Relative fall pre to post: Montana", round((0.107 - 0.042) / 0.107 * 100), "%, North Dakota", round((0.084 - 0.037) / 0.084 * 100), "%, Wyoming", round((0.107 - 0.056) / 0.107 * 100), "%, national (to 2007)", round((0.072 - 0.044) / 0.072 * 100), "% [Table 1, p. 735]")
mt_n = [2881, 2835, 2706, 2947, 3864, 1786]
nat_n = [15076, 13075, 14947, 13498, 13568]
print("  Table 1 respondents: Montana", sum(mt_n), "(regression N 13,832);", "national", sum(nat_n), "(regression N 61,133) [pp. 735, 737]")
