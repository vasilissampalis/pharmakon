# Claim writer 858 (round `pdf-2026-12-03`): report

Files: `data/claims/_incoming/pdf1203_w858.json` (3 new claims) and `data/verification/pdf-2026-12-03/858_simple.json`
(3 answers, 8 myth-or-fact items over 4 pages). No patch file: no existing answer asks any of these questions (checked
`data/site/simple.json` and `grep` in `data/claims/`); the nearest neighbours (crack against powder, PCP and prolonged
psychosis, amphetamines and violence, single doses of methamphetamine) are left alone. All three ids are already in
`data/site/pages.json` under "myths", so that list is unchanged.

## The answers

**`cl_coc_prenatal_exposure`** ("Were 'crack babies' real?", cocaine, section 9; pages cocaine, general). Frank et al.
(2001: 36 of 74 articles, 17 cohorts, children to age 6), Ackerman et al. (2010: 32 articles, 15 cohorts, school age,
read with the 2011 erratum that replaces the last sentence of p. 563) and Betancourt et al. (2011: 120 adolescents of
224 enrolled). **Very low**: observational start, −1 risk of bias (both reviews AMSTAR 2 critically low; cocaine
inseparable from tobacco, 53 of 55 exposed children in the cohort), −1 imprecision (neither review prints an effect
size; the cohort's intervals still allow about half a standard deviation). Relation `insufficient-evidence`, status
replicated: the predicted catastrophic picture is absent in all three, but the cohorts overlap, so these are not three
independent tests.

**`cl_pcp_violence`** ("Does PCP make people violent or superhuman?", pcp, section 6). McCarron et al. (1981) alone.
**Very low**: descriptive start low, −1 risk of bias (850 of the 1,000 episodes from prison wards, "violent" undefined
and taken from notes read after discharge, the abstract naming an emergency department). The strength sentence is an
impression with no count, and the claim says so.

**`cl_meth_sleep_deprivation`** ("Does meth help people get through a night shift?", methamphetamine, section 5). Hart
et al. (2003). **Very low**: within-person placebo-controlled start high, −2 risk of bias (RoB 2 high for selective
reporting, most results "data not shown", likely unblinding), −1 imprecision (7 people, no effect size anywhere).

## Where a card and the PDF disagree

- `sc_frank_2001` calls the 28-exposed/523-unexposed cohort "the largest prospectively recruited cohort"; p. 1616 reads
  **oldest** (checked on the rendered page). The claim says oldest.
- `sc_mccarron_1981` counts 202 described violent episodes; p. 238 prints 130 + 43 + 2 + 29 = 204 unless the 2 shooting
  into windows sit inside the 43, so the claim says "about 200 … about 150 undescribed". Its PCP-only shares
  (35.5%/35.2%) recompute to 35.6%/35.1% (rounding).
- `sc_hart_2003`'s recount is confirmed: 39 of 74 marks fall below the critical F of 13.75 at 6 denominator degrees of
  freedom (21/46, 11/19, 7/9); the four contradictory F values and the unmarked F = 9.10 are as the card gives them.
- No reference record disagrees with its PDF.

## Missing, and for the editor

Brecher et al. (1988) on PCP and violence (10.1097/00004714-198812000-00003) is in the library with no card and would
change the PCP answer most. Bada et al. (2007), the one large behaviour study with a direct effect, cannot be traced
from Ackerman's reference list (its reference 20 is a 2005 paper; no DOI printed); also unread, no DOI printed: the 1998
language meta-analysis Frank criticizes, the reviews' primary cohort papers, and Wiegmann et al. (1996).

The brief's wording for question 39 ("after a night without sleep") does not match the paper: it is a simulated night
shift with an 8.25-hour sleep opportunity, so the question asks about a night shift and the answer says sleep loss was
never tested. The 'crack babies' answer would also fit a drugs-in-pregnancy section, if one is made.
