---
title: "Carry On"
subtitle: "When something failed, what had the computer been told to do, and what did it leave to the crew?"
---

<!--
DRAFT for gitgalaxy.io: series post 7 (Part 3, "Failure"). Planning copy, kept in the repo.
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 7. Carry On". Drafted 2026-12-03 from the "core" cases of
05-when-to-give-up.md; revised 2026-12-04 after four reviews (blog/reviews/post07-carry-on-2026-12-04.md).
This post owns: the alarm ladder (116 calls), the alarm table and its legend, 1406 timing-decides, 1410, PRIOLARM,
POODOO and the SERVICER ground state, the 10 give-up places, CCSHOLE/1103 and the 22 traps, the phase-table check,
1107 and DOFSTRT1, the engine after a restart, the RCS monitor's open hole, how much of the program is for failure,
and the quiz.
Numbers: tools/alarm_ladder.py on Virtual AGC b2608ca Luminary099 (code lines = definition A, 40,039):
  116 alarm calls from outside ALARM_AND_ABORT.agc (119 with 3 inside). By routine called: 68 / 7 / 8 / 10 / 22 / 1.
  By what happens next (hand-read, see Before publishing): carry on 58, ask the crew 14, restart 8, give up 34
  (10 POODOO + 22 CCSHOLE + 2 lamp-then-GOTOPOOH), fresh start 1 (1107), and 1 WHIMPER call that is the tail of
  POODOO's own SERVICER path, not a separate failure.
  Failure files 2,130 lines (5.3%), 2,485 with self-test (6.2%); scattered calls about 494 lines; total 6.6-7.4%.
Moved out per the outline: Safire and the abort switches, LETABORT, COMFAIL (post 8); Hamilton, P01, Apollo 14 (post 9);
1202 on the day (post 6); restart mechanism and the 131 checkpoints (post 5).
METHODS PAGE (moved out of the body 2026-12-04): the ten give-up places with the alarm table's words:
  1406 LLGE:1422 (ignition algorithm only); 607 CONIC:1738; 430 ORBITAL_INTEGRATION:331; 1302 INTERPRETER:2545;
  105 AOTMARK:50; 1204 WAITLIST:575; 1206 PINBALL:3181; 1501 PINBALL:2760; 1502 DISPLAY_INTERFACE:780;
  1210 IMU_MODE_SWITCHING:859 (the table gives 1210 one star; its other place, :840-842 MODABORT, restarts).
  The 22 CCSHOLE traps: 10 Executive, 5 display program, 3 interpreter, 2 jet logic, 1 timer interrupt, 1 IMU test.
  The 100-point "your team's time" exercise from the old draft (shares 93 / 3.6 / 0.7 / 1.0 / 0.2 / 0.8 / 0.3 / 0.9%).
EDITOR: links to other posts point at the current drafts: post 1 = 06-the-fourth-astronaut.md, post 4 =
15-every-bit-had-a-price.md, post 5 = 16-math-against-the-clock.md, post 6 = 04-program-alarm.md, post 8 =
13-the-only-way-home.md. Retarget them when the series is published.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca and linked to their lines; anything not from the code
names its source; "EDITOR" notes are for us and come out before publishing.
Frame (2026-12-05, branch series-frame-trial): blog/outlines/series-frame-2026-12-05.md. Spine = the fourth-astronaut
thread (what the computer decided, what it handed back); publisher arc in blog/reviews/series-framing-2026-12-05/publisher.md.
-->

<p class="track">The flight · 2 of 4</p>

> **Draft.** Code quotes come from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. How we counted is on the "How we measured" page.

![Still from the mission cartoon, phase 7, "The Eagle has landed": Sunday 20 July 1969, 4:17 PM EDT, mission elapsed time 102:45:40. The lunar module stands on the Moon. The command module computer (Comanche 055) is on relay, with P22 to search for Eagle on the next pass; the lunar module computer (Luminary 099) runs P68 to confirm the landing, P57 to align on the surface, then P00, idle.](img/stills/phase-07.png)

Eight tries. That was the limit the lunar module's landing guidance gave itself. To steer, the guidance had to work out how much time was left in the current phase of the descent, and it did that by guessing and correcting. The line that sets the limit names the man who chose it: `MASK BIT4 # KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1362](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1362)). Allan Klumpp worked out the descent guidance at MIT. <!-- EDITOR: Klumpp's role is cited to his report R-695 (Sources); check the link before publishing. -->

