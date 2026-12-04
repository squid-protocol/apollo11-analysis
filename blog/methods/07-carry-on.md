---
title: "How we measured: Carry On"
subtitle: "Methods for post 7: counting the alarm calls, sorting them by what happens next, and how much of the program is for failure"
---

> **Draft.** Methods for [Carry On](../12-carry-on.md). Series-wide rules are on [How we measured](index.md). Code is Luminary 099.

## Counting alarm calls

`tools/alarm_ladder.py` finds every call of an alarm routine in Luminary 099. There are **116 calls from outside ALARM_AND_ABORT.agc** (119 counting the 3 inside it). By the routine called, they split 68 / 7 / 8 / 10 / 22 / 1.

## Sorting them by what happens next

We then read each call by hand and sorted it by what the program does after it:

| What happens next | Calls |
|---|---|
| Carry on | 58 |
| Ask the crew | 14 |
| Restart | 8 |
| Give up | 34 (10 POODOO, 22 CCSHOLE, 2 that light the lamp and then go to POOH) |
| Fresh start | 1 (alarm 1107) |
| Not a separate failure | 1 (a WHIMPER call that is the tail of POODOO's own SERVICER path) |

This is a hand reading. A second reader has not checked it.

## The ten places that give up

Places where the program abandons the current program (POODOO), with the alarm code:

| Alarm | Where | Note |
|---|---|---|
| 1406 | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 1422](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422) | only in the ignition algorithm |
| 607 | [CONIC_SUBROUTINES.agc, line 1738](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1738) |  |
| 430 | [ORBITAL_INTEGRATION.agc, line 331](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L331) |  |
| 1302 | [INTERPRETER.agc, line 2545](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2545) |  |
| 105 | [AOTMARK.agc, line 50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOTMARK.agc#L50) |  |
| 1204 | [WAITLIST.agc, line 575](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L575) |  |
| 1206 | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, line 3181](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3181) |  |
| 1501 | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, line 2760](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L2760) |  |
| 1502 | [DISPLAY_INTERFACE_ROUTINES.agc, line 780](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/DISPLAY_INTERFACE_ROUTINES.agc#L780) |  |
| 1210 | [IMU_MODE_SWITCHING_ROUTINES.agc, line 859](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L859) | the alarm table gives 1210 one star; its other place, lines 840-842 (MODABORT), restarts |

The 22 CCSHOLE traps sit in the Executive (10), the display program (5), the interpreter (3), the jet logic (2), the timer interrupt (1) and the IMU test (1).

Each link was checked by hand on 4 December 2026: the line is a `TC POODOO` (or `TC POODOO1`), and the word after it holds the alarm code.

## How much of the program is for failure

Code lines are definition A (40,039 in Luminary 099).

- Files that exist for failure (alarms, restarts, the restart tables, the abort programs and the like): 2,130 lines, **5.3%**; with the self-test, 2,485 lines, 6.2%.
- Calls scattered through the other files: 131 checkpoint calls (counted on the [post 5 page](05-math-against-the-clock.md)) and 116 alarm calls, about two lines each, about 494 lines.
- Total: **6.6% without the self-test, 7.4% with it.** The 494 is an estimate, and a few of those calls sit inside the files already counted.

## The "your team's time" exercise

An older draft asked readers to divide 100 points of a team's time and compare with the flown program:

| Work | Share of the flown program |
|---|---|
| Guidance, navigation, steering, displays | about 93% |
| Restart machinery and checkpoint tables | about 3.6% |
| Checkpoint calls written into the programs | about 0.7% |
| Alarm routines and the scattered alarm checks | about 1.0% |
| Failure monitors (the RCS jet monitor) | about 0.2% |
| Abort programs (P70, P71) | about 0.8% |
| Feeding the backup computer | about 0.3% |
| Self-test | about 0.9% |
| Testing all of it in simulation, failures injected on purpose | not in the code at all |

<!-- EDITOR: shares from the post's 2026-12-04 notes; the older draft (05-when-to-give-up.md) had 3.4% and 0.9% for rows 2 and 4. Recompute with tools/alarm_ladder.py before printing either. -->
