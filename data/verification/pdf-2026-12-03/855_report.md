# Claim writer 855: items 26–29, 3 December 2026

Files: `patch_pdf1203_w855.json` (dry run passes), `pdf1203_w855.json` (schema-valid), `855_simple.json`,
`855_calculations.py`. Every number used was checked on rendered pages.

## Claims

**26. `cl_xc_psychedelics_mental_health`** (patch → 0.4.0). Adds Johansen & Krebs (2015, NSDUH 2008–2011) and Hendricks
et al. (2015, 2008–2012), with suicidal thoughts, plans and attempts. **Overlap checked:** Krebs (2013) used 2001–2004,
sharing no year with Johansen (2015), so the brief's premise does not hold; the two 2015 papers share 2008–2011 and
count once. Neither found higher adjusted odds (Johansen 0.7–1.1, upper limits ≤ 1.2; suicidality not significant).
Hendricks's lower odds (0.64–0.86) are reported, not adopted: no crude figures, no adjustment for earlier mental health,
only 240 of 27,235 used no other illicit drug, and the overlapping analysis with childhood depression found no
significant drop. **Very low** (low, −1 risk of bias); status **single study → replicated** (separate years, two
teams). The question now names suicide.

**27. `cl_xc_difficult_how_common`** (patch → 0.3.0). Carbonaro et al. (2016): what 1,993 self-selected people said of
their worst mushroom trip (risk to self or others 10.7%; of those a year out, symptoms lasting a year 10%, treatment
7.6%; three psychoses, three suicide attempts in comments; benefit 84%). No rate, so context, not replication. **Very
low**, single study (unchanged).

**28. `cl_xc_trials_blinding`** (new; draft, the card's design being narrative review). Muthukumaraswamy et al. (2021):
43 trials to November 2020, none measuring expectancy; 10 of 36 randomized trials reported a blinding check (editors'
count), one with blinding kept; inflation argued, not measured. **Very low** (−1 risk of bias, −1 indirectness), single
study. `ketamine` added to pages (30 of 43 trials); `mdma` kept as proposed though no MDMA trial is included: the
editor's call.

**29. `cl_mdma_research_quality`** (new; draft, essay only). Cole (2014)'s list of weaknesses (hair tests confirming 59
of 100; tablet content; no measures before use; other drugs; an unrepeated memory finding) with its own overreach (no
harm data; "not dependent" beside 15 in 100 in a problem range; nothing after 2008). New rather than a patch: the
brain-damage and retraction answers rest on primary documents. **Very low**, single study.

## Myth-or-fact items

Eight, each keyed by every page of its answer. The existing items on 26 and 27 still hold: raise their `v` to 0.4.0 and
0.3.0.

## Cards against the PDFs

No number disagreed. `sc_cole_2014` calls the pooled data of 72 people unpublished; the essay says so only of the
97-person survey. Muthukumaraswamy's text puts niacin in Table 2 (it is in Table 3).

## Not read (no DOIs printed)

Hendricks, Johnson & Griffiths (2015), J Psychopharmacol 29, 1041–1043; Muthukumaraswamy's supplement; Studerus et al.
(2011), J Psychopharmacol 25, 1434–1452; Cole's sources (Ditton 2000; Lora-Tamayo 2004; Winstock 2001; Sumnall & Cole
2005; Cole et al. 2006, J Psychopharmacol 20, 518–525).

## For the editor

`questions.json`: the new question for 26; entries for 28 and 29. The myths list already names all four.