If the tries ran out before the descent engine was lit, the program gave up. Once the engine was burning, the same failure only lit a lamp and tried again two seconds later. The two answers sit two lines apart in the code:

```
1406POO		TC	POODOO
		OCT	01406
1406ALM		TC	ALARM
		OCT	01406
		TCF	RATESTOP
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1422-1426](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422-L1426)</small>

Both raise alarm 1406. The first, POODOO, abandons the landing program; the second carries on. The programmers' own table of alarms spells it out: "1406 IS A POODOO DURING THE IGNITION ALGORITHM / AND AN ALARM DURING THE ACTUAL GUIDANCE PHASE." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:990-991](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L987-L991)).

The comments don't give a reason. We read it this way. Before ignition, stopping costs nothing, and the crew and the ground have time to look. A computer that quits in the middle of a burn leaves the spacecraft without guidance low over the Moon. The same failure got opposite answers, depending only on whether the engine was lit. Neither answer turned the engine off.

## Decided months ahead

The programs were woven into rope memory months before launch, and nothing in the rope could be changed in flight ([The Fourth Astronaut](06-the-fourth-astronaut.md) shows how). Every failure the programmers could foresee needed its answer written in before the weaving, and each answer settled who decided next, the computer or the crew.

An *alarm* is a numbered code the computer stores while it lights the PROG warning lamp on the crew's display and keyboard; the crew can ask to see the stored codes. Every alarm goes through one small file, `ALARM_AND_ABORT.agc`, with 155 lines of code. Its routines carry the programmers' names for them: ALARM, PRIOLARM, BAILOUT, POODOO, CURTAINS, WHIMPER. The source doesn't say where the names came from.

Read through, the code gives five answers. From mildest to most drastic, the computer could:

1. note the failure and carry on;
2. show the alarm and wait for the crew to choose;
3. restart, dropping the work in progress and resuming it from saved checkpoints;
4. give up the program it was running, while still keeping track of where the spacecraft was;
5. clear its checkpoints and start fresh, with nothing to resume.

## Your call first

Before the code, try it yourself. For each of these failures, which the lunar module's computer was written to face, pick one of the five answers.

1. The landing radar's antenna is not in position for a reading.
2. A program asks for a timed task to run zero seconds from now.
3. Another timed task is asked for, and the list of timed tasks is full.
4. A square root is asked of a number a hair below zero, the kind of tiny negative that rounding leaves behind.
5. A square root is asked of −2.
6. A number grows too big for its space somewhere in the landing guidance, during the braking burn.
7. The star chosen for lining up the guidance platform can't be found in the telescope.
8. After a restart, the computer finds its saved checkpoints damaged.

<details>
<summary>What the program that flew did</summary>

1. **Carry on.** The navigation does without the radar this pass ([SERVICER.agc:786-787](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L786-L787)).
2. **Give up** (1204). Asking for "now" is usually a mistake in the program that asked ([WAITLIST.agc:574-576](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L574-L576)).
3. **Restart** (1203).
4. **Carry on.** The root comes back as zero.
5. **Give up** (1302).
6. **Carry on** (1410). No commands this pass, and the alarm is raised "non-abortively".
7. **Ask the crew.** The lamp lights (404), then the display flashes and offers to give up, go on without the star, or try another ([P51-P53.agc:1456-1463](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P51-P53.agc#L1456-L1463)).
8. **Start fresh** (1107), and leave the engine alone.

</details>

<!-- EDITOR: build as a small widget (outline §5): one row per failure, five buttons, reveal the answer and its code line. The fold-out list stands in until then. -->

## The ladder

We found 116 places in the lunar module's program that call one of the alarm routines, leaving out three calls inside the alarm file itself. The routine called doesn't settle what happens, so we read what each place does next. Sorted by what happens:

| What the computer does next | Places in the code |
|---|---|
| Carries on | 58 |
| Asks the crew | 14 |
| Restarts from checkpoints | 8 |
| Gives up the program, keeps navigating | 34 |
| Starts fresh | 1 |
| *The last step of giving up, called from inside it*[^whimper] | *1* |
| **All** | **116** |

<!-- EDITOR: outline asks for a figure here (a ladder, 58 vs the rest), static SVG from tools/alarm_ladder.py. Not built. -->

About half the places simply carry on.[^lamp] One of us sorted the places by hand; the methods page lists every place.

[^whimper]: When POODOO gives up while SERVICER is running, it leaves SERVICER "IN A GROUND STATE WHERE ... ONLY STATE-VECTOR DEPENDENT FUNCTIONS ... ARE MAINTAINED" ([SERVICER.agc:398-439](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L398-L439)). The last step of that path is a jump to WHIMPER, which performs the software restart. That jump is the odd "1" in the table; it is not a separate failure.

[^lamp]: Counted by routine instead, 68 calls go to the routines that only light the lamp, and in 58 of them the next instructions simply continue. Some of the others go on to flash a question to the crew, and two end the program.

## Carry on

The landing guidance checks for overflow on every pass. The computer does its arithmetic in fixed-size numbers (see [Every Bit Had a Price](15-every-bit-had-a-price.md)), and a value too big for its space spoils everything computed from it. Sent to the throttle or the steering, a spoiled number could change the thrust or turn the spacecraft at the worst moment. So when anything overflows in a pass, the program skips the two routines that send those commands. It raises alarm 1410, which a comment calls sounding "THE ALARM NON-ABORTIVELY". And it tells the steering to stop turning unless the crew is holding attitude themselves ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:814-828](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L814-L828)). The engine keeps its last good throttle setting until the next pass. The 1406 alarm jumps to this same code during a burn.

The square root gives way where it can. Asked for the root of a negative number, it first checks whether the number is only a hair below zero, and if so it answers zero: `ZEROANS CAF ZERO # FORCE ANSWER TO ZERO HERE.` A clearly negative number goes to the give-up routine with alarm 1302 ([INTERPRETER.agc:2535-2546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2535-L2546)).

