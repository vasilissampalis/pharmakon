# Writer 924, batch s03: report

**Myth 1, overdoses and one drug.** Patch to `cl_opi_deaths_heroin_alone` (0.7.2 to 0.8.0), with 6 new anchors.
- Darke et al. 1997 (4 anchors), deaths in Sydney in 1995 against 100 living people. Alcohol: 51% against 1%. Benzodiazepines: 21% against 27%. Both together: 10% against 1%. Tests covered only a few drugs, and the paper gives no morphine-only share.
- Darke et al. 1996 (2 anchors): 72% said they took another drug at their last overdose (self-report).
- No new answer: the patch carries the question.

**Myth 2, fentanyl and naloxone.** New answer `cl_fent_naloxone_works`, with 18 anchors (Payne 4, Mahonski 6, Moe 8) and one quote. Slim cards for all three.

**Pages**
- darke_1996b: PDF page 1 is printed p. 405, with no cover. I renamed the scratch texts.
- moe and mahonski: online-first PDFs. I cite issue pages, and `source_read` explains.

**Where the paper disagrees with itself**
- Mahonski, abstract against text and table. EMS reversal: 94.2% against 92.4%. Fentanyl: 36 of 55 (65.5%) against 75.0% of 20. Refused transport: 15.9% against 11.7%. I used the text and table.
- Payne: 248 of 253 survivors is printed as 99.2%, so some outcomes are missing.
- Darke 1996: Table 3 is headed n = 329, but the text gives shares of those who overdosed. The odds ratio 3.03 does not fit 67% against 59%.
- Darke 1997: the "43% heavy drinkers" group is unclear, so I did not use it.

**Nothing added:** none.

**For the editor**
- Section 11.
- Status "mixed", because the dose findings conflict.
- No naloxone amounts in the plain answer, lines or cards.

## Fix pass after checker 930
- Applied: `cl_fent_naloxone_works` 0.2.1, edited in place. Patch `patch_v65_w924_fix.json` brings `cl_opi_deaths_heroin_alone` to 0.8.2 (benzodiazepines are no longer "about as often"; the survey wording is now "most often alcohol"). I also updated the lines and cards and sc_mahonski_2020.
- **Restored** (unchecked; the whole page carries each):
  - Payne p. 111, Table row "Survived": RR 95% CI 0.07–8.99, survivors 100 and 248.
  - Payne p. 112, Discussion: synthetic opioids including fentanyl in the supply.
  - Moe p. 184, implications: "not answered whether higher naloxone doses are effective and safe". The shown quote moved here from anchor 17.
- No replacement cards were needed: each answer keeps two cards per page. One fentanyl card is reworded, from "woke" to "lived without needing more naloxone".
