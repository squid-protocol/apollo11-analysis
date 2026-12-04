---
title: "Every Bit Had a Price"
subtitle: "Apollo 11's computer couldn't move a decimal point. Its programmers fixed every one by hand, wrote the choice in the margin, and gave each number only the digits it needed."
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
Revised 2026-12-04 after four reviews (blog/reviews/post04-every-bit-had-a-price-2026-12-04.md).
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
  1/16,384 = 0.000061. Machine row: tools/post4/spsin_machine.py (expert review), stored octal constants
  31103/65552/01124 = 12867/-5269/596 over 16384, products truncated: worst 0.00025 (4.2 steps) at 87.8 deg;
  DDOUBL overflows from 88.64 deg and ARG90 returns +-POSMAX.
- The 30-degree walk-through models the AGC arithmetic as: angle rounded to 14 bits; every product truncated toward
  zero to 14 bits; sums exact. It is our model, not a yaAGC run. EDITOR: re-run SPSIN on yaAGC with A = 2731
  (octal 05253) before publishing and replace the table if the last digit differs.
- Double-precision sine: coefficients at INTERPRETER.agc:2689-2697; in ordinary arithmetic the five-term polynomial
  is within 5.4e-9 of sin over +-90 degrees (2^-28 = 3.7e-9).
- Scale table derivation: range = 2^k; smallest double-precision step = 2^(k-28); k from
  INTEGRATION_INITIALIZATION.agc:120-137 and SERVICER.agc:1065.
-->

> **Draft.** Part 4 of 12. Code quotes are copied from Luminary 099, the program that flew in Apollo 11's lunar module, and Comanche 055, the command module's program (Virtual AGC transcription, commit b2608ca), and link to their lines. The worked numbers are our own calculations; the methods notes say how we did them.

Shortly after 4 PM Eastern on 20 July 1969, as *Eagle* came down toward the Sea of Tranquility, its computer kept working out where the spacecraft was. It could not store that position the way a laptop would. The Apollo Guidance Computer (AGC) had no floating point, the circuitry that lets a machine slide a number's point wherever it needs to go. Every number it held was a fraction between minus one and one. The programmers at MIT's Instrumentation Laboratory turned each fraction into meters in advance, by hand, and recorded the choice in one place, a comment beside the code:

```
		STCALL	R1S		# STORE R SCALED AT 2(+24) M.
```

<small>[SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065)</small>

R is the spacecraft's position, stored as three fractions. Nothing in the hardware recorded that they were distances, or that each had to be multiplied by 2 to the power 24 (16,777,216) to become meters. The comment after the `#` is the only place that says so. Choose that power of two badly and, in the words of another routine's header, "THE RESULTING SOLUTION WILL BE MEANINGLESS." ([CONIC_SUBROUTINES.agc, lines 91-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L91-L92)).

Almost every physical quantity in the program was handled this way. Somebody decided how large it could ever get and how fine a step it needed, and those two decisions pulled against each other.

## A fraction with a note beside it

A bit is a single 0 or 1. The computer kept everything in words of 15 bits, plus a sixteenth bit used only to catch memory faults ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes the rest of the machine). One of the 15 gave the sign, and the other 14 the size, so a single word could tell apart 16,384 steps between zero and one, about four decimal digits. A negative number was stored by flipping every bit of the positive one, a scheme called one's complement. It leaves the machine with two zeros, a plus zero and a minus zero.

A pocket calculator copes with 0.0003 and 3,000,000 alike because each number carries a small extra count saying where its point goes. That is floating point. The AGC's arithmetic kept no such count. It read every word as a fraction, with the binary point (the base-two version of a decimal point) fixed just after the sign. To store anything that was not a fraction, the programmer picked a power of two larger than the biggest value the quantity could reach, called its scale, and stored the value divided by that:

> real value = stored fraction × 2<sup>k</sup>

A firing-time limit in the lunar module's thruster code shows the idea at its smallest, "17.5 MS, SCALED AT 4 SECONDS" ([AOSTASK_AND_AOSJOB.agc, line 629](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOSTASK_AND_AOSJOB.agc#L629)). The word holds 17.5 milliseconds divided by 4 seconds, about 0.0044. At that scale one step of the word is a quarter of a millisecond, and nothing longer than 4 seconds fits.

