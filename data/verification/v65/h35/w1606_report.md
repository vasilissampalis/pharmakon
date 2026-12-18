# Writer 1606, batch h35 (2026-12-18)

All three papers read in full from their PMC text (`/home/claude/v65-scratch/h35/text/<ref>/pmc.txt`); every anchor cites "PMC HTML" with a section-and-paragraph or table locator. Builder: `w1606_make.py` (this folder).

## Answers
- **cl_opi_pharmacy_chain_dispensing** (new; prescription-opioids, section 10, describes; very low; single study; m-opioids; pages prescription-opioids, general). chiu_2023, 15 anchors: methods, DEA orders against six Florida stores (Table 1), San Francisco prescriptions without DEA numbers, 1997 stocking emails, hotline reports, the 2010 email (the one quote), bonuses and the 2013 DEA agreement, the Jupiter warehouse (3 to 44 of the top 100 buyers; 1.19 to 2.21 million against about 73,000 dosage units in 2011), the unenforced order cap, Purdue sponsorship, authors' limits ("not singlehandedly") and hedged conclusion ("may have contributed"). "16 to 30 times" is an editors' calculation that reads the paper's range as per pharmacy (one store alone got 1,406,000, which supports that reading).
- **cl_gen_full_moon_overdose** (new; general, section 10, does-not-detectably-change; low; single study; m-stories; page general). subramaniam_2025, 12 anchors.
- **cl_can_fentanyl_laced** (patch, `patch_v65_w1606.json`, minor bump, dry-run clean; m-cannabis; pages cannabis, fentanyl-and-analogues, cocaine added). andersano_2026, 10 anchors: no fentanyl in 118 seized samples; cocaine 20.3%, methamphetamine 3.4%, MDMA 0.9%; one sample possibly spiked; authors' limits. Certainty (very low), relation and status unchanged. The lines replace the published ones in full; the old true card about the Baltimore man is kept.

## Where the paper disagrees with itself
- subramaniam_2025: the text gives women's adjusted OR 1.12 (0.66 to 1.90, P = 0.68); Table 3 gives 1.13 (0.67 to 1.91, P = 0.65). The table is used. The expected 17.9% is printed as "three of 28"; it is five of 28.
- chiu_2023: one store's 2011 total is printed "1406,000".
- andersano_2026: its spike-recovery check covered cocaine, MDMA and amphetamine only, not fentanyl, and gives no detection limit for fentanyl. The answer states this as a limit.

## Left out
- The doses in andersano_2026 (mg, mg/kg) are not used anywhere. The comparison with an effect level is given without amounts, as the authors' calculation.
- Figures (Fig. 1 in chiu_2023, Figs. 1 and 2 in subramaniam_2025) are not in the text and are not used.

Checks: anchor check 37 of 37 OK; both claims and the patched claim valid against the schema; three slim cards pass check_card.py.

## Fix pass after checker 1616 (2026-12-18, `w1606_fix.py`)
- Pharmacy chain (0.3.0):
  - The supervisor's reply is no longer given as pressure.
  - The line about pharmacies under other ownership is removed.
  - The 2013 DEA agreement is said to cover controlled-substance prescriptions only.
  - 1406,000 is given as printed, for the Port Richey store, not as one of the six.
  - "16 to 30 times" is marked as our calculation in the plain paragraph.
  - "May have contributed" is kept.
  - New anchors (1-based numbering): 16, competing interests (Declaration of Competing Interest); 17, the 2012 suspension (Discussion, 2nd paragraph).
  - The card the checker removed is replaced with the 1997 stocking emails (anchor 5; their reason is now in the statement).
  - One disagreement, for the record: the Conclusions paragraph does say that other-owner pharmacies "may also have engaged in similar practices". The line was dropped anyway, as it is not needed.
- Full moon (0.2.0): new anchor 13 for the drug classes (Methods > Definitions).
- Cannabis (0.6.0, in data/claims/cannabis.json):
  - "Mostly at low levels" replaces "tiny amounts" in the plain paragraph and the cocaine card.
  - No conflicts: new anchor 22 (CONFLICT OF INTEREST STATEMENT).
  - The calibration standards are not cited in the claim.
- Checks:
  - Anchor check: the 4 new anchors are OK.
  - Schema: valid.
  - validate.py: its hard failures are the three h35 patch cards (sc_andersano_2026, sc_dawudi_2024, sc_johnson_2026), which are still in _incoming and not yet merged.
