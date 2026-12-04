---
title: "Carry On"
subtitle: "For every failure they could imagine, Apollo 11's programmers decided in advance what the computer would do. Almost always, the answer was to keep going."
---

<!--
DRAFT for gitgalaxy.io: series post 7 of 12 (Part 3, "Failure"). Planning copy, kept in the repo.
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 7. Carry On". Drafted 2026-12-03 from the "core" cases of
05-when-to-give-up.md (cases 2, 3, 6, 7, 8, 9, the ladder, the share count and the quiz), re-cut to go up the ladder.
This post owns: the alarm ladder (116 calls), the alarm table and its legend, 1406 timing-decides, 1410, PRIOLARM,
POODOO and the SERVICER ground state, the 10 give-up places, CCSHOLE/1103 and the 22 traps, the phase-table check,
1107 and DOFSTRT1, the engine after a restart, the RCS monitor's open hole, how much of the program is for failure,
and the quiz.
Numbers: tools/alarm_ladder.py on Virtual AGC b2608ca Luminary099 (code lines = definition A, 40,039):
  116 alarm calls from outside ALARM_AND_ABORT.agc (119 with 3 inside); ladder 68 / 7 / 8 / 10 / 22 / 1 (WHIMPER);
  failure files 2,130 lines (5.3%), 2,485 with self-test (6.2%); scattered calls about 494 lines; total 6.6-7.4%.
Moved out per the outline: Safire and the abort switches, LETABORT, COMFAIL (post 8); Hamilton, P01, Apollo 14 (post 9);
1202 on the day (post 6); restart mechanism and the 131 checkpoints (post 5).
EDITOR: links to other posts point at the current drafts: post 1 = 06-the-fourth-astronaut.md, post 4 =
../math-against-the-clock.md, post 5 = 03-math-in-slices.md, post 6 = 04-program-alarm.md, post 8 =
13-the-only-way-home.md, post 9 = 14-never-would-happen.md. Retarget them when the series is published.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca and linked to their lines; anything not from the code
names its source; "EDITOR" notes are for us and come out before publishing.
-->

> **Draft.** Code quotes come from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. The counts are ours, made with `tools/alarm_ladder.py`; how we counted is on the "How we measured" page.

In the opening pages of the lunar module's program listing, after the tables of verbs and nouns, the programmers printed every alarm the computer could raise: 86 codes, one per line, each with a few words on what went wrong and which part of the program raises it. A handful carry one or two stars in the margin, or a P. The key is at the bottom of the list:

```
#	      *	INDICATES AN ABORT CODE THAT RESULTS IN A SOFTWARE RESTART.
#
#	     **	INDICATES A MORE SERIOUS ABORT CODE THAT RESULTS IN THE
#		PROGRAM GOING TO R00.
#
#	      P	INDICATES A PRIORITY ALARM.
#
#		ALL OTHERS ARE NON-ABORTIVE
```

<small>[ASSEMBLY_AND_OPERATION_INFORMATION.agc:1023-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L1023-L1030)</small>

Sixty of the 86 codes have no mark at all. Most of the alarms in Apollo 11's lunar module meant that something had gone wrong, the computer had noted it, and the flight went on.

## Decided months ahead

The programs were woven into rope memory months before launch, and nothing in the rope could be changed in flight ([The Fourth Astronaut](06-the-fourth-astronaut.md) shows how). Every failure the programmers could foresee needed an answer written in before the weaving.

A *routine* is a named piece of the program that does one job. A *job* is a piece of work the computer has been asked to do and has not finished. An *alarm* is a numbered code that the computer stores while it lights the program alarm light on the crew's display and keyboard; the crew can call the stored codes up with Verb 05 Noun 09. A *restart* throws away every job in progress and resumes each one from the last checkpoint its program left; [Math Against the Clock](03-math-in-slices.md) shows how that works.

The programmers' answers come down to five. The computer could carry on, ask the crew, restart, give up the program it was running while still tracking where the spacecraft was, or wipe its working memory and start fresh. Every alarm goes through one small file, `ALARM_AND_ABORT.agc`: 155 code lines, about a dozen entry points, each one an answer.

## Your call first

