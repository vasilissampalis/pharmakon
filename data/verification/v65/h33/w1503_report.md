# Writer 1503, batch h33: report

Three new answers, 43 anchors, all `PMC HTML`; anchor check clean (43 of 43); schema valid; cards pass `check_card.py`. No existing
answer covered these myths (searched data/claims for betel/areca, kratom contamination, sanitiser/methanol): no patch.

1. `cl_gen_betel_nut_harms` (general, section 9, m-everyday, pages general): Shao et al. 2026, a narrative review with no stated search;
   19 anchors, every figure marked second-hand. Rests on: fourth most used psychoactive substance, about 600 million who chew; oral
   submucous fibrosis to cancer about 6%; about half of mouth cancers attributed to chewing (one cited source, places unstated); the
   123-fold figure (chewing, smoking and drinking together; CI 17.1-880.5); heart, metabolic, liver, kidney, lung and pregnancy links;
   shared nicotinic target, withdrawal, dependence comparable to smoking. Kept: animal and cell findings labelled; the possible benefit
   on schizophrenia symptoms; traditional medicine since 25-220 AD; no established medicine to stop. Very low, replicated.
2. `cl_kra_product_contamination` (kratom, section 6, m-everyday, pages kratom): Prozialeck et al. 2020; 14 anchors. 7 of 8 products
   with toxic metals, 6 of 8 with microbes (Acinetobacter among them), no Salmonella, no opioid or benzodiazepine adulteration; the clean
   product was the concentrated extract. Lead risk is the authors' estimate; nickel and chromium judged unlikely hazards (stated). Very
   low, single study. No metal or alkaloid figures in lines or cards.
3. `cl_alc_hand_sanitiser_methanol` (alcohol, section 6, m-stories, pages alcohol): Yip et al. 2020 (MMWR); 10 anchors. 15 adults, 4
   died, 6 seizures, 3 of 7 discharged with new visual impairment; FDA 67 products. The alcohol use disorder sentence is the authors'
   general statement citing others, not about these 15, and says so. Very low, single study.

Disagreements between abstract and paper: Prozialeck's abstract gives a different mitragynine range from its Results (not used). The
finder's note for Yip says "several" patients were American Indian or Alaska Native; the paper gives no count, so none is given.
Prozialeck's tables are absent from pmc.txt: no table cited. No step was stopped by a filter.

Fix pass (checker 1513): carried into statement, plain and magnitude the kratom hedge (nothing at a level sufficient for a positive
finding), the near-blind man described apart from the three discharged with sight problems, betel dependence as "may lead to", and the
Karachi figure as a difference against its comparison group, not a shown cause. No new anchors; no cards removed or added.
