---
title: "How Apollo 11's Computer Budgeted Its Time"
subtitle: "Priority scheduling, interrupts and overflow on a machine with no time to spare"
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

> **Sources.** Code quotes come from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. Mission times are from the Apollo 11 Mission Report, in US Eastern time. Numbers from our emulator are model output and are labeled.



The Apollo 11 engineers had another problem. Time. Not enough of it for everything they needed to calculate. Their processor worked at approximately 43,000 calculations per second. One core of a 2026 laptop chip does a few billion, something like a hundred thousand times as many. This post marches through the architectural features chosen to manage the computer's time. You'll notice the familiarity of their choices. 


## Interrupts and a two-second deadline

The lunar module's computer split its work into two kinds. A *task* was a few instructions the computer had promised to run at a set time. The program kept the list of them in memory, a list called the *Waitlist*. When the next one fell due, a hardware counter raised an *interrupt*, and the task ran in place of whatever had been running. Modern computers still work this way, with timers and devices that interrupt the processor the way a doorbell interrupts whoever is home. Tasks were kept short, because nothing else runs while one does. The longer work went to *jobs*.

The most important task in powered flight was READACCS. Every two seconds it read the accelerometers, handed the readings to a job called SERVICER, and booked itself again two seconds on ([SERVICER.agc, lines 82 and 106-109](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L80-L109)). The task was over in a moment. The arithmetic was SERVICER's, and it was the navigation and guidance of powered flight: each pass worked out where the spacecraft was and how fast it was going, then computed the next steering and throttle commands. A modern engineer would call this a hard real-time deadline. The reading has to happen on time, every time, or the steering goes wrong.

Tasks ran on the clock's terms. Jobs did not, and that was deliberate. Hal Laning, who designed the Apollo Guidance Computer's Executive at MIT, avoided the usual way of sharing a computer's time, a fixed timetable with a slot for every job. In his design, jobs took turns by rank, and a long calculation could take as many turns as it needed.

## Priority scheduling: taking turns by rank

A part of the program called the *Executive* gave each job a *priority*, a number, and the jobs took turns by rank. Don Eyles, who wrote much of the landing software, describes the effect: "This system gave the illusion that jobs ran simultaneously, although of course they merely took turns."

The turns were *cooperative*. A job kept the processor until it chose to pause, so even a higher-ranked newcomer waited until the running job went to sleep, ended, or stopped to check. A modern operating system usually works differently. When a timer interrupt fires, it can stop the running program at almost any instruction and hand the processor to a more urgent one, which is called *preemptive* scheduling.

To get the running job's attention, a more urgent newcomer raises a flag called NEWJOB, and the running job checks it from time to time; the next section shows where.

<details class="curious">
<summary>For the curious: how a newcomer gets its turn</summary>

**1. Where is a job's rank kept?** In the PRIORITY register of its core set, high in the word: `PRIO20` is `BIT14`, 20000 in octal ([FIXED-FIXED_CONSTANT_POOL.agc, line 257](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L257)), so rank *n* sits at *n* × 1000 octal. The low nine bits hold other bookkeeping.

**2. What does the Executive do when a new job arrives?** It compares ranks:

```
                INDEX   NEWJOB          # THIS INDEX INSTRUCTION INSURES THAT THE
                CS      PRIORITY        # HIGHEST ACTIVE PRIORITY WILL BE COMPARED
                AD      NEWPRIO         # WITH THE NEW PRIORITY TO SEE IF NEWJOB
                EXTEND                  # SHOULD BE SET TO SIGNAL A SWITCH.
                BZMF    ENDFIND
                CA      LOCCTR          # LOCCTR IS LEFT SET AT THIS CORE SET IF
                TS      NEWJOB          # THE CALLER WANTS TO LOAD ANY MPAC
```

<small>[EXECUTIVE.agc, lines 197-203](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L197-L203)</small>

`CS PRIORITY` loads minus the running job's priority word, `AD NEWPRIO` adds the newcomer's, and `BZMF` ("branch if zero or minus") leaves when the newcomer does not rank higher. Otherwise the newcomer's core set goes into NEWJOB: that is the flag.

**3. A worked case.** SERVICER runs at rank 20; the crew presses a key, which starts a job at "OCT 30000" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, line 3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428)). 30000 − 20000 = 10000 octal = 4,096: positive, so the flag goes up. A newcomer at rank 7 gives 07000 − 20000 = −11000 octal = −4,608: `BZMF` branches and the flag stays down. Either way the running job keeps the processor until it next looks at NEWJOB.

</details>

A few of the ranks in the lunar module, highest first:

