# Claim writer 857: mushrooms, peyote and ayahuasca (items 33–36), 3 December 2026

Four new claims in `data/claims/_incoming/pdf1203_w857.json` (schema valid; grade arithmetic and language checked); plain lines and
nine myth-or-fact items in `857_simple.json`. No existing answer asked these questions, so nothing was patched. Every number was
checked on the PDF page; tables on rendered pages.

## Claims

**33. `cl_psi_addictive`** (section 8; `psilocybin`). **Very low**, single study, describes. Rests on Anthony et al. (1994), read from
its PDF: 4.9% (SE 0.7) of US people aged 15–54 who had ever used psychedelics (examples LSD, peyote, mescaline; mushrooms not named)
had ever met DSM-III-R dependence criteria, against cannabis 9.1, alcohol 15.4, cocaine 16.7, heroin 23.1 (1990–92). Low start,
indirectness −1 (class, not mushrooms; era). Johnson et al. (2018) adds, second-hand: 4 monkeys, old volunteer studies, tolerance, no
withdrawal documented, hallucinogens 0.1% of US treatment admissions. Its "few uses are the norm", "daily use rare" and Schedule IV
comparison have no data behind them; authors tied to Heffter and Usona.

**34. `cl_psi_harms_overall`** (section 6; `psilocybin`). **Very low**, draft resting only on two narrative reviews (van Amsterdam 2011;
Johnson 2018, which quotes it). Low start, risk of bias −2, indirectness −1. UK 1993–2000: 1 mushroom poisoning death against 5,737
heroin; the Dutch death list is not a count (a heroin overdose, a child not described as dying, cases without toxicology, newspaper
sources); Amsterdam ambulance and US emergency and poison-centre counts, all without denominators. Left out: magazine, newspaper-only
and personal-communication figures, and lethal-dose numbers. The paper does not name mistaking poisonous mushrooms as a risk: the
brief asked for it "as the paper names them", so it is not in the answer.

**35. `cl_mesc_peyote_long_term`** (section 9; `mescaline`, substance `mescaline`: the editor files it). **Very low**, single study.
Low start, risk of bias −1 (religion and community inseparable from peyote; current psychiatric disorders excluded), imprecision −1
(intervals reach about −0.5 SD). No worse on 30 test scores, better on 2 of 9 mental-health scales; text misreports Tables 4 and 5.

**36. `cl_aya_long_term`** (section 9; `dmt-ayahuasca`). **Very low**, single study. Low start, risk of bias −2: survivors only, no
adjustment, two separate cross-sectional analyses, 40% lost, funders' members ran it.

## For the editor

- **Anthony et al. (1994) in item 33** was not named in the brief; both reviews rest their dependence statements on it without its
  figures. Confirm or remove its four anchors. Its psychedelic figure would also fit the LSD and mescaline pages.
- All four ids are already on the myths list (`pages.json`). Cross-links worth adding: `cl_psi_emergency` and `cl_xc_difficult_how_common`
  to item 34; `cl_xc_psychedelics_mental_health` (on the mescaline page) to item 35.
- Cards and records against the PDFs: no disagreement in any number used; the cards' editors' calculations (Halpern intervals, Bouso
  standardized differences, Johnson sums) recompute exactly. Records match the bylines and pages.

## Not on file (no DOI printed unless given)

Stone et al. (2007), Drug Alcohol Depend 87:153–163, and Stone et al. (2006), Int J Methods Psychiatr Res 15:116–130 (hallucinogen
dependence soon after first use: the paper that would test item 33 directly); Fantegrossi et al. (2004), Behav Pharmacol 15:149–157;
Isbell et al. (1961), Psychopharmacologia 2:147–159; Griffiths et al. (2011), Psychopharmacology 218:649–665; Lim et al. (2012),
Intern Med J 42:1268–1269; Studerus et al. (2010), doi:10.1177/0269881110382466; Fábregas et al. (2010), Drug Alcohol Depend
111:257–261; Halpern & Pope (1999), Drug Alcohol Depend 53:247–256.
