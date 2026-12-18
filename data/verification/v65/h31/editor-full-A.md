# h31 editor's full read, group A, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h31/text/<reference>/pmc.txt`): two from writer 1401 and three from
writer 1402. I also read the part of `cl_gen_drug_busts_overdoses` (data/claims/general.json) that writer 1401's patch added this batch (Kral et al. 2025).
For each answer I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card. I applied the fixes with `scripts/editor/apply_h31_A.py`. That script writes nothing unless every replacement matches exactly once.

- No checked anchor's extracted text, page or locator was changed. Two new anchors were added (listed below).
- No answer quotes more than 15 words, and none has more than one quotation (only Yakubi's "reach early").
- No amount, dose, timing or how-to-take appears in any question, line or card.
- No answer gives medical advice, and none writes emergency steps.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_fent_stimulant_lacing_myth (w1401; Kelly 2025), 0.1.3 → 0.1.4

1. **Statement, plain and how[0]: "on purpose" was dropped.** The answer said no one had added fentanyl to cocaine or meth. The paper says "no participant reported
   intentionally adding fentanyl to stimulant products" (Results > Speculated motivations ¶1; anchor 6). Participants did describe accidental mix-ups, so the
   word matters. Fix: "...on purpose" (statement); "None said they had put fentanyl in cocaine or meth on purpose" (plain); "nobody said they had done it" (how[0]).
2. **Short answer: "Not as the story goes." stated the myth false in general.** This is 30 interviews in one state, and the authors note that participants may have
   held back beliefs that seemed risky to share (Discussion ¶7; anchor 12). Fix: "Not that these sellers knew of. None of 30 people in prison in Rhode Island for
   making or selling drugs knew of it first-hand; most blamed accidents." (27 words.)
3. **Cocaine card 1 spoke of a wider group than the one measured.** It began "People who knew both the cocaine and opioid trades thought...". Fix: "In a
   Rhode Island prison study, sellers who knew both the cocaine and opioid trades thought big suppliers were unlikely...".

Every figure stands:
- 30 participants; mean age 35 (21 to 53); 26 men; last arrest: 14, 12, 3 and 1; weekly income $3,250 (IQR 1,612.50 to 6,250).
- 24 (80%) had heard of fentanyl in stimulants, and 24 (80%) had heard of deliberate adding; 20 (66.7%) believed in mix-ups; 96.7% believed fentanyl is put into drugs on purpose in general.
- The second-hand drug-checking figures, 21.5% and 8.9% of 718 samples and none of 131 and 29 in New York City, are marked as second-hand.

The harm is stated plainly in the statement, plain, how[3] and a card. The but, rate and the other five cards stand.

## cl_opi_marketing_children (w1401; Yakubi 2022), 0.1.2 → 0.1.3

1. **Statement: "the youth plans and campaigns found are Janssen's" left out the multi-company advocacy aimed at the young.** In the children section, the Pain Care
   Forum, a coalition of drug makers and advocacy groups, gave a 2006 briefing to Congress that "advocated for pain treatment in young patients" (Results > Opioid
   industry targeting of children > Advocacy to policy makers ¶1–2). Fix: "the company plans and the two youth campaigns described are Janssen's (one with Janus),
   and a June 2006 briefing to members of the US Congress by the Pain Care Forum ... also argued for pain treatment in young patients" (new anchor).
2. **Plain, how[0] and card 1: "sports coaches".** The paper says only "coaches" (Corporate strategic planning ¶2; anchor 3). Sports appear only in the other
   team's tagline. Fix: "coaches".
3. **Plain, how[1] and card 2 (minor): the school-nurse programme was "presented as fighting" teen prescription drug abuse.** The paper says it "proposed
   bringing awareness to prescription drug abuse among teenagers" (Unbranded campaigns ¶3; anchor 6), and the statement already says "raising awareness". Fix:
   "raising awareness of".

Every date and fact stands: 2003 Duragesic summary; October 2011 and May 2012 coalition meetings; 2008 market research; Smart Moves, Smart Choices (2008, website 2010,
Janssen listed until November 2018); Growing Pains (December 2011, members from 13, website 2013 to at least 2021); 503 documents and 62,703 pages. The authors'
reading ("explicitly developed and launched as a means to market opioids") is given as theirs. The rise in harms is kept apart as context that the study does not link to the campaigns. The short answer, but, rate and how[2] and how[3] stand.

## cl_gen_drug_busts_overdoses (general.json; the Kral 2025 part added by w1401's patch), 0.2.2 → 0.2.3

1. **Statement, grade and status: "different teams" is wrong.** Bradley Ray is first author of Ray et al. (2023, Indianapolis) and last author of Kral et al. (2025,
   San Francisco), by the Crossref records (`data/references/society.json`, ray_2023; `data/auto/papers/crossref-myths-1218d.json`, kral_2025). The San Francisco
   paper also presents the Indianapolis work as the study its results align with (Discussion ¶1). METHODS §6.4 defines `replicated-same-team` as "two or more
   studies in the same direction that share investigators", and there is a precedent in two cohorts sharing authors (SENIOR-DECISIONS 28). Fix: the statement's
   first sentence names the shared author (an editors' note from the Crossref records); the status sentence, the inconsistency note and the reasoning are reworded;
   the status is changed from `replicated` to `replicated-same-team`. Certainty is unchanged (very low).
2. **General card 1 and its why: "more opioid overdose deaths ... in two US cities".** Indianapolis's fatal overdoses are all accidental overdoses, not split by
   substance (Ray 2023, anchor 1). Fix: "more overdose deaths".

Every Kral figure stands, checked against the abstract, Results and Tables 1 and 2:
- 2,653 events (abstract) against 2,674 (Results), flagged; 2,181, 1,833 and 1,686 deaths.
- 100 m: 1.74 (1.06 to 2.83), 1.55, 1.45 and 1.27 (1.11 to 1.46).
- 250 m: 1.39 and 1.18. 500 m: 1.29 and 1.12.
- Fentanyl deaths at 100 m: 1.47, 1.25 and 1.20, not significant; the day-1 model did not converge.

The hedge "may be having an unintended negative consequence" is kept; the proposed mechanism is marked as not tested; the limits match Discussion > Limitations.
The short answer ("1.74 times higher ... than expected") is the model's risk ratio as the checker worded it. The but, how-points, rate and card 2 stand.

## cl_can_secondhand_smoke_arteries (w1402; Wang 2016, Chambers 2023), 0.1.2 → 0.1.3

1. **Short answer: "Not as the story goes." stated the myth false in general from a rat study.** The statement says "not shown to be harmless", and the authors write
   that it "is not necessarily harmless" (Discussion ¶7; anchor 9). Fix: "Not shown to be. In rats, brief exposure to cannabis smoke weakened how arteries widen
   as much as tobacco smoke did, and for longer." (24 words.)

Every Wang figure stands, checked against Table 1 and the Figure 4 and 6 legends:
- 30 minutes: 9.1/4.6/5.3, 7.5/2.4/2.2, 9.9/4.3/5.5, and 11.0/11.4/11.7 for air.
- Paperless group: 13.2 to 2.5. One minute: 13.7 to 8.1, 15.1 to 7.7, and 12.9 to 12.3 for air.
- Direct comparison: 11.7/4.0/8.5, 12.5/4.9/3.4 and 11.2/10.8/11.1; P = 0.97 and 0.46. The 90-minute group: 15.9 to 10.7.
- The table's label mismatch for the 90-minute group (regular in the table, THC-free in the text) is flagged.

Every Chambers figure stands, checked against Table 2 and the Results:
- 35.1 to 40.2%; 36.7 to 44.3%.
- 12.6 against 2.4, 4.8 against 1.8, and 5.3 against 1.4%.
- 4,749, 5,035, and 77 in 100 (the editors' calculation).

The rat-only, anaesthesia, surrogate-measure and real-world-level limits are kept in the statement, plain, but and rate. The question, how-points and both cards stand.

## cl_nic_vape_bans_taxes_smoking (w1402; Friedman 2024, Friedman & Pesko 2022), 0.1.2 → 0.1.3

1. **Statement: the 2024 study's funders were incomplete (minor).** The PMC record's funding list names the NIH, the FDA Center for Tobacco Products and the US
   National Institute on Drug Abuse. Anchor 9 gave only the first two. Fix: the third is added in the statement, on a new anchor.
2. **Plain and how[2]: Maryland's rule "went with ... less smoking too" rests on the Discussion alone.** The Discussion says it "was associated with reductions in both
   vaping and smoking". The Conclusions say only that "the increase in smoking was not evident for Maryland's policy" (anchor 7). Fix: "went with less vaping and no
   rise in smoking" (plain, how[2]). In the statement, after "the authors write, less smoking too", the fix adds "(their Conclusions say only that the rise in smoking
   was not evident with it)".

Every figure stands, checked against the Results text and Table:
- 2024 study: −3.6 (−5.0 to −2.1) and −3.4; +2.2 (1.0 to 3.4) and +3.0 (1.5 to 4.6); +2.3 and +3.1; 76 to 80% and 22 to 30%; 3.1 to 4.4 per 5.
- 2024 study: 2018 means of 4.5, 10.0 and 15.4%; 376,963 and 242,154; Maryland −1.1.
- 2022 study: −2.5 (−3.68 to −1.38), +3.7 (1.30 to 6.12), P = 0.054, RRR 2.078 (0.890 to 4.852), and −2.5 and +2.5; 38,906; about 58% response.
- The 37% expert figure is marked second-hand.

"Gaps against other states' trends, not rises and falls" is kept. The same-team status and the age limits (18 and over) are kept. The short answer, but, how[0],
how[1], how[3], rate and both cards stand.

## cl_her_prison_heroin_treatment (w1402; Liebrenz 2020), 0.2.0 → 0.2.1

1. **Statement: the treated men "saw the prison psychiatrist far more often (22.7 in 100 against 1.5)" read a share of men as a frequency.** The paper gives the
   share with "at least one consultation" (Results > Preliminary analyses ¶3; anchor 10). Fix: "were far more likely to have seen the prison's psychiatric service
   (at least once: 22.7 in 100 against 1.5)".
2. **Plain (minor): "half the men stayed about seven months or less".** The median of 7.3 months is the treated men's; the others' median is 3.0 (Table 1;
   anchor 13). Fix: "half the treated men".

Every figure stands, checked against Tables 1 and 2:
- 1,885 men, 2,239 terms, 97 and 1,788; 46.4% also on methadone; 120 places, 6 and then 10 treatment places.
- Work days 17.0 and 18.7; sick days 1.0 and 0.0, with 50.5 and 75.9% having none; barn work 3.4 and 1.9; wages 36.6 and 33.0 CHF.
- Adjusted: about 1.5, 1.5 and 1 day; median stays 7.3 and 3.0 months.
- The abstract's age mix-up is flagged and the table followed.

The zero events are worded with their limits (records only, no comparison group, short stays, too few to rule out rare problems). The short answer, but, how-points,
rate and both cards stand.

Note: this answer's changelog lists 0.1.0, 0.2.0, 0.1.1, 0.2.0 (the writer's fix pass and the checker's records out of order). The version is now 0.2.1, and the
earlier lines were left as written.

## New anchors

- `cl_opi_marketing_children`, yakubi_2022: Results > Opioid industry targeting of children > Advocacy to policy makers, 1st and 2nd paragraphs. Locate: "Pain Care
  Forum advocated for pain treatment in young patients" (the Pain Care Forum's 2006 briefing to Congress argued for pain treatment in young patients). Supports.
- `cl_nic_vape_bans_taxes_smoking`, friedman_2024: Funding (the PMC record's funding list). Locate: "[FUNDING] US National Institute on Drug Abuse". Qualifies.

Both are ai-located, by "AI reader (v65 editor's full read A)". The shared author of the two busts studies is reference metadata from the Crossref records, given
as an editors' note, not as an anchor.

## Summary

| Answer | Problems | Most serious |
|---|---|---|
| cl_fent_stimulant_lacing_myth | 3 | "on purpose" dropped where no one had added fentanyl (accidents were described); short answer stated the myth false in general |
| cl_opi_marketing_children | 3 (1 minor) | the youth plans called Janssen's alone, leaving out the multi-company forum's advocacy for treating young patients; "sports coaches" |
| cl_gen_drug_busts_overdoses (patch part) | 2 | "different teams": the two studies share an author, so `replicated` → `replicated-same-team`; a card called Indianapolis deaths opioid deaths |
| cl_can_secondhand_smoke_arteries | 1 | short answer stated the myth false in general from a rat study |
| cl_nic_vape_bans_taxes_smoking | 2 (1 minor) | Maryland's "less smoking" rests on the Discussion while the Conclusions say only "not evident"; a funder missing |
| cl_her_prison_heroin_treatment | 2 (1 minor) | a share of men who saw the psychiatric service at least once read as how often they saw it |

That is 13 problems in 6 answers (3 of them minor), with 2 new anchors and no change to any checked anchor. One status changed (drug busts: replicated →
replicated-same-team). No certainty or direction changed. Changed lines: 2 short answers (Kelly, Wang) and 4 how-points (Kelly how[0]; Yakubi how[0] and how[1]; vapes how[2]). Changed cards: 4
(Kelly cocaine 1; Yakubi 1 and 2; busts general 1).

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1401.json and v65_w1402.json with `--text /home/claude/v65-scratch/h31/text --all`: 85 anchors, 0 to fix. On
  cl_gen_drug_busts_overdoses: the 10 kral_2025 anchors pass; the 9 ray_2023 anchors cite PDF pages whose text is not in this batch's folder, as before the fixes.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 20 hard failures, the same 20 as at HEAD before the fixes. They are all "unknown reference kral_2025" and "unknown study card
  sc_kral_2025" on cl_gen_drug_busts_overdoses: the patch was applied before kral_2025's reference and slim card were merged. None comes from this read.
