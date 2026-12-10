import json, copy
F = "data/claims/_incoming/v65_w1149.json"; S = "data/verification/v65/h22/w1149_simple.json"
D = "2026-12-10"; BY = "AI reader 1149 (v65 writer), from the PDF"
C = json.load(open(F, encoding="utf-8")); g, m = C
def new(base, **kw):
    e = copy.deepcopy(base)
    for k in ("check_mode", "checked_by", "checked_on", "check_note"): e.pop(k, None)
    e.update(anchor_status="ai-located", located_by=BY, located_on=D, **kw); return e
def rep(c, old, new_):
    assert old in c["statement"], old[:60]; c["statement"] = c["statement"].replace(old, new_)

# --- IQ: split the Table 2 anchor into the rows as printed
t2 = g["evidence"][11]
men = new(t2, locator="Table 2, Men rows: number (%) of cases and fully adjusted ('All') column, per 1-SD increase in IQ at 11",
  locate="Cannabis 1272 (36.2) 1.28 (1.19e1.38) 1.25 (1.16e1.35)",
  extracted="Table 2, men (n = 3509), lifetime use by 42, OR (95% CI) per 1 SD of IQ at 11, fully adjusted ('All'): cannabis 1272 (36.2) cases, 1.28 (1.17e1.39); cocaine 198 (5.6), 1.11 (0.93e1.32); amphetamines 340 (9.7), 1.12 (0.97e1.28); ecstasy 104 (3.0), 0.97 (0.76e1.23); LSD 197 (5.6), 1.28 (1.07e1.54); amyl nitrate 254 (7.2), 1.19 (1.02e1.40); magic mushrooms 287 (8.2), 1.26 (1.08e1.46); temazepam 75 (2.1), 1.01 (0.76e1.35); any 1357 (38.7), 1.23 (1.13e1.34) ('e' is the table's dash). Editors' note: the text above the table prints 1.28 (1.07 to 1.54) for men's amyl nitrate and any drug, and the Results on p. 655 call 38.7% cannabis use; the table is followed.")
wom = new(t2, locator="Table 2, Women rows: number (%) of cases and fully adjusted ('All') column, per 1-SD increase in IQ at 11",
  locate="Cannabis 689 (21.5) 1.46 (1.32e1.61) 1.35 (1.22e1.51)",
  extracted="Table 2, women (n = 3204), lifetime use by 42, OR (95% CI) per 1 SD of IQ at 11, fully adjusted ('All'): cannabis 689 (21.5) cases, 1.30 (1.16e1.45); cocaine 82 (2.6), 1.66 (1.21e2.27); amphetamines 182 (5.7), 1.50 (1.22e1.83); ecstasy 45 (1.4), 1.22 (0.83e1.80); LSD 91 (2.8), 1.24 (0.94e1.64); amyl nitrate 76 (2.4), 1.79 (1.30e2.46); magic mushrooms 114 (3.6), 1.52 (1.18e1.98); temazepam 98 (3.1), 1.16 (0.89e1.51); any 770 (24.0), 1.30 (1.17e1.45) ('e' is the table's dash). Editors' note: the Results on p. 655 call 24.0% cannabis use; the table shows it is any drug.")
g["evidence"][11:12] = [men, wom]
rep(g, "its Table 3 prints the men's values in the women's ecstasy and amphetamine rows, which are not used here",
       "its Table 3 prints values almost identical to the men's in the women's ecstasy and amphetamine rows, which are not used here")
g["version"] = "0.1.2"
g["changelog"].append({"version": "0.1.2", "date": D, "change": "Fix pass after checker 1153: the 1958 cohort's Table 2 figures re-anchored on the table's men's and women's rows as printed; the note on the 1970 Table 3 rows says almost identical (writer 1149)."})

# --- meth: new anchors for details the corrected anchors dropped
p11 = m["evidence"][1]; p12 = m["evidence"][2]
a11 = new(p11, locator="Findings > Newborn Medical Outcomes, 1st paragraph (after the NICU sentence)",
  locate="There were no differences between the groups regarding central nervous system signs of drug withdrawal",
  extracted="As summarized by the review (second-hand): after adjusting for covariates, methamphetamine exposure remained significantly associated with poor suck and being less likely to be breastfed; there were no differences between the groups in central nervous system signs of drug withdrawal requiring pharmacological intervention, sweating or tachycardia, and no difference in the incidence of abnormal head sonograms.")
