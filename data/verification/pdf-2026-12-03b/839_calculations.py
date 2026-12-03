#!/usr/bin/env python3
"""First reader 839 (round pdf-2026-12-03b): the editors' calculations behind four cannabis cards.

sc_mokrysz_2016, sc_frisher_2009, sc_weiland_2015, sc_pacheco_colon_2018 (data/study-cards/_incoming/cannabis/).
Every input number below is transcribed from the paper's printed tables or text (page given); nothing else is assumed
except where a comment says so. Run: python3 -I data/verification/pdf-2026-12-03b/839_calculations.py
Optional: --figures <path to mokrysz_2016_0269881115622241.pdf> re-measures the Figure 1 and 2 interval ends from
300-dpi renderings (needs pdftoppm and Pillow; the PDF is the senior author's file and is not in the repository).
"""
import math, sys
from scipy import stats
import numpy as np


def mokrysz():
    print("== Mokrysz et al. (2016), online-first PDF pp. 1-10")
    # Table 1 (PDF p. 4): every % (n) cell against the group sizes; the alcohol cell of the 20-49 group does not agree.
    groups = {"never": 1709, "<5": 248, "5-19": 133, "20-49": 71, ">=50": 74}
    rows = {
        "female": [(53.5, 914), (59.7, 148), (52.6, 70), (46.5, 33), (39.2, 29)],
        "mother no higher education": [(80.2, 1371), (85.1, 211), (77.4, 103), (70.4, 50), (77.0, 57)],
        "cigarettes in pregnancy": [(10.5, 179), (18.6, 46), (22.6, 30), (23.9, 17), (33.8, 25)],
        "weekly alcohol in pregnancy": [(13.5, 231), (14.9, 37), (20.3, 27), (16.9, 12), (16.2, 12)],
        "cannabis in pregnancy": [(0.9, 16), (2.0, 5), (5.3, 7), (4.2, 3), (8.1, 6)],
        "truancy at 14": [(0.7, 12), (2.4, 6), (3.8, 5), (9.9, 7), (6.8, 5)],
        "cigarettes >20 times": [(4.5, 77), (34.3, 85), (52.6, 70), (71.8, 51), (83.8, 62)],
        "alcohol >20 times": [(26.4, 452), (63.7, 158), (77.4, 103), (71.8, 66), (97.3, 72)],
        "other illicit drugs": [(5.7, 97), (28.6, 71), (43.6, 58), (54.9, 39), (67.6, 50)],
    }
    for name, cells in rows.items():
        for (pct, n), (g, N) in zip(cells, groups.items()):
            if abs(100 * n / N - pct) > 0.06:
                print(f"  Table 1 mismatch: {name}, {g}: printed {pct}% ({n}) but {n}/{N} = {100 * n / N:.1f}%")
    print(f"  cannabis ever: 526/2235 = {100 * 526 / 2235:.1f}%; >=50 times: 74/2235 = {100 * 74 / 2235:.1f}%")
    print(f"  complete cases among those with both IQ scores after exclusions: 2235/(4621-41) = {100 * 2235 / 4580:.1f}%")
    print(f"  cigarettes >20 times, >=50 vs never: 83.8/4.5 = {83.8 / 4.5:.1f} (text: '17 times', 84% vs 5%)")
    # Table 3 (PDF p. 4): SDs from the 95% CIs, pooled SD, standardized GCSE gaps.
    def sd_from_ci(lo, hi, n):
        return (hi - lo) / (2 * 1.96) * math.sqrt(n)
    sd_never = sd_from_ci(80.2, 81.4, 1709)
    sd_50 = sd_from_ci(65.0, 73.3, 74)
    pooled = math.sqrt(((1709 - 1) * sd_never ** 2 + (74 - 1) * sd_50 ** 2) / (1709 + 74 - 2))
    print(f"  GCSE SD never {sd_never:.1f}, >=50 {sd_50:.1f}, pooled {pooled:.1f}; 11.6 points = {11.6 / pooled:.2f} SD; 2.2 points = {2.2 / pooled:.2f} SD")
    # Ed6, >=50 group: -2.2 points, p = 0.083 (PDF p. 6) -> normal-approximation interval.
    z = stats.norm.isf(0.083 / 2)
    se = 2.2 / z
    print(f"  Ed6 >=50: SE {se:.2f}, 95% CI {-2.2 - 1.96 * se:.1f} to {-2.2 + 1.96 * se:.1f}")
    # The paper's own conversion (PDF p. 8): 2.9 points is about two grades in one GCSE subject.
    print(f"  grades by the paper's conversion: 11.6 points = {11.6 / 2.9 * 2:.1f} grades, 2.2 points = {2.2 / 2.9 * 2:.1f} grades")
    # Table 4 (PDF p. 7): the first cigarette models equal the raw differences in means.
    print(f"  Table 4a raw differences: IQ {101.3 - 95.1:.1f} (CigIQ1 -6.2), GCSE {81.9 - 74.1:.1f} (CigEd1 -7.8)")


