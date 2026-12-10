# Writer 1125, batch h18 — report (2026-12-10)

Three new answers (general lane), 24 anchors, anchor check clean (24/24), schema valid. No existing answer covered
fly agaric, nutmeg or Argyreia/LSA (searched `data/claims/*.json`, incl. `cl_psi_*`, `cl_lsd_*`). Three slim cards in
`data/study-cards/_incoming/general/` (check_card: all pass). No quotation shown to readers in any answer.

**cl_amanita_magic_mushroom** (section 6; pages general, psilocybin; 8 anchors). Moss & Hendrickson (2019): 34 poison-centre
cases (Oregon/Alaska, 2002-2016). The paper names ibotenic acid and muscimol and never mentions psilocybin; the answer says
only that psilocybin is not among the compounds it names. Onset and duration times, the "bite" amount and the identification
features left out by the batch rules.
- **Page numbering:** the Online First PDF is not printed 1-6. PDF p. 1 is a T&F download cover; the article's printed pages
  1-5 are PDF pp. 2-6 (headers "2" to "5" on PDF pp. 3-6). The prepared texts p1-p6 are PDF pages, so anchors cite
  "PDF p. N" (printed page = N − 1). `data/access/pdf-page-basis.json` should be corrected.
- The abstract disagrees with Table 1: 25 symptomatic (table: 24, editors' sum) and "4 (25%)" symptomatic accidental child
  cases (table: 4 of 12, 33%). The text's "9 of 16 symptomatic cases of AM" (PDF p. 4) also differs from the table's 14. Table followed.

**cl_nutmeg_legal_high** (section 6; page general; 8 anchors). Ehrenpreis et al. (2014): 32 Illinois cases. No amounts anywhere
(the paper's tablespoon and gram examples left out).
- Table 1 grades no outcome "major" although one patient was ventilated about 24 h; text gives 3 unintentional adults of
  unknown age, table 2 (table followed); Table 2's percentages are of effects, not people, and its total prints 0 for
  respiratory depression against 1 in the intentional column.

**cl_lsa_legal_lsd** (section 3, what the seeds contain, as `cl_lsd_1p_lsd`; pages general, lsd; 8 anchors). Paulke et al.
(2015): ten seeds, two German products, identification only. No content per seed or gram; variation given as Table 1's
seed counts and the authors' earlier ratio (about 0.3-6% of 2011 samples). "Not LSD" rests on LSD being absent from Table 1
(editors' reading). Effects, mechanism and legality are cited by the authors, marked second-hand. Morning glory not analysed: said.

No paper added nothing.

**Fix pass after checker 1129 (2026-12-10).** Moss anchors kept on the article's own pages as the editor renumbered them,
written as "p. N" strings (the renumbering left bare numbers, which the claim schema refuses). Panther cap stomach upset now
8 of the 9 symptomatic (7 of 8 symptomatic foragers) in statement and magnitude. LSA statement and plain line: "considered"
the main active ingredient, other alkaloids tentative, LSD "not among the compounds the paper lists". The removed lsd card is
replaced by one on the cited case-report effects. No new anchors; anchor check clean (24/24, --all), schema valid.