Try it before reading the code. You lead the team. For each of these twelve failures, which the lunar module's computer was written to face, pick one of the five answers. What the program that flew did is at the end of the post.

| # | Failure | Your call |
|---|---|---|
| 1 | The guidance's time-to-go solver fails to settle on an answer while the computer is still working out when to light the descent engine | |
| 2 | The same solver fails during the braking phase, with the engine burning | |
| 3 | A new job is requested and every job slot is full | |
| 4 | The list of timed tasks is full | |
| 5 | The landing radar's antenna is in the wrong position when a reading is due | |
| 6 | A square root is asked of −0.00001, a rounding error | |
| 7 | A square root is asked of −2 | |
| 8 | Two programs want the attitude-maneuver routine at once | |
| 9 | A number overflows somewhere in the landing guidance during the braking burn | |
| 10 | After a restart, the two copies of a checkpoint disagree | |
| 11 | The jet autopilot is due to run again, but its last run hasn't finished | |
| 12 | The star chosen for alignment can't be seen in the telescope | |

<!-- EDITOR: build as a small self-contained widget (outline §5): 12 rows x 5 buttons, reveal per row with the code line;
then the 100-point sliders from "How much of the program is for failure?". Static table + <details> answers until then. -->

## The ladder

We sorted every call to the alarm routines by the routine called. A place counts if an instruction elsewhere in the program calls or jumps to one of them (`TC`, `TCF` or `CADR`); the three calls inside `ALARM_AND_ABORT.agc` itself are left out. From mildest to most drastic, the answers make a ladder:

| What the computer does | Routines | Places in the code |
|---|---|---|
| Lights the alarm lamp and hands control straight back | ALARM, ALARM1, ALARM2, VARALARM, CURTAINS | 68 |
| Shows the code and waits for the crew | PRIOLARM | 7 |
| Drops every job and restarts from checkpoints | BAILOUT, BAILOUT1 | 8 |
| Gives up the program, keeps navigating | POODOO, POODOO1 | 10 |
| "Cannot happen": alarm 1103, then gives up | CCSHOLE | 22 |
| Jumps straight to the last step of giving up | WHIMPER | 1 |
| **All** | | **116** |

<!-- EDITOR: outline asks for a figure here (a ladder or bar, 68 vs the rest), static SVG from tools/alarm_ladder.py. Not built. -->

The sixth answer, wiping the slate, has no alarm routine of its own. It sits inside the restart code, and we come to it last.

The lamp routines record the code, light the lamp and return to the instruction after the call; what happens next is the caller's choice. We read the instructions after each of the 68. Most simply go on with their work. Seven then put the code on the display and wait for an answer from the crew, two end the program, and one, alarm 1107, leads to the wipe.

## Rung 1: carry on

The worst version of this rung comes during the landing burn. The AGC does its arithmetic in fixed-size numbers (see [Every Bit Had a Price](../math-against-the-clock.md)). A value too big for its space overflows, and anything computed from it is wrong. Sent to the engine's throttle or the steering, a wrong number would change the thrust or turn the spacecraft, low over the Moon, at the wrong moment. The landing guidance checks for that on every pass:

```
EXVERT		CA	OVFIND		# IF OVERFLOW ANYWHERE IN GUIDANCE
		EXTEND			#	DON'T CALL THROTTLE OR FINDCDUW
		BZF	+13

EXOVFLOW	TC	ALARM		# SOUND THE ALARM NON-ABORTIVELY.
		OCT	01410

RATESTOP	CAF	BIT13		# ARE WE IN ATTITUDE-HOLD?
		EXTEND
		RAND	CHAN31
		EXTEND
		BZF	DISPEXIT	# YES
		
		TC	BANKCALL	# NO:  DO A STOPRATE
		CADR	STOPRATE
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:814-828](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L814-L828)</small>

If an overflow happened anywhere in this pass, the program skips THROTTLE and FINDCDUW, the routines that send commands to the engine and the steering. It sounds alarm 1410 "non-abortively", in its own word, and unless the crew is holding attitude by hand it stops any turn in progress. The engine keeps its last good setting, and the next pass of the guidance, two seconds later, tries again. For those two seconds the spacecraft flies on no new command rather than a wrong one.

The same descent guidance holds the clearest case on the whole ladder. To steer, it has to solve an equation for how much time is left in the current phase, and the solver works by guessing and correcting. Its header says that if it "FAILS TO CONVERGE IN 8 PASSES, RETURN IS TO LOC+1 AND / OUTPUTS ARE NOT TO BE TRUSTED", ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1265-1266](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1265-L1266)). The limit carries a name: `MASK BIT4 # KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` ([line 1362](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1362)). Allan Klumpp worked out the landing guidance at MIT. <!-- EDITOR: Klumpp's role is cited to his report R-695 (Sources); check the link before publishing. -->

