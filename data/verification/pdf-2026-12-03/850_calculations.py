"""Claim writer 850 (round pdf-2026-12-03): the editors' calculations behind cl_opi_vietnam_veterans, cl_gen_remission,
cl_gen_choice_animals and cl_opi_controlled_use, so that a second reader can redo them. Inputs are printed values from the
PDFs (page given beside each); nothing here reads a PDF. Run: python3 -I 850_calculations.py"""
import math

Z = 1.959964


def wilson(k, n):
    p = k / n; d = 1 + Z * Z / n; c = (p + Z * Z / (2 * n)) / d; h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return round(100 * (c - h), 1), round(100 * (c + h), 1)


def fisher(r, n):
    z = 0.5 * math.log((1 + r) / (1 - r)); se = 1 / math.sqrt(n - 3)
    return round(math.tanh(z - Z * se), 2), round(math.tanh(z + Z * se), 2)


# Robins, Davis & Nurco (1974)
print("Robins 1974, Table 3 (p. 40): 2% of 90 =", round(0.02 * 90, 1), "men -> 2/90 Wilson 95% CI", wilson(2, 90))
print("  7% of 341 =", round(0.07 * 341, 1), "men -> 24/341 Wilson 95% CI", wilson(24, 341))
print("  followed man by man, not addicted again: 100 - 2 =", 100 - 2, "%; 100 - 7 =", 100 - 7, "%")
print("Robins 1974, Table 4 (p. 42): more than weekly for 6 months or more: 40 + 43 =", 40 + 43, "%; 30 + 52 =", 30 + 52, "%")
print("Robins 1974, Tables 4-5 (pp. 42-43): 81 of 81 + 275 =", round(100 * 81 / 356, 1), "% (Table 4: usually injected 23%, ever 50%)")

# Lopez-Quintero et al. (2011, Addiction)
print("Lopez-Quintero, p. 659: half of each lifetime total: nicotine", 83.7 / 2, "alcohol", 90.6 / 2, "cannabis", 97.2 / 2,
      "cocaine", 99.2 / 2)
print("  decade share of the lifetime total (p. 666 says one-fifth, one-third, more than two-thirds):",
      "nicotine", round(100 * 18.4 / 83.7), "alcohol", round(100 * 37.4 / 90.6), "cannabis", round(100 * 66.2 / 97.2),
      "cocaine", round(100 * 75.8 / 99.2))
print("  review's ten-year figures (Heyman 2013, p. 42) minus printed decade values: cocaine", round(79 - 75.8, 1),
      "cannabis", round(69 - 66.2, 1), "alcohol", round(40 - 37.4, 1), "nicotine", round(20 - 18.4, 1))
# The readings of Figure 1 (p. 661) are by eye on a 300-dpi rendering with a grid of years and 0.01 steps drawn on it:
# axis ticks at x = 0 (387 px) and 60 years (1873 px), y = 0 (1204.5 px) and 1.0 (444.5 px) on that rendering's crop.

# Venniro et al. (2018)
print("Venniro, Fig. 2j (p. 1523): r = -0.24, n = 24 -> 95% CI", fisher(-0.24, 24))
print("Venniro, Fig. 3i,k (p. 1524): r = -9.71e-5 and 0.046, n = 24 -> 95% CIs", fisher(-9.71e-5, 24), fisher(0.046, 24))
print("Venniro, PDF p. 11: residents analysed 10+12+42+27+22+24+45+14 =", 10 + 12 + 42 + 27 + 22 + 24 + 45 + 14, "= 222 - 26 =",
      222 - 26, "; females 20 - 2 excluded =", 20 - 2, "= 6 (heroin) + 12 (Experiment 4b)")

# Shewan & Dalgarno (2005)
print("Shewan, p. 42: heavy group mean 536.3 of 730 days =", round(100 * 536.3 / 730, 1), "%; 29 of 123 =", round(100 * 29 / 123, 1),
      "% Wilson", wilson(29, 123))
print("Shewan, pp. 39-42: 38/126 =", round(100 * 38 / 126, 1), "% Wilson", wilson(38, 126), "; 6/85 =", round(100 * 6 / 85, 1),
      "% Wilson", wilson(6, 85), "; 4/85 =", round(100 * 4 / 85, 1), "% Wilson", wilson(4, 85))
print("Shewan, printed percentages: 24/126 =", round(100 * 24 / 126, 1), "(printed 20); 85/126 =", round(100 * 85 / 126, 1),
      "(printed 69); 15/85 =", round(100 * 15 / 85, 1), "(printed 15)")
print("Shewan, Table 4 (p. 41): alcohol alone or with other drugs, collapsed 19 + 17 =", 19 + 17, "; lost consciousness 18 + 15 =",
      18 + 15)
print("Shewan, p. 42: groups 35 + 34 + 25 + 29 =", 35 + 34 + 25 + 29, "; their weighted mean days",
      round((35 * 13.1 + 34 * 35.6 + 25 * 137.6 + 29 * 536.3) / 123, 1), "(Table 2: 167.3)")
