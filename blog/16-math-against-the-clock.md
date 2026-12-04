---
title: "Math Against the Clock"
subtitle: "Apollo 11's lunar module computer flew on a two-second beat, and some of its math needed four. Its programmers priced every calculation in seconds, cut it into slices, and planned how to throw work away when the slices ran out."
---

<!--
DRAFT for gitgalaxy.io: series post 5 of 12 (Part 2, "The landing"), file 16. Planning copy, kept in the repo.
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 5. Math Against the Clock", with the owner's edits of
2026-12-03 evening (the 2 s vs 4 s question up front). Drafted 2026-12-04 from blog/03-math-in-slices.md (old post 5)
and the timing half of math-against-the-clock.md (old post 4). First draft; not yet reviewed.
Owns (one home per fact): the conic price list (Kepler, Lambert, time-theta, time-radius, apsides); the twenty-pass caps
and Lambert's five-pass cap under SERVICER; KEPLOOP's bracket and POOR BUT VALID GUESS; the Executive and the priority
rule; Waitlist and READACCS; the interpreter's yield point; the conic one-job-at-a-time rule; core sets (8 LM / 7 CM)
and the stale "SEVEN SETS" comment; VAC areas (5, 220 words); what 1201 and 1202 mean; the restart mechanism;
the 131 checkpoint calls; the timetable vs priority comparison (condensed).
Links out (about four in the body): Every Bit Had a Price (fixed point, POLY); A Computer Inside the Computer (the
interpreter); Program Alarm (1202 on the day, Noun 68, the descent job list, the 13% drain); Carry On (the alarm
ladder, CCSHOLE, what a fresh start does).
EDITOR: links to other posts point at the current drafts: post 2 = 09-computer-inside.md, post 4 =
15-every-bit-had-a-price.md (being drafted in parallel), post 6 = 04-program-alarm.md, post 7 = 12-carry-on.md.
Retarget them when the series is published. Posts 6 and 7 still link to 03-math-in-slices.md for this post.
Checkpoint count rule (methods page): TC call sites of PHASCHNG (120) + 2PHSCHNG (10) + PHSCHNGA (1), comments
excluded = 131 in 21 files of Luminary 099 (140 with the 9 TC FASTCHNG in the landing guidance). Comanche 055 on the
same rule: 109 + 29 + 0 = 138. Source: blog/outlines/numbers-rerun-2026-12-03.md; recounted 2026-12-04 (119 found by
a strict pattern + the one written "-2  TC PHASCHNG" at LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:857).
Arithmetic (methods page): Lambert worst case .105 + 20 x .205 + .069 = 4.274 s; with five passes 1.199 s.
Kepler worst case .061 + 20 x .083 + .065 = 1.786 s.
METHODS PAGE (moved out of the body): the emulator assumptions table from draft 03 section 8; the three-design table
(Powered descent / Apollo 11 drain / Overload x As flown / Boxcar / Variable SERVICER) and its caveats; the full
emulator data table (Coasting / Powered descent / Overload).
EDITOR, "Beat the clock" panel (spec, not built). It extends the existing emulator (../emulator/index.html, card
"The orbit solve, one slice at a time"), which already shows the KEPLOOP bracket, an iteration counter "n / 20",
slices so far, the guess toggle (last answer / poor but valid) and the 28-bit vs float64 switch. Add:
  1. A two-second bar under the card that fills with the solve's priced cost as it runs: .061 s at the start, .083 s
     per pass, .065 s at the end (CONIC_SUBROUTINES.agc:95-96), with the 2 s beat marked and a ghost marker at 1.79 s
     (twenty passes, the cap set at :612-615).
  2. A Lambert mode: .105 + .205/pass + .069 (:192-193), cap 20 or 5 by a "navigation loop on" switch
     (ORBITAL_INTEGRATION.agc:866-874), marker at 4.27 s (20) and 1.20 s (5). When the cap runs out, show SUFFCHEK's
     verdict (good enough / no solution, CONIC_SUBROUTINES.agc:1536-1546).
  3. The source line beside each step (KEPLOOP :711, XMAX :744, XMIN :764, BRNCHCTR :779), highlighted as it runs.
  4. Clock time vs computing time side by side (the "pieces per solve" data already exist as kS).
  The 28-bit option is where post 4's "Pick your scale" links in. One interactive, two zoom levels: one solve, and
  the whole processor.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca (Luminary 099 unless marked) and linked to their
