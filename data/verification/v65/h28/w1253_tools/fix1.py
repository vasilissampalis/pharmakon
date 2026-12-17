import json
P = 'data/claims/_incoming/v65_w1253.json'
S = 'data/verification/v65/h28/w1253_simple.json'
c = json.load(open(P)); s = json.load(open(S))
C = {x['id']: x for x in c}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old)
    obj[key] = obj[key].replace(old, new)
AN = dict(role="qualifies", anchor_status="ai-located", located_by="AI reader 1253 (v65 writer), fix pass after checker 1263, from the PMC full text", located_on="2026-12-18")
# ---------- nicotine
n = C['cl_nic_nightshades_parkinson']
rep(n, 'statement', "that all of these contain nicotine,", "that these foods contain nicotine (in the laboratory analysis the authors used for weighting, eggplant's median level was below the limit that could be measured),")
rep(n, 'statement', "The trend grew stronger when each food was weighted by its nicotine content, taken from an earlier laboratory analysis in which peppers had the highest median concentration (p for trend 0.004). Peppers alone showed a strong inverse trend (p for trend 0.005;",
    "The trend was clearest when each food was weighted by its nicotine content, taken from an earlier laboratory analysis in which peppers had the highest median concentration (p for trend 0.004). Peppers alone also showed a strong inverse trend (p for trend 0.005;")
rep(n, 'plain', "earlier lab work found small amounts of nicotine in all of them, far less than smoking gives.", "earlier lab work found small amounts of nicotine in peppers, tomatoes and potatoes (in eggplant it was too low to measure), far less than smoking gives.")
rep(n, 'plain', "It was clearer when foods were weighted by their nicotine, and clearest for peppers; other vegetables showed no link. It showed mainly in people who had never smoked or smoked only briefly.",
    "It was clearest when foods were weighted by their nicotine, and also clear for peppers alone; other vegetables showed no link. It showed mainly in people who had never smoked or smoked only briefly, though tests of that difference were not significant, so it could be chance.")
n['version'] = '0.2.0'
n['changelog'].append({"version": "0.2.0", "date": "2026-12-18", "change": "Fix pass after checker 1263 (AI reader 1253): eggplant's nicotine was below the measurable limit, so not 'all' these foods; the link clearest for the nicotine-weighted trend, not for peppers; the tobacco-interaction tests not significant, in the plain paragraph and lines too; myth-or-fact card 2 replaced by a carried fact."})
sn = s['claims']['cl_nic_nightshades_parkinson']
sn['short'] = "No. Peppers, tomatoes and potatoes hold traces. In a US study of 1,134 adults, people who ate more of them, especially those richest in nicotine, had less Parkinson's."
s['tf']['nicotine'].append({"claim": "cl_nic_nightshades_parkinson",
  "statement": "In a US study, the link between nightshade foods and less Parkinson's disease grew stronger when each food was counted by its nicotine.",
  "answer": True,
  "why": "The trend was clearest once each food was weighted by its nicotine content. It is a link from remembered diets, not proof that nicotine protects."})
# ---------- opioids
o = C['cl_opi_marketing_deaths']
rep(o, 'statement', "Across US counties, more drug-company marketing of opioids to doctors went with more deaths from prescription-opioid overdose a year later.",
    "Across US counties, more drug-company marketing of opioids to doctors went with higher death rates from prescription-opioid overdose a year later.")
rep(o, 'statement', "deaths rose with each one-standard-deviation rise in marketing: adjusted relative risk 1.09",
    "the death rate was higher with each one-standard-deviation rise in marketing: adjusted relative risk of the death rate 1.09")
rep(o, 'statement', "Opioid prescribing also rose with marketing, and prescribing accounted for 3%, 11% and 26% of the link with deaths for the three measures.",
    "Opioid prescribing was also higher with more marketing, and in a mediation analysis prescribing statistically accounted for 3%, 11% and 26% of the link with death rates for the three measures (a statistical estimate, not proof of a pathway).")
rep(o, 'statement', "The number of payments and of doctors paid went with deaths more strongly", "The number of payments and of doctors paid went with death rates more strongly")
rep(o, 'statement', "the authors cannot exclude reverse causation, that companies targeted counties already prescribing a lot and with high death rates;",
    "the authors cannot exclude reverse causation, which they describe as counties with high prescribing and already high death rates being targeted by marketing;")
