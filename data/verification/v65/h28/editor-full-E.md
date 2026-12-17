# h28 editor's full read, group E, 18 December 2026

Six answers (writers 1259 and 1260), each read in full against its paper's full text (`v65-scratch/h28/text/<reference>/pmc.txt`;
for tiesman_2019 also `pubmed_abstract.txt`): statement, plain, magnitude, limits, grade reasoning, lines (q, short, but, how, how_src,
rate) and every myth-or-fact card. Fixes applied by `scripts/editor/apply_h28_E.py` (every replacement must match once, or nothing is
written). No checked anchor's text or locator was changed, and no new anchor was needed: every fix rests on an anchor already there.
No amount, dose, timing or how-to-take appears in any line or card. No line quotes a paper; no quotation over 15 words anywhere. Every
short answer is at most 30 words. The special cases of `_common.md` hold: berling_2025 states the deaths plainly and points to the
site's emergency page, with no emergency steps of its own; khalili_2021 uses none of the paper's comparison of ways of taking opium.

## cl_inh_sudden_collapse (w1259; Berling & Isbister 2025), 0.1.2 → 0.1.3

1. **plain and but: "Nobody knows how often … deaths are under-reported" (minor).** The review itself calls sudden collapse "(likely)
   uncommon" and "relatively uncommon" (Abstract; What is the problem, 2nd paragraph; anchors [0], [7]), a word the lines left out
   while keeping only the unknown; and what it says is under-reported or under-recognised is the collapse, not deaths (How common is
   it?, 2nd paragraph; anchor [5]). Fix, plain: "The review calls it uncommon, but nobody knows how often sniffing ends this way: cases
   are under-reported or missed, and the review counts no cases itself."; but: the same opening.
2. **how[3]: "deaths linked to sniffing" (minor).** The Australian data are deaths "associated with inhalant misuse" (How common is
   it?, 3rd paragraph), a wider group. Fix: "deaths linked to inhalant use".

Every figure stands (69% and 38% Queensland, second-hand; 70% to 80% male; median age early to mid-20s; 29%, witnessed in almost half;
10% to 20%; around and below 12 years; the cats and chloroform as animal findings; 1970 and 110 cases). Short, how[0–2], rate and both
cards stand.

## cl_nic_smokefree_small_bars (w1259; Shafer 2017), 0.1.2, unchanged

No problem found. Every figure checked against Results and Tables 1 to 4 (−0.9, P < 0.05, and −1.1 not significant; the other eight
national estimates; NC LSDVc 37.6 to 863.8, 9 of 10; IV 844.8 and 1072.9 only; 98.8% and 99.8%; about 43%; 1990–2014, 2001–2014; first
quarter of 2010). The author's account of earlier studies is marked second-hand; jobs, not profits; link, not cause; hotels in the
national outcome. Short, but, how, rate and both cards stand.

## cl_opi_opium_heart (w1259; Khalili 2021), 0.1.2 → 0.1.3

1. **statement: ischaemic heart disease after 11 years or more "2 to 2.11 across the three groups".** Table 3, model 3: 2 (11–15 years),
   2.11 (16–20), 1.99 (over 20). Fix: "1.99 to 2.11" (the magnitude already had 1.99).
2. **how[2]: "Odds were about two to three times higher after more than 10 years of use" (a figure with no comparison).** The odds are
   against people not using opium (Table 3). Fix: "After more than 10 years of use, the odds were about two to three times those of
   people not using opium; up to 10 years showed no clear difference."
3. **card (heroin page) "people using opium had more high blood pressure and diabetes" — false (minor).** The verdict stands on Table 1's
   raw numbers, but read alone it invites the old belief that opium lowers these risks; the raw groups differ in sex (90.41% of people
   using opium were men against 32.91% of the others; Table 1, anchor [1]). Fix, why: adds "The groups differed in other ways too: nine
   in ten people using opium were men."

Every other figure stands (9,990; 2,378 = 23.81%; 46.19% and 4.27%; 2,150 and 228; 1.51 (1.22–1.86) and 1.79 (1.31–2.45); crude 1.68
and 3.35; non-smokers 1.35 and 1.70; MI 2.15 to 3.11; 17.33/24.13, 17.49/20.08, 17.70/33.96, 192.73/200.66; 38 excluded; 870 and 296).
The routes are named only as what the exposure covered; their comparison stays out. Short, but, plain, rate and card 1 stand.

## cl_mdma_social_functioning (w1260; Jones, Lipson & Wang 2023), 0.1.1 → 0.1.2