On a bad return the program jumps through a small table with one entry per phase: `TCF 1406POO # IGNALG`, then `WHATALM TCF 1406ALM # BRAKQUAD` and `TCF 1406ALM # APPRQUAD` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:101-103](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L101-L103)). IGNALG is the ignition algorithm, which runs before the engine is lit. BRAKQUAD and APPRQUAD are the braking and approach phases, with the engine burning. The two places the table leads to sit four lines apart:

```
1406POO		TC	POODOO
		OCT	01406
1406ALM		TC	ALARM
		OCT	01406
		TCF	RATESTOP
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1422-1426](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422-L1426)</small>

Before ignition, the failure goes to POODOO and the program gives up. During the burn, the same failure lights the lamp and goes to RATESTOP, the end of the overflow block above: skip this pass's commands, hold still, try again in two seconds. The alarm table says so in a note of its own: "1406 IS A POODOO DURING THE IGNITION ALGORITHM / AND AN ALARM DURING THE ACTUAL GUIDANCE PHASE." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:990-991](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L987-L991))

The comments don't give a reason. Our reading is that before ignition nothing is lost by stopping, and the crew and the ground have time to look, while a computer that quits in the middle of a burn leaves the spacecraft without its guidance. The programmers gave the same failure two opposite answers, and what chose between them was whether the engine was lit yet. The failure was equally bad either way.

Even the square root gives way where it can. Given a negative number, it first checks whether it is only a hair below zero, as rounding can leave it: "IN MAGNITUDE.  IF SO, CALL ANSWER ZERO." and then `ZEROANS CAF ZERO # FORCE ANSWER TO ZERO HERE.` A clearly negative number goes to POODOO1 with alarm 1302 ([INTERPRETER.agc:2535-2546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2535-L2546)).

Most of the 68 are plainer than these. When the landing radar is not in position for a reading, the navigation skips it: `LRPOSALM TC ALARM # LR NOT IN PROPER POS-ALARM-BYPASS UPDATE` / `OCT 511 # AND CONTINUE SERVICER` ([SERVICER.agc:786-787](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L786-L787)).

## Rung 2: ask the crew

PRIOLARM is called in seven places. It puts the alarm code on the display, flashing, and waits. The crew has three answers: terminate, proceed, or recycle (Verb 34, Verb 33 or Verb 32). One of the seven guards the landing radar's antenna, which has to move to its second position partway down; if it has not got there, the computer asks: `POSALARM CA OCT523` / `CADR PRIOLARM # FLASH ALARM CODE` / `TCF GOTOPOOH # TERMINATE` / `TCF +3 # PROCEED - TRY AGAIN` ([SERVICER.agc:1647-1651](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1647-L1651)). The other six are in the rendezvous radar programs, for example when the command module is out of range: `526ALARM CAF ALRM526 # ERROR EXIT - RANGE > 400 N. MI.` ([P20-P25.agc:294-296](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L294-L296)).

Seven is an undercount: as the ladder section said, seven of the lamp-only alarms are followed by a flashing display that asks the same three questions. The most important question the computer ever put to the crew isn't on this ladder at all: Verb 97, "perform engine fail procedure", which belongs to [The Only Way Home](13-the-only-way-home.md).

## Rung 3: start over

