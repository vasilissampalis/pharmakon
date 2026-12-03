"""Editors' calculations for writer 859 (round pdf-2026-12-03): Wood et al. 2006, Tse et al. 2022, Wodak & Cooney 2006.
Every input is a number printed in the paper (page given); figure readings are approximate."""
from scipy import stats

print("== Wood et al. 2006 (Results, p. 3 of 4): 95% intervals for after-minus-before, t on 11 df ==")
tcrit = stats.t.ppf(0.975, 11)
print(f"t(0.975, 11) = {tcrit:.4f}")
for name, before, after, mdiff, tstat in [
    ("trafficking", 124, 116, 7.9, 0.26),
    ("assault/robbery", 174, 180, -6.2, -0.59),
    ("vehicle break-in/theft", 302, 227, 75.7, 4.22),
]:
    se = mdiff / tstat                       # mean difference is before minus after, as printed
    lo, hi = -mdiff - tcrit * se, -mdiff + tcrit * se
    print(f"{name}: after-minus-before {-mdiff:+.1f} a month, 95% CI {lo:+.1f} to {hi:+.1f}; "
          f"as % of the before-year mean {100*lo/before:+.0f}% to {100*hi/before:+.0f}% (point {100*-mdiff/before:+.0f}%)")

print("\n== Wood et al. 2006, Figure 1 Panel A (p. 2 of 4), editors' approximate reading at 150 dpi ==")
pre  = dict(Oct=60, Nov=55, Dec=68, Jan=83, Feb=76, Mar=375, Apr=240, May=125, Jun=137, Jul=100, Aug=88, Sep=72)
post = dict(Oct=100, Nov=103, Dec=135, Jan=162, Feb=117, Mar=73, Apr=113, May=122, Jun=140, Jul=113, Aug=87, Sep=126)
import statistics as st
print(f"means: year labelled before {st.mean(pre.values()):.0f} (SD {st.stdev(pre.values()):.0f}), "
      f"after {st.mean(post.values()):.0f} (SD {st.stdev(post.values()):.0f}); printed 124 (94) and 116 (24)")
keep = [m for m in pre if m not in ("Mar", "Apr")]
print(f"without March and April: before {st.mean(pre[m] for m in keep):.0f}, after {st.mean(post[m] for m in keep):.0f}")
higher = [m for m in pre if post[m] > pre[m]]
print(f"months in which the year labelled after is higher: {len(higher)} of 12 ({', '.join(higher)})")

print("\n== Tse et al. 2022: sample sizes (Table 1, p. 5; Table 2, pp. 6-7) ==")
t1 = dict(Coffin_naloxone=759, Coffin_control=1226, Dong=50, Jones=130, Lintzeris=145, Samuels=151, Seal=24, Wagner=93)
print("all of Table 1:", sum(t1.values()), "(printed total 2578)")
heroin = ["Dong", "Jones", "Lintzeris", "Seal", "Wagner"]
print("five heroin studies, enrolled:", sum(t1[k] for k in heroin), "(Results print n = 2403)")
other = ["Coffin_naloxone", "Coffin_control", "Dong", "Jones", "Lintzeris", "Wagner"]
print("five other-substance studies, enrolled:", sum(t1[k] for k in other), "(= the 2403 printed for both outcomes)")
print("overdose studies with Coffin's control group only:", t1["Coffin_control"] + t1["Lintzeris"] + t1["Seal"] + t1["Samuels"], "(printed 1546)")
analysed = dict(Dong=15, Jones=130, Lintzeris=95, Seal=24, Wagner=60)
print("heroin studies, people with data as Table 2 prints them (Wagner at baseline):", sum(analysed.values()),
      "; smallest", min(analysed.values()), "largest", max(analysed.values()))
print("people given naloxone in all seven studies (Table 1, without Coffin's 1,226 controls):", sum(t1.values()) - t1["Coffin_control"])

print("\nJones 2017 cannabis, 37% vs 22% of 130 (Table 2, p. 6): 48 vs 29 people (editors' rounding)")
chi2, p, _, _ = stats.chi2_contingency([[48, 130 - 48], [29, 130 - 29]], correction=False)
print(f"  chi-squared {chi2:.2f}, p = {p:.4f} (printed chi-squared 6.66 with p = 0.10)")
print("Jones 2017 heroin quantity, heroin-use subgroup (Table 2, p. 6): 5.59 to 3.8 bags a day:",
      f"{100*(3.8-5.59)/5.59:.0f}%")

print("\nWagner 2010 (Table 2, p. 7): follow-up percentages fit a denominator of 34, baseline 60")
for b, f in [(0.97, 0.91), (0.12, 0.088), (0.20, 0.21), (0.383, 0.353), (0.033, 0.059), (0.10, 0.029), (0.05, 0.088)]:
    print(f"  baseline {b:.3f}*60 = {b*60:.1f};  follow-up {f:.3f}*34 = {f*34:.2f}")

print("\nSeal 2005 (Table 2, p. 7), n = 24: 87% =", round(21/24*100, 1), "% (21 of 24); 63% =", round(15/24*100, 1), "% (15 of 24); the text's 89% is not a whole number of 24:", round(0.89*24, 2))

print("\n== Wodak & Cooney 2006 (pp. 797-798): studies cited under Absence of Negative Consequences ==")
harms = {
    "greater injection frequency": ["Hartgers 1989", "Watters 1994"],
    "increased illicit drug use": ["Wolk 1990", "Guydish 1993"],
    "more syringe lending": ["Hartgers 1989", "Schechter 1999"],
    "recruitment of new people who inject": ["Heimer 1993", "Watters 1994", "van Ameijden & Coutinho 2001"],
    "social network formation": ["Junge 2000"],
    "more discarded needles": ["Oliver 1992", "Broadhead 1999", "Doherty 2000"],
    "less motivation to reduce drug use": ["Bluthenthal 2001"],
    "more transition to injecting": ["Guydish 1993"],
}
alls = sorted({s for v in harms.values() for s in v})
print(len(harms), "possible harms;", len(alls), "distinct studies:", ", ".join(alls))
use_keys = ["greater injection frequency", "increased illicit drug use", "recruitment of new people who inject",
            "less motivation to reduce drug use", "more transition to injecting"]
use = sorted({s for k in use_keys for s in harms[k]})
print(len(use), "of them on drug use, injecting or starting to inject:", ", ".join(use))
print("HIV infection studies (pp. 790-791): 6 + 2 + 2 =", 6 + 2 + 2, "; sharing-type behaviour: 23 + 1 + 7 =", 23 + 1 + 7)
