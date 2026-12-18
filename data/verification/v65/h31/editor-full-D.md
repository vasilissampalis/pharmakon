# h31 editor's full read, group D, 18 December 2026

I read six answers in full (writers 1407 and 1408) against each paper's PMC full text (`v65-scratch/h31/text/<reference>/pmc.txt`). For each I
checked the statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were
applied by `scripts/editor/apply_h31_D.py`, which writes nothing unless every replacement matches exactly once.

- One checked anchor was narrowed to the paper's own words (caffeine, anchor 8: "the unintended intake of"). No other checked anchor's text or locator was changed.
- No quotation appears in any line or card, and none anywhere is over 15 words.
- No amount, dose, tablet count or how-to-take appears in any question, line or card. The beer amount and the antipsychotic and caffeine amounts are not given at all.
  The answers say "substantial amounts" or "larger amounts for their body weight", with no number.
- Every short answer is at most 30 words, and every question at most 12.
- The medicines answers (antipsychotics, opioids after surgery) give no advice to start, stop or change a medicine.

## cl_alc_beer_mosquitoes (w1407; Lefèvre 2010), 0.2.2 → 0.2.3

1. **Statement: "Men differed a good deal ..., but beer raised the pull consistently across them" (minor).** The paper says activation and orientation "varied with the
   volunteer tested" (Results, 4th paragraph). It gives no size for the differences. The authors also say that, "despite the individual differences of volunteers", beer
   consistently increased attractiveness (Results, 6th paragraph). That is a statement about the whole group, not a rise in every man. Fix: "Men differed in how
   strongly they drew mosquitoes, but despite these differences, the authors state, beer consistently increased the men's pull on mosquitoes."

Every figure stands: 43 (25 / 18), aged 20 to 43, about 3%, 15 minutes, batches of 50, 2,500 / 1,800; 47 / 35 / 37 / 38%, OR 1.63 (1.41 to 1.89);
65 / 50 / 53 / 47%, OR 1.77 (1.36 to 2.30); temperature OR 1.15 / 1.05; September and October 2007. The plain, short, but, how-points, rate and both cards stand. The
authors' "suggest" (a risk factor for malaria) is kept everywhere. No bites or infections were measured, and every line says so.

## cl_caf_doping_samples (w1407; Aguilar-Navarro 2019), 0.3.0 → 0.3.1

1. **Statement: the authors' reading of the women's share "could reflect women's lower body weight".** The paper says, "In the opinion of these authors", the
   share could be "the result of the unintended intake of larger relative doses", as female athletes weigh less (Discussion, 5th paragraph). Fix: "which, in the
   authors' opinion, could come from women taking in more caffeine for their body weight without meaning to, as women athletes tend to weigh less; this was not
   tested here". Anchor 8 is narrowed to the paper's "the unintended intake of larger doses relative to body weight".
2. **Plain and but: "everyday coffee, tea, cola or medicines".** The paper names no coffee, tea or cola. It says caffeine is naturally in "a variety of foods and drinks"
   and is added to "dietary and sports supplements, over-the-counter medications, and beverages" (Introduction, 1st paragraph). No anchor carried the medicines in the statement's
   limits. Fix: "everyday food, drinks or medicines" in the plain and the but. New anchor for this (below).
3. **Plain: the sports ranking has no year (minor).** The highest and lowest sports are for 2015 only (Results, 4th paragraph). Fix: "In 2015, levels were highest in ...".

Every figure stands: 7,488 (2,788 / 2,543 / 2,157); 25.4 / 26.0 / 24.2% women; 70.3 / 69.8 / 75.7%; 5.9 / 5.4 / 4.8%; 65.0% / 25.3%; 31.2 → 24.3%;
1984 to 2004, 1 January 2004; validation 7%, 105%, 11%. The abstract's "~70.1% in 2004–2008" is the mean of the two years. The answer uses the Results' 70.3 and 69.8%.
The short answer, how-points, rate and both cards stand. The harm (nervousness and poor sleep) is marked as second-hand. The change of instrument settings in 2015 is given
as an editors' note.

