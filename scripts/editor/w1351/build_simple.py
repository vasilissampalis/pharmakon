#!/usr/bin/env python3
"""Writer 1351 (batch h30): builds data/verification/v65/h30/w1351_simple.json."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
T = "Myths and facts"
claims = {
 "cl_psi_shop_edibles": {
  "q": "Do 'magic mushroom' gummies sold in shops contain magic mushrooms?",
  "pages": ["psilocybin", "drug-checking"],
  "short": "Not in this test. None of 12 'magic mushroom' sweets bought in shops in Portland, Oregon, held psilocybin, and 8 held ingredients their labels did not list.",
  "but": "Only 12 products from one US city, bought once; it shows what was in them, not how common this is or what happened to people who ate them.",
  "how": [
   "Three held psilocin, the compound the body makes from psilocybin, but none of the mushroom's other compounds, which suggests it was made in a lab.",
   "Two held man-made psychedelic compounds that do not come from mushrooms; the authors write that their effects and poisoning risks are unknown.",
   "Others held caffeine, kava or cannabis compounds including THC, and 4 held no active ingredient the tests could find.",
   "The paper cites US health officials: in 2024, products like these were linked with 180 emergency cases, 73 hospital stays and 3 deaths."
  ],
  "how_src": [["vanbreemen_2025"], ["vanbreemen_2025"], ["vanbreemen_2025"], ["vanbreemen_2025"]],
  "rate": "Very low: one small lab test of 12 products from shops in one US city. The chemistry is careful, but it cannot say how common this is elsewhere.",
  "myth_section": "m-psychedelics",
  "topic": T
 },
 "cl_gen_antidepressant_warnings_youth": {
  "q": "Did warnings about antidepressants and suicidal thoughts protect young people?",
  "pages": ["general"],
  "short": "Not as hoped. After the 2003 US warnings, young people took fewer antidepressants, and poisonings with medicines, a stand-in for suicide attempts, rose 22 to 34% above earlier trends.",
  "but": "It follows whole populations over time, so it shows a link, not proof the warnings caused it; the rise was small in real numbers, and suicide deaths did not change.",
  "how": [
   "In the second year after the warnings, antidepressant use was 31% below the earlier trend in 10- to 17-year-olds and 24% below in 18- to 29-year-olds.",
   "That meant about 2 more poisonings per 100,000 10- to 17-year-olds and 4 more per 100,000 18- to 29-year-olds, treated in hospital or emergency care.",
   "Adults aged 30 to 64, who were not the warnings' target, used fewer antidepressants too, but their poisonings did not clearly rise.",
   "The paper says the warnings rested on trials where young people on antidepressants reported suicidal thoughts or behaviour about twice as often as on dummy pills; those trials were not built to measure this."
  ],
  "how_src": [["lu_2014"], ["lu_2014"], ["lu_2014"], ["lu_2014"]],
  "rate": "Low: a very large study following 11 US health plans before and after the warnings. Other changes at the time could play a part, and hospital poisonings only stand in for suicide attempts.",
  "myth_section": "m-policy",
  "topic": T
 },
 "cl_opi_appointment_time": {
  "q": "Do doctors prescribe strong painkillers based only on your pain?",
  "pages": ["prescription-opioids"],
  "short": "Not only. In 678,319 US primary care visits for new pain, doctors prescribed opioids at 4.0% of their first three appointments, against 5.3% of the 19th to 21st.",
  "but": "A link, not proof: the study could not see how bad each person's pain was, so it cannot say which prescriptions were right or wrong.",
  "how": [
   "Each doctor was compared with themselves at different times of day, allowing for patients' age, sex, insurance and type of pain.",
   "Opioid prescribing also rose when appointments ran late: 4.4% when under 10 minutes late, against 5.2% when an hour or more late, at the same hour of day.",
   "Anti-inflammatory painkillers and physiotherapy referrals did not rise over the day; the authors say this fits tiredness or time pressure but cannot prove why.",
   "The authors note, from other studies, that even short opioid prescriptions can play a part in long-term opioid use."
  ],
  "how_src": [["neprash_2019"], ["neprash_2019"], ["neprash_2019"], ["neprash_2019"]],
  "rate": "Low: a very large study of real visits in one US data set from 2017, but it shows a link only. Pain severity was not recorded, and patients seen later may differ.",
  "myth_section": "m-opioids",
  "topic": T
 }
}
tf = {
 "psilocybin": [
  {"claim": "cl_psi_shop_edibles",
   "statement": "In a lab test of 12 'magic mushroom' sweets bought in shops in one US city, most contained psilocybin, the mushroom's main active compound.",
   "answer": False,
   "why": "None of the 12 held psilocybin, not even one whose label said it did. It was a small test in one city."},
  {"claim": "cl_psi_shop_edibles",
   "statement": "Some shop 'magic mushroom' gummies tested in one US city held man-made psychedelic compounds that do not come from mushrooms.",
   "answer": True,
   "why": "Two of the 12 held lab-made tryptamines not found in magic mushrooms, whose effects and poisoning risks are unknown, the authors write."}
 ],
 "drug-checking": [
  {"claim": "cl_psi_shop_edibles",
   "statement": "In one US lab test, the labels on shop 'magic mushroom' sweets reliably listed what was inside.",
   "answer": False,
   "why": "8 of 12 held ingredients their labels did not list, such as caffeine, kava, THC or man-made tryptamines. Only 12 products from one city were tested."},
  {"claim": "cl_psi_shop_edibles",
   "statement": "In one US lab test, a third of shop 'magic mushroom' sweets showed no active ingredient at all.",
   "answer": True,
   "why": "The tests found no active compound in 4 of the 12 sweets. The study was small and in one city."}
 ],
 "general": [
  {"claim": "cl_gen_antidepressant_warnings_youth",
   "statement": "After the 2003 US warnings about antidepressants in young people, their poisonings with medicines fell, a large US study found.",
   "answer": False,
   "why": "They rose above earlier trends, by about 22% in 10- to 17-year-olds and 34% in 18- to 29-year-olds, as antidepressant use fell. The study shows a link, not proof of cause."},
  {"claim": "cl_gen_antidepressant_warnings_youth",
   "statement": "After the US warnings aimed at young people, antidepressant use also fell among adults aged 30 to 64, a US study found.",
   "answer": True,
   "why": "It was 14.5% below the earlier trend in the second year, in 11 US health plans. Their poisonings with medicines did not clearly rise."}
 ],
 "prescription-opioids": [
  {"claim": "cl_opi_appointment_time",
   "statement": "In a large US study, doctors were equally likely to prescribe opioids for new pain early and late in their working day.",
   "answer": False,
   "why": "They prescribed opioids at 4.0% of their first three appointments and 5.3% of the 19th to 21st. It shows a link; pain severity was not recorded."},
  {"claim": "cl_opi_appointment_time",
   "statement": "In a large US study, opioid prescribing for new pain rose when appointments ran an hour or more late.",
   "answer": True,
   "why": "It was 5.2% at appointments an hour or more late, against 4.4% at those under 10 minutes late, at the same hour of day. This is a link, not proof of cause."}
 ]
}
out = ROOT / "data/verification/v65/h30/w1351_simple.json"
json.dump({"claims": claims, "tf": tf}, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for k, v in claims.items():
    print(k, "q", len(v["q"].split()), "short", len(v["short"].split()), "rate", len(v["rate"].split()))
for p, L in tf.items():
    for c in L: print(p, len(c["statement"].split()), c["answer"])
