# Writer 965, batch w01: report (2026-12-06)

## Myth 1: cl_can_border_crime (new, 13 anchors)
Rests on Gavrilova, Kamada & Zoutman 2019, read in full. The PDF is the **accepted manuscript**, not the typeset version, so it is cited by PDF page. Paper disagrees with itself in these places:
- The introduction (PDF p. 4) puts the 12.5% fall on "counties close to the border". Table 3 (p. 26) estimates it for all counties in border states. The claim follows the table.
- The conclusion (p. 39) gives a range of 5.6 to 12.5% for border states. The 5.6% is the pooled all-state estimate in Table 3, column 1, which was not significant.
- Placebo runs: 10,000 in the text (p. 31), 12,000 in the note to Figure 7 (p. 32).
- Homicide fall: 10% on p. 34, about 11% on p. 35; the table gives −0.0957.
- The text says "16 states and DC" (p. 8), but Table 1 has 16 rows including DC.
- New Mexico dispensaries: 0.61 in the text, 0.62 in Table 1.

## Myth 2: no claim written
`hansen_2020_ecin_12751.pdf` is the wrong paper: it is Makin et al. 2018, Police Quarterly (DOI 10.1177/1098611118786255), about crime clearance rates. The copy under `/mnt/user-data/uploads/PDFs/` is the same file, byte for byte. The scratch text is the same wrong paper. The right paper is needed: Hansen, B., Miller, K., & Weber, C. (2020). Early evidence on recreational marijuana legalization and traffic fatalities. *Economic Inquiry*. https://doi.org/10.1111/ecin.12751 (volume and pages not checked here).

## Myth 3: cl_can_decrim_teens (new, 12 anchors)
Rests on Grucza et al. 2018. Decriminalising is a different question from recreational legalisation, so this is a new answer: `cl_can_legal_teens` is not patched, and the new answer points to it.

The task describes the paper as being about California 2010. In fact the paper covers five other states and leaves California out, because California has no state survey.

Paper disagrees with itself in these places:
- Sample size: 622,848 in the methods (p. 69) against 529,998 in Table 3 (p. 72).
- Share from the five states: 36% in the text (p. 71) against 40.8% in Table 3.
- Abstract lower limit −4.5%; Table 4 gives −0.046.
- Follow-up: one to six years (p. 68), one to seven years (p. 74).
- The discussion says the lag analysis was "protective", but it was not significant (p. 72). The significant fall was in the lead analysis.
- "Between 2009 and 2014" (p. 72), but Massachusetts changed its law in 2008.

No patch file written.
