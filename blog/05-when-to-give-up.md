---
title: "When to Give Up"
subtitle: "What Apollo 11's lunar module computer was built to do when things went wrong, which failures made it quit, and how you would have spent your team's time on the unhappy path"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 05). Planning copy, kept in the repo.
Companions: 03-math-in-slices.md (the scheduler and the restart), 04-program-alarm.md (the landing alarms),
and "Leaving the Moon" in ../article.md (the ascent-engine failure routine, COMFAIL). Link to them; don't repeat them.
Conventions: every AGC quote is copied exactly from the Virtual AGC transcription (typos kept, marked [sic]);
anything not from the code says where it came from; "EDITOR" notes are for us and come out before publishing.
Counts on this page come from a plain scan of Luminary099 (comments excluded); the method is under "How much of the program is the unhappy path?".
-->

> **Draft.** Facts with a code link were checked against the 1969 source (Luminary 1A, build 099, the program flown in Apollo 11's lunar module). Stories from people who were there name their source and are listed under "Before publishing" until a second source is checked.

## The short version

Every program has a happy path, the one where everything works. The Apollo 11 lunar module's program also had to decide, ahead of time and in fixed memory that could not be changed after it was woven, what to do about every way things could go wrong.

Reading it, you find a ladder. Most problems were met by **keeping going**: light a lamp, skip one calculation, try again in two seconds. Some were **handed to the crew** as a question. Some made the computer **drop everything and rebuild** from checkpoints in a fraction of a second; that is what happened five times during the Apollo 11 landing. A short list made it **give up** the current program entirely. One check made it **wipe its mission memory and start fresh**. And the worst failures were not handled in this program at all: they went to a **second computer, a pair of abort buttons, the crew and the ground**.

Where each failure sits on that ladder tells you what the designers feared, what they hoped would never happen, and how they spent their time. At the end, you get to plan it yourself.

## At a glance

| | | Source |
|---|---|---|
| Places in the program that raise an alarm | **115** call sites, through 12 alarm routines | scan of Luminary099, below |
| ...that only light the alarm lamp and carry on | **68** | [ALARM_AND_ABORT.agc:32-37](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L32-L37) |
| ...that ask the crew what to do | **7** (plus the engine-fail verb, Verb 97) | [ALARM_AND_ABORT.agc:101-110](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L101-L110) |
| ...that drop everything and restart from checkpoints | **8** (1201 and 1202 among them) | [EXECUTIVE.agc:145-147, 206-208](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/EXECUTIVE.agc#L201-L208) |
| ...that give up the current program | **9**, plus **22** "this cannot happen" traps that give up too | [ALARM_AND_ABORT.agc:150-181](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L150-L181) |
| Checkpoints written into the programs (`TC PHASCHNG` and kin) | **131**, in **21** of the 90 source files | scan, comments excluded |
| Alarm codes the computer can remember at once | **3** (the first two, and the latest, marked if there were more) | [ALARM_AND_ABORT.agc:66-98](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L66-L98) |
| Share of the program in files whose whole job is failure | about **5%**; about **6%** counting the self-test | method below |
| Most tries the landing guidance's time-to-go solver gets | **8** | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1352](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1350-L1353) |

**Factoids, in the programmers' own words**

- A named person set the limit for when to give up: `MASK BIT4 # KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1352](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1350-L1353)). Allan Klumpp designed the landing guidance.
- When the list of timed tasks is full, the restart alarm 1203 is raised with the comment `NO ROOM IN THE INN` ([WAITLIST.agc:335](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/WAITLIST.agc#L335-L336)).
- The routine behind a software restart is called ENEMA. Below it: `# DO NOT USE GOPROG2 OR ENEMA WITHOUT CONSULTING POOH PEOPLE.` ([FRESH_START_AND_RESTART.agc:353](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L353)). POOH is P00, the idle program a failed program falls back to.
- The give-up routine is POODOO; the routine it ends in is WHIMPER ([ALARM_AND_ABORT.agc:144-181](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L144-L181)).
- A known hole, left in and written down, with the cure: "THIS COMBINATION OF EVENTS SEEMS QUITE REMOTE, BUT NOT IMPOSSIBLE UNLESS THE CREW OPERATES THE SWITCHES AT HALF-SECOND INTERVALS OR LONGER.  IN ANY EVENT, A DISAGREEMENT BETWEEN REALITY AND THE DAP MASKS WILL BE CURED IF THE MISINTERPRETED SWITCH IS REVERSED AND THEN RESTORED TO ITS CORRECT POSITION (SLOWLY)." ([RCS_FAILURE_MONITOR.agc:45-51](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/RCS_FAILURE_MONITOR.agc#L45-L51))
- A trap for something the programmer was sure could not happen, with the reason on the same line: `TC CCSHOLE # CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.` ([TJET_LAW.agc:357](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/TJET_LAW.agc#L357))

## 1. The ladder

Every alarm in Luminary099 goes through one of a dozen small routines in [ALARM_AND_ABORT.agc](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc). Which one a programmer called decided what the computer would do next. Sorting all 115 calls by routine gives the ladder:

| Rung | What the computer does | Routines | Call sites | Examples |
|---|---|---|---|---|
| 1. Keep flying | Lights the PROG lamp, stores the code, carries on | ALARM, ALARM1, ALARM2, VARALARM, CURTAINS | 68 | 1410 guidance overflow, 511 landing radar out of position, 404 star not in the telescope's view |
| 2. Ask the crew | Flashes Verb 5 Noun 9 with the code and waits for an answer | PRIOLARM | 7 | rendezvous radar alarms in P20-P25 |
| 3. Restart | Drops every job, rebuilds the important ones from their last checkpoint | BAILOUT, BAILOUT1 | 8 | 1201, 1202, 1203, 1104, 1207, 1210, 1211, 2000 |
| 4. Give up the program | Kills the program, keeps navigating, falls back to P00 | POODOO, POODOO1 | 9 | 1406 before ignition, 607, 430, 1302, 105, 1206, 1501, 1502, 1210 |
| 4a. "Cannot happen" | Code 1103, then the same give-up path | CCSHOLE | 22 | the Executive, the interpreter, the display code, the jet logic |
| 5. Wipe and start fresh | Mission memory reset | (inside the restart code) | 1 check | 1107: checkpoint table damaged |

<!-- EDITOR: a ladder graphic would carry this section. One column per rung, call-site count as the bar height. -->

The 115th call is WHIMPER, the last step of the give-up path itself.

The shape matters more than any single row. More than half the alarms keep flying. The program quits in only nine places of its own choosing.

## 2. Keep flying

The plain ALARM routine says what it is in its first line: it "MAY BE CALLED TO DISPLAY A NON-ABORTIVE ALARM CONDITION" ([ALARM_AND_ABORT.agc:32](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L32-L37)). It turns on the PROG lamp for the first alarm and stores the code in one of three registers, FAILREG. A fourth alarm overwrites the third register and sets its top bit, so the crew can tell there were more ([ALARM_AND_ABORT.agc:66-98](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L66-L98)). Then it returns, and the program goes on.

What "going on" means is decided by the caller, and the callers are careful:

- If the landing guidance overflows anywhere, it sounds the alarm `NON-ABORTIVELY` and does not call the throttle or steering routines for that pass. Unless the crew already has attitude hold on, it stops any rotation (STOPRATE), so the spacecraft holds its attitude until the next guidance pass two seconds later ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:803-818](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L803-L818)).
- If the landing radar's antenna is in the wrong position: `LR NOT IN PROPER POS-ALARM-BYPASS UPDATE` ([SERVICER.agc:775](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/SERVICER.agc#L775)). The radar reading is thrown away; navigation goes on without it.
- If the star the crew is sighting can't be in the telescope's view: `THIS STAR CAN'T BE LOCATED IN AOT FIELD` ([P51-P53.agc:1447](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/P51-P53.agc#L1447)).

The pattern is "lose one sample, not the mission". A guidance loop that runs every two seconds can afford to miss one.

## 3. Ask the crew

Seven alarms don't decide at all. PRIOLARM puts the alarm code up on Verb 5 Noun 9, flashing, "WITH 3 RETURNS TO THE USER FROM THE ASTRONAUT" ([ALARM_AND_ABORT.agc:101](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L101-L110)): the crew answers with one of three keyed responses, and the calling program has a branch ready for each one.

The most important question the computer ever asks isn't an alarm code. When the engine loses thrust, the failure routine flashes Verb 97, "PERFORM ENGINE FAIL PROCEDURE" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:267](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L267)), and waits. The whole routine is 44 instructions; it is printed and explained in [Leaving the Moon](../article.md#leaving-the-moon-how-long-is-the-unhappy-path).

Asking is a design choice. A person can see things the program can't (a warning light, a noise, what the ground just said), and some decisions are too large to make on sensor data alone.

## 4. Drop everything and rebuild

The restart is the AGC's best-known contingency, because it saved the Apollo 11 landing ([Program Alarm](04-program-alarm.md)). When the computer ran out of room (job slots for 1202, scratch areas for 1201, timer slots for 1203, `NO ROOM IN THE INN`), it did not try to work out which job was at fault. It threw all of them away and rebuilt only the ones that had left a checkpoint. How that works, step by step, is in [Math in Slices](03-math-in-slices.md), with an emulator you can overload yourself.

The design cost is spread through the whole program. A job survives a restart only if its author wrote checkpoints into it: calls to PHASCHNG (or its two cousins) that record "if we restart, resume here". There are **131** of them, in **21** of the 90 source files. Nobody could leave restart protection to a specialist; every author of a critical program had to write it in.

The restart even covers the engine. After a hardware restart, the code looks at its flags and, if the engine was supposed to be burning, commands it on again (`# TURN ENGINE ON`, [FRESH_START_AND_RESTART.agc:265-279](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L265-L279)).

Hardware restarts came from the hardware itself ("COMES HERE FROM LOCATION 4000, GOJAM", [FRESH_START_AND_RESTART.agc:203](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L203)). The AGC's own circuits forced one on a memory parity failure, a program stuck in a loop, or a program that stopped checking in, among other causes (Virtual AGC hardware documentation). The software restart reuses the same path.

## 5. Give up

POODOO is the rung where the computer stops trying. It stores the alarm code and goes to GOPOODOO, which clears the program's state flags, kills its restart groups and falls back to P00, the idle program ([ALARM_AND_ABORT.agc:150-181](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L150-L181)).

Even giving up keeps one thing running. GOPOODOO first asks `IS SERVICER CURRENTLY IN OPERATION?` and if so puts the navigation job `INTO ITS "GROUND" STATE`, then restarts "WHILE SERVICER CONTINUES TO RUN, ALBEIT IN A GROUND STATE WHERE ONLY STATE-VECTOR DEPENDENT FUNCTIONS ARE MAINTAINED" ([SERVICER.agc:426-430](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/SERVICER.agc#L426-L430)). The program quits; the computer never stops knowing where it is.

These are the nine places a programmer chose to give up:

| Code | Where | What went wrong | Code link |
|---|---|---|---|
| 1406 | landing guidance, **before ignition** | the time-to-go solver didn't converge in 8 tries | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:91, 1412](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1412-L1416) |
| 607 | orbit (conic) math | a conic routine hit an impossible case | [CONIC_SUBROUTINES.agc:1728-1730](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/CONIC_SUBROUTINES.agc#L1728-L1730) |
| 430 | orbit integration | the integration aborted | [ORBITAL_INTEGRATION.agc:326-328](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ORBITAL_INTEGRATION.agc#L326-L328) |
| 1302 | the interpreter | square root of a clearly negative number | [INTERPRETER.agc:2531-2534](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/INTERPRETER.agc#L2521-L2534) |
| 105 | telescope marks | the mark system is already busy | [AOTMARK.agc:38-42](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/AOTMARK.agc#L38-L42) |
| 1206, 1501, 1502 | display code | two programs fighting over the display | [PINBALL_GAME_BUTTONS_AND_LIGHTS.agc:3167-3168](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/PINBALL_GAME_BUTTONS_AND_LIGHTS.agc#L3158-L3168), [:2746-2747](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/PINBALL_GAME_BUTTONS_AND_LIGHTS.agc#L2746-L2747), [DISPLAY_INTERFACE_ROUTINES.agc:773-774](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/DISPLAY_INTERFACE_ROUTINES.agc#L773-L774) |
| 1210 | attitude maneuver | the maneuver routine is already in use (`2 TRYING TO USE SAME DEVICE`) | [IMU_MODE_SWITCHING_ROUTINES.agc:848-849](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L843-L849) |

<!-- EDITOR: one-line meanings for 607 and 430 are from the code around the calls (ABTCONIC, INT-ABRT). Check them against the Luminary alarm-code list in the GSOP or the crew checklist before publishing. -->

Look at what is on the list: math that has no answer, and two programs that both want one device. In each case the program cannot go on without producing something wrong, and there is no single right way to pick a winner.

Even here the code is forgiving where it can be. The square root gives up only on a clearly negative number. A tiny negative one, the kind rounding produces (smaller than 10<sup>−4</sup> in the routine's scaling), is treated as zero: "IF SO, CALL ANSWER ZERO." ([INTERPRETER.agc:2524-2527](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/INTERPRETER.agc#L2521-L2534)).

### The same failure, two answers

The clearest view of the designers' thinking is alarm 1406. The landing guidance solves for the time left in the current phase with a short iteration, capped by Klumpp at eight tries. When it fails, the program jumps through a three-entry table, one entry per phase ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:89-93](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L89-L93)):

```
# ALARM ROUTINE FOR TTF COMPUTATION:

		TCF	1406P00		# IGNALG
WHATALM		TCF	1406ALM		# BRAKQUAD
		TCF	1406ALM		# APPRQUAD
```

- **IGNALG**, the ignition algorithm, runs **before the engine is lit**. A failure there goes to `1406P00`: `TC POODOO`. The program quits. Nothing has happened yet; the crew and the ground have time to work out what is wrong and try again.
- **BRAKQUAD** and **APPRQUAD** are the braking and approach phases, **with the engine burning**. The same failure goes to `1406ALM`: `TC ALARM`, then `TCF RATESTOP` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1412-1416](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1412-L1416)). The lamp comes on, this pass's throttle and steering commands are skipped, rotation is stopped, and guidance tries again two seconds later.

Same code, same failure, opposite answers. The rule is not "how bad is the error" but "what does stopping cost right now". Before ignition, stopping is free. During powered descent, stopping is the worst thing the computer could do.

## 6. "This cannot happen"

The AGC's main decision instruction, CCS, doesn't branch two ways. It branches **four**: positive, plus zero, negative, minus zero (the AGC's arithmetic has two zeros). Every CCS needs four slots filled, even when the programmer knows only two can occur.

So the programmers filled the impossible slots with a trap: `TC CCSHOLE`. It raises alarm 1103 and gives up the program the same way POODOO does ([ALARM_AND_ABORT.agc:178-181](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/ALARM_AND_ABORT.agc#L178-L181)). There are **22** of them, mostly in the most central code: ten in the Executive, three in the interpreter, five in the display code. Sometimes the reason it can't happen is written right beside it: `CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.` ([TJET_LAW.agc:357](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/TJET_LAW.agc#L357)).

The instruction set forced the question "what if?" at every decision, and the team's answer was: trust our reasoning, and check it anyway.

## 7. Wipe and start fresh

One failure is worse than giving up a program: the computer's record of what it was doing can't be trusted.

Every checkpoint is stored twice, once as the value and once as its complement. After every restart the code checks each pair (`VERIFY PHASE TABLE AGREEMENTS`, [FRESH_START_AND_RESTART.agc:290-299](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L290-L299)). If any pair disagrees, resuming would mean resuming from garbage. The program raises 1107 ("SET ALARM TO SHOW PHASE TABLE FAILURE.") and goes into the fresh-start code, which resets the mission programs ([FRESH_START_AND_RESTART.agc:347-350](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L347-L350)).

The same happens if a restart interrupted the computer's own memory test and the memory can't be put back: `DO FRESH START -- E MEMORY MIGHT BE BAD` ([FRESH_START_AND_RESTART.agc:225-238](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L223-L238)).

A full fresh start begins with one line: `DOFSTART CAF BIT14 # INSURE ENGINE IS OFF.` ([FRESH_START_AND_RESTART.agc:65](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/FRESH_START_AND_RESTART.agc#L65-L69)).

<!-- EDITOR: PTBAD (1107) enters at DOFSTRT1, the line after the engine-off write, so a checkpoint-table failure does not itself command the engine off. Work out what that meant in flight (and whether it was deliberate) before saying anything on the page. -->

## 8. Outside the program

The ladder stops at the edge of the program. The failures the designers feared most were handed to something else.

- **The abort buttons.** The descent had two programs, P70 and P71, to fly the lunar module back to orbit. They are armed at descent engine ignition, in P63IGN (`SET FLAG FOR P70-P71`, [BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc:449-451](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc#L449-L451)). From then on, the landing-display routine (R10, R11) reads the ABORT and ABORT STAGE switches each time it runs (`IS AN ABORT STAGE COMMANDED?`, [P70-P71.agc:72-100](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/P70-P71.agc#L72-L100)). They are disarmed on landing, because from the surface there is nothing to abort to ([THE_LUNAR_LANDING.agc:297-299](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/THE_LUNAR_LANDING.agc#L297-L299)). The decision to abort belongs to the crew; the program's job is to be ready.
- **A second computer.** The Abort Guidance System was a separate, simpler computer with its own program, built by a different company (TRW), able to fly an abort to orbit if the main computer failed. Luminary keeps it informed: AGS_INITIALIZATION sends it the state vectors of both spacecraft ([AGS_INITIALIZATION.agc:41-42](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/AGS_INITIALIZATION.agc#L41-L42)). The backup was written by different people, on different hardware, so one mistake could not sink both.
- **Hardware that needs no software.** The ascent engine had no backup engine. Its backup was its design: pressure-fed, with propellants that ignite on contact (see [Leaving the Moon](../article.md#leaving-the-moon-how-long-is-the-unhappy-path)).
- **The ground.** The rope could not change, but erasable memory could. On Apollo 14 a loose bit of solder kept triggering the ABORT switch before the descent; Don Eyles worked out a sequence of keystrokes that changed erasable values so the computer would ignore the switch, and the crew entered it in lunar orbit (Eyles, "Tales from the Lunar Module Guidance Computer"). The contingency plan for an unplanned failure was people who understood the program well enough to steer it from outside.

## 9. What it says about hope

**Most failure handling is "keep going".** Sixty-eight of the 115 alarm calls leave the program running. A spacecraft computer can't stop and wait for help, so the default answer to trouble is to lose one sample, flag it, and try again in two seconds.

**Giving up is chosen by timing, not by severity.** Alarm 1406 is the proof: the same failure is a quit before ignition and a shrug during the burn. The designers asked "is there time for people to fix this?" before "how bad is it?".

**Even quitting keeps the essentials.** Navigation keeps running through a give-up. Restarts rebuild guidance. Only a damaged checkpoint table wipes the slate, and the fresh start's first act is to make sure the engine is off.

**They wrote down the holes they chose not to close.** The RCS failure monitor's authors describe exactly the timing that would fool it, judge it "QUITE REMOTE, BUT NOT IMPOSSIBLE" unless the crew works the switches slowly, and tell the crew how to cure it: flip the switch back and forth, slowly. That is a decision about time: closing the hole would have cost more than documenting it.

**They hoped, and the hoping was not always right.** Margaret Hamilton, who led the software effort at MIT, has told how her young daughter crashed a simulation by selecting the prelaunch program, P01, in mid-flight. Hamilton wanted a guard against it; she was told astronauts were trained never to do that, and a warning went into the program notes instead. On Apollo 8, Jim Lovell selected P01 during the flight home, wiping navigation data that the crew and ground then had to rebuild (Hamilton's account). The trap was added for later flights. Every team draws a line between "protect against it in code" and "train people not to"; that line is a guess about people.

**Restart protection was everyone's job.** The 131 checkpoint calls are spread across 21 files. The scheduler's authors built the restart; the authors of every critical program had to use it, line by line. The backup computer, by contrast, was given to a different team entirely. Both are delegation choices, and both are deliberate.

## 10. Your turn: plan the unhappy path

You are leading the team. The program has to fit in about 36,000 words of memory that can't be changed once it's woven, and every hour spent on failure code is an hour not spent on guidance.

**First, call it.** For each failure, decide what the computer should do: keep flying, ask the crew, restart, give up the program, or wipe and start fresh. Then open the answer.

| # | Failure | Your call |
|---|---|---|
| 1 | The time-to-go solver doesn't converge, 30 seconds before the descent engine lights | |
| 2 | The same solver fails during the braking phase, engine burning | |
| 3 | A new job is requested and every job slot is full | |
| 4 | The list of timed tasks is full | |
| 5 | The landing radar's antenna is in the wrong position for a reading | |
| 6 | A square root is asked of −0.00001 (rounding) | |
| 7 | A square root is asked of −2 | |
| 8 | Two programs want the attitude-maneuver routine at once | |
| 9 | The engine loses thrust on the way up from the Moon | |
| 10 | After a restart, the two copies of a checkpoint disagree | |
| 11 | The jet autopilot is due to run again but its last run hasn't finished | |
| 12 | The star chosen for alignment can't be in the telescope's view | |

<details>
<summary>What Luminary099 did</summary>

1. **Give up** (1406, POODOO, P00). Before ignition there is time to fix it.
2. **Keep flying** (1406, ALARM; skip this pass's throttle and steering, hold attitude).
3. **Restart** (1202).
4. **Restart** (1203, `NO ROOM IN THE INN`).
5. **Keep flying**, without that reading (511).
6. **Keep flying**: the answer is zero.
7. **Give up** (1302).
8. **Give up** (1210). The same code is a restart elsewhere, when two programs collide over the inertial platform's mode switching ([IMU_MODE_SWITCHING_ROUTINES.agc:828-831](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L828-L831)).
9. **Ask the crew** (Verb 97; [Leaving the Moon](../article.md#leaving-the-moon-how-long-is-the-unhappy-path)).
10. **Wipe and start fresh** (1107).
11. **Restart** (2000; the comment says the word that triggers it "IS NEVER ZERO", [P-AXIS_RCS_AUTOPILOT.agc:53-55](https://github.com/chrislgarry/Apollo-11/blob/master/Luminary099/P-AXIS_RCS_AUTOPILOT.agc#L53-L55)).
12. **Keep flying** (404).

</details>

**Then, split the time.** You have 100 points of your team's time. Spread them, then compare with what Luminary spent (a rough guide, from the measure below).

| Work | Your points | Luminary's share of code |
|---|---|---|
| Guidance, navigation, steering, displays: the happy path | | about 92-93% |
| Restart machinery and checkpoint tables | | about 3.6% |
| Checkpoint calls written into every critical program | | about 0.7% |
| Alarm routines, and the alarm checks scattered through the programs | | about 1.0% |
| Failure monitors (the RCS jet monitor) | | about 0.2% |
| Abort programs (P70, P71) | | about 0.8% |
| Feeding the backup computer | | about 0.3% |
| Self-test | | about 0.9% |
| Testing all of the above in simulation, with failures injected | | not in the code at all |

Lines of code are not hours. The restart code is small, but every author had to understand it, and none of it could be trusted until it had been broken on purpose, again and again, in simulation. The cheapest line here may have been the most expensive to get right.

**Questions to argue about:**

- Who writes the failure code: the person who wrote the happy path (they know it best), or someone else (they don't share its blind spots)? Luminary did both: checkpoints by every author, the backup computer by another company.
- Which failures go to the crew, and which does the computer handle alone? What does a person need on the display, and how many seconds do they have?
- Where do you draw the line between "protect against it in code" and "train people not to do it"? How would you have called P01?
- When do you stop adding protection? Klumpp's answer for one loop was eight passes. What is yours for the whole project?
- Which hole would you leave open and document, as the RCS monitor's authors did?

## How much of the program is the unhappy path?

A plain count over the 90 files of Luminary099. A "code line" is a line that is not blank, not a comment, and not an assembler directive (SETLOC, BANK, BLOCK, EBANK=, COUNT*). There are **39,169** of them.

| Files whose whole job is failure | Code lines | Share |
|---|---|---|
| ALARM_AND_ABORT | 143 | 0.4% |
| FRESH_START_AND_RESTART (also holds the normal program-change verb, V37, so this overstates) | 873 | 2.2% |
| RESTART_TABLES, RESTARTS_ROUTINE, PHASE_TABLE_MAINTENANCE | 523 | 1.3% |
| P70-P71 (abort programs) | 304 | 0.8% |
| RCS_FAILURE_MONITOR | 75 | 0.2% |
| AGS_INITIALIZATION (feeding the backup computer) | 135 | 0.3% |
| **Subtotal** | **2,053** | **5.2%** |
| AGC_BLOCK_TWO_SELF_CHECK (self-test) | 349 | 0.9% |
| **With self-test** | **2,402** | **6.1%** |

Scattered through the rest: 131 checkpoint calls and 115 alarm calls, each two lines (the call and its code word), about 490 lines more. All told, roughly **one code line in 14** is about failure (6.5% to 7.4%, without and with the self-test). This undercounts: many checks live inline in the happy path (the engine thrust check, DVMON, is part of SERVICER) and are not counted here.

The symmetry article counts P70-P71 as 319 instructions. This count is 304 because it also leaves out assembler directives.

Scripts: the alarm scan and line count were one-off commands. <!-- EDITOR: add them to tools/ (alarm_ladder.py) before publishing so the numbers can be re-run. -->

## Before publishing

- [ ] Check the meaning of each alarm code in the tables against the Luminary 1A alarm list (GSOP or crew checklist); 607, 430, 1501, 1502 are described from the surrounding code only.
- [ ] Hamilton / P01 / Apollo 8: find Hamilton's own account in print (and a second source for Lovell's P01 selection and when the protection was added).
- [ ] Apollo 14 abort switch: confirm details against Eyles's "Tales" and the Apollo 14 Mission Report.
- [ ] AGS built by TRW: cite (Virtual AGC AGS page or the LM AGS documentation).
- [ ] Hardware restart causes (parity fail, TC trap, Night Watchman, rupt lock): cite the Virtual AGC hardware pages, and say which apply to the flight AGC.
- [ ] "About 36,000 words" of fixed memory: cite.
- [ ] Resolve the EDITOR note on PTBAD entering at DOFSTRT1.
- [ ] Put the alarm scan and line count in `tools/` so the numbers can be re-run.
- [ ] Decide whether the "Call it" quiz becomes an interactive page.

## Sources

- Luminary099 source (Virtual AGC transcription), via [chrislgarry/Apollo-11](https://github.com/chrislgarry/Apollo-11).
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), 2004.
- Virtual AGC project, [AGC hardware and Abort Guidance System pages](https://www.ibiblio.org/apollo/).
- Companion drafts: [Math in Slices](03-math-in-slices.md), [Program Alarm](04-program-alarm.md), and "Leaving the Moon" in [Two Spacecraft, One Program](../article.md#leaving-the-moon-how-long-is-the-unhappy-path).
