---
title: "When to Give Up"
subtitle: "The worst cases the Apollo 11 lunar module's computer was written to face, and the code its programmers left for each one"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 05). Planning copy, kept in the repo.
Tone (owner, 2026-12-02): somber. Each section describes the worst case as the crew would have met it, then shows the code.
Companions: 03-math-in-slices.md (the scheduler and the restart), 04-program-alarm.md (the landing alarms),
and "Leaving the Moon" in ../article.md (the full engine-failure routine). Link to them; don't repeat them.
Conventions: every AGC quote is copied exactly from the Virtual AGC transcription (typos kept, marked [sic]);
code blocks are filled from the source by tools/fill_snippets.py from blog/src/05-when-to-give-up.md (edit that template, not this file); anything not from the code says where it came from;
"EDITOR" notes are for us and come out before publishing.
-->

> **Superseded draft, kept as source material.** This is not part of the published series; its material now lives in posts 7 ([Carry On](../12-carry-on.md)), 8 ([The Only Way Home](../13-the-only-way-home.md)) and 9 (["Never Would Happen"](../14-never-would-happen.md)). The series and its reading order: [README.md](../README.md).

> Code blocks are copied line for line from Luminary 1A, build 099, the program that flew in Apollo 11's lunar module, and link to their lines. Everything else names its source; the sources are listed at the end.

## Before the landing

On 18 July 1969, two days before the landing, the White House speechwriter William Safire wrote a statement for President Nixon to read if Neil Armstrong and Buzz Aldrin could not leave the Moon. It begins: "Fate has ordained that the men who went to the moon to explore in peace will stay on the moon to rest in peace." It was never read. (Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969; U.S. National Archives.)

The programmers at MIT were writing the same kind of document, in a different language. For every failure they could imagine, they had to decide in advance what the computer would do: carry on, ask the crew, start over, or stop. Their decisions were woven into rope memory months before launch. Nothing in it could be changed in flight.

Each section below starts with a failure as the crew would have met it. Then comes the code written for it, exactly as it flew, and what that code does.

## 1. The computer is drowning in work

**The worst case.** Powered descent lasts about twelve and a half minutes (756 seconds on Apollo 11, [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf)). The descent engine is burning, the lunar module is falling toward the surface, and the computer is the only thing that knows how to throttle the engine and point it. It has one processor and a fixed number of places to hold the jobs it is working on. If more work arrives than it can hold, and it simply stops, the crew has seconds to decide whether to abort, with no guidance computer to fly the abort.

**The code.** When a new job asks for a place and every one of the eight is taken, the Executive gives up looking and raises alarm 1202:

```
NEXTCORE	CAF	COREINC
		ADS	LOCCTR
		CCS	EXECTEM2
		TCF	NOVAC3
		LXCH	EXECTEM1
		CA	Q
		TC	BAILOUT1	# NO CORE SETS AVAILABLE.
		OCT	1202
```

<small>[EXECUTIVE.agc:206-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L206-L213)</small>

The program's own alarm table lists 1202 as "EXECUTIVE OVERFLOW - NO CORE SETS", marked with a single star: "AN ABORT CODE THAT RESULTS IN A SOFTWARE RESTART" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:976, 1023](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L1023)). BAILOUT records the code, lights the alarm, and falls into WHIMPER, which jumps to the software restart, ENEMA:

```
BAILOUT		INHINT
		CA	Q
## Page 1383
		TS	ALMCADR

		INDEX	Q
		CAF	0
		TC	BORTENT
OCT40400	OCT	40400

		INHINT
WHIMPER		CA	TWO
		AD	Z
		TS	BRUPT
		RESUME
		TC	POSTJUMP	# RESUME SENDS CONTROL HERE
		CADR	ENEMA
```

<small>[ALARM_AND_ABORT.agc:138-154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L138-L154)</small>

**What it does.** The restart does not try to find out which job caused the overload. It throws every job away and rebuilds only the ones that left a checkpoint, a note saying "if we restart, resume here". The programmers wrote **131** of those notes, spread over **21** of the program's 89 source files. Every author of a critical program had to write them in, line by line, or their program would not survive a restart.

The hardware could force a restart too: on a memory parity failure, a failing clock, a voltage failure, a program stuck in a loop, or a program that stopped checking in with the hardware's watchdog (MIT Instrumentation Laboratory, [LUMINARY Memo #225](https://www.ibiblio.org/apollo/Documents/LUM225-PV_text.pdf), 1971, lists eight conditions). The restart was written to keep the engine burning. After a hardware restart, the code checks whether the engine is supposed to be on, and if so commands it on again:

```
		CA	BIT4		# TURN ON THROTTLE COUNTER
		EXTEND
		WOR	CHAN14		# TURN ON THRUST DRIVE
		CS	FLAGWRD5
		MASK	ENGONBIT
		CCS	A
		TCF	+5
		CAF	BIT13
		EXTEND
		WOR	DSALMOUT	# TURN ENGINE ON
		TCF	GOPROG3
 +5		CAF	BIT14
		EXTEND
		WOR	DSALMOUT	# TURN ENGINE OFF.
		TCF	GOPROG3
```

<small>[FRESH_START_AND_RESTART.agc:274-288](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L274-L288)</small>

This is the failure that happened. During the Apollo 11 descent the computer raised five of these alarms in four and a half minutes, restarted each time in a fraction of a second, and kept flying. The landing, alarm by alarm, is in [Program Alarm](../04-program-alarm.md); how the restart works is in [Math in Slices](03-math-in-slices.md).

## 2. The guidance cannot find an answer

**The worst case.** To steer the descent, the guidance has to solve for how much time is left in the current phase. It does this by guessing and correcting. If the guesses do not settle, there is no answer to steer by.

**The code.** The solver has a limit, and a name is on it. After eight tries it gives up:

```
		DCS	DXCRIT
		DAS	MPAC		# ABS(DX)-ABS(DXCRIT) IN MPAC

		CA	MODE
		MASK	BIT4		# KLUMPP SAYS GIVE UP AFTER EIGHT PASSES
		CCS	A
BADROOT		TC	RETROOT
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1358-1364](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1358-L1364)</small>

What happens next depends on when the failure comes. The program jumps through a table with one entry per phase:

```
# ALARM ROUTINE FOR TTF COMPUTATION:

		TCF	1406POO		# IGNALG
WHATALM		TCF	1406ALM		# BRAKQUAD
		TCF	1406ALM		# APPRQUAD
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:99-103](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L99-L103)</small>

```
1406POO		TC	POODOO
		OCT	01406
1406ALM		TC	ALARM
		OCT	01406
		TCF	RATESTOP
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1422-1426](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422-L1426)</small>

The program's alarm table says it plainly: "1406 IS A POODOO DURING THE IGNITION ALGORITHM AND AN ALARM DURING THE ACTUAL GUIDANCE PHASE." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:987-991](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L987-L991))

**What it does.** IGNALG is the ignition algorithm, which runs **before the engine is lit**. A failure there goes to `1406POO`, then `TC POODOO`: the program gives up before the engine is lit. There is time for the crew and the ground to work out what went wrong.

BRAKQUAD and APPRQUAD are the braking and approach phases, **with the engine burning**. The same failure goes to `1406ALM`: the alarm lamp, and on to RATESTOP. The guidance does not quit. It skips this pass and tries again two seconds later.

Allan Klumpp, who designed the landing guidance, gave the solver eight tries (the comment says so). The programmers gave the same failure two opposite answers, decided by one question: can anyone afford for the computer to stop right now?

## 3. The numbers overflow during the burn

**The worst case.** The AGC does its arithmetic in fixed-size numbers. A value too large to fit overflows, and whatever is computed from it is wrong. Sent to the engine and the steering, a wrong number could throttle the engine or turn the spacecraft at the wrong moment.

**The code.**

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

		TCF	DISPEXIT
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:814-830](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L814-L830)</small>

**What it does.** If an overflow happened anywhere in the guidance, the program does not call THROTTLE or FINDCDUW, the routines that command the engine and the steering. It sounds the alarm "NON-ABORTIVELY". Unless the crew already has attitude hold on, it stops any rotation (STOPRATE). For two seconds the spacecraft flies on its last good commands, holding still, and the next pass tries again. No command is better than a wrong one.

## 4. The landing has to be abandoned

**The worst case.** Partway down, the descent engine fails, or the computer does, or the crew sees something they cannot land on. They are minutes from the surface, burning fuel they cannot get back. The only way out is to abort: fire the descent engine back toward orbit, or separate from it and light the ascent engine ("abort stage"), and find the command module again.

**The code.** The abort programs, P70 and P71, are armed at the moment the descent engine is lit:

```
P63IGN		EXTEND			# (13)	INITIATE BURN DISPLAYS
		DCA	DSP2CADR
		DXCH	AVGEXIT

		CA	Z		# ASSASSINATE CLOKTASK
		TS	DISPDEX

		CS	FLAGWRD9	# SET FLAG FOR P70-P71
		MASK	LETABBIT
		ADS	FLAGWRD9
