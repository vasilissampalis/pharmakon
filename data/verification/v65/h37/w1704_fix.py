# Writer 1704, batch h37: fix pass after checker 1714.
import json
CF = 'data/claims/_incoming/v65_w1704.json'
SF = 'data/verification/v65/h37/w1704_simple.json'
d = json.load(open(CF))
c1, c2 = d
def rep(c, f, old, new):
    assert c[f].count(old) == 1, (f, old)
    c[f] = c[f].replace(old, new)
W = 'AI reader 1704 (v65 writer), from the PMC HTML full text'
def anc(ref, loc, locate, ex, src):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ex, "role": "supports", "anchor_status": "ai-located", "located_by": W,
            "located_on": "2026-12-18", "source_read": src}
SP = c1['evidence'][1]['source_read']; SV = c1['evidence'][9]['source_read']; SF2 = c2['evidence'][0]['source_read']
c1['evidence'] += [
 anc('palamar_2025', 'INTRODUCTION > 1st paragraph',
     "confused with 2C series drugs (e.g. 2C-B) as it is a phonetic translation of ‘2C’",
     "The authors write (citing earlier reports) that tusi, typically sold as pink powder and snorted, is commonly confused with 2C series drugs (e.g. 2C-B) because its name is a phonetic translation of '2C'; it is also called 'tucibí' or 'tusibí' (from 2C-B) or 'pink cocaine' ('cocaina rosada'); all these names have the potential to misrepresent the product, as people seeking it may believe it is 2C-B, another 2C drug or cocaine.", SP),
 anc('palamar_2025', 'METHODS > Statistical analysis, 1st paragraph (near the end)',
     "drugs most commonly detected in Tusi samples (i.e. ketamine, cocaine, MDMA and/or methamphetamine)",
     "The co-exposure analysis among people reporting tusi use counted drugs most commonly detected in tusi samples, that is ketamine, cocaine, MDMA and/or methamphetamine.", SP),
 anc('palamar_2025', 'METHODS > Statistical analysis, 1st paragraph (last sentence)',
     "The analysis was not pre-registered and the results should be considered exploratory.",
     "The analysis was not pre-registered and the authors say the results should be considered exploratory.", SP),
 anc('vasquezrodriguez_2026', 'Case Presentation, 9th paragraph',
     "negative antistreptolysin O titers and rheumatoid factor in all patients, made this diagnosis less likely",
     "Rheumatic heart disease was considered; the absence of commissural fusion and rheumatic stigmata, with negative antistreptolysin O titres and rheumatoid factor in all patients, made it less likely. Carcinoid syndrome had a low pretest probability (mainly mitral involvement, no patent foramen ovale, no suggestive symptoms); urinary 5-HIAA, measured in 2 of the 4 (both women), was normal.", SV),
 anc('vasquezrodriguez_2026', 'Case Presentation, 11th paragraph',
     "analysis of the 4 patients revealed disorganized collagen architecture with expansion of the extracellular matrix",
     "Valve tissue from all 4 patients showed disorganised collagen architecture with expansion of the extracellular matrix, without inflammatory infiltration; no Aschoff bodies; special stains and tissue cultures were negative.", SV),
]
c2['evidence'].append(anc('fenton_2022', 'Methods > Study Data and Setting, 1st paragraph',
     "This cohort study used deidentified administrative claims data from the OptumLabs Data Warehouse.",
     "Deidentified administrative claims data from the OptumLabs Data Warehouse: medical and pharmacy claims with diagnosis codes, and eligibility information, for commercial insurance and Medicare Advantage enrollees across US regions.", SF2))

# --- tusi: statement
rep(c1, 'statement', "a US laboratory analysis of samples believed to be 2C-B or tusi that found ketamine as the main ingredient in almost all (95%)",
    "a US laboratory analysis of samples believed to be 2C-B or tusi that suggested ketamine was the main ingredient in almost all (95%)")
rep(c1, 'statement', "which the authors call noteworthy given the name and explain by shared characteristics or overlap with other predictors.",
    "which the authors call noteworthy given the name and say may be because of shared characteristics or could reflect overlap with other predictors.")
rep(c1, 'statement', "and more likely to test positive for cocaine, ketamine or methamphetamine they had not reported using (P = 0.005, < 0.001 and < 0.001)",
    "and, among people who had not reported using the drug in question, testing positive for cocaine, ketamine or methamphetamine went with reporting tusi use (P = 0.005, < 0.001 and < 0.001)")