Most of the 58 are plainer. When the landing radar's antenna is not in position for a reading, the navigation does without it, in the comment's words "LR NOT IN PROPER POS-ALARM-BYPASS UPDATE" ([SERVICER.agc:786-787](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L786-L787)).

## Ask the crew

When the computer asks, the crew sees the alarm code flashing on the display and has three keys' worth of choices: give up the program, proceed, or try again. The star that can't be found in the telescope, from the quiz, is one example: the crew can give up, go on without the star, or try another ([P51-P53.agc:1456-1463](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P51-P53.agc#L1456-L1463)). Fourteen places ask this way, half of them in the radar programs.

<details class="curious">
<summary>For the curious: two ways to ask</summary>

**1. Which places ask straight away?** Seven call PRIOLARM. Its header gives the calling rule: it shows the alarm "WITH 3 RETURNS TO THE USER FROM THE ASTRONAUT AT CALL LOC +1,+2,+3 AND ... AN IMMEDIATE RETURN TO THE USER AT CALL LOC +4." ([ALARM_AND_ABORT.agc, lines 106-107](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L106-L107)) So the three words after the call are the crew's three answers, and the fourth is where the program carries on at once, while the question waits on the display.

**2. What does a real call look like?** Here is the landing radar's, partway down, when its antenna has not moved to its second position:

```
POSALARM        CA      OCT523
                TC      BANKCALL
                CADR    PRIOLARM        # FLASH ALARM CODE
                TCF     GOTOPOOH        # TERMINATE
                TCF     +3              # PROCEED - TRY AGAIN
                TCF     ENDOFJOB        # V 32 E    TERMINATE R12
                TC      ENDOFJOB
```

<small>[SERVICER.agc, lines 1647-1653](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1647-L1653)</small>

`CA OCT523` loads the alarm code, 523, "LR ANTENNA DIDN'T ACHIEVE POSITION 2" in the alarm table ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 945](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L945)). The four words after the call are, in order: terminate (go to the idle program), proceed (`TCF +3`, which tests channel 33 again to see whether the antenna has arrived), the crew's Verb 32, which here ends the landing radar routine ("V 32 E TERMINATE R12", [line 1652](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1652)), and the immediate return, which ends this job. The crew's key later starts the matching word.

**3. Which light the lamp first?** Seven more light the lamp and then put up the same flashing question. The star that can't be found is one of them. The lamp routine keeps the codes for the crew to read: the first alarm goes into FAILREG and turns the light on, "TURN ALARM LIGHT ON FOR FIRST ALARM", the second into the next register, and any later one into the third ([ALARM_AND_ABORT.agc, lines 71-86](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L71-L86)). Those three registers are what the alarm display, Verb 05 Noun 09, shows.

**4. Where are they?** The landing radar's is the one above. Most of the other PRIOLARM calls are in the rendezvous radar programs, for example when the command module is more than 400 nautical miles away ([P20-P25.agc:294-296](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L294-L296)).

</details>

The hardest question the computer put to the crew, Verb 97, "perform engine fail procedure", belongs to [The Only Way Home](13-the-only-way-home.md).

## Start over

