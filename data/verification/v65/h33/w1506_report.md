# Writer 1506, batch h33: report

Three new answers (`data/claims/_incoming/v65_w1506.json`), all `nicotine`, myth section `m-policy`, page `nicotine`. None existed
before (searched `data/claims/*.json` for menthol, plain packs, illicit tobacco, reduced nicotine). Four slim cards in
`data/study-cards/_incoming/nicotine/`. Anchor check: 37 anchors, 0 to fix; schema valid; cards pass `check_card.py`.

1. `cl_nic_menthol_ban_black_market` (section 14, low, single study): chunghall_2022 (10 anchors) and chunghall_2024 (4 anchors),
   both from the same ITC Canada survey, so the status is single study. Leads with no rise in buying on reserves and 21.5% quitting.
   It also says plainly that most kept smoking (59.1% switched), and that overall quitting was not significantly different (aOR 1.72, 0.98 to 3.01).
2. `cl_nic_plain_packs_illicit` (section 14, low, single study): scollo_2015 (11 anchors). Funded by the Australian health
   department that brought in plain packs; one author advised it (stated).
3. `cl_nic_very_low_nicotine_cigarettes` (section 8, moderate, single study, `reduces`): donny_2015 (13 anchors), RCT rated down
   one level for indirectness. Nicotine contents appear only in the statement, as study conditions; none in lines or cards.

Where the notes or abstracts differ from the papers:
- notes.md says scollo found "NO increase in buying from informal sellers". The paper says that share rose over the months after the
  change (linear OR 1.63) but stayed negligible, and that illicit tobacco may have risen slightly after the December 2013 tax rise. Both stated.
- The international-brand category went from <0.1% to 0.2% (OR 3.49, not significant). It is worded as "no significant rise", not "no change".
- chunghall_2024 says 36 (19.5%) pre-ban menthol smokers still said menthol; chunghall_2022 and chunghall_2024's own Introduction say
  38 for the same 19.5%. The answer uses percentages only.
- donny_2015: total NNAL at the lowest level was P=0.02 against the trial's bar of 0.0125, but P=0.009 in the adjusted model. Both
  given. The PMC text is the author manuscript, and its abstract numbers match its own Results.

No paper added nothing. No quotation was used.
