# Writer 924, batch s03: report

**Myth 1.** Patch to `cl_opi_deaths_heroin_alone` with 6 anchors.
- Darke 1997: deaths against living people. Alcohol 51% against 1%; benzodiazepines 21% against 27%. Only a few drugs were tested, and there is no morphine-only share.
- Darke 1996: 72% reported another drug (self-report).

**Myth 2.** New `cl_fent_naloxone_works`, with 18 anchors and 3 slim cards.

**Pages.** darke_1996b has no cover, so I renamed its texts. Moe and Mahonski: issue pages cited.

**Disagreements within the papers**
- Mahonski, abstract against text: EMS reversal 94.2% against 92.4%; fentanyl 36 of 55 against 75.0% of 20; refused transport 15.9% against 11.7%. I used the text.
- Payne: 248 of 253 is printed as 99.2%.
- Darke 1996: Table 3 is headed n = 329, but the text gives shares of those who overdosed. OR 3.03 does not fit 67% against 59%.

**For the editor:** section 11; status mixed; no naloxone amounts in the plain answer, lines or cards.

## Fix pass after checker 930
- `cl_fent_naloxone_works` 0.2.1, edited in place. `patch_v65_w924_fix.json` brings `cl_opi_deaths_heroin_alone` to 0.8.2: benzodiazepines are no longer "about as often", and the survey wording is "most often alcohol".
- **Restored** (unchecked; the whole page carries each):
  - Payne p. 111, Table "Survived": CI 0.07–8.99, survivors 100 and 248.
  - Payne p. 112, Discussion: synthetic opioids including fentanyl in the supply.
  - Moe p. 184: "not answered whether higher naloxone doses are effective and safe". The quote moved here from anchor 17.
- No replacement cards were needed. One fentanyl card is reworded, from "woke" to "lived without needing more naloxone".
