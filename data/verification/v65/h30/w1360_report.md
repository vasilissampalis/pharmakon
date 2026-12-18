# Writer 1360, batch h30: report

**cl_gen_mad_honey** (new, `general`, section 6, m-stories, page general): Ullah et al. (2018), RSC Advances, a narrative review, PMC full text. 15 anchors. Very low, replicated (many case reports from several countries, all second-hand). Slim card `sc_ullah_2018`.
- The paper disagrees with itself. For the same cited review of 1,199 cases, Table 4 gives bradycardia in 599 (49.9%), Table 5 gives sinus bradycardia in 954 (79.5%), and the text (Poisoning effects, 6th paragraph) says bradycardia and hypotension occur "as frequent as 90%". The answer gives all three and says they are not reconciled. The lines use only AV block, 370 (30.8%), "nearly 1 in 3", which appears in just one place.
- The abstract calls the Lanping County deaths (8 of 31) the one exception for mad honey. The body says that honey held *Tripterygium hypoglaucum* toxins, not grayanotoxins, and the answer says so. The body also places Lanping both in "Southeast" and in "southwestern" China, so the answer only says "China".
- The paper describes no "high", only poisoning. The answer says this for this review alone and claims nothing about research in general.
- Left out: the amounts of honey eaten, the amount imported to Korea, and all treatment and drug doses (emergency steps belong to the senior author).

**cl_opi_poppy_seed_tea** (new, `heroin`, section 8, m-opioids, pages heroin and prescription-opioids): Haber, Pergolizzi & LeQuang (2019), Pain and Therapy, a short review plus one case. 14 anchors. Very low, replicated (several independent case reports). Slim card `sc_haber_2019`.
- It leans on `cl_opi_poppy_seeds` (poppy-seed food and urine tests) without repeating it.
- My own reading: everyone the paper describes as dependent had used opioids before. The answer says so.
- Left out: every morphine concentration, seed quantity, volume and medicine dose.

Checks run: the v65 anchor check gives 29 anchors, 0 to fix. Both claims pass the schema, and both cards pass `check_card`. No patch was needed. No automatic filter stopped any step.

## Fix pass (checker 1370), 18 December 2026
- Anchor 5 (honey, Table 4) re-located. The locate now holds Table 4's column-heading row and the locator names that row and row 3. A packet test shows the headings, plus the 1,199-case row under its table title. It is ai-located again and needs a re-check.
- Anchors 22 and 29 corrections carried through. The statement now says the nausea followed each buprenorphine/naloxone dose. The authors' conclusion now reads: people "may conclude the tea is relatively safe", and clinicians "may not be aware". The "harmless natural drink" wording is gone everywhere.
- Honey: the question no longer asks about a high (the checker's line is kept). In the statement and plain paragraph, "on record" became "the literature reports no recent death", and "heart cells" became "nerve and muscle cells, including the heart's". The recovery caveat is added: the authors say symptoms last no more than a day, but full recovery can take several days.
- Poppy tea: the baker's seizure is now given as his doctors' judgement of a toxic encephalopathy, with "the paper does not show that the tea caused it", and with the morphine found in his urine.
- Card 3 kept as the checker fixed it. Weak card 4 removed and not replaced: no new surprising fact naming heroin is left that would not repeat card 3.
