"""Writer 1156 fix pass after checker 1164 (v65 h23): follow corrections, add new anchors."""
import json
P = 'data/claims/_incoming/v65_w1156.json'
d = json.load(open(P, encoding='utf-8'))
C = {c['id']: c for c in d}
DATE = '2026-12-11'
BY = 'AI reader 1156 (v65 writer), from the PDF (fix pass after checker 1164)'

def rep(obj, key, a, b):
    assert a in obj[key], (key, a[:60]); obj[key] = obj[key].replace(a, b)

def anchor(ref, card, page, loc, locate, ext, role, src):
    return {"reference": ref, "study_card": card, "page": page, "locator": loc, "locate": locate, "extracted": ext,
            "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": DATE, "source_read": src}

H = "PDF PDFs/Nicotine/hernn_2002_ana_10277.pdf, printed pp. 276-284 (all pages, as prepared page text)"
PU = "PDF PDFs/Nicotine/pullan_1994_NEJM199403243301202.pdf (scan; OCR page text pp. 811-815, numbers checked on page pictures of pp. 811 and 813 at 150 dpi)"
NW = "PDF PDFs/Nicotine/newhouse_2012_WNL_0b013e31823efcbb.pdf, printed pp. 91-101 (as prepared page text; online supplement not read)"
R = "PDF PDFs/Cocaine/reid_2019_s40463_019_0337_8.pdf, PDF pp. 1-7 (as prepared page text; Additional files not read)"

# ---- cl_nic_parkinson: Table 1 adjustment, whole table from the page picture
c = C['cl_nic_parkinson']
c['evidence'].append(anchor('hernan_2002', 'sc_hernan_2002', 'p. 278', 'Table 1, Adjustment column, all rows (read on the page picture at 150 dpi)',
    'Case–control study nested within a well-defined cohort with prospective data collection',
    "Table 1 lists the adjustment of each smoking study, case-control and cohort; every adjustment listed is age, gender or both, with at most a few further factors (race, education, coffee, alcohol, centre, pesticide exposure and others), or not specified, none, or a twin design. Editors' count from the page picture, 48 rows: 16 adjusted for age and gender only (12 case-control and all 4 cohort studies), 1 for age only, 4 not specified or none, 2 twin studies, and 25 for age, often gender, and one to three further factors; only 2 list coffee or alcohol.",
    'qualifies', H))
rep(c, 'statement', "most smoking studies adjusted only for age and sex;",
    "the smoking studies adjusted for little beyond age and sex (16 of 48 for age and sex only, most others for one to three further factors, 4 not specified or none; editors' count from Table 1);")
g = c['grade']['domains']['risk_of_bias']
g['note'] = g['note'].replace("most adjusted only for age and sex", "adjustment little beyond age and sex (16 of 48 for age and sex only, editors' count)")
c['grade']['reasoning'] = c['grade']['reasoning'].replace("little adjustment", "little adjustment beyond age and sex")

# ---- cl_nic_medicine_trials
c = C['cl_nic_medicine_trials']
c['evidence'] += [
    anchor('pullan_1994', 'sc_pullan_1994', 'p. 814', 'Discussion, 2nd paragraph',
        'The greater frequency of side effects in the nicotine group may have suggested',
        "The authors say most patients tolerated nicotine given in stepwise increments, although many had side effects; the greater frequency of side effects on nicotine may have suggested to patients that they were receiving nicotine and may have influenced the subjective assessments of colitis, although many had no side effects and the physicians making the clinical assessments stayed unaware of group assignments.",
        'qualifies', PU),
    anchor('pullan_1994', 'sc_pullan_1994', 'p. 814', 'Discussion, 4th paragraph',
        'will become an established treatment for patients with ulcerative colitis awaits further investigation',
        "The authors write that whether nicotine will become an established treatment for ulcerative colitis awaits further investigation, and that a better understanding of how it acts could lead to alternatives more acceptable than nicotine itself.",
        'qualifies', PU),
    anchor('pullan_1994', 'sc_pullan_1994', 'p. 811', 'Footnotes: affiliations and support',
        'Supported in part by Kabi Pharmacia, which provided the transdermal nicotine',
        "The study was supported in part by Kabi Pharmacia, which provided the nicotine patches; one author (U.S.) is listed at Kabi Pharmacia Therapeutics, Helsingborg, Sweden.",
        'qualifies', PU),
    anchor('newhouse_2012', 'sc_newhouse_2012', 'p. 91', 'Footnote, Study funding',
        'Pfizer Inc provided the transdermal nicotine patches',
        "Study funding: the US National Institutes of Health (NIA and NIGMS); Pfizer Inc provided the nicotine patches.",
        'qualifies', NW),
    anchor('newhouse_2012', 'sc_newhouse_2012', 'p. 98', 'Figure 3 legend, panel B',
        'nicotine-treated group showing a significant improvement over time in delayed word recall accuracy',
        "Delayed word recall accuracy on the Cognitive Drug Research battery, change from baseline (n = 67): a significant effect of nicotine treatment (F1,70 = 5.92, p = 0.018), the nicotine group improving over time in delayed word recall accuracy compared with the placebo group.",
        'supports', NW)]
