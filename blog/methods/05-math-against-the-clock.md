---
title: "How we measured: How Apollo 11's Computer Budgeted Its Time"
subtitle: "Methods for post 5: timing arithmetic, the checkpoint count, and what the scheduler emulator assumes"
---

> **Draft.** Methods for [How Apollo 11's Computer Budgeted Its Time](../16-math-against-the-clock.md). Series-wide rules are on [How we measured](index.md). Code is Luminary 099 unless marked.

## Timing arithmetic

The code prices each conic routine in its own comments ([CONIC_SUBROUTINES.agc, lines 95-96 and 192-193](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L95-L96)). From those prices:

| Solve | Setup | Per try | Finish | Worst case |
|---|---|---|---|---|
| Kepler, 20 tries | .061 s | .083 s | .065 s | .061 + 20 × .083 + .065 = **1.786 s** |
| Lambert, 20 tries | .105 s | .205 s | .069 s | .105 + 20 × .205 + .069 = **4.274 s** |
| Lambert, 5 tries (navigation running) | .105 s | .205 s | .069 s | **1.199 s** |

These are computing time. With navigation and other jobs running, a solve takes longer on the clock.

## Who calls Lambert with five tries

SETITCTR is reached from INITVEL (P34-P35,_P74-P75.agc:1248). INITVEL is called by P31 (LAMBERT_AIMPOINT_GUIDANCE.agc:134), P34 and P35 (P34-P35,_P74-P75.agc:756), S40.1B (P40-P47.agc:782, before the navigation loop starts) and S40.9 through HAVEGUES (P40-P47.agc:1155-1169). S40.9 is scheduled as a priority-10 job with a VAC area (P40-P47.agc:524-528; header at 1124-1126) and runs with AVEGFLAG set, so it gets 5 tries. We did not check whether Apollo 11's own lunar module burns ran S40.9; the lunar module was the passive vehicle in that rendezvous.

SOLNSW is set by SUFFCHEK, with a `BPL SETGO` whose operands are INITV, SOLNSW and INITV ([CONIC_SUBROUTINES.agc, lines 1536-1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1536-L1546)), and is tested only inside CONIC_SUBROUTINES (lines 1374, 1549, 1679, 1684).

## Counting checkpoints

A checkpoint call is a `TC` call of PHASCHNG, 2PHSCHNG or PHSCHNGA, with comments excluded:

| | PHASCHNG | 2PHSCHNG | PHSCHNGA | Total | Files |
|---|---|---|---|---|---|
| Luminary 099 | 120 | 10 | 1 | **131** | 21 |
| Comanche 055 | 109 | 29 | 0 | 138 | |

Counting the 9 `TC FASTCHNG` calls in the landing guidance as well gives 140 for Luminary 099. Source: `blog/outlines/numbers-rerun-2026-12-03.md`, recounted on 4 December 2026. A strict pattern finds 119 PHASCHNG calls; the 120th is written `-2  TC PHASCHNG` (LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:857). An older draft gave 120 for Luminary 099 by counting PHASCHNG calls only.

## Other counts and readings

- **The stale comment.** [EXECUTIVE.agc, line 162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162) says "SEVEN SETS OF ELEVEN REGISTERS EACH". The constant it loads, [line 167](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L167), is `NO.CORES DEC 7`, which counts from zero: eight sets, each of 12 words ([line 323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323)). Comanche 055 and every Colossus, Comanche and Artemis build in Virtual AGC have `DEC 6` (seven sets), and so does Sundance306ish (Apollo 9's lunar module program, a reconstruction). `DEC 7` appears from Luminary 069 on. The comment is the older count, carried along.
- **NEWJOB checks in machine code** outside the Executive and the interpreter: 3 (R30.agc:281, P20-P25.agc:2720, and the self-check). R30's comment reads "WITHOLD V16 N44" [sic].
- **Interpreter yield.** DANZIG skips the NEWJOB test when an opcode is left over from the last pair (INTERPRETER.agc:88-93), so the interpreter checks once per instruction word, not once per instruction.
- **The conic rule.** The header (CONIC_SUBROUTINES.agc:63-65) reads "SINCE THE SUBROUTINES (EXCEPT KEPLER) USE COMMON SUBROUTINES ..."; Kepler has its own warning (lines 131-133). INTSTALL guards only the CSMCONIC and LEMCONIC entrances.
- **A typo.** Kepler's guess variable is called "XKFPNEW" [sic] in the comment at CONIC_SUBROUTINES.agc:96; the variable is XKEPNEW.
- **READACCS** nudges the T5 timer so an autopilot interrupt falls "APPROXIMATELY 70 MILLISECONDS" after it (SERVICER.agc:88-97).
- **The emulator's orbit job is a stand-in.** R30's V82GON1 (R30.agc:292-334) computes with the time-of-free-fall routines, not Kepler. The emulator runs Kepler there to show slicing.
- **Variable SERVICER never flew.** An earlier draft checked for `PGMIN` in Luminary 099, 116, 131, 178 and 210 and found none; we have not repeated that search.

## What the scheduler emulator assumes

The code gives the Kepler and Lambert timings, the priorities, the slot counts and the restart path. It does not give the cost of every other job, so those are round numbers:

| Item | Value | From |
|---|---|---|
| Autopilot interrupt | 2 ms every 100 ms | assumed |
| T4RUPT (display and hardware checks) | 1 ms every 120 ms | assumed |
| READACCS | 3 ms every 2 s | period from code, cost assumed |
| Display refresh (MONDO) | 50 ms every 1 s | period from code, cost assumed |
| Restart | 8 ms | assumed |
| Kepler | .061 s setup, .083 s per pass, .065 s finish | code |
| Priority checks | once per simulated millisecond, not per instruction | simplification |

In priority ties the emulator picks the lowest core set, as the Executive's scan (EJSCAN) does.

The orbit job is a stand-in. It runs a Kepler-style bracketed search to show the slicing. During the real descent no orbit job was running, and the lunar module's orbit display does not call Kepler at all. To see the cost of a bad first guess, switch the first guess to **Poor but valid** and count the extra passes.

## Three scheduler designs

The emulator's **Scheduler design** switch runs one load under three designs. Only the first flew. Boxcar and variable SERVICER are our sketches from Eyles's descriptions, and variable SERVICER follows [LUMINARY Memo 139](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf) (3 March 1970). Each run is 120 simulated seconds, 60 navigation beats.

| Load | As flown (priority, fixed 2 s beat, restarts) | Boxcar (fixed slices; late work cut off) | Variable SERVICER (beat stretches) |
|---|---|---|---|
| Powered descent, no drain | 60 of 60 guidance passes; 60 orbit solves | 60 of 60; 30 orbit solves | 60 of 60; 60 orbit solves |
| Apollo 11 drain (13% stolen, 10% spare before the drain) | 51 passes; 2 alarms (1201) and restarts | 0 passes | 57 passes; no alarms; period 2.13 s |
| Overload (25% stolen, 3 displays) | 26 passes; 9 alarms and restarts | 0 passes | 36 passes; no alarms; period 3.41 s |

How far to trust these runs:

- The boxcar is our sketch, not a design anyone proposed for this computer. It fails completely because of our rule that late work is cut off, and because we sized its slices with almost no slack (it fails from about 5% stolen). A timetable that let a late frame run on would fail more gently.
- Variable SERVICER looks free here, and it would not have been. The model counts finished passes, not how well the lander was steered, and a period of 2.1 to 3.4 seconds means slower steering.
- Each cell is one run of a deterministic model with estimated job costs. Small changes move the counts: read the ranking, not the numbers.
