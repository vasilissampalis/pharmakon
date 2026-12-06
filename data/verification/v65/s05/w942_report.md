# Writer 942, batch s05 (2026-12-06)

## Answers
- **cl_opi_who_uses_heroin** (13 anchors), from Martins 2017. Every figure is a share of a group; the paper never says what share of the people who used heroin were poor or lived in cities.
- **cl_gen_compulsory_treatment** (13 anchors), from Werb 2016. The figures are second-hand.
- **cl_gen_release_deaths** (patch), from Merrall 2010. It counts deaths only.

## Where the papers disagree with themselves
- **Martins:** the response rates are swapped between Methods and Limitations (PDF pp. 2, 9).
- **Werb:** the tally names Strauss and Falkin twice and leaves out Rengifo and Stemen (pp. 1, 3). Kelly's numbers in the text and the table differ (pp. 4, 6). The sample sizes add up to 10,665, not the 10,699 stated.
- **Merrall:** some reference numbers in the text do not match Table 1.

## Fix pass (checker 949)
- **Release deaths** (`patch_v65_w942_fix.json`):
  - The Scottish study counted July to December only.
  - Rates are now worded as rates.
  - The short line now says the studies measured deaths, not drug use.
  - I replaced the removed card.
  - Status is back to single study, because the cohorts are shared.
- **Heroin:** the authors' explanations are now called suggestions.
- **Compulsory treatment:** "no comparison group" now says what the review reports.
- **Martins:** I used no Table 5 or other-drug cells; the paper has Tables 1–3.

## Restored or new anchors (unchecked)
- Werb p. 3: no meta-analysis was done.
- Merrall p. 1546: which studies stopped counting time at re-incarceration.
- Merrall p. 1546 (new): the release records held no drug-use data.