<figure class="scroll-x">
<img src="img/16-priority-ladder.svg" width="100%" alt="The lunar module's priority ladder, highest first: 32 reading the landing radar, 30 handling the crew's keystrokes, 21 sending gyro corrections, 20 SERVICER for navigation and guidance, 10 re-aiming a rendezvous burn while it is under way, and 7 orbit figures for the crew's display. Above the ladder, drawn outside it, a band holds what interrupts any job whatever its rank: the autopilot in timer interrupts, and Waitlist tasks such as READACCS every two seconds.">
<figcaption>The crew's keys outranked navigation. The autopilot outranked everything by not being a job at all.</figcaption>
</figure>

<small>Sources: [SERVICER.agc:690](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L690); [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428); [IMU_COMPENSATION_PACKAGE.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_COMPENSATION_PACKAGE.agc#L111); [SERVICER.agc:106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106-L109); [P40-P47.agc:524-528](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P40-P47.agc#L524-L528); [R30.agc:275](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L275)</small>

The crew's keystrokes ranked above navigation and guidance. The autopilot that held the spacecraft's attitude, which way it pointed, did not appear on this ladder at all; it ran in timer interrupts, above every job. That ordering matters on landing day, and [Landing on the Moon during a Memory Flush](04-program-alarm.md) tells how.

## A time budget for every calculation

A video game draws a new picture, a frame, about every 16 milliseconds to run at 60 frames a second. Its programmers measure what each piece of work costs, because a frame that runs late is a stutter the player sees. MIT's programmers kept the same kind of budget, worked out by hand and written into the code.

The conic subroutines, the part of the program that handles orbits, state the cost of each main routine. Kepler's routine, for example, calculates where a spacecraft will be after a given time, and prices itself in three parts: a fixed cost to set up, a cost for each try, and a fixed cost to finish.

| Routine | What it answers | Price in the comment |
|---|---|---|
| Kepler | Where will the spacecraft be after this much time? | .061 s + .083 s per try + .065 s |
| Lambert | What velocity gets me there in this much time? | .105 s + .205 s per try + .069 s |

<small>Sources: [Kepler](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L95-L96), [Lambert](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L192-L193)</small>

Three other routines carry a single fixed price each.

<details class="curious">
<summary>For the curious: the rest of the price list</summary>

| Routine | What it answers | Price in the comment |
|---|---|---|
| Time-theta | How long to travel this far around the orbit? | .292 s |
| Time-radius | How long to reach this distance from the center? | .363 s |
| Apsides | How high and how low does this orbit go? | .103 s |

<small>Sources: [time-theta](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L311), [time-radius](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L420), [apsides](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L537)</small>

</details>

<figure class="scroll-x">
<img src="img/16-price-receipt.svg" width="100%" alt="Each orbit routine's stated price, in seconds of computing: apsides 0.10, time-theta 0.29 and time-radius 0.36, each a single fixed price; Kepler 0.21 for one try and 1.79 at its cap of twenty; Lambert 0.38 for one try, 1.20 at the five tries it gets while the navigation beat is running, and 4.27 at the twenty it gets with the beat off. A dashed line marks the two seconds of clock time between navigation passes. Only Lambert at twenty tries crosses it.">
<figcaption>The prices are computing time on an idle machine. The beat is clock time, and the processor spent much of every two seconds on other work.</figcaption>
</figure>

Every price says "approximately". These are estimates written for other programmers, who needed to know whether an answer would be ready before a burn, or before the crew wanted it on the display. [Every Bit Had a Price](15-every-bit-had-a-price.md) covers how the numbers themselves were stored, with no decimal point in the hardware.

The prices are what make the squeeze concrete. Lambert's routine, which aimed the lunar module's rendezvous burns, promises in the same header that "TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS." Twenty tries at its own prices come to about 4.3 seconds of computing on an otherwise idle machine. Navigation wanted the same processor every two seconds. The priciest calculation in the orbit routines was budgeted at more than twice the beat it had to share.

<small>The promise is at [CONIC_SUBROUTINES.agc, line 226](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L223-L226).</small>

## Long math in slices

A long solve never had to fit inside one beat. It ran at a low rank in whatever time the higher jobs left, a slice at a time. Under cooperative scheduling, that works only if the long code gives way often.

The *interpreter* made sure it did. Most of the orbit math was written in a compact made-up language for vectors and matrices, and the interpreter carried it out ([A Computer Inside the Computer](09-computer-inside.md) explains why). That language packed two operations into each word of memory. Each time the interpreter fetched a new word, it checked the flag:

```
                CCS     NEWJOB                  # SEE IF A JOB OF HIGHER PRIORITY IS
                TCF     CHANG2                  # PRESENT, AND IF SO, CHANGE JOBS.
```

<small>[INTERPRETER.agc, lines 92-93](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L87-L93)</small>

So the orbit math could give way to a more urgent job every couple of operations. A Kepler or Lambert solve could stop halfway through a try and resume later with its working numbers intact.

<details class="curious">
<summary>For the curious: the lock on Kepler</summary>

Pausing a solve was allowed; running two at once was not, because Kepler kept its working numbers in fixed places in memory. So its entrances had a lock, which a modern programmer would call a *mutex*: it let in one job at a time, and the solve inside could still be paused.

**1. Why could two jobs not share Kepler?** Its header warns that "AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE / THE INTERRUPTED JOB" ([CONIC_SUBROUTINES.agc, lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L131-L133)).

**2. How was the second job kept out?** Both entrances to Kepler first call INTSTALL, a test and, further down, a claim:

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

`MASK INTBITAB` picks the lock bits out of the flag word RASFLAG. If they are clear, `BZF` goes to OKTOGRAB and `ADS RASFLAG` sets them. If not, the job goes to sleep, and when it wakes it runs the test again.

**3. Why is a separate test and claim safe?** Between the test and the claim there is no `CCS NEWJOB`, so no other job can run in between. A modern lock needs a special atomic instruction, such as compare-and-swap, because a preemptive switch can strike between the two. Cooperative turns made the plain sequence enough.

</details>

### Watch it

We built an emulator of the Executive for this series. Its orbit job is a stand-in chosen to show the slicing, since no orbit job ran during the real descent ([methods](methods/05-math-against-the-clock.md)). It is a model of the rules, not of the machine: take it for the shape of the thing, not for its numbers. If you want the machine, [Virtual AGC](https://github.com/virtualagc/virtualagc) has it. Its simulator, yaAGC, runs the flown Luminary 099 program itself, instruction by instruction. It is the project this series takes its source code from, and the one we used to check the arithmetic in [Every Bit Had a Price](15-every-bit-had-a-price.md).

<iframe src="../emulator/index.html" title="AGC scheduler emulator" style="width:100%;height:1400px;border:1px solid #ccc;border-radius:8px" loading="lazy"></iframe>

[Open it full screen](../emulator/index.html) if the frame is tight. Press **Coasting**, then **Powered descent**, and watch the orbit job's strip. In our runs the stand-in's 0.28 seconds of computing per solve stretched to about a second of clock time, in about six pieces.

<details class="curious">
<summary>For the curious: what else the emulator models</summary>

The emulator has the ranks above, a two-second READACCS and the job slots described below.

The emulator's **Scheduler design** switch runs the same load under three designs: the one that flew, a fixed timetable, and "variable SERVICER" (both come up at the end of this post). The two that never flew are our sketches, and the methods page lists what they assume.

</details>

## A cap on every search

Kepler's equation has no formula that gives the answer directly, so the computer searches. It keeps a range of guesses and narrows the range each pass.

The search is not allowed to run forever. Kepler allows twenty passes, about 1.8 seconds of computing at its own prices, and then takes what it has. Modern software caps its searches the same way, and gives up on a slow request after a set time, a *timeout*. Both trade a perfect answer for a wait with an upper limit.

<details class="curious">
<summary>For the curious: one search, pass by pass</summary>

**1. What is it solving?** Given a position, a velocity and a time, where the spacecraft will be. The unknown is a "ROOT X OF KEPLERS EQN IN SQRT(METERS)" ([CONIC_SUBROUTINES.agc, line 115](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L115)), the textbook universal-variable form of Kepler's equation.

**2. What does one pass do?**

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

It squares the guess X, calls DELTIME to turn it into a flight time, and takes the miss, DELT = TAU − T, between the time wanted and the time this guess gives. If the miss is within EPSILONT, `BPL KEPCONVG` leaves the loop; if not, a secant step picks the next guess.

**3. How close is close enough?** EPSILONT is the flight time times 2⁻²² ("1.0 B-22", [line 1093](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1093)). For a one-hour coast, 360,000 centiseconds: 360,000 ÷ 4,194,304 = 0.086 centiseconds, under a millisecond.

**4. When does it give up?** A counter set to 20 ([lines 613-615](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L613-L615)) counts down each pass. At the header's prices, twenty passes cost 0.061 + 20 × 0.083 + 0.065 = 1.786 seconds, and no more.

</details>

### Five tries when the clock is running

Lambert's cap depends on whether the navigation beat is running. Planning a rendezvous while coasting, the routine gets its full twenty tries. Re-aiming a burn while SERVICER is running, it gets five, about 1.2 seconds of computing instead of 4.3, and starts from the last answer rather than from nothing. One flag, tested in one routine, decides which.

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

The callers show why only one of them meets the five-try cap. During a burn aimed by Lambert, a job at priority 10 re-solves the problem to keep the aim current, and its header says it does so "EVERY TWO / COMPUTATION CYCLES (4 SECONDS)" ([P40-P47.agc, lines 1124-1126](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P40-P47.agc#L1124-L1126)). It starts each solve from the last answer, so a few tries are enough, and five tries take about 1.2 seconds of a 4-second cycle. The comment on SETITCTR gives no reason for the five; this is our reading of the code around it.

When the tries run out, Lambert checks whether its last answer is close enough, and if not, it sets a switch meaning "no solution" ([CONIC_SUBROUTINES.agc, lines 1536-1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1536-L1546)). It still produces a velocity, and in the lunar module's program nothing outside the conic routines reads that switch, so the last answer is used. No flight record of a twenty-try solve could exist. The try counter is a scratch location (`ITERCTR EQUALS 22D`, [CONIC_SUBROUTINES.agc, line 1862](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1862)), it appears in none of the downlink lists, and the "no solution" switch is read nowhere outside these routines. Nothing on board counted the tries for the ground. The 4.3 seconds is a budgeted worst case, not a measured one.

</details>

## Overflow: when the queue fills

A website's servers can work on only so many requests at once. The rest wait in line. When the line is full, the site turns visitors away, often with a page that says "503 Service Unavailable". The limit is there on purpose, since a line with no limit grows until the machine runs out of memory.

The lunar module's computer had the same kind of fixed pool. A job that is waiting still needs somewhere to keep its place: where it was in its program, its priority, a few working numbers. The Executive kept these in a *core set*, and the lunar module had eight, "EIGHT SETS OF 12 REGISTERS EACH" ([ERASABLE_ASSIGNMENTS.agc, line 395](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395)). A job written for the interpreter also needed a *VAC area*, a scratch pad for its vectors, and there were five ([lines 444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)). SERVICER asks for both, VAC area first.

A job that asks for a sixth VAC area, when all five are taken, sets off alarm 1201. A job that asks for a ninth core set sets off alarm 1202. The computer's own table of alarms names both "EXECUTIVE OVERFLOW" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, lines 975-976](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L975-L976)). Either one means more work was waiting than the computer had room to hold. They are the computer's 503. [Landing on the Moon during a Memory Flush](04-program-alarm.md) tells the landing on which both went off.

<details class="curious">
<summary>For the curious: where the two alarms sit in the code</summary>

Both searches use CCS, the computer's four-way test ([Carry On](12-carry-on.md) explains it). Here it is enough that CCS on a positive number takes the next word and on zero skips one.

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

A free VAC area's use register holds a positive number, and a job that takes the area writes a zero there, "RESERVE THIS VAC AREA BY STORING A ZERO" ([line 154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L154)). Each `CCS` either finds a free area and jumps to VACFOUND, or skips to the next test. Five taken areas in a row fall through to `TC BAILOUT1` and `OCT 1201`.

**2. And 1202?** The search for a core set works the same way, with a counter instead of a list: it tries each set in turn and, when the count runs out, ends in "NO CORE SETS AVAILABLE." and `OCT 1202` ([lines 206-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L206-L213)). The count starts at 7 and runs to 0: eight core sets, although the comment on [line 162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162) still says "SEVEN SETS OF ELEVEN REGISTERS EACH".

</details>

Nothing in READACCS asks whether the last SERVICER has finished; every two seconds it starts a new one. If a pass needs more time than the higher jobs leave it, the next copy starts before the last is done. Both copies have priority 20, so neither outranks the other, and the old copy still holds its core set and its VAC area. If that keeps happening, copies pile up, one more every beat, until a request finds no room: alarm 1201 or 1202.

<details class="curious">
<summary>For the curious: how we know READACCS never checks</summary>

**1. What does READACCS do every two seconds?** We read the whole task, lines 78 to 147. These are the lines that matter:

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
MAKEACCS        CA      FOUR
                TCF     GOREADAX        # DO PHASE CHANGE AND RECALL READACCS
```

<small>[SERVICER.agc, lines 81-148](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L81-L148)</small>

`PIPASR` reads the accelerometers. `CA PRIO20` and `TC FINDVAC` then ask the Executive for a new SERVICER job, whatever the last SERVICER is doing. MAKEACCS jumps back to GOREADAX, which books READACCS again after `2SECS`, "DEC 200" centiseconds ([FIXED-FIXED_CONSTANT_POOL.agc, line 121](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L121)).

**2. So what happens when a pass runs long?** Nothing here asks whether the last SERVICER finished. Each unfinished copy keeps a VAC area and a core set, and a new copy asks for more every 200 centiseconds, until FINDVAC finds none left: 1201 or 1202.

**3. Does the emulator show it?** Our emulator shows the same pile-up. In its overload setting, which leaves navigation almost no spare time, the first alarm came about 8 seconds in and then one about every 13 seconds. That is model output; the real landing-day load is in [Landing on the Moon during a Memory Flush](04-program-alarm.md).

</details>

## Load shedding: restart and keep what matters

An overloaded modern service sheds load. It drops the least important work so that the most important keeps running. A worker that crashes is restarted. Long jobs save checkpoints so a restart costs minutes of work instead of the whole run.

Apollo 11's computer did both at once. Its alarm routine records the code and ends in a jump to ENEMA, the *software restart* ([ALARM_AND_ABORT.agc, lines 149-154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L149-L154)). The restart leaves the program in memory, along with the spacecraft's position and velocity, the flags and every other stored number. The autopilot's interrupts keep running. So it is not a reboot. The restart empties the Waitlist, then marks every core set and VAC area free ([FRESH_START_AND_RESTART.agc, lines 516-534](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L516-L534)).

Then it brings some of the work back. Programs that mattered had been leaving *checkpoints* as they ran, and the restart starts each of them again from its last recorded step. SERVICER's very first instruction is one. So after a restart the accelerometers are read again, one navigation job starts again, and the pile of unfinished copies is gone.

<details class="curious">
<summary>For the curious: how a checkpoint is recorded and replayed</summary>

A checkpoint is a call that records, in a small table, which step a group of work has reached and where to start it again. The restart checks that table against its own backup copy and restarts every group that has a step recorded, from that step ([FRESH_START_AND_RESTART.agc, lines 332-343](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L332-L343)).

SERVICER's is the first instruction in the routine:

```
SERVICER        TC      PHASCHNG        # RESTART REREADAC + SERVICER
```

<small>[SERVICER.agc, line 184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L184)</small>

</details>

Work without a checkpoint was the load that got shed. The orbit display program has no checkpoint call at all, so a half-finished orbit solve was dropped with all its slices, and a display the crew had keyed in had to be keyed again. The lunar module's program has 131 checkpoint calls, in 21 of its files.[^checkpoints] Each one is a decision, made years before the landing, about what to keep. [Carry On](12-carry-on.md) covers what else can end in a restart, and what the deeper "fresh start" clears.

[^checkpoints]: We counted every call of the three checkpoint routines, comments excluded.

## Timetable or priority

In the fixed timetable model that Laning avoided, every piece of work gets a fixed slot in a fixed cycle and runs in order. Eyles calls that a "boxcar" executive and gives Laning's reasons:

> "A boxcar executive is painful to implement because computations must be broken up arbitrarily. During development the allocation may need to be revised whenever any of its parts is modified or new functions are added. Worst of all, a boxcar executive is a brittle system during operation. It breaks down completely as soon as any function takes longer than the time it is allocated."[^boxcar]

Under a priority model, work was allowed to expand as it needed, and a routine finished in as many slices as it took. Eyles names the cost of that freedom, and then weighs it: the system "was not deterministic in the sense that what executed when could be determined a priori, but its operation could be sufficiently understood and verified that in sum it enhanced reliability, safety, flexibility of use, and especially ease of development".

[^boxcar]: Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, presented to the 27th annual Guidance and Control Conference of the American Astronautical Society, Breckenridge, Colorado, 6 February 2004; the passage is the one on Laning's design, and both quotations in this section come from it. Both quotations are unabridged; the second is Eyles's sentence entire, which he opens "Such a system was".

The program that flew mixed the two. Jobs took turns by rank, but navigation was tied to a timetable, READACCS ran every two seconds whether or not the last pass was done. That mix is how a shortage of time could become a shortage of room. The timed half kept handing over work, and the ranked half ran out of places to queue it.


## Conclusion 

Nearly sixty years later, the same paradigms to manage time are still used, just enhanced. We add more checkpoints, use more efficient algorithms, and even with chips a hundred thousand times faster, it is still incredibly common to have more work to do in the time allotted. Significant engineering focus goes towards managing time. Analyzing the Apollo 11 system suggests that humanity has not outgrown its answers, and maybe we never will. We take our decades-old architectural ideas and adapt them to the specific problem at hand. For all our advancements, we could easily talk shop about time management architecture with someone in the field sixty years ago. That says something. But all our advancements don't seem to be enough. Time, it seems, is just one of the things humans will never have enough of.

---

**Next:** [Landing on the Moon during a Memory Flush](04-program-alarm.md)\
In a back room in Houston, two engineers kept a handwritten list of every alarm code under the glass of a console.

## Before publishing

- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the restart block quote (its line link now sits on the sentence before) and the interrupt transition paragraph; folded the three fixed-price rows of the price list, the Kepler lock paragraph, the two Lambert-caller paragraphs, the emulator's design switch and its overload run.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post05-math-against-the-clock-2026-12-04.md): 4 corrections; AGC spelled out, three comma fixes.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post05-math-against-the-clock-2026-12-04.md): long sentences split (104, 106, 131, 140, 142, 200), vague "it"s named, two pseudo-clefts and the "Here is how" setup cut.
- [x] 2026-12-04 review fixes, each checked in the source: hook reframed (4.3 s is computing time with the beat off; 5 tries with it on); S40.9 named as the AVEGFLAG-on caller (P40-P47.agc:524-528, 1124-1126, 1155-1169); SOLNSW is not read by INITVEL; interpreter yields once per instruction word (INTERPRETER.agc:88-93; R30.agc:294-295); Waitlist is a software list; "flying the spacecraft" corrected (autopilot runs in interrupts); Lambert is rendezvous targeting, not ascent; job also yields by sleeping; "biggest so ranked low" cut; boxcar quote ellipsis restored; "a priori" restored (fact-check-2026-12-03 line 108); "seven was never the LM's" cut (Sundance306ish DEC 6); emulator orbit job labeled a stand-in; restart says what is kept; FINDVAC asks for a VAC area first (EXECUTIVE.agc:154-160); "seven minutes before touchdown"; Aldrin display-loss line moved to Program Alarm's ownership; deep dives moved to METHODS.
- [x] 2026-12-05 owner review applied: subtitle "How Apollo 11 implemented priority scheduling, interrupts and overflows on a limited compute budget"; body restructured around the modern concepts, each section opening with what a modern system does; "predicts" -> "calculates" (Kepler); "attitude" kept (the autopilot holds orientation, not height) with "which way it pointed" added.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md, trial branch series-frame-trial): opens on Lambert's stopwatch (publisher's draft) instead of the 1202; frame question posed in paragraph 2; descent still (phase-06.png) under the draft note; "Part 5 of 12" dropped; the 4:10 PM line and the 1202-at-the-landing retelling cut (Program Alarm owns them; the "EXECUTIVE OVERFLOW" citation moved to the overflow section); READACCS's missing check moved into the overflow section as the turn, after SETITCTR; web-server, JavaScript, game and mutex comparisons given everyday glosses (doorbell, meeting chair, caller hanging up, restaurant waiting list, game save points); JavaScript `await` analogy replaced by the meeting; ending answers the question (price, slice, cap, plan what to drop); Next footer to Program Alarm. Body prose 3,297 -> 3,208 words (code blocks, still and footer excluded).
- [x] 2026-12-05 three-track pass: opening now starts on a moment (*Eagle*'s liftoff from the Moon, 1:54 PM Eastern, 21 July, as in post 01 and the Mission Report) so it no longer shares the code-comment device with post 02, then reaches Lambert's stopwatch; the re-asked question ("how do you fit a four-second calculation...") cut; closing keeps "The flown mix..." and adds a short paragraph that lands the track question once (no more time from the machine, so a way to lose work safely, woven in months before launch) without retelling the alarms; the "Years in advance" line cut (the checkpoint section already says it); Next teaser now Armstrong's request for a reading on a 1202 (Program Alarm's opening) and names the new track lightly; draft note no longer says Part 2.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opening no longer on Eagle's 1:54 PM liftoff (01 and 08 own that moment); it now opens on a person, Hal Laning and the timetable he avoided (Eyles, as the timetable section already cited), then Lambert's stopwatch; dangling "In the meeting's terms" rewritten; "busy website would recognize" de-flattered; interrupts, priority and cap sections now open on the AGC with the modern comparison after (game, 503 and load shedding keep the modern-first opening); JavaScript cut; "The alarms came from that mix" scoped to how a shortage of time could become a shortage of room; "planned for it to overrun" now "an overrun that went on would end in a restart" (alarm -> BAILOUT -> ENEMA, ALARM_AND_ABORT.agc:138-155); "two alarms of the Apollo 11 landing" now a pointer to Program Alarm; "It is not a reboot." kept once (series home) without the "not X. Y" turn; Carry On pseudo-cleft and the question-title hand-off reworded; "the same 0.28 seconds" now the stand-in's; closing cut to the restart waiting in the rope, without "months before launch" or the moral; Next teaser no longer copies 06's cold open (now the alarm list under the glass, from 06's middle); checklist fixed: Eagle was the active vehicle in Apollo 11's rendezvous. Rejected: none. Not done: emulator still as header (figure work); the INTSTALL and R30 fold (could).
- [x] 2026-12-05 text-dump pass: opening, priority, slices, search cap, overflow and timetable sections rewritten point first, with detail moved into step-by-step "For the curious" folds (priority flag, the rule used both ways, one search pass by pass, where the alarms sit, how we know READACCS never checks), the repeated Kepler price quote dropped and the checkpoint counting rule moved to a footnote.
- [x] 2026-12-05 owner review notes: folds thinned to one line each.
- [x] 2026-12-05 technical folds: priority fold shows SETLOC's compare (EXECUTIVE 194-204), the octal rank layout (PRIO20 = BIT14, low nine bits = VAC address) and the CHARIN-vs-SERVICER sum (30000-20000 = 10000 octal = 4,096); "the rule" fold shows INTSTALL's test and claim (INTEGRATION_INITIALIZATION 792-799, 835-837) and why cooperative turns make it atomic; Kepler fold now walks KEPLOOP (711-727), ALPHA = 2/r - v^2/mu (vis-viva 1/a), the 2^-22 tolerance (1 h coast: 0.086 cs), the secant step and the 9/10 clamp, and the counter (613-615, 779-783, 1016-1022) with the 1.786 s / 4.274 s / 1.199 s sums; alarms fold shows both searches (138-152; 160-168, 206-213), the NO.CORES constant in the +0 slot, eight sets tried (the 'SEVEN SETS OF ELEVEN' comment is stale), the 316-word pool; READACCS fold shows the task's lines; the 1202 citation slip (was 151-152, the 1201 bailout) fixed; 'MOVE MIN BOUND IN' is line 764, not 762; listings re-tabbed at 8.
- [x] 2026-12-18 flow pass on the owner's reorder (owner: "doesn't flow well together ... too long"): modern-chip figure filled in the opening; READACCS "the real work" named (task vs job split); Laning paragraph re-hinged ("Tasks ran on the clock's terms") now that no seconds-long calculation precedes it; the stale "Start with the budget" opener rewritten as the budget section's closer, ending on 4.3 s against a 2 s beat and handing off to the slices section; the duplicate Lambert price code block dropped (the table above already carries it, as the Kepler one was dropped on 12-06); the 20-vs-5 cap told once instead of three times (point above the fold, mechanism below, post-fold summary cut); "Watch it" moved from under the search cap to the end of "Long math in slices", the concept it demonstrates; the checkpoint mechanism folded, giving load shedding its first fold. Main prose 2,207 -> 2,129 words, folds 1,264 -> 1,318; all 20 AGC quotes re-verified.
- [x] 2026-12-19 figures placed (owner: "add the editor photo ideas into the article"): the three EDITOR figure notes are now real images. The priority ladder replaces the ranks table it duplicated (same six ranks, plus the interrupt band above the ladder and the "goes first" direction; the table's source links are kept under the figure). The price receipt sits where the hero figure was specified, showing the five routines' prices against the two-second beat, with only Lambert at twenty tries crossing it. The emulator still is linked to the emulator, as the publisher preferred. Palette is the series' own (#2563c9 / #b3261e on white), checked against the colour-vision and contrast tests before use.
- [x] 2026-12-19 owner's two placeholders filled. The emulator caveat now points at Virtual AGC (github.com/virtualagc/virtualagc), whose yaAGC runs the flown Luminary 099 program instruction by instruction: the same project this series takes its source from, and the one posts 06 and 15 already ran. The boxcar quote carries a footnote with the full AAS 04-064 citation, the sentence the ellipsis replaces, and the "but its operation could be sufficiently understood and verified..." clause that follows the "a priori" quotation, so Eyles is not left sounding more negative than he was.
- [x] 2026-12-19 (owner: "run it in full") the boxcar quotation is unabridged: the elided sentence ("During development the allocation may need to be revised ...") is restored and the ellipsis is gone. At four sentences it is now set as a blockquote, as post 14 sets the Hamilton quotation. Neither quotation in the section is abridged, and both were re-checked as contiguous verbatim strings against the paper's text.
- [x] 2026-12-19 the "a priori" quotation is now Eyles's whole sentence in the body, not its first clause: the half-sentence read as a verdict against priority scheduling when the rest of it comes down in favour ("but its operation could be sufficiently understood and verified that in sum it enhanced reliability, safety, flexibility of use, and especially ease of development"). The boxcar quotation keeps its one marked ellipsis; the footnote still says what it stands for.
- [x] 2026-12-19 all three Eyles quotations re-checked word for word against the paper's text at klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm (NASA Office of Logic Design copy): "illusion that jobs ran simultaneously", the boxcar pair either side of the ellipsis, and "not deterministic ... determined a priori". All three are verbatim. (The 12-03 fact-check table quotes only a window of the boxcar passage, which can read as though "A boxcar executive is painful to implement..." were ours; it is Eyles's own next sentence.)
- [x] 2026-12-19 owner call, headline: the title is now "How Apollo 11's Computer Budgeted Its Time" and the subtitle, which used to open "How Apollo 11 implemented ..." and repeat it, is now "Priority scheduling, interrupts and overflow on a machine with no time to spare". 32 inbound link texts across 16 files were retitled with it; the file name 16-math-against-the-clock.md is unchanged.
- [x] 2026-12-19 checked: no post names the section "Timetable or priority" any more (post 15 makes the point in its own words at 19-would-we-build-it-differently.md:65). The heading is kept anyway; nothing depends on it.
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
- [x] 2026-12-19 searched and then settled in the code (owner asked). The published mission literature turns up nothing on per-solve iteration counts, as expected, so the claim no longer rests on that absence: ITERCTR is a scratch location (CONIC_SUBROUTINES.agc:1862, "EQUALS 22D"), it appears in neither DOWNLINK_LISTS.agc nor DOWN-TELEMETRY_PROGRAM.agc, and SOLNSW is read only inside CONIC_SUBROUTINES (already checked above). So the ground had no way to know how many tries a solve took, and the body now says that instead of "we know of no record".
- [x] 2026-12-19 moot: the body no longer says "only a few places". The count stands in the top comment for the methods page (3 basic-code NEWJOB checks outside EXECUTIVE/INTERPRETER: R30.agc:281, P20-P25.agc:2720, self-check).
- [ ] Emulator numbers (0.28 s to about 1 s, six pieces; overload first alarm about 8 s, then about every 13 s) are from draft 03's runs; re-run if the emulator changed since. Tried 2026-12-19 in headless Chrome: the simulation advances only about 7 s of its own time per run there, too few solves to re-measure, so the numbers are unchanged and still owed a check in a real browser.
- [x] 2026-12-19 repeated and widened: no "PGMIN" and no "variable servicer" in Luminary 069, 099, 116, 131, 178, 210 or Comanche 055 in the Virtual AGC checkout at b2608ca. "Never flew" holds for every build we have.
- [ ] LUMINARY Memo 139 quotes were cut from the body; still to cite on the methods page.
- [ ] Emulator tooltip for "redoctr" implies software restarts count there; fix (see EDITOR note).
- [x] Built 2026-12-19: price "receipt" figure (`tools/fig_price_receipt.py` -> `img/16-price-receipt.svg`) and priority ladder (`tools/fig_priority_ladder.py` -> `img/16-priority-ladder.svg`), both 720-wide SVG in the series style with title/desc for screen readers; every number in each is a cited header comment or rank, listed in the generator's docstring.
- [ ] Build: the "Beat the clock" panel (spec in the top comment) is still unbuilt.
- [x] 2026-12-19 owner call, iframe: embedded as an iframe with a full-screen link, the pattern the other six interactive posts use and the one draft 03 used for this same emulator (1400 px, `loading="lazy"` added). The still `img/16-emulator-still.png` is no longer used in the body; it is kept for a social card or the methods page, and is there to fall back on if the frame is dropped.
- [ ] Owner call: the timetable section is condensed to five paragraphs (outline §H, 9 beats). The three-design table moved to the methods page.
- [ ] Retarget links to other posts when the series is published; posts 6 and 7 still link to 03-math-in-slices.md for this post.

## Sources

- How we measured: [methods for this post](methods/05-math-against-the-clock.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Luminary 099 and Comanche 055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca. File names and line links are that commit's.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, 2004: Laning's Executive, the boxcar comparison, "took turns", variable SERVICER.
- NASA, *Apollo 11 Mission Report*, MSC-00171, November 1969, Table 5-I (first 1202 at 102:38:22 mission time; launch 13:32:00 GMT on 16 July 1969, so 4:10:22 PM EDT on 20 July).
- Don Eyles, [LUMINARY Memo #139, "Description of Variable Servicer"](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf), MIT Draper Laboratory, 3 March 1970 (Virtual AGC document library).
- Our emulator: [emulator/index.html](../emulator/index.html), a model, with its assumptions on [the methods page](methods/05-math-against-the-clock.md).
- Companion posts: [Every Bit Had a Price](15-every-bit-had-a-price.md) (fixed point), [A Computer Inside the Computer](09-computer-inside.md) (the interpreter), [Landing on the Moon during a Memory Flush](04-program-alarm.md) (the landing), [Carry On](12-carry-on.md) (the alarm ladder and the fresh start).
le