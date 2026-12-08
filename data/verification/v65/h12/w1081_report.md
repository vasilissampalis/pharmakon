# Writer 1081, batch h12 (8 December 2026)

**Myth 1, indica/sativa: patch to `cl_can_strain_labels` (0.3.2 to 0.4.0), 4 anchors.** Vergara et al. (2021) is not a test of labels against products, as the lead says. It is a plant-breeding study: 297 backcross plants (Carmagnola hemp x Afghan Kush) in one Colorado field in 2015. Leaf shape was not related to cannabinoid content (r = -0.062, p = 0.54; THC, CBD and CBG measured in 100 plants). It measured no effects, and it has funder and author conflicts (the seed company that made the cross). Rating and status unchanged. The claim's flag note lists a different Vergara paper (2020, PLOS ONE) as unread. That paper is still unread.

**Myth 2, hyperemesis: patch to `cl_can_chs_features_course` (0.2.4 to 0.3.0), 11 anchors.**
- Galli et al. (2011) is a narrative review with no search method. It adds the paradox, the course as reviewed and the absence of incidence data, all second-hand. Its treatment advice was left out.
- Wang et al. (2021) counts emergency visits for vomiting of any cause, not the syndrome. A cannabis diagnosis was coded in 0.3% to 2.3% of visits. The study is ecological.
- Disagreements with the paper's own pages: the abstract calls the 820,778 "patients", but the Methods say there was no person identifier. The abstract's "5.8% slower" matches a combined rate ratio of 0.942 whose P value is .06 (Table 2).

**Myth 3, delta-8: new `cl_can_delta8`, 12 anchors.** It rests on Kaczor et al. (2024; 20 products) and Ray et al. (2022). Ray is a test of 10 products for impurities, not a review as the lead says.
- Ray's Table 1 totals do not equal the sums of their rows. Sample 3's Fig. 3 integrals differ from its row in Table 1.
- Ray's text and Methods give the certificate chromatogram as sample 4, but the captions of Figs. 6 and 7 say sample 6.
- Kaczor tested only for 12 cannabinoids, so its "no other cannabinoids" cannot rule out by-products.
- Effects in people are second-hand from Kaczor's introduction.

Slim cards: sc_vergara_2021, sc_galli_2011, sc_wang_2021b, sc_kaczor_2024, sc_ray_2022. All pass check_card.

Anchor check: 27 anchors, 0 to fix. Patch dry run clean. The new claim is schema-valid.