1. **statement: ecstasy "linked, on disputed evidence, to lasting harm with heavy use" (minor).** The paper: "neurotoxicity and lasting
   cognitive impairments with chronic use", evidence "equivocal" (Discussion > Limitations, 4th paragraph; anchor [10]). Fix: "with
   long-term use".

Every figure stands (214,505; 21,195 and 193,310; 0.92, 0.90, 0.84, 0.93 with their intervals; LSD 1.13 and 1.11; mescaline 0.85;
52%/27%, 12%/48%, 57%/48%, 26%/58%). Cross-sectional, self-reported, lifetime use only, untested substance and pre-existing traits are
kept in the plain, but and rate. Short, but, how, rate and all three cards stand.

## cl_caf_after_surgery (w1260; Eamudomkarn 2018), 0.2.1 → 0.2.2

1. **plain: "six small trials of 601 people … half of them caesareans".** Read as half the 601 people; the review says three of the six
   trials were after caesarean delivery (Results > Characteristics of included studies, 3rd paragraph) and gives no split of people.
   Fix: "three of them after caesareans".
2. **short: "Not after planned belly surgery, in trials." (minor).** The question asks whether to avoid coffee; the trials measured how
   soon bowel function returned, not whether coffee is safe for every patient (the authors themselves say people with high blood
   pressure may be discouraged from it). The short gave advice the trials do not carry. Fix: "In trials after planned belly surgery,
   coffee helped: across 601 people in 6 trials, the first bowel movement came about 10 hours sooner on average than with water or
   nothing." (30 words)
3. **card (caffeine page, nausea) why: "a small rise cannot be ruled out" (minor).** RR 0.61, 95% CI 0.27 to 1.36 (Postoperative nausea,
   1st paragraph): a rise of up to about a third is inside the interval. Fix: "a rise cannot be ruled out".

Every figure stands (6 trials, 601; 3/2/1; 5 peer-reviewed and 1 search engine; 4/1/1 coffee kinds; −9.98, −7.14, −15.55 h, −0.74 days
with intervals; 476; 359; about 18 hours, editors' calculation). The cups of coffee given stay out. But, how, rate and card 1 stand.

## cl_gen_overdose_at_work (w1260; Tiesman 2019), 0.2.1 → 0.2.2

1. **statement and card (prescription opioids page): "whether the drugs were prescribed could not be told" (minor).** The paper: unable
   to determine whether the drugs "were obtained legally" (Methods, 2nd paragraph; anchor [1]). Fix: "obtained legally" in both.
2. **card "Men and women died of overdoses at work at about the same rate" stood on the prescription opioids page (minor).** It says
   nothing about prescription opioids. Fix: moved to the general page; its text is unchanged.

Every figure stands (543; 0.8 per 1,000,000 FTE; fall 2011–2012, then 23% a year (16% to 31%); all-cause −0.8%, P = 0.1668; RR 4.4
(3.4–5.5); 83/77/73; 2.9/2.4/1.8; 174 = 32%; heroin 118 = 22%, data not shown; published abstract 760, 0.9, 24%, 3.0 and 2.6,
one third, 17%). Short, but, plain, how, rate and the other four cards stand.

## New anchors

None.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_inh_sudden_collapse | 2 (both minor) | the review's own "uncommon" left out of the lines beside "nobody knows how often" |
| cl_nic_smokefree_small_bars | 0 | — |
| cl_opi_opium_heart | 3 (1 minor) | how[2] "two to three times higher" with no comparison; statement range 2 to 2.11 where Table 3 gives 1.99 |
| cl_mdma_social_functioning | 1 (minor) | "heavy use" for the paper's "chronic use" |
| cl_caf_after_surgery | 3 (2 minor) | plain "601 people … half of them caesareans" (half the trials, not the people) |
| cl_gen_overdose_at_work | 2 (both minor) | "prescribed" for the paper's "obtained legally" |

11 problems in 5 of 6 answers (8 minor); no new anchor; 5 answers bumped; 1 short answer changed (cl_caf_after_surgery); 3 cards
changed and 1 moved to another page. No answer needs a change of direction or certainty; no amount or dose anywhere.

Checks: `scripts/editor/v65_anchorcheck.py` with `--all` on v65_w1259.json (27 anchors) and v65_w1260.json (33 anchors): 0 to fix.
Schema (`schema/claim.schema.json`): 0 errors on the six answers. `python3 -I scripts/validate.py`: 0 hard failures.