```

<small>[`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:451-460`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L451-L460)</small>

From then on, the landing-display routine (R10, R11) reads the two abort switches on the panel each time it runs:

```
10,11		CA	FLAGWRD9	# IS THE LETABORT FLAG SET ?
		MASK	LETABBIT
		EXTEND
		BZF	LANDISP		# NO. PROCEED TO R10.

P71NOW?		CS	MODREG		# YES.  ARE WE IN P71 NOW?
## Page 830
		AD	1DEC71
		EXTEND
		BZF	LANDISP		# YES.  PROCEED TO R10.
		
		EXTEND			# NO. IS AN ABORT STAGE COMMANDED?
		READ	CHAN30
		COM
		TS	L
		MASK	BIT4
		CCS	A
		TCF	P71A		# YES.

P70NOW?		CS	MODREG		# NO. ARE WE IN P70 NOW?
		AD	1DEC70
		EXTEND
		BZF	LANDISP		# YES.  PROCEED TO R10.

		CA	L		# NO.  IS AN ABORT COMMANDED?
		MASK	BIT1
		CCS	A
		TCF	P70A		# YES.
		TCF	LANDISP		# NO.  PROCEED TO R10.
```

<small>[P70-P71.agc:78-106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L78-L106)</small>

When the landing is confirmed, the program sets the surface flag and clears the abort flag:

```
LANDJUNK	TC	PHASCHNG
		OCT	04024

		INHINT
		TC	BANKCALL	# ZERO ATTITUDE ERROR
		CADR	ZATTEROR

		TC	BANKCALL	# SET 5 DEGREE DEADBAND
		CADR	SETMAXDB	
					
		TC	INTPRET		# TO INTERPRETIVE AS TIME IS NOT CRITICAL
		SET	CLEAR
			SURFFLAG
			LETABORT
```

<small>[THE_LUNAR_LANDING.agc:292-305](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L292-L305)</small>

**What it does.** The computer never decides to abort. The crew does, by turning a switch. The program's only job is to be ready from the first second of the burn, and to notice the switch whatever else it is doing.

Then, on the surface, the program switches the exit off. From the surface there is nothing to abort to. Whatever happens next, the only way home is up.

## 5. The only engine fails on the way up

**The worst case.** Two men are on the Moon with one ascent engine. There is no second engine and no rescue: the command module in orbit cannot land, and no other spacecraft can reach them. The ascent engine has to burn for about seven minutes to reach orbit (435 seconds on Apollo 11, [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf)). If it stops, nothing in any program can bring it back.

**The code.** A shared thrust check watches every burn. If the spacecraft stops gaining speed, it starts COMFAIL, which flashes Verb 97 to the crew, "PERFORM ENGINE FAIL PROCEDURE" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:276](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L276)), and waits. If the crew confirms the failure, this is what the computer does:

```
COMFAIL2	TC	PHASCHNG	# KILL ZOOM RESTART PROTECTION
		OCT	00003

		INHINT
		TC	KILLTASK	# KILL ZOOM, IN CASE IT'S STILL TO COME
		CADR	ZOOM
		TC	IBNKCALL	# COMMAND ENGINE OFF
		CADR	ENGINOF4
		TC	UPFLAG		# SET THE DRIFT BIT FOR THE DAP.
		ADRES	DRIFTDFL
## Page 743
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

<small>[`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:635-654`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L635-L654)</small>

**What it does.** It commands the engine off and lets the autopilot drift. It switches to the other set of thruster jets, fires the small ullage thrusters that push the fuel back to the bottom of the tanks, and starts the ignition countdown again from five seconds before ignition (`TIG-5`). It tries once more.