Eight places drop every job and restart. Two of them are alarms 1201 and 1202, raised when the job slots ran out; [Math Against the Clock](03-math-in-slices.md) explains them and [Program Alarm](04-program-alarm.md) tells how they went off during Apollo 11's landing. A third is the list of timed tasks running out of room: `TC BAILOUT1 # NO ROOM IN THE INN` / `OCT 01203` ([WAITLIST.agc:348-349](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L348-L349)). Another is the jet autopilot still running when its next turn comes round, "DAP (JASK) IS ... STILL IN PROGRESS AND A RESTART IS ... CALLED FOR." ([P-AXIS_RCS_AUTOPILOT.agc:61-63](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P-AXIS_RCS_AUTOPILOT.agc#L61-L63)). The others guard the telescope marks (1207, 1211), a busy delay routine (1104) and the inertial platform's mode switching (1210).

A restart is not allowed to change what the engine is doing. The restart that software asks for says so where it resets the computer's output lines: "DURING SOFTWARE RESTART, DO NOT DISTURB ... ENGINE ON, OFF AND ISS WARNING." ([FRESH_START_AND_RESTART.agc:437-438](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L437-L439)). When the hardware forces a restart, the code looks up whether the engine is supposed to be on and commands it to match, `WOR DSALMOUT # TURN ENGINE ON` or `WOR DSALMOUT # TURN ENGINE OFF.` ([FRESH_START_AND_RESTART.agc:274-288](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L274-L288)). Either way, a burning engine stays lit.

## Rung 4: give up the program, keep navigating

Some failures leave a program unable to go on without doing something wrong. Giving up goes through POODOO. It records the code, clears the restart checkpoints, and drops the computer back to P00, the idle program. Before it does, it asks one question, `CA FLAGWRD7 # IS SERVICER CURRENTLY IN OPERATION?`, and if the answer is yes it does not kill that job: `CADR SERVIDLE # AND PROCEED TO GOTOPOOH.` ([ALARM_AND_ABORT.agc:170-182](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L170-L182)).

SERVICER is the job that measures the spacecraft's motion and keeps its position and velocity up to date. SERVIDLE begins "DISCONNECT SERVICER FROM ALL GUIDANCE", then restarts everything else around it: "PERFORM A SOFTWARE RESTART AND PROCEED ... TO GOTOPOOH WHILE SERVICER CONTINUES TO ... RUN, ALBEIT IN A GROUND STATE WHERE ... ONLY STATE-VECTOR DEPENDENT FUNCTIONS ... ARE MAINTAINED." ([SERVICER.agc:398-439](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L398-L439)). The computer stops what it was doing, and it keeps track of where the spacecraft is.

There are ten places where a programmer chose to give up. The alarm table marks nine of their codes with two stars:

