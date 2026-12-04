#!/usr/bin/env python3
"""First reader 892 (round pdf-2026-12-03d): the editors' calculations behind sc_mccabe_2008, sc_racine_2005 and
sc_button_2013 (sc_farah_2013 needed none).

Arithmetic on numbers printed in the papers and on bar heights measured in pixels on 300-dpi crops of the rendered
pages (the pixel rows are recorded below as data; no file is read). Needs scipy. Run: python3 -I 892_calculations.py

McCabe & Castel (2008), Cognition 107, 343-352
  - p-values implied by the printed F and t (the paper gives only "p < .05");
  - the omnibus F printed as F(1, 155) for a three-level within-person factor, against F(2, 310);
  - the values printed as "MSE" tested against the effect mean squares computed from the printed means;
  - standardized effects and the effect each experiment could detect with 80% power;
  - Figs. 1b, 2b and 3 read from pixel rows (tick rows and bar tops, page rendered at 300 dpi).
Racine, Bar-Ilan & Illes (2005), Nat Rev Neurosci 6, 159-164
  - Fig. 1 bar heights in articles per year, against the 132 articles of the sample;
  - every printed percentage checked for an integer count out of 132 (or 79 general-source articles).
Button et al. (2013), Nat Rev Neurosci 14, 365-376
  - Table 2 (animals needed and detectable effects) recomputed for a two-group t-test;
  - the Fig. 3 legend counts recomputed from the 49 median powers of Table 1, and the k column summed;
  - Fig. 5 arrows read from pixel rows.
"""
import math
import statistics
from scipy import stats, optimize


def f_p(F, d1, d2):
    return stats.f.sf(F, d1, d2)


def t_two_tailed(t, df):
    return 2 * stats.t.sf(abs(t), df)


def paired_power(dz, n, a=.05):
    df = n - 1
    nc = dz * math.sqrt(n)
    t = stats.t.ppf(1 - a / 2, df)
    return stats.nct.sf(t, df, nc) + stats.nct.cdf(-t, df, nc)


def two_group_power(d, n1, n2, a=.05):
    df = n1 + n2 - 2
    nc = d * math.sqrt(n1 * n2 / (n1 + n2))
    t = stats.t.ppf(1 - a / 2, df)
    return stats.nct.sf(t, df, nc) + stats.nct.cdf(-t, df, nc)


def solve(fn, lo, hi):
    return optimize.brentq(fn, lo, hi)


def from_pixels(y, ticks):
    """ticks: list of (pixel_row, value); linear interpolation between the outermost ticks."""
    (y0, v0), (y1, v1) = ticks[0], ticks[-1]
    return v0 + (y - y0) * (v1 - v0) / (y1 - y0)


print("=" * 100)
print("McCabe & Castel (2008)")
print("-- implied p-values (printed F or t; the paper gives only p < .05)")
for label, F, d1, d2 in [("Exp 1 omnibus, writing, as printed", 3.68, 1, 155),
                         ("Exp 1 omnibus, writing, with df (2, 310)", 3.68, 2, 310),
                         ("Exp 1 omnibus, reasoning, as printed", 4.09, 1, 155),
                         ("Exp 1 omnibus, reasoning, with df (2, 310)", 4.09, 2, 310),
                         ("Exp 1 writing, brain image vs no image", 5.82, 1, 155),
                         ("Exp 1 writing, bar graph vs no image", 3.92, 1, 155),
                         ("Exp 1 reasoning, brain image vs no image", 5.87, 1, 155),
                         ("Exp 1 reasoning, brain image vs bar graph", 8.38, 1, 155),
                         ("Exp 3 conclusion, brain image", 4.60, 1, 104),
                         ("Exp 3 conclusion, criticism", 1.63, 1, 104),
                         ("Exp 3 title, criticism", 7.21, 1, 104)]:
    print(f"  {label}: F({d1}, {d2}) = {F} -> p = {f_p(F, d1, d2):.4f}")
print(f"  Exp 2 brain image vs map: t(127) = 1.85 -> two-tailed p = {t_two_tailed(1.85, 127):.4f}, "
      f"one-tailed p = {stats.t.sf(1.85, 127):.4f}")