lines; checked with tools/check_quotes.py. "##" lines are never quoted. "EDITOR" notes come out before publishing.
-->

> **Draft.** Part 5 of 12. Code quotes come from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines; one is from Comanche 055, the command module's program, and says so. Mission times are from the Apollo 11 Mission Report, in US Eastern time. Numbers from our emulator are model output and are labelled.

Lambert's problem asks what velocity will carry a spacecraft from here to there in a given time. It is how a lunar module plans the burn that brings it back up to the command module. The routine that solves it in Apollo 11's lunar module carries its own price tag, and a promise about how many tries it will ever need:

```
# GUESS OF THE INDEPENDENT VARIABLE, COGA.                                 THE AGC COMPUTATION TIME IS APPROXIMATE-
# LY .105 SECONDS FOR INITIALIZATION, .069 SECONDS FOR FINAL COMPUTATIONS, PLUS .205 SECONDS FOR EACH ITERATION.
...
#			*		*		TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS.
```

<small>[CONIC_SUBROUTINES.agc:192-193](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L191-L193) and [:226](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L223-L226)</small>

A mathematician's guarantee sits a few lines below a stopwatch. Twenty tries at .205 seconds, plus the setup and the finish, come to about 4.3 seconds. The same computer had to fly the spacecraft, and in powered flight its navigation ran on a beat of two seconds. So one calculation could need twice the length of the beat it had to share. The programmers made it fit. They priced every long calculation in seconds and capped its tries, and the computer ran the work in slices, in the gaps between more urgent jobs. When the gaps ran out, the computer threw work away on purpose. Those are the alarms 1201 and 1202.

## The price list

Lambert is not alone. Every routine in the section of the program that handles orbits, the conic subroutines, states what it costs. Kepler's routine, which predicts where a spacecraft will be after a given time, gives three numbers: "APPROXIMATELY .061 SECONDS FOR INITIALIZATION, .065 SECONDS FOR THE / FINAL COMPUTATIONS, PLUS .083 SECONDS FOR EACH ITERATION." The sentence before it says the number of tries depends on the first guess, which it names "XKFPNEW" [sic]; the variable is XKEPNEW ([CONIC_SUBROUTINES.agc:94-96](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L94-L96), [:113](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L113)).

| Routine | What it answers | Price in the comment |
|---|---|---|
| Kepler | Where will the spacecraft be after this much time? | .061 s + .083 s per try + .065 s |
| Lambert | What velocity gets me there in this much time? | .105 s + .205 s per try + .069 s |
| Time-theta | How long to travel this far round the orbit? | .292 s |
| Time-radius | How long to reach this distance from the centre? | .363 s |
| Apsides | How high and how low does this orbit go? | .103 s |

<small>[Kepler :95-96](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L95-L96); [Lambert :192-193](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L192-L193); [time-theta :311](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L311); [time-radius :420](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L420); [apsides :537](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L537)</small>

<!-- EDITOR: figure here, a "receipt" (static SVG): one bar per routine at its fixed price, Kepler and Lambert drawn at 1 try and at 20 tries, against a two-second line. -->

Every price says "approximately". These are estimates written for other programmers, who needed to know whether an answer would be ready before a burn, or before the crew wanted it on the display. How the numbers themselves were stored, with no decimal point in the hardware, is the subject of [Every Bit Had a Price](15-every-bit-had-a-price.md). This post is about the seconds.

## A clock that never waits

Two kinds of work shared the processor. The first came from the clock. A *task* was a few instructions the computer had promised to run at a set time. A hardware timer kept the list, called the *Waitlist*. When a task fell due, the timer raised an *interrupt*: the hardware stopped whatever was running, ran the task, and went back. Tasks had to be short, because nothing else ran while one did.

The most important task in powered flight was READACCS. It read the accelerometers, then handed the real work on and booked itself again two seconds later:

> `CA PRIO20` / `TC FINDVAC` / `2CADR SERVICER # SET UP SERVICER JOB` ([SERVICER.agc:106-109](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106-L109))
>
> `CA 2SECS # WAIT TWO SECONDS FOR READACCS` ([SERVICER.agc:82](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L80-L83))