| Code | The alarm table's words | Where | Code |
|---|---|---|---|
| 1406 | BAD RETURN FROM ROOTPSRS (ignition algorithm only) | landing guidance, before ignition | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1422](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422-L1423) |
| 607 | NO SOLN FROM TIME-THETA OR TIME-RADIUS | orbit (conic) math | [CONIC_SUBROUTINES.agc:1738](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1737-L1739) |
| 430 | ACCELERATION OVERFLOW IN INTEGRATION | orbit integration | [ORBITAL_INTEGRATION.agc:331](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L330-L332) |
| 1302 | SQRT CALLED WITH NEGATIVE ARGUMENT | the interpreter | [INTERPRETER.agc:2545](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2544-L2546) |
| 105 | AOTMARK SYSTEM IN USE | telescope marks | [AOTMARK.agc:50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOTMARK.agc#L46-L51) |
| 1204 | WAITLIST, VARDELAY, FIXDELAY, OR LONGCALL CALLED WITH ZERO OR NEGATIVE DELTA-TIME | timed tasks | [WAITLIST.agc:575](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L574-L576) |
| 1206 | SECOND JOB ATTEMPTS TO GO TO SLEEP VIA KYBD AND DISPLAY PROGRAM | display code | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3181](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3178-L3182) |
| 1501 | KEYBOARD AND DISPLAY ALARM DURING INTERNAL USE (NVSUB). ABORT | display code | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:2760](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L2760-L2761) |
| 1502 | ILLEGAL FLASHING DISPLAY | display code | [DISPLAY_INTERFACE_ROUTINES.agc:780](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/DISPLAY_INTERFACE_ROUTINES.agc#L780-L781) |
| 1210 | TWO PROGRAMS USING DEVICE AT SAME TIME | attitude maneuver | [IMU_MODE_SWITCHING_ROUTINES.agc:859](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L855-L860) |

The table itself is [ASSEMBLY_AND_OPERATION_INFORMATION.agc:905-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L905-L1030).

The odd one is 1210. The table gives it one star, a restart, and one of its two places does restart, when two programs collide over the inertial platform's mode switching: `MODABORT DXCH BUF2` / `TC BAILOUT1 # TWO PROGRAMS USING THE SAME DEVICE.` ([IMU_MODE_SWITCHING_ROUTINES.agc:840-842](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L840-L842)). The other place, where a second program asks for the attitude-maneuver routine while it is busy, gives up instead. The same number meant two different answers, depending on who raised it.

The timed-task list shows the split in miniature. When the list is full, the computer restarts (1203). When a program asks for a task to run zero or fewer seconds from now, which only a mistake in the program can cause, it gives that program up (1204).

## Rung 5: "cannot happen", checked anyway

The AGC's decision instruction, CCS, branches four ways: positive, plus zero, negative and minus zero (its arithmetic has two zeros). Every CCS needs all four places filled, even when the programmer knows only two can occur. In the jet-firing logic one author filled the impossible slot with a call and wrote down why it could not be reached: `TC CCSHOLE # CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.` ([TJET_LAW.agc:364](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TJET_LAW.agc#L361-L365)).

CCSHOLE raises alarm 1103, "UNUSED CCS BRANCH EXECUTED", with two stars ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:969](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L969)), and then goes the same way as POODOO ([ALARM_AND_ABORT.agc:183-186](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L183-L186)). There are 22 of these traps. Ten are in the Executive, the part that schedules every job, including the scan that picks the next one to run (shown in [Math Against the Clock](03-math-in-slices.md)). Five are in the display program and three in the interpreter. Two more are in the jet logic, one is in a timer interrupt and one is in an inertial platform test. Most sit in the machinery every other program leans on.

## Rung 6: wipe the slate, leave the engine alone

The deepest fall is a restart that cannot trust its own checkpoints. If they were damaged, by a memory fault or by a restart that struck while one was being written, resuming would mean acting on garbage. So every checkpoint is kept twice, once as itself and once as its complement, and after every restart each pair is compared: `GOPROG3 CAF NUMGRPS # VERIFY PHASE TABLE AGREEMENTS` ... `RXOR LCHAN # RESULT MUST BE -0 FOR AGREEMENT.` ... `TCF PTBAD # RESTART FAILURE.` ([FRESH_START_AND_RESTART.agc:299-308](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L299-L308)).

If any pair disagrees, the code lights alarm 1107 and jumps to the fresh start: `PTBAD TC ALARM # SET ALARM TO SHOW PHASE TABLE FAILURE.` / `OCT 1107` / `TCF DOFSTRT1` ([FRESH_START_AND_RESTART.agc:356-359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L356-L359)). The alarm table reads "PHASE TABLE FAILURE.  ASSUME ... ERASABLE MEMORY IS SUSPECT." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:973-974](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L973-L974)). The same fall happens if a restart interrupts the computer's test of its own memory and the memory under test cannot be put back: `TCF NONAVKEY +3 # DO FRESH START - E MEMORY MIGHT BE BAD` ([FRESH_START_AND_RESTART.agc:240](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L236-L247)).

A fresh start clears every checkpoint, so no job will resume. It turns off the thruster jets, sets the program to none and resets the computer's flags to their starting values. A few flags it is told never to touch, among them whether the lunar module is on the surface and whether either craft is near the Moon: `CA SURFFBIT # DO NOT ALTER SURFFLAG ON FRESH START.` ([FRESH_START_AND_RESTART.agc:171-173](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L171-L173)).

It does not turn off the engine. The full fresh start opens with `DOFSTART CAF BIT14 # INSURE ENGINE IS OFF.` ([FRESH_START_AND_RESTART.agc:74](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L74-L78)), and the automatic routes come in six lines below it, at DOFSTRT1. The branch that chooses between the two entrances says why:

