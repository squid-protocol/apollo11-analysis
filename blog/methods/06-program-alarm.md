---
title: "How we measured: Landing on the Moon during a Memory Flush"
subtitle: "Methods for post 6: the radar drain, the descent jobs, the restart, the Go calls and the landing replay"
---

> **Draft.** Methods for [Landing on the Moon during a Memory Flush](../04-program-alarm.md). Series-wide rules are on [How we measured](index.md). Code is Luminary 099.

## The drain

Each count from the rendezvous radar's angle counters took one memory cycle, 11.72 µs, and each of two angles could count up to 6,400 times a second (Mission Report §16.2.5, pp. 16-12 to 16-13). At the full rate:

2 × 6,400 × 11.72 µs = 0.150 s per second, or **15.0%**.

Grumman's later tests found the most it actually took was **13.36%**; Eyles's team had assumed 13% (Eyles, "Tales from the Lunar Module Guidance Computer", 2004, in the revised text on [doneyles.com](https://www.doneyles.com/LM/Tales.html); the original conference copy, AAS 04-064, gives only "approximately 15%" at the full rate and the assumed 13%). The post gives both and uses about 13%.

## The margins

Spare computer time, before the drain is taken off, as Eyles gives it:

| Phase | Spare time |
|---|---|
| Braking, before the landing radar locked on | over 15% |
| Landing radar data being used | "perhaps 13%" |
| With Verb 16 Noun 68 on the display | "10% or less" |
| P64 approach, no display | under 10% |

## The descent jobs

Priorities are octal, as in the code.

| Job | Priority | VAC area | Where |
|---|---|---|---|
| SERVICER (navigation and guidance) | 20 | yes, FINDVAC | SERVICER.agc:106-109 |
| 1/GYRO (gyro drift compensation) | 21 | no | IMU_COMPENSATION_PACKAGE.agc:111 |
| CHARIN (one per keystroke) | 30 (CHRPRIO = OCT 30000) | no | PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428 |
| MONDO (refreshes a Verb 16 display) | 30, every second (MONDEL = 144 centiseconds octal) | no, NOVAC | PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:2398-2399, 2409 |
| LRHJOB (landing radar altitude) | 32; waits "ABOUT 95MS" | no | [SERVICER.agc, line 1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1546); scheduled at line 690 |
| LRVJOB (landing radar velocity) | 32; waits "ABOUT 500 MS" | no | [SERVICER.agc, line 1493](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1493); scheduled at line 1400 |
| HIGATJOB (radar antenna at high gate) | 32 | yes, FINDVAC | SERVICER.agc:718-721 |
| MAKEPLAY (display job) | one above its caller; 33 after waking | only for a flashing display | DISPLAY_INTERFACE_ROUTINES.agc:749-755, 842-855 |

An earlier draft linked SERVICER's priority to SERVICER.agc:184, which has none, and gave MAKEPLAY as priority 20 with a VAC area. Both are corrected above.

## The restart

The alarm path goes to ENEMA, then STARTSB1 and STARTSB2, which free every core set and VAC area and switch off monitor displays: `TS MONSAVE # KILL MONITOR` ([FRESH_START_AND_RESTART.agc, line 559](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L559); the path runs from line 516). Every restart group with a recorded phase is then restarted. Eyles: the restart "terminated functions that had not been restart protected because they were not deemed critical — including the DELTAH monitor Verb 16 Noun 68."

## The Go calls

From the ALSJ transcript, as read for the expert review of 4 December 2026:

| Time | Capcom (Charlie Duke) |
|---|---|
| 102:38:53 | "We're Go on that alarm." |
| 102:39:17 | "Roger. Copy." and "We'll monitor your Delta-H" |
| 102:42:25 | "Roger. 1201 alarm. We're Go. Same type. We're Go." |
| 102:42:41 | "Roger. 1202. We copy it." |

<!-- EDITOR: the ALSJ page redirected when fetched; re-read 102:39:17 and 102:42:41 by hand. -->

Two of these are explicit Go calls. The post's myth box rests on this table.

## The landing replay

The replay ([emulator/landing.html](../../emulator/landing.html)) runs the scheduler model from the post 5 page through the last eight minutes of the descent. It is given the jobs, the crew's keystrokes and the radar drain on the mission clock. The alarms are left to the model.

**What was tuned.** The drain is 13.36%, Grumman's figure. SERVICER's work in each phase is set so the spare time with no drain matches Eyles:

| Phase | Replay's spare time | Eyles |
|---|---|---|
| Braking | 17.4% | over 15% |
| Landing radar data in | **14.7%** | "perhaps 13%" |
| With Noun 68 up | 10.6% | "10% or less" |
| P64 | about 8% | under 10% |
| P66 | 18% | (not given) |

The radar-data value sits above Eyles's figure because at 13.2% the model raises alarms with no display up, which the flight did not. So the alarms' timing follows from a value tuned to the flight, and the replay shows that the explanation hangs together. It does not predict the alarms.

**Assumed, not from the code:** interrupt costs (autopilot 2 ms, T4RUPT 1 ms, READACCS 3 ms), restart 8 ms, the gyro job's wait (80 ms), the Noun 68 refresh (30 ms a second), MAKEPLAY (20 ms) and keystrokes (4 ms each). The radar jobs' waits (95 ms and 500 ms) are from the code's comments. Keying times marked ~ are estimates from Eyles's account.

**Result.** All five alarms within about 12 seconds of the Mission Report times, none after P66. Four of the five codes are wrong: the replay gives 1201 (no VAC area) every time, where the flight had four 1202s (no core set) and one 1201.

<!-- EDITOR: the replay's script still has Aldrin keying Verb 5 Noun 9 at the first alarm, which the post dropped as unsourced; take it out of emulator/landing.html (tools/emulator_data.py template) or find the source. -->
