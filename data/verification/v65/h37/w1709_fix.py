"""Writer 1709, batch h37: fix pass after checker 1719. Run once: python3 -I data/verification/v65/h37/w1709_fix.py"""
import json, copy
D = '2026-12-18'
BY = 'AI reader 1709 (v65 writer), from the PMC full text'

def load(f):
    return json.load(open(f))

def save(f, d):
    open(f, 'w').write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')

def rep(c, field, old, new):
    s = c[field]
    assert s.count(old) == 1, (c['id'], field, old)
    c[field] = s.replace(old, new)

def bump(c, change):
    a, b, p = c['version'].split('.')
    v = f'{a}.{b}.{int(p)+1}'
    c['version'] = v
    c['changelog'].append({'version': v, 'date': D, 'change': change})

def new_anchor(c, ref, locator, locate, extracted, role):
    tmpl = next(a for a in c['evidence'] if a['reference'] == ref)
    a = {k: tmpl[k] for k in ('reference', 'study_card', 'page')}
    a.update({'locator': locator, 'locate': locate, 'extracted': extracted, 'role': role,
              'anchor_status': 'ai-located', 'located_by': BY, 'located_on': D,
              'source_read': tmpl['source_read']})
    c['evidence'].append(a)

# ---------- cannabis ----------
f = 'data/claims/cannabis.json'; d = load(f)
c = next(x for x in d if x['id'] == 'cl_can_medical_laws_opioid_prescriptions')
rep(c, 'statement', 'the strong fentanyl link may reflect the rise in fentanyl deaths during the study years rather than a tie specific to cannabis;',
    'it is not clear whether the strong fentanyl link is specific to cannabis or reflects the rise in fentanyl use and deaths during the study years;')
rep(c, 'statement', 'and write that cannabis has not been shown to work well for pain, so people',
    'and write that because how well cannabis works for pain has not been well established, people')
rep(c, 'plain', 'the US drug plan for people over 65 and people with disabilities',
    'the US drug plan for people aged 65 or older and people with disabilities')
rep(c, 'plain', 'also note that cannabis has not been shown to work well for pain, and that it carries harms of its own.',
    'also write that how well cannabis works for pain has not been well established, and point to harms of cannabis named in other work.')
new_anchor(c, 'hsu_2021', 'Abstract > Conclusions',
    'While the associations documented cannot be assumed to be causal',
    'The authors conclude that higher medical and recreational storefront dispensary counts are associated with reduced opioid related death rates, particularly from synthetic opioids such as fentanyl, and that while the associations cannot be assumed to be causal, they suggest a potential association.',
    'qualifies')
bump(c, 'Fix pass after checker 1719 (AI reader 1709 (v65 writer)): the causal caveat re-anchored at the abstract\'s Conclusions (new anchor); the fentanyl caveat worded as the authors\' \'not clear whether\'; the pain sentence worded as \'not well established\'; Medicare age as 65 or older in the plain paragraph. No figure or rating changed.')
save(f, d)

# ---------- amphetamine ----------
f = 'data/claims/amphetamine.json'; d = load(f)
c = next(x for x in d if x['id'] == 'cl_amph_smart_drugs')
rep(c, 'statement', "found that healthy young adults did worse, not better, after a 'smart drug' than after a dummy pill, though they worked longer.",
    "found that healthy young adults reached answers of lower value, not higher, on 'smart drugs' (three drugs taken together) than on a dummy pill, though they worked longer.")
rep(c, 'statement', 'People who did better than average on the dummy pill tended to fall below average on the drugs, and those below average tended to rise, mainly by spending more effort (correlations',
    'People whose moves gained more than average on the dummy pill tended to fall below average on the drugs, and those below average tended to rise; the authors write that those below average gained merely because they spent more effort (more time) (correlations')
rep(c, 'plain', 'and people who did best on the dummy pill tended to drop below average on the drugs.',
    'and people whose moves gained more than average on the dummy pill tended to drop below average on the drugs.')
new_anchor(c, 'bowman_2023', 'Discussion, 3rd and 4th paragraphs',
    'did increase their effort quality merely because they spent more effort',
    'The authors write that a person with above-average gain in value per move on placebo tended to be below average on methylphenidate, dextroamphetamine and modafinil, and a person below average on placebo tended to be above average on the drugs; they attribute the reversal to more erratic choices, which disproportionally affected above-average participants, while those below average on placebo increased their effort quality merely because they spent more effort (more time).',
    'supports')
