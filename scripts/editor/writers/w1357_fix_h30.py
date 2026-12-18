#!/usr/bin/env python3
"""Fix pass, writer 1357, batch h30 (after checker 1367): carry corrections through, add new anchors, replace weak cards."""
import json
CL = 'data/claims/_incoming/v65_w1357.json'
SI = 'data/verification/v65/h30/w1357_simple.json'
D = '2026-12-18'
def anchor(ref, card, loc, locate, ext, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate, "extracted": ext,
            "role": role, "anchor_status": "ai-located", "located_by": "AI reader 1357 (v65 writer), from the PMC full text (fix pass)",
            "located_on": D, "source_read": src}
def rep(c, field, old, new):
    assert old in c[field], (c['id'], field, old[:60])
    c[field] = c[field].replace(old, new)
LS = "PMC full text PMC7310070 (open-access HTML as saved for round h30: all sections and tables; figures not read)"
TS = "PMC full text PMC2756407 (open-access HTML as saved for round h30: all sections and tables; figures not read)"
cl = json.load(open(CL, encoding='utf-8'))
by = {c['id']: c for c in cl}

c = by['cl_alc_sleepless_driving']
c['evidence'].append(anchor('lowrie_2020', 'sc_lowrie_2020', 'Methods, 4th paragraph',
    'to produce a target breath alcohol concentration (BrAC) marginally in excess',
    "Alcohol was given as white wine, titrated with the Widmark method to a target breath alcohol marginally above the Scottish driving limit, measured with a Lion Intoxilyzer 9000 breathalyser; participants had 10 minutes to drink it, the level was checked 30 minutes later, and the tests were then done before and after coffee.",
    'supports', LS))
c['evidence'].append(anchor('lowrie_2020', 'sc_lowrie_2020', 'Abstract, Results',
    'Compared to alcohol, sleep deprived mean reaction times were slower (2.86 s vs. 2.34 s)',
    "The abstract gives mean reaction times of 2.86 s after sleep deprivation against 2.34 s after alcohol, and lane-tracking adaptive mean deviation of 0.5 against 0.3; the lane-tracking values do not match Table 2 (0.62 against 0.54), which the answer uses.",
    'supports', LS))
rep(c, 'statement', "In 30 young adult volunteers tested at the University of Dundee, Scotland", "In 30 young adult volunteers in a University of Dundee study, Scotland")
rep(c, 'statement', "or less caffeine than in studies in which caffeine helped, and they cite road studies in France in which caffeine improved night-time driving.",
    "that coffee may help less on shorter drives, or less caffeine than in studies in which caffeine helped.")
rep(c, 'plain', "30 students drove", "30 young adults drove")
rep(c, 'plain', "the authors say the coffee may have been too little or tested too soon; road studies they cite found caffeine helped night-time driving.",
    "the authors say the coffee may have been too little or tested too soon, and that studies using more caffeine found it helped.")
c['grade']['domains']['indirectness']['note'] = c['grade']['domains']['indirectness']['note'].replace("Students aged about 21", "Young adults aged about 21")
c['grade']['reasoning'] = c['grade']['reasoning'].replace("study of students", "study of young adults")

c = by['cl_nic_green_tobacco_sickness']
rep(c, 'statement', "and that protective clothing in Brazil is often of poor quality.",
    "and that protective clothing in Brazil is of poor quality and loses its protection against pesticides after a few washes, which may be similar for nicotine.")
rep(c, 'plain', "Can you get nicotine poisoning without ever smoking? Yes, by handling tobacco leaves. In a survey",
    "Can tobacco workers get nicotine sickness without smoking? It seems so. In a survey")
rep(c, 'plain', "within two days of harvesting. The authors",
    "within two days of harvesting; among men who did not smoke, about 7 in 100 did. The authors")
rep(c, 'plain', "men who smoked the most", "men in the heaviest-smoking group")

c = by['cl_nic_pregnancy_adhd']
c['evidence'].append(anchor('thapar_2009', 'sc_thapar_2009', 'Discussion, 1st paragraph',
    'the association was not accounted for by measured confounds including parent ADHD',
    "The authors summarise that in related mother-child pairs the association of smoking in pregnancy with child ADHD symptoms was not accounted for by measured confounds, including parent ADHD, and that the association was significantly greater in related than unrelated pairs, which they say suggests it might represent an inherited rather than a true environmental risk effect.",
    'supports', TS))
rep(c, 'statement', "and neither was either parent's smoking when the child was 8.", "and neither was the parents' current smoking.")
rep(c, 'statement', "For ADHD diagnoses generated from parent and teacher questionnaires (119 children, 2.1%)", "For ADHD diagnoses (119 children, 2.1%)")
rep(c, 'statement', "smoking was not associated with diagnosis for either parent.",
    "smoking was not associated with diagnosis for either parent; the authors note that so few diagnoses gave little power to detect a difference.")
rep(c, 'statement', ", so the authors cannot completely rule out a womb effect on them, and they cite one similar study that found a link with mothers' but not fathers' smoking (second-hand);",
    ", so the authors cannot completely rule out a womb effect on them;")
c['outcome'] = "ADHD symptoms rated by parents (mother-rated in Thapar; in Langley, with teacher ratings and diagnoses as secondary outcomes); birth weight as a comparison outcome"
c['grade']['domains']['inconsistency']['note'] = "The two studies, with different designs and samples, point the same way; Langley's own teacher ratings leave a gap between mothers and fathers that was not significant."
rep(c, 'plain', "In over 8,000 families in the Avon area, a father's", "In a study in the Avon area with ADHD ratings for 5,719 children, a father's")
rep(c, 'plain', "in a way that points to a direct effect.", "in a way that suggests a direct effect.")

for c in cl:
    c['version'] = '0.2.1'
    c['changelog'].append({"version": "0.2.1", "date": D, "change": "Fix pass after checker 1367 (AI reader 1357): corrections carried through statement, plain and limits; trimmed details either re-anchored (new ai-located anchors) or removed."})
json.dump(cl, open(CL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

s = json.load(open(SI, encoding='utf-8'))
h = s['claims']['cl_nic_green_tobacco_sickness']['how']
h[3] = "Men who did not smoke reported it about twice as often as men in the heaviest-smoking group; the authors say smoking certainly should not be used to prevent it."
for card in s['tf']['nicotine']:
    if card['claim'] == 'cl_nic_green_tobacco_sickness':
        card['statement'] = "In a Brazilian survey of tobacco farm workers, men in the heaviest-smoking group reported tobacco-leaf sickness more often than men who did not smoke."
s['tf']['alcohol'].append({"claim": "cl_alc_sleepless_driving",
    "statement": "In a Scottish simulator study of 30 young adults, people rated their driving as about equally impaired after a sleepless night and after alcohol.",
    "answer": True, "why": "Their own ratings were about the same, yet their measured driving was worse after the sleepless night."})
s['tf']['nicotine'].insert(1, {"claim": "cl_nic_green_tobacco_sickness",
    "statement": "In a Brazilian survey of tobacco farm workers, those who wore protective clothes reported tobacco-leaf sickness less often.",
    "answer": False, "why": "Protective clothes, as workers described them, were not linked with less sickness. Many counted ordinary thick clothes, overalls or plastic as protective."})
json.dump(s, open(SI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('done')