rep(o, 'magnitude', "Adjusted relative risk of prescription-opioid overdose death per 1-SD increase", "Adjusted relative risk of the prescription-opioid overdose death rate per 1-SD increase")
rep(o, 'magnitude', "Share of the link through prescribing (Table 4)", "Percentage mediated by prescribing, a statistical estimate (Table 4)")
rep(o, 'plain', "In counties where these payments were more common, more people died of prescription-opioid overdoses a year later, and doctors there prescribed more opioids. How many payments were made mattered more than how many dollars were spent.",
    "In counties where these payments were more common, the death rate from prescription-opioid overdoses was higher a year later, and doctors there prescribed more opioids. How many payments were made went with death rates more strongly than how many dollars were spent.")
o['evidence'][8]['locator'] = "Discussion > Limitations, 1st paragraph"
o['evidence'].append(dict(reference="hadland_2019", study_card="sc_hadland_2019", page="PMC HTML", locator="Discussion, 2nd paragraph",
  locate="already experiencing elevated mortality from overdoses are subsequently targeted by pharmaceutical company marketing",
  extracted="The authors name the possibility of reverse causality: that counties with high opioid prescribing rates and already elevated overdose mortality are subsequently targeted by drug-company marketing; they add that further marketing to doctors in such counties would itself be concerning.",
  source_read="PMC full text PMC6484875", **AN))
o['version'] = '0.2.0'
o['changelog'].append({"version": "0.2.0", "date": "2026-12-18", "change": "Fix pass after checker 1263 (AI reader 1253): relative risks are of death rates, not counts; the mediation shares are a statistical estimate, not an explanation; the targeting form of reverse causation re-anchored at the Discussion's 2nd paragraph (new anchor) after the corrected limits anchor dropped it."})
so = s['claims']['cl_opi_marketing_deaths']
so['short'] = "Possibly, as a link between places. Across 2,208 US counties, more drug-company opioid payments to doctors (meals, travel, fees) went with higher prescription-opioid overdose death rates a year later."
s['tf']['prescription-opioids'][0]['statement'] = "In a US study, counties where doctors got more drug-company opioid payments had higher prescription-opioid overdose death rates a year later."
s['tf']['prescription-opioids'][0]['why'] = "Across 2,208 counties, more payments per person went with higher death rates. It is a link between counties, not proof that payments caused the deaths."
s['tf']['prescription-opioids'][1]['statement'] = "In a US county study, the dollars drug companies spent on doctors linked to overdose death rates more strongly than the number of payments."
s['tf']['prescription-opioids'][1]['why'] = "It was the other way round: the number of payments per person went with death rates more strongly than the dollars spent. It is a county link, not proof of cause."
# ---------- cocaine
k = C['cl_coc_appetite_body_fat']
rep(k, 'statement', "Men dependent on cocaine did not report eating less than men who used no drugs, yet they carried less body fat.",
    "Men dependent on cocaine did not report eating less than men without drug problems, were not clearly thinner by weight for height, yet carried less body fat.")
rep(k, 'statement', "were compared with 30 age-matched men with no personal or family history of psychiatric or substance use disorder.",
    "were compared with 30 age-matched men with no personal or family history of psychiatric or substance use disorder, who used no drugs regularly other than tobacco (13% smoked at the time and 57% had smoked in the past; 53% had tried cannabis socially but never regularly).")
rep(k, 'statement', "Yet weight for height (body mass index), waist-hip ratio and skinfolds did not differ between the groups:",
    "Yet weight for height (body mass index), waist-hip ratio and skinfolds showed no clear difference between the groups:")
rep(k, 'statement', "with no difference in fat-free or lean mass.", "with no clear difference in fat-free or lean mass.")
rep(k, 'statement', "and did not differ between men in the cocaine group with or without opiate or alcohol dependence.",
    "and showed no clear difference between men in the cocaine group with or without opiate or alcohol dependence.")
rep(k, 'statement', "The authors read this as cocaine disturbing how the body regulates fat rather than suppressing appetite;",
    "The authors read this as a disturbance of how the body regulates fat, challenging the idea that cocaine lowers weight through a general suppression of appetite;")
rep(k, 'statement', "Limits: 65 men, no women, one city, one time point; diets were self-reported;",
    "Limits: 65 men, no women, one city, one time point; diets were self-reported, which the authors note is open to measurement error;")
rep(k, 'statement', "The paper's discussion speaks of reductions in body weight although its results found no difference in body mass index.",
    "The paper's discussion speaks of reductions in body weight although its results found no clear difference in body mass index.")
