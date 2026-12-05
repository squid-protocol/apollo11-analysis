---
title: "Math Against the Clock"
subtitle: "How Apollo 11 implemented priority scheduling, interrupts and overflows on a limited compute budget"
---

<!--
DRAFT for gitgalaxy.io: series post 5 ("The machine", 5 of 5), file 16. Planning copy, kept in the repo.
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 5. Math Against the Clock", with the owner's edits of
2026-12-03 evening (the 2 s vs 4 s question up front). Drafted 2026-12-04 from blog/03-math-in-slices.md (old post 5)
and the timing half of math-against-the-clock.md (old post 4). First draft 458293f; revised 2026-12-04 after four reviews (blog/reviews/post05-math-against-the-clock-2026-12-04.md).
Owner review 2026-12-05: new subtitle (the owner's); restructured as a story told side by side with modern practice
(time budgets, interrupts and deadlines, preemptive vs cooperative scheduling, timeouts and iteration caps, bounded
pools and 503s, load shedding and checkpoints). Modern claims are kept general (no stats, no named systems): post 15
(19-would-we-build-it-differently.md) owns Pathfinder, rate-monotonic scheduling, ARINC 653, F Prime/cFS, watchdogs,
crash-only software and Eyles's "could not shed load". "Overflow" in the subtitle is the code's own word: the alarm
table names 1201/1202 "EXECUTIVE OVERFLOW" (ASSEMBLY_AND_OPERATION_INFORMATION.agc:975-976). The SETITCTR stopgap
sentence ("BACK TO INITVEL FOR LUMINARY 1B") was cut from the prose; the line is still in the code block.
Owns (one home per fact): the conic price list (Kepler, Lambert, time-theta, time-radius, apsides); the twenty-pass caps
and Lambert's five-pass cap under SERVICER; KEPLOOP's bracket and POOR BUT VALID GUESS; the Executive and the priority
rule; Waitlist and READACCS; the interpreter's yield point; the conic one-job-at-a-time rule; core sets (8 LM / 7 CM)
and the stale "SEVEN SETS" comment; VAC areas (5, 220 words); what 1201 and 1202 mean; the restart mechanism;
the 131 checkpoint calls; the timetable vs priority comparison (condensed).
Links out (about four in the body): Every Bit Had a Price (fixed point, POLY); A Computer Inside the Computer (the
interpreter); Program Alarm (1202 on the day, Noun 68, the descent job list, the 13% drain); Carry On (the alarm
ladder, CCSHOLE, what a fresh start does); Does the Apollo 11 Architecture Stand Up (the modern verdict).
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
METHODS PAGE additions (2026-12-04 review):
- The stale comment: EXECUTIVE.agc:162 "SEVEN SETS OF ELEVEN REGISTERS EACH" over NO.CORES DEC 7 (eight sets, 12 words,
  :323). DEC 6 (seven sets) in Comanche 055 and every Colossus/Comanche/Artemis build here, and in Sundance306ish (Apollo 9
  LM, a reconstruction); DEC 7 from Luminary 069 on. The comment is the older count, carried along.
- Basic-code NEWJOB checks outside EXECUTIVE/INTERPRETER: 3 (R30.agc:281, P20-P25.agc:2720, self-check); R30's comment
  reads "WITHOLD V16 N44" [sic].
- Kepler's guess variable is named "XKFPNEW" [sic] in the comment at CONIC_SUBROUTINES.agc:96; the variable is XKEPNEW.
- READACCS nudges T5 so a DAP interrupt falls "APPROXIMATELY 70 MILLISECONDS" after it (SERVICER.agc:88-97).
- Lambert callers: SETITCTR is reached from INITVEL (P34-P35,_P74-P75.agc:1248). INITVEL callers: P31
  (LAMBERT_AIMPOINT_GUIDANCE.agc:134), P34/P35 (P34-P35,_P74-P75.agc:756), S40.1B (P40-P47.agc:782, before AVEG),
  and S40.9 via HAVEGUES (P40-P47.agc:1155-1169; PRIO10 FINDVAC at :524-528, header :1124-1126). S40.9 runs with
  AVEGFLAG set, so 5 tries.
- SOLNSW: set by SUFFCHEK (CONIC_SUBROUTINES.agc:1536-1546, SETGO SOLNSW INITV); tested only inside CONIC_SUBROUTINES
  (:1374, :1549, :1679, :1684).
- Interpreter yield: DANZIG skips the NEWJOB test when an op code is left over from the last pair (INTERPRETER.agc:88-93),
  so once per instruction word.
- The conic header rule (:63-65) reads "SINCE THE SUBROUTINES (EXCEPT KEPLER) USE COMMON SUBROUTINES ..."; Kepler has its
  own warning (:131-133), which the body quotes. INTSTALL guards the CSMCONIC/LEMCONIC entrances only.
- Checkpoint split: 120 TC PHASCHNG + 10 TC 2PHSCHNG + 1 TC PHSCHNGA (plus 9 TC FASTCHNG = 140); Comanche 055 138.
- The emulator's orbit job is a stand-in: R30's V82GON1 (R30.agc:292-334) computes with the time-of-free-fall routines,
  not Kepler.
-->

<p class="track">The machine · 5 of 5</p>

> **Draft.** Code quotes come from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. Mission times are from the Apollo 11 Mission Report, in US Eastern time. Numbers from our emulator are model output and are labeled.

![Rendezvous and docking, Apollo 11, mission time 128:03:00, Monday 21 July, 5:35 PM EDT. The lunar module computer (Luminary 099) runs P20 radar tracking, then P32 CSI, P33 CDH, P34 TPI and P35; the command module computer (Comanche 055) runs P20 tracking and P72-P75 to check Eagle's burns.](img/stills/phase-09.png)

Hal Laning, who designed the Apollo Guidance Computer's Executive at MIT, avoided the usual way of sharing a computer's time, a fixed timetable with a slot for every job. In his design, jobs took turns by rank, and a long calculation could take as many turns as it needed.

One routine works out what velocity will carry a spacecraft from here to there in a given time, a question called Lambert's problem; it aimed the lunar module's rendezvous burns. It carries a stopwatch in its header, and a few lines down it makes a promise: "TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS." Twenty tries at its own prices come to about 4.3 seconds of computing, on an otherwise idle machine. The navigation it shared the machine with ran every two seconds of clock time, and the processor spent much of every beat on other work.

```
# ... THE AGC COMPUTATION TIME IS APPROXIMATE-
# LY .105 SECONDS FOR INITIALIZATION, .069 SECONDS FOR FINAL COMPUTATIONS, PLUS .205 SECONDS FOR EACH ITERATION.
```

<small>[CONIC_SUBROUTINES.agc, lines 192-193](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L191-L193); the promise is at [line 226](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L223-L226)</small>

A busy website faces the same squeeze. Visitors arrive faster than the servers can answer them, the line grows, and something has to give. Today the answers have familiar names: a time budget for each piece of work, interrupts for what cannot wait, a scheduler that ranks the rest, and a plan for what to drop under load. The programmers at MIT needed every one of them on a single small processor, and they wrote the software for each one themselves.

## A time budget for every calculation

A video game draws a new picture, a frame, about every 16 milliseconds to run at 60 frames a second. Its programmers measure what each piece of work costs, because a frame that runs late is a stutter the player sees. MIT's programmers kept the same kind of budget, worked out by hand and written into the code.

The conic subroutines, the part of the program that handles orbits, state the cost of each main routine. Kepler's routine, for example, calculates where a spacecraft will be after a given time, and prices itself in three parts: a fixed cost to set up, a cost for each try, and a fixed cost to finish.

| Routine | What it answers | Price in the comment |
|---|---|---|
| Kepler | Where will the spacecraft be after this much time? | .061 s + .083 s per try + .065 s |
| Lambert | What velocity gets me there in this much time? | .105 s + .205 s per try + .069 s |
| Time-theta | How long to travel this far around the orbit? | .292 s |
| Time-radius | How long to reach this distance from the center? | .363 s |
| Apsides | How high and how low does this orbit go? | .103 s |

<small>Sources: [Kepler](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L95-L96), [Lambert](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L192-L193), [time-theta](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L311), [time-radius](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L420), [apsides](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L537)</small>

<!-- EDITOR: hero figure here, a "receipt" (static SVG, alt text): one bar per routine at its fixed price; Kepler at 1 and 20 tries; Lambert at 1, 5 and 20 tries; a vertical line at 2 s labelled "one navigation beat (clock time)". -->

Every price says "approximately". These are estimates written for other programmers, who needed to know whether an answer would be ready before a burn, or before the crew wanted it on the display. [Every Bit Had a Price](15-every-bit-had-a-price.md) covers how the numbers themselves were stored, with no decimal point in the hardware.

## Interrupts and a two-second deadline

The lunar module's computer split its work into two kinds. A *task* was a few instructions the computer had promised to run at a set time. The program kept the list of them in memory, a list called the *Waitlist*. When the next one fell due, a hardware counter raised an *interrupt*, and the task ran in place of whatever had been running. Modern computers still work this way, with timers and devices that interrupt the processor the way a doorbell interrupts whoever is home.

Code run by an interrupt is kept short, because nothing else runs while it does, and Apollo's tasks were short for the same reason. The longer work went to *jobs*, which come in the next section.

The most important task in powered flight was READACCS. Every two seconds it read the accelerometers, started a job called SERVICER to do the real work, and booked itself again two seconds on ([SERVICER.agc, lines 82 and 106-109](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L80-L109)). SERVICER was the navigation and guidance of powered flight. Each pass took the reading, worked out where the spacecraft was and how fast it was going, and computed the next steering and throttle commands. A modern engineer would call this a hard real-time deadline. The reading has to happen on time, every time, or the steering goes wrong.

## Priority scheduling: taking turns by rank

A part of the program called the *Executive* gave each job a *priority*, a number, and the jobs took turns by rank. Don Eyles, who wrote much of the landing software, describes the effect: "This system gave the illusion that jobs ran simultaneously, although of course they merely took turns."

The turns were *cooperative*. A job kept the processor until it chose to pause, so even a higher-ranked newcomer waited until the running job went to sleep, ended, or stopped to check. A modern operating system usually works differently. When a timer interrupt fires, it can stop the running program at almost any instruction and hand the processor to a more urgent one, which is called *preemptive* scheduling.

To get the running job's attention, a more urgent newcomer raises a flag called NEWJOB, and the running job checks it from time to time; the next section shows where.

<details class="curious">
<summary>For the curious: how a newcomer gets its turn</summary>

**1. Where is a job's rank kept?** In the PRIORITY register of the job's core set (the next fold but one shows the core sets). Ranks are octal numbers placed high in the word: `PRIO20` is `BIT14`, 20000 in octal ([FIXED-FIXED_CONSTANT_POOL.agc, line 257](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L257)), so rank *n* sits at *n* × 1000 octal, *n* × 512 in decimal. That leaves the low nine bits free, and the Executive uses them: it stores the VAC area's "ADDRESS OF THE FIRST WORD OF IT IN THE ... LOW NINE BITS OF THE PRIORITY WORD." ([EXECUTIVE.agc, lines 154-158](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L154-L158))

**2. What does the Executive do when a new job arrives?** It finds the newcomer a core set, stores its location, and then compares ranks:

```
SETLOC          DXCH    NEWLOC          # SET UP THE LOCATION REGISTERS FOR THIS
                INDEX   LOCCTR
                DXCH    LOC
                INDEX   NEWJOB          # THIS INDEX INSTRUCTION INSURES THAT THE
                CS      PRIORITY        # HIGHEST ACTIVE PRIORITY WILL BE COMPARED
                AD      NEWPRIO         # WITH THE NEW PRIORITY TO SEE IF NEWJOB
                EXTEND                  # SHOULD BE SET TO SIGNAL A SWITCH.
                BZMF    ENDFIND
                CA      LOCCTR          # LOCCTR IS LEFT SET AT THIS CORE SET IF
                TS      NEWJOB          # THE CALLER WANTS TO LOAD ANY MPAC
                TCF     ENDFIND         # REGISTERS, ETC.
```

<small>[EXECUTIVE.agc, lines 194-204](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L194-L204)</small>

`INDEX NEWJOB` aims the next instruction at the core set NEWJOB names: a job already waiting to take over, if there is one, or else core set 0, which always holds the running job. `CS PRIORITY` loads minus that job's priority word, `AD NEWPRIO` adds the newcomer's, and `BZMF` ("branch if zero or minus") leaves for ENDFIND when the newcomer does not rank higher. Otherwise the newcomer's core set goes into NEWJOB, and that is the flag.

**3. A worked case.** SERVICER is running at rank 20 when the crew presses a key. The keyboard interrupt starts the job CHARIN at `CHRPRIO`, "OCT 30000" ([KEYRUPT,_UPRUPT.agc, lines 51-54](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/KEYRUPT,_UPRUPT.agc#L51-L54); [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, line 3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428)). In octal, with *a* and *b* the low nine bits of each word:

(30000 + *b*) − (20000 + *a*) = 10000 + (*b* − *a*)

10000 octal is 4,096, and *b* − *a* is less than 512 either way, so the sum is positive. `BZMF` does not branch, and NEWJOB now names CHARIN's core set. A newcomer at rank 7 gives 07000 − 20000 = −11000 octal, −4,608 give or take the low bits: `BZMF` branches and the flag stays down. The low bits can only decide between two equal ranks.

**4. Then what?** The flag is up, but the running job keeps the processor until it next looks at NEWJOB (the interpreter does so on every new word, shown below), goes to sleep, or ends.

</details>

A few of the ranks in the lunar module, highest first:

| Priority | Job |
|---|---|
| 32 | Reading the landing radar |
| 30 | Handling the crew's keystrokes |
| 21 | Sending gyro corrections ("PRIO GREATER THAN SERVICER") |
| 20 | SERVICER, navigation and guidance |
| 10 | Re-aiming a rendezvous burn while it is under way |
| 7 | Orbit figures for the crew's display ("LESS THAN LAMBERT") |

<small>Sources: [SERVICER.agc:690](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L690); [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428); [IMU_COMPENSATION_PACKAGE.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_COMPENSATION_PACKAGE.agc#L111); [SERVICER.agc:106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106-L109); [P40-P47.agc:524-528](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P40-P47.agc#L524-L528); [R30.agc:275](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L275)</small>

<!-- EDITOR: figure here, the priority ladder (static SVG, alt text): 32, 30, 21, 20, 10, 7, with Waitlist tasks and the autopilot's interrupts drawn above every job. Do not add the full descent job list; Program Alarm owns it. -->

The crew's keystrokes ranked above navigation and guidance. The autopilot that held the spacecraft's attitude, which way it pointed, did not appear on this ladder at all; it ran in timer interrupts, above every job. That ordering matters on landing day, and [Program Alarm](04-program-alarm.md) tells how.

## Long math in slices

A long solve never had to fit inside one beat. It ran at a low rank in whatever time the higher jobs left, a slice at a time. Under cooperative scheduling, that works only if the long code gives way often.

The *interpreter* made sure it did. Most of the orbit math was written in a compact made-up language for vectors and matrices, and the interpreter carried it out ([A Computer Inside the Computer](09-computer-inside.md) explains why). That language packed two operations into each word of memory. Each time the interpreter fetched a new word, it checked the flag:

```
                CCS     NEWJOB                  # SEE IF A JOB OF HIGHER PRIORITY IS
                TCF     CHANG2                  # PRESENT, AND IF SO, CHANGE JOBS.
```

<small>[INTERPRETER.agc, lines 92-93](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L87-L93)</small>

So the orbit math could give way to a more urgent job every couple of operations. A Kepler or Lambert solve could stop halfway through a try and resume later with its working numbers intact.

Pausing a solve was allowed; running two at once was not, because Kepler kept its working numbers in fixed places in memory. So its entrances had a lock, which a modern programmer would call a *mutex*: it let in one job at a time, and the solve inside could still be paused.

<details class="curious">
<summary>For the curious: the rule, used both ways</summary>

**1. Could code count on not being interrupted?** Between two checks, yes, and programmers relied on it. The orbit display fetches the position (RN) and velocity (VN) with no check between them, so the two come from the same update. Its comment says the arrangement "HOLDS OFF CCS NEWJOB BETWEEN RN AND" VN ([R30.agc, lines 294-296](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L294-L296)).

**2. Why could two jobs not share Kepler?** Its header warns that "AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE / THE INTERRUPTED JOB" ([CONIC_SUBROUTINES.agc, lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L131-L133)).

**3. How was the second job kept out?** The lunar module's two entrances to Kepler, CSMCONIC and LEMCONIC, first call INTSTALL ([INTEGRATION_INITIALIZATION.agc, lines 532-544](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L532-L544)). INTSTALL is the lock: a test, and further down, the claim.

```
INTSTALL        EXIT
                CA      RASFLAG
                MASK    INTBITAB        # IS THIS STALL AREA FREE
                EXTEND
                BZF     OKTOGRAB        # YES
## Page 1220
                CAF     WAKESTAL
                TC      JOBSLEEP
...
OKTOGRAB        CAF     INTFLBIT
                INHINT
                ADS     RASFLAG
```

<small>[INTEGRATION_INITIALIZATION.agc, lines 792-799 and 835-837](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L792-L837)</small>

`MASK INTBITAB` picks the stall-area bits out of the flag word RASFLAG, and `BZF` ("branch if zero") goes to OKTOGRAB when they are clear, where `ADS RASFLAG` sets them. If they are set, the caller goes to sleep with `JOBSLEEP`, and its wake-up address `WAKESTAL` is "CADR INTSTALL +1" (line 840): a woken job runs the test again instead of assuming the lock is free. When the holder finishes, INTWAKE wakes every job sleeping on that address and then clears the bits, "RELEASE STALL AREA" ([lines 824-834](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L824-L834)).

**4. Why is a separate test and claim safe?** Between `BZF OKTOGRAB` and `ADS RASFLAG` there is no `CCS NEWJOB`, so no other job can run in between, and the claim itself is made with interrupts off (`INHINT`). A modern lock needs a special atomic instruction, such as compare-and-swap, because another processor or a preemptive switch can strike between the test and the claim. Cooperative scheduling made the plain sequence enough.

</details>

## A cap on every search

Kepler's equation has no formula that gives the answer directly, so the computer searches. It keeps a range of guesses and narrows the range each pass.

The search is not allowed to run forever. Kepler allows twenty passes, about 1.8 seconds of computing at its own prices, and then takes what it has. Modern software caps its searches the same way, and gives up on a slow request after a set time, a *timeout*. Both trade a perfect answer for a wait with an upper limit.

<details class="curious">
<summary>For the curious: one search, pass by pass</summary>

**1. What is it solving?** Given a position, a velocity and a time, where the spacecraft will be. The unknown is not an angle. The header calls it the "ROOT X OF KEPLERS EQN IN SQRT(METERS)", and one routine covers any orbit, "CIRCULAR, ELLIPTIC, PARABOLIC, HYPERBOLIC, OR RECTILINEAR" ([CONIC_SUBROUTINES.agc, lines 76-81 and 115](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L76-L115)). Textbooks call this the universal-variable form of Kepler's equation.

**2. What does it know about the orbit before it starts?** One number, ALPHA. The code computes C2 = R·V²/μ − 1 and then ALPHA = (1 − C2)/R ([lines 624-638](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L624-L638)). Multiplied out, that is 2/r − v²/μ, the vis-viva equation's 1/a: one over the orbit's semi-major axis. It is positive for an ellipse, zero for a parabola and negative for a hyperbola.

**3. Where does the search start?** From a guess handed in by the caller. A good first guess means few passes; a guess that broke the rules was reset "BY KEPLER TO A POOR BUT VALID GUESS." ([lines 117-118](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L115-L118)) The range around it runs from zero to XMAX, and the comment notes that the "MAXIMUM X DEPENDS ON TYPE OF CONIC" ([line 640](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L640)).

**4. What does one pass do?**

```
KEPLOOP         DLOAD   DSQ
                        X               # X=XKEP
                NORM    PUSH            # 0D=XSQ (+34 OR +32 -N1)       PL AT 2
                        X1
                DMP     SRR*
                        ALPHA
                        0 -6,1
                STCALL  XI              # XI=ALPHA XSQ (+6)
                        DELTIME
                BOV     BDSU
                        TIMEOVFL        # UNLIKELY
                        TAU.
                STORE   DELT            # DELT=DELINDEP
                ABS     BDSU
                        EPSILONT
                BPL     DLOAD
                        KEPCONVG
```

<small>[CONIC_SUBROUTINES.agc, lines 711-727](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L711-L727)</small>

It squares X, multiplies by ALPHA to get XI, and calls DELTIME, which turns the guess into a flight time T. Then `BDSU TAU.` gives DELT = TAU − T, the miss between the time wanted and the time this guess gives. If |DELT| is within EPSILONT, `BPL KEPCONVG` leaves the loop.

**5. How close is close enough?** EPSILONT is |TAU| times `BEE22` ([lines 700-705](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L700-L705)), and BEE22 is "1.0 B-22", 2⁻²² ([line 1093](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1093)). So the flight time has to be right to one part in 2²² = 4,194,304. For a one-hour coast, 360,000 centiseconds:

360,000 ÷ 4,194,304 = 0.086 centiseconds, under a millisecond.

**6. How does a pass choose the next guess?** With a secant step ([lines 728-740](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L728-L740)): the last change in X, times the miss, over how much the flight time moved last pass,

ΔX(new) = ΔX × DELT ÷ (T − TC)

where TC is the previous pass's flight time. Then it moves one side of the range to the current X, "MOVE MAX BOUND IN" or "MOVE MIN BOUND IN" ([lines 744](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L744) [and 764](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L764)). If the step would carry X past the bound it is heading for, it goes nine tenths of the way to that bound instead (`DP9/10`, [lines 755-760](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L755-L760)).

**7. When does it stop?** The counter is set as Kepler starts, counted down after every pass, and tested:

```
                UNIT    SSP
                        ITERCTR
                        20D
...
BRNCHCTR        RTB     BHIZ
                        CHECKCTR
                        KEPCONVG
                GOTO
                        KEPLOOP         # ITERATE
...
CHECKCTR        CS      ONE
                INDEX   FIXLOC
                AD      ITERCTR
                INDEX   FIXLOC
                TS      ITERCTR
                TS      MPAC
                TC      DANZIG
```

<small>[CONIC_SUBROUTINES.agc, lines 613-615, 779-783 and 1016-1022](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L613-L1022)</small>

`SSP` stores 20 in ITERCTR. Each pass, `RTB CHECKCTR` adds minus one to it and leaves the result in MPAC, and `BHIZ` ("branch if the high part is zero") goes to KEPCONVG when it reaches zero. At the header's prices, twenty passes cost

0.061 + 20 × 0.083 + 0.065 = 1.786 seconds,

about 1.8 seconds of computing, and no more. Lambert at its own prices: 0.105 + 20 × 0.205 + 0.069 = 4.274 seconds for twenty tries, and 0.105 + 5 × 0.205 + 0.069 = 1.199 seconds for five.

</details>

### Five tries when the clock is running

Lambert's cap is set by its caller, and it depends on whether the clock is running. In the lunar module's program, every call of LAMBERT comes from a single routine, SETITCTR.

<details class="curious">
<summary>For the curious: the code that sets the cap</summary>

```
SETITCTR        SSP     BOFF            # SET ITERCTR FOR LAMBERT CALLS.  THIS
                        ITERCTR         # CODING BELONGS IN INITVEL AND IS HERE
                        20D             # FOR PURPOSES OF A ONE-MODULE
                        AVEGFLAG        # REMANUFACTURE ONLY.  CODING SHOULD
                        LAMBERT         # BE MOVED BACK TO INITVEL FOR LUMINARY 1B
                SSP     GOTO
                        ITERCTR
                        5
                        LAMBERT
```

<small>[ORBITAL_INTEGRATION.agc, lines 866-874](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L866-L874)</small>

`SSP` stores a number, and `BOFF` jumps if a flag is off. So the code stores twenty in the try counter, then tests AVEGFLAG, the flag that says SERVICER's two-second navigation is running ([FLAGWORD_ASSIGNMENTS.agc, line 813](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FLAGWORD_ASSIGNMENTS.agc#L812-L813)). If the flag is off, it jumps straight to Lambert with twenty tries. If it is on, it falls through, stores five instead, and then goes to Lambert. Five tries cost about 1.2 seconds instead of 4.3.

</details>

The callers show why. Planning a rendezvous while coasting runs with the beat off and gets twenty tries. Only one caller runs with the beat on. During a burn aimed by Lambert, a job at priority 10 re-solves the problem to keep the aim current, and its header says it does so "EVERY TWO / COMPUTATION CYCLES (4 SECONDS)" ([P40-P47.agc, lines 1124-1126](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P40-P47.agc#L1124-L1126)). It starts each solve from the last answer, so a few tries are enough, and five tries take about 1.2 seconds of a 4-second cycle. The comment on SETITCTR gives no reason for the five; this is our reading of the code around it.

When the tries run out, Lambert checks whether its last answer is close enough, and if not, it sets a switch meaning "no solution" ([CONIC_SUBROUTINES.agc, lines 1536-1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1536-L1546)). It still produces a velocity, and in the lunar module's program nothing outside the conic routines reads that switch, so the last answer is used. We know of no record of a flight solve that used all twenty tries; the 4.3 seconds is the budgeted worst case, not a measured one.

### Watch it

We built an emulator of the Executive for this series, with the ranks above, a two-second READACCS and the job slots described below. Its orbit job is a stand-in chosen to show the slicing, since no orbit job ran during the real descent ([methods](methods/05-math-against-the-clock.md)).

<!-- EDITOR: still image or short looping GIF here (alt text), linking to the emulator. Owner call: iframe or link (publisher: link plus still). -->

[Open the emulator](../emulator/index.html), press **Coasting**, then **Powered descent**, and watch the orbit job's strip. In our runs the stand-in's 0.28 seconds of computing per solve stretched to about a second of clock time, in about six pieces.

The emulator's **Scheduler design** switch runs the same load under three designs: the one that flew, a fixed timetable, and "variable SERVICER" (both come up at the end of this post). The two that never flew are our sketches, and the methods page lists what they assume.

## Overflow: when the queue fills

A website's servers can work on only so many requests at once. The rest wait in line. When the line is full, the site turns visitors away, often with a page that says "503 Service Unavailable", like a restaurant that stops taking names. The limit is there on purpose, since a line with no limit grows until the machine runs out of memory.

The lunar module's computer had the same kind of fixed pool. A job that is waiting still needs somewhere to keep its place: where it was in its program, its priority, a few working numbers. The Executive kept these in a *core set*, and the lunar module had eight, "EIGHT SETS OF 12 REGISTERS EACH" ([ERASABLE_ASSIGNMENTS.agc, line 395](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395)). A job written for the interpreter also needed a *VAC area*, a scratch pad for its vectors, and there were five ([lines 444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)). SERVICER asks for both, VAC area first.

A job that asks for a sixth VAC area, when all five are taken, sets off alarm 1201. A job that asks for a ninth core set sets off alarm 1202. The computer's own table of alarms names both "EXECUTIVE OVERFLOW" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, lines 975-976](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L975-L976)). Either one means more work was waiting than the computer had room to hold. They are the computer's 503. [Program Alarm](04-program-alarm.md) tells the landing on which both went off.

<details class="curious">
<summary>For the curious: where the two alarms sit in the code</summary>

Both searches use CCS, the computer's four-way test; [Carry On](12-carry-on.md) explains it. Here it is enough that CCS on a positive number takes the next word and on zero skips one.

**1. Where does 1201 come from?** From the search for a VAC area:

```
FINDVAC2        TS      EXECTEM1        # (SAVE CALLER'S BANK FIRST.)
                CCS     VAC1USE
                TCF     VACFOUND
                CCS     VAC2USE
                TCF     VACFOUND
                CCS     VAC3USE
                TCF     VACFOUND
                CCS     VAC4USE
                TCF     VACFOUND
                CCS     VAC5USE
                TCF     VACFOUND
                LXCH    EXECTEM1
                CA      Q
                TC      BAILOUT1
                OCT     1201            # NO VAC AREAS.
```

<small>[EXECUTIVE.agc, lines 138-152](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L138-L152)</small>

Each VAC area has a use register in front of it ([ERASABLE_ASSIGNMENTS.agc, lines 444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)). A fresh start fills each one with its own address, a positive number ([FRESH_START_AND_RESTART.agc, lines 529-538](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L529-L538)), and a job that takes the area writes a zero there, "RESERVE THIS VAC AREA BY STORING A ZERO" ([EXECUTIVE.agc, line 154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L154)). So each `CCS` either finds a positive number and jumps to VACFOUND, or finds zero and skips to the next test. Five zeros in a row reach `TC BAILOUT1` and `OCT 1201`.

**2. And 1202?** From the search for a core set, which runs for every job, VAC area or not:

```
NOVAC2          CAF     ZERO            # NOVAC ENTERS HERE.  FIND A CORE SET.
                TS      LOCCTR
                CAF     NO.CORES        # SEVEN SETS OF ELEVEN REGISTERS EACH.
NOVAC3          TS      EXECTEM2
                INDEX   LOCCTR
                CCS     PRIORITY        # EACH PRIORITY REGISTER CONTAINS -0 IF
                TCF     NEXTCORE        # THE CORRESPONDING CORE SET IS AVAILABLE.
NO.CORES        DEC     7
                TCF     NEXTCORE        # AN ACTIVE JOB HAS A POSITIVE PRIORITY
...
NEXTCORE        CAF     COREINC
                ADS     LOCCTR
                CCS     EXECTEM2
                TCF     NOVAC3
                LXCH    EXECTEM1
                CA      Q
                TC      BAILOUT1        # NO CORE SETS AVAILABLE.
                OCT     1202
```

<small>[EXECUTIVE.agc, lines 160-168 and 206-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L160-L213)</small>

A free core set holds −0 in its PRIORITY register, an active job a positive number and a sleeping job a negative one (the comments on lines 165-169). `CCS PRIORITY` skips three words on −0, which lands on CORFOUND, just past this excerpt; positive and negative both go to NEXTCORE. The fourth case, +0, never occurs, so the word where it would land holds a number instead of an instruction: `NO.CORES DEC 7`, the starting count that `CAF NO.CORES` loads.

**3. How many core sets does it try?** NEXTCORE moves to the next set (`COREINC` is "DEC 12", 12 registers per set; [line 323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323)) and counts down with `CCS EXECTEM2`. The count starts at 7, and the search tries a core set at each count from 7 down to 0, eight in all, before `TC BAILOUT1` and `OCT 1202`. The comment on [line 162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162), "SEVEN SETS OF ELEVEN REGISTERS EACH", is out of date: the code tries eight sets of 12, and a fresh start marks eight free ([FRESH_START_AND_RESTART.agc, lines 516-524](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L516-L524)).

**4. How much memory is the pool?** Eight core sets of 12 words is 96 words. Five VAC areas of 43 words, each with its use register, is 5 × 44 = 220, the "(220D)" in the heading of the memory list. Together, 316 of the 2,048 words of writable memory, about 15%.

</details>

Nothing in READACCS asks whether the last SERVICER has finished; every two seconds it starts a new one.

**1. What if a pass runs long?** If a pass needs more time than the higher jobs leave it, the next copy starts before the last is done.

**2. Why can't the new copy push the old aside?** Both copies have priority 20, so neither outranks the other. The old copy still holds its core set and its VAC area.

**3. What if it keeps happening?** Copies pile up, one more every beat.

**4. When does it end?** When a request finds no room: alarm 1201 or 1202.

Our emulator shows the same pile-up. In its overload setting, which leaves navigation almost no spare time, the first alarm came about 8 seconds in and then one about every 13 seconds. That is model output; the real landing-day load is in [Program Alarm](04-program-alarm.md).

<details class="curious">
<summary>For the curious: how we know READACCS never checks</summary>

**1. Did the program know when the beat was running?** Yes. SETITCTR, above, checks it before choosing Lambert's cap.

**2. What does READACCS do every two seconds?** We read the whole task, lines 78 to 147. These are the lines that matter:

```
GOREADAX        TC      GNUTFAZ5
                CA      2SECS           # WAIT TWO SECONDS FOR READACCS
                TC      VARDELAY
...
                TC      PIPASR          # READ THE PIPAS.
...
                CA      PRIO20
                TC      FINDVAC
                EBANK=  DVCNTR
                2CADR   SERVICER        # SET UP SERVICER JOB
...
                CA      FLAGWRD7
                MASK    AVEGFBIT
                EXTEND
                BZF     AVEGOUT         # AVEGFLAG DOWN - SET UP FINAL EXIT
...
MAKEACCS        CA      FOUR
                TCF     GOREADAX        # DO PHASE CHANGE AND RECALL READACCS
```

<small>[SERVICER.agc, lines 81-148](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L81-L148)</small>

`PIPASR` reads the accelerometers. `CA PRIO20` and `TC FINDVAC` then ask the Executive for a new SERVICER job, with a VAC area and a core set, whatever the last SERVICER is doing. The only test after that is AVEGFLAG, the flag that says navigation is wanted; if it is down, READACCS winds up. Otherwise, after setting up the landing radar's readings when they are wanted (lines 120-146), MAKEACCS jumps back to GOREADAX, which books READACCS again with `VARDELAY` after `2SECS`, which is "DEC 200" centiseconds ([FIXED-FIXED_CONSTANT_POOL.agc, line 121](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L121)).

**3. So what happens when a pass runs long?** Nothing in this code asks whether the last SERVICER finished. Each unfinished copy keeps one of the five VAC areas and one of the eight core sets from the fold above, and a new copy asks for more every 200 centiseconds, until FINDVAC finds no VAC area (1201) or no core set (1202).

**4. What would a modern program do?** Many modern control programs check whether the last cycle finished and report or skip a late one.

</details>

## Load shedding: restart and keep what matters

An overloaded modern service sheds load. It drops the least important work so that the most important keeps running. A worker that crashes is restarted. Long jobs save checkpoints so a restart costs minutes of work instead of the whole run.

Apollo 11's computer did both at once. Its alarm routine records the code and ends in a jump to ENEMA, the *software restart* ([ALARM_AND_ABORT.agc, lines 149-154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L149-L154)). The restart leaves the program in memory, along with the spacecraft's position and velocity, the flags and every other stored number. The autopilot's interrupts keep running. So it is not a reboot. The restart empties the Waitlist, then marks every core set and VAC area free.

> `CS ZERO # MAKE ALL EXECUTIVE REGISTER SETS` / `TS PRIORITY # AVAILABLE.` ... `CAF VAC1ADRC # MAKE ALL VAC AREAS AVAILABLE.` ([FRESH_START_AND_RESTART.agc, lines 516-534](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L516-L534))

Then it brings some of the work back. Programs that mattered had been leaving *checkpoints* as they ran. Each checkpoint is a call that records, in a small table, which step a group of work has reached and where to start it again. The restart checks the table against its own backup copy and restarts every group that has a step recorded, from that step ([lines 332-343](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L332-L343)). SERVICER's very first instruction is a checkpoint, `SERVICER TC PHASCHNG # RESTART REREADAC + SERVICER` ([SERVICER.agc, line 184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L184)). So after a restart the accelerometers are read again and one navigation job starts again, and the pile of unfinished copies is gone.

Work without a checkpoint was the load that got shed. The orbit display program has no checkpoint call at all, so a half-finished orbit solve was dropped with all its slices, and a display the crew had keyed in had to be keyed again. The lunar module's program has 131 checkpoint calls, in 21 of its files.[^checkpoints] Each one is a decision, made years before the landing, about what to keep. [Carry On](12-carry-on.md) covers what else can end in a restart, and what the deeper "fresh start" clears.

[^checkpoints]: We counted every call of the three checkpoint routines, comments excluded.

## Timetable or priority

In the fixed timetable Laning avoided, every piece of work gets a fixed slot in a fixed cycle and runs in order. Eyles calls that a "boxcar" executive and gives Laning's reasons. "A boxcar executive is painful to implement because computations must be broken up arbitrarily. ... Worst of all, a boxcar executive is a brittle system during operation. It breaks down completely as soon as any function takes longer than the time it is allocated." In a timetable the price list would have been a contract. Under priority it was an estimate, and a routine finished in as many slices as it took. Eyles names the cost of that freedom too: the system "was not deterministic in the sense that what executed when could be determined a priori".

The program that flew mixed the two. Jobs took turns by rank, but navigation was tied to a timetable, READACCS every two seconds whether or not the last pass was done. That mix is how a shortage of time could become a shortage of room. The timed half kept handing over work, and the ranked half ran out of places to queue it.

Eyles and his colleagues later worked out "variable SERVICER, in which the guidance period was allowed to stretch if it needed to", so navigation could never pile up behind itself. It never flew.

Designers of real-time software still weigh the same trade, and [the series' last post](19-would-we-build-it-differently.md) follows it into today's flight software.

The flown mix had no way to stretch the beat, so an overrun that went on would end in a restart. That restart kept the spacecraft's numbers, the checkpoints said what to bring back, and work without one was dropped. The restart waited in the rope for a beat that ran long.

---

**Next:** [Program Alarm](04-program-alarm.md)\
In a back room in Houston, two engineers kept a handwritten list of every alarm code under the glass of a console.

## Before publishing

- [x] 2026-12-04 proofread (blog/reviews/proofread/post05-math-against-the-clock-2026-12-04.md): 4 corrections; AGC spelled out, three comma fixes.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post05-math-against-the-clock-2026-12-04.md): long sentences split (104, 106, 131, 140, 142, 200), vague "it"s named, two pseudo-clefts and the "Here is how" setup cut.
- [x] 2026-12-04 review fixes, each checked in the source: hook reframed (4.3 s is computing time with the beat off; 5 tries with it on); S40.9 named as the AVEGFLAG-on caller (P40-P47.agc:524-528, 1124-1126, 1155-1169); SOLNSW is not read by INITVEL; interpreter yields once per instruction word (INTERPRETER.agc:88-93; R30.agc:294-295); Waitlist is a software list; "flying the spacecraft" corrected (autopilot runs in interrupts); Lambert is rendezvous targeting, not ascent; job also yields by sleeping; "biggest so ranked low" cut; boxcar quote ellipsis restored; "a priori" restored (fact-check-2026-12-03 line 108); "seven was never the LM's" cut (Sundance306ish DEC 6); emulator orbit job labeled a stand-in; restart says what is kept; FINDVAC asks for a VAC area first (EXECUTIVE.agc:154-160); "seven minutes before touchdown"; Aldrin display-loss line moved to Program Alarm's ownership; deep dives moved to METHODS.
- [x] 2026-12-05 owner review applied: subtitle "How Apollo 11 implemented priority scheduling, interrupts and overflows on a limited compute budget"; body restructured around the modern concepts, each section opening with what a modern system does; "predicts" -> "calculates" (Kepler); "attitude" kept (the autopilot holds orientation, not height) with "which way it pointed" added.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md, trial branch series-frame-trial): opens on Lambert's stopwatch (publisher's draft) instead of the 1202; frame question posed in paragraph 2; descent still (phase-06.png) under the draft note; "Part 5 of 12" dropped; the 4:10 PM line and the 1202-at-the-landing retelling cut (Program Alarm owns them; the "EXECUTIVE OVERFLOW" citation moved to the overflow section); READACCS's missing check moved into the overflow section as the turn, after SETITCTR; web-server, JavaScript, game and mutex comparisons given everyday glosses (doorbell, meeting chair, caller hanging up, restaurant waiting list, game save points); JavaScript `await` analogy replaced by the meeting; ending answers the question (price, slice, cap, plan what to drop); Next footer to Program Alarm. Body prose 3,297 -> 3,208 words (code blocks, still and footer excluded).
- [x] 2026-12-05 three-track pass: opening now starts on a moment (*Eagle*'s liftoff from the Moon, 1:54 PM Eastern, 21 July, as in post 01 and the Mission Report) so it no longer shares the code-comment device with post 02, then reaches Lambert's stopwatch; the re-asked question ("how do you fit a four-second calculation...") cut; closing keeps "The flown mix..." and adds a short paragraph that lands the track question once (no more time from the machine, so a way to lose work safely, woven in months before launch) without retelling the alarms; the "Years in advance" line cut (the checkpoint section already says it); Next teaser now Armstrong's request for a reading on a 1202 (Program Alarm's opening) and names the new track lightly; draft note no longer says Part 2.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opening no longer on Eagle's 1:54 PM liftoff (01 and 08 own that moment); it now opens on a person, Hal Laning and the timetable he avoided (Eyles, as the timetable section already cited), then Lambert's stopwatch; dangling "In the meeting's terms" rewritten; "busy website would recognize" de-flattered; interrupts, priority and cap sections now open on the AGC with the modern comparison after (game, 503 and load shedding keep the modern-first opening); JavaScript cut; "The alarms came from that mix" scoped to how a shortage of time could become a shortage of room; "planned for it to overrun" now "an overrun that went on would end in a restart" (alarm -> BAILOUT -> ENEMA, ALARM_AND_ABORT.agc:138-155); "two alarms of the Apollo 11 landing" now a pointer to Program Alarm; "It is not a reboot." kept once (series home) without the "not X. Y" turn; Carry On pseudo-cleft and the question-title hand-off reworded; "the same 0.28 seconds" now the stand-in's; closing cut to the restart waiting in the rope, without "months before launch" or the moral; Next teaser no longer copies 06's cold open (now the alarm list under the glass, from 06's middle); checklist fixed: Eagle was the active vehicle in Apollo 11's rendezvous. Rejected: none. Not done: emulator still as header (figure work); the INTSTALL and R30 fold (could).
- [x] 2026-12-05 text-dump pass: opening, priority, slices, search cap, overflow and timetable sections rewritten point first, with detail moved into step-by-step "For the curious" folds (priority flag, the rule used both ways, one search pass by pass, where the alarms sit, how we know READACCS never checks), the repeated Kepler price quote dropped and the checkpoint counting rule moved to a footnote.
- [x] 2026-12-05 technical folds: priority fold shows SETLOC's compare (EXECUTIVE 194-204), the octal rank layout (PRIO20 = BIT14, low nine bits = VAC address) and the CHARIN-vs-SERVICER sum (30000-20000 = 10000 octal = 4,096); "the rule" fold shows INTSTALL's test and claim (INTEGRATION_INITIALIZATION 792-799, 835-837) and why cooperative turns make it atomic; Kepler fold now walks KEPLOOP (711-727), ALPHA = 2/r - v^2/mu (vis-viva 1/a), the 2^-22 tolerance (1 h coast: 0.086 cs), the secant step and the 9/10 clamp, and the counter (613-615, 779-783, 1016-1022) with the 1.786 s / 4.274 s / 1.199 s sums; alarms fold shows both searches (138-152; 160-168, 206-213), the NO.CORES constant in the +0 slot, eight sets tried (the 'SEVEN SETS OF ELEVEN' comment is stale), the 316-word pool; READACCS fold shows the task's lines; the 1202 citation slip (was 151-152, the 1201 bailout) fixed; 'MOVE MIN BOUND IN' is line 764, not 762; listings re-tabbed at 8.
- [ ] Owner call: headline. Title kept as "Math Against the Clock"; the 2026-12-05 review set the subtitle only. The publisher's alternative was "Twenty Tries, Two Seconds: How Apollo 11's Computer Budgeted Its Math".
- [ ] Post 15 refers to this post's section "Timetable or priority" by name; the heading is kept. Other section names changed on 2026-12-05.
- [ ] Owner call: post 6 ("Program Alarm") should cut its own mechanism explanation to a link here (publisher's split: post 5 = mechanism, post 6 = the day).

- [x] Every AGC quote copied from Virtual AGC b2608ca and checked with `python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/16-math-against-the-clock.md`.
- [x] Checkpoint count 131 in 21 files (120 + 10 + 1; 140 with FASTCHNG), Comanche 138: from blog/outlines/numbers-rerun-2026-12-03.md, recounted 2026-12-04.
- [x] REDOCTR: no claim in the body (EDITOR note in the restart section).
- [x] Kepler's own twenty-pass cap found in code (KEPLERN sets ITERCTR to 20D, CONIC_SUBROUTINES.agc:612-615; BRNCHCTR/CHECKCTR count it down, :779-783, :1016-1022).
- [x] Lambert's cap: SETITCTR (ORBITAL_INTEGRATION.agc:866-874) is its only caller in Luminary 099 (grep for LAMBERT as an operand: :870 and :874 only), called from INITVEL (P34-P35,_P74-P75.agc:1248). 20, or 5 when AVEGFLAG is set.
- [x] Second reader (expert review, 2026-12-04) confirmed the BOFF/SSP reading: 20 with AVEGFLAG off, 5 with it on. Why five is our reading (S40.9's 4 s cycle); the comment gives no reason, and the text says so.
- [x] AVEGFLAG-on caller: S40.9 (see METHODS). Not checked: whether Apollo 11's own LM burns ran S40.9 (*Eagle* was the active vehicle in Apollo 11's rendezvous, running P32-P35; *Columbia* ran P72-P75 as a check).
- [x] INTSTALL is a lock (stall area, JOBSLEEP), not an interrupt inhibit (INTEGRATION_INITIALIZATION.agc:792-799). "One job at a time" used.
- [x] READACCS has no check for an unfinished SERVICER (SERVICER.agc:78-147 read in full).
- [x] Restart frees core sets and VAC areas (FRESH_START_AND_RESTART.agc:516-534), clears the Waitlist (:484-514), kills monitor displays (:559); ENEMA reaches it through STARTSB1 falling into STARTSB2 (:291, :408, :437). R30.agc has no checkpoint call (grep).
- [x] Eyles quotes proofed against Tales by the expert review (2026-12-04); "a priori" restored; boxcar quote now marks the dropped sentence with an ellipsis.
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

- How we measured: [methods for this post](methods/05-math-against-the-clock.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Luminary 099 and Comanche 055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca. File names and line links are that commit's.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, 2004: Laning's Executive, the boxcar comparison, "took turns", variable SERVICER.
- NASA, *Apollo 11 Mission Report*, MSC-00171, November 1969, Table 5-I (first 1202 at 102:38:22 mission time; launch 13:32:00 GMT on 16 July 1969, so 4:10:22 PM EDT on 20 July).
- Don Eyles, [LUMINARY Memo #139, "Description of Variable Servicer"](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf), MIT Draper Laboratory, 3 March 1970 (Virtual AGC document library).
- Our emulator: [emulator/index.html](../emulator/index.html), a model, with its assumptions on [the methods page](methods/05-math-against-the-clock.md).
- Companion posts: [Every Bit Had a Price](15-every-bit-had-a-price.md) (fixed point), [A Computer Inside the Computer](09-computer-inside.md) (the interpreter), [Program Alarm](04-program-alarm.md) (the landing), [Carry On](12-carry-on.md) (the alarm ladder and the fresh start).