```
NONAVKEY	TC	Q

		TC	STARTSUB
		TCF	DOFSTART
 +3		TC	STARTSUB
		TCF	DOFSTRT1	# DO FRESH START BUT DON'T TOUCH ENGINE
```

<small>[FRESH_START_AND_RESTART.agc:387-392](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L387-L392)</small>

We looked for every way into DOFSTART. There are two, and a crewman starts both. One is Verb 36, the crew's fresh-start command ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:1036](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1036)). The other is a restart during which a crewman is holding MARK REJECT and pressing ERROR RESET, the check just above these lines ([FRESH_START_AND_RESTART.agc:376-385](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L376-L385)). Every automatic road into a fresh start takes the lower entrance.

## Off the ladder: a hole they wrote down

The lunar module steered with sixteen small thrusters in four clusters of four ([Engine History](https://enginehistory.org/Rockets/RPE09.45/RPE09.45.shtml)). When one failed, warning lamps came on, and the crew could close a pair of jets off from their fuel with a switch. Every 480 milliseconds a small routine, the RCS failure monitor, read those switches and told the autopilot which jets it could still use. If it missed a change, the autopilot would keep firing a jet that was shut off, or stop using one that worked. The monitor's author, J. S. Miller in the file header, found one way that could happen and wrote it into the comment above the code:

```
# THE CODING IN THE FAILURE MONITOR HAS BEEN WRITTEN SO AS TO HAVE ALMOST COMPLETE RESTART PROTECTION.  FOR
# EXAMPLE, NO ASSUMPTION IS MADE WHEN SETTING A 'CH5MASK' BIT TO 1 THAT THE PREVIOUS STATE IS 0, ALTHOUGH IT OF
# COURSE SHOULD BE.  ONE CASE WHICH MAY BE SEEN TO EVADE PROTECTION IS THE OCCURRENCE OF A RESTART AFTER UPDATING
# ONE OR BOTH DAP MASK-WORDS BUT BEFORE UPDATING 'PVALVEST', COUPLED WITH A CHANGE IN THE VALVE-BIT BACK TO ITS
# FORMER STATE.  THE CONSEQUENCE OF THIS IS THAT THE NEXT ENTRY WOULD NOT SEE THE CHANGE INCOMPLETELY INCORP-
# ORATED BY THE LAST PASS (BECAUSE IT WENT AWAY AT JUST THE RIGHT TIME), BUT THE DAP MASK-WORDS WILL BE INCORRECT.
# THIS COMBINATION OF EVENTS SEEMS QUITE REMOTE, BUT NOT IMPOSSIBLE UNLESS THE CREW OPERATES THE SWITCHES AT HALF-
# SECOND INTERVALS OR LONGER.  IN ANY EVENT, A DISAGREEMENT BETWEEN REALITY AND THE DAP MASKS WILL BE CURED IF
# THE MISINTERPRETED SWITCH IS REVERSED AND THEN RESTORED TO ITS CORRECT POSITION (SLOWLY).
```

<small>[RCS_FAILURE_MONITOR.agc:48-56](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L48-L56) (author: [line 35](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L35); entered every 480 ms: [line 39](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L39))</small>

The hole needs a restart at exactly the wrong instant while a crewman flips a valve switch and flips it back within half a second. The DAP, the digital autopilot, would then hold the wrong list of usable jets. The author judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE", left it open, and wrote down the cure for the crew: reverse the switch and put it back, slowly.

The paragraph stayed. We found it word for word in every later lunar module program in the Virtual AGC collection, up to Luminary 210, which flew Apollo 15, 16 and 17. Whether the hole itself was ever closed in the code we did not check; the warning, and the slow-switch cure, went to the Moon five more times.

## How much of the program is for failure?

We counted code lines, a line that is not blank and not only a comment, over the whole lunar module program: 40,039 of them. These are the files whose whole job is failure:

| Files | Code lines | Share of the program |
|---|---|---|
| ALARM_AND_ABORT (the alarm routines) | 155 | 0.4% |
| FRESH_START_AND_RESTART (also holds the program-change verb, V37, so this overstates) | 885 | 2.2% |
| RESTART_TABLES, RESTARTS_ROUTINE, PHASE_TABLE_MAINTENANCE | 555 | 1.4% |
| P70-P71 (the abort programs) | 319 | 0.8% |
| RCS_FAILURE_MONITOR | 78 | 0.2% |
| AGS_INITIALIZATION (feeding the backup computer) | 138 | 0.3% |
| **Subtotal** | **2,130** | **5.3%** |
| AGC_BLOCK_TWO_SELF-CHECK (the self-test) | 355 | 0.9% |
| **With the self-test** | **2,485** | **6.2%** |

On top of these come the calls scattered through every other file: 131 checkpoints (counted in [Math Against the Clock](03-math-in-slices.md)) and the 116 alarm calls, each about two lines, the call and its code word. That is about 494 lines more. All told, between 6.6% and 7.4% of the program's code lines are about failure, without and with the self-test: about one line in fifteen. That undercounts. Many checks live inside the main path, such as the engine-thrust check inside SERVICER, and we did not try to pull them out. <!-- METHODS PAGE: rules, the file list and the tools/alarm_ladder.py invocation. -->

Now the second half of the quiz. You have 100 points of your team's time to spread over this work. Put down your numbers, then compare them with how much of the flown program each kind of work became:

| Work | Your points | Share of the flown program's code lines |
|---|---|---|
| Guidance, navigation, steering, displays: the path that has to work | | about 93% |
| Restart machinery and checkpoint tables | | about 3.6% |
| Checkpoint calls written into every critical program | | about 0.7% |
| Alarm routines and the alarm calls scattered through the programs | | about 1.0% |
| Failure monitors (the RCS jet monitor) | | about 0.2% |
| Abort programs (P70, P71) | | about 0.8% |
| Feeding the backup computer | | about 0.3% |
| Self-test | | about 0.9% |
| Testing all of the above in simulation, with failures injected on purpose | | not in the code at all |

Lines of code are not hours. The restart code is small, but every author had to understand it, and none of it could be trusted until it had been broken on purpose, in simulation.

**Questions to sit with.**

- Who writes the failure code: the author of the main path, who knows it best, or someone without its blind spots?
- Which failures do you hand to the crew, and how many seconds will they have?
- When do you stop adding protection? Klumpp's answer for one loop was eight tries.
- Which hole would you leave open, and how would you write it down?

## What the program that flew did

<details>
<summary>Answers to the twelve failures</summary>

1. **Give up** (1406, POODOO, back to P00). The engine is not lit yet.
2. **Carry on** (1406, lamp only): skip this pass's throttle and steering commands, hold attitude, try again two seconds later.
3. **Restart** (1202).
4. **Restart** (1203, "NO ROOM IN THE INN").
5. **Carry on** without that reading (511).
6. **Carry on**: the answer is zero.
7. **Give up** (1302).
8. **Give up** (1210). The same code means a restart when two programs collide over the inertial platform's mode switching.
9. **Carry on** (1410): no commands this pass, alarm "non-abortively".
10. **Wipe and start fresh** (1107), engine untouched.
11. **Restart** (2000).
12. **Ask the crew.** The lamp lights (404, "THIS STAR CANT BE LOCATED IN AOT FIELD"), then the display flashes and offers to terminate, go on without the star, or try another ([P51-P53.agc:1456-1463](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P51-P53.agc#L1456-L1463)).

</details>

On every rung of this ladder, from the lamp to the fresh start, the engine is left as it was. The computer may forget its programs, its checkpoints and its targets, but none of its answers to a failure shuts down a burning engine. That decision was left to the crew.

After *Eagle* landed, the abort programs were switched off, and the only engine left was the one that had to lift two men off the Moon. What the computer could do if that engine failed is the next post, [The Only Way Home](13-the-only-way-home.md).

## Before publishing

- [x] Counts re-run on Virtual AGC b2608ca with `tools/alarm_ladder.py` (definition A): 116 alarm calls (119 with the 3 inside the alarm file), ladder 68 / 7 / 8 / 10 / 22 / 1, failure files 2,130 (5.3%) and 2,485 with self-test (6.2%), scattered about 494 lines, total 6.6-7.4%. Quiz shares re-derived from the same run (3.6%, 0.7%, 1.0%; main path 37,060 of 40,039 = 92.6%).
- [x] Alarm table counted by hand from ASSEMBLY_AND_OPERATION_INFORMATION.agc:911-1021: 86 distinct codes; 60 unmarked, 8 one star, 10 two stars (1406 has one marked and one unmarked row), 8 P. The two-star codes are the ten give-up codes less 1210, plus 1103.
- [x] The tenth give-up place is WAITLIST.agc:575 (`TC POODOO1`, 1204), missed by the old count of 115.
- [x] What follows each of the 68 lamp-only calls, read by hand from the `--sites` list: 7 then flash V05N09 and wait for the crew (P32-P35:227 and :532, P34-P35:259, P51-P53:663, :1456, :2154, BURN, BABY, BURN:889); 2 go to GOTOPOOH (P51-P53:2323, IMU_MODE_SWITCHING_ROUTINES:928); 1 is PTBAD (1107). "Most go on" covers the other 58. A second reader should repeat this.
- [x] Every way into DOFSTART checked: SLAP1 (Verb 36, falls through to :74) and LIGHTSET's MARK REJECT + ERROR RESET branch (:376-390). The automatic routes (:240, :247, :359) all enter at NONAVKEY +3 or DOFSTRT1. The self-check's comment (AGC_BLOCK_TWO_SELF-CHECK.agc:95) says "(DOFSTART)" for the memory-test case, but the code goes to DOFSTRT1.
- [x] Software restarts leave the engine bits alone (STARTSB2, FRESH_START_AND_RESTART.agc:437-439; ENEMA :290-292 runs STARTSB1, which falls through to it); hardware restarts re-command the engine to match ENGONFLG (:274-288). POODOO's road to P00 (GOPOOFIX, :666-672) clears the ullage flag but does not touch the engine.
- [x] Quiz item 12 corrected: the old draft said "carry on" for 404; the code flashes the code and waits for terminate / proceed / recycle (P51-P53.agc:1456-1463). Old item 9 (ascent engine) replaced by the 1410 overflow, so the quiz does not give away post 8.
- [x] RCS comment checked word for word against Luminary 210 (transcribed from the printed listing, pp. 201-203); also present in Luminary 069, 116, 131 and 178.
- [ ] The "Engine History" page for sixteen thrusters in four clusters: re-open and confirm.
- [ ] Klumpp's role: confirm R-695 (Sources) names him as the designer of the descent guidance, and check the link.
- [ ] Ladder figure (outline §5): static SVG, six rungs with counts. Not built.
- [ ] Failure-share figure (one stacked bar): not built; the table stands in.
- [ ] Quiz widget (outline §5): not built; static table and fold-out answers stand in.
- [ ] Owner call: the closing engine paragraph claims "on none of these paths" the computer shuts down a burning engine. That is checked for the six rungs; it is not a claim about planned engine cut-offs at the end of a burn, which the computer does on its own.
- [ ] Cold read for the plain-word definitions (routine, job, alarm, restart) and the 1406 section, which carries the post.
- [ ] Retarget the links to other posts when the series is published (see the note at the top).

## Sources

- Luminary 099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), including its alarm table, "ALARM CODES FOR LUMINARY" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:905-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L905-L1030)); Luminary 210 (same collection) for the RCS comment's later history.
- A. R. Klumpp, [*Apollo Lunar Descent Guidance*](https://www.ibiblio.org/apollo/Documents/R-695.pdf), MIT Charles Stark Draper Laboratory report R-695, 1971. <!-- EDITOR: URL not yet opened. -->
- [Engine History: the LM reaction control system](https://enginehistory.org/Rockets/RPE09.45/RPE09.45.shtml): sixteen thrusters in four clusters.
- Our count: `tools/alarm_ladder.py` (add `--sites` to list every alarm call), run on the Luminary099 files at b2608ca.
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md) (rope memory), [Every Bit Had a Price](../math-against-the-clock.md) (fixed-point numbers), [Math Against the Clock](03-math-in-slices.md) (jobs, restarts, checkpoints, the two-second beat), [Program Alarm](04-program-alarm.md) (1201 and 1202 on the day), [The Only Way Home](13-the-only-way-home.md) (abort switches, Verb 97, the ascent engine).