bump(c, 'Fix pass after checker 1719 (AI reader 1709 (v65 writer)): the reversal of gain per move re-anchored at the Discussion (new anchor), worded as gain per move, with \'merely because they spent more effort\' as the authors\' reading; the opening sentence names the value result as the three drugs taken together. No figure or rating changed.')
save(f, d)

# ---------- heroin ----------
f = 'data/claims/heroin.json'; d = load(f)
c = next(x for x in d if x['id'] == 'cl_opi_swiss_prescribed_heroin')
rep(c, 'plain', 'showed the opposite link: charges came about 2.6 times as often in the period before treatment as during it, allowing for age, gender, housing and health. Most charges were for shoplifting and other property crime, few for violence, and a quarter of the people were themselves recorded by police as victims of violent crime.',
    'showed fewer charges during treatment than before it: the charge rate before treatment was about 2.6 times the rate during it, allowing for age, gender, housing and health. The largest group of charges, 118 of 259, was property crime, mostly shoplifting; 33 were for violence. A quarter of the people were themselves recorded by police as victims of violent crime, and the paper gives no rate in other people to compare.')
bump(c, 'Fix pass after checker 1719 (AI reader 1709 (v65 writer)): plain paragraph gives property crime as the largest group (118 of 259), not most charges, words the 2.6 as a ratio of rates rather than \'the opposite\', and says no comparison rate is given for victims. Anchors unchanged.')
save(f, d)

# ---------- lines ----------
f = 'data/verification/v65/h37/w1709_simple.json'; s = load(f)
L = s['claims']
L['cl_can_medical_laws_opioid_prescriptions']['short'] = "No: across 812 US counties, more cannabis stores went with lower opioid death rates, by the authors' reading about 17 in 100 lower from one store to two."
a = L['cl_amph_smart_drugs']
a['but'] = 'One lab puzzle and single pills in 40 healthy young adults: it does not show what daily use does to studying or work.'
a['how'][2] = 'People whose moves gained more than average on the dummy pill tended to fall below average on the drugs; those below average tended to rise.'
tf = s['tf']
for card in tf['fentanyl-and-analogues']:
    if card['answer'] is True:
        card['why'] = 'Deaths from fentanyl-type opioids showed the strongest link. The authors say it is not clear whether this is specific to cannabis or reflects how fast those deaths rose.'
for card in tf['general']:
    if card['answer'] is True:
        card['why'] = 'A quarter had police records as victims of a violent crime in three years; the paper gives no rate in other people to compare.'
tf['cannabis'].append({'claim': 'cl_can_medical_laws_opioid_prescriptions',
    'statement': 'In 2018, most counties in the US states that allowed cannabis stores had no store at all.',
    'answer': True,
    'why': '449 of the 812 counties had no storefront cannabis store listed. Counties were compared, not people.'})
tf['prescription-opioids'].append({'claim': 'cl_can_medical_laws_opioid_prescriptions',
    'statement': 'In US states with open medical cannabis dispensaries, Medicare filled fewer daily doses of every kind of opioid painkiller.',
    'answer': False,
    'why': 'Hydrocodone and morphine were lower, but oxycodone and methadone showed no clear difference. Whole states were compared, so these are links.'})
tf['heroin'].insert(2, {'claim': 'cl_can_medical_laws_opioid_prescriptions',
    'statement': 'In US counties, more recreational cannabis stores went clearly with fewer heroin deaths.',
    'answer': False,
    'why': 'Recreational stores showed no clear link with heroin deaths, though more medical stores went with fewer. Counties were compared, not people.'})
tf['methadone-buprenorphine'].append({'claim': 'cl_opi_swiss_prescribed_heroin',
    'statement': "In Switzerland's prescribed-heroin programme, more than a third of those who left with a recorded reason moved on to methadone treatment.",
    'answer': True,
    'why': 'Of 1031 who left with a recorded reason, 37 in 100 went to methadone and 22 in 100 to treatment aiming at stopping opioids.'})
tf['amphetamine'].insert(0, {'claim': 'cl_amph_smart_drugs',
    'statement': 'Across dozens of lab studies, a single dose of amphetamine gave healthy adults large gains on thinking tests.',
    'answer': False,
    'why': 'Pooled lab studies of amphetamine or methylphenidate found at most small gains, and studies that found nothing may never have been published.'})
save(f, s)
print('done')
