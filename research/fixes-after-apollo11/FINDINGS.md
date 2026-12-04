# What changed after Apollo 11: findings so far (2026-12-04)

Question: which faults in the lunar module program that flew Apollo 11 (Luminary 099 rev. 1) did MIT know about or fix afterwards, and can each be shown in the flown code?

## Method

1. `tools/change_mine.py` diffs the code (comments ignored) between revisions: `changes-<old>-<new>.md` here. Luminary 099 -> 116: 404 changed hunks in 53 files; 116 -> 131: 99. Comanche 055 -> 067: 187; 067 -> 072: 48.
2. Each change is tied to MIT's own record: the LUMINARY memos that list every revision's PCRs (NASA-approved change requests), ACB requests and anomaly repairs. Text copies in `memos/` (from ibiblio.org/apollo/Documents/LUMnn_text.pdf).
3. A change counts as a fault in Apollo 11's program only when a 1969-70 document calls it an anomaly or error, and the faulty code is in Luminary 099. Features (new PCRs) are listed separately.

## Sources and their limits

- Luminary 099 here is "REVISION 001 OF AGC PROGRAM LMY99 BY NASA 2021112-061" (MAIN.agc), the revision R-700 lists for Apollo 11 (`R700-3-Table4-11.jpg`). Luminary 116 and 131 are original listings, comments included.
- Luminary 131 here is the December 1969 release; Apollo 13 flew Luminary 131 rev. 1 (February 1970). Say "released for Apollo 13", not "flew".
- Comanche 067 and 072 are reconstructions: code matches what flew, comments were copied from Comanche 055. Command module changes need a document for their reason. Comanche 067 was released in July 1969, before Apollo 11 flew, so none of its changes can respond to the flight.
- Revisions 100-105 were finished by 7 July 1969 (Memo #91), before the flight. Their anomaly repairs fix problems reported against Luminary 1A while Apollo 11 was being readied; each must still be checked against the 099 code.

## Confirmed: the throttle-up restart hole (anomaly LNY-64)

- **Document:** LUMINARY Memo #88, D. Eyles, 11 June 1969: "Due to some stupid coding in the 'master ignition routine' if a hardware or software restart occurs between P63 commanded ignition and throttle-up (26 seconds, or ZOOMTIME, later) the LGC will fail to take two important actions: 1) Throttle up 2) The placing of the 2CADR of LUNLAND into AVGEXIT". Crew workaround: manual throttle-up on time, then 16 keystrokes (V21 N 1 E 1252 E 2462 E), then throttle back to minimum, or "about 40 seconds later the guidance equations will command the LM to thrust downwards." Repaired in revision 100 (Memo #91: "Anomalies LNY-63 and LNY-64 were repaired").
- **In the flown code (Luminary 099, BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc):** ignition schedules P63ZOOM at ZOOMTIME and sets restart phase 3.3 (lines 403-412; line 491 "3.3SPOT FOR ZOOM RESTART"). RESTART_TABLES.agc 3.3SPOT restarts `ZOOM` (lines 170-172). Line 596: `ZOOM = P40ZOOMA`. P40ZOOMA (588-590) only sets the phase and ends the task, skipping P63ZOOM's `DCA LUNLANAD / DXCH AVEGEXIT` (573-575) and the throttle-up (`FLATOUT`, 577-578).
- **Fixed in Luminary 116 (lines 548-557):** `ZOOM TC CHECKMM # P40 OR P63?` then P63ZOOM sets ZOOMFLAG ("INDICATE THAT THROTTLE-UP HAS COME") and throttles up; guidance is gated by ZOOMFLAG (LNY-90 fix, Memo #103).
- **On the day:** ignition 102:33:05, first alarm 102:38:22, outside the 26-second window.
- Evidence level: document + flown code + fixed code. Not new knowledge (Eyles's memo is public); new is pinning it to the flown lines.

## Documented, still to check against the code

- **DAP state-estimator overflow in ascent** (Memo #108, 22 Aug 1969): "It also existed in Luminary 1A ... during one two-second interval during Ascent ... an overflow in the DAP state estimator will occur which will cause indeterminate control". "Highly improbable"; anomaly report "forthcoming".
- **LNY-79, roll oscillation late in P64** (Memo #97, Eyles, 16 July 1969): TRW found that a 6° redesignation or a 7.5 ft/s radar noise spike in the last minute of P64 could cause roll oscillations; "no change ... was recommended for the program that would fly Apollo 11"; deadband 0.3° in P64 for Luminary 1B (Memo #94 item 8).
- **LNY-89** (Rev 109): "State vectors may be integrated backwards by P00 integration while LGC is in P27".
- **LNY-90** (Rev 109): "Display conflict between P63 and V97 between TIG and TIG +26".
- **LNY-66, LNY-74** (Rev 100): R02/R77 and VEC1/VEC2 erasables moved, i.e. memory-sharing clashes (compare post 3).
- **LNY-91** (Rev 112): false CDU Fail alarm in P20 during an RR CDU zero.
- Anomalies LNY-58, 61-65, 67, 69, 71-73, 76, 77, 81, 87: repaired in revisions 100-112; descriptions not in these memos. Find the anomaly reports.
- **Hardware-safety changes:** C13STALL software fix for the "radar interface problem" (Rev 101; Memo #87, 28 May 1969: Low and Kraft wanted the software fix as "the permanent solution for Apollo 12 and subsequent"); TCF added to the stall loop "to prevent any chance of a TC TRAP" (Rev 114, Memo #107); PCR 848 (Rev 109).
- **Apollo 11 lessons in 1B:** RCS jets kept from firing on the surface (Memo #94 item 7); PCR 848.

## Next

1. Catalogue every Memo #91-#108 item: fix or feature, code location in 116, faulty code present in 099 or not.
2. Find the LNY anomaly reports (Virtual AGC documents) for the undescribed numbers.
3. Same for 116 -> 131 (Memos #114, #118, #121, #122, #124, #129, #130).
