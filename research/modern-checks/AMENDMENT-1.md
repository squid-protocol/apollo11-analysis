# Amendment 1 (2026-12-04, after the run): a reading of the registered scores

The registered numbers in RESULTS.md stand unchanged. This amendment adds what reading each "caught" flag showed,
because the registered line rule (+-2 lines, or a name written in the range) credits flags that only sit near a
fault. Nothing here changes a rule; it labels results.

## Held-out catches, read one by one

- C1 row 11 (LNY-67): `IMUFIN20 / IMUFINE`, an unrelated alias one line from the range; it stays in 116. Coincidence.
- C1 row 24 (PCR 848): `NORRGMON EQUALS DAPT4S` and `ENDDAPT4 EQUALS RESUME` (T4RUPT 1363-1364), harmless aliases next
  to the faulty spot. The fault is a missing action, which no alias check can see. Coincidence.
- C3, 7 held-out rows: all credited by the write-in-range rule; none of those faults is a memory overlap, and the
  flags stay in 116. Coincidence.

So, read: **0 of 21 held-out faults were detected** by any check.

## Designed-for faults

- LNY-63: caught by C1 (line 596) and C2a (KILLTASK, line 639); both flags gone in 116.
- LNY-64: caught by C1 (line 596). C2b also flags its exact mechanism, `-2CADR ZOOM` (RESTART_TABLES 174, resolves to
  P40ZOOMA, which nothing schedules), but the key gives no RESTART_TABLES lines, so the registered score does not
  count it. Read, it is a true detection; it is also the only "real hazard" in the 20-flag C2b sample.
- LNY-66 and LNY-74: caught by C3; the defining pairs (LMPOS/RTST*, VEC1/VMOON) are gone in 116.

## Cost

1,416 flags in the flown program (C1 57, C2a 6, C2b 21, C3 1,332). Of 65 sampled unconfirmed flags, 1 was a real
hazard (`-2CADR ZOOM`, a known fault), 58 harmless by design, 6 undecided (C3 overlays whose safety depends on which
programs can run together, the knowledge MIT kept in people and plans rather than in the code).