Apply the same rule to the landing position. At a scale of 2<sup>24</sup> meters, one word would move in steps of 1,024 meters, far too coarse to land with. So positions, velocities and times took two words, read together as one number with 28 bits of size. Programmers called this double precision. At 2<sup>24</sup> meters it gives a range of about 16,800 km and a step of about 6 cm.

The phrase "SCALED AT" appears 194 times in Luminary 099 and 68 times in Comanche 055, by our count. The programmers wrote scales in other ways too. In places they tracked the power of two line by line, one figure for an Earth orbit and one for a lunar orbit, as in `E:(-29+NR) M:(-27+NR)` ([TIME_OF_FREE_FALL.agc, line 189](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TIME_OF_FREE_FALL.agc#L189)). So the real number of scale notes is well above 194. Read enough of the source and each comment starts to look like part of the number beside it.

The bookkeeping never stopped. Multiply a quantity scaled at 2<sup>3</sup> by another scaled at 2<sup>3</sup> and the product is scaled at 2<sup>6</sup>. The programmer tracked that by hand and shifted the result back to where the next line expected it. If a result grew past its scale it overflowed, meaning it no longer fit in its word. The hardware noticed when that happened, and code could test for it. Where nobody tested, the answer was simply wrong.

## An Earth scale and a Moon scale

A scale has to fit the biggest value a quantity will ever reach. For a spacecraft going to the Moon, the biggest position is far bigger near the Earth than in lunar orbit. So the navigation code kept two sets of scales and switched between them. The orbit integration's header lists them; each small number is a power of two, typed on the line above its 2:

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

<!-- EDITOR: on a phone this tab-aligned block will not line up. Replace with an image or reflow with spaces before publishing. -->

In plainer units, with the 28 bits of double precision (a centisecond is a hundredth of a second):

| Quantity | Near the Earth | Near the Moon | Landing |
|---|---|---|---|
| Position: largest value | about 537,000 km | about 134,000 km | about 16,800 km |
| Position: smallest step | 2 m | 0.5 m | about 6 cm |
| Velocity: largest value | 12,800 m/s | 3,200 m/s | |
| Time: largest value, smallest step | about 31 days, 1 centisecond | same | |

The Moon is about 384,000 km from the Earth, so the Earth scale has room for the whole trip. Near the Moon the distances are smaller, and the same 28 bits buy four times the precision. The conic routines work out the simple curved path a spacecraft follows under one body's pull. Their header says one program serves both the Earth and the Moon: "ONLY ONE SET OF CODING IS USED, WHETHER THE / EARTH, MOON, OR ANY OTHER CELESTIAL BODY IS SPECIFIED AS THE CENTRAL BODY OF THE PROBLEM, PROVIDED ONE OBSERVES / THE INHERENT SCALE CHANGE REQUIRED IN POSITION, VELOCITY, MU, AND TIME" ([CONIC_SUBROUTINES.agc, lines 48-50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L48-L50)). Mu is the strength of the central body's gravity. The same header says the scales "WERE CHOSEN SO THAT ALL FEASIBLE TRAJEC- / TORIES COULD BE HANDLED" ([lines 59-61](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L59-L61)). Outside them, the Kepler routine, which predicts where a spacecraft will be after a given time, warns that its answer is meaningless.

<!-- EDITOR: "Pick your scale" interactive goes here (spec in the comment at the top). The publisher review recommends a static "bit ruler" figure in its place for launch: one 28-bit bar against Earth (537,000 km, 2 m), Moon (134,000 km, 0.5 m), landing (16,800 km, 6 cm) and the Encke deviation (about 1 mm). -->

The interpreter, the program inside the computer that ran most of the navigation math, kept an overflow indicator called OVFIND. Any overflow in its results set it, and it stayed set until something tested it ([INTERPRETER.agc, line 784](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L784)). The Kepler routine tests it at several points to steer its search. Its change log ends with "MOD. NO. - 4 (JAN 1969) BY ROBERTSON:  CLEAR OVFIND AT KEPLER ENTRY" ([CONIC_SUBROUTINES.agc, line 73](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L73)), and the routine's first instruction now does exactly that. The log gives no reason. Our reading is that before the change, an overflow left over from the caller's own arithmetic could have been taken for one of Kepler's.

Time shows where 28 bits ran out. At one centisecond per step they cover about 31 days, plenty for the time stamp on a position. The Sun and Moon routine, though, counts time from midnight on the 1 July before launch, and for a launch late in the year that midnight lay months back. The code keeps it as a three-word number scaled at 2<sup>42</sup> centiseconds, "CSEC B-42 (TRIPLE PRECISION)" ([ERASABLE_ASSIGNMENTS.agc, line 981](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L981)). Three words cover about 1,400 years.

## Working out a sine, step by step

The sine of an angle comes up wherever a spacecraft turns. In the lunar module, the autopilot turned the angles of the gimbals, the rings that hold the guidance platform, into sines and cosines. Its routine's header says it runs "4 TIMES A SECOND" ([T4RUPT_PROGRAM.agc, line 1307](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/T4RUPT_PROGRAM.agc#L1307)). On a laptop the sine of 30 degrees is one call, and Python returns 0.49999999999999994, itself an approximation carried to about 16 digits. The AGC did it with this:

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

`MP` multiplies, `AD` adds, `TS` stores. The routine squares the angle, multiplies the square by a constant, adds a second constant, multiplies by the square again, adds a third, and multiplies by the angle once more. That is a polynomial, a sum of powers of the angle each multiplied by a fixed number, here *x*(C1 + C3*x*² + C5*x*⁴). One constant, C1, is about 1.57, too big for a word that holds only fractions, so the programmers stored half of every constant and doubled the answer at the end (`DDOUBL`).

Here is the sine of 30 degrees, one step at a time, with every number cut to the 14 bits a word could hold. This is our own calculation of the machine's arithmetic, not a run on an emulator:

| Step | What the code does | Value |
|---|---|---|
| 1 | Take 30° as a fraction of a half-turn (1/6 is not exact in binary; the word holds 2,731/16,384) | 0.16669 |
| 2 | Double it, so it is a fraction of 90° | 0.33337 |
| 3 | Square it | 0.11108 |
| 4 | Times the smallest constant (0.03638), plus the middle one (−0.32159) | −0.31757 |
| 5 | Times the square again, plus the largest (0.78534) | 0.75012 |
| 6 | Times the doubled angle, then double | **0.50012** |

The true answer is 0.5, and the AGC's comes out two steps of its last bit high. Most of the error comes from step 1, where 30 degrees could not be stored exactly. The rest comes from the formula's shape, its rounded constants and the cut after each product.

Each extra term in a formula like this costs one more multiplication and addition. The textbook recipe (the Taylor series, which builds the sine from its behavior near zero) shows how fast precision climbs as terms are added. In ordinary arithmetic, the worst error anywhere between −90 and +90 degrees is:

| Recipe | Worst error | In steps of one word |
|---|---|---|
| 1 textbook term | 0.57 | about 9,400 |
| 2 textbook terms | 0.075 | about 1,200 |
| 3 textbook terms | 0.0045 | about 74 |
| 4 textbook terms | 0.00016 | about 3 |
| 3 terms, the AGC's constants | 0.00011 | about 2 |
| The same, as the machine ran it (constants and every product cut to 14 bits) | 0.00025 | about 4 |

The AGC's constants are not the textbook ones. They were fitted to keep the error small across the whole range instead of perfect near zero, the kind of recipe Cecil Hastings published in his 1955 book *Approximations for Digital Computers*. In exact arithmetic the AGC's three terms beat four textbook ones. As the machine ran them, the worst error is about four steps of the last bit, near 88 degrees. Above about 88.6 degrees the doubled answer would no longer fit in the word. The routine expects that overflow: it catches it and returns the largest value a word can hold, just under one ([lines 40-70](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SINGLE_PRECISION_SUBROUTINES.agc#L40-L70)). The listing does not say who chose the constants or how.

Where a calculation needed more, it paid for more. The interpreter's double-precision sine sets up, in its comment's words, "TO EVALUATE HASTINGS POLYNOMIAL", a "FOURTH ORDER POLYNOMIAL" in the square of the angle with five two-word constants ([INTERPRETER.agc, lines 2682-2697](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2682-L2697)). In ordinary arithmetic it is within about five billionths of the true sine, close to the finest step 28 bits allow.

The navigation loop during engine burns, the landing included, used the short sine anyway. Its routine QUICTRIG is "INTENDED FOR GUIDANCE CYCLE USE WHERE TIME IS CRITICAL". It calls the three-term routine, then halves each answer and stores it as a two-word number, "SCALE DOWN TO MATCH INTERPRETER OUTPUTS" ([POWERED_FLIGHT_SUBROUTINES.agc, lines 127-143](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L127-L143)). The angles it starts from are the gimbal readings, each a single word, so a longer sine could not have recovered digits the input never had. The slower routine it replaced bought little extra accuracy; most of its cost was the trip through the interpreter. How much time the swap saved is measured in [Math Against the Clock](16-math-against-the-clock.md).

<details>
<summary>Other recipes in the program</summary>

The square root picks one of two straight lines as a rough guess ("LINEAR APPROXIMATION FOR THIS RANGE."), then improves it by division, the method usually credited to Newton ([INTERPRETER.agc, lines 2561-2573](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2561-L2573)). Rounding can leave a quantity that should be zero slightly below it, so the routine treats a tiny negative number as zero. Anything more negative stops the job with alarm 1302 ([lines 2508-2546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2508-L2546)). POLY, the "DOUBLE PRECISION POLYNOMIAL EVALUATOR", works out any polynomial from a table of constants placed right after the call ([lines 1007-1039](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L1007-L1039)). The double-precision sine uses it, and [A Computer Inside the Computer](09-computer-inside.md) opens on another of its callers.

</details>

## Spending bits on the small part

A spacecraft coasting around the Moon follows almost exactly the ellipse that the Moon's pull alone would give it, and the Kepler routine can work that out directly. In lunar orbit the small extra tug comes mostly from the Moon not being a perfect sphere. Between the Earth and the Moon, the integration also adds the Sun's pull and that of whichever body is not at the center. The method named after the astronomer Johann Encke follows the ellipse with Kepler and adds up, step by step, only the difference ([INTEGRATION_INITIALIZATION.agc, lines 478-479](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L478-L479)).

On a fixed-point machine a small number can live at a small scale. The same header that gives position at 2<sup>29</sup> and 2<sup>27</sup> meters gives the position difference at 2<sup>22</sup> and 2<sup>18</sup> meters ([lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L131-L133)). Its smallest step is about 1.6 cm near the Earth, 128 times finer than the 2 m of the whole position. Near the Moon it is about 1 mm, 512 times finer.

That only works while the difference stays small. Before each step the integration checks the difference. It starts over from a fresh ellipse if the position or velocity difference is three-quarters of the way to overflowing its scale. It also starts over if the position difference reaches one percent of the distance to the center of the Earth or Moon ([ORBITAL_INTEGRATION.agc, lines 531-542](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L531-L542)). In a low lunar orbit, roughly 1,850 km from the Moon's center, that second test fires once the drift reaches about 18 km.

The positions of the Sun and Moon were computed rather than stored. There is no table of the Moon's positions in memory. A routine called LSPOS works out the directions to both from short formulas, "THE SIMPLIFIED POSITION VECTOR OF THE MOON" in its header's words ([LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc, line 69](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L69)). Its constants are "FUDGE FACTORS TO MINIMIZE THE DEVIATION" ([lines 59-61](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L59-L61)), and its header reminds the reader that "ALL CONSTANTS ARE UPDATED BY YEAR." ([line 82](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc#L82)).

## Where the bits went

The short sine got three terms and one word, even inside the navigation loop; the interpreter's got five terms and two. Positions got two words at a scale that changed with the body below. The slow drift away from an ideal orbit got its own much finer scale, and the date got three words.

Precision is not a property of the mathematics. It is a budget you spend, and the Apollo programmers wrote down where they spent every bit.

Bits were one budget. The other was time, and [Math Against the Clock](16-math-against-the-clock.md) follows the seconds.

## Before publishing

- [x] 2026-12-04 proofread (blog/reviews/proofread/post04-every-bit-had-a-price-2026-12-04.md): 3 corrections; AGC expanded at first use, one comma, "percent".
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post04-every-bit-had-a-price-2026-12-04.md): long citation sentences split (86, 119, 123, 129, 180, 185, 191, 195, 197), "the Kepler routine" named, unclear pronouns fixed, pseudo-cleft cut; closing sentence untouched.
- [x] 2026-12-04 review fixes, each checked in the source: sine table split into exact-arithmetic and machine rows (stored constants FIXED-FIXED :131/181/208 octal comments; tools/post4/spsin_machine.py); overflow is detected and used (SPSIN TS skip and ARG90, SINGLE_PRECISION_SUBROUTINES.agc:40-70); LSPOS stores amplitude and phase (the phases AARG, BARG, CARG, LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:82), so the "saves a word" claim is cut; MUNFLAG line and the flag citations moved out; TIME_OF_FREE_FALL quote is line 189; ZONE3LIM is a firing-time limit (ERASABLE_ASSIGNMENTS.agc:1927); OVFIND covers any interpretive overflow; TEPHEM is the time from 1 July before launch (:92-93); QUICTRIG reframed (single-word gimbal angles); one's complement stated; 30-degree table labeled as our model in the text; stored constants shown; error split stated; scale section moved before the sine.
- [ ] Owner call: the closing key sentence ("Precision is not a property...") stays as the owner wrote it; the HN review reads it as a "not X, it's Y" closer.
- [ ] Figures (publisher): static "bit ruler" and a sine error chart; fix the tab-aligned scale header for phones.

- [ ] Re-run the 30-degree walk-through on yaAGC (SPSIN with A = 2731, octal 05253) and correct the table if any last digit differs (our model truncates each product to 14 bits; the real MP and DDOUBL keep more of the low word).
- [ ] Hastings: confirm the book (Cecil Hastings Jr., *Approximations for Digital Computers*, Princeton University Press, 1955) and, if possible, that the INTERPRETER.agc:2689-2697 constants are his sheet's (our arithmetic: scaled back to sin(πy/2) they read 1.5707963, −0.6459637, 0.0796897, −0.0046738, 0.0001515). The text says only that he published recipes of this kind.
- [ ] The origin of the single-precision constants (C1/2, C3/2, C5/2) is not in the listing; the text says so.
- [ ] "The landing program switched this routine on when the descent began": THE_LUNAR_LANDING.agc:75-76 sets MUNFLAG in P63's start-up; SERVICER.agc:242-245 calls RVBOTH/MUNRVG when it is set. P12 (ascent) also sets it (P12.agc:48-49). Check with someone who knows P63 whether MUNRVG ran from ignition or only after the first navigation pass.
- [ ] The OVFIND sentence ("could be read as one of Kepler's") is our reading of KEPLERN's first instruction (`SETPD BOV`, line 606) and the BOV tests at 643, 652, 662, 720, 747, 767; the change log gives no reason. Keep it as stated or soften to "the change log does not say why".
- [x] Phone sine now "Python on a laptop" (CPython x86-64 prints 0.49999999999999994).
- [ ] "In a low lunar orbit, about 1,850 km from the Moon's center": 1,737 km radius + about 110 km altitude; the Apollo 11 CSM orbit was roughly 100 x 120 km. Round figure only.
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

- How we measured: [methods for this post](methods/04-every-bit-had-a-price.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Luminary099 and Comanche055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca; file names and line links are that commit's.
- Eldon C. Hall, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), MIT Charles Stark Draper Laboratory, August 1972, Table 2-I, p. 27 (word length and machine figures).
- Cecil Hastings Jr., *Approximations for Digital Computers*, Princeton University Press, 1955.
- [*Apollo 11 Mission Report*](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), MSC-00171, NASA, November 1969 (landing time and lunar orbit).
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [A Computer Inside the Computer](09-computer-inside.md), [Math Against the Clock](16-math-against-the-clock.md).