New anchor: [14] 1. Introduction, 1st paragraph, locate "artificially included in dietary and sports supplements, over-the-counter medications, and beverages" (caffeine is
in many foods and drinks, and is added to supplements, over-the-counter medicines and drinks).

## cl_gen_antipsychotics_no_psychosis (w1407; Marston 2014), 0.2.1 → 0.2.2

1. **Statement and plain: a harm the paper names was left out.** The statement gave only that people without psychosis or bipolar disorder "tended to receive lower
   amounts for slightly shorter periods" (Discussion, 1st paragraph). The authors also write that people with depression, anxiety, personality and sleep disorders
   "still received substantial doses of these agents for relatively long periods of time" (Discussion, 4th paragraph). They also write that there were "no major differences
   in the median doses and duration of treatment according to the likely indication", and that this warrants monitoring of side effects (Discussion, 6th paragraph).
   With only half the picture, the answer read as reassuring. Fix: the statement adds both points, with no amounts. The plain adds: "The authors note that people with depression,
   anxiety, personality or sleep problems still got substantial amounts for fairly long periods." New anchor for this (below).

Every figure stands, checked against Tables 1 and 4: 47,724 (13,941 / 27,966 / 5,817); about 10 million; 1%; 699 / 612; IRR 1.092 (1.088 to 1.095), 2.234
(2.222 to 2.246), 3.587 (3.567 to 3.606); 1331/4913 (27%), 1545/4404 (35%), 783/2633 (30%), 7094/11 502 (62%), 4824/13 326 (36%), 4597/9956 (46%);
risperidone 14 / 22 / 12 / 11 / 4%; dementia 31 / 26%; none of the above 17 / 14 / 12 / 6 / 7 / 13%. The abstract gives "IRR 3.487 (3.567 to 3.606)", which lies outside its own
interval. The answer takes 3.587 from Table 1 and the Results text. The short answer, but, how-points, rate and card stand. The side effects are marked as cited.

New anchor: [12] Discussion, 4th and 6th paragraphs, locate "people with depression, anxiety, personality and sleep disorders still received substantial doses".

## cl_opi_leftover_after_surgery (w1408; Bicket 2017), 0.1.1 → 0.1.2

1. **Plain, but, how[2] and card 2's why: the disposal figures were set on the two storage studies.** Storage was described in two studies (caesarean section
   and thoracic surgery). Disposal was described in five (Results > Storage and Disposal, 1st paragraph). The plain read "in the two studies that asked, ... not locked, and few
   said they got rid of them in a recommended way". The but and how[2] were built the same way. Also, the 4 to 9 in 100 "considered or employed" a recommended
   method. It is not a count of people who got rid of their pills. Fix, plain: "...and in the five studies that asked about getting rid of them, few said they used, or even
   considered, a recommended way". But: "...most people kept their pills somewhere not locked, and in five studies few used, or even considered, a recommended way to
   get rid of them". how[2]: "...; in five studies, only 4 to 9 in 100 ...". Card 2 why: "In five studies, few said they used, or even considered, a recommended way to get rid of
   leftover pills."
2. **Plain: "Most people who stopped early said their pain was under control" (minor).** Reasons were reported for three types of operation only (Results > Opioid
   over-supply, 2nd paragraph). Fix: "Where people were asked why, most said their pain was under control."
3. **Card 2 and the but: "leftover" pills kept unlocked (minor).** The storage studies describe where patients kept their opioids, not their leftovers alone. Fix: card:
   "most people kept their opioid pills from surgery locked away" (false); but: "their pills".
4. **Statement: one author's declared interests left out (minor).** The PMC manuscript says Dr Alexander chairs an FDA advisory committee, is a paid consultant to
   PainNavigator (a pain-management start-up) and to QuintilesIMS, and sits on a QuintilesIMS advisory board. The other four authors declare no conflict (Acknowledgments;
   Conflict of Interest note). Fix: added to the statement. New anchor for this (below).

