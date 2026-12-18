# Writer 1401 fix pass after checker 1411 (batch h31). Run from the repository root with python3 -I.
import json
P = 'data/claims/_incoming/v65_w1401.json'
d = json.load(open(P))
def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c['id'], field, old[:50]); c[field] = c[field].replace(old, new)
for c in d:
    if c['id'] == 'cl_fent_stimulant_lacing_myth':
        rep(c, 'statement', "such as fentanyl sold as cocaine, because the powders can look alike; participants also described",
            "such as fentanyl sold as cocaine, more likely when sellers rush, and most felt that fentanyl mixed up with powdered cocaine that looks similar is a common route; participants also described")
        rep(c, 'statement', "made more likely by rushing, exhaustion and sellers' own drug use.", "linked by them to exhaustion and sellers' own drug use.")
        rep(c, 'statement', "participants with long experience of both markets thought deliberate adding by high-level suppliers unlikely, because keeping opioid and stimulant markets separate makes more money.",
            "participants extensively familiar with both opioid and stimulant markets believed deliberate adding at high-level drug trafficking organizations unlikely, because keeping opioid and stimulant markets separate makes more money.")
        rep(c, 'plain', "bags of look-alike white powder mixed up", "look-alike powders mixed up")
        rep(c, 'plain', "Those who knew both markets best said doing it on purpose would make no business sense, because keeping the markets apart pays better.",
            "Those who knew both markets best thought it unlikely that big suppliers would do it on purpose, because keeping the markets apart pays better.")
        c['evidence'].append({
            "reference": "kelly_2025", "study_card": "sc_kelly_2025", "page": "PMC HTML", "locator": "Abstract, Results",
            "locate": "Participants extensively familiar with opioid and stimulant drug markets believed intentional contamination",
            "extracted": "Participants extensively familiar with opioid and stimulant drug markets believed intentional contamination at high-level drug trafficking organizations was unlikely, as it would mix the drug markets and harm the profitability of keeping opioid and stimulant markets distinct.",
            "role": "supports", "anchor_status": "ai-located", "located_by": "AI reader 1401 (v65 writer), from the PMC full text",
            "located_on": "2026-12-18", "source_read": "PMC full text PMC12186731 (SSM - Qualitative Research in Health), all sections"})
        c['version'] = '0.1.2'
        c['changelog'].append({"version": "0.1.2", "date": "2026-12-18", "change": "AI reader 1401 (v65 writer) fix pass after checker 1411: the checker's trims of anchors 3 and 8 carried through (rushing as the reason in that paragraph; look-alike powders now rest on anchor 2; 'white' removed; high-level adding 'unlikely', by participants extensively familiar with both markets, on a new anchor in the abstract's Results)."})
    if c['id'] == 'cl_opi_marketing_children':
        rep(c, 'statement', "Opioid makers' own internal documents show plans and campaigns aimed at children and teenagers.",
            "The internal documents of one opioid maker, Janssen (the drug division of Johnson & Johnson), released with those of other makers, show plans and campaigns aimed at children and teenagers; the youth plans and campaigns found are Janssen's (one with Janus).")
        rep(c, 'plain', "Their own documents say no.", "One company's own documents say no.")
        c['version'] = '0.1.2'
        c['changelog'].append({"version": "0.1.2", "date": "2026-12-18", "change": "AI reader 1401 (v65 writer) fix pass after checker 1411: the youth plans and campaigns attributed to Janssen (one with Janus), not to all opioid makers."})
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)

S = 'data/verification/v65/h31/w1401_simple.json'
s = json.load(open(S))
b = s['claims']['cl_gen_drug_busts_overdoses']
b['pages'] = ['general', 'fentanyl-and-analogues']
b['short'] = "No. In San Francisco, a model put the risk of opioid overdose death within 100 metres of a police seizure 1.74 times higher the next day than without one."
b['but'] = "Records show more deaths than expected near seizures, not that seizures caused them: police may work where drug markets and overdoses are already busy."
b['how'][0] = "In San Francisco (2020 to 2023), that model figure was uncertain (1.06 to 2.83); the raised risk lasted a week and showed up at 250 and 500 metres too, fading with time and distance."
s['tf'].pop('heroin', None)
m = s['claims']['cl_opi_marketing_children']
m['rate'] = "Low: Janssen's own papers show what it planned and launched, but the archive holds only what one lawsuit released, some plans may never have been used, and effects on children were not measured."
fen = s['tf']['fentanyl-and-analogues']
for i, x in enumerate(fen):
    if x['claim'] == 'cl_gen_drug_busts_overdoses' and 'biggest the day after' in x['statement']:
        fen[i] = {"claim": "cl_gen_drug_busts_overdoses",
                  "statement": "In the San Francisco study of police seizures, fentanyl was found in most of the opioid overdose deaths counted.",
                  "answer": True,
                  "why": "Fentanyl or a fentanyl analog was found in more than 9 in 10 of the deaths in which an opioid was found, 2020 to 2023."}
s['tf']['methamphetamine'].append({"claim": "cl_fent_stimulant_lacing_myth",
    "statement": "In a US mail-in drug-checking service cited by the Rhode Island study, most meth samples held no fentanyl.",
    "answer": True,
    "why": "The study cites fentanyl in fewer than 1 in 10 meth samples sent in from 2021 to 2023; these figures are second-hand, not measured in the study."})
json.dump(s, open(S, 'w'), indent=1, ensure_ascii=False)

patch = [{"claim": "cl_gen_drug_busts_overdoses", "expect": {"version": "0.2.1"},
  "replace": [
   ["statement", "the risk of a fatal opioid overdose was raised on the day after (relative risk 1.74, 95% CI 1.06 to 2.83)",
    "the model's risk of a fatal opioid overdose was raised on the day after (risk ratio 1.74, 95% CI 1.06 to 2.83, a wide interval)"],
   ["plain", "the risk of dying of an opioid overdose within 100 metres of a police drug seizure was 1.74 times the expected risk the next day, and stayed raised for a week",
    "a statistical model put the risk of dying of an opioid overdose within 100 metres of a police drug seizure at 1.74 times as high the next day as without one (an uncertain figure: anywhere from 1.06 to 2.83), and it stayed raised for a week"]],
  "bump": "patch",
  "change": "AI reader 1401 (v65 writer) fix pass after checker 1411: 1.74 worded as the model's risk ratio with its wide interval, not a measured or expected rate; heroin page dropped from the lines (the study does not separate heroin)."}]
json.dump(patch, open('data/claims/_incoming/patch_v65_w1401_fix.json', 'w'), indent=1, ensure_ascii=False)
