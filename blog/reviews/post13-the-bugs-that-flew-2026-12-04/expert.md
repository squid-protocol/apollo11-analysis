# Expert review: "The Bugs That Flew to the Moon" (commit 26d78e0)

Persona: AGC/Luminary historian. Ranked by severity.

## High

**1. "None of these bugs touched the landing" / "the only bug on our list that ... happened during the flight."**
The flown-fault rows include PCR 848, "Prevent RR ECDUs from Stealing LGC Memory Cycles" (catalogue item 24; T4RUPT_PROGRAM 1290, 1363). RR-CDU cycle-stealing is the mechanism behind Apollo 11's 1201/1202 alarms, which happened during the landing. *Fix:* name PCR 848 as Luminary 1B's software guard against the cause of the landing alarms (point to Program Alarm). Reword to "the only anomaly report filed on a flight occurrence".

**2. The "too late for Apollo 11" framing.** "Apollo 11 launched nine days later with revision 99" reads as a near miss. It was not one.
- LNY-63's disposition (28 Apr, signed 1 May) is "Use avoidance procedure. Fix on subsequent releases" (LNY-63.pdf, 2.7). Leaving it in was a decision.
- Ropes took months: rev 116 went to Raytheon on 12 Aug 1969 for a November flight (Memo #107).
- Apollo 11 flew LMY99 **Rev 1** (MAIN.agc; the LNY-89 form says "LNY 99 Rev 1"). That was a one-module remanufacture that did take late fixes (LNY-65, LNY-77; catalogue "Corrections").

*Fix:* say "Luminary 99, revision 1", add rope lead time and the remanufacture route, and quote the LNY-63 disposition.

**3. The Apollo 12 code quoted as the LNY-64 fix mixes two fixes.** ZOOMFLAG was "created Rev. 109, LNY-90" (Memo #100), the V97 display-conflict fix. *Fix:* "after revisions 100 and 109", or quote only the `CHECKMM` dispatch.

## Medium

**4. Restarts.** "It dropped what it was doing and resumed each job from its last recorded phase" is too broad. Only work registered in a restart group survives. 3.3SPOT (RESTART_TABLES 172-174) is a timed WAITLIST restart: `-GENADR ZOOMTIME` reschedules `ZOOM` from the phase-change time. At TIG+26 it fires P40ZOOMA, and `PHASCHNG OCT 3` then deactivates group 3, so "note that the step is done" is loose. *Fix:* "protected jobs and tasks resumed from their restart group's phase; at the 26-second mark the rescheduled task skipped both actions."

**5. LNY-64 is broader than P63.** P40IGN falls into the same `2PHSCHNG OCT 40033` (BURN_BABY 481-492), so a restart before throttle-up in any DPS P40 burn also skips P40ZOOM. LNY-63 is a P40 fault too. On Apollo 11 that P40 DPS burn was DOI. *Fix:* one sentence on DOI. Memo #88 discusses only P63, so phrase it as a code reading.

**6. The "today's tools" verdict generalises from three grep-level rules.** "A pattern in the text cannot show them" and "would not have made the job smaller" judge *these lints*, not modern static analysis. Data-flow analysis, restart-idempotence checks and model checking of the Executive/Waitlist target exactly these faults:
- restart re-entry losing an index register (LNY-61)
- a wrong-way branch (LNY-58)
- one cell written by two routines (LNY-81, TANG)

LNY-81 is also a memory-sharing clash, so "two of the flown faults were clashes like this" undercounts. It is a same-name clash, which C3 is not built to see. *Fix:* frame it as "three simple checks", mention LNY-81, and say deeper analyses were not tried.

**7. The table shows the amended reading, not the registered score.** Registered: C1 4/25, C3 9/25, C2a 1, C2b 0 (RESULTS.md). The 2/2 figures and "the same 2" come from Amendment 1. *Fix:* add a footnote "as read; the registered line rule credited more, all coincidental".

**8. 23 vs 25.** "23 of them", "about two dozen" and "4 of 25" are never reconciled. The catalogue explains it: 23 items = 25 rows, because two memo items repair two anomalies each. *Fix:* add one clause.

## Low

**9. "Hundreds of times" holds.** memory/summary.json (Luminary099) has 191 disjoint overlays and 623 multi-tenant cells out of 1,951 named. Cite the numbers.

**10. P66.** "Flew the last part by hand" is loose. P66 still auto-throttled to the commanded descent rate; Armstrong flew attitude and the ROD switch. LNY-79's crew option was "select P66 at 500 ft", so tie the two together. Credit George Cherry, who delivered MIT's answer at the FSRR (Memo #97 l.23-24).

**11. LNY-89.** "It cost some minutes and an extra uplink" turns the form's *mission effect* into a flight event. Cite the transcript, or say "the report's remedy". The routing slip (PDF p.1) shows Margaret Hamilton signing as Program Supervisor with "Begin coding immediately" (8/5/69). That is an accurate, vivid detail.

**12. "Crews in NASA and Grumman simulators."** ACB L2 says "observed on NASA and Grumman simulators" and names no crews.

## Missing

- **The GSOP** as the specification anomalies were judged against (LNY-67, LNY-87). Also the change chain: anomaly report, PCR/PCN, Software Control Board, per-flight Program Notes. The LNY-89 slip cites the MDRB and GSOP approval.
- **Erasable patches.** Ropes were fixed, but erasable was not. LNY-64's workaround *is* a crew-keyed erasable patch (V21N01 into AVGEXIT). Its lineage runs to Apollo 14's abort-bit workaround and to erasable-memory programs.
- **IV&V history.** TRW was MSC's independent verification contractor. Its memo A-201 (4/23/69) explains why outsiders read listings line by line.
- **MIT's test tiers.** LNY-61 was found in a level-6 test, and LNY-89 asks for a "special hybrid test". These name how MIT actually verified.