rep(c1, 'statement', "The authors suggest the contents of tusi in New York may differ from other places.",
    "The authors suggest the contents of tusi in New York may differ from other places, and say it is unknown whether people confuse tusi with 2C drugs; some may seek 2C drugs and unknowingly receive tusi.")
rep(c1, 'statement', "with no known heart disease who had used", "with no known cardiovascular risk factors who had used")
rep(c1, 'statement', "Rheumatic and carcinoid heart disease were judged less likely on tests, valve tissue showed changes like those of serotonin-driven drug valve disease (as once seen with fenfluramine and ergot drugs), and at one year",
    "Rheumatic heart disease was judged less likely on tests and carcinoid disease had a low pretest probability; valve tissue showed disorganised collagen with no inflammation, and the authors call the heart scans, tissue findings and pattern of exposure analogous to classic serotonin-driven drug valve disease; at one year")
rep(c1, 'statement', "The authors propose a possible causal link through serotonin 5-HT2B receptors and call for studies to establish causality.",
    "The authors propose a possible causal link: tusi 'may represent' an emerging cause of drug-induced valve disease through serotonin 5-HT2B receptors, and studies are needed to establish causality.")
rep(c1, 'statement', "saliva shows only the past day or two,", "saliva shows only the past few days (for various drugs typically no more than 48 hours),")
# plain
rep(c1, 'plain', "A US lab found ketamine as the main ingredient in almost all samples sold as tusi or 2C-B, with cocaine rare;",
    "A US lab analysis suggested ketamine was the main ingredient in almost all samples thought to be tusi or 2C-B, with cocaine rare;")
rep(c1, 'plain', "those who did were more likely to test positive in saliva for drugs they had not mentioned, such as cocaine, ketamine or methamphetamine, and a few for fentanyl or prescription opioids. Saliva shows only the last day or two",
    "among people who had not mentioned cocaine, ketamine or methamphetamine, those whose saliva showed one of them were more likely to report tusi, and some people who used tusi had fentanyl or prescription opioids they had not reported. Saliva shows only the last few days")
rep(c1, 'plain', "who had used tusi regularly and developed badly leaking heart valves that needed surgery; all recovered within a year. They suspect tusi, through serotonin, but",
    "who had used tusi regularly and had badly leaking heart valves that had to be replaced; at one year all four were doing well. They suggest tusi may be a cause, through serotonin, but")

# --- opioids
rep(c2, 'plain', "People whose opioids were stopped completely had about the same rates as before.",
    "In people whose opioids were stopped completely, rates were not clearly different from before.")

for c in d:
    c['changelog'].append({"version": "0.2.1", "date": "2026-12-18",
        "change": "Fix pass by AI reader 1704 (v65 writer) after checker 1714: corrections carried through statement, plain and lines; new anchors ai-located" +
        (" (names, co-exposure drugs, pre-registration, differential diagnosis, histology)." if c is c1 else " (claims data source).")})
    c['version'] = '0.2.1'
json.dump(d, open(CF, 'w'), ensure_ascii=False, indent=1); open(CF, 'a').write('\n')

s = json.load(open(SF))
t = s['claims']['cl_ket_tusi_pink_cocaine']
t['short'] = "No. A US lab analysis cited in one paper suggested ketamine was the main ingredient in 95 in 100 samples thought to be tusi or 2C-B; the rest varies."
t['how'][2] = t['how'][2].replace("Saliva shows only the last day or two", "Saliva shows only the last few days")
assert "last few days" in t['how'][2]
o = s['claims']['cl_opi_tapering_long_term_risk']
tf = s['tf']
k = tf['ketamine'][0]; k['why'] = k['why'].replace("last day or two", "last few days"); assert "few days" in k['why']
tf['ketamine'].append({"claim": "cl_ket_tusi_pink_cocaine",
  "statement": "In a New York nightclub study, people whose saliva showed ketamine they had not reported using were more likely to report using tusi.",
  "answer": True,
  "why": "Among people who had not reported ketamine, a positive saliva test for it went with reporting tusi. Saliva cannot tell tusi from taking ketamine separately."})
tf['mdma'].append({"claim": "cl_ket_tusi_pink_cocaine",
  "statement": "Doctors in Colombia have shown that tusi ('pink cocaine'), a mix that often contains MDMA, causes heart-valve damage.",
  "answer": False,
  "why": "They described four people who used tusi regularly and needed heart-valve replacement, and suggest a serotonin link. Four cases cannot show tusi caused it."})
json.dump(s, open(SF, 'w'), ensure_ascii=False, indent=1); open(SF, 'a').write('\n')