That is all of it. The whole engine-failure routine is 44 lines of code (31 instructions, with five entry points); it is printed and walked through in [Leaving the Moon](../../article.md#leaving-the-moon-how-long-is-the-unhappy-path). Software cannot fix an engine. The rest of the plan was the engine's own simplicity (pressure-fed, propellants that ignite on contact, no pumps), and the two men in the cabin.

## 6. A thruster fails, and the program misses it

**The worst case.** The lunar module steers with sixteen small thrusters, in four clusters of four ([Engine History](https://enginehistory.org/Rockets/RPE09.45/RPE09.45.shtml)). When one fails, the crew closes its valves with a switch, and the computer must stop trying to use it. If the computer misses the change, the autopilot keeps firing a thruster that is not there, or stops using one that is.

**The code.** This hole is not in the instructions. It is in the comment above them, where the authors wrote it down:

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

<small>[RCS_FAILURE_MONITOR.agc:48-56](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L48-L56)</small>

**What it does.** The authors found one sequence of events that would fool their monitor: a restart at exactly the wrong moment, while a crewman was flipping a valve switch quickly back and forth. They judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE". They did not close it. They wrote down how the crew could cure it: reverse the switch and put it back, slowly.

Every team runs out of time before it runs out of failures. This one left its decision where the next reader would find it.

## 7. The computer's memory of what it was doing is damaged

**The worst case.** After a restart, the computer resumes each job from its checkpoint. If the checkpoints themselves are damaged, by a memory fault or by a restart that struck while they were being written, resuming means acting on garbage: steering to the wrong target, firing at the wrong time.

**The code.** Every checkpoint is stored twice, once as itself and once as its complement. After every restart, each pair is checked:

```
GOPROG3		CAF	NUMGRPS		# VERIFY PHASE TABLE AGREEMENTS
PCLOOP		TS	MPAC +5
		DOUBLE
		EXTEND
		INDEX	A
		DCA	-PHASE1		# COMPLEMENT INTO A, DIRECT INTO L.
		EXTEND
		RXOR	LCHAN		# RESULT MUST BE -0 FOR AGREEMENT.
		CCS	A
		TCF	PTBAD		# RESTART FAILURE.
```

<small>[FRESH_START_AND_RESTART.agc:299-308](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L299-L308)</small>

If any pair disagrees:

```
PTBAD		TC	ALARM		# SET ALARM TO SHOW PHASE TABLE FAILURE.
		OCT	1107
		
		TCF	DOFSTRT1
```

<small>[FRESH_START_AND_RESTART.agc:356-359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L356-L359)</small>

The same happens if a restart interrupted the computer's test of its own memory and the memory cannot be put back:

```
# C(ERESTORE) SHOULD EQUAL +0.

		CAF	HI5
		MASK	ERESTORE
		EXTEND
		BZF	+2		# IF ERESTORE NOT = +0 OR +N LESS THAN 2K,
		TCF	NONAVKEY +3	# DO FRESH START - E MEMORY MIGHT BE BAD
		CS	ERESTORE
		EXTEND
		BZF	DORSTART	# = +0 CONTINUE WITH RESTART.
		AD	SKEEP7
		EXTEND
		BZF	+2		# = SKEEP7, RESTORE E MEMORY.
		TCF	NONAVKEY +3	# DO FRESH START - E MEMORY MIGHT BE BAD
```

<small>[FRESH_START_AND_RESTART.agc:234-247](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L234-L247)</small>

**What it does.** This is the deepest fall. The alarm table gives 1107 as "PHASE TABLE FAILURE.  ASSUME ... ERASABLE MEMORY IS SUSPECT." ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:973-974](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L973-L974)). The computer does a fresh start. It clears every restart group, so no job will resume. It turns off the thruster jets and the throttle drive. It sets the program to none, and resets its flags to their launch values, except a few it is told never to forget, among them whether the lunar module is on the surface and whether it is near the Moon.

It does not turn off the engine. A full fresh start, the kind the crew commands with Verb 36 ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:1036](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1036)), begins with one line:

```
DOFSTART	CAF	BIT14		# INSURE ENGINE IS OFF.
		EXTEND
		WRITE	DSALMOUT
		CS	ZERO
		TS	THRUST
```

<small>[FRESH_START_AND_RESTART.agc:74-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L74-L78)</small>

Both automatic paths (the damaged checkpoints above, and the memory that cannot be put back) jump in just below that line, at DOFSTRT1. The programmers said why, in the branch that chooses between them:

```
LIGHTSET	CAF	BIT5		# CHECK FOR MARK REJECT AND ERROR RESET
		EXTEND
		RAND	NAVKEYIN
		EXTEND
		BZF	NONAVKEY	# NO MARK REJECT
		EXTEND
		READ	MNKEYIN		# CHECK IF KEYS 2M AND 5M ON
		AD	-ELR		# MAIN DSKY KEYCODE (BITS 1-5)
		EXTEND
		BZF	+2

NONAVKEY	TC	Q

		TC	STARTSUB
		TCF	DOFSTART
 +3		TC	STARTSUB
		TCF	DOFSTRT1	# DO FRESH START BUT DON'T TOUCH ENGINE
```

<small>[FRESH_START_AND_RESTART.agc:376-392](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L376-L392)</small>

