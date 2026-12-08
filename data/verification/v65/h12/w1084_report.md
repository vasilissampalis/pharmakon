# Writer 1084, batch h12 (2026-12-08)

## Myth 1: street buprenorphine to get high
New answer `cl_bup_street_use_reasons` (section 10, describes, very low, draft), resting only on Lofwall & Walsh (2014), a narrative review with no search: 7 anchors (pp. 315–321). Every figure is second-hand and marked as such. Figures on reasons come from one Malaysian survey (81% treat addiction, 70% withdrawal, 57% cheaper than heroin, 36% pleasure). The other surveys are summed up only as "commonly >75%" self-treatment. Sources of supply (p. 317) and route or product comparisons are left out on purpose. Industry payments are declared beside "no conflicts"; stated as printed.

## Myth 2: swapping one addiction for another
- `cl_opi_treatment_mortality` patched with Santo et al. (2021), 7 anchors. Read from the version corrected on 19 July 2023. Unlike Sordo 2017, it compares the first 4 weeks after leaving with time in treatment directly (RR 6.01). The rating stays very low: the team and cohorts overlap with Sordo's. **Editor:** you could argue for low, since it adds ROBINS-I appraisal and 36 cohorts.
- Santo's text and abstract call RR 0.41 "unintentional drug-related" deaths. Table 2 gives that figure for all drug-induced deaths and 0.35 for unintentional ones. The table wins.
- Santo's prison results left out (outside this answer's population).
- `cl_opi_maintenance_works` patched with Mattick et al. (2009), 7 anchors. The text's CI "3.26-2.04" is a misprint: the table gives 6.04. Gunne 1981 is listed under excluded references but analysed.
- Neither 2009/2021 paper says in plain words that methadone or buprenorphine causes physical dependence. The answer keeps the 2014 review's statement, now labelled "the 2014 review", and adds Mattick 2009's description of methadone as an opioid that stands in for heroin and prevents withdrawal.

Slim cards: lofwall_2014, santo_2021, mattick_2009.

## Fix pass (checker 1087)
- Restored, as new anchors (ai-located, whole pages): `cl_opi_treatment_mortality`:19 (Santo PDF p. 10, coroners' attribution of liver deaths, used by the hepatitis sentence) and :20 (PDF p. 12, studies largely limited to people ever treated; "nearly all" made "largely limited").
- Magnitude: cohort counts for unintentional opioid and suicide rows removed.
- `cl_opi_maintenance_works` plain: 7 trials for retention, 6 for heroin tests (RR 0.66 is urine or hair only; no sentence tied it to retention); crime and deaths "looked lower"; no "not a swap" verdict; the 31 buprenorphine trials named as a review.
- `cl_bup_street_use_reasons` plain: "buy" made "use".
- Lines, rates and cards: all of checker 1087's fixes were already in w1084_simple.json; no disagreements.
