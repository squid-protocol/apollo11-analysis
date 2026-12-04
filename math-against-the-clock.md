---
title: "Mathematics Against the Clock"
subtitle: "How do you calculate orbital trajectories when computation itself is a scarce resource?"
---

> **Superseded draft, kept as source material.** This is not part of the published series; its material now lives in posts 4 ([Every Bit Had a Price](blog/15-every-bit-had-a-price.md)) and 5 ([Math Against the Clock](blog/16-math-against-the-clock.md)). The series and its reading order: [README.md](blog/README.md).

*Draft, 2026-12-02. Every quote from the flight code is from Luminary099 (lunar module) unless marked Comanche055 (command module), with file and line in the Virtual AGC transcription ([virtualagc/virtualagc](https://github.com/virtualagc/virtualagc/tree/b2608ca), commit b2608ca). Background facts not taken from the code were checked against outside sources on 2026-12-03: machine specifications from R-700 Vol. III, Table 2-I, p. 27; the Hastings book from Princeton University Press. The modern parallels are general knowledge.*

## The question

Apollo 11 solved orbits on a computer so slow that its own comments price each mathematical step in seconds. Next to Kepler's equation, the routine that predicts where a spacecraft will be, Luminary099 says: "APPROXIMATELY .061 SECONDS FOR INITIALIZATION, .065 SECONDS FOR THE FINAL COMPUTATIONS, PLUS .083 SECONDS FOR EACH ITERATION" (`CONIC_SUBROUTINES.agc:95-96`). Lambert's problem, which finds the velocity needed to get from one point to another in a given time, costs .205 seconds per iteration and allows up to twenty (`CONIC_SUBROUTINES.agc:193` and `CONIC_SUBROUTINES.agc:226`). Twenty iterations come to about 4.3 seconds of a computer that also had to fly the spacecraft.

The machine, in round numbers (published AGC documentation, approximate):

- 15-bit words plus a parity bit, ones'-complement arithmetic, no floating point.
- About 2,000 words of erasable memory and 36,000 words of fixed, hand-woven rope memory.
- A memory cycle of about 11.7 microseconds; a simple addition took two cycles.

Everything below is how the programmers fitted orbital mechanics into that box: by choosing scales, approximations, iteration limits and schedules, and writing each choice down in the code.

## Fixed point: every number carries an invisible exponent

There is no floating point, so the programmer decides in advance where each quantity's binary point sits. A stored value is a fraction between -1 and +1, and the code's comments record the scale it stands for: "SCALED AT PI RADIANS" (`DAPIDLER_PROGRAM.agc:286`), "SCALED AT 4 SECONDS" (`AOSTASK_AND_AOSJOB.agc:629`), "STORE R SCALED AT 2(+24) M" (`SERVICER.agc:1065`). Luminary099 carries 194 "SCALED AT" comments (occurrences of the phrase, on 191 lines, counted over all its program files; Comanche055 has 68), because the exponent lives only in the programmer's head and the comment.

*real value = stored fraction × 2^k*

State vectors use double precision: two 15-bit words, giving 28 bits of magnitude. The integration routines change the scale with the body they orbit (`INTEGRATION_INITIALIZATION.agc:121-127`):

| Quantity | Near the Earth | Near the Moon | Smallest step (double precision) |
| --- | --- | --- | --- |
| Position | 2^29 m (range about 537,000 km) | 2^27 m (about 134,000 km) | 2 m at Earth, 0.5 m at the Moon |
| Velocity | 2^7 m per centisecond (12,800 m/s) | 2^5 m/cs (3,200 m/s) | about 0.05 mm/s at Earth |
| Time | 2^28 centiseconds (about 31 days) | same | 1 centisecond |

The Earth scale is just big enough to reach the Moon (384,000 km away). Near the Moon the ranges are smaller, so the same bits buy four times the precision. The conic routines say this outright: they work for any body "ACCEPTING THE INHERENT SCALE FACTOR CHANGES IN POSITION AND VELOCITY" (`CONIC_SUBROUTINES.agc:80`).

The cost of a wrong scale is spelled out too: if parameters exceed their scaling limits, "THE RESULTING SOLUTION WILL BE MEANINGLESS" (`CONIC_SUBROUTINES.agc:91-92`). The interpreter keeps an overflow indicator, OVFIND, and the January 1969 change to Kepler clears it on entry (`CONIC_SUBROUTINES.agc:73`). Where 28 bits were not enough, the interpreter also offers triple precision (`INTERPRETER.agc:310`).

## Approximation and iteration: good enough, then stop

No function in the program is exact. Each one is a short recipe tuned for the range it will actually see.

- **Sine and cosine, single precision:** a three-term odd polynomial, x(C1 + C3x² + C5x⁴), evaluated with four multiplies and two adds (`SINGLE_PRECISION_SUBROUTINES.agc:36-69`, routine POLLEY). Cosine is sine shifted by a half: `SPCOS	AD	HALF	# ARGUMENTS SCALED AT PI` (line 39).
- **Sine, double precision:** fold the angle into ±90° using sin(x ∓ π) = sin(-x), then "EVALUATE HASTINGS POLYNOMIAL", a fourth-order fit from Cecil Hastings' 1955 book *Approximations for Digital Computers* (Princeton University Press) (`INTERPRETER.agc:2658-2687`).
- **Square root:** pick one of two straight lines as a first guess for the argument's range, then refine it by division, Newton's method (`INTERPRETER.agc:2505-2572`). This is the routine the "KEEP HONEST FOR SQRT" comments are about: Comanche055 `P61-P67.agc:1100`, the line in the Easter-egg viewer, and Luminary's own "KEEP MPAC+2 HONEST FOR SQRT." (Luminary099 `TIME_OF_FREE_FALL.agc:191`), both callers that clear a value's sign before taking a square root.
- **One polynomial engine for all of them:** POLY, the "DOUBLE PRECISION POLYNOMIAL EVALUATOR" in the interpreter's file, evaluates any power series from a table of coefficients placed right after the call (`INTERPRETER.agc:1006-1039`, entry `POLY` at line 1039). It is basic machine code, called with `TC POLY`.

Kepler's equation has no closed-form answer, so it is solved by search. The unknown is a universal variable x, in square-root metres, which works the same for circles, ellipses and hyperbolas. Each pass of KEPLOOP turns the current x into a flight time with an 8th-degree series (`DELTIME`, `CONIC_SUBROUTINES.agc:876-879`), compares it with the time wanted, and pulls in one side of a bracket: "MOVE MAX BOUND IN" (`CONIC_SUBROUTINES.agc:744`) or "MOVE MIN BOUND IN" (`CONIC_SUBROUTINES.agc:764`). It stops when the time error is under a tolerance, EPSILONT.

Two budget rules sit in the comments:

- Speed depends on the first guess, so the caller should pass the last answer; a bad guess is replaced by "A POOR BUT VALID GUESS" (`CONIC_SUBROUTINES.agc:117-118`).
- Lambert is given an iteration counter, and "TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS" (line 226). That cap is about 4.3 seconds of computer time.

## Execution budgets: the two-second heartbeat

Powered flight runs on a fixed beat. SERVICER, the navigation loop, reads the accelerometers, updates position and velocity, and runs the guidance equations, then sets a timer: "WAIT TWO SECONDS FOR READACCS" (`SERVICER.agc:82`). Every piece of landing math has to finish inside that window, alongside the displays, the radar and the autopilot.

Work is rationed by slots, not just time. The Executive, the job scheduler, has a fixed number of places to hold running jobs:

| Resource | How many | What it holds | Alarm when none are free |
| --- | --- | --- | --- |
| Core sets | 8 ("EIGHT SETS OF 12 REGISTERS EACH", `ERASABLE_ASSIGNMENTS.agc:395`) | Any job's registers | 1202, "NO CORE SETS AVAILABLE" (`EXECUTIVE.agc:212`) |
| VAC areas | 5 (VAC1USE to VAC5USE) | Scratch space for jobs that use the interpreter | 1201, "NO VAC AREAS" (`EXECUTIVE.agc:152`) |

(The Executive's own comment is out of date. `EXECUTIVE.agc:162` still says "SEVEN SETS OF ELEVEN REGISTERS EACH", but `NO.CORES DEC 7` (line 167) is a loop count: the search tests a core set, then `CCS` counts 7 down to 0, so it checks eight. The restart code frees eight (`PRIORITY` to `PRIORITY +84D`, `FRESH_START_AND_RESTART.agc:516-524`), and each set is 12 registers (`COREINC DEC 12`, `EXECUTIVE.agc:323`). Comanche055, the command module, has `NO.CORES DEC 6` (`EXECUTIVE.agc:168`) and "SEVEN SETS OF 12 REGISTERS EACH" (`ERASABLE_ASSIGNMENTS.agc:1646`): the LM got one more core set and the old comment came along.)

So Apollo 11's famous alarms were budget alarms: more jobs were asking for slots than the slots allowed. The computer did not crash. It dropped its work, restarted, and resumed the protected jobs from their last checkpoint, and the landing math ran again on the next beat.

The budget also decides which language a routine is written in. The interpreter makes vector math short to write and small in memory, but slow to run, so code switches into it only where it can afford to: "TO INTERPRETIVE AS TIME IS NOT CRITICAL" (`THE_LUNAR_LANDING.agc:302`). Time-critical inner loops, like the single-precision sine, stay in basic machine instructions.

## Precision against capacity: spend bits only on what is small

The cleverest trade is in how orbits are integrated. A spacecraft's path is almost a perfect conic, which Kepler's routine can compute exactly. The Encke method integrates only the small difference between the real path and that conic: here, the extra pull of the flattened Earth or Moon (oblateness). "CSMPREC AND LEMPREC PERFORM ORBIT INTEGRATION BY THE ENCKE METHOD... ACCELERATIONS DUE TO OBLATENESS ARE INCLUDED" (`INTEGRATION_INITIALIZATION.agc:478-479`).

Why it matters on a fixed-point machine: a small number can be stored at a small scale, so the same 28 bits resolve it much more finely. When the difference grows too big to keep that advantage, the code starts over from a fresh conic, which it calls rectification. Its test (`ORBITAL_INTEGRATION.agc:531-545`) fires when either:

1. a deviation value "EQUALS OR EXCEEDS 3/4 IN MAGNITUDE" of its scale, close to overflowing; or
2. the position deviation "EQUALS OR EXCEEDS .01(ABVAL(RCV))", 1% of the distance from the body's centre.

The same thinking shapes where the Sun and Moon are. There is no long table of the Moon's positions in memory. The routine LSPOS computes "THE SIMPLIFIED POSITION VECTOR OF THE MOON" from a mean longitude that grows at a steady rate, minus two periodic corrections with periods of 27.5545 and 32 days (`LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:69-74`). The comment is frank about where the constants come from: "FUDGE FACTORS TO MINIMIZE THE DEVIATION" (line 59). Even those were squeezed: each sine-plus-cosine pair is stored as one amplitude and phase, saving a constant per term.

The Sun's formula starts from "THE LONGITUDE OF THE SUN FOR MIDNIGHT JUNE 30TH OF THE PARTICULAR YEAR" (`LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:48`), so the constants were loaded for the mission's year. The Luminary listing was assembled at 16:27 on July 14, 1969, two days before launch: the date printed on the listing, which the Virtual AGC transcribers copy into a note at the top of each file (for example `ASCENT_GUIDANCE.agc:33-34`).

## Why they timed it: math that runs in pieces

The timings exist because long math never ran alone. A Kepler or Lambert solve was a low-priority job that the computer paused and resumed many times while more urgent work cut in. Designers needed to know how many seconds of computer time it would take, so they could tell whether the answer would be ready before a burn or before the crew needed a display.

The source shows four layers, from the most urgent to the least:

1. **Timed interrupts (Waitlist tasks).** Short pieces of code fired by a hardware clock, which must finish quickly. Every two seconds READACCS reads the accelerometers, then hands the real work to a job: "CA PRIO20 / TC FINDVAC / ... / 2CADR SERVICER # SET UP SERVICER JOB" (`SERVICER.agc:106-109`). It even nudges its own timer so the autopilot's interrupt falls "APPROXIMATELY 70 MILLISECONDS" later, so the two never collide (`SERVICER.agc:88-97`).
2. **Jobs with priorities (the Executive).** Navigation runs at priority 20. Each job lives in one of 8 core sets (7 in the command module), and an interpreter job also needs one of 5 VAC areas to hold its half-finished vectors. Running out of those is what the 1202 and 1201 alarms mean.
3. **A yield point before every interpretive instruction.** This is the stage-by-stage part. Before fetching each instruction, the interpreter checks for waiting work: "CCS NEWJOB # SEE IF A JOB OF HIGHER PRIORITY IS / TCF CHANG2 # PRESENT, AND IF SO, CHANGE JOBS." (`INTERPRETER.agc:92-93`). A Lambert solve can be paused between any two vector operations, mid-iteration, and resumed later with its state intact. The pausing is cooperative: the code checks a flag rather than being forced off by the hardware.
4. **Checkpoints for restarts.** SERVICER's first instruction records a restart point: "TC PHASCHNG # RESTART REREADAC + SERVICER" (`SERVICER.agc:184`). After a 1202 restart, protected jobs resume from their last recorded phase instead of from the beginning.

One limit makes this concrete. Pausing is allowed, but sharing is not: "KEPLER MUST NOT BE CALLED DIRECTLY SINCE AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE THE INTERRUPTED JOB" (Comanche055 `CONIC_SUBROUTINES.agc:136-137`). Kepler kept its working values in fixed memory locations, so two jobs could not be inside it at once. Callers had to go through a wrapper that guaranteed it.

Hand-written machine code ("basic" code) gets no automatic yield points; it must check NEWJOB itself. Outside the Executive and interpreter, Luminary does that in only a handful of places (for example `R30.agc:281`, `P20-P25.agc:2720`). The design rule follows: keep basic code short, and put long math in the interpreter, where it can be cut into pieces.

## What we could build

**The code story: "Twenty iterations is four seconds."** Lead with Lambert's comment: a mathematician's guarantee ("TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS") sitting next to a stopwatch (".205 SECONDS FOR EACH ITERATION"). From there, every section above is one answer to the same question: how do you make each iteration count, and how do you need fewer of them?

**The algorithm example: Kepler's bracketed search, ported.** About 40 lines of Python that follow KEPLOOP step for step: universal variable, the 8th-degree time series, the bracket that moves in, the EPSILONT stop. Run it twice, once in float64 and once in emulated 28-bit fixed point at the Earth and Moon scales, and print the AGC source line beside each step.

**Built: the staged-computation emulator** (`emulator/index.html`, see below). The plan as first written:

**Recommended first build: a staged-computation emulator.** A timeline with lanes for interrupts, jobs and the idle loop. A 2-second clock fires READACCS, which starts SERVICER at priority 20. A low-priority Lambert solve runs as a resumable job that yields at every "interpretive instruction", so the reader watches it get cut into slices, pause mid-iteration and finish seconds later. Sliders add load: a radar stealing cycles, extra display jobs, a narrower slot budget. Push too far and SERVICER copies pile up, the slots fill, an alarm fires, and jobs resume from their last PHASCHNG checkpoint. In JavaScript each job is a generator that yields its cost per step, and a priority scheduler is about 100 lines. The Kepler step can be real math (the 28-bit port above), so the reader watches a real answer converge in pieces.

**Other interactive demos:**

| Demo | What the reader does | What they learn |
| --- | --- | --- |
| Beat the clock | Solve a Kepler problem inside a two-second bar; each iteration spends 0.083 s. Toggle "start from last answer" against "poor but valid guess". | Why a good first guess was worth more than a faster algorithm |
| Pick your scale | Slide the exponent k for position; watch resolution and overflow change, then flip Earth to Moon. | Fixed point: range and precision trade one for one |
| Encke vs brute force | Integrate a lunar orbit in 28-bit fixed point both ways; drag the 1% rectification threshold. | Spend bits on the small difference, not the whole value |
| How many terms of sine? | Add or drop polynomial terms; see the error curve against instructions spent. | Approximations are tuned to a range and a budget |

## The modern parallel: AI models in 8 and 4 bits

The closest living descendant of "SCALED AT 2(+24) M" is a quantized AI model. To fit large models into memory and answer faster, their numbers are cut from 32-bit floats to 8 or even 4 bits. Each block of numbers then carries a scale factor, exactly the AGC's invisible exponent, except the scale is now stored with the data instead of in a comment. The engineering questions are the same ones MIT faced:

| Apollo 1969 | Quantized AI today |
| --- | --- |
| Choose a scale per quantity, Earth or Moon | Choose a scale per tensor or per block of weights |
| Overflow makes the answer "MEANINGLESS" | Outlier values blow the range; they get special handling |
| Encke: store the small deviation at a fine scale | Store small corrections to a base model at low precision |
| Two-second beat, eight job slots | Tokens per second, a fixed memory budget per request |

Two other parallels are worth a sentence each:

- **Satellite tracking on a phone** uses SGP4, a simplified analytic model of an orbit rather than full numerical integration, the same choice as LSPOS's "SIMPLIFIED POSITION VECTOR OF THE MOON".
- **Small flight controllers** on drones and spacecraft still run fixed-rate control loops with hard deadlines, and many microcontrollers without floating-point hardware still use fixed-point arithmetic.

The lesson carries over: precision is not a property of the mathematics. It is a budget you spend, and the Apollo programmers wrote down where they spent every bit and every second.