print("-- are the printed 'MSE' values effect mean squares? (within person: MS = n*diff^2/2; between person with two"
      " groups of 54 assumed: MS = 27*diff^2)")
for label, printed_ms, ms_from_means in [
        ("Exp 1 writing, brain image vs no image (2.92 vs 2.77, n = 156)", 1.82, 156 * (2.92 - 2.77) ** 2 / 2),
        ("Exp 1 writing, bar graph vs no image (2.90 vs 2.77, n = 156)", 1.28, 156 * (2.90 - 2.77) ** 2 / 2),
        ("Exp 3 title, criticism (2.41 vs 2.07, N = 108)", 3.05, 27 * (2.41 - 2.07) ** 2)]:
    print(f"  {label}: printed {printed_ms}, effect mean square from the printed means {ms_from_means:.2f}")
for label, ms, n in [("Exp 1 reasoning, brain image vs no image", 1.70, 156),
                     ("Exp 1 reasoning, brain image vs bar graph", 1.85, 156)]:
    print(f"  {label}: printed 'MSE' {ms} implies a mean difference of {math.sqrt(2 * ms / n):.3f} points")
print(f"  Exp 3 conclusion, brain image: printed 'MSE' 1.90 implies a difference of {math.sqrt(1.90 / 27):.3f} points")
print("  implied error mean squares (printed 'MSE' / F):",
      [round(a / b, 3) for a, b in [(1.82, 5.82), (1.28, 3.92), (1.70, 5.87), (1.85, 8.38), (1.90, 4.60),
                                    (0.67, 1.63), (3.05, 7.21)]])

print("-- standardized effects (dz = sqrt(F/n) for a 1-df within-person contrast; dz = t/sqrt(n); d = 2*sqrt(F/df))")
for label, dz, n in [("Exp 1 reasoning, brain image vs no image", math.sqrt(5.87 / 156), 156),
                     ("Exp 1 reasoning, brain image vs bar graph", math.sqrt(8.38 / 156), 156),
                     ("Exp 2 brain image vs map", 1.85 / math.sqrt(128), 128)]:
    se = math.sqrt(1 / n + dz * dz / (2 * n))
    print(f"  {label}: dz = {dz:.3f} (approx. 95% CI {dz - 1.96 * se:.2f} to {dz + 1.96 * se:.2f})")
d3 = 2 * math.sqrt(4.60 / 104)
se3 = math.sqrt(2 / 54 + d3 * d3 / (2 * 108))
print(f"  Exp 3 conclusion, brain image: d = {d3:.3f} (approx. 95% CI {d3 - 1.96 * se3:.2f} to {d3 + 1.96 * se3:.2f};"
      " groups of 54 assumed)")

print("-- smallest effect detectable with 80% power, two-tailed alpha .05")
print(f"  Exp 1, n = 156 within person: dz = {solve(lambda d: paired_power(d, 156) - .8, .01, .6):.3f}")
print(f"  Exp 2, n = 128 within person: dz = {solve(lambda d: paired_power(d, 128) - .8, .01, .6):.3f}")
print(f"  Exp 3, 54 against 54: d = {solve(lambda d: two_group_power(d, 54, 54) - .8, .01, 1.2):.3f}")
print(f"  Exp 2 power for its own observed dz {1.85 / math.sqrt(128):.3f}: {paired_power(1.85 / math.sqrt(128), 128):.2f}")

print("-- figures read from pixel rows (300-dpi crops; tick rows, then bar tops and error-bar tops)")
fig1b = [(23.0, 3.00), (587.5, 2.50)]          # tick rows 23 (3.00) ... 587.5 (2.50)
for name, top, err in [("no image", 327.5, 268.0), ("bar graph", 334.5, 285.0), ("brain image", 161.0, 109.5)]:
    m, e = from_pixels(top, fig1b), from_pixels(err, fig1b)
    print(f"  Fig. 1b {name}: mean {m:.3f}, SEM {e - m:.3f}")
fig2b = [(28.5, 3.00), (572.5, 2.50)]
for name, top, err in [("map", 485.0, 431.5), ("brain image", 354.5, 294.5)]:
    m, e = from_pixels(top, fig2b), from_pixels(err, fig2b)
    print(f"  Fig. 2b {name}: mean {m:.3f}, SEM {e - m:.3f}")