def mokrysz_figures(pdf):
    """Re-measure interval ends in Figures 1 and 2 (PDF pp. 5-6) at 300 dpi: axis ticks give the scale, the whisker caps and
    the diamond give the ends and the point. Values recorded on the card (approximate): IQ1 >=50 -5.1 to +2.0 (point -1.6);
    IQ2 -5.8 to -0.1 (point -2.9); IQ6 -3.7 to +3.4 (point -0.1); Ed2 -12.8 to -8.8 (point -10.8); Ed5a -6.0 to -1.2
    (point -3.5); Ed6 -4.7 to +0.45 (point -2.1)."""
    import subprocess, tempfile, os
    from PIL import Image
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", "300", "-f", "5", "-l", "6", "-png", pdf, os.path.join(tmp, "h")], check=True)

    def panel(img, axis_x, whisker_x, y0, y1, ticks):
        im = Image.open(img).convert("L")
        rows, prev = [], -10
        for y in range(y0, y1):
            if sum(1 for x in range(axis_x - 11, axis_x) if im.getpixel((x, y)) < 200) >= 6:
                if y - prev > 3: rows.append([y])
                else: rows[-1].append(y)
                prev = y
        tc = [sum(r) / len(r) for r in rows]
        if len(tc) != len(ticks):
            return None
        ppu = (tc[-1] - tc[0]) / (ticks[0] - ticks[-1])
        caps, prev = [], -10
        for y in range(y0, y1):
            if sum(1 for x in range(whisker_x - 9, whisker_x + 10) if im.getpixel((x, y)) < 110) >= 14:
                if y - prev > 2: caps.append([y])
                else: caps[-1].append(y)
                prev = y
        return [round(ticks[0] - (sum(c) / len(c) - tc[0]) / ppu, 2) for c in caps]

    f1, f2 = os.path.join(tmp, "h-05.png"), os.path.join(tmp, "h-06.png")
    print("  Figure 1, >=50 group (top to bottom: upper end, point, lower end):")
    for name, ax, wx, y0, y1 in [("IQ1", 406, 1094, 380, 760), ("IQ2", 1378, 2065, 380, 760),
                                 ("IQ5a", 406, 1094, 1340, 1720), ("IQ6", 1378, 2065, 1880, 2100)]:
        print("   ", name, panel(f1, ax, wx, y0, y1, [3, -2, -7]))
    print("  Figure 2, >=50 group:")
    for name, ax, wx, y0, y1 in [("Ed2", 1317, 2015, 400, 650), ("Ed5a", 356, 1054, 1320, 1570), ("Ed6", 1317, 2015, 1780, 2030)]:
        print("   ", name, panel(f2, ax, wx, y0, y1, [4, -1, -6, -11, -16]))