rep(k, 'plain', "than 30 men who used no drugs, and had less control over their eating.", "than 30 men without drug problems (some of whom smoked tobacco), and had less control over their eating.")
rep(k, 'plain', "Their weight for height was the same as the other men's, yet body scans showed they carried less fat, with the same muscle and lean tissue.",
    "They were not clearly thinner by weight for height than the other men, yet body scans showed they carried less fat, with no clear difference in lean tissue.")
rep(k, 'magnitude', "BMI, waist-hip ratio, skinfolds no difference;", "BMI, waist-hip ratio, skinfolds no clear difference;")
rep(k, 'magnitude', "fat-free (p = 0.853) and lean mass (p = 0.918) no difference.", "fat-free (p = 0.853) and lean mass (p = 0.918) no clear difference.")
rep(k, 'comparator', "Men who used no drugs regularly", "Men without drug problems who used no drugs regularly other than tobacco")
k['evidence'][7]['locator'] = "Discussion > Conclusion, 1st paragraph"
k['evidence'].append(dict(reference="ersche_2013", study_card="sc_ersche_2013", page="PMC HTML", locator="Methods > Study sample, 3rd paragraph",
  locate="Thirteen percent were current tobacco smokers and 57% reported past tobacco smoking habits",
  extracted="Healthy volunteers were screened and none met criteria for drug or alcohol abuse or dependence; Thirteen percent were current tobacco smokers and 57% past smokers; 53% had social experiences with cannabis but never used it regularly; none took prescribed or illicit drugs regularly, and urine on the testing day was negative for illicit substances.",
  source_read="PMC full text PMC3863945", **AN))
k['evidence'].append(dict(reference="ersche_2013", study_card="sc_ersche_2013", page="PMC HTML", locator="Discussion, 1st paragraph",
  locate="our findings challenge the widely held assumptions that cocaine use leads to weight loss",
  extracted="The authors write that cocaine use was associated with reductions in body weight remarkably specific to fat mass, with lean mass not differing, and a trend towards lower leptin; they say the findings challenge the assumption that cocaine leads to weight loss through a global suppression of appetite and suggest a profound metabolic alteration (editors' note: the Results found no BMI difference).",
  source_read="PMC full text PMC3863945", **AN))
k['evidence'].append(dict(reference="ersche_2013", study_card="sc_ersche_2013", page="PMC HTML", locator="Discussion, 3rd paragraph",
  locate="the FFQ is a self-report measure and therefore susceptible to measurement error",
  extracted="The authors note the food-frequency questionnaire is a self-report measure open to measurement error and that objective nutritional biomarkers would have been desirable; citing earlier studies, they judge such reports reliable in non-treatment-seeking drug users and read the data as overeating that predates recovery.",
  source_read="PMC full text PMC3863945", **AN))
k['version'] = '0.2.0'
k['changelog'].append({"version": "0.2.0", "date": "2026-12-18", "change": "Fix pass after checker 1263 (AI reader 1253): the comparison men used no drugs regularly other than tobacco (13% smoked), not 'no drugs'; no-difference results now 'no clear difference', never 'the same'; the self-report caveat, the authors' 'reductions in body weight' and their reading against appetite suppression re-anchored at the source (Discussion 1st and 3rd paragraphs) with the comparison group's description (Methods, 3rd paragraph), three new anchors; the short line now answers 'stay thin'."})
sk = s['claims']['cl_coc_appetite_body_fat']
sk['short'] = "No. In Cambridge, 35 men dependent on cocaine were not clearly thinner by weight for height than 30 men without drug problems, and said they ate more fat."
sk['but'] = "Body scans still found less body fat in the cocaine group. Diets were self-reported, and most of the cocaine group also depended on other drugs, in 65 men measured once."
sk['how'][2] = "Body scans found less fat and no clear difference in lean tissue; ordinary measures such as weight for height and waist size showed no clear difference."
sk['rate'] = "One small study of 65 men in one UK city, measured once: diets were self-reported, and most of the cocaine group also depended on other drugs."
s['tf']['cocaine'][1]['why'] = "Their weight for height showed no clear difference. Only body scans showed less fat, with no clear difference in lean tissue."
json.dump(c, open(P, 'w'), indent=1, ensure_ascii=False); open(P, 'a').write('\n')
json.dump(s, open(S, 'w'), indent=1, ensure_ascii=False); open(S, 'a').write('\n')
for kk, v in s['claims'].items(): print(kk, len(v['short'].split()), len(v['but'].split()))
for p, l in s['tf'].items():
    for x in l: print(p, len(x['statement'].split()), x['answer'])
