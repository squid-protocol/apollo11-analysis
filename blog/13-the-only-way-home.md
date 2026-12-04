---
title: "The Only Way Home"
subtitle: "After Eagle landed there was no abort left, one engine to leave on, and 31 instructions for the moment it failed."
---

<!--
DRAFT for gitgalaxy.io: series post 8 of 12 (Part 3, "Failure"). Planning copy, kept in the repo.
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 8. The Only Way Home". Sources moved in: article.md
"Leaving the Moon" (post 10 keeps a one-line pointer) and draft 05, cases 4 and 5 (Safire paragraph, 435 s).
This post owns: LETABORT (set at descent ignition, cleared on landing), P70/P71 and the abort controls, the AGS as a
guidance backup, the ascent engine, the 435 s ascent, DVMON, COMFAIL (44 code lines, 31 instructions) and Verb 97,
COMFAIL's priority 25 and restart point, the Safire memo. Everything else is one line and a link.
Tone (owner): somber. No jokes, no personality eggs; the "BURN, BABY, BURN" name stays with post 12.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca and linked to their lines; "##" transcriber lines
never quoted; mission times from the Mission Report (MR), Table 3-I, in US Eastern (EDT = GMT-4; range zero
13:32:00 GMT, 16 July 1969); "EDITOR" notes come out before publishing.
EDITOR: links to other posts point at the current drafts: post 2 = 09-computer-inside.md, post 5 = 03-math-in-slices.md,
post 6 = 04-program-alarm.md, post 7 = 12-carry-on.md, post 9 = 14-never-would-happen.md, post 1 =
06-the-fourth-astronaut.md. Retarget when the series is published.
-->

> **Draft.** Code quotes are copied from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. Mission times come from the Apollo 11 Mission Report and are given in US Eastern time. Everything else names its source.

## A statement nobody read

On 18 July 1969, two days before the landing, the White House speechwriter William Safire wrote a statement for President Nixon to read if Neil Armstrong and Buzz Aldrin could not leave the Moon. Its first sentence is "Fate has ordained that the men who went to the moon to explore in peace will stay on the moon to rest in peace." It was never read (Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969; U.S. National Archives).

By then the programmers at MIT had already written their own plan for that case, in the computer's language, and it was woven into the lunar module's memory before launch. Their plan covers one moment. The ascent engine, the only way off the Moon, has stopped pushing, and the computer has noticed. The code for that moment is 31 instructions long.

## The way down had an exit

During the powered descent, the crew could give up on the landing at any second. If the descent engine failed, or the computer did, or the ground below looked wrong, they could press ABORT or ABORT STAGE. ABORT started program P70, which flew the whole lunar module back toward orbit on the descent engine. ABORT STAGE started P71, which dropped the descent stage and lit the ascent engine instead. Either way the spacecraft climbed back to meet *Columbia*.