Every figure stands: 6 studies, 810, 30 to 250, 7 operation types, 4 institutions and 1 private practice, 2011 to 2016, 1 to 5 weeks; 67 to 92% (77 to 92 / 67 to 90),
more than 80% in five of seven; 0 to 21 / 7 to 14%; 42 to 71%; 71 to 83 / 16 to 29 / 8%; 54 to 70 / 21 to 26 / 73 to 77%; 4 to 30 / 4 to 9%; 54% (second-hand,
2015 NSDUH). The authors' "suggesting" a reservoir for non-medical use is given as their reading. The warning against cutting prescriptions for everyone stands. The
short answer, how[0], how[1], how[3], the rate and card 1 stand.

New anchor: [8] Acknowledgments, 1st paragraph; Supplementary Material, Conflict of Interest note, locate "serves as a paid consultant to PainNavigator, a mobile startup".

## cl_alc_industry_school_lessons (w1408; van Schalkwyk 2022), 0.1.2, no change

No problem found. Each finding is framed as the authors' discourse analysis ("Not by this reading"; "the authors find"). These all match the paper: the one at-home advertising
task (Selective presentation and omissions, 8th paragraph), the 28 uses of "responsible drinking" in the 116-page manual, the brand-name game and the "Balancing Act" worksheet,
the cancer omissions (Drinkaware primary lesson; Smashed New Zealand mouth and throat only, UK none; Talk About Alcohol's breast cancer framed as excess intake), and Drinkaware's
missing pregnancy and FASD. The limits match the paper's own: materials only, programmes chosen partly for earlier concerns, no comparison, and content changed since. Both cards hold.
The breast-and-bowel card is false as worded, because two programmes' materials named neither.

## cl_can_legal_pressure_treatment (w1408; Copeland 2007), 0.1.1 → 0.1.2

1. **Plain: "the study shows that people under legal pressure did not do worse here".** They did worse on two measures the answer itself reports. They were more often discharged for
   breaking programme rules (21% against 17%) and slightly less often abstinent in their last month of treatment (71% against 75%) (Results > ... Who Completed Treatment, 1st
   paragraph). Fix: "So the study shows that people under legal pressure finished treatment more often here, not that the pressure itself helped."

Every figure stands, checked against Table 1: 27,198 (18,776 / 8,422), 217 readmissions, 69%; 20 / 26 / 8 / 6 / 6%; 28.4 / 26.4; 46.8 / 72.2%; 22.2 / 45.4%;
8.5 / 1.6%; 47.4 / 33.0%; 10.7 / 5.0, 10.2 / 4.8, 11.6 / 6.7 days; 5 / 2, 36 / 18, 64 / 80%; 34 / 42% (χ² 136.56); 17 / 21, 12 / 6, 75 / 71%; 70 / 57 days;
68%, 75 / 66%; 84 / 77% (χ² 77.2). The answer says the group comparisons are unadjusted, which is right (Tables 2 and 3 are models within each group). The
authors' conclusion is given as theirs, with the editors' note that the groups' differences prevent a causal reading. The short answer, but, how-points, rate and both
cards stand.

## Counts

- Answers read: 6. Problems found and fixed: 11 (beer and mosquitoes 1, caffeine 3, antipsychotics 1, opioids after surgery 4, school lessons 0, legal pressure 1).
- The most serious: the antipsychotics answer reported only that people without psychosis got lower amounts for shorter periods. It left out the authors' point that people with
  depression, anxiety, personality or sleep disorders still got substantial amounts for relatively long periods. Next, the opioid answer set the disposal figures (five
  studies, "considered or employed") on the two storage studies, as if people had got rid of their pills. Next, the legal-pressure plain's "did not do worse", which two of
  its own figures contradict.
- New anchors: 3 (caffeine [14], antipsychotics [12], opioids after surgery [8]), all ai-located by the v65 editor's full read D. Checked anchors narrowed: 1 (caffeine [8]).
- Checks: `v65_anchorcheck.py --all` on both files (75 anchors, 0 to fix); schema valid (`schema/claim.schema.json`); `scripts/validate.py` gives 20 hard failures. All 20
  are in `cl_gen_drug_busts_overdoses` in `data/claims/general.json` (reference and card `kral_2025` not yet added; writer 1401's applied patch, committed before this read). None is
  in these answers.
