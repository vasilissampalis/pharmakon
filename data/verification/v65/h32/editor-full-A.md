# h32 editor's full read, group A, 18 December 2026

I read five new answers in full against each paper's PMC full text (`v65-scratch/h32/text/<reference>/pmc.txt`, and for Carvalho the PubMed
abstract the answer cites): two from writer 1451 and three from writer 1452. I also read the part of `cl_ghb_drink_spiking` (data/claims/ghb-gbl.json)
that writer 1451's patch added this batch (Dalaker et al. 2024). For each I checked the statement, plain, magnitude, limits, grade notes and reasoning,
the lines (q, short, but, how, rate) and every myth-or-fact card. The fixes were applied by `scripts/editor/apply_h32_A.py`, which writes nothing
unless every replacement matches exactly once.

- Four new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read A)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card (one card lost the trial's length, "for 3 weeks").
- No answer gives medical advice; the painkiller, paracetamol and placebo answers report findings only. No answer writes emergency steps.
- After the fixes, every question is at most 12 words and every short answer at most 30.

## cl_gen_tainted_supplements (w1451; Tucker 2018), 0.1.1 → 0.1.2

1. **Statement: "California public health researchers".** No affiliation is in the text read (the erratum itself corrected an affiliation). Fix: "Researchers".
2. **Statement: "not tested for safety or effectiveness before sale".** The paper: "not subject to the premarket safety and effectiveness testing required by
   the FDA for drugs" (Introduction ¶1; anchor 0). Fix: "need not pass, before sale, the safety and effectiveness testing the FDA requires of drugs".
3. **Statement: "so they say nothing of shops".** The paper: the analysis "does not indicate the prevalence of these adulterated supplements at retail
   locations" (Limitations ¶3), and its Discussion cites tainted products found in US shops. Fix: "do not show how common such products are in shops".
4. **Plain: "weight loss products held sibutramine ... muscle products held steroids".** 84.9% and 89.1%, and the paper says "synthetic steroids or
   steroid-like ingredients" (Results ¶8, ¶10). Fix: "most weight loss products", "most muscle products held steroids or steroid-like substances".
5. **Plain: "these drugs can be dangerous".** The paper: "have the potential to cause adverse health effects" (Discussion ¶9; Conclusions ¶2). Fix: "could cause harm".
6. **Statement: "done independently of the FDA" had no anchor.** New anchor (Discussion > Limitations ¶1).

Every figure stands against the Table and Results text (776, 746 distinct; 353, 317, 92, 14; 757; 166, 287, 134, 72; 269, 20, 75, 17, 2; 73, 82, 74, 15;
619, 157, 33, 2; 28 and 19). The lines and both cards stand.

## cl_alc_bar_serves_drunk (w1451; Hughes 2014), 0.1.2 → 0.1.3

1. **Statement, plain, how[2] and an alcohol card: "sold more often" / "served more often" for door staff and seating.** Each venue was visited once
   (Methods ¶2), so 95.1 against 68.8 in 100 is a share of bars that sold, not how often bars sold. Fix: "more of the bars with door staff sold/served";
   "only more seating and older staff went with fewer sales".
2. **Plain: "actors trained with police".** The act was "developed and tested with police" (Methods ¶1; anchor 2); the paper does not say police trained
   the actors (a co-author did, per Contributors). Fix: "trained to act very drunk, in an act tested with police".

Every figure stands against Table 1 and Results ¶1 (61 of 73, 83.6%; 66.7% of 15; 80.8, 90.0, 100.0; χ2 5.491, p 0.019; 96.2/76.2, 97.0/72.5, 95.1/68.8;
60.0 to 94.1, p 0.242; 78.4 to 95.5, p 0.072; 18% of sales; three convictions in 2010). The short answer, but, rate and the other card stand.

## cl_gen_marathon_painkillers (w1452; Küster 2013), 0.2.1 → 0.2.2

1. **Statement: "all recovered, one with some heart damage".** Of the three kidney cases, "one respondent reported ongoing renal problems" (Serious cases
   ¶1; anchor 6). Fix: one kidney case reported ongoing problems, the four with bleeding left hospital after a few days, both heart-attack cases recovered,
   one with some heart damage.
2. **Short: "reported ... problems far more often (16 in 100 against 4)".** 16 and 4 are shares of runners, not how often. Fix: "Not in one big German
   race: more runners who took one reported stomach, urine or heart problems (16 in 100 against 4), with no less pain." (26 words.)
3. **Statement: "The painkillers brought no visible gain".** Causal wording in a cohort. Fix: "Taking painkillers showed no visible gain".
4. **Plain: "mostly bought without a prescription".** The paper says "taken without prescription" (Medication use ¶1). Fix: "mostly without a prescription".
5. **Plain: "Nine runners went to hospital".** These are voluntary reports to the study doctor (Serious cases ¶1, ¶4). Fix: "reported a hospital stay".

Every figure stands (3,913 of 7,048, 56%; 1,931 and 1,982; 16% against 4%, risk difference 13%; 5.1, 3.9 to 6.7; 1.6 to 13.4; 3.0, 2.1 to 4.1; 4% against
0%; p=0.237; 3% against 1%, 2% against 1%; 1,301 and 955; 93%; 11% and 1%; 20% and 1%). The paper's dose analysis stays out. The but, how-points, rate and
both cards stand.

## cl_gen_paracetamol_back_pain (w1452; Machado 2015), 0.2.2 → 0.2.3

1. **Statement, plain and how[3]: GlaxoSmithKline called "a paracetamol maker", PACE "a trial of theirs", and (how[3]) GSK "one of" the companies that
   funded the trials.** The competing-interest note says only that four authors "received support from GlaxoSmithKline for the PACE trial"; the text read
   says neither that GSK makes paracetamol nor which included trial, if any, is PACE, nor which companies funded the eight trials. Fix: "support from
   GlaxoSmithKline for 'the PACE trial' (the text read does not say which included trial, if any, that is)"; plain and how[3] "for a trial called PACE".
2. **Plain, first sentence: "in the trials it did no better than a dummy pill".** Drops "sudden low back pain" and the answer's own hedge. Fix: "in
   trials in sudden low back pain it was no detectably better than a dummy pill".
3. **Plain: "less than the smallest change patients notice".** The 9 points is the reviewers' minimal clinically important difference (Data synthesis ¶2).
   Fix: "the smallest change the reviewers count as mattering to patients".
4. **Plain and how[2]: liver tests "came back abnormal nearly four times as often".** The paper counts patients: "nearly four times more likely to have
   abnormal results" (Adverse effects ¶1). Fix: "nearly four times as likely ... to have abnormal liver blood tests".
5. **Grade, risk of bias: "rated without a high-risk domain by the reviewers".** That would be read off Figure 2, which is not in the text. Fix: "the
   reviewers rated its outcomes high quality, so not downgraded for study design" (Table 4; the GRADE rule in Methods).
6. **Statement: "the painkiller guidelines then recommended first" had no anchor.** New anchor (Introduction ¶2).

Every figure stands against the Results text and Tables 1, 4 and 5 (13 trials, 5,366; 3 and 1,825; 10 and 3,541; −0.5, −2.9 to 1.9; 0.4; 0.4; 1.4, −1.3 to 4.1;
−3.7, −5.5 to −1.9; −2.9, −4.9 to −0.9; 1.0; 1.2; 3.8, 1.9 to 7.4, 1,237 in 3 trials; Egger P=0.21; eight industry-funded trials). The short answer, but,
rate and both cards stand.

## cl_gen_open_label_placebo_pain (w1452; Carvalho 2016), 0.2.1 → 0.2.2

1. **how[1]: "how bothersome the pain felt did not clearly change".** P = 0.195 compares the two groups (Outcomes at 3 weeks ¶1); in the switched group
   bothersomeness fell 34% (3.2 ¶2). Fix: "did not clearly differ between the groups".
2. **Statement: "everyone heard a warm, positive explanation ..., so the trial cannot separate the pill from that explanation".** Both groups heard the
   same explanation before the envelope was opened (2.3 ¶1–2; anchor 1), so the comparison does separate the pills from usual care; what it cannot show is
   whether the pills help without the explanation. Fix: "both groups first heard the same warm, positive explanation ..., so the trial cannot say whether
   the pills would help without it".
3. **Statement: "almost all kept taking their usual pain medicines".** The paper: 87% (Limitations ¶3; anchor 7), kept unchanged (2.2 ¶2). Fix: "most (87 in
   100) were taking usual pain medicines, kept unchanged during the trial".
