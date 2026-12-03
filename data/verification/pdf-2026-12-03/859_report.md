# Claim writer 859: items 40–42, 3 December 2026

Files: `data/claims/_incoming/pdf1203_w859.json` (three new claims, schema-valid), `859_simple.json` (plain lines; six
myth-or-fact items, all false, keyed to every page), `859_calculations.py`. No patches: the site's supervised-injection
and naloxone answers ask about deaths. The three ids already stand on the myths page (`m-policy`). Every number was
checked in the PDFs; tables and Figure 1 on rendered pages.

## Claims

**40. `cl_gen_needle_programs`** (general, heroin, cocaine, methamphetamine). Wodak & Cooney (2006) only, a narrative
review: draft, statement says second-hand. Drug use: 12 studies named for no convincing evidence of harm (7 on drug use,
editors' count), without numbers; its one drug-use figure (Watters 1994: median injections 1.9 to 0.7 a day after
attending) has no comparison. HIV: 6 of 10 protective, 2 more HIV, 2 none; no trial; "overwhelming" reported, not
adopted. Hepatitis: one paragraph, no numbers. **Very low** (low; −1 risk of bias, −1 indirectness, −1 imprecision);
insufficient evidence; single study. Would change it: Guydish et al. (1993), AIDS 7:871–876; Watters et al. (1994), JAMA
271:115–120; Gibson et al. (2001), AIDS 15:1329–1341 (no DOIs printed).

**41. `cl_opi_supervised_injection_crime`** (heroin, fentanyl-and-analogues, general). Wood et al. (2006), plus one anchor
from the crackdown paper it cites (Wood et al. 2004, pp. 1551–1552: from 7 April 2003). Charges 124→116, 174→180,
302→227 a month; trafficking interval −60% to +48% (editors'). The "no rise" rests on the March–April spike; outside it,
about 120 against 86 a month (figure reading). Printed years both fall after the opening: a misprint is likely, said
so. **Very low** (−2 risk of bias, −1 imprecision); insufficient evidence; single study. Would change it: Freeman et al.
(2005), Drug Alcohol Rev 24:173–184; a controlled series of recorded offences.

**42. `cl_opi_naloxone_risk_compensation`** (heroin, fentanyl-and-analogues, prescription-opioids; `general` added, a policy
belief). Tse et al. (2022): no study found more drug use or overdoses; two heroin falls; small, mostly uncontrolled,
self-reported. **Very low** (−1 risk of bias, −1 imprecision); insufficient evidence, not "no effect"; replicated (seven
independent studies, none finding a rise). Reader 845's report was not in: built on card and PDF. Would change it: Jones
et al. (2017), https://doi.org/10.1016/j.addbeh.2017.03.008; Seal et al. (2005), https://doi.org/10.1093/jurban/jti053;
Coffin et al. (2016), https://doi.org/10.7326/m15-2771. The economic study behind the belief is a working paper: not a
source.

## Cards and records against the PDFs

- Records `wodak_2006`, `wood_2006b`, `tse_2022`: match the PDFs.
- `sc_tse_2022`: agrees. Confirmed: heroin n printed 2,403 where those studies enrolled 442; Jones's cannabis p printed
  0.10, about 0.01 by its chi-squared; Wagner's follow-up about 34. It omits the second Jones subgroup's figures.
- `sc_wodak_2006`: agrees; it misses the hepatitis C paragraph (p. 795).
- `sc_wood_2006b`: agrees. New: Figure 1's peak month, March, precedes the crackdown's start (7 April 2003).
- Opening date: Wood (2006) 22 September 2003; the site's overdose-deaths answer (Marshall 2011) 21 September.

## For the editor

- The needle answer's HIV part could become its own answer ("Do needle exchanges stop HIV?").
- Whether `general` stays on the naloxone answer.