a12 = new(p12, locator="Findings > Childhood Growth Effects, 1st sentence",
  locate="MA-exposed infants were more likely to be small for gestational age",
  extracted="As summarized by the review (second-hand): a preliminary analysis after the first year of recruitment found the 84 exposed infants more likely to be small for gestational age (SGA) and of lower birth weight than the 1534 eligible and consented unexposed infants, and an analysis of the full sample continued to show an increased risk of being born SGA in the methamphetamine group.")
t3 = m["evidence"][11]
t3n = new(t3, locator="Table III, first column (PME) and second column (Comparison), rows as printed",
  locate="2.95 (1.47) 114 (80%) 56 (38%) 75 (52%)",
  extracted="Table III, early adversity from birth to 3, PME against comparison: overall early adversity index 2.95 (1.47) against 1.97 (1.27), difference P < .001; maternal postnatal substance use 114 (80%) against 101 (73%); any extreme poverty 56 (38%) against 36 (25%), P < .05; any primary caregiver changes 75 (52%) against 9 (6%), P < .001; reported caregiver sexual or physical abuse 7 (6%) against 5 (4%); maternal psychological distress 82 (56%) against 66 (46%); high maternal depression 25 (17%) against 14 (10%); poor quality living environment 23 (19%) against 19 (15%); high community violence 22 (15%) against 25 (17%); any low social position 26 (18%) against 8 (6%), P < .001. Rows without a mark are not marked as different.")
m["evidence"][11] = t3n
m["evidence"][3:3] = [a11, a12]   # keep page order near the newborn and growth anchors
m["evidence"].insert(2, m["evidence"].pop(3))  # a11 right after p. 11
# order now: 0 design,1 p11,2 a11,3 p12,4 a12,...
rep(m, "the differences found were real but small and specific, not the lasting damage of the 'meth baby' story.",
       "the study found some specific differences, not widespread damage, though it cannot speak for life after age 7.5.")
rep(m, "Hardship carried 34% of the link", "Statistically, hardship carried 34% of the link")
m["magnitude"] = m["magnitude"].replace("other differences reported without sizes.", "other differences reported without sizes; a Cohen's d of 0.73 is not a small difference (editors' note).")
m["plain"] = ("Are children exposed to meth before birth damaged for life? The one US study read here followed such children from birth, 204 exposed and 208 matched unexposed babies, but only to age 7.5. By then it had found some specific differences, not widespread damage. There were no more defects of the face, skeleton or heart, breathing problems or withdrawal needing medicine. But some differences were real: exposed babies were more often small, shorter and with smaller heads at birth, and stayed shorter through 3; heavily exposed children had lower grasping scores at 1 and 3 and did worse on a self-control task; caregivers rated exposed children higher on anxious or low mood and emotional reactivity at 3 and 5, and on acting-out and attention problems at 5. At 7.5, exposed children scored a little higher on acting-out, rule-breaking and aggression, but not on total problems. They had also lived through much more hardship as toddlers, above all changes of main caregiver (52 in 100 against 6), and in the statistics that hardship accounted for about a third of the acting-out gap. Children in more responsive homes had fewer problems whatever their exposure. Mothers who used meth also smoked and drank more and were poorer, mostly reported their own use, and only about a fifth of eligible mothers took part, so these results come from one group and cannot settle cause.")
m["grade"]["reasoning"] = m["grade"]["reasoning"].replace("Rated as worded: what this cohort found and did not find to 7.5 years", "Rated as worded: what this cohort found and did not find to 7.5 years, and nothing later")
m["version"] = "0.2.0"
m["changelog"].append({"version": "0.2.0", "date": D, "change": "Fix pass after checker 1153: first sentence no longer calls the differences small or the story wrong beyond 7.5 years; plain follows the checker's fixed lines (acting out at 5 only, grasping, mediation as statistics); new anchors for poor suck, breastfeeding, withdrawal, head scans and small for gestational age; Table III re-anchored on its rows as printed (writer 1149)."})
json.dump(C, open(F, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

s = json.load(open(S, encoding="utf-8"))
gen = s["tf"]["general"]
if len(gen) < 2:
    gen.append({"claim": "cl_gen_iq_childhood", "statement": "In a British study, people with higher IQ at 11 were more likely to have used magic mushrooms by 42.", "answer": True,
                "why": "In people born in 1958, each 15 extra IQ points went with higher odds of having used them, in men and in women."})
for p in s["claims"]["cl_gen_iq_childhood"]["pages"] + s["claims"]["cl_meth_prenatal_children"]["pages"]:
    print(p, len(s["tf"][p]))
json.dump(s, open(S, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
