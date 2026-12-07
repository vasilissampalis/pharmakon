# Writer 1003, h04 (2026-12-07)

**Road deaths, `cl_can_legal_road_deaths`: patch, +4 anchors.** Aydelotte 2017 sits beside Hansen 2020. It compares Washington and Colorado with 8 states chosen in advance. Its difference-in-differences estimate is +0.2 deaths per billion vehicle miles (95% CI −0.4 to +0.9), or about 77 of 2,890 deaths. The verdict is unchanged: not detectably changed, and a sizeable rise is not ruled out. Certainty stays very low. Status moves to replicated, with a note that both studies analyse the same FARS deaths.

**How many, `cl_can_dependence_how_many`: patch, +4 anchors.** Hasin 2015 is now read first-hand. Past-year use rose from 4.1% to 9.5%. Past-year DSM-IV abuse or dependence rose from 1.5% to 2.9% of adults, and fell from 35.6% to 30.6% among people who used in the past year. Abuse needs only 1 of 4 criteria, which is a lower bar than dependence. Rating unchanged.

**Trends, `cl_can_use_trends_us`: new, 11 anchors.** Built on Compton 2016 (NSDUH) and Hasin 2015 (NESARC). Each paper's own reasons for the disagreement are given, and the claim does not resolve it. Certainty low, status contested.

**Heart, `cl_can_heart_survey`: new, 8 anchors.** Built on Jeffers 2024 (BRFSS). The paper gives no separate estimate for non-daily use. The 15-day figures are an editors' calculation from the model's assumption. The crude shares are similar or lower in people who use cannabis. Certainty very low.

**Paper against itself**
- Compton's first page says "Funding None", but its acknowledgments name the authors' agencies as sponsors.
- Jeffers Table 1 has a duplicated interval in the women row; it is not used.
- The Aydelotte and Compton copies are online-first. Both are cited by issue pages, as in prep.json. Aydelotte has no funding statement.
- Supplements and appendices were not read.

**Editor**
1. Should road deaths be "replicated" when both studies use the same records?
2. Should trends be low rather than very low?
3. The how-many lines keep the site's `freq` block and add `pages`.

Every paper was used.
