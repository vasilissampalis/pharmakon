# Writer 918, batch s02: report (2026-12-06)

## Myth 1: the 'three-month rule'
Verheyden et al. (2003) says nothing about a waiting period: no question on it, no test of it. The only interval it mentions is a second-hand remark that ecstasy is usually taken a fortnight or more apart (Solowij et al., 1992; p. 515). So I wrote **no new `cl_mdma_three_month_rule`**. Instead I **patched `cl_mdma_tolerance_chronic`** (two anchors). The paper supports the review's dose rise (1.21 to 1.78 tablets) and shows use fell (2.79 to 1.85 days a month). It also says outright that it did not test any waiting period. The lines use the tolerance question, plus one card saying the survey did not test waiting. The editor decides whether the myth question gets shown at all.

## Myth 2: Suicide Tuesday and lasting depression
- **Patch to `cl_mdma_midweek_low`** (five anchors). Huxster et al. (2006): 20 people who took ecstasy against 18 who use it but skipped it, measured against a pre-use baseline. Negative mood was modestly higher (p = 0.028), and only marginally so once sleep and alcohol were allowed for (p = 0.042). The daily means are printed only as a graph. Verheyden: 83.0% said they had ever felt low between sessions.
- **New `cl_mdma_lasting_depression`** (section 9, seven anchors). The mid-week claim's scope (3 to 4 days after use) cannot carry it. It rests on Roiser & Sahakian (2004): Beck scores 7.9 for current use, 6.0 for other drugs, 3.8 for no drugs and 12.6 for people who had stopped; current use against other drugs P = 0.74. It also uses Verheyden: 37.4% of 398 picked 'I get depressed'.

## Disagreements and things for the editor
- **Roiser 2004 has no serotonin-transporter gene analysis.** The task expected one; it is probably in another Roiser paper, which was not read. No gene finding was written.
- Parrott (2005) gives "85-95% of 430" for declining effects. That figure is not on Verheyden's pages, which give 58.8% of 398, 36% and 18% of 259.
- Verheyden's abstract and conclusion say 466 people; the analyses use 430. The abstract's 59% is 58.8% of 398.
- `cl_mdma_tolerance_chronic` now has one primary survey behind it. The editor decides whether it can leave draft.

Every paper added something.

## Fix pass after checker 921 (2026-12-06)
Every correction is now carried through the statement, plain text, magnitude, lines and cards. Two changes:
- `cl_mdma_midweek_low`: the grade reasoning no longer says that only the Sussex study had a baseline and a comparison group of people who use ecstasy. Melbourne had both.
- `cl_mdma_lasting_depression`: "did not differ" now reads "did not differ significantly" (7.9 against 6.0, p=0.74), in the statement and in the plain text.

I disagree with none of the corrections.

### Restored
Each fact was cut only because the checker's packet ended early. Each is restored as a new anchor, `ai-located` and not yet checked:
- `cl_mdma_tolerance_chronic` [6], p. 510: tablets per unit time did not change significantly. The statement and a line of How rest on this.
- `cl_mdma_midweek_low` [10], p. 288: the authors' conclusion, "little evidence ... more than modest and relatively transient" effects.
- `cl_mdma_lasting_depression` [7], p. 416: only a longitudinal study can answer the question. The statement rests on this.

### New cards (not yet checked)
The checker removed two cards, so these replace them and each answer keeps two:
- Tolerance: the review's 85-95% figure appears in the survey's own pages (false).
- Lasting depression: people who had stopped for at least a year scored highest (true).

No card about waiting periods is left, so myth 1's own question has no card.
