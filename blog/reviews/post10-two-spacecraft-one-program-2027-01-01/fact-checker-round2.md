# Fact-check, round 2: changed lines only

Post: `blog/11-two-spacecraft-one-program.md`. Source: Virtual AGC b2608ca, scans in `sym-vagc` and `rescan-fbe02c`. Every number was recomputed.

## Must change

| Line | Claim | Source | Verdict | Fix |
|---|---|---|---|---|
| 232 | "from its sextant and burn code (Comanche055 P20-P25.agc, line 1642)" | Line 1642 is in CRS61.2, the preferred tracking attitude routine; it converts an angular rate for the autopilot. The sextant use is `CALCSXA`, CSM_GEOMETRY.agc:103. Burn uses: P40-P47.agc:1613, 1742 | Wrong link for "sextant" | Link CSM_GEOMETRY.agc line 103, or write "from its tracking, sextant and burn code" and keep the link |
| 253 | "`TRG*SMNB` uses angles saved earlier, such as at a star mark" | Only two uses: P20-P25.agc:3426 (angles saved at a rendezvous radar mark) and SERVICER.agc:1709 (landing radar antenna). Star marks go through the opposite door, `TRG*NBSM` (AOTMARK.agc:384, 390) | Wrong example | "such as at a radar mark" |
| 290, 380 | "counts a label as a routine when something calls it"; "A label nothing calls is not counted" | Scan links by callee: 131 Comanche and 159 Luminary routines have only jumps in, no call (`PRERRORS`, `FINDVAC2`, by TCF); 208 and 164 have neither, many started by address (`CM/POSE`, `ATMAG`, by 2CADR) | Too narrow as a rule; the six-label example itself is right | 290: "A call is enough to make our scanner count a label as a routine; the interpreter's `GOTO` is not." 380: "A label the scan does not count as a routine is left out, so up to 63..." |

## Housekeeping (not reader-facing prose)

| Line | Issue | Fix |
|---|---|---|
| 448 | "Baseline for the 81%" is still unticked, but line 59 now gives it | Tick it |

## Checked and right

| Line | Claim | Result |
|---|---|---|
| 59 | 97%, 99% | 3,785/3,918 = 96.6%; 2,020/2,040 = 99.0% (950 names) |
| 75 | 85% | 85.5% |
| 85 | Rule 15-5 quotes; rescue times | Page 15-2 read as an image: both quotes exact, "deleted or terminated". Read up 100:49:29-100:50:14, about 1 h 56 min before landing |
| 91 | 90/10%, 89/11%, two-thirds of green inside | 1,861/209/227; 1,194 of 1,861 = 64% |
| 95 | two-thirds of red between parts; 71% and 91% | 286 of 436 = 66%; 840/1,178 and 1,021/1,119 |
| 105 | 48 files, 19 at 90%+, about half operating system | 48, 19, 9 of 19 |
| 120, 150, 154 | 87-91%; about a quarter; 0-24% | 87.0 and 91.1; 0 to 23.7 |
| 126, 139 | About half shared, Apollo 9-13; P32-P33 in the lunar module first | Agrees with post 07 (51-54%) |
| 145 | 85, 146, 2% | Right |
| 164, 170 | Nine pairs, four rewritten; 41; five of six layers | Right |
| 178 | Rate menus and line links | Right |
| 225, 230 | Three extra doors, ten places; command module never uses them | 3 + 2 + 5 = 10; command module 0 |
| 234 | Six entries, two to three instructions | Right |
| 281, 286 | STCALL wording change; line links; Comanche 044 and 045 reconstructed from Comanche 055 | Right |
| 288 | 207, 245, 246, 200; 26 of 38; 11 | Right |
| 290 | Six labels; 19 and 13 | Right |
| 333, 341 | 566/1,533, 493/1,460; 1,110/1,799, 1,115/1,872 | Right |
| 352 | 470, 382 | Right |
| 380 | 63 and 30 | Right |
| 394, 396 | 96.5, 98, 99.6, 99% | Right |
| 398 | About a third in unpaired files; 21 and 26 | 197/566 = 35%, 180/493 = 37% |
| 400, 407, 409 | Comment wrong in both, twice in the lunar module; already in Retread 44 | COREINC is 12 in all three, so it was already wrong in Retread; sets 7/8/7 |
| 426 | 24% of random groupings | 23.5% on a fresh 1,000 (chance variation) |
| 458 | April 16, 1969; p. 15-2 | Right (preface) |
