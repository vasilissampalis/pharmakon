# Writer 1260, batch h28: report (2026-12-18)

All three answers are new. No answer on file covers the same thing: I searched `data/claims` for NSDUH and social functioning, ileus and surgery, and overdoses at work. `cl_mdma_lasting_depression` is related but not repeated. `cl_caf_periop_tablets` is about caffeine tablets for withdrawal headache, which is a different subject.

- **cl_mdma_social_functioning** (mdma, section 9; m-stimulants; pages mdma, lsd, mescaline). Rests on jones_2023 with 11 anchors. Grade: very low. Status: single-study. It also gives the paper's result in the other direction: LSD went with higher odds (1.13 and 1.11). The answer does not state MDMA's harms as facts from this paper: the authors' list of harms comes from other studies (second-hand) and is labelled that way, and the answer points readers to the other answers on harms.
- **cl_caf_after_surgery** (caffeine, section 12; m-everyday; page caffeine). Rests on eamudomkarn_2018 with 14 anchors. Grade: low (starts at high, rated down for risk of bias and imprecision). Status: replicated. Two things are kept in the answer: "no adverse events reported" is not stated as "safe", although the abstract says "safe"; and after caesareans the first bowel movement did not come significantly sooner. One of the six trials was not published in a peer-reviewed journal (the paper says so).
- **cl_gen_overdose_at_work** (general, section 10; m-opioids; pages general, heroin, prescription-opioids). Rests on tiesman_2019 with 7 anchors. Grade: low. Status: single-study.

## The editor must know: tiesman_2019's text is a different version

PMC9187154's text is the authors' manuscript, titled "2011–2015". It reports 543 deaths, 0.8 per million, a 23% rise a year, and heroin in 22%. The version of record (PubMed 30971418, "2011–2016") reports 760 deaths, 0.9 per million, a 24% rise a year, rates of 3.0 in transport and 2.6 in mining, and heroin in 17%. The finder's notes quote the published figures. The anchors and lines use the manuscript's figures, with the years "2011 to 2015" stated. The statement, and one "how" line, give the published abstract's figures labelled as PubMed's abstract. Those figures are NOT anchored, because no text of the published version was available. Keep them or remove them, as you decide.

The same manuscript has two inconsistencies:
- The Discussion says "nearly 50%" of deaths were in three industries. The counts it gives (83 + 77 + 73) add up to 43% of 543 (editors' calculation). The answer does not use the "nearly 50%".
- The percentages for drug categories (320 deaths, 45%) seem to be shares of a larger total than the deaths, so I did not use them. The heroin figure (118 of 543, 22%) does fit the number of deaths. The authors say this figure is "data not shown".

Checks run: the anchor check (32 anchors, 0 to fix), the claim schema (valid), and check_card on the three slim cards (all pass). No patches.
