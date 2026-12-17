# Writer 1167, batch h25: report (2026-12-17)

Three new answers, each from one open-access PMC full text; no existing answer covers these myths (searched all claims for
lifetime health-care costs, absinthe/thujone/wormwood and wastewater/benzoylecgonine), so no patch. Anchor check: 35 anchors, 0 to fix.

- `cl_nic_lifetime_health_costs` (11 anchors; van Baal 2008): Dutch model, three simulated cohorts from 20. Smokers cost more
  each year but least over a lifetime (life expectancy 8 years shorter); smoking prevention adds €7.1m / €3.4m (3% / 4% discount)
  per 1,000-person cohort. Very low, single study. **For the editor:** Tables 1 and 2 of this PLoS paper are not in the prepared
  pmc.txt (titles only), so the euro values per person and the life expectancies by cohort that the task asked for could not be given;
  the answer uses the text's differences (8 and 5 years, from the author summary) and the Results' cohort totals. If the tables can
  be prepared, a patch can add them.
- `cl_alc_absinthe_hallucinations` (16 anchors, one quote; Padosch 2006): narrative review; most figures second-hand and marked.
  The review's own group measured historic-recipe absinthes (1.3 mg/l mean); who analysed the 1930 Tarragona bottle is not stated,
  so it is not marked as the authors' own. The pilot drinking study cited is by co-author Kröner (said in the anchor). Relation
  `insufficient-evidence`; very low.
- `cl_coc_wastewater_estimate` (8 anchors; Zuccato 2005): River Po and four city plants. The task's lead holds, with one catch put
  in the statement: the survey figure (1.1% past-month use) counts people, not amounts, so the "far more" is not like for like.
  Table footnotes (a to d) are not in the prepared text; sampling dates are not given in the text read. Very low.

Disagreements with abstracts: none material. The abstract's "at least 27 ± 5 doses" matches Table 2.
Slim cards written for all three papers (check_card clean).

## Fix pass after checker 1168 (2026-12-17)

All 12 corrected anchors were left as the checker wrote them. Removed details still in the text were re-anchored with 13 new
anchors (anchor check: 13 anchors, 0 to fix): van Baal funding, Dutch inputs, unrelated-disease costs, and the cohort size
(500 + 500) behind the euro totals; Padosch closing conclusion, competing interests, animal-experiment materials, bans
1905/1908/1913/1923, Prestwich, the 35 mg/l EU limit and the THC hypothesis; Zuccato funding and the "lost or degraded" argument.
The pilot study's authorship (Kröner) is dropped from the statement and grade: the text gives only initials (LUK). Absinthe
plain now says "wormwood oil or extract". New nicotine card (health-care costs only) replaces the removed one.
**For the editor:** the one quote of `cl_alc_absinthe_hallucinations` still sits on checked anchor 0, whose corrected extract is
the abstract only; the quoted words are in the Conclusion, now carried by new anchor 16. I did not edit the checked anchor:
move the quote to anchor 16 or drop it.