4. **Statement: Bial called "a drug company".** The text says only "Bial (Porto, Portugal) provided placebo pills". Fix: as the paper names it.
5. **Plain: "When the second group later got the same pills, they improved too."** An exploratory follow-up with no control group (3.2; anchor 6), which
   the statement says and the plain did not. Fix: "..., though with no group to compare them with".
6. **General card 1: "taking dummy pills for 3 weeks".** The cards carry no timing. Fix: "for 3 weeks" taken out (its why already says "short trial").

Every figure stands against the PubMed abstract and the PMC text (97 randomised, 83 analysed, 14 excluded, 3 and 4 dropouts; 1.5, 1.0 to 2.0; 0.2, −0.3 to
0.8; 2.9, 1.7 to 4.0; 0.0, −1.1 to 1.2; P = 0.195; 38, 7 and 31; 1.5, 0.8 to 2.3; 3.4, 2.2 to 4.5; 30 of 33; 21 of 30). The short answer (30 words), but,
rate and the other card stand.

## cl_ghb_drink_spiking (ghb-gbl.json; only the part added by writer 1451's patch: Dalaker 2024), 0.6.2 → 0.6.3

1. **Grade reasoning: the patch put its Oslo sentence before "Not used from it: its suggestion that people may suspect spiking to escape blame ...", so "it"
   now named the Oslo study.** That sentence was written for the 2010 review (it stands in 0.5.2's reasoning); the Oslo paper says nothing of the kind, and
   pinning a "to escape blame" suggestion on it made light of the people affected. Fix: "Not used from the 2010 review (Németh et al.): ...".
2. **Statement, plain and magnitude: the harms people reported were left out, and only "64 went home" and "6 to hospital" given.** The paper reports memory
   loss in 63%, vomiting 20%, nausea 14% (Results ¶2), and 30 kept under observation and 10 given treatment for symptoms (Results ¶5; anchor 42). Without
   them the Oslo figures read as if few were affected. Fix: symptoms added to the statement, plain ("most of the 100 reported memory loss") and magnitude;
   the 30 and 10 added to the statement and magnitude. New anchor (Results ¶2).
3. **Short answer answered beside the question.** The question asks whether GHB is the usual "date rape drug", but the short line led with the Oslo study,
   which left out everyone who had been sexually assaulted. Fix: "Not in these studies. In 1,014 UK reported sexual assaults, GHB turned up twice, alcohol in
   almost half; none of 100 Oslo people fearing spiking had GHB." (27 words; Scott-Ham & Burton anchors 7 and 10). how[0] now carries the Oslo count: "15 of
   100 had a drug they had not said they took, such as clonazepam, MDMA or amphetamine; 6 were sent to hospital."
4. **General card ("most ... needed hospital care", false): its why gave only "64 went home".** Fix: "6 of the 100 were sent to hospital for further treatment
   of poisoning and 30 were watched for some hours; 64 went home without observation or treatment."
5. **GHB card's why: "the tests missed some drugs".** The authors say they did not test for some drugs (Possible drink spiking cases ¶1), not that tests
   failed. Fix: "the tests did not look for some other drugs".
6. **Statement: the funding named for Dalaker had no anchor.** New anchor (the PMC record's funding statement).

Every Dalaker figure stands against Results ¶1–5 and Tables 1 to 3 (100, 62, median 24; 100 blood, 72 urine; median 5 hours, IQR 2–14; 12 against 4,
p = 0.02 and 0.033; 48 within 4 hours; 15 with unreported drugs and each drug count; GHB 0; 91, 66, 3, 9; 1.00‰ against 0‰, p<0.001; 64 and 6; no deaths;
30–50 minutes and 3 to 10 hours, second-hand). Nothing in the added part makes light of spiking or suggests anyone's symptoms were imagined: the authors'
possibility that people underestimate what they drank stands as theirs, beside their other two readings. The other cards (ghb-gbl 2, benzodiazepines,
alcohol, general 1), the but and the rate stand.

## New anchors

- tucker_2018, Discussion > Limitations, 1st paragraph: the analysis was done independently of the FDA (qualifies).
- machado_2015, Introduction, 2nd paragraph: guidelines consistently recommend paracetamol as the first-line painkiller (qualifies).
- dalaker_2024, Results, 2nd paragraph: the symptoms most often reported, memory loss 63%, vomiting 20%, nausea 14% (supports).
- dalaker_2024, Funding: the Norwegian Research Fund for General Practice; the funder had no role (qualifies).

## Counts

31 problems in 6 answers: supplements 6, bars 2, marathon 5, paracetamol 6, open-label placebo 6, drink spiking 6. Four new anchors; no checked anchor
changed. No certainty, status or direction changed. Changed lines: 2 short answers (marathon, drink spiking) and 5 how-points (bars how[2]; paracetamol
how[2], how[3]; placebo how[1]; spiking how[0]). Changed cards: 4 (bars alcohol 2; spiking ghb-gbl 1 and general 2; placebo general 1).

Most serious: the misplaced "Not used from it" in the spiking answer's reasoning, which pinned on the Oslo study a suggestion that people may suspect
spiking to escape blame; then the placebo how-point that read a between-group P value as "did not change", and the marathon statement's "all recovered".

Checks:
- `scripts/editor/v65_anchorcheck.py` on v65_w1451.json and v65_w1452.json with `--text /home/claude/v65-scratch/h32/text --all`: 29 and 33 anchors, 0 to fix;
  on ghb-gbl.json (anchors not yet checked): the 2 new dalaker_2024 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all six answers.
- `python3 -I scripts/validate.py`: 15 hard failures, all the known one ("cl_ghb_drink_spiking points to unknown study card sc_dalaker_2024", one per
  dalaker_2024 anchor, 13 before and 15 now with the two new anchors; the card sits in `_incoming` and is merged at publishing).