The computer had to be ready for that from the first second of the burn. At the moment the descent engine is lit, the ignition code raises a flag called LETABORT, "abort programs allowed". The line that does it carries the comment "SET FLAG FOR P70-P71" ([`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 458-460](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L458-L460)). A *flag* is one bit in memory that one part of the program sets and another part reads; this one says "an abort is possible now".

We searched the whole of Luminary 099 for that flag. Apart from its definition, its name or its bit turns up in six places in the code. Only those three lines at descent ignition turn it on. Two places read it and three turn it off. A fresh start, the computer's full reset, also clears it, because the reset writes zero into that whole word of flags ([`FRESH_START_AND_RESTART.agc`, lines 177-178](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L177-L178)).

With the flag up, the landing display routine (R10 and R11, which ran about four times a second) looks at the two abort controls on every pass. Its comments read like someone muttering a checklist under their breath: "IS AN ABORT STAGE COMMANDED?" and, a few lines on, "IS AN ABORT COMMANDED?" ([`P70-P71.agc`, lines 78-106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L78-L106)). The computer never decides to abort. The crew does, with their hands, and the program's job is to notice whatever else it is busy with.

<!-- EDITOR: R10/R11 cadence. The task re-schedules itself with OCT31 (25 centiseconds) at P70-P71.agc:53-55, so "several times a second" is from the code; post 6 owns the display story. -->

Once an abort starts, the program's first concern is thrust. Early in the shared abort code is the line "INSURE THAT THE ENGINE IS ON, IF ARMED." ([`P70-P71.agc`, line 162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L162)). Even while running away from the Moon, it makes sure an engine is burning.

There was a second line of defense behind the computer itself. The lunar module carried a separate, smaller computer, the Abort Guidance System, built by a different company (TRW) on different hardware, so that a dead main computer could still steer an abort ([NASA, *Computers in Spaceflight*, ch. 2](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html)). The guidance, in other words, had a backup.

## Landing switches the exit off

*Eagle* touched down at 4:17 PM Eastern on Sunday 20 July 1969 (mission elapsed time 102:45:39.9; [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), Table 3-I, p. 3-4). The landing confirmation program, P68, then does some housekeeping. It zeroes the attitude error and widens the autopilot's dead band. Then come these lines:

```
		TC	INTPRET		# TO INTERPRETIVE AS TIME IS NOT CRITICAL
		SET	CLEAR
			SURFFLAG
			LETABORT
```

<small>[`THE_LUNAR_LANDING.agc`, lines 302-305](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L302-L305)</small>

In plain words, the program says it has time to spare, marks the spacecraft as on the surface, and takes the abort option away.

The first line switches into the slower interpreted language because nothing is urgent any more ([A Computer Inside the Computer](09-computer-inside.md) explains that trade). Two lines later it clears LETABORT. From the surface there was nothing to abort to. P70 and P71 were written for a descent in progress, and that descent was over.

The rest of the program respects the cleared flag. After landing, the two abort controls are still read by the display routine, but the routine finds the flag down and goes straight on to its normal display. And if a crewman tried to start P70 or P71 from the keyboard, the program's entry check asks "ARE THE ABORTS ENABLED?", finds they are not, and lights the operator error lamp ([`P70-P71.agc`, lines 381-399](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L381-L399)).

The crew already knew which way was home. Within minutes of touchdown, Aldrin was loading the ascent program, P12, with the time of an early liftoff, in case Houston told them to leave. At 102:51:45, about 4:23 PM, Charlie Duke called up "You are Stay for T2", and two minutes later Houston reminded them they had forgotten to exit P12 ([Apollo Lunar Surface Journal, post-landing](https://apollojournals.org/alsj/a11/a11.postland.html)). The early-liftoff plan used the ascent engine. There was no other way.

## One engine

The ascent stage had one engine. There was no second one to switch to; the descent stage and its engine would stay on the Moon. NASA's answer was to make that one engine as simple as an engine can be. A 1966 NASA description of the Apollo engines says "The engines are pressure-fed to eliminate complexities associated with pump fed engines." There are no pumps to fail. Helium pressure pushes the propellants into the chamber, and the two propellants burn on contact with each other. Every moving part in the pressure and propellant lines was doubled (NASA Manned Spacecraft Center, [*Apollo Spacecraft Liquid Primary Propulsion Systems*](https://ntrs.nasa.gov/api/citations/19700026405/downloads/19700026405.pdf), Working Paper No. 1195, 1966, pp. 2-3). That simplicity was the engine's only backup.

<!-- EDITOR: the working paper describes all three Apollo primary engines in 1966, before Apollo 11's hardware was final. It also says the descent engine's injector and flow-control valves were exceptions to the doubling rule; nothing in it says the ascent engine was. Owner may want a flight-era LM document for "one ascent engine" (post 1 also says "its one ascent engine"). -->

The ascent guidance was built around a number for how heavy the spacecraft would be when it left. One of the ascent-stage constants carries the note "PREDICATED ON A LIFTOFF MASS OF ... 4869.9 KG (SNA-8-D-027 7/11/68)" ([`CONTROLLED_CONSTANTS.agc`, lines 71-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONTROLLED_CONSTANTS.agc#L71-L75)). The reference is dated a year before the flight. The Mission Report gives *Eagle*'s weight at lunar liftoff as 10,776.6 pounds, about 4,888 kilograms (Table A-I, p. A-11). The year-old planning figure was 18 kilograms under the weight that flew, a difference of 0.4% of the real liftoff mass.

On Apollo 11 the ascent engine fired for 435 seconds, a little over seven minutes, "from lunar lift-off to orbital insertion" (Mission Report, §9.9, p. 9-27). For all of that time it had to keep pushing. If it stopped too early, *Eagle* would not reach orbit. *Columbia*'s rendezvous programs could chase an *Eagle* that had reached orbit ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes them), but *Columbia* itself could not land.

<!-- UNVERIFIED: "Columbia could not land" is a hardware claim with no document cited here yet. Cite a CSM description (e.g. the Apollo Operations Handbook or the press kit) or cut the clause. -->

The descent had taught one more lesson. The radar overload behind the landing alarms ([Program Alarm](04-program-alarm.md) tells that story) was not allowed to happen twice. "In accordance with ground instructions, the rendezvous radar was placed in the antenna SLEW position with the circuit breakers off for ascent to avoid recurrence of the alarms experienced during descent" (Mission Report, §4, p. 4-17).

## Watching for a weak engine

The computer cannot see the engine. It can only feel the push. Every two seconds during a burn, the navigation job (SERVICER; [Math Against the Clock](03-math-in-slices.md) explains its beat) reads the accelerometers and works out how much speed the spacecraft gained since the last pass. A short check inside it, which the code calls DVMON, compares that gain with a threshold. P12, the ascent program, sets the threshold before liftoff, on a line commented "INITIALIZE DVMON" ([`P12.agc`, line 62](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P12.agc#L62)).

Once the engine has shown real thrust, the check allows two weak passes in a row and no more ("ALLOW TWO PASSES MAXIMUM NOW THAT ... THRUST HAS BEEN DETECTED.") ([`SERVICER.agc`, lines 280-282](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L280-L282)). The first weak pass stops the steering and holds the spacecraft still. The second one starts the engine-failure routine.

```
LOTHRUST	TC	QUIKFAZ5
		CCS	DVCNTR
		TCF	DECCNTR

		CCS	PHASE4		# COMFAIL JOB ACTIVE?
		TCF	SERVOUT		# YES  WON'T NEED ANOTHER.

		TC	PHASCHNG	# 4.37SPOT FOR COMFAIL.
		OCT	00374

		CAF	PRIO25
		TC	NOVAC
		EBANK=	WHICH
		2CADR	COMFAIL
```

<small>[`SERVICER.agc`, lines 309-322](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L309-L322)</small>

In plain words, if the weak passes are used up and no failure job is already running, save a restart point and start COMFAIL at priority 25.

Only one COMFAIL ever runs; if one is already going, the check leaves it alone. The PHASCHNG line records a checkpoint, so a restart in the middle of this (the planned restart behind the 1201 and 1202 alarms, post 5 again) comes back to COMFAIL instead of forgetting it. And priority 25 is higher than the navigation job's own 20, so the engine-failure job jumps ahead of the very work that noticed the failure.

While thrust is low, the steering stops ("IF THRUST IS LOW, NO STEERING IS DONE ... AND THE DESIRED RATES ARE SET TO ZERO.") ([`SERVICER.agc`, lines 331-333](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L331-L333)). The computer will not point an engine that is not pushing.

## Your 31 instructions

Before you read what MIT wrote, try it yourself. You have about 31 instructions, plus a few words of data. The engine is the only way off the Moon. The computer has just seen it lose thrust for two passes in a row. Two men are watching the display. What should the computer do?

<div class="exercise">
<p><b>Your plan.</b> Write it in plain words, one step per line. Nothing you type leaves this page, and there is no grading.</p>
<textarea rows="8" cols="64" aria-label="Your plan for the engine failure" placeholder="1. ...&#10;2. ...&#10;3. ..."></textarea>
</div>

<!-- EDITOR: interactive spec, kept deliberately small. (1) A textarea, no script, nothing stored or sent. (2) The listing below sits in a <details> fold so the reader writes first and then opens it. (3) Optional later: a checklist of the four things MIT's routine does (stop the checker, quiet the displays, ask the crew, offer a relight) that the reader ticks against their own plan, again with no grading. Pandoc passes the raw HTML through; style .exercise in tools/article.css if wanted. -->

<details>
<summary><b>Show what MIT wrote</b> (COMFAIL, 44 code lines: 31 instructions and 13 address and constant words)</summary>

```
COMFAIL		TC	UPFLAG		# (15)
		ADRES	IDLEFLAG
		TC	UPFLAG		# SET FLAG TO SUPPRESS CONFLICTING DISPLAY
		ADRES	FLUNDISP
		CAF	FOUR		# RESET DVMON
		TS	DVCNTR
		CCS	PHASE6		# CLOCKTASK ACTIVE?
		TCF	+3		# YES
		TC	BANKCALL	# OTHERWISE, START IT UP
		CADR	STCLOK1
 +3		CS	VB97DEX
		TS	DISPDEX
		TC	PHASCHNG	# TURN OFF GROUP 4.
		OCT	00004
		TCF	ENDOFJOB

COMFAIL1	INDEX	WHICH
		TCF	2

COMFAIL3	CA	Z		# (15)	KILL CLOKTASK USING Z
		TCF	+2

COMFAIL4	CS	CNTDNDEX
		TS	DISPDEX

		TC	DOWNFLAG	# RECONNECT DV MONITOR
		ADRES	IDLEFLAG
		TC	DOWNFLAG	# PERMIT GUIDANCE LOOP DISPLAYS
		ADRES	FLUNDISP
		TCF	ENDOFJOB

COMFAIL2	TC	PHASCHNG	# KILL ZOOM RESTART PROTECTION
		OCT	00003

		INHINT
		TC	KILLTASK	# KILL ZOOM, IN CASE IT'S STILL TO COME
		CADR	ZOOM
		TC	IBNKCALL	# COMMAND ENGINE OFF
		CADR	ENGINOF4
		TC	UPFLAG		# SET THE DRIFT BIT FOR THE DAP.
		ADRES	DRIFTDFL
		TC	INVFLAG		# USE OTHER RCS SYSTEM
		ADRES	AORBTFLG
		TC	UPFLAG		# TURN ON ULLAGE
		ADRES	ULLAGFLG
		CAF	BIT1
		INHINT
		TC	TWIDDLE
		ADRES	TIG-5
		TCF	ENDOFJOB
```

<small>[`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 604-654](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L604-L654) (one transcriber's page mark inside the range is left out)</small>

In plain words, the computer quiets everything that could get in the way, asks the crew, and acts on their answer. If the answer is "it really failed", it shuts the engine down and sets up one more try at lighting it.

</details>

We counted by hand. An *instruction* is a line that tells the computer to do something (TC, CAF, TS, and so on). The other 13 lines are words of data that ride along with an instruction, such as the name of the flag that an UPFLAG line should raise. The independent recount in this repo agrees (the methods page gives the rule).

<!-- EDITOR: the recount is in recount/ (see post 10). If the post should not mention it, cut the last sentence. -->

## What MIT wrote, step by step

**First it gets out of the way.** The opening entry, COMFAIL, is 11 instructions and 4 words of data. It raises IDLEFLAG, which makes the navigation job skip the thrust check, so the check cannot fire again while the crew decides. It raises a second flag "TO SUPPRESS CONFLICTING DISPLAY" so the guidance stops writing its own numbers over what comes next, and it resets the thrust check's counter ([lines 604-609](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L604-L609)). The ascent guidance honours that second flag. Its only lines about a failed engine are a test that skips its display "IF ENGINE FAILURE IS ... INDICATED." ([`ASCENT_GUIDANCE.agc`, lines 371-372](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASCENT_GUIDANCE.agc#L371-L372)). We searched P12 and the ascent guidance file for any other failure handling and found none.

**Then it asks.** COMFAIL makes sure the once-a-second display clock is running and points it at Verb 97, which flashes on the display. The program's verb list gives its meaning as "PERFORM ENGINE FAIL PROCEDURE" ([`ASSEMBLY_AND_OPERATION_INFORMATION.agc`, line 276](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L276)). Then COMFAIL ends its job. Nothing more happens until a crewman answers. The decision belongs to the two men in the cabin, who can see the gauges and feel the push, or its absence.

**Then it acts on the answer.** A flashing display in this computer waits for one of three responses, and the display code returns to one of three lines after the call, in a fixed order: "L+1 FOR TERMINATE", "L+2 FOR PROCEED WITHOUT DATA", "L+3 FOR DATA IN, OR RESEQUENCE" ([`PINBALL_GAME__BUTTONS_AND_LIGHTS.agc`, lines 3149-3151](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3149-L3151)). The three lines after the Verb 97 display call send each answer to its own place ([`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 752-759](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L752-L759)).

- **Terminate.** The countdown display stops and the program drops back to P00, the computer's idle program. The burn program is over.
- **Proceed.** False alarm. COMFAIL1 looks up what to do in the table for the program that is running. For the ascent (P12) and for the landing (P63) the table sends it to COMFAIL3, which stops the countdown display, reconnects the thrust check and gives the guidance its displays back ([lines 83-85](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L83-L85) and [lines 136-138](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L136-L138)). The other two burn programs, P40 and P42, go to COMFAIL4 instead, which brings the countdown display back.
- **The third answer: it really failed.** COMFAIL2 runs.

COMFAIL2 is 11 instructions. Read with its own comments, it goes like this. It cancels the descent engine's scheduled throttle-up and that step's restart point ("KILL ZOOM, IN CASE IT'S STILL TO COME"). It commands the engine off. It sets "THE DRIFT BIT FOR THE DAP", so the autopilot lets the spacecraft drift instead of fighting to hold it. It switches the small steering thrusters it uses to the "OTHER RCS SYSTEM". It turns on ullage, a gentle push from those thrusters that settles the propellants at the bottom of their tanks. And it schedules the ignition countdown again, starting at five seconds before ignition ([lines 635-654](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L635-L654)).

That last step hands the decision back to the crew a second time. The countdown task that COMFAIL2 schedules, TIG-5, puts the ascent's countdown display back up, and for the ascent that display is Verb 99 ([lines 363-389](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L363-L389), with the table entry at [line 93](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L93)). The verb list gives Verb 99 as "PLEASE ENABLE ENGINE" ([`ASSEMBLY_AND_OPERATION_INFORMATION.agc`, line 278](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L278)). Five seconds later, the ignition code checks "HAS ASTRONAUT RESPONDED ... TO OUR ENGINE ENABLE REQUEST?" before it does anything ([lines 417-418](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L417-L418)). The computer offers one more try at lighting the engine, and asks permission for it.

Nothing in COMFAIL tries to work out what went wrong with the engine, or to repair it. Software could not fix an engine. The rest depended on the engine's simple design and on the two men in the cabin.

<!-- EDITOR: a history the code suggests but which we have NOT put in the text. In Virtual AGC's Sundance306ish
(a reconstruction of the Apollo 9 LM program, built from a mixed-revision listing, not an original scan), COMFAIL is
two instructions that jump straight to COMFAIL2 (engine off, ullage, retry), with no Verb 97 question. Luminary 069
(Apollo 10, an original listing) already has the 99 version, line for line (code text compared with comments removed).
If true of the real Sundance 306, the crew question was added between Apollo 9 and Apollo 10. Do not publish until
someone checks an original Sundance listing or a Sundance GSOP. -->

## The unhappy path, counted

We put the way down and the way up side by side, counting both the same way, as lines that are not blank and not only a comment.

| What | Where | Code lines |
| --- | --- | ---: |
| The abort programs P70 and P71, plus the routine that watches the abort controls (the way down) | the whole `P70-P71.agc` file | 319 |
| COMFAIL, the engine-failure routine (the way up) | ignition routine, lines 604 to 654 | 44 (31 instructions) |
| The ascent guidance's own test for a failed engine | `ASCENT_GUIDANCE.agc`, two lines | 2 |

<!-- EDITOR: article.md and draft 05 called P70-P71's 319 "instructions". It is the file's code-line count (definition A; 439 raw lines). We did not count P70-P71's instructions on COMFAIL's rule. DVMON is left out of the table: it is part of SERVICER, and the outline's "about 41 instructions" has not been recounted on the same rule. Figure owed: the same three bars on one scale (static SVG). -->

The descent had two whole programs that could fly the spacecraft somewhere safe. From the surface there was nowhere else to fly, and the ascent got a routine that waits for the crew.

For most failures, the programmers chose to let the computer carry on ([Carry On](12-carry-on.md) counts them). An engine failure on the way up is the one case where there was nothing to carry on with.

## Liftoff

*Eagle* lifted off at 1:54 PM Eastern on Monday 21 July 1969, mission elapsed time 124:22:00.8, after 21 hours 36 minutes on the surface (Mission Report, Table 3-I, p. 3-4, and §7.4.7, p. 7-4). The ascent engine burned for 435 seconds, and the report says "All aspects of system performance were nominal" (§9.9, p. 9-27). Verb 97 never came up. *Eagle* docked with *Columbia* at 128:03:00, 5:35 PM.

Safire's statement stayed in the files.

## Next

All of this assumed that the people at the keyboard would do the right thing under stress. Sometimes they did not, and the programmers argued about how far the code should protect against that. [“Never Would Happen”](14-never-would-happen.md) reads that argument in the code.

## Before publishing

- [x] COMFAIL counted by hand on Virtual AGC b2608ca: lines 604-654 hold 44 code lines (one `## Page 743` transcriber line and blank lines excluded), 31 instructions and 13 address and constant words; the first entry (604-618) is 11 instructions and 4 words; COMFAIL2 (635-654) is 11 and 7. Same code text in Luminary 069, 116, 131 and 178 (Luminary 210 has `TC 2` for `TCF 2` in COMFAIL1).
- [x] LETABORT: grep of all Luminary 099 files finds its name or bit at BURN, BABY, BURN 458-460 (the only setter), THE_LUNAR_LANDING 305 (clear, P68), P70-P71 78-79 and 386-387 (tests), P70-P71 345-346 (clear, P71RET), ASCENT_GUIDANCE 568-569 (clear, TERMASC), plus the two definitions in FLAGWORD_ASSIGNMENTS. A fresh start writes SWINIT +9D (= 0, FRESH_START_AND_RESTART 621) into the flag word (177-178).
- [x] Verb 97 answers traced: CLOCPLAY at BURN, BABY, BURN 756, returns at 757-759 (terminate → STOPCLOK → P00; proceed → COMFAIL1; data in or resequence → COMFAIL2), Pinball's return convention at 3149-3151; COMFAIL1's table entry (2) is COMFAIL3 for P12, P63 and the abort table, COMFAIL4 for P40 and P42 (lines 83-153).
- [x] COMFAIL2's retry: TWIDDLE with BIT1 schedules TIG-5 (WAITLIST 133); TIG-5 schedules TIG-0 five seconds on and, through P12's table entry (11), DISPCHNG puts up Verb 99; TIG-0 checks ASTNFLAG (417-418).
- [x] Mission times: MR Table 3-I p. 3-4 (landing 102:45:39.9, lunar liftoff 124:22:00.8, docking 128:03:00, p. 3-5); 435 s and "nominal", §9.9 p. 9-27; 21 h 36.35 min, §7.4.7 p. 7-4; radar in SLEW with breakers off, p. 4-17; liftoff weight 10,776.6 lb, Table A-I p. A-11 (PDF page numbers checked). Eastern = GMT - 4.
- [x] "Stay for T2" (102:51:45) and "exit P12" (102:53:37), ALSJ post-landing copy; Aldrin's P12/Noun 33 load from the 1969 debrief quoted there. ALSJ times can differ slightly from the Mission Report's.
- [ ] Outline departure, check with the owner: the outline said the rendezvous radar was set to "LGC" for ascent (citing MR §13). The Mission Report's crew section (p. 4-17) says SLEW with circuit breakers off; the text follows the report.
- [ ] Safire memo: only the first sentence is quoted (as in draft 05). Re-read it on the National Archives PDF before publishing, and confirm the date and addressee there.
- [ ] "*Columbia* could not land": cite a document or cut (marked UNVERIFIED above).
- [ ] One ascent engine: Working Paper 1195 (1966) supports pressure feed, hypergolic propellants and doubled moving parts; a flight-era LM document would be stronger for "one engine" (post 1 says the same).
- [ ] The Abort Guidance System sentence relies on *Computers in Spaceflight* ch. 2, as draft 05 did; re-read the page for "different hardware".
- [ ] DVMON's size ("about 41 instructions" in the outline) is not used; recount on COMFAIL's rule if the figure needs it.
- [ ] Sundance (Apollo 9) COMFAIL without the Verb 97 question: EDITOR note only, not in the text, until an original listing is checked.
- [ ] The "your 31 instructions" box: confirm pandoc keeps the textarea and the `<details>` fold, and style `.exercise`.
- [ ] Figure owed: "the unhappy path, counted" as a static SVG (the table holds the numbers).
- [ ] Retarget links to other posts when the series is published (see the note at the top). Post 6's name for R10/R11 and post 5's link target are current draft names.

## Sources

- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's); Luminary069, Luminary116, Luminary131, Luminary178, Luminary210 and Sundance306ish from the same commit for the release comparison.
- William Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969, U.S. National Archives ([exhibit page](https://www.archives.gov/presidential-libraries/events/centennials/nixon/exhibit/nixon-online-exhibit-disaster.html)).
- [*Apollo 11 Mission Report*](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), MSC-00171, NASA, November 1969: Table 3-I (pp. 3-4 to 3-5), crew report on the radar (p. 4-17), §7.4.7 (p. 7-4), §9.9 ascent propulsion (p. 9-27), Table A-I mass properties (p. A-11).
- NASA Manned Spacecraft Center, [*Apollo Spacecraft Liquid Primary Propulsion Systems*](https://ntrs.nasa.gov/api/citations/19700026405/downloads/19700026405.pdf), Working Paper No. 1195, 7 February 1966, pp. 2-3.
- NASA History Office, [*Computers in Spaceflight*, ch. 2](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html): the Abort Guidance System and TRW.
- [Apollo Lunar Surface Journal, Apollo 11 post-landing](https://apollojournals.org/alsj/a11/a11.postland.html): "Stay for T2", the P12 load and Aldrin's debrief.
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [A Computer Inside the Computer](09-computer-inside.md), [Math Against the Clock](03-math-in-slices.md), [Program Alarm](04-program-alarm.md), [Carry On](12-carry-on.md), [“Never Would Happen”](14-never-would-happen.md).