rep(c, 'magnitude', "differences nicotine minus placebo: global grade 0.7 better (P < 0.001), stools 1.6 fewer a day (P = 0.008), urgency 1.7 (P = 0.009), histology 0.6 (P = 0.03), sigmoidoscopy 0.3 (P = 0.19)",
    "differences nicotine minus placebo at the end (negative favours nicotine, except well-being): global grade -0.7 (P < 0.001), stool frequency -1.6 a day (P = 0.008), fecal urgency -1.7 (P = 0.009), abdominal pain -0.3 (P = 0.05), histology -0.6 (P = 0.03); not significant: blood in stool -0.3 (P = 0.09), stool consistency -0.2 (P = 0.20), sigmoidoscopy -0.3 (P = 0.19), well-being +0.8 (P = 0.13)")
rep(c, 'statement', "with greater improvement in the doctor's overall grade (P < 0.001), stool frequency (1.6 fewer a day, P = 0.008), abdominal pain (P = 0.05), urgency (P = 0.009) and biopsy findings (P = 0.03)",
    "with greater improvement on nicotine in the doctor's overall grade (0.7 points lower, P < 0.001), stool frequency (1.6 fewer a day, P = 0.008), abdominal pain (P = 0.05), urgency (1.7 points lower, P = 0.009) and biopsy findings (0.6 points lower, P = 0.03)")

# ---- cl_coc_surgery
c = C['cl_coc_surgery']
c['evidence'] += [
    anchor('reid_2019', 'sc_reid_2019', 'PDF p. 2', 'Methods, 1st paragraph',
        'An email list of active members of the Canadian Society of Otolaryngology',
        "An online questionnaire went to an email list of active members of the Canadian Society of Otolaryngology-Head and Neck Surgery in English and French, with a hyperlink to a short anonymous survey; a single reminder was sent 6 weeks later and the survey stayed open 8 weeks; participation was voluntary; only practising staff surgeons were included, residents and fellows excluded.",
        'supports', R),
    anchor('reid_2019', 'sc_reid_2019', 'PDF p. 6', 'Discussion, 2nd paragraph',
        'safety of cocaine when used as recommended in nasal surgery has not been',
        "The authors write that the safety of cocaine when used as recommended in nasal surgery has not been well investigated, and that the most commonly reported complications include arrhythmia, hypertension and cardiac arrest.",
        'qualifies', R),
    anchor('reid_2019', 'sc_reid_2019', 'PDF p. 7', 'Declarations: Funding; Competing interests',
        'All aspects of this study were self-funded',
        "Funding: all aspects of the study were self-funded. Competing interests: the authors declare none.",
        'qualifies', R)]
rep(c, 'statement', "funding not stated in the pages read)", "self-funded; the authors declare no competing interests)")
rep(c, 'statement', "their survey may overestimate harms because surgeons with bad experiences may be more likely to answer;",
    "their survey may overestimate harms because surgeons with bad experiences may be more likely to answer, and that the 19% response was lower than most earlier surveys on the topic though above average for electronic surveys of the society's members;")

for c in d:
    c['version'] = '0.3.0'
c0 = {'cl_nic_parkinson': "Fix pass after checker 1164 (AI reader 1156): the adjustment limit corrected from Table 1 read whole on the page picture (16 of 48 studies adjusted for age and sex only, most others for one to three more factors; the earlier 'most adjusted only for age and sex' was wrong), with a new anchor (p. 278); rate line and grade note follow. Verification back to draft until the new anchor is checked.",
      'cl_nic_medicine_trials': "Fix pass after checker 1164 (AI reader 1156): signs of the colitis differences followed through statement and magnitude (negative favours nicotine); five new anchors keep details outside the checked packets (side effects may have revealed the patch and the established-treatment caveat, p. 814; Kabi Pharmacia support and author, p. 811; Newhouse funding, p. 91; delayed word recall, p. 98). New myth-or-fact card in place of the removed one.",
      'cl_coc_surgery': "Fix pass after checker 1164 and the editor's sample (AI reader 1156): funding corrected to self-funded with no competing interests (new anchor, PDF p. 7); new anchors for the survey's method (PDF p. 2) and the authors' note that safety as recommended is not well investigated (PDF p. 6); response-rate context added from the corrected anchor."}
for c in d:
    c['changelog'].append({'version': '0.3.0', 'date': DATE, 'change': c0[c['id']]})
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(P, 'a').write('\n')

# ---- lines
S = 'data/verification/v65/h23/w1156_simple.json'
W = json.load(open(S, encoding='utf-8'))
e = W['claims']['cl_nic_parkinson']
e['rate'] = "Low: dozens of studies agree and the link grows with more smoking, but these studies only watched people, took little beyond age and sex into account, and early Parkinson's changing smoking habits cannot be ruled out."
nic = W['tf']['nicotine']
i = [k for k, t in enumerate(nic) if t['claim'] == 'cl_nic_medicine_trials'][0]
nic.insert(i, {"claim": "cl_nic_medicine_trials",
    "statement": "Non-smokers given nicotine patches for six months in a medical trial kept using nicotine after it ended.",
    "answer": False,
    "why": "In a trial of 74 non-smokers with mild memory problems, no one kept using nicotine afterwards. It was one small trial."})
json.dump(W, open(S, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(S, 'a').write('\n')
print('done')