During a restart, the computer checks the keys. If a crewman is holding MARK REJECT and pressing ERROR RESET, it does the full fresh start, engine off. Otherwise it takes the last line: `DO FRESH START BUT DON'T TOUCH ENGINE`.

The computer may forget its programs, its checkpoints and its targets, but it will not decide on its own to shut down a burning engine. Only the crew can make it do that.

## 8. Something impossible happens

**The worst case.** A program reaches a state its author was sure could not exist. Whatever it does next was never designed.

**The code.** The AGC's decision instruction, CCS, branches four ways: positive, plus zero, negative, minus zero (its arithmetic has two zeros). Every CCS needs all four slots filled, even when only two can happen. In the jet-firing logic, the negative case cannot happen, and the author wrote down why, on the line that catches it anyway:

```
ZONE3		CCS	EDOT		# CHECK IF EDOT IS ZERO.
		CAF	BIT6		# FIRE A ONE-JET MINIMUM IMPULSE.
		TCF	RETURNTJ	# TJET = +0.
		TC	CCSHOLE		# CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.
		TCF	RETURNTJ	# TJET = +0.
```

<small>[TJET_LAW.agc:361-365](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TJET_LAW.agc#L361-L365)</small>

CCSHOLE raises alarm 1103, "UNUSED CCS BRANCH EXECUTED" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:969](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L969)), and gives up the program:

```
CCSHOLE		INHINT
		CA	Q
		TC	ABORT2
OCT1103		OCT	1103
```

<small>[ALARM_AND_ABORT.agc:183-186](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L183-L186)</small>

**What it does.** There are **22** of these traps in the program, most in its central machinery: ten in the Executive, three in the interpreter, five in the display code. The programmers trusted their reasoning, and they checked it anyway.

## 9. When the program gives up

**The worst case.** Some failures leave a program unable to continue without producing something wrong: math with no answer, two programs both trying to use one device. The program has to stop. But the spacecraft is still moving, and the crew still needs to know where they are.

**The code.** Giving up goes through POODOO:

```
POODOO		INHINT
		CA	Q
ABORT2		TS	ALMCADR
		INDEX	Q
		CAF	0
		TC	BORTENT
OCT77770	OCT	77770		# DON'T MOVE

		CAF	OCT35		# 4.35SPOT FOR GOPOODOO
		TS	L
		COM
		DXCH	-PHASE4
GOPOODOO	INHINT
		TC	BANKCALL	# RESET STATEFLG, REINTFLG, AND NODOFLAG.
		CADR	FLAGS
		CA	FLAGWRD7	# IS SERVICER CURRENTLY IN OPERATION?
		MASK	V37FLBIT
		CCS	A
		TCF	STRTIDLE
		TC	BANKCALL	# TERMINATE GRPS 1, 3, 5, AND 6
		CADR	V37KLEAN
		TC	BANKCALL	# TERMINATE GRPS 2, 4, 1, 3, 5, AND 6
		CADR	MR.KLEAN	#	(I.E., GRP 4 LAST)
		TCF	WHIMPER
STRTIDLE	CAF	BBSERVDL
		TC	SUPERSW
		TC	BANKCALL	# PUT SERVICER INTO ITS "GROUND" STATE
		CADR	SERVIDLE	# AND PROCEED TO GOTOPOOH.
```

<small>[ALARM_AND_ABORT.agc:155-182](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L155-L182)</small>

If the navigation job, SERVICER, is running, it is not killed. It is put into its "ground" state first, and the restart goes on around it:

```
		CAF	OCT33		# 4.33SPOT FOR GOPOOFIX
		TS	L
		COM
		DXCH	-PHASE4

		TCF	WHIMPER		# PERFORM A SOFTWARE RESTART AND PROCEED
					# TO GOTOPOOH WHILE SERVICER CONTINUES TO
					# RUN, ALBEIT IN A GROUND STATE WHERE
					# ONLY STATE-VECTOR DEPENDENT FUNCTIONS
					# ARE MAINTAINED.
```

<small>[SERVICER.agc:430-439](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L430-L439)</small>

**What it does.** The program clears its state, kills its restart groups and falls back to P00, the idle program. Navigation keeps running. The computer stops what it was doing, but it does not stop knowing where the spacecraft is.

The program's alarm table marks these with two stars: "A MORE SERIOUS ABORT CODE THAT RESULTS IN THE PROGRAM GOING TO R00" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:1025-1026](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L1025-L1026)). There are nine places where a programmer chose this:

