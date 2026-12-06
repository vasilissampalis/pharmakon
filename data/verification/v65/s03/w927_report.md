# Writer 927, batch s03 — report (2026-12-06)

**Written.** Three new answers (`data/claims/_incoming/v65_w927.json`): `cl_cath_bath_salts_zombie` (6 anchors),
`cl_scb_zombie_outbreak` (5), `cl_pcp_wet_embalming` (6). One patch (`patch_v65_w927.json`): `cl_mdma_occasional_use`,
3 new anchors, bump minor. Four slim cards: `sc_karila_2015`, `sc_adams_2017`, `sc_holland_1998`, `sc_parrott_2002`
(all pass `check_card.py`). Lines and two myth-or-fact cards per answer in `w927_simple.json`.

**What each answer rests on.**
- Bath salts: Karila et al. (2015) only, a narrative review with no appraisal and no pooling, so every figure is
  second-hand and the answer says so. It carries the 236-patient US poison-centre series (agitation 82%, combative 57%),
  the four series whose agitation shares run 26% to 82%, the outcomes (49% released, 21% intensive care, one death),
  the scale figures (22904 DAWN visits in 2011) and the review's own cautions. The review's single sentence on violence
  cites another paper and has no numbers; it is reported as that and nothing more.
- Synthetic cannabinoids: Adams et al. (2017), the Brooklyn outbreak itself — 33 exposed, 18 transported, 8 sampled,
  metabolite in all 8, AMB-FUBINACA in the product, the index patient's sedation and 9-hour recovery. The potency
  comparison (85× THC) is in vitro and is labelled so in the statement, as the paper's own Figure 1 legend asks.
- "Wet"/"fry": Holland et al. (1998) — one GC/MS analysis of one Houston sample (PCP plus congeners, solvents and PCP
  starting materials; the method cannot see formaldehyde), the unpublished New Haven five-sample analysis and the
  clinicians' counts, all marked second-hand, and the mixed urine results, which the answer keeps against the
  "it is always PCP" reading.
- MDMA patch: Parrott et al. (2002) adds the lightest-use band (109 people, 1–9 occasions) and the rise across bands.
  It is self-attribution with no comparison group for those questions, and the patch says so in statement, plain,
  magnitude and reasoning; the rating stays very low and the answer stays "insufficient evidence".

**Where a source disagrees with itself.**
- Parrott 2002: the abstract gives 36 in the heavy group and labels the middle memory figure (52%) as heavy; the
  methods, Table 1 and the discussion give 37 and moderate. The table is followed. The discussion prints the memory
  chi-square as 42.76, the abstract and Table 1 as 42.74; 42.74 is used.
- No abstract/table conflict found in Karila 2015, Adams 2017 or Holland 1998. Adams' abstract and discussion say the
  compound's potency "accounts for" the zombielike behaviour; that is an inference from cell assays, and the answer
  reports it as the authors' explanation, not as a measurement.

**Page numbering.** Holland 1998: prep's guess was right this time — PDF page 1 is the Taylor & Francis download cover,
and p215 is the article's first printed page. Nothing renamed. The Holland scan breaks digits across spaces
("1 0%", "1 .8%", "1 5"); figures written in anchors were chosen so each is also printed intact somewhere on the cited
page, and the Yale 1.8% positivity rate was left out for that reason.

**Nothing left out.** All four papers were used. Prosser & Nelson 2012 is not in the folder and was not used.

**For the editor.**
1. `cl_cath_bath_salts_zombie` is given status **replicated** (agitation commonest in four separate series, two
   countries) although all four reach us through one review; "single-study" would also be defensible.
2. The "no cannibalism" line is a statement about this review only, anchored to Table 3 with an editors'-reading note,
   because a negative cannot be located on a page. If the checker wants it anchored differently, say so.
3. The MDMA patch adds a second paper to an answer whose grade domains are all written about Jager 2007; the domains
   were left as they are and the reasoning explains why the survey does not raise the rating.