def frisher():
    print("== Frisher et al. (2009), pp. 123-128; rates per 100,000 patient-years from the data tables inside Figures 1 and 2 (p. 125)")
    yrs = np.arange(1996, 2006)
    series = {
        "schizophrenia incidence": [18.899, 22.13, 18.64, 24.272, 19.31, 21.063, 23.126, 23.52, 18.333, 17.898],
        "psychoses incidence": [29.878, 43.913, 42.457, 53.02, 49.31, 46.826, 46.077, 44.428, 43.691, 34.753],
        "combined incidence": [48.777, 66.043, 61.097, 77.292, 68.62, 67.89, 69.203, 67.948, 62.024, 52.651],
        "schizophrenia prevalence": [99.714, 103.39, 95.443, 98.294, 89.827, 100.79, 97.761, 86.764, 87.382, 74.719],
        "psychoses prevalence": [74.336, 94.915, 99.24, 115.16, 111.72, 108.28, 107.57, 100.7, 94.921, 80.28],
        "combined prevalence": [174.05, 198.3, 194.68, 213.46, 201.55, 209.07, 205.33, 187.47, 182.3, 155.0],
    }
    for a, b, c in [("schizophrenia incidence", "psychoses incidence", "combined incidence"),
                    ("schizophrenia prevalence", "psychoses prevalence", "combined prevalence")]:
        worst = max(abs(x + y - z) for x, y, z in zip(series[a], series[b], series[c]))
        print(f"  {c}: largest gap between the printed total and the sum of its rows = {worst:.3f}")
    t = stats.t.ppf(0.975, 8)
    for k, v in series.items():
        v = np.array(v)
        r = stats.linregress(yrs, v)
        m = v.mean()
        print(f"  {k}: slope {r.slope:+.2f}/yr (95% CI {r.slope - t * r.stderr:+.2f} to {r.slope + t * r.stderr:+.2f}); "
              f"{100 * r.slope / m:+.1f}% of the mean a year ({100 * (r.slope - t * r.stderr) / m:+.1f} to {100 * (r.slope + t * r.stderr) / m:+.1f}); "
              f"1996 to 2005 {100 * (v[-1] / v[0] - 1):+.1f}%")
    # The model (p. 124): +29% incidence and +19% prevalence over 1990-2010; assumed here to be spread evenly (compound).
    print(f"  model, spread evenly: incidence {100 * (1.29 ** (1 / 20) - 1):.2f}%/yr, prevalence {100 * (1.19 ** (1 / 20) - 1):.2f}%/yr")
    # 'almost 600,000 patients' a year (p. 124): approximate yearly counts (the paper prints no counts).
    print("  approx. new schizophrenia diagnoses a year at 600,000:", [round(x * 6) for x in series["schizophrenia incidence"]])
    # The printed chi-square trend statistics (1 df) against their printed p-values (p. 125-126).
    for chi, p in [(25.7, "<0.0001"), (0.345456, "0.7298"), (42.76, "<0.0001"), (0.16, "0.68"), (0.23, "0.6261"),
                   (21.25, "<0.0001"), (3.41, "0.0646"), (66.8, "<0.0001"), (251.7, "<0.0001")]:
        print(f"  chi-square {chi} (1 df): printed p {p}, computed p {stats.chi2.sf(chi, 1):.4f}")
    print(f"  chi-square that would give p = 0.7298: {stats.chi2.isf(0.7298, 1):.3f}")