| Code | The program's own words (alarm table) | Where | Code link |
|---|---|---|---|
| 1406 | BAD RETURN FROM ROOTPSRS (ignition algorithm only) | landing guidance, **before ignition** | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:101, 1422](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1422-L1426) |
| 607 | NO SOLN FROM TIME-THETA OR TIME-RADIUS | orbit (conic) math | [CONIC_SUBROUTINES.agc:1737-1739](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1737-L1739) |
| 430 | ACCELERATION OVERFLOW IN INTEGRATION | orbit integration | [ORBITAL_INTEGRATION.agc:330-332](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L330-L332) |
| 1302 | SQRT CALLED WITH NEGATIVE ARGUMENT | the interpreter | [INTERPRETER.agc:2533-2546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2533-L2546) |
| 105 | AOTMARK SYSTEM IN USE | telescope marks | [AOTMARK.agc:47-51](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOTMARK.agc#L47-L51) |
| 1206 | SECOND JOB ATTEMPTS TO GO TO SLEEP VIA KYBD AND DISPLAY PROGRAM | display code | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3181-3182](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3172-L3182) |
| 1501 | KEYBOARD AND DISPLAY ALARM DURING INTERNAL USE (NVSUB). ABORT | display code | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:2760-2761](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L2760-L2761) |
| 1502 | ILLEGAL FLASHING DISPLAY | display code | [DISPLAY_INTERFACE_ROUTINES.agc:780-781](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/DISPLAY_INTERFACE_ROUTINES.agc#L780-L781) |
| 1210 | TWO PROGRAMS USING DEVICE AT SAME TIME | attitude maneuver (`2 TRYING TO USE SAME DEVICE`) | [IMU_MODE_SWITCHING_ROUTINES.agc:854-860](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L854-L860) |

The table itself is at [ASSEMBLY_AND_OPERATION_INFORMATION.agc:905-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L905-L1030). It lists 1210 with one star, a restart, and one of its two call sites does restart; the other, in the attitude-maneuver code, gives up instead.

Even here the code gives way where it can. The square root gives up only on a clearly negative number. A tiny negative one, the kind rounding produces (smaller than 10<sup>−4</sup> in the routine's scaling), is treated as zero: "IF SO, CALL ANSWER ZERO." ([INTERPRETER.agc:2536-2539](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2533-L2546)).

## The ladder

Every alarm in the program goes through one of a dozen small routines in [ALARM_AND_ABORT.agc](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc). Sorting all 115 calls by routine shows how the programmers spread their answers:

| What the computer does | Routines | Places in the code |
|---|---|---|
| Lights the alarm lamp and carries on | ALARM, ALARM1, ALARM2, VARALARM, CURTAINS | 68 |
| Asks the crew and waits | PRIOLARM | 7 |
| Drops every job and restarts from checkpoints | BAILOUT, BAILOUT1 | 8 |
| Gives up the program, keeps navigating | POODOO, POODOO1 | 9 |
| "Cannot happen": alarm 1103, then gives up | CCSHOLE | 22 |
| Wipes its mission state and starts fresh | (inside the restart code) | 1 check |

The 115th call is WHIMPER, the last step of the give-up path itself.

Most answers are "carry on". The program quits in nine places of its own choosing. The worst failures of all, a dead engine or a dead computer, are not on this ladder: they belong to the abort switches, to a second computer (the Abort Guidance System, built by a different company, TRW, on different hardware; [NASA, *Computers in Spaceflight*](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html)), and to the crew.

## What it says about hope

**Carrying on is the default.** A spacecraft computer cannot stop and wait for help. Sixty-eight of the 115 alarms leave the program running: lose one sample, flag it, try again in two seconds.

**Stopping is decided by timing, not by how bad things are.** The same guidance failure is a quit before ignition and a skipped pass during the burn.

**The last thing to go is knowing where you are.** Navigation survives a give-up. Restarts rebuild the guidance and keep the engine lit. Only damaged checkpoints wipe the slate.

**Some holes were left open, and written down.** The thruster monitor's authors judged their case remote, documented the cure, and moved on.

**Some hopes were wrong.** Margaret Hamilton, who led the software effort at MIT, told how her young daughter, Lauren, crashed a simulation by selecting the prelaunch program, P01, in mid-mission ([MIT Technology Review, 2019](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/)). Hamilton wanted the program to guard against it. "Never would happen, they said," she recalled in 2001; the protection was not allowed, and a note went into the documentation instead: "Do not select PO1 mid course." (her spelling) <!-- DECIDED (owner 2026-12-03): "mid course", her written spelling; she also said "during flight" in the 2001 talk. --> ([AGC History Project conference](https://wayback.archive-it.org/9060/20230418124557/https://authors.library.caltech.edu/5456/1/hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm)). "It happened." On Apollo 8, on the way home from the Moon, Jim Lovell keyed a star number where a program number belonged, and the computer went into P01. The command module lost its platform alignment, its record of which way it was pointing; the crew realigned on the stars within about twenty minutes and finished the fine alignment about half an hour after the error ([Apollo 8 Flight Journal](https://apollojournals.org/afj/ap08fj/24day5_green.html), 106:27:28 to 107:00:38). Every team draws a line between "protect against it in code" and "train people not to". That line is a guess about people under stress.

**And the plan for what nobody foresaw was people.** On Apollo 14, probably a stray piece of solder floating inside the ABORT switch kept sending the abort signal before the descent ([Apollo Lunar Surface Journal](https://apollojournals.org/alsj/a14/a14.landing.html)). Had it fired after ignition, the computer would have aborted the landing. The rope could not change, but erasable memory could. Don Eyles, who had written the code that watched that switch, worked out a procedure that made the program believe an abort was already in progress, so it would ignore the switch: 61 keystrokes ([Eyles, "Tales"](https://www.doneyles.com/LM/Tales.html)). The crew keyed the first entry about four minutes before ignition and the rest in about the first 90 seconds of the burn, with the engine running.

## Your turn: plan for the worst

You lead the team. The program must fit in 36,864 words of memory that cannot be changed once it is woven, and work in 2,048 words that can ([Virtual AGC](https://www.ibiblio.org/apollo/ForDummies.html)). Every hour spent on failure code is an hour not spent on the guidance that has to work every time. People's lives depend on both.

**First, decide.** For each failure, what should the computer do: carry on, ask the crew, restart, give up the program, or wipe and start fresh? Then open the answer.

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
| 9 | The ascent engine loses thrust on the way up from the Moon | |
| 10 | After a restart, the two copies of a checkpoint disagree | |
| 11 | The jet autopilot is due to run again but its last run hasn't finished | |
| 12 | The star chosen for alignment can't be in the telescope's view | |

<details>
<summary>What the program that flew did</summary>

1. **Give up** (1406, POODOO, P00). Before ignition there is time to fix it.
2. **Carry on** (1406, ALARM; skip this pass's throttle and steering, hold attitude).
3. **Restart** (1202).
4. **Restart** (1203; the comment reads `NO ROOM IN THE INN`, [WAITLIST.agc:348](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/WAITLIST.agc#L348-L349)).
5. **Carry on**, without that reading (511, "LR NOT IN PROPER POS-ALARM-BYPASS UPDATE", [SERVICER.agc:786](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L786)).
6. **Carry on**: the answer is zero.
7. **Give up** (1302).
8. **Give up** (1210). The same code is a restart elsewhere, when two programs collide over the inertial platform's mode switching ([IMU_MODE_SWITCHING_ROUTINES.agc:839-842](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_MODE_SWITCHING_ROUTINES.agc#L839-L842)).
9. **Ask the crew** (Verb 97), then offer to relight.
10. **Wipe and start fresh** (1107).
11. **Restart** (2000; [P-AXIS_RCS_AUTOPILOT.agc:61-63](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P-AXIS_RCS_AUTOPILOT.agc#L61-L63)).
12. **Carry on** (404, "THIS STAR CANT BE LOCATED IN AOT FIELD", [P51-P53.agc:1456](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P51-P53.agc#L1456)).

</details>

**Then, divide the time.** You have 100 points of your team's time. Spread them, then compare with how much of the flown program each kind of work became (from the measure below).

| Work | Your points | Share of the flown program |
|---|---|---|
| Guidance, navigation, steering, displays: the path that has to work | | about 93% |
| Restart machinery and checkpoint tables | | about 3.4% |
| Checkpoint calls written into every critical program | | about 0.7% |
| Alarm routines, and the alarm checks scattered through the programs | | about 0.9% |
| Failure monitors (the RCS jet monitor) | | about 0.2% |
| Abort programs (P70, P71) | | about 0.8% |
| Feeding the backup computer | | about 0.3% |
| Self-test | | about 0.9% |
| Testing all of the above in simulation, with failures injected on purpose | | not in the code at all |

Lines of code are not hours. The restart code is small, but every author had to understand it, and none of it could be trusted until it had been broken on purpose, again and again, in simulation.

**Questions to sit with:**

- Who writes the failure code: the person who wrote the main path, who knows it best, or someone else, who doesn't share its blind spots? Apollo did both: checkpoints by every author, the backup computer by another company.
- Which failures do you hand to the crew, and which must the computer handle alone? What does a person need to see, and how many seconds will they have?
- Where do you draw the line between "protect against it in code" and "train people not to"? How would you have decided about P01?
- When do you stop adding protection? Klumpp's answer for one loop was eight tries. What is yours for the whole project?
- Which hole would you leave open, and how would you write it down so the people flying would know?

## How much of the program is for failure?

A plain count over the 89 program files of Luminary099. A "code line" is a line that is not blank, not a comment, and not an assembler directive (SETLOC, BANK, BLOCK, EBANK=, COUNT*). There are **38,675** of them.

| Files whose whole job is failure | Code lines | Share |
|---|---|---|
| ALARM_AND_ABORT | 137 | 0.4% |
| FRESH_START_AND_RESTART (also holds the normal program-change verb, V37, so this overstates) | 861 | 2.2% |
| RESTART_TABLES, RESTARTS_ROUTINE, PHASE_TABLE_MAINTENANCE | 467 | 1.2% |
| P70-P71 (abort programs) | 294 | 0.8% |
| RCS_FAILURE_MONITOR | 72 | 0.2% |
| AGS_INITIALIZATION (feeding the backup computer) | 133 | 0.3% |
| **Subtotal** | **1,964** | **5.1%** |
| AGC_BLOCK_TWO_SELF_CHECK (self-test) | 349 | 0.9% |
| **With self-test** | **2,313** | **6.0%** |

Scattered through the rest: 131 checkpoint calls and 115 alarm calls, each two lines (the call and its code word), about 490 lines more. All told, roughly **one code line in 15** is about failure (6.4% to 7.3%, without and with the self-test). This undercounts: many checks live inside the main path (the engine thrust check, DVMON, is part of SERVICER) and are not counted here.

The symmetry article counts P70-P71 as 319 instructions. This count is 294 because it also leaves out assembler directives.

The counts come from `tools/alarm_ladder.py` (add `--sites` to list every alarm call).

## Sources

- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), including its alarm table, "ALARM CODES FOR LUMINARY" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:905-1030](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L905-L1030)).
- William Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969, U.S. National Archives ([exhibit page](https://www.archives.gov/presidential-libraries/events/centennials/nixon/exhibit/nixon-online-exhibit-disaster.html)).
- [*Apollo 11 Mission Report*](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), MSC-00171, NASA, 1969: descent firing 756.3 s (p. 9-22), ascent firing 435 s (p. 9-27).
- NASA Manned Spacecraft Center, [*Apollo Spacecraft Liquid Primary Propulsion Systems*](https://ntrs.nasa.gov/api/citations/19700026405/downloads/19700026405.pdf), Working Paper No. 1195, 7 February 1966, pp. 2-3: the engines are pressure-fed and the propellants hypergolic.
- MIT Instrumentation Laboratory, [LUMINARY Memo #225](https://www.ibiblio.org/apollo/Documents/LUM225-PV_text.pdf) (P. Volante, 8 July 1971): causes of a hardware restart.
- Virtual AGC project, [AGC for dummies](https://www.ibiblio.org/apollo/ForDummies.html): memory sizes, the Abort Guidance System.
- NASA History Office, [*Computers in Spaceflight*, ch. 2](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html): the Abort Guidance System and TRW.
- [Engine History: the LM reaction control system](https://enginehistory.org/Rockets/RPE09.45/RPE09.45.shtml): sixteen thrusters in four clusters.
- Margaret Hamilton, [remarks at the AGC History Project conference](https://wayback.archive-it.org/9060/20230418124557/https://authors.library.caltech.edu/5456/1/hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm), MIT, 27 July 2001; [MIT Technology Review](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/), 16 August 2019.
- [Apollo 8 Flight Journal, day 5](https://apollojournals.org/afj/ap08fj/24day5_green.html): the P01 selection at 106:27:28 and the realignment.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), 2004; [Apollo Lunar Surface Journal, Apollo 14 landing](https://apollojournals.org/alsj/a14/a14.landing.html): the abort-switch workaround.
- Companion articles: [Math in Slices](03-math-in-slices.md), [Program Alarm](../04-program-alarm.md), and "Leaving the Moon" in [Two Spacecraft, One Program](../../article.md#leaving-the-moon-how-long-is-the-unhappy-path).
