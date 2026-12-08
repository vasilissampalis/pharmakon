# Writer 1073, batch h11: report

## Myth 1: "Can cannabis or CBD treat anxiety and depression?" — NEW `cl_can_mental_health_treatment`
New answer, not a patch. `cl_can_med_other_conditions` rests on Whiting 2015, which has at most a trial or two per disorder and none for depression. Black 2019 adds the trial and people counts per disorder, THC medicines vs CBD vs plant, pooled effects with the review's GRADE ratings, and pooled adverse events. It leans on, not repeats, the older one. 12 anchors, all from black_2019; tables checked on page pictures. Certainty very low; status mixed.
- PDF is the online-first version (pp. 1–16), cited as issue pages 995–1010 by position.
- Correction (2020) not read; the limits name it.
- Inconsistencies: Table 1 lists 5 depression trials and 1 anxiety trial of *Cannabis sativa*, but the text says one plant trial reported depression outcomes and none reported anxiety outcomes. Table 2 gives 41 people (Tourette) and 19 (PTSD), but the Summary gives 36 and 10 (crossover counting?). None of these numbers is used.

## Myth 2: "Is medical cannabis a strong painkiller for chronic pain?" — PATCH `cl_can_med_chronic_pain` (0.4.2 → 0.5.0)
Wang 2021 adds: 32 trials and 5,174 adults; the pain change against the 1 cm minimally important difference; modelled and counted responders out of 100; physical functioning, sleep and side effects; and its limits. 11 anchors added, none removed. Certainty stays low, but the reason changes: inconsistency is now rated down (I² 75%) and imprecision no longer is. Plain rewritten.
- Flag: in Table 1 (PDF p. 8), the counts for ≥30% responders (238 and 718) add up to about 2,516 people, more than the 1,691 in those trials. Only the percentages, RR and RD are used.
- The PDF is the full published version, not an accepted manuscript.

Slim cards: `sc_black_2019`, `sc_wang_2021`. No automatic filter stopped any step.

## Fix pass (checker 1077)
Applied every correction in c1077_applied.json and carried each one through the statement, plain, population, magnitude, grade notes and lines. `cl_can_mental_health_treatment` is now 0.3.0. For `cl_can_med_chronic_pain`, patch_v65_w1073b.json (expects 0.6.0) restates diarrhoea as the authors give it, with its interval, and puts the hedge on physical functioning back into the plain text.

### Restored (all in `cl_can_mental_health_treatment`, ai-located, for a whole-page re-check with page pictures)
- [3] p. 1003, Table 2, depression rows: replaces the not-found Table 2 anchor; read on the 150 dpi picture.
- [4] p. 1003, Table 2, anxiety rows: same reason.
- [10] p. 1006, Table 4, THC adverse-event rows (any, serious): replaces the not-found Table 4 anchor; picture read.
- [11] p. 1006, Table 4, THC withdrawal rows: same reason.
- [12] p. 1006, Table 4, CBD rows: same reason.
- [15] pp. 1002–1003, ADHD and Tourette results: dropped from corrected anchor [7]; the statement uses them.
- [16] p. 1005, numbers needed to harm (7 and 14), serious adverse events, CBD and cannabis harms: dropped from corrected anchor [8]; the statement uses them.
- [17] p. 1007, plant products most used in the USA; secondary-condition setting: dropped from corrected anchor [9]; the limits use them.

### Disagreement
- Pain `rate`: "none tested smoked cannabis" contradicts the 2015 review's smoked-THC trial (Whiting, Figure 2), which is in this answer. Changed to "the larger review tested no smoked cannabis".
