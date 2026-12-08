# Writer 1073, batch h11: report

## Myth 1: "Can cannabis or CBD treat anxiety and depression?" — NEW `cl_can_mental_health_treatment`
New answer, not a patch. `cl_can_med_other_conditions` rests on Whiting 2015, which has at most a trial or two per disorder and none for depression. Black 2019 adds the trial and people counts per disorder, THC medicines vs CBD vs plant, pooled effects with the review's GRADE ratings, and pooled adverse events. The new answer points to the older one and does not repeat it. 12 anchors, all from black_2019, with tables checked on page pictures. Certainty very low; status mixed.
- The PDF is the online-first version (pages 1–16). Pages are cited as issue pages 995–1010 by position, as prep.json directs.
- Correction (2020) not read; the limits name it.
- Inconsistencies: Table 1 lists 5 depression trials and 1 anxiety trial of *Cannabis sativa*, but the text says one plant trial reported depression outcomes and none reported anxiety outcomes. Table 2 gives 41 people (Tourette) and 19 (PTSD), but the Summary gives 36 and 10 (crossover counting?). None of these numbers is used. Otherwise the abstract matches the tables.

## Myth 2: "Is medical cannabis a strong painkiller for chronic pain?" — PATCH `cl_can_med_chronic_pain` (0.4.2 → 0.5.0)
Wang 2021 adds: 32 trials and 5,174 adults; the pain change against the 1 cm minimally important difference; modelled and counted responders out of 100; physical functioning, sleep and side effects; and its limits. That includes no inhaled-cannabis trial, nothing beyond 5.5 months, and most trials excluding people with substance use disorders or mental illness. 11 anchors added, none removed. Certainty stays low, but the reason changes: inconsistency is now rated down (I² 75%) and imprecision no longer is. Plain rewritten.
- Flag: in Table 1 (PDF p. 8), the counts for ≥30% responders (238 and 718) add up to about 2,516 people, more than the 1,691 in those trials. Only the percentages, RR and RD are used.
- The PDF is the full published version, not an accepted manuscript.

Slim cards: `sc_black_2019`, `sc_wang_2021`. No automatic filter stopped any step.