fig3 = [(26.0, 3.20), (602.0, 2.00)]
for name, top, err in [("title, no image", 505.5, 463.5), ("title, brain image", 472.0, 430.5),
                       ("conclusion, no image", 218.5, 174.5), ("conclusion, brain image", 93.0, 55.5)]:
    m, e = from_pixels(top, fig3), from_pixels(err, fig3)
    print(f"  Fig. 3 {name}: mean {m:.3f}, SEM {e - m:.3f}")

print("=" * 100)
print("Racine, Bar-Ilan & Illes (2005)")
print("-- Fig. 1, articles per year (axis: row 850 = 0, row 24 = 45 articles; bar tops at the bar centres)")
fig1 = [(850.0, 0.0), (24.0, 45.0)]
bars = {1994: 817, 1995: 836, 1996: 784, 1997: 801, 1998: 767, 1999: 692, 2000: 620.5, 2001: 387, 2002: 534,
        2003: 263, 2004: 86}
heights = {y: from_pixels(r, fig1) for y, r in bars.items()}
for y, h in heights.items():
    print(f"  {y}{' (projected)' if y == 2004 else ''}: {h:.2f}")
s = sum(h for y, h in heights.items() if y < 2004)
print(f"  1994-2003 sum {s:.1f}; left for January-June 2004 out of 132: {132 - s:.1f}; doubled for the year: "
      f"{2 * (132 - s):.1f} (drawn: {heights[2004]:.1f})")
print("-- printed percentages as integer counts")
for label, pct, n in [("adults", 84, 132), ("school-aged children and adolescents", 14, 132), ("infants", 2, 132),
                      ("no explanation of capabilities and limitations", 67, 132), ("optimistic", 79, 132),
                      ("balanced", 16, 132), ("critical", 5, 132), ("scientific issues", 18, 132),
                      ("ethical issues", 7, 132), ("clinical research", 35, 132), ("non-clinical research", 44, 132),
                      ("both", 20, 132), ("clinical benefits", 65, 132), ("non-clinical benefits", 17, 132),
                      ("ethical issues, general sources", 11, 79), ("scientific issues, general sources", 23, 79),
                      ("Table 2 limitations", 19, 79), ("Table 2 interpretation", 10, 79), ("Table 2 validity", 6, 79),
                      ("Table 2 human nature", 8, 79), ("Table 2 confidentiality", 4, 79),
                      ("Table 2 troubling findings", 4, 79), ("Table 2 recruitment", 1, 79)]:
    k = round(pct * n / 100)
    print(f"  {label}: {pct}% of {n} -> {k} ({100 * k / n:.1f}%)")

print("-- Wilson 95% intervals for the main proportions (the paper prints none)")


