"""Claim writer 860, round pdf-2026-12-03: every editors' calculation used in the claims, redoable.

Run: python3 -I 860_calculations.py
All inputs are numbers printed in the PDFs (page given beside each).
"""

# Pittler et al. (2005), Table, PDF p. 3: randomised / analysed per trial
randomised = {"borage (Moesgaard)": 40, "artichoke (Pittler)": 15, "prickly pear (Wiese)": 64,
              "yeast (Laas)": 61, "tropisetron (Muhonen)": 11, "propranolol (Bogin)": 10,
              "tolfenamic acid (Kaivola)": 30, "fructose v glucose (Ylikahri)": 109}
analysed = {"borage (Moesgaard)": 18, "artichoke (Pittler)": 15, "prickly pear (Wiese)": 55,
            "yeast (Laas)": 58, "propranolol (Bogin)": 10}  # not reported for tropisetron, tolfenamic acid, fructose
print("Pittler: randomised in all", sum(randomised.values()))             # 340
print("Pittler: analysed in the 5 trials that report it", sum(analysed.values()))  # 156
print("Pittler: borage trial not analysed", 40 - 18)                     # 22
# The box (PDF p. 2): 38 entries, counted one by one
box = ["Aspirin", "Bananas", "Barley grass", "Berocca", "Blend (cardamom ...)", "Bloody Mary", "Cabbage",
       "Calcium carbonate", "Charcoal tablets", "Chaser", "Coffee", "Cysteine", "Eggs", "Exercise", "Fresh air",
       "Fruit juice", "Ginseng", "Glutamine", "Green tea", "Hair of the dog", "Honey", "Hot bath", "Ibuprofen",
       "Ice pack", "Kidney dialysis", "Milkshake", "Multivitamins", "Paracetamol", "Pizza", "RU 21", "Russia Party",
       "Shower", "Sleep", "Sob'r-K HangoverStopper", "Succinic acid", "Various recipes", "Vegemite on toast", "Water"]
print("Pittler: remedies in the box", len(box))                          # 38

# Marcus et al. (2023), Table 2, p. 1096: daily means on coffee days against caffeine-avoidance days
print("Marcus: extra premature atrial contractions a day", 58 - 53)      # 5
print("Marcus: extra premature ventricular contractions a day", 154 - 102)  # 52
print("Marcus: usual coffee at most 1 a day, % (Table 1, p. 1095)", 5 + 6 + 14 + 21 + 29)  # 75

# Kim et al. (2021), abstract p. 1185 and Figure 2, p. 1190
events, n = 16979, 386258
print("Kim: share with a first hospital-coded arrhythmia during follow-up, %", round(100 * events / n, 1))  # 4.4
print("Kim: sum of the listed arrhythmias", 12811 + 1920 + 909 + 97 + 632 + 610)       # 16979
print("Kim: the same without the 610 unspecified", 12811 + 1920 + 909 + 97 + 632)      # 16369 (the text's figure)
print("Kim: analysed out of the UK Biobank", n, "of", 502543, "excluded", 502543 - n)  # 116285

# Murray et al. (2009), Tables 2-4, pp. 1080-1081: hazard ratios per mean piece of gum a day;
# at 2 pieces a day (about the mean of people who stayed off cigarettes, p. 1078) the ratio and its bounds are squared
for label, hr, lo, hi in [("lung, gum alone (Model 1)", 1.02, 0.95, 1.09),
                          ("lung, gum and smoking during the trial (Model 3)", 1.04, 0.97, 1.12),
                          ("gastrointestinal, Model 3", 0.97, 0.82, 1.14),
                          ("any cancer, Model 3", 1.01, 0.97, 1.06)]:
    print(f"Murray: {label} at 2 pieces a day: {hr**2:.2f} ({lo**2:.2f} to {hi**2:.2f})")
print("Murray: Figure 2 events, any gum + no gum", 133 + 90, "against 203 cancers in Table 4")  # 223
print("Murray: Table 1 groups", 1986 + 1329, "against 3,320")             # 3315
print("Murray: share of the intervention arm analysed, %", round(100 * 3320 / 3923))  # 85

# Hajek et al. (2019), Table 2, PDF p. 5; Results, PDF p. 6; Table 3, PDF p. 6
q_e, n_e, q_n, n_n = 79, 438, 44, 446
print(f"Hajek: quit at 1 year {100*q_e/n_e:.2f}% against {100*q_n/n_n:.2f}%; difference {100*(q_e/n_e - q_n/n_n):.1f} points")
print(f"Hajek: not counted as quit {100 - 100*q_e/n_e:.0f} and {100 - 100*q_n/n_n:.0f} in 100")  # 82 and 90
print(f"Hajek: quitters still using the assigned product {100*63/79:.0f}% and {100*4/44:.0f}%")  # 80 and 9
print(f"Hajek: everyone assigned, still using it at 52 weeks {100*173/438:.1f}% and {100*19/446:.1f}%")  # 39.5, 4.3
print("Hajek: 52-week follow-up", 356 + 342, "of", 439 + 447, f"= {100*(356+342)/(439+447):.1f}%")  # 78.8
