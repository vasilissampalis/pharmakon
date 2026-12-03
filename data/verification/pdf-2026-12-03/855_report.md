# Claim writer 855: psychedelics and mental health, bad trips, trial blinding, ecstasy research (items 26–29), 3 December 2026

Files: `data/claims/_incoming/patch_pdf1203_w855.json` (dry run passes), `data/claims/_incoming/pdf1203_w855.json`
(schema-valid), `855_simple.json`, `855_calculations.py`. Every number used was checked on rendered pages.

## Claims

**26. `cl_xc_psychedelics_mental_health`** (patch 0.3.3 → 0.4.0). Adds Johansen & Krebs (2015, NSDUH 2008–2011) and
Hendricks et al. (2015, 2008–2012), both with suicidal thoughts, plans and attempts. **Overlap checked:** Krebs (2013)
used 2001–2004 and shares no year with Johansen (2015), so the brief's premise does not hold; the two 2015 papers share
2008–2011 and count once. Neither found higher adjusted odds (Johansen: 0.7–1.1, upper limits ≤ 1.2; suicidality 0.9,
0.8, 0.7, not significant). Hendricks's lower odds (0.81, 0.86, 0.71, 0.64) are reported, not adopted: no crude
figures, no adjustment for earlier mental health, only 240 of 27,235 had used no other illicit drug, and the overlapping
analysis that included childhood depression found no significant drop. The crude excess in 2008–2011 is the editors'
unweighted count (1.6–3.1 times). **Very low** (low, −1 risk of bias). Status **single study → replicated**: two
separate sets of years, two teams; their shared survey weaknesses stay under risk of bias. The question now names
suicide; pages unchanged.

**27. `cl_xc_difficult_how_common`** (patch 0.2.3 → 0.3.0). Carbonaro et al. (2016) added for what 1,993 self-selected
people said of their worst mushroom trip: risk to self or others 10.7%, hospital help 2.7%; of the 1,339 a year or more
out, symptoms lasting a year 10%, treatment 7.6%; three lasting psychoses and three suicide attempts in comments;
benefit 84%. It gives no rate, so it is context, not replication. **Very low**, single study (unchanged).

**28. `cl_xc_trials_blinding`** (new; draft, because the card's design is narrative review). Muthukumaraswamy et al.
(2021): 43 trials to November 2020; none measured expectancy; 10 of 36 randomized trials reported any blinding check
(editors' count), one with blinding kept. Inflation is argued, not measured. **Very low** (low, −1 risk of bias, −1
indirectness), single study. Pages: `ketamine` added (30 of 43 trials); `mdma` kept as proposed although the review
has no MDMA trial (the plain lines say so): the editor's call.

**29. `cl_mdma_research_quality`** (new; draft, essay only). Cole (2014) as a list of weaknesses (self-report against
hair tests, 59 of 100; tablet content; no measures before use; other drugs; an unrepeated memory finding), with the
essay's own overreach stated (no data on harms; "not dependent" beside 15 in 100 in a problem range; nothing after
2008). Written new rather than patching the brain-damage or 2002-retraction answers, which rest on primary documents.
**Very low**, single study.

## Myth-or-fact items

Eight, each keyed by every page of its answer. The existing items on 26 (lsd, psilocybin) and 27 (psilocybin) still
hold: raise their `v` to 0.4.0 and 0.3.0.

## Cards against the PDFs

No card number disagreed with its PDF. `sc_cole_2014` calls the pooled data of 72 people unpublished; the essay says so
only of the 97-person survey. Muthukumaraswamy's text places niacin in Table 2 (it is in Table 3). Hendricks's PDF is
online-first and Muthukumaraswamy's the accepted manuscript: anchors give "PDF p. N".

## Not read (no DOIs printed)

Hendricks, Johnson & Griffiths (2015), J Psychopharmacol 29, 1041–1043; Muthukumaraswamy's supplement; Studerus et al.
(2011), J Psychopharmacol 25, 1434–1452; Cole's sources (Ditton 2000; Lora-Tamayo 2004, Forensic Sci Int 140, 195–206;
Winstock 2001; Sumnall & Cole 2005; Cole et al. 2006, J Psychopharmacol 20, 518–525).

## For the editor

`questions.json`: the new question for 26, and entries for 28 and 29 on their pages. The myths list already names all
four ids.