def weiland():
    print("== Weiland et al. (2015), Table 2 (p. 1507): estimated marginal means, equal SEs, F, p, partial eta-squared for group")
    rows = [
        ("VBM", "Adult", "R accumbens", 311.84, 9.04, 304.24, 0.353, 0.555, 0.006),
        ("VBM", "Adult", "R amygdala", 1453.71, 30.34, 1463.16, 0.048, 0.827, 0.001),
        ("VBM", "Adult", "R hippocampus", 3002.16, 38.79, 3073.21, 1.677, 0.201, 0.030),
        ("VBM", "Adult", "L accumbens", 311.72, 9.92, 320.46, 0.387, 0.536, 0.007),
        ("VBM", "Adult", "L amygdala", 1171.16, 26.32, 1159.46, 0.099, 0.755, 0.002),
        ("VBM", "Adult", "L hippocampus", 3065.53, 43.39, 3120.25, 0.795, 0.377, 0.014),
        ("VBM", "Adult", "Cerebellum", 7835.77, 152.16, 7834.36, 0.000, 0.995, 0.000),
        ("VBM", "Adol", "R accumbens", 297.45, 6.42, 300.14, 0.087, 0.769, 0.001),
        ("VBM", "Adol", "R amygdala", 1408.51, 23.32, 1404.80, 0.013, 0.911, 0.000),
        ("VBM", "Adol", "R hippocampus", 3055.38, 30.73, 3018.74, 0.708, 0.402, 0.007),
        ("VBM", "Adol", "L accumbens", 302.09, 7.74, 308.29, 0.320, 0.573, 0.003),
        ("VBM", "Adol", "L amygdala", 1124.23, 17.72, 1141.06, 0.448, 0.505, 0.005),
        ("VBM", "Adol", "L hippocampus", 2978.78, 30.05, 2990.58, 0.077, 0.782, 0.001),
        ("VBM", "Adol", "Cerebellum", 7571.77, 116.42, 7729.65, 0.915, 0.341, 0.009),
        ("FS", "Adult", "R accumbens", 677.13, 16.32, 672.94, 0.033, 0.856, 0.001),
        ("FS", "Adult", "R amygdala", 1656.83, 32.96, 1686.17, 0.396, 0.532, 0.007),
        ("FS", "Adult", "R hippocampus", 4279.82, 55.10, 4337.39, 0.546, 0.463, 0.010),
        ("FS", "Adult", "R cerebellum", 53360.00, 827.30, 54256.69, 0.587, 0.447, 0.011),
        ("FS", "Adult", "L accumbens", 498.65, 15.94, 521.04, 0.985, 0.325, 0.018),
        ("FS", "Adult", "L amygdala", 1624.13, 28.94, 1679.18, 1.809, 0.184, 0.032),
        ("FS", "Adult", "L hippocampus", 4240.54, 55.10, 4342.42, 1.709, 0.197, 0.030),
        ("FS", "Adult", "L cerebellum", 52465.04, 777.66, 53511.52, 0.905, 0.346, 0.016),
        ("FS", "Adol", "R accumbens", 719.98, 14.04, 697.28, 1.288, 0.259, 0.013),
        ("FS", "Adol", "R amygdala", 1713.02, 24.17, 1703.76, 0.072, 0.789, 0.001),
        ("FS", "Adol", "R hippocampus", 4355.17, 46.01, 4360.01, 0.005, 0.941, 0.000),
        ("FS", "Adol", "R cerebellum", 57858.92, 674.44, 56291.74, 2.659, 0.106, 0.027),
        ("FS", "Adol", "L accumbens", 573.76, 12.40, 544.47, 2.749, 0.101, 0.028),
        ("FS", "Adol", "L amygdala", 1681.57, 20.26, 1667.17, 0.249, 0.619, 0.003),
        ("FS", "Adol", "L hippocampus", 4372.76, 48.48, 4370.36, 0.001, 0.972, 0.000),
        ("FS", "Adol", "L cerebellum", 57757.95, 685.38, 55647.39, 4.670, 0.033, 0.046),
    ]
    for m, s, st, a, se, b, F, p, eta in rows:
        n = 29 if s == "Adult" else 50
        df2 = 2 * n - 3  # group + intracranial volume; partial eta-squared = F/(F+df2) checks this
        diff, sed, t = b - a, math.sqrt(2) * se, stats.t.ppf(0.975, 2 * n - 3)
        d = diff / (se * math.sqrt(n))
        print(f"  {m:3} {s:5} {st:14} daily vs comparison {100 * diff / a:+5.1f}% (95% CI {100 * (diff - t * sed) / a:+5.1f} to "
              f"{100 * (diff + t * sed) / a:+5.1f}); d {d:+.2f}; F from means {(diff / sed) ** 2:.3f} (printed {F}); "
              f"p from F {stats.f.sf(F, 1, df2):.3f} (printed {p}); eta2 from F {F / (F + df2):.3f} (printed {eta})")
    print(f"  multivariate (p. 1508): F(1,53)=4.783 gives p {stats.f.sf(4.783, 1, 53):.3f} (printed 0.351); "
          f"F(1,82)=0.720 gives p {stats.f.sf(0.720, 1, 82):.3f} (printed 0.832)")
    print("  Table 3 (p. 1508): r from the printed means and SDs against the printed r")
    t3 = [("Adult", "R accumbens", 0.023, 0.323, -0.023, 0.418, 0.061), ("Adult", "R amygdala", -0.040, 0.579, 0.040, 0.541, -0.071),
          ("Adult", "R hippocampus", -0.048, 0.259, 0.048, 0.374, -0.147), ("Adult", "L accumbens", -0.033, 0.325, 0.033, 0.333, -0.100),
          ("Adult", "L amygdala", -0.089, 0.367, 0.089, 0.410, -0.223), ("Adult", "L hippocampus", -0.043, 0.234, 0.043, 0.467, -0.116),
          ("Adol", "R amygdala", 0.053, 0.582, -0.053, 0.573, -0.181), ("Adol", "R hippocampus", -0.006, 0.421, 0.006, 0.349, 0.030),
          ("Adol", "L accumbens", 0.037, 0.278, -0.037, 0.309, -0.267), ("Adol", "L amygdala", -0.049, 0.383, 0.049, 0.437, 0.256),
          ("Adol", "L hippocampus", 0.018, 0.295, -0.018, 0.323, -0.120)]
    for s, st, m1, s1, m2, s2, r in t3:
        d = (m1 - m2) / math.sqrt((s1 ** 2 + s2 ** 2) / 2)
        print(f"    {s:5} {st:14} d {d:+.3f}  r {d / math.sqrt(d * d + 4):+.3f}  printed {r:+.3f}")

    def power(d, n):
        df, nc, tc = 2 * n - 2, d * math.sqrt(n / 2), stats.t.ppf(0.975, 2 * n - 2)
        return 1 - stats.nct.cdf(tc, df, nc) + stats.nct.cdf(-tc, df, nc)
    for n in (29, 50, 8):
        d80 = next(d for d in np.arange(0.05, 3, 0.005) if power(d, n) >= 0.8)
        print(f"  {n} per group: 80% power at d = {d80:.2f}; power at d = 0.3: {power(0.3, n):.2f}")