Eight places drop the work in progress and restart ([Math Against the Clock](16-math-against-the-clock.md) shows what a restart keeps). [Program Alarm](04-program-alarm.md) tells how two of these eight, alarms 1201 and 1202, went off during Apollo 11's landing.

Another is the list of timed tasks running out of room. The programmer's comment on that call reads `NO ROOM IN THE INN` ([WAITLIST.agc:348-349](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L348-L349)). A third is the jet autopilot still running when its next turn comes around ([P-AXIS_RCS_AUTOPILOT.agc:61-63](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P-AXIS_RCS_AUTOPILOT.agc#L61-L63)).

A restart is not allowed to change what the engine is doing. Where a software restart resets the computer's output lines, the comment says "DURING SOFTWARE RESTART, DO NOT DISTURB ... ENGINE ON, OFF AND ISS WARNING." ([FRESH_START_AND_RESTART.agc:437-438](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L437-L439)). When the hardware forces a restart, the code looks up a flag that records whether the engine should be on, and commands the engine to match it ([FRESH_START_AND_RESTART.agc:274-288](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L274-L288)).

## Give up the program, keep navigating

Some failures leave a program unable to go on without doing something wrong. In all, 34 places give up: ten through POODOO, two after lighting the lamp, and 22 traps. POODOO records the code, clears the restart checkpoints and drops the computer back to its idle program. Before it does, it asks whether SERVICER is running, in the comment's words "IS SERVICER CURRENTLY IN OPERATION?" ([ALARM_AND_ABORT.agc:170-182](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L170-L182)).

SERVICER is the job that measures the spacecraft's motion and keeps its position and velocity up to date. POODOO unhooks it from the guidance but leaves it tracking position ([SERVICER.agc:398-439](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L398-L439)).

Giving up does not touch the engine either. If POODOO struck mid-burn, the engine would keep firing with no guidance behind it.

The same kind of failure can get different answers in different places: in the quiz, a full list of timed tasks makes the computer restart (1203), while a program asking for a task to run zero or fewer seconds from now, usually a sign of a mistake in that program, is given up (1204).

<details class="curious">
<summary>For the curious: one alarm number, two answers</summary>

**1. What is alarm 1210?** "TWO PROGRAMS USING DEVICE AT SAME TIME" ([alarm table, line 983](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L983)).

**2. How does a program wait for a device?** The guidance platform, the optics and the radar each have one word, MODECADR, IMUCADR and its neighbours ([ERASABLE_ASSIGNMENTS.agc, lines 724-727](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L724-L727)). A program that has started the device on some operation calls STALL to wait for it:

```
STALL           INHINT
                TS      RUPTREG2        # SAVE DEVICE INDEX.
                INDEX   A               # SEE IF OPERATION COMPLETE.
                CCS     MODECADR
                TCF     MODABORT        # ALLOWABLE STATES ARE +0, -1, AND -0.
                TCF     MODESLP         # OPERATION INCOMPLETE.
                TCF     MODEGOOD        # COMPLETE AND GOOD IF = -1.

MG2             INDEX   RUPTREG2        # COMPLETE AND FAILED IF -0.  RESET TO +0.
                TS      MODECADR        # RETURN TO CALLER.
                TCF     MODEEXIT

MODEGOOD        CCS     A               # MAKE SURE INITIAL STATE -1.
                TCF     MODABORT

                INCR    BUF2            # IF SO, INCREMENT RETURN ADDRESS AND
                TCF     MG2             # RETURN IMMEDIATELY, SETTING CADR = +0.

MODESLP         TC      MAKECADR        # CALL FROM SWITCHABLE FIXED ONLY.
                INDEX   RUPTREG2
                TS      MODECADR
                TCF     JOBSLEEP

MODABORT        DXCH    BUF2
                TC      BAILOUT1        # TWO PROGRAMS USING THE SAME DEVICE.
                OCT     1210
```

<small>[IMU_MODE_SWITCHING_ROUTINES.agc, lines 817-842](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L817-L842)</small>

`CCS MODECADR` reads the device's word four ways, and all four are used:

- **Positive:** another program's wake-up address is already stored there, so two programs are waiting on one device. That goes to MODABORT, `TC BAILOUT1`, `OCT 1210`: a restart.
- **+0:** the operation is still going. MODESLP stores this caller's address and puts it to sleep.
- **Negative:** finished. MODEGOOD checks that the word was exactly −1, "COMPLETE AND GOOD IF = -1": CCS of −1 leaves 0, and the second `CCS A` on 0 skips to `INCR BUF2`, the good return. Any other negative number goes to MODABORT.
- **−0:** finished and failed. MG2 sets the word back to +0 and returns.