def wilson(k, n, z=1.96):
    ph = k / n
    c = (ph + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return 100 * ph, 100 * (c - h), 100 * (c + h)


for label, k, n in [("no explanation of capabilities and limitations", 88, 132), ("optimistic tone", 104, 132),
                    ("critical tone", 7, 132), ("scientific issues", 24, 132), ("ethical issues", 9, 132),
                    ("scientific challenges, general sources", 18, 79), ("a proportion of 50%", 66, 132)]:
    est, lo, hi = wilson(k, n)
    print(f"  {label}: {k}/{n} = {est:.1f}% (95% CI {lo:.1f} to {hi:.1f})")

print("=" * 100)
print("Button et al. (2013)")
print("-- Table 2: two-group t-test, two-tailed alpha .05")


def detectable(n_total, pw):
    return solve(lambda d: two_group_power(d, n_total / 2, n_total / 2) - pw, .05, 3)


def required(d, pw):
    n = 4
    while two_group_power(d, n / 2, n / 2) < pw:
        n += 2
    return n


for n in (20, 22, 24):
    print(f"  N = {n}: detectable d at 80% power {detectable(n, .80):.2f}, at 95% power {detectable(n, .95):.2f}")
for d in (0.49, 0.69):
    print(f"  d = {d}: total N for 80% power {required(d, .80)}, for 95% power {required(d, .95)}; "
          f"power at N = 20: {two_group_power(d, 10, 10):.2f}, at N = 22: {two_group_power(d, 11, 11):.2f}, "
          f"at N = 24: {two_group_power(d, 12, 12):.2f}")
print("   (p. 371 prints d = 1.20 for n = 22 and d = 1.26 for n = 24; Table 2 and p. 372 give the reverse)")

print("-- Table 1: median power of each of the 49 meta-analyses (pp. 370-371) and number of studies k")
t1 = [("Babbage", 13, .96), ("Bai", 18, .20), ("Bjorkhem-Bergman", 6, .99), ("Bucossi", 21, .46),
      ("Chamberlain", 11, .54), ("Chang (ref. 29)", 56, .10), ("Chang (ref. 30)", 6, .05), ("Chen", 12, .92),
      ("Chung", 11, .09), ("Domellof", 14, .47), ("Etminan", 14, .08), ("Feng", 4, .16), ("Green", 17, .65),
      ("Han", 14, .12), ("Hannestad", 13, .09), ("Hua", 27, .09), ("Lindson", 8, .05), ("Liu", 12, .05),
      ("Lui", 6, .15), ("MacKillop", 57, .51), ("Maneeton", 5, .13), ("Ohi", 6, .10), ("Olabi", 14, .34),
      ("Oldershaw", 10, .53), ("Oliver", 7, .07), ("Peerbooms", 36, .11), ("Pizzagalli", 22, .44), ("Rist", 5, .55),
      ("Sexton", 8, .24), ("Shum", 11, .78), ("Sim", 2, .07), ("Song", 12, .10), ("Sun", 6, .65), ("Tian", 4, .98),
      ("Trzesniak", 11, .27), ("Veehof", 8, .26), ("Vergouwen", 24, .09), ("Vieta", 10, .27), ("Wisdom", 53, .12),
      ("Witteman", 26, .94), ("Woon", 24, .36), ("Xuan", 20, .05), ("Yang (cohort)", 14, .18),
      ("Yang (case control)", 7, .73), ("Yang (ref. 67)", 3, .65), ("Yuan", 14, .92), ("Zafar", 8, .05),
      ("Zhang", 12, .14), ("Zhu", 8, .97)]
pw = [p for _, _, p in t1]
print(f"  meta-analyses: {len(t1)}; sum of k: {sum(k for _, k, _ in t1)} (text: 730 primary studies)")
for label, test in [("below 11%", lambda x: x < .11), ("above 90%", lambda x: x > .90),
                    ("below 31%", lambda x: x < .31), ("below 20%", lambda x: x < .20)]:
    c = sum(test(x) for x in pw)
    print(f"  median power {label}: {c} of 49 ({100 * c / 49:.1f}%)")
bins = [0] * 10
for x in pw:
    bins[min(9, max(0, math.ceil(round(100 * x)) // 10 - (1 if round(100 * x) % 10 == 0 else 0)))] += 1
print("  histogram bins 0-10, 11-20, ..., 91-100 (Fig. 3):", bins)
print("  meta-analyses at exactly 0.05 (the alpha level):", [n for n, _, p in t1 if p == .05])
print(f"  median of the 49 meta-analysis medians: {statistics.median(pw)} (the paper's 21% is across studies)")

print("-- Fig. 5 (axis: row 651 = 0%, row 48 = 100%); curve points and arrow tips")
fig5 = [(651.0, 0.0), (48.0, 100.0)]
for label, row in [("curve at 5% power", 230), ("curve at 15% power", 446), ("curve at 25% power", 495),
                   ("curve at 35% power", 532), ("arrow tip at 30% power", 513)]:
    print(f"  {label}: {from_pixels(row, fig5):.1f}% relative bias")
a, b = from_pixels(230, fig5), from_pixels(446, fig5)
print(f"  curve at 10% power (linear between 5% and 15%): {(a + b) / 2:.1f}%; at 8%: {a + (b - a) * 0.3:.1f}%")
c, e = from_pixels(495, fig5), from_pixels(532, fig5)
print(f"  curve at 30% power (linear between 25% and 35%): {(c + e) / 2:.1f}%; at 31%: {c + (e - c) * 0.6:.1f}%")