def pacheco_colon():
    print("== Pacheco-Colon et al. (2018), Table 1 (author manuscript p. 21): + / - for reduced motivation, other substances controlled, causality")
    t1 = {"Kouri 1995": "+--", "Musty 1995": "---", "Barnwell 2006": "---", "Looby 2007": "+--", "Wright 2016": "-+-",
          "Pacheco-Colon 2017": "-+-", "Lac 2018": "+++", "Lane 2005": "++-", "Martin-Soelch 2009": "+--", "Lawn 2016": "-+-",
          "Bloomfield 2014": "+--", "Volkow 2014": "+--", "van Hell 2010": "++-", "Nestor 2010": "---", "Cousijn 2013": "-+-",
          "Filbey 2013": "-+-", "Jager 2013": "---", "Wetherill 2014": "---", "Karoly 2015": "-+-", "Enzi 2015": "-+-",
          "Filbey 2016": "-+-", "Martz 2016": "+++"}
    pos = [k for k, v in t1.items() if v[0] == "+"]
    print(f"  studies: {len(t1)}; reduced motivation: {len(pos)}; of these, other substances controlled: "
          f"{sum(t1[k][1] == '+' for k in pos)}; longitudinal (causality +): {sum(v[2] == '+' for v in t1.values())}; "
          f"all studies controlling other substances: {sum(v[1] == '+' for v in t1.values())}")
    print(f"  flow (Figure 1, p. 20): 4605-1928 = {4605 - 1928}; 2677-2605 = {2677 - 2605}; 72-53+3 = {72 - 53 + 3}")


if __name__ == "__main__":
    mokrysz()
    if "--figures" in sys.argv:
        mokrysz_figures(sys.argv[sys.argv.index("--figures") + 1])
    frisher()
    weiland()
    pacheco_colon()