SERVICER, the work it hands on, is the second kind: a *job*. It was the navigation and guidance of powered flight. Each pass took the accelerometer reading, worked out where the spacecraft was and how fast it was moving, and computed the next steering and throttle commands. A job could run for a long time and could be paused.

The timing was fussy. READACCS even nudges its own timer so that one of the autopilot's interrupts falls "APPROXIMATELY 70 MILLISECONDS" after it, clear of other timed work ([SERVICER.agc:88-97](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L88-L97)).

Nothing in READACCS asks whether the last SERVICER has finished. We read the task from top to bottom. It reads the accelerometers, starts a new SERVICER, and books itself again two seconds on ([SERVICER.agc:146-147](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L146-L147) goes back to the booking at line 82). It stops only when the program lowers the flag that says navigation is wanted ([:115-118](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L115-L118)). If a pass of SERVICER ever took longer than two seconds of the time it was given, the next one would start anyway, and every alarm in this story grows from that.

## Taking turns by rank

Jobs took turns under a part of the program called the *Executive*. Every job had a *priority*, a number, and the Executive always ran the highest-priority job that was ready. A new job took the processor only if it ranked strictly higher than the one running. When a new job arrives, the Executive compares its priority with the highest one already active, to see whether a flag called NEWJOB "SHOULD BE SET TO SIGNAL A SWITCH." ([EXECUTIVE.agc:197-203](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L197-L203)). If the newcomer ranks equal or lower, the flag is left alone. The flag is a signal and nothing more. The running job is not stopped. It changes places when it next looks at the flag, or when it ends.

Don Eyles, who wrote much of the landing software, describes the effect: "This system gave the illusion that jobs ran simultaneously, although of course they merely took turns."

Navigation was the biggest job in the landing, so it was ranked low and got whatever time the short jobs left. A few of the ranks, highest first:

| Priority | Job | Source |
|---|---|---|
| 32 | Reading the landing radar | `CA PRIO32 # LR READ OK SET JOB TO DO IT` ([SERVICER.agc:690](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L690)) |
| 30 | Handling the crew's keystrokes | `CHRPRIO OCT 30000 # EXEC PRIORITY OF CHARIN` ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428)) |
| 21 | Sending gyro corrections | `CA PRIO21 # PRIO GREATER THAN SERVICER` ([IMU_COMPENSATION_PACKAGE.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_COMPENSATION_PACKAGE.agc#L111)) |
| 20 | SERVICER, navigation and guidance | [SERVICER.agc:106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106-L109) |
| 7 | Orbit figures for the crew's display | `CAF PRIO7 # LESS THAN LAMBERT` ([R30.agc:275](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L275)) |

<!-- EDITOR: figure here, the priority ladder (static SVG): 32, 30, 21, 20, 7, with Waitlist tasks drawn above every job. Do not add the full descent job list; Program Alarm owns it. -->

The orbit job's comment ranks it against other math: "LESS THAN LAMBERT". Displays and keystrokes sat above flying the spacecraft. That ordering matters on landing day, and [Program Alarm](04-program-alarm.md) tells how.

## Math in slices

So far the beat is two seconds and a Lambert solve can take four. The answer is that a long solve never had to fit inside one beat. It ran at low priority in whatever time the higher jobs left, a slice here and a slice there, and picked up where it stopped.

What made that possible was the *interpreter*. Most of the orbit math was not written in the computer's own instructions. It was written in a compact made-up language for vectors and matrices, and a program called the interpreter read it one instruction at a time and carried each one out ([A Computer Inside the Computer](09-computer-inside.md) explains why). Before it fetches each new instruction, the interpreter looks at the flag:

```
		CCS	NEWJOB			# SEE IF A JOB OF HIGHER PRIORITY IS
		TCF	CHANG2			# PRESENT, AND IF SO, CHANGE JOBS.
```

<small>[INTERPRETER.agc:92-93](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L87-L93)</small>

If a higher-ranked job is waiting, change jobs; if not, carry on to the next instruction. A Kepler or Lambert solve could therefore be paused between any two vector operations, halfway through a try, and resumed later with its state intact. The pausing is cooperative. The code checks a flag; the hardware does not force the job off.

Code written in the machine's own instructions gets no such check for free; a long stretch of it has to look at NEWJOB itself. Outside the Executive and the interpreter, Luminary does that in only a few places. One is in R30, the orbit display program, with a typo in the comment: `CCS NEWJOB # WITHOLD V16 N44 UNTIL FIRST ORBIT CALC` [sic] ([R30.agc:281](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L281-L284)). Another is in the rendezvous radar program ([P20-P25.agc:2720](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L2720-L2721)).

<!-- EDITOR: "only a few places" rests on a raw grep for CCS NEWJOB outside EXECUTIVE.agc and INTERPRETER.agc; put the count and its rule on the methods page before publishing, or keep the vague wording. -->

### Inside one slice

Kepler's equation has no formula that gives the answer directly, so the computer searches for it. The unknown is a single number, which the code calls x, and it works the same for circles, ellipses and hyperbolas. Each pass of the loop, which starts at `KEPLOOP DLOAD DSQ` ([CONIC_SUBROUTINES.agc:711](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L711)), turns the current x into a flight time with a short power series, compares it with the time wanted, and moves one side of a bracket inward: "MOVE MAX BOUND IN" or "MOVE MIN BOUND IN" ([:744](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L744), [:764](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L764)). It stops when the time is close enough. Every pass is a string of interpreter instructions, so every pass can be cut.

The budget had two rules. The first was the guess. The header says the number of tries, and so the speed, depends on how good the starting x is; a guess that broke its rules was reset "BY KEPLER TO A POOR BUT VALID GUESS." ([CONIC_SUBROUTINES.agc:117-118](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L115-L118)). The second was a cap. Kepler loads its own counter with twenty as it starts ([:612-615](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L612-L615)), and each pass counts it down; at zero the search takes what it has ([:779-783](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L779-L783)). Twenty passes at the comment's prices come to about 1.8 seconds. Without the cap, a search that kept missing could keep a waiting program waiting with no limit at all.

Lambert's cap is set by its caller, and in the lunar module's program the one route into Lambert we found sets it in a way that surprised us:

```
SETITCTR	SSP	BOFF		# SET ITERCTR FOR LAMBERT CALLS.  THIS
			ITERCTR		# CODING BELONGS IN INITVEL AND IS HERE
			20D		# FOR PURPOSES OF A ONE-MODULE
			AVEGFLAG	# REMANUFACTURE ONLY.  CODING SHOULD
			LAMBERT		# BE MOVED BACK TO INITVEL FOR LUMINARY 1B
		SSP	GOTO
			ITERCTR
			5
			LAMBERT
```

<small>[ORBITAL_INTEGRATION.agc:866-874](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L866-L874)</small>

The counter is set to twenty. Then the code tests AVEGFLAG, the flag that says SERVICER's two-second navigation is wanted ([FLAGWORD_ASSIGNMENTS.agc:813](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FLAGWORD_ASSIGNMENTS.agc#L812-L813)). If the flag is off, Lambert runs with twenty tries. If it is on, the counter is cut to five first. Five tries cost about 1.2 seconds instead of 4.3. The comment says nothing about why. Our reading is that it is the price list put to work: with the beat running, Lambert gets a budget that fits inside it. What it does say is that the lines were a stopgap, placed here so that only one module of the rope memory had to be remade, and due to move "BACK TO INITVEL FOR LUMINARY 1B" ([:870](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L866-L870)).

When the tries run out, Lambert does not loop on. It checks whether its last answer is close enough, and if not it sets a switch that tells the caller there is no solution ([CONIC_SUBROUTINES.agc:1536-1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1536-L1546)). The caller decides what to do. We know of no record of a flight solve that used all twenty, so the 4.3 seconds is the budgeted worst case, not a measured one.

### Slices yes, sharing no

Being paused was allowed. Being entered twice was not. The section's header lays down the rule: "THE CONIC SUBROUTINES CANNOT BE ALLOWED / TO INTERRUPT EACH OTHER. IT IS UP TO THE USER TO GUARANTEE THIS CONDITION." ([CONIC_SUBROUTINES.agc:64-65](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L63-L65)). Kepler kept its working values in fixed places in memory, so a second job running it would overwrite the first job's half-finished numbers. Kepler's own header says so in as many words: "KEPLER MUST NOT BE CALLED DIRECTLY SINCE AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE / THE INTERRUPTED JOB." Callers were to go through one of two entrances "WHICH GUARANTEES NO INTERRUPTS" ([CONIC_SUBROUTINES.agc:131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L131-L133)).

Those entrances work like a lock. Both lunar module entrances to Kepler, for the lunar module's orbit and for the command module's, first call INTSTALL ([INTEGRATION_INITIALIZATION.agc:532-544](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L532-L544)). INTSTALL asks "IS THIS STALL AREA FREE". If another job holds it, the caller goes to sleep until that job is done ([INTEGRATION_INITIALIZATION.agc:792-799](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L792-L799)). Interrupts still happen and the solve can still be paused. What it guarantees is one job at a time.

### Watch it

<iframe src="../emulator/index.html" title="AGC scheduler emulator" style="width:100%;height:1400px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the emulator full screen](../emulator/index.html). We built it for this series: a model of the Executive with the ranks above, a two-second READACCS, the job slots described below, and a real Kepler solve using the code's bracketed search. Press **Coasting**, then **Powered descent**, and watch the orbit solve's strip. In our runs the same 0.28 seconds of computing per solve stretched to about a second of clock time, in about six pieces. Switch the first guess to **Poor but valid** and count the extra passes.

During the real descent no orbit job was running. The emulator pairs the descent's navigation beat with R30's orbit job to show the slicing. The replay in [Program Alarm](04-program-alarm.md) uses the real job list.

## Room to wait

A job that is waiting still needs somewhere to keep its place: where it was in its program, its priority, a few working numbers. The Executive kept these in a *core set*. The lunar module had eight, "EIGHT SETS OF 12 REGISTERS EACH" ([ERASABLE_ASSIGNMENTS.agc:395](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395)). An interpreter job also needed a *VAC area*, a scratch pad for its vectors. There were five, each 43 words long with one more word to mark it in use, under the heading "VAC AREAS. - BE CAREFUL OF PLACEMENT-" ([ERASABLE_ASSIGNMENTS.agc:444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)). SERVICER asks for both: its request is a call to FINDVAC, "find a VAC area".

Asking for a VAC area when all five are taken ends at `TC BAILOUT1` / `OCT 1201 # NO VAC AREAS.` ([EXECUTIVE.agc:151-152](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L137-L152)). Asking for a core set when all eight are taken ends at `TC BAILOUT1 # NO CORE SETS AVAILABLE.` / `OCT 1202` ([EXECUTIVE.agc:212-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L206-L213)). Those are the two alarms of the Apollo 11 landing. Either one means that more work was waiting than the computer had room to hold.

<details>
<summary>The comment that was out of date</summary>

The Executive's search for a free core set carries the comment `CAF NO.CORES # SEVEN SETS OF ELEVEN REGISTERS EACH.` ([EXECUTIVE.agc:162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L160-L167)). Neither number is right for the lunar module. `NO.CORES DEC 7` is a loop count, and the loop counts down from 7 to 0, so it checks eight sets; each set is 12 words (`COREINC DEC 12 # 12 REGISTERS PER CORE SET.`, [:323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323)). The command module's program has the same comment with `NO.CORES DEC 6`, seven sets ([Comanche 055, EXECUTIVE.agc:163-168](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L163-L168)). The lunar module got one more core set, and the old comment came along. Seven was the command module's number, never the lunar module's.

</details>

## When the slices run out

Now put the pieces together. In powered flight READACCS starts a new SERVICER every two seconds. If a pass needs more time than the higher jobs leave it, the next copy starts before the last one is done. The old copy still holds its core set and its VAC area. Both have priority 20, and a job takes the processor only from a lower rank, so neither can push the other aside. If the shortfall goes on, copies pile up, one more every beat, until a request finds no room.

In the emulator's overload setting, which steals a quarter of the machine and leaves navigation almost no slack, the first alarm came about 8 seconds in and then one about every 13 seconds. That is model output. On 20 July 1969 the first 1202 came at 4:10:22 PM Eastern, about seven minutes before touchdown (Mission Report, Table 5-I).

What happened next was planned. BAILOUT1 records the code, and the alarm routine ends in a jump to ENEMA, the *software restart* ([ALARM_AND_ABORT.agc:149-154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L149-L154)). The restart clears the Waitlist, then marks every core set and every VAC area free:

> `CS ZERO # MAKE ALL EXECUTIVE REGISTER SETS` / `TS PRIORITY # AVAILABLE.` ... `CAF VAC1ADRC # MAKE ALL VAC AREAS AVAILABLE.` ([FRESH_START_AND_RESTART.agc:516-534](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L516-L534))

It also turns off any display the crew had asked the computer to keep refreshing, `TS MONSAVE # KILL MONITOR` ([:559](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L559)). At that moment every job is gone.

Then it brings some of them back. Programs that mattered had been leaving *checkpoints* as they ran: a call that records, in a small table, which step a group of work has reached and where to start it again. The restart checks the table against its own backup copy, then restarts every group that has a step recorded, from that step ([FRESH_START_AND_RESTART.agc:332-343](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L332-L343)). SERVICER's very first instruction is a checkpoint: `SERVICER TC PHASCHNG # RESTART REREADAC + SERVICER` ([SERVICER.agc:184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L184)). So after a restart the accelerometers are read again and one navigation job starts again. The pile of unfinished copies is gone.

What had no checkpoint was lost. The orbit display program, R30, has no checkpoint call at all, so a half-finished orbit solve was thrown away with all its slices, to be started again from scratch. A display the crew had keyed in was dropped and had to be keyed again. On Apollo 11 the display Buzz Aldrin had called up to watch the landing radar went out with the first alarm.

We counted the checkpoint calls in the lunar module's program: 131, in 21 of its files. They come in three forms, 120 `TC PHASCHNG`, 10 `TC 2PHSCHNG` and one `TC PHSCHNGA` (the landing guidance has 9 more of a fast specialised form, which would make 140). The command module's program has 138 on the same rule. Each one is a programmer's decision about which step of a program was worth coming back to.

<!-- EDITOR: REDOCTR. Draft 03 said the software restart adds one to REDOCTR. It does not: GOPROG INCR REDOCTR (FRESH_START_AND_RESTART.agc:215) is on the hardware-restart path ("COMES HERE FROM LOCATION 4000, GOJAM", :212). ENEMA (:290-292) goes to GOPROG2A and GOPROG3 and skips it. The emulator's "redoctr" register tooltip says the software kept the count of its own restarts there; fix the tooltip. -->

Most of this machinery also serves the hardware restart, the one the computer's circuits force when something goes wrong with the machine itself ([FRESH_START_AND_RESTART.agc:212](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L212)). Alarms 1201 and 1202 call the same recovery on purpose. What else can end in a restart, and what the deeper "fresh start" clears, is in [Carry On](12-carry-on.md).

## Timetable or priority

There is another way to share one processor, and it was the obvious one. Give every piece of work a fixed slot in a fixed cycle, a timetable, and run them in order. Eyles calls that a "boxcar" executive and explains why Hal Laning, who designed the AGC's Executive at MIT, avoided it: "A boxcar executive is painful to implement because computations must be broken up arbitrarily. Worst of all, a boxcar executive is a brittle system during operation. It breaks down completely as soon as any function takes longer than the time it is allocated."

In a timetable the price list would have been a contract, with every routine bound to finish inside its slot. Under priority it was an estimate. A routine finished when it finished, in as many slices as it took. Eyles names the cost of that freedom too: such a system "was not deterministic in the sense that what executed when could be determined" in advance.

<!-- EDITOR: the Eyles "not deterministic" sentence is truncated in our fetch after "determined"; draft 03 has "a priori". Copy the full sentence from Tales before publishing. -->

The program that flew was a mix. Jobs took turns by rank, but navigation was tied to a timetable, READACCS every two seconds whether or not the last pass was done. The alarms come from that join. The timed half kept handing over work, and the ranked half ran out of room to queue it.

Eyles and his colleagues later worked out a third way, "variable SERVICER, in which the guidance period was allowed to stretch if it needed to". Navigation became one job that began its next pass when the last one ended, so it could never pile up behind itself. It never flew. The emulator's **Scheduler design** switch runs all three on the Apollo 11 load. In our runs the stretching beat flew without alarms, the timetable stopped producing guidance, and the design that flew alarmed and recovered. The two that never flew are our sketches, one run each, and the methods page lists what they assume.

The programmers wrote down what every calculation cost in seconds, and they built a computer that could drop the calculation when the seconds ran out. On 20 July 1969, about seven minutes above the Moon, it had to.

## Before publishing

- [x] Every AGC quote copied from Virtual AGC b2608ca and checked with `python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/16-math-against-the-clock.md`.
- [x] Checkpoint count 131 in 21 files (120 + 10 + 1; 140 with FASTCHNG), Comanche 138: from blog/outlines/numbers-rerun-2026-12-03.md, recounted 2026-12-04.
- [x] REDOCTR: no claim in the body (EDITOR note in the restart section).
- [x] Kepler's own twenty-pass cap found in code (KEPLERN sets ITERCTR to 20D, CONIC_SUBROUTINES.agc:612-615; BRNCHCTR/CHECKCTR count it down, :779-783, :1016-1022).
- [x] Lambert's cap: SETITCTR (ORBITAL_INTEGRATION.agc:866-874) is its only caller in Luminary 099 (grep for LAMBERT as an operand: :870 and :874 only), called from INITVEL (P34-P35,_P74-P75.agc:1248). 20, or 5 when AVEGFLAG is set.
- [ ] Second reader: confirm the BOFF reading (branch to LAMBERT with 20 when AVEGFLAG is off; 5 when it is on) and that SSP stores the literal 5. Our "budget that fits inside the beat" is an interpretation; the comment gives no reason.
- [ ] Check which programs actually reach INITVEL with AVEGFLAG set (e.g. targeting during a thrusting program) and say so, or keep the general wording.
- [x] INTSTALL is a lock (stall area, JOBSLEEP), not an interrupt inhibit (INTEGRATION_INITIALIZATION.agc:792-799). "One job at a time" used.
- [x] READACCS has no check for an unfinished SERVICER (SERVICER.agc:78-147 read in full).
- [x] Restart frees core sets and VAC areas (FRESH_START_AND_RESTART.agc:516-534), clears the Waitlist (:484-514), kills monitor displays (:559); ENEMA reaches it through STARTSB1 falling into STARTSB2 (:291, :408, :437). R30.agc has no checkpoint call (grep).
- [ ] Eyles quotes copied from a fetch of Tales (doneyles.com, 2004); proof against the page, and complete the "not deterministic" sentence.
- [ ] "We know of no record of a flight solve that used all twenty": no search was made of mission documents. Keep as worded or search.
- [ ] "Only a few places" for NEWJOB checks in basic code: count with a stated rule for the methods page.
- [ ] Emulator numbers (0.28 s to about 1 s, six pieces; overload first alarm about 8 s, then about every 13 s) are from draft 03's runs; re-run if the emulator changed since.
- [ ] Variable SERVICER "never flew" in the code: draft 03 checked for PGMIN in Luminary 099, 116, 131, 178 and 210; we did not repeat it. LUMINARY Memo 139 quotes cut from the body; cite it on the methods page.
- [ ] Emulator tooltip for "redoctr" implies software restarts count there; fix (see EDITOR note).
- [ ] Build: price "receipt" figure; priority ladder figure; "Beat the clock" panel (spec in the top comment).
- [ ] Owner call: iframe or link for the emulator on gitgalaxy.io.
- [ ] Owner call: the timetable section is condensed to five paragraphs (outline §H, 9 beats). The three-design table moved to the methods page.
- [ ] Retarget links to other posts when the series is published; posts 6 and 7 still link to 03-math-in-slices.md for this post.

## Sources

- Luminary 099 and Comanche 055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca. File names and line links are that commit's.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, 2004: Laning's Executive, the boxcar comparison, "took turns", variable SERVICER.
- NASA, *Apollo 11 Mission Report*, MSC-00171, November 1969, Table 5-I (first 1202 at 102:38:22 mission time; launch 13:32:00 GMT on 16 July 1969, so 4:10:22 PM EDT on 20 July).
- Don Eyles, [LUMINARY Memo #139, "Description of Variable Servicer"](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf), MIT Draper Laboratory, 3 March 1970 (Virtual AGC document library).
- Our emulator: [emulator/index.html](../emulator/index.html), a model, with its assumptions on the "How we measured" page.
- Companion posts: [Every Bit Had a Price](15-every-bit-had-a-price.md) (fixed point), [A Computer Inside the Computer](09-computer-inside.md) (the interpreter), [Program Alarm](04-program-alarm.md) (the landing), [Carry On](12-carry-on.md) (the alarm ladder and the fresh start).