**3. And the other answer?** The attitude-maneuver routine has only one user at a time. A second caller gets `TC POODOO` and `OCT 1210` ([IMU_MODE_SWITCHING_ROUTINES.agc, lines 855-860](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L855-L860)), so the program is given up. The same number had two answers: a restart in one place, giving up in the other.

</details>

The 22 traps are for things that cannot happen. They fill branches of the code that the programmer knew could never run. In the jet-firing logic one author filled such a branch with a trap and wrote down why it could not be reached: `TC CCSHOLE # CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.` ([TJET_LAW.agc:364](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TJET_LAW.agc#L361-L365)). If a trap ever fired, it raised alarm 1103, "UNUSED CCS BRANCH EXECUTED" ([alarm table, line 969](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L969)), and gave up the same way POODOO does ([ALARM_AND_ABORT.agc:183-186](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L183-L186)).

<details class="curious">
<summary>For the curious: why a program has branches that never run</summary>

**1. What makes the branches?** The computer's decision instruction, CCS ("count, compare and skip"). It tests a number and goes one of four ways, and it also leaves a counted-down copy in the accumulator, A:

| The number tested | A gets | The computer runs |
|---|---|---|
| positive | the number minus 1 | the next word |
| +0 | +0 | the word after that (skips 1) |
| negative | its size minus 1 | skips 2 |
| −0 | +0 | skips 3 |

**2. Why are there two zeros?** The computer stored negative numbers in *ones' complement*: to negate a number, flip every bit. In a 15-bit word, written in octal:

+5 = 000 000 000 000 101 = 00005  
−5 = 111 111 111 111 010 = 77772

Flipping zero gives 77777, "minus zero", and adding 5 to −5 lands there too: 77772 + 00005 = 77777. So every test has to say what both zeros mean.

**3. What do the impossible branches look like?** Here is one from the Executive, testing NEWJOB:

```
SPECTEST        CCS     NEWJOB          # SEE IF ANY ACTIVE JOBS WAITING (RARE).
                TCF     SETLOC          # MUST BE AWAKENED BUT UNCHANGED JOB.
                TC      CCSHOLE
                TC      CCSHOLE
                TS      NEWJOB          # +0 SHOWS ACTIVE JOB ALREADY SET.
```

<small>[EXECUTIVE.agc, lines 185-189](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L185-L189)</small>

A positive NEWJOB goes to SETLOC; −0 skips three words to `TS NEWJOB`. The +0 and negative branches are traps, `TC CCSHOLE`, which raise alarm 1103 if they ever run.

**4. Does an impossible branch always hold a trap?** No. A few lines earlier, in the search for a free core set, the +0 slot holds a number instead of an instruction, the count the loop starts from ([Math Against the Clock](16-math-against-the-clock.md) shows it). Memory was too short to waste the word.

**5. Where are the 22 traps?** Ten of them sit in the Executive, the part of the program that decides which job runs next.

</details>

## Start fresh

The deepest fall is a restart that cannot trust its own checkpoints. If one was damaged, by a memory fault or by a restart that struck while it was being written, resuming from it would mean acting on garbage. So every checkpoint is kept twice, once as itself and once with every bit flipped, and after each restart the two copies are compared. If any pair disagrees, the code raises alarm 1107 and goes to the fresh start ([FRESH_START_AND_RESTART.agc:299-308](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L299-L308), [:356-359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L356-L359)). The alarm table's entry for 1107 reads "PHASE TABLE FAILURE.  ASSUME ... ERASABLE MEMORY IS SUSPECT." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:973-974](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L973-L974)).

A fresh start clears every checkpoint, so no job will resume. It resets the autopilot and the jets and puts the program flags back to their starting values, except a few it is told to keep. One of those is whether the lunar module is on the surface: `CA SURFFBIT # DO NOT ALTER SURFFLAG ON FRESH START.` ([FRESH_START_AND_RESTART.agc:158-184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L158-L184)).

A fresh start has two doors. The upper one switches the engine off, and only a crewman can open it. Every automatic route goes through the lower door, which leaves the engine alone. There is one odd catch: the fresh start also clears the flag that records whether the engine should be on, so a second hardware restart soon after would switch a burning engine off.

<details class="curious">
<summary>For the curious: follow a fresh start mid-burn</summary>

Say the descent engine is burning when a restart finds a damaged checkpoint and raises alarm 1107.

**1. What does the full fresh start do to the engine?** Its first lines switch the engine off ([FRESH_START_AND_RESTART.agc:74](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L74-L78)). That is the upper door.

**2. Which door does an automatic fresh start use?** The lower one, `DOFSTRT1`, which starts a few lines below the engine-off line. The 1107 path jumps straight to it ([:356-359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L356-L359)), and the branch that chooses the entrance for the other automatic routes says why:

```
NONAVKEY        TC      Q

                TC      STARTSUB
                TCF     DOFSTART
 +3             TC      STARTSUB
                TCF     DOFSTRT1        # DO FRESH START BUT DON'T TOUCH ENGINE
```

<small>[FRESH_START_AND_RESTART.agc:387-392](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L387-L392)</small>

**3. Who can open the other door?** We looked for every way into it. There are two, and a crewman starts both. One is Verb 36, the crew's fresh-start command ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:1036](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1036)). The other is a restart during which a crewman is holding the MARK REJECT key and pressing ERROR RESET ([FRESH_START_AND_RESTART.agc:376-385](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L376-L385)). So in our case the engine keeps burning.

**4. What happens to the "engine should be on" flag?** It lives in one of the flag words a fresh start resets to zero ([FLAGWORD_ASSIGNMENTS.agc:657](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FLAGWORD_ASSIGNMENTS.agc#L657); [FRESH_START_AND_RESTART.agc:611-618](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L611-L618)). The engine is burning, but the flag now says it should be off.

**5. What if the hardware forces another restart?** That restart reads the cleared flag and commands the engine to match it: off ([FRESH_START_AND_RESTART.agc:274-288](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L274-L288)). We found this only on a second reading, and found no comment on whether it was intended.

</details>

## How much of the program is for failure?

We counted *code lines*, lines that are not blank and not only a comment, over the whole lunar module program. About one line in fifteen (roughly 7%) is there for failure. It is a rough figure.

<details class="method">
<summary>How we counted: the failure code, file by file</summary>

**1. How big is the program?** 40,039 code lines.

**2. Which files are all about failure?** About 2,500 lines: the alarm routines, the restart machinery, the abort programs, the jet monitor, the feed to the backup computer and the self-test.

| Files | Code lines | Share of the program |
|---|---|---|
| ALARM_AND_ABORT (the alarm routines) | 155 | 0.4% |
| FRESH_START_AND_RESTART (also holds the program-change verb, V37) | 885 | 2.2% |
| RESTART_TABLES, RESTARTS_ROUTINE, PHASE_TABLE_MAINTENANCE | 555 | 1.4% |
| P70-P71 (the abort programs) | 319 | 0.8% |
| RCS_FAILURE_MONITOR | 78 | 0.2% |
| AGS_INITIALIZATION (feeding the backup computer) | 138 | 0.3% |
| **Subtotal** | **2,130** | **5.3%** |
| AGC_BLOCK_TWO_SELF-CHECK (the self-test) | 355 | 0.9% |
| **With the self-test** | **2,485** | **6.2%** |

**3. What about failure code in the other files?** The checkpoint calls and alarm calls scattered through every other file add roughly 500 more: 131 checkpoint calls (counted in [Math Against the Clock](16-math-against-the-clock.md)) and 116 alarm calls, about two lines each, about 494 lines. That makes 6.6% without the self-test and 7.4% with it, about one line in fifteen.

**4. Why only a rough figure?** The 494 is an estimate, and a few of those calls sit inside the files above. One file in our list also holds unrelated code (the program-change verb in FRESH_START_AND_RESTART). And many checks sit inside the main path, such as SERVICER's own engine-thrust check, which we did not pull out.

</details>

## A hole they wrote down

The lunar module steered with sixteen small thrusters. The jet monitor's own header explains what happened when one failed: "THE CREW IS WARNED OF JET FAILURES BY LAMPS LIT BY THE GRUMMAN FAILURE-DETECTION CIRCUITRY; THEY MAY RESPOND BY OPERATING SWITCHES WHICH ISOLATE PAIRS OF JETS FROM THE PROPELLANT TANKS" ([RCS_FAILURE_MONITOR.agc:39-41](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L39-L41)). Every 480 milliseconds, about twice a second, this small routine read those switches and told the autopilot which jets it could still use. If it missed a change, the autopilot would keep firing a jet that had been shut off, or stop using one that worked. Its author, named in the header as J. S. Miller, found one way that could happen and wrote it into the comment:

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

<small>[RCS_FAILURE_MONITOR.agc:48-56](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L48-L56) (author: [line 35](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L35); every 480 ms: [line 39](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L39))</small>

The hole needs a restart at exactly the wrong instant while a crewman flips a jet switch and flips it back within half a second. The autopilot would then hold the wrong list of usable jets. The author judged the combination "QUITE REMOTE, BUT NOT IMPOSSIBLE", and impossible if the crew left half a second or more between switch movements. Miller left it open and wrote down the cure: reverse the switch and put it back, slowly.

The comment stayed in the lunar module program through Apollo 17.[^rcs] Whether the hole itself was ever closed in the code, we did not check.

[^rcs]: We found the paragraph word for word in the later lunar module listings typed from printouts, Luminary 116, 131 and 210, so it flew on Apollo 12, 13 and 15 to 17. Apollo 14's program, Luminary 178, survives only as a reconstruction, which has it too but cannot vouch for a comment.

## The engine

No automatic answer to a failure, from the lamp to the fresh start, commands a burning engine off at that moment. Work can be thrown away and programs abandoned while the engine keeps doing what it was doing. The one exception we found is the delayed case above, a second hardware restart after a fresh start mid-burn.

When the guidance's time-to-go failed mid-burn, the program lit a lamp, left the throttle where it was and tried again two seconds later. The engine kept burning, and the hand that could stop it was in the cabin.

---

**Next:** [The Only Way Home](13-the-only-way-home.md)\
Two weak pushes in a row from the only engine off the Moon, and the computer stops steering and flashes a question to the crew.

## Before publishing

- [x] 2026-12-05 text-dump pass: "Start fresh" cut to the two doors and the catch with a five-step fold; the repeated 1406 lamp sentence and the phase-table sentence cut; 1210, ask-the-crew routes, CCS traps into stepped folds; WHIMPER, the 68/58 split and the RCS listings into footnotes; failure-share figure first, its files and caveats into the fold.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: paragraph 2 gives the plain answer before the code (announcing sentence cut); quiz items 1-3 (answered by the opening and by Program Alarm) replaced with the landing-radar bypass (carry on), a task asked for zero seconds from now (1204, give up, WAITLIST 574-576) and a full task list (1203, restart); RCS-comment claim scoped to the typed listings 116, 131 and 210 (Apollo 12, 13, 15-17), 178 named as a reconstruction that cannot vouch for a comment; restart definitions cut to a link to Math Against the Clock; give-up breakdown given once; "crew's decision" said once (the closing image), cut from the give-up and engine paragraphs; failure-share section moved above "A hole they wrote down"; closer no longer echoes the "Eight tries" opening; footer replaced with a jargon-free hook from the middle of The Only Way Home (DVMON's two weak passes and the flashing question); Miller and half-second sentences clarified. Phase-7 caption: flag already removed by the figures fixer. Rejected: none.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post07-carry-on-2026-12-04.md): 8 corrections; a tense slip, a dangling modifier, a citation order that contradicted its sentence, "the monitor" named before it was introduced, one British "round", a term used before its definition, a missing period.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post07-carry-on-2026-12-04.md): split the long ladder and give-up sentences, stated the 34 give-ups up front, cut the pseudo-cleft, "worth a closer look" and the closing testing moral, led the engine section with its finding.
- [x] Counts re-run on Virtual AGC b2608ca with `tools/alarm_ladder.py` (definition A): 116 alarm calls (119 with the 3 inside the alarm file); by routine 68 / 7 / 8 / 10 / 22 / 1; failure files 2,130 (5.3%) and 2,485 with self-test (6.2%), scattered about 494 lines, total 6.6-7.4%. Expert reviewer re-ran the tool independently, same numbers.
- [x] Ladder by behavior (2026-12-04 review): of the 68 lamp-only calls, 7 then flash V05N09 and wait for the crew (P32-P35:227 and :532, P34-P35:259, P51-P53:663, :1456, :2154, BURN, BABY, BURN:889); 2 go to GOTOPOOH (P51-P53:2323, IMU_MODE_SWITCHING_ROUTINES:928); 1 is PTBAD (1107); 58 continue. WHIMPER's one outside caller is SERVIDLE (SERVICER.agc:435), reached only from POODOO's SERVICER branch (ALARM_AND_ABORT.agc:179-182).
- [ ] A second reader repeats the 58 "carry on" reading (one reader so far; expert spot-checked CURTAINS, P51-P53:766, :1486).
- [x] Alarm table counted by hand from ASSEMBLY_AND_OPERATION_INFORMATION.agc:911-1021: 86 distinct codes; 60 unmarked, 8 one star, 10 two stars, 8 P.
- [x] Every way into DOFSTART checked: Verb 36 (falls through to :74) and LIGHTSET's MARK REJECT + ERROR RESET branch (:376-390). Automatic routes (:240, :247, :359) enter at NONAVKEY +3 / DOFSTRT1.
- [x] Fresh start keeps REFSMFLG, SURFFLAG, CMOONFLG, LMOONFLG, APSFLAG (:158-182) and loads the rest of STATE from SWINIT (:611-618; SWINIT+5 = 0 clears FLAGWRD5 = STATE+5, which holds ENGONFLG, FLAGWORD_ASSIGNMENTS.agc:615, :657). A later hardware restart then takes the engine-off branch (:277-287). The "wipe its working memory" wording is gone.
- [x] Software restarts leave the engine bits alone (STARTSB2, :437-439); hardware restarts re-command the engine to match ENGONFLG (:274-288).
- [x] RCS comment checked against Luminary 116, 131, 178 and 210 (also in 069, which is earlier). The warning-lamp and isolation-switch claims now cite the monitor's own header (:39-41) instead of a website.
- [x] 1406POO and 1406ALM are two lines apart (:1422, :1424); the old "four lines" is gone.
- [ ] Klumpp's role: confirm R-695 (Sources) names him as the designer of the descent guidance, and check the link.
- [ ] Ladder figure (outline §5): static SVG, five answers with counts. Not built.
- [ ] Quiz widget (outline §5): not built; the list and fold-out answers stand in.
- [ ] Owner call: title. The publisher review says "Carry On" doesn't tell a reader from search that this is Apollo; suggested "Don't Touch the Engine: How Apollo 11's Computer Was Told to Fail" or "The Same Failure, Two Opposite Answers".
- [ ] Owner call: the closing engine paragraph, now qualified to "at that moment" with the ENGONFLG case stated. Planned cut-offs at the end of a burn are not failure answers and are not covered.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): dek is now the frame question; "Part 7 of 12" dropped; phase-07 still added under the draft note; the decided-vs-handed-back thread named in "Decided months ahead" and the 1406 turn; the old "After Eagle landed" hand-off cut (post 8 owns the abort switches) and replaced by an answer paragraph and a Next footer.
- [x] 2026-12-05 three-track pass: opening ("Eight tries", the KLUMPP comment) kept; closing ladder recap (58 / 14 / the rest) cut, ending now returns to Klumpp's eight tries as an image of the lamp, the held throttle and the crew's hand; "belongs to the next post" now links The Only Way Home; teaser hooks on LETABORT and COMFAIL's 31 instructions.
- [x] 2026-12-05 technical folds: PRIOLARM fold shows its calling rule (ALARM_AND_ABORT 106-107) and the landing radar's call with its four return words (SERVICER 1647-1653), plus FAILREG's three alarm registers; 1210 fold shows STALL's four-way CCS on MODECADR (IMU_MODE_SWITCHING_ROUTINES 817-842) and the POODOO answer (855-860), alarm-table line 983 (was 981); CCS fold gives the four cases with what A gets, ones' complement worked in octal (-5 = 77772, -0 = 77777), the SPECTEST traps (EXECUTIVE 185-189); 1103 line 969 (was 967); failure-share fold relabelled 'How we counted'; fresh-start listing re-tabbed at 8.
- [ ] Retarget the links to other posts when the series is published (see the note at the top).

## Sources

- How we measured: [methods for this post](methods/07-carry-on.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Luminary 099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), including its alarm table, "ALARM CODES FOR LUMINARY" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:905-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L905-L1030)); Luminary 116, 131, 178 and 210 (same collection) for the RCS comment's later history.
- A. R. Klumpp, [*Apollo Lunar Descent Guidance*](https://www.ibiblio.org/apollo/Documents/R-695.pdf), MIT Charles Stark Draper Laboratory report R-695, 1971. <!-- EDITOR: URL not yet opened. -->
- Our count: `tools/alarm_ladder.py` (add `--sites` to list every alarm call), run on the Luminary099 files at b2608ca.
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md) (rope memory), [Every Bit Had a Price](15-every-bit-had-a-price.md) (fixed-point numbers), [Math Against the Clock](16-math-against-the-clock.md) (jobs, restarts, checkpoints, the two-second beat), [Program Alarm](04-program-alarm.md) (1201 and 1202 on the day), [The Only Way Home](13-the-only-way-home.md) (abort switches, Verb 97, the ascent engine).
