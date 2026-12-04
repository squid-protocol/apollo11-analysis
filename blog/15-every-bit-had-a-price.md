---
title: "Every Bit Had a Price"
subtitle: "Apollo's guidance computer had no floating point. Its programmers decided by hand where every number's point sat, wrote that choice beside the code, and gave each calculation only as many digits as it needed."
---

<!--
DRAFT for gitgalaxy.io: series post 4 of 12 (Part 1, "The Machine"), file 15. Planning copy, kept in the repo.
Outline: blog/outlines/part1-the-machine.md, "Post 4. Every Bit Had a Price", with the owner's edits of 2026-12-03
evening: the AI-quantization parallel is deleted; the post ends on the owner's key sentence; a worked example (the
single-precision sine, step by step, with the precision climbing as terms are added) is the centrepiece and absorbs
the "How many terms of sine?" interactive.
Source material: math-against-the-clock.md (repo root), its fixed-point, approximation and precision sections. Its
timing half (conic price list, Kepler's search, the twenty-try cap, the two-second beat, 1201/1202) belongs to post 5,
"Math Against the Clock" (16-math-against-the-clock.md), and is only linked here.
Owns (one home per fact): fixed-point scaling; the "SCALED AT" count (194 / 68); the Earth/Moon scale table; "ONLY ONE
SET OF CODING"; MEANINGLESS and the scaling-limit rule; the OVFIND fix (Jan 1969); triple precision (TEPHEM); the sine,
Hastings, square-root and POLY recipes; QUICTRIG as a precision trade (its seconds are post 5's); Encke and
rectification; LSPOS, its fudge factors and year constants.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca, checked with tools/check_quotes.py; "##" transcriber
lines never quoted; times in US Eastern; "EDITOR" notes come out before publishing.
EDITOR: links to other posts point at the current drafts: post 1 = 06-the-fourth-astronaut.md, post 2 =
09-computer-inside.md, post 5 = 16-math-against-the-clock.md (being drafted in parallel). Retarget when the series
is published.

INTERACTIVES (specs only; nothing built):
1. "Pick your scale" (centrepiece, to build; place after the Earth/Moon table). A slider for the exponent k of a
   double-precision position (k = 18 to 31). Readouts: largest value (2^k m), smallest step (2^(k-28) m), and the
   number shown as the AGC would store it (fraction, octal words). Buttons: "Earth" (k = 29), "Moon" (27),
   "Landing" (24), "Encke deviation, Earth" (22), "Moon" (18). A text box for a distance; if it exceeds 2^k the box
   turns red and prints the comment "THE RESULTING SOLUTION WILL BE MEANINGLESS." (CONIC_SUBROUTINES.agc:92).
   Lesson: each bit moved to range is a bit taken from precision.
2. "How many terms of sine?" (optional, small). The static table in the post is the fallback. A chart of the error
   of sin(x) over -90..+90 degrees for 1, 2, 3, 4 textbook (Taylor) terms and for the AGC's three constants, with a
   horizontal band at one step of a 14-bit word (1/16,384). A "fixed point" toggle truncates every intermediate to
   14 bits. Cost axis in instructions (one multiply and one add per term), not seconds (seconds are post 5's).
3. "Encke vs brute force" (optional, lower priority). Integrate a lunar orbit in 28-bit fixed point, whole position
   at 2^27 m vs deviation at 2^18 m; drag the 1% rectification threshold.

METHODS PAGE (move there):
- "SCALED AT" count: occurrences of the phrase over every Luminary099 .agc except HeaderTemplate, MAIN,
  CONTRACT_AND_APPROVALS: 194 occurrences on 191 lines, none on "##" lines; Comanche055 68. Recounted 2026-12-04
  with grep -o on b2608ca. Other notations (B-1, *2(24)M, E:/M: columns) not counted.
- Sine table: worst error over -90..+90 degrees on a 200,001-point grid, in ordinary 64-bit arithmetic: Taylor
  terms of sin(pi*y/2); the AGC's constants C1/2 = .7853134, C3/2 = -.3216147, C5/2 = .0363551
  (FIXED-FIXED_CONSTANT_POOL.agc:181, 208, 131; same values in Comanche055 at 178, 205, 127), doubled. Results:
  0.571, 0.0752, 0.00452, 0.000157 (Taylor 1-4 terms); 0.000108 (AGC, worst at +-90 degrees). One word step
  1/16,384 = 0.000061.
- The 30-degree walk-through models the AGC arithmetic as: angle rounded to 14 bits; every product truncated toward
  zero to 14 bits; sums exact. It is our model, not a yaAGC run. EDITOR: re-run SPSIN on yaAGC with A = 2731
  (octal 05253) before publishing and replace the table if the last digit differs.
- Double-precision sine: coefficients at INTERPRETER.agc:2689-2697; in ordinary arithmetic the five-term polynomial
  is within 5.4e-9 of sin over +-90 degrees (2^-28 = 3.7e-9).
- Scale table derivation: range = 2^k; smallest double-precision step = 2^(k-28); k from
  INTEGRATION_INITIALIZATION.agc:120-137 and SERVICER.agc:1065.
-->

> **Draft.** Part 4 of 12. Code quotes are copied from Luminary 099, the program that flew in Apollo 11's lunar module, and Comanche 055, the command module's program (Virtual AGC transcription, commit b2608ca), and link to their lines. The worked numbers are our own arithmetic; the methods notes say how we did it.

On the afternoon of 20 July 1969, Eastern time, as *Eagle* came down toward the Sea of Tranquility, its computer kept working out where the spacecraft was. That computer had no floating point, the circuitry that lets a modern machine slide a number's decimal point wherever it needs to go. So the programmers had fixed the point of every number in advance, by hand, and written the choice next to the code. Each new position went into memory through this line:

```
		STCALL	R1S		# STORE R SCALED AT 2(+24) M.
```

<small>[SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065)</small>

R is the spacecraft's position. What the computer actually stored was three fractions, each somewhere between minus one and one. Nothing in the hardware recorded that they were distances, or that each had to be multiplied by 2 to the power 24 (16,777,216) to turn into metres. The comment after the `#` is the only place that says so. At its start the landing program sets the flag that selects this routine ([THE_LUNAR_LANDING.agc, lines 75-76](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L75-L76), with the flag's meaning at [FLAGWORD_ASSIGNMENTS.agc, lines 724-725](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FLAGWORD_ASSIGNMENTS.agc#L724-L725)), and its own header describes it as the version for engine burns made "IN THE VICINITY OF AN ASSUMED SPHERICAL MOON" ([SERVICER.agc, lines 1019-1020](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1019-L1020)).

Every quantity in the program was handled this way. Somebody decided how large it could ever get and how fine a step it needed, and those two decisions pulled against each other.

## A fraction with a note beside it

A bit is a single 0 or 1. The Apollo Guidance Computer kept everything in words of 15 bits, plus a sixteenth bit used only to catch memory faults ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes the rest of the machine). One of the 15 gave the sign. The other 14 gave the size, so a single word could tell apart 16,384 steps between zero and one, about four decimal digits.

A pocket calculator copes with 0.0003 and 3,000,000 alike because each number carries a small extra count saying where its decimal point goes. That is floating point. The AGC's arithmetic kept no such count. It read every word as a fraction, with the binary point (the base-two version of a decimal point) fixed just after the sign. To store anything that was not a fraction, the programmer picked a power of two larger than the biggest value the quantity could reach, called its scale, and stored the value divided by that:

> real value = stored fraction × 2<sup>k</sup>

A delay in the lunar module's thruster code shows the idea at its smallest: "17.5 MS, SCALED AT 4 SECONDS" ([AOSTASK_AND_AOSJOB.agc, line 629](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOSTASK_AND_AOSJOB.agc#L629)). The word holds 17.5 milliseconds divided by 4 seconds, about 0.0044. At that scale one step of the word is a quarter of a millisecond, and nothing longer than 4 seconds fits.

Apply the same rule to the landing position. With a scale of 2<sup>24</sup> metres, one word would move in steps of 1,024 metres, far too coarse to land with. So positions, velocities and times took two words, joined into one number of 28 bits. Programmers called this double precision. At 2<sup>24</sup> metres it gives a range of about 16,800 km and a step of about 6 cm.

The phrase "SCALED AT" appears 194 times in Luminary 099 and 68 times in Comanche 055, by our count over each program's source files. The programmers wrote scales in other ways too, as `B-1` or `*2(24)M`, and in places they tracked the exponent line by line, one figure for an Earth orbit and one for a lunar orbit, as in `E:(-29+NR) M:(-27+NR)` ([TIME_OF_FREE_FALL.agc, line 188](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TIME_OF_FREE_FALL.agc#L188)). So the real number of scale notes is well above 194; we did not try to count them all. Reading the source, we found ourselves reading each comment as part of the number it sat beside.

The bookkeeping never stopped. Multiply two fractions and you get a smaller fraction whose scale is the two scales multiplied together, so the programmer added the exponents by hand and shifted the result back to where the next line expected it. If a result grew past its scale it overflowed, meaning it no longer fit in its word, and the answer was garbage.

## Working out a sine, step by step

The sine of an angle comes up wherever a spacecraft turns. In the lunar module, the autopilot turned the angles of its gimbals (the rings that hold the guidance platform) into sines and cosines, in a routine whose header says it runs "4 TIMES A SECOND" ([T4RUPT_PROGRAM.agc, line 1307](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/T4RUPT_PROGRAM.agc#L1307)). The navigation loop did the same during engine burns, through a routine called QUICTRIG. Here is how each would get the sine of 30 degrees.

On a phone, it is one call. Python's `math.sin` of 30 degrees returns 0.49999999999999994. Even that is an approximation. A modern floating-point number keeps 53 bits, about 16 decimal digits, and 30 degrees in radians cannot be written exactly in binary. Behind the call, the phone's maths library runs a short recipe of multiplications and additions of its own, and the hardware places the point after every step.

The AGC did it with this:

```
POLLEY		EXTEND
		MP	TEMK
		TS	SQ
		EXTEND
		MP	C5/2
		AD	C3/2
		EXTEND
		MP	SQ
		AD	C1/2
		EXTEND
		MP	TEMK
		DDOUBL
		TS	TEMK
		TC	Q
```

<small>[SINGLE_PRECISION_SUBROUTINES.agc, lines 54-67](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SINGLE_PRECISION_SUBROUTINES.agc#L54-L67) (Luminary 099; Comanche 055 has the same routine)</small>

`MP` multiplies, `AD` adds, `TS` stores. The routine squares the angle, multiplies the square by a constant, adds a second constant, multiplies by the square again, adds a third, and multiplies by the angle once more. That is a polynomial, a sum of powers of the angle each multiplied by a fixed number: here *x*(C1 + C3*x*² + C5*x*⁴), four multiplications and two additions in all.

The angle arrives as a fraction of a half-turn ("ARGUMENTS SCALED AT PI", the comment on the line that starts the routine, [line 39](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SINGLE_PRECISION_SUBROUTINES.agc#L39)), and a few instructions before POLLEY double it, so that it becomes a fraction of a quarter-turn and an angle of 90 degrees fills the whole word. Look also at the constants' names. C1 is about 1.5706, and a word holds only fractions below one, so C1 cannot be stored. The programmers stored half of every constant, `C1/2` = .7853134 ([FIXED-FIXED_CONSTANT_POOL.agc, line 181](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L181)), and `DDOUBL` doubles the answer at the end to put the missing factor of two back.

Here is the sine of 30 degrees, one step at a time, with every number cut to the 14 bits a word could hold:

| Step | What the code does | Value |
|---|---|---|
| 1 | 30° as a fraction of a half-turn (1/6 is not exact in binary: the word holds 2,731/16,384) | 0.16669 |
| 2 | Double it: now a fraction of 90° | 0.33337 |
| 3 | Square it | 0.11108 |
| 4 | Times C5/2 (0.03636), plus C3/2 (−0.32161) | −0.31757 |
| 5 | Times the square, plus C1/2 (0.78531) | 0.75012 |
| 6 | Times the doubled angle, then double | **0.50012** |

The true answer is 0.5. The AGC's comes out 0.00012 high, two steps of its last bit. <!-- EDITOR: these steps are our model of the arithmetic (14-bit rounding of the angle, products truncated to 14 bits), not a yaAGC run; see METHODS. -->

Why three terms? A short polynomial can never match a sine exactly, but each extra term brings it closer, and each one costs another multiplication and addition. The textbook recipe (the Taylor series, which builds the sine from its behaviour near zero) shows how fast the precision climbs. The table gives the worst error anywhere between −90 and +90 degrees:

| Recipe | Worst error | In steps of one word |
|---|---|---|
| 1 textbook term | 0.57 | about 9,400 |
| 2 textbook terms | 0.075 | about 1,200 |
| 3 textbook terms | 0.0045 | about 74 |
| 4 textbook terms | 0.00016 | about 3 |
| **3 terms, the AGC's constants** | **0.00011** | **about 2** |

The AGC's three constants are not the textbook ones. Its C1 is 1.5706268 where the textbook has 1.5707963, and the other two are nudged further. The textbook recipe is nearly perfect close to zero and worst at 90 degrees; the AGC's version gives up a little accuracy near zero and in return keeps the error small all the way out. Three nudged terms come out slightly better than four textbook ones, within about two steps of the finest difference a single word can show. The listing does not say who chose the constants or how.

Where a calculation needed more, it paid for more. The interpreter's double-precision sine, which the longer navigation calculations call, first folds any angle into the range ±90 degrees, then, in the comment's words, sets up "TO EVALUATE HASTINGS POLYNOMIAL" and calls for a "FOURTH ORDER POLYNOMIAL" in the square of the angle: five constants, each two words long ([INTERPRETER.agc, lines 2682-2697](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2682-L2697)). Cecil Hastings published fitted recipes of this kind in his 1955 book *Approximations for Digital Computers*. Worked out in ordinary arithmetic, the five-term version is within about five billionths of the true sine, close to the finest step that 28 bits allow.

The navigation loop that runs during engine burns, the landing included, took the short sine anyway. QUICTRIG is "INTENDED FOR GUIDANCE CYCLE USE WHERE TIME IS CRITICAL", and it calls the three-term routine, then halves each answer and stores it as a two-word number, with the comment "SCALE DOWN TO MATCH INTERPRETER OUTPUTS" ([POWERED_FLIGHT_SUBROUTINES.agc, lines 127-143](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L127-L143)). Each answer took up two words but carried only one word's worth of digits. How much time that bought is measured in [Math Against the Clock](16-math-against-the-clock.md).

<details>
<summary>Other recipes in the program</summary>

- **Square root.** The routine first picks one of two straight lines as a rough guess for the range the number falls in ("LINEAR APPROXIMATION FOR THIS RANGE."), then improves the guess by division, the method usually credited to Newton: "X1 = X0/2 + .5(MPAC/2)/(X0/2)." ([INTERPRETER.agc, lines 2561-2573](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2561-L2573)).
- **A square root of a negative number.** Rounding can leave a quantity that should be zero slightly below it. The routine checks for that ("SEE IF MAG OF ARGUMENT LESS THAN 10(-4).") and calls a tiny negative number zero; anything more negative stops the job with alarm 1302 ([INTERPRETER.agc, lines 2508-2546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2508-L2546)), listed as "SQRT CALLED WITH NEGATIVE ARGUMENT" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 986](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L986)).
- **One engine for every series.** POLY, the "DOUBLE PRECISION POLYNOMIAL EVALUATOR", works out any polynomial from a table of constants placed right after the call ([INTERPRETER.agc, lines 1007-1039](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L1007-L1039)). The double-precision sine above uses it. [A Computer Inside the Computer](09-computer-inside.md) opens on another of its callers.

</details>

## An Earth scale and a Moon scale

A scale has to fit the biggest value a quantity will ever reach. For a spacecraft going to the Moon, the biggest position is far bigger near the Earth than in lunar orbit, so the navigation code kept two sets of scales and switched between them. The integration routine's header lists them:

```
#										EARTH	MOON
#										 29	 27
#	RRECTCSM(LEM) 	-	RECTIFIED POSITION VECTOR	METERS		2	2
#
#										 7	 5
#	VRECTCSM(LEM)	-	RECTIFIED VELOCITY VECTOR	M/CSEC		2	2
#
#										 28	 28
#	TETCSM(LEM)	-	TIME STATE VECTOR IS VALID	CSEC		2	2
```

<small>[INTEGRATION_INITIALIZATION.agc, lines 120-128](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L120-L128)</small>

Each column is a power of two, typed as a small number on the line above the 2. Position is scaled at 2<sup>29</sup> metres near the Earth and 2<sup>27</sup> metres near the Moon; velocity at 2<sup>7</sup> and 2<sup>5</sup> metres per centisecond (a centisecond is a hundredth of a second); time at 2<sup>28</sup> centiseconds for both. In plainer units, with the 28 bits of double precision:

| Quantity | Near the Earth | Near the Moon | Landing |
|---|---|---|---|
| Position: largest value | about 537,000 km | about 134,000 km | about 16,800 km |
| Position: smallest step | 2 m | 0.5 m | about 6 cm |
| Velocity: largest value | 12,800 m/s | 3,200 m/s | |
| Time: largest value, smallest step | about 31 days, 1 centisecond | same | |

The Moon is about 384,000 km from the Earth, so the Earth scale has room for the whole trip. Near the Moon the distances are smaller, and the same 28 bits buy four times the precision. The conic routines, which work out the simple curved paths a spacecraft follows under one body's pull, say that one program serves both: "ONLY ONE SET OF CODING IS USED, WHETHER THE / EARTH, MOON, OR ANY OTHER CELESTIAL BODY IS SPECIFIED AS THE CENTRAL BODY OF THE PROBLEM, PROVIDED ONE OBSERVES / THE INHERENT SCALE CHANGE REQUIRED IN POSITION, VELOCITY, MU, AND TIME" ([CONIC_SUBROUTINES.agc, lines 48-50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L48-L50)). Mu is the strength of the central body's gravity.

<!-- EDITOR: "Pick your scale" interactive goes here (spec in the comment at the top). -->

The same header gives the rule for choosing the scales: "THE ONLY LIMITATION IN THE SCOPE OF PROBLEM WHICH CAN BE SOLVED BY A PARTICULAR SUBROUTINE IS THE SCALING / LIMIT OF EACH PARAMETER AS SPECIFIED IN THE GSOP. THESE SCALING LIMITS WERE CHOSEN SO THAT ALL FEASIBLE TRAJEC- / TORIES COULD BE HANDLED." ([CONIC_SUBROUTINES.agc, lines 59-61](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L59-L61)). The GSOP, the Guidance System Operations Plan, was the mission's master specification for the software. A few lines further on, the Kepler routine, which predicts where a spacecraft will be after a given time, warns what happens outside those limits: "IF / ANY OF THESE LIMITS ARE EXCEEDED, THE RESULTING SOLUTION WILL BE MEANINGLESS." ([CONIC_SUBROUTINES.agc, lines 91-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L91-L92)).

The interpreter, the program inside the computer that ran most of the navigation maths, kept an overflow indicator, "OVFIND", that was set whenever a sum outgrew its word ([INTERPRETER.agc, line 784](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L784)) and stayed set until something tested it. Kepler tests it at several points to steer its search ([CONIC_SUBROUTINES.agc, lines 606-767](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L606-L767)). Its change log ends with "MOD. NO. - 4 (JAN 1969) BY ROBERTSON:  CLEAR OVFIND AT KEPLER ENTRY" ([CONIC_SUBROUTINES.agc, line 73](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L73)), and the routine's first instruction now does exactly that. Before the change, an overflow left over from the caller's own arithmetic could be read as one of Kepler's. The fix went in six months before Apollo 11 flew.

Time shows where 28 bits ran out. At one centisecond per step they cover about 31 days, plenty for the time stamp on a state vector. The Sun and Moon routine, though, needs the time since 1 July of the launch year, and for that the code keeps a three-word number, scaled at 2<sup>42</sup> centiseconds ("CSEC B-42 (TRIPLE PRECISION)", [ERASABLE_ASSIGNMENTS.agc, line 981](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L981)). That range runs to about 1,400 years. The interpreter has a triple-precision add for jobs like this one ("TRIPLE PRECISION ADD TO MPAC.", [INTERPRETER.agc, line 310](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L310)).

## Spending bits on the small part

The most careful bit-spending is in how the computer followed an orbit over hours. A spacecraft coasting around the Moon follows almost exactly the ellipse that the Moon's pull alone would give it, a conic, which the Kepler routine can work out directly. The small extra tug, mostly from the Moon or the Earth not being perfect spheres, bends the real path away from that ellipse a little at a time. The method named after the astronomer Johann Encke follows the ellipse with Kepler and integrates, step by step, only the difference: "CSMPREC AND LEMPREC PERFORM ORBIT INTEGRATION BY THE ENCKE METHOD TO THE TIME INDICATED IN TDEC1 / ACCELERATIONS DUE TO OBLATENESS ARE INCLUDED." ([INTEGRATION_INITIALIZATION.agc, lines 478-479](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L478-L479)). Oblateness is the flattening of a spinning body at its poles.

On a fixed-point machine a small number can live at a small scale, and the same table that gives position at 2<sup>29</sup> and 2<sup>27</sup> metres gives the position deviation at 2<sup>22</sup> and 2<sup>18</sup> metres ([INTEGRATION_INITIALIZATION.agc, lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L131-L133)). The deviation's smallest step is about 1.6 cm near the Earth, 128 times finer than the 2 m of the whole position, and about 1 mm near the Moon, 512 times finer.

The trick only works while the difference stays small. The integration tests it before each step, at a label called RECTEST, and starts over from a fresh ellipse (a "rectification") if either "TDELTAV OR TNUV EQUALS OR … EXCEEDS 3/4 IN MAGNITUDE", meaning the deviation in position or velocity is three-quarters of the way to overflowing its scale, or if "ABVAL(TDELTAV) EQUALS OR EXCEEDS … .01(ABVAL(RCV))", that is, if the size of the position deviation reaches one per cent of the distance from the centre of the Earth or Moon ([ORBITAL_INTEGRATION.agc, lines 531-542](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L531-L542)). In a low lunar orbit, about 1,850 km from the Moon's centre, the one-per-cent test fires once the drift reaches about 18 km.

The positions of the Sun and Moon got the same thrift. There is no table of the Moon's positions in memory. A routine called LSPOS computes the directions to both from short formulas, and its header calls the Moon's version "THE SIMPLIFIED POSITION VECTOR OF THE MOON" ([LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc, line 69](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L69)): an angle that grows at a steady rate, corrected by two wobbles with periods of 27.5545 and 32 days ([line 74](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L74)). The header is candid about the constants in the Sun's formula: "FUDGE FACTORS TO MINIMIZE THE DEVIATION. THEY ARE STORED AS ONE CONSTANT (CMOD), SINCE" a sine term plus a cosine term can be rewritten as one shifted sine ([lines 59-61](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L59-L61)), which saves a word for each pair. The formulas start from "THE LONGITUDE OF THE SUN FOR MIDNIGHT JUNE 30TH OF THE PARTICULAR YEAR." ([line 48](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L48)), and "ALL CONSTANTS ARE UPDATED BY YEAR." ([line 82](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L82)).

## Where the bits went

Side by side, the choices make a ledger. The short sine got three terms and one word, even inside the navigation loop, and the interpreter's sine got five terms and two. Positions got two words at a scale that changed with the body below, while the slow drift away from an ideal orbit got its own, much finer scale. The days since 1 July got three words. Every one of those decisions is a guess about the largest value a quantity would ever reach and the smallest difference that would matter, and the programmers left each guess in the margin where the next reader could check it.

Precision is not a property of the mathematics. It is a budget you spend, and the Apollo programmers wrote down where they spent every bit.

Bits were one budget. The other was time, and [Math Against the Clock](16-math-against-the-clock.md), which opens Part 2, follows the seconds.

## Before publishing

- [ ] Re-run the 30-degree walk-through on yaAGC (SPSIN with A = 2731, octal 05253) and correct the table if any last digit differs (our model truncates each product to 14 bits; the real MP and DDOUBL keep more of the low word).
- [ ] Hastings: confirm the book (Cecil Hastings Jr., *Approximations for Digital Computers*, Princeton University Press, 1955) and, if possible, that the INTERPRETER.agc:2689-2697 constants are his sheet's (our arithmetic: scaled back to sin(πy/2) they read 1.5707963, −0.6459637, 0.0796897, −0.0046738, 0.0001515). The text says only that he published recipes of this kind.
- [ ] The origin of the single-precision constants (C1/2, C3/2, C5/2) is not in the listing; the text says so.
- [ ] "The landing program switched this routine on when the descent began": THE_LUNAR_LANDING.agc:75-76 sets MUNFLAG in P63's start-up; SERVICER.agc:242-245 calls RVBOTH/MUNRVG when it is set. P12 (ascent) also sets it (P12.agc:48-49). Check with someone who knows P63 whether MUNRVG ran from ignition or only after the first navigation pass.
- [ ] The OVFIND sentence ("could be read as one of Kepler's") is our reading of KEPLERN's first instruction (`SETPD BOV`, line 606) and the BOV tests at 643, 652, 662, 720, 747, 767; the change log gives no reason. Keep it as stated or soften to "the change log does not say why".
- [ ] Phone sine: `math.sin(math.radians(30))` = 0.49999999999999994 in CPython on x86-64; other platforms may print 0.5. Re-run on the publishing machine or say "Python on a laptop".
- [ ] "In a low lunar orbit, about 1,850 km from the Moon's centre": 1,737 km radius + about 110 km altitude; the Apollo 11 CSM orbit was roughly 100 x 120 km. Round figure only.
- [ ] Reader test: can someone who has not read the earlier posts follow "interpreter" and "Kepler" from the one-line definitions here?
- [ ] Owner call: the "Pick your scale" interactive (spec at the top) is the outline's centrepiece and is not built. The post stands on the static table without it.
- [ ] Owner call: a closing parallel (quantized AI models) was deleted by the owner; the SGP4 satellite-tracking parallel is not used either.
- [ ] Retarget links to other posts when the series is published; [Math Against the Clock](16-math-against-the-clock.md) is being drafted in parallel.

- [x] Every AGC quote checked with `python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/15-every-bit-had-a-price.md` (2026-12-04).
- [x] "SCALED AT": 194 occurrences on 191 lines (Luminary 099), 68 (Comanche 055), recounted 2026-12-04 on b2608ca (see METHODS note at the top).
- [x] Scale table: INTEGRATION_INITIALIZATION.agc:120-137 (position, velocity, time, position and velocity deviation, Earth and Moon columns); SERVICER.agc:1065 (2^24 m, landing); MUNRVG's header 1019-1020; R1S is six words, three double-precision components (ERASABLE_ASSIGNMENTS.agc:2466).
- [x] Sine: SPSIN/SPCOS/POLLEY at SINGLE_PRECISION_SUBROUTINES.agc:39-70; constants FIXED-FIXED_CONSTANT_POOL.agc:131, 181, 208 (Comanche 055: 127, 178, 205, same values); callers GPMATRIX (four times a second per its header, T4RUPT_PROGRAM.agc:1307; code 1331-1360) and QUICTRIG (POWERED_FLIGHT_SUBROUTINES.agc:127-154, called from SERVICER.agc:237 and 1243); CD*TR*GS uses the interpretive COSINE (POWERED_FLIGHT_SUBROUTINES.agc:46-110).
- [x] Double-precision sine: fold at INTERPRETER.agc:2658-2679, polynomial 2682-2697 (five constants, POLY with DEC 3).
- [x] Triple precision: TEPHEM "CSEC B-42 (TRIPLE PRECISION)" (ERASABLE_ASSIGNMENTS.agc:981, TIMSUBO equals TEPHEM); LSPOS adds it with TAD (LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:115-121); header lines 92-93 "TEPHEM IS TP".
- [x] Rectification test: ORBITAL_INTEGRATION.agc:531-553 (BOV and 3/4 test on TDELTAV and TNUV; ratio test against RECRATIO). RECTIFY at 628-640 adds the deviation into a new conic.
- [x] Square root: INTERPRETER.agc:2501-2580; alarm 01302 at ASSEMBLY_AND_OPERATION_INFORMATION.agc:986.

## Sources

- Luminary099 and Comanche055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca; file names and line links are that commit's.
- Eldon C. Hall, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), MIT Charles Stark Draper Laboratory, August 1972, Table 2-I, p. 27 (word length and machine figures).
- Cecil Hastings Jr., *Approximations for Digital Computers*, Princeton University Press, 1955.
- [*Apollo 11 Mission Report*](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), MSC-00171, NASA, November 1969 (landing time and lunar orbit).
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [A Computer Inside the Computer](09-computer-inside.md), [Math Against the Clock](16-math-against-the-clock.md).
