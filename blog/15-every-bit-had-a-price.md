---
title: "Every Bit Had a Price"
subtitle: "The lost art of computing with fixed decimal points, and all the weird issues that pop up with it."
---

<!--
DRAFT for gitgalaxy.io: series post 4 (Part 1, "The Machine"), file 15. Planning copy, kept in the repo.
Outline: blog/outlines/part1-the-machine.md, "Post 4. Every Bit Had a Price", with the owner's edits of 2026-12-03
evening: the AI-quantization parallel is deleted; the post ends on the owner's key sentence; a worked example (the
single-precision sine, step by step, with the precision climbing as terms are added) is the centrepiece and absorbs
the "How many terms of sine?" interactive.
Source material: math-against-the-clock.md (repo root), its fixed-point, approximation and precision sections. Its
timing half (conic price list, Kepler's search, the twenty-try cap, the two-second beat, 1201/1202) belongs to post 5,
"Math Against the Clock" (16-math-against-the-clock.md), and is only linked here.
Owns (one home per fact): fixed-point scaling; the "SCALED AT" count (194 / 68); the Earth/Moon scale table; "ONLY ONE
SET OF CODING"; MEANINGLESS and the scaling-limit rule; the OVFIND fix (Jan 1969); triple precision (TEPHEM); the sine and
Hastings recipes; QUICTRIG as a precision trade (its seconds are post 5's); Encke and
rectification. (Square root, POLY and LSPOS are told on the methods page.)
Revised 2026-12-04 after four reviews (blog/reviews/post04-every-bit-had-a-price-2026-12-04.md).
Revised 2026-12-05 from the owner's review of the print copy: new subtitle; opens on floating point today and the owner's
first-person line; restructured as two dangers (overflow, lost precision) told as scenes; square root, POLY, LSPOS,
the E:/M: notation, the Earth-side Encke figures and one's complement moved to the methods page.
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

<p class="track">The machine · 4 of 5</p>

> **Draft.** Post 4. Code quotes are copied from Luminary 099, the program that flew in Apollo 11's lunar module, and Comanche 055, the command module's program (Virtual AGC transcription, commit b2608ca), and link to their lines. The worked numbers are our own calculations; the methods notes say how we did them.

Type the distance to the Moon into a laptop, 384,400,000 meters, and add one millimeter. Python answers 384400000.001. Nobody told it where the decimal point should go, or how many digits the answer would need.

The laptop works that out by itself, because it uses floating point. Each number is stored in two parts: its digits, and a separate count that says where the point goes. The standard 64-bit number, called a double, keeps 53 binary digits, about 15 to 16 decimal digits. It can hold values from about 10<sup>−308</sup> to 10<sup>308</sup>. The same kind of number holds the width of an atom and the distance to the farthest galaxy. A student can type an orbit equation as the textbook prints it and get the right answer, without once asking how large or small the numbers inside it will grow.

We have it that good and hardly notice. Honestly, I never appreciated floating-point computation until this article.

Apollo 11 had none of this. The Apollo Guidance Computer (AGC) had no floating point. Every number it held was a fraction between minus one and one, with the point fixed in one place. The programmers at MIT's Instrumentation Laboratory decided, for each quantity, how many meters or seconds a full word stood for. Every choice balanced two dangers. Make the range too small and a large value overflows, growing too big to fit. Make it too large and the fine digits fall off the end. They made that choice by hand, again and again, and wrote it in a comment beside the code:

```
                STCALL  R1S             # STORE R SCALED AT 2(+24) M.
```

<small>[SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065)</small>

R is the spacecraft's position, stored as three fractions. Nothing in the hardware recorded that they were distances, or that each had to be multiplied by 2 to the power 24 (16,777,216) to become meters. The comment after the `#` is the only place that says so. Choose that power of two badly and, in the words of another routine's header, "THE RESULTING SOLUTION WILL BE MEANINGLESS." ([CONIC_SUBROUTINES.agc, lines 91-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L91-L92)).

This post is about a lost, arcane art, one that people abandoned as soon as they could. I wrote it in detail on purpose, to show the sheer audacity it took to store a number before floating point, and then to calculate with it. As you read, notice where your eyes glaze over and your mind drifts off. Storing numbers in fixed point, on a machine this short of memory, does not sit naturally with how most people think, and the mind-numbing detail is kind of the point. This is coding on hard mode. Make it through and we get to calculate the sine of an angle, which needs a small mathematical proof of its own. Somewhere along the way you may wonder, as I did, whether we should have gone to the Moon at all, as it becomes embarrassingly clear that the engineers were forcing a poor rock of silicon to do math it never seemed to want to do.

## A fraction with a note beside it

A bit is a single 0 or 1. The AGC kept everything in words of 15 bits, plus a check bit that arithmetic never sees ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes the rest of the machine). One bit gave the sign and the other 14 the size, so a word could tell apart 16,384 steps between zero and one, about four decimal digits. A negative number was stored with every bit of the positive one flipped, a scheme called ones' complement.

The AGC read every word as a fraction, with the binary point (the base-two version of a decimal point) fixed just after the sign. To store anything that was not a fraction, the programmer picked a power of two larger than the biggest value the quantity could reach, called its scale, and stored the value divided by that:

> real value = stored fraction × 2<sup>k</sup>

<details class="curious">
<summary>For the curious: a scale at its smallest</summary>

A firing-time limit in the lunar module's thruster code shows the idea at its smallest, "17.5 MS, SCALED AT 4 SECONDS" ([AOSTASK_AND_AOSJOB.agc, line 629](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/AOSTASK_AND_AOSJOB.agc#L629)). The word holds 17.5 milliseconds divided by 4 seconds, about 0.0044. At that scale one step of the word is a quarter of a millisecond, and nothing longer than 4 seconds fits.

</details>

The landing position shows the cost. At a scale of 2<sup>24</sup> meters, one word would move in steps of 1,024 meters, far too coarse to land with. So positions, velocities and times took two words, read together as one number with 28 bits for the size. Programmers called this double precision. At 2<sup>24</sup> meters it gives a range of about 16,800 km and a step of about 6 cm.[^scaledat]

[^scaledat]: By our count the phrase "SCALED AT" appears 194 times in Luminary 099 and 68 times in Comanche 055, and the programmers wrote scales in other ways too.

The bookkeeping never stopped. Multiply a quantity scaled at 2<sup>3</sup> by another scaled at 2<sup>3</sup> and the product is scaled at 2<sup>6</sup>. A laptop adjusts the point after every multiplication by itself. On the AGC the programmer tracked it by hand and shifted the result back to where the next line expected it. If a result grew past its scale it overflowed. The hardware noticed when that happened, and code could test for it. Where nobody tested, the answer was simply wrong.

## Too big: an Earth scale and a Moon scale

A scale has to fit the biggest value a quantity will ever reach. Near the Earth a spacecraft's distance from the center can be hundreds of thousands of kilometers; in lunar orbit it is under 2,000. One scale for both would waste precision near the Moon. So the navigation code kept two sets of scales and switched between them, and the orbit integration's header lists both.

<details class="curious">
<summary>For the curious: the code's own table of scales</summary>

**1. How is the table written?** Each small number is a power of two, typed on the line above its 2, because a 1969 line printer had no superscripts. Read across: position is scaled at 2<sup>29</sup> meters near the Earth and 2<sup>27</sup> near the Moon.

```
#                                                                               EARTH   MOON
#                                                                                29      27
#       RRECTCSM(LEM)   -       RECTIFIED POSITION VECTOR       METERS          2       2
#
#                                                                                7       5
#       VRECTCSM(LEM)   -       RECTIFIED VELOCITY VECTOR       M/CSEC          2       2
#
#                                                                                28      28
#       TETCSM(LEM)     -       TIME STATE VECTOR IS VALID      CSEC            2       2
```

<small>[INTEGRATION_INITIALIZATION.agc, lines 120-128](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L120-L128)</small>

**2. What do the exponents buy?** A two-word number has 28 bits after the sign, so its smallest step is the scale divided by 2<sup>28</sup>:

| Quantity | Scale | Largest value | Smallest step |
|---|---|---|---|
| Position, Earth | 2<sup>29</sup> m | 536,870,912 m, about 537,000 km | 2<sup>29</sup> ÷ 2<sup>28</sup> = 2 m |
| Position, Moon | 2<sup>27</sup> m | 134,217,728 m, about 134,000 km | 2<sup>27</sup> ÷ 2<sup>28</sup> = 0.5 m |
| Velocity, Earth | 2<sup>7</sup> m/cs | 128 m per centisecond = 12,800 m/s | about 0.00005 m/s |
| Velocity, Moon | 2<sup>5</sup> m/cs | 32 m per centisecond = 3,200 m/s | about 0.00001 m/s |
| Time | 2<sup>28</sup> cs | 268,435,456 cs = 2,684,355 s, about 31.1 days | 1 cs |

**3. What happens when a value crosses the line?** Switching from the Earth's scale to the Moon's is a shift of the binary point by two places: the same position, stored at 2<sup>27</sup> instead of 2<sup>29</sup>, is the stored fraction times 4.

</details>

The Earth scale reaches about 537,000 km. The Moon is about 384,000 km from the Earth, so the Earth scale has room for the whole trip. Near the Moon the same 28 bits buy four times the precision. The conic routines work out the simple curved path a spacecraft follows under one body's pull. Their header says "ONLY ONE SET OF CODING IS USED" for the Earth and the Moon ([CONIC_SUBROUTINES.agc, lines 48-50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L48-L50)). The program stays the same; only the scales change.

<figure class="scroll-x">
<img src="img/15-step-ruler.svg" width="100%" alt="The same 28 bits step 2 m near the Earth, 0.5 m near the Moon and about 6 cm for the landing; the drift from the ellipse near the Moon steps about 1 mm, 512 times finer than the whole position; one word at the landing scale would step 1,024 m.">
<figcaption>The smallest step one stored number can take, on a scale where each tick is ten times the last: the scale divided by 2<sup>28</sup> for two words, or by 2<sup>14</sup> for one. Inset: one word, a sign and 14 bits with the binary point after the sign. Scales from INTEGRATION_INITIALIZATION.agc, lines 120-133, and SERVICER.agc, line 1065. Drawn by <code>tools/word_figures.py</code>.</figcaption>
</figure>


<details class="curious">
<summary>For the curious: the leftover overflow flag, in the code</summary>

An overflow could also hide. A warning flag left over from one calculation could be mistaken for a warning in the next. Six months before the landing, the Kepler routine, which predicts where a spacecraft will be after a given time, was changed to clear the flag as it starts: "MOD. NO. - 4 (JAN 1969) BY ROBERTSON:  CLEAR OVFIND AT KEPLER ENTRY" ([CONIC_SUBROUTINES.agc, line 73](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L73)).

**1. What sets the flag?** The interpreter, the program inside the computer that ran most of the navigation math ([A Computer Inside the Computer](09-computer-inside.md)), keeps an overflow flag in a memory word called OVFIND. "THE INTERPRETIVE OVERFLOW INDICATOR OVFIND IS SET NON-ZERO IF OVERFLOW OCCURS" in any of its arithmetic ([INTERPRETER.agc, line 784](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L784)). Nothing clears it until someone tests it.

**2. How does code test it?** With the interpretive instruction `BOV`, "branch on overflow". Its machine code reads the flag with `CCS`, which jumps by sign and leaves the value's size minus one in the accumulator:

```
BOV(B)          CCS     OVFIND          # BRANCH ON OVERFLOW TO BASIC OR INTERP.
                TCF     +2
                TCF     DANZIG
                TS      OVFIND
```

<small>[INTERPRETER.agc, lines 2951-2954](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2951-L2954)</small>

A flag of +1 or −1 leaves 0, and `TS OVFIND` writes that 0 back. So testing the flag also clears it. A flag of zero means no overflow, and `TCF DANZIG` goes on to the next instruction.

**3. How do you clear it on purpose?** Give `BOV` a branch address of `+1`, the very next word: the program goes to the same place either way, and the only effect is a clear flag. That is the January 1969 fix, the first instruction of the Kepler routine, `KEPLERN SETPD BOV` with `+1` as its address ([CONIC_SUBROUTINES.agc, lines 606-608](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L606-L608)). Without it, a flag left by the caller's arithmetic would answer Kepler's first `BOV` ([lines 640-647](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L640-L647)) and skip a square root after a division that was fine. The log gives no reason for the fix; that consequence is our reading of the code.

</details>

Even 28 bits ran out once. One centisecond, a hundredth of a second, per step covers about 31 days, plenty for the time stamp on a position. But the Sun and Moon routine counts time from midnight on the 1 July before launch, and for a launch late in the year that midnight lay months back. So that one clock got three words, "CSEC B-42 (TRIPLE PRECISION)" ([ERASABLE_ASSIGNMENTS.agc, line 981](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L981)). Three words cover about 1,400 years.

## Too coarse: the sine of 30 degrees

The other danger is losing the small digits, and the sine shows it. In the lunar module, the autopilot turned the angles of the gimbals, the rings that hold the guidance platform, into sines and cosines. Its routine's header says it runs "4 TIMES A SECOND" ([T4RUPT_PROGRAM.agc, line 1307](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/T4RUPT_PROGRAM.agc#L1307)). On a laptop the sine of 30 degrees is one call, and Python returns 0.49999999999999994, itself an approximation carried to about 16 digits.

The AGC's routine is fourteen words of code. It takes the angle as a fraction *x* of 90 degrees and computes *x*(C1 + C3*x*² + C5*x*⁴) from three constants stored in the rope. Here is the sine of 30 degrees the way the machine worked it, with every number cut to the 14 bits a word could hold. This is our own calculation of the machine's arithmetic, not a run on an emulator:

| Step | What the code does | Value |
|---|---|---|
| 1 | Take 30° as a fraction of a half-turn. 1/6 is not exact in binary; the word holds 2,731 steps (octal 05253) | 0.16669 |
| 2 | Double it, so it is a fraction of 90° | 0.33337 |
| 3 | Square it | 0.11108 |
| 4 | Times C5 (0.03638), plus C3 (−0.32159) | −0.31757 |
| 5 | Times the square again, plus C1 (0.78534) | 0.75012 |
| 6 | Times the doubled angle, then double | **0.50012** |

The true answer is 0.5, and the AGC's comes out two steps of its last bit high.

<details class="curious">
<summary>For the curious: the code, the constants, and what it cost</summary>

**1. How does the angle get into range?** It arrives as a fraction of a half-turn ("ARGUMENTS SCALED AT PI", [SINGLE_PRECISION_SUBROUTINES.agc, lines 38-53](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SINGLE_PRECISION_SUBROUTINES.agc#L38-L53)), so −1 to +1 means −180 to +180 degrees. `DOUBLE` turns it into a fraction of 90 degrees; beyond ±90 the doubling overflows, and six instructions fold the angle back with sin(180° − θ) = sin θ. The cosine enters one line earlier and adds a half, 90 degrees.

**2. What constants does it use?** Three, typed as decimals and stored as octal words in the shared pool of constants ([FIXED-FIXED_CONSTANT_POOL.agc, lines 131-208](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L131-L208)). Decoding them by hand:

| Constant | Stored word (octal) | As a number of steps | Value (÷ 16,384) | Doubled |
|---|---|---|---|---|
| C1/2 | 31103 | 3×4,096 + 1×512 + 1×64 + 0×8 + 3 = 12,867 | 0.78534 | 1.57068 |
| C3/2 | 65552 | negative: flip the bits, 77777 − 65552 = 12225 octal = 5,269 | −0.32159 | −0.64319 |
| C5/2 | 01124 | 512 + 64 + 16 + 4 = 596 | 0.03638 | 0.07275 |

C1 is about 1.57, too big for a word that holds only fractions, so the programmers stored half of every constant and doubled the answer at the end.

**3. What does the routine do with them?**

```
POLLEY          EXTEND
                MP      TEMK
                TS      SQ
                EXTEND
                MP      C5/2
                AD      C3/2
                EXTEND
                MP      SQ
                AD      C1/2
                EXTEND
                MP      TEMK
                DDOUBL
                TS      TEMK
                TC      Q
```

<small>[SINGLE_PRECISION_SUBROUTINES.agc, lines 54-67](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SINGLE_PRECISION_SUBROUTINES.agc#L54-L67) (Luminary 099; Comanche 055 has the same routine)</small>

Fourteen words of code: ten instructions, four of them multiplications, each behind an `EXTEND`. With *x* the angle as a fraction of 90 degrees, the routine computes *x*(C1 + C3*x*² + C5*x*⁴): square the angle, times C5, plus C3, times the square, plus C1, times the angle, then double (`DDOUBL`).

**4. What did it cost?** In memory cycles of 11.72 microseconds each: `EXTEND` 1, `MP` 3, `TS` 2, `AD` 2, `DDOUBL` 3, `TC` 1. The polynomial is 4×1 + 4×3 + 2×2 + 2×2 + 3 + 1 = 28 cycles, about 0.33 milliseconds. For an angle under 90 degrees, the range check before it adds 8 more, about 0.42 ms in all. (Cycle counts from Virtual AGC's emulator, `yaAGC/agc_engine.c`.)

**5. What is the answer word for 30 degrees?** The answer word is octal 20002. One half is 20000, so the machine's sine of 30 degrees is one half plus two steps of its last bit.

**6. Where do the two steps come from?** The largest share, almost half, comes from step 1, where 30 degrees could not be stored exactly. The rest comes from the formula's shape, its rounded constants and the cut after each product, in about equal parts.

</details>

<details class="curious">
<summary>For the curious: why only three terms</summary>

Each extra term costs one more multiplication and addition, and a single word cannot show more precision than its last bit. The textbook recipe (the Taylor series, which builds the sine from its behavior near zero) shows how fast precision climbs as terms are added. In ordinary arithmetic, the worst error anywhere between −90 and +90 degrees is:

| Recipe | Worst error | In steps of one word |
|---|---|---|
| 1 textbook term | 0.57 | about 9,400 |
| 2 textbook terms | 0.075 | about 1,200 |
| 3 textbook terms | 0.0045 | about 74 |
| 4 textbook terms | 0.00016 | about 3 |
| 3 terms, the AGC's constants | 0.00011 | about 2 |
| The same, as the machine ran it (constants and every product cut to 14 bits) | 0.00025 | about 4 |

<figure class="scroll-x">
<img src="img/15-sine-error.svg" alt="Error of each sine recipe from 0 to 90 degrees on a log scale. Each textbook term cuts the worst error by ten times or more, from 0.57 to 0.00016. The AGC's three fitted terms stay near one step of a word across the whole range and beat four textbook terms; as the machine ran them, cut to 14 bits, the worst error is about four steps, near 88 degrees.">
<figcaption>The same recipes, angle by angle. The textbook terms are nearly perfect near zero and worst at 90 degrees; the AGC's fitted constants spread a small error evenly across the range. Worst error within each degree, in ordinary arithmetic except the dashed line, which models the machine's 14-bit products (our model, not a run on the AGC).</figcaption>
</figure>

**Why are the AGC's constants different?** They are not the textbook ones. With the angle as a fraction *x* of 90 degrees, the textbook series is sin(90°·*x*) = (π/2)*x* − (π/2)³*x*³/6 + (π/2)⁵*x*⁵/120 − …. Side by side, with the AGC's doubled constants:

| Term | Textbook | AGC (doubled) | Change |
|---|---|---|---|
| *x* | π/2 = 1.5707963 | 1.5706268 | −0.01% |
| *x*³ | −(π/2)³/6 = −0.6459641 | −0.6432294 | −0.4% |
| *x*⁵ | (π/2)⁵/120 = 0.0796926 | 0.0727102 | −8.8% |

The last term is cut by almost a tenth, which makes up for the terms the routine leaves out. Constants fitted this way keep the error small across the whole range instead of perfect near zero, the kind of recipe Cecil Hastings published in his 1955 book *Approximations for Digital Computers*. The listing does not say who chose them or how.

</details>

Where a calculation needed more, it paid for more. The interpreter had a double-precision sine, good to about five billionths.

Yet the navigation loop during engine burns, the landing included, used the short sine, in a routine meant for use "WHERE TIME IS CRITICAL". Its angles came from gimbal readings, each a single word, so a longer sine could not have recovered digits the input never had.

<details class="curious">
<summary>For the curious: the long sine and the short one</summary>

**1. What is the long sine?** The interpreter's double-precision sine sets up, in its comment's words, "TO EVALUATE HASTINGS POLYNOMIAL", a "FOURTH ORDER POLYNOMIAL" with five two-word constants ([INTERPRETER.agc, lines 2682-2697](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2682-L2697)). In ordinary arithmetic it comes within about five billionths of the true sine.

**2. What does the burn loop use instead?** A routine called QUICTRIG, "INTENDED FOR GUIDANCE CYCLE USE WHERE TIME IS CRITICAL" ([POWERED_FLIGHT_SUBROUTINES.agc, line 127](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L127)). It calls the three-term routine above.

**3. How does a one-word answer fit with two-word navigation math?** QUICTRIG halves each answer and stores it as a two-word number, "SCALE DOWN TO MATCH INTERPRETER OUTPUTS" ([POWERED_FLIGHT_SUBROUTINES.agc, lines 127-143](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L127-L143)).

</details>

## Storing only the change

When a number is large but changes only a little, the programmers stored the little change at a fine scale instead of the whole number. Orbits are the example. A spacecraft coasting around the Moon follows almost exactly the ellipse that the Moon's pull alone would give it, and the Kepler routine can work that ellipse out directly. The small extra tug comes mostly from the Moon not being a perfect sphere. So the integration follows the ellipse with Kepler and adds up, step by step, only the drift away from it, a method named after the astronomer Johann Encke ([INTEGRATION_INITIALIZATION.agc, lines 478-479](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L478-L479)).

The payoff is precision. Near the Moon the whole position, scaled at 2<sup>27</sup> meters, moves in steps of 0.5 m. The drift is scaled at 2<sup>18</sup> meters, so it moves in steps of about 1 mm, 512 times finer ([lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L131-L133)).

The catch is that a small scale holds only a small number, so when the drift grows too large the integration starts over from a fresh ellipse.

<details class="curious">
<summary>For the curious: when the integration starts over</summary>

Before each step the integration checks the drift. It starts over from a fresh ellipse if the drift in position or velocity is three-quarters of the way to overflowing. It also starts over once the drift reaches one percent of the distance to the center of the Earth or Moon ([ORBITAL_INTEGRATION.agc, lines 531-542](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ORBITAL_INTEGRATION.agc#L531-L542)). In a low lunar orbit, roughly 1,850 km from the Moon's center, that happens once the drift reaches about 18 km.

</details>

## A lost art

A good programmer had to be part mathematician. One sine took the series and how far to trust a shortened one, binary and ones' complement to store the constants, and the analysis to know how large the worst error could get. The navigation around it ran on vectors and matrices ([A Computer Inside the Computer](09-computer-inside.md)), and orbits were stepped forward a small interval at a time, calculus done in finite steps and fixed point.

Our view, after reading this code, is that we have spent the decades since moving the mathematics out of sight, into floating-point hardware, libraries and languages that do the work for us. Is that just how people are? Do we want to talk to computers the way we talk to each other?

A modern laptop gives every number 64 bits and never asks. On the AGC the sine got one word and three terms. This post has walked through why I think coding was once considered so difficult and so prestigious: you practically needed a math PhD to solve a coding problem.

---

**Next:** [Math Against the Clock](16-math-against-the-clock.md)\
One routine promised its answer in twenty tries at a fifth of a second each, on a computer that had to steer every two seconds.

## Before publishing

- [x] 2026-12-06 owner's proof notes: new paragraph before "A fraction with a note beside it" (a lost, arcane art; the detail is the point; coding on hard mode), and a new closing in the owner's words (do we want to talk to computers as we talk to each other; "you practically needed a math PhD"). The owner cut "That is mostly a gift...", "even during the landing, and the date got three words" and the old key sentence ("Precision is not a property..."), so that sentence no longer ends the post (their own cut). Both passages are the owner's view, not measured findings.
- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the two-zeros clause and the repeated 53-bit sentence (ones' complement kept in one sentence, since the closing names it), the plain-units scale table (the fold's table and the ruler figure carry it) and the recap of the MEANINGLESS header; folded the 17.5 ms thruster example, the OVFIND paragraph, the octal answer word, the 30-degree error split and the rectification thresholds.
- [x] 2026-12-05 owner review notes: folds thinned to one line each; framing line after the opening and a closing "A lost art" section from the owner's note (his view, not a measured finding).
- [x] 2026-12-05 technical folds: scale-table listing re-expanded at 8-column tabs with the five scales worked out; OVFIND fold shows SETOVF2, BOV(B) (test clears the flag), the BOV +1 idiom at KEPLERN and the BOV/SQRT test it protects; sine fold adds the range-reduction prologue (checked in a ones'-complement model: 120° -> 0.86621, 150° -> 0.50012), the three constants decoded from octal (C3/2 via ones' complement), "fourteen words: ten instructions plus four EXTENDs", answer word 20002 octal, cost 28 MCT (+8 prologue) from yaAGC's timing table; textbook-vs-AGC coefficient table; main text says ones' complement and "the largest share, almost half" (error split at 30°: input 0.91, formula 0.30, constants 0.31, truncation 0.48 LSB of 2.0).
- [x] 2026-12-05 text-dump pass: OVFIND paragraph now point first with a four-step fold; double-precision sine and QUICTRIG reduced to the two ideas with the Hastings quotes and the halving in a fold; "why only three terms" fold rebuilt as four steps; SCALED AT count to a footnote; the fourteen-instruction line moved into the code fold.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md, branch series-frame-trial): frame question posed in the opening; the 20 July clock sentence cut from the opening; owner's subtitle and first-person line kept; closing moral ("Precision is not a property...") and the "Bits were one budget" hand-off cut; new ending answers the question and names fixed-point scaling as the method hardware retired; Next footer to Math Against the Clock; "Part 4 of 12" dropped; "the answer is meaningless" now "the result is meaningless" (sentence_stats false positive). The Mission Report source still says "(landing time and lunar orbit)" though the landing time left with the clock sentence.
- [x] 2026-12-05 owner review of the print copy applied: new subtitle; new opening (floating point today, then the AGC); sections retold as overflow and lost-precision scenes; "Spending bits on the small part" rewritten point-first as "Storing only the change"; "Where the bits went" rewritten point-first as the close; cut material moved to the methods page.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post04-every-bit-had-a-price-2026-12-04.md): 3 corrections; AGC expanded at first use, one comma, "percent".
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post04-every-bit-had-a-price-2026-12-04.md): long citation sentences split (86, 119, 123, 129, 180, 185, 191, 195, 197), "the Kepler routine" named, unclear pronouns fixed, pseudo-cleft cut; closing sentence untouched.
- [x] 2026-12-04 review fixes, each checked in the source: sine table split into exact-arithmetic and machine rows (stored constants FIXED-FIXED :131/181/208 octal comments; tools/post4/spsin_machine.py); overflow is detected and used (SPSIN TS skip and ARG90, SINGLE_PRECISION_SUBROUTINES.agc:40-70); LSPOS stores amplitude and phase (the phases AARG, BARG, CARG, LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:82), so the "saves a word" claim is cut; MUNFLAG line and the flag citations moved out; TIME_OF_FREE_FALL quote is line 189; ZONE3LIM is a firing-time limit (ERASABLE_ASSIGNMENTS.agc:1927); OVFIND covers any interpretive overflow; TEPHEM is the time from 1 July before launch (:92-93); QUICTRIG reframed (single-word gimbal angles); one's complement stated; 30-degree table labeled as our model in the text; stored constants shown; error split stated; scale section moved before the sine.
- [x] 2026-12-05 orchestrator: the owner's key sentence ("Precision is not a property...") restored above the answer paragraph; the frame's no-moral rule does not override the owner's own line. "The only one in the series" dropped (00 and 15 also name hand-planned memory overlays as retired).
- [x] 2026-12-05 three-track pass: the re-asked question ("How do you fly to the Moon on a computer that cannot move a decimal point?") cut from the opening (laptop and distance-to-the-Moon opening kept); the closing's five-item summary cut to the laptop against two of the AGC's choices, still ending on the owner's sentence; Next teaser unchanged (a concrete Lambert hook).
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: "How much time the swap saved is measured in Math Against the Clock" cut (05 never measures it); scales lead-in now stands with the fold closed (the power-of-two note moved inside the fold, the table lead-in no longer ends in a colon); 15-bit word gains "plus a check bit that arithmetic never sees" to match 01; "28 bits for the size"; SCALED AT sentence reordered; the overflow colon setup cut. Rejected: "until this article" -> "until I read this code" (owner's first-person line, left for the owner). Not done: calculator caveat on the sine table (could); bit-ruler figure.
- [x] Figures (publisher): the tab-aligned scale header now scrolls sideways on phones (tools/article.css: listings no longer wrap). (Sine error chart done 2026-12-05: img/15-sine-error.svg from tools/sine_chart.py, which stops if the curves' worst errors drift from the table.) (The static bit ruler is done; see the next line.)
- [x] 2026-12-05 figure added: img/15-step-ruler.svg (log ruler of the smallest step: 1 mm drift near the Moon, 6 cm landing, 0.5 m Moon, 2 m Earth, 1,024 m one word at the landing scale; inset of a sign + 14-bit word with the binary point).

- [ ] Re-run the 30-degree walk-through on yaAGC (SPSIN with A = 2731, octal 05253) and correct the table if any last digit differs (our model truncates each product to 14 bits; the real MP and DDOUBL keep more of the low word).
- [ ] Hastings: confirm the book (Cecil Hastings Jr., *Approximations for Digital Computers*, Princeton University Press, 1955) and, if possible, that the INTERPRETER.agc:2689-2697 constants are his sheet's (our arithmetic: scaled back to sin(πy/2) they read 1.5707963, −0.6459637, 0.0796897, −0.0046738, 0.0001515). The text says only that he published recipes of this kind.
- [ ] The origin of the single-precision constants (C1/2, C3/2, C5/2) is not in the listing; the text says so.
- [ ] "The landing program switched this routine on when the descent began": THE_LUNAR_LANDING.agc:75-76 sets MUNFLAG in P63's start-up; SERVICER.agc:242-245 calls RVBOTH/MUNRVG when it is set. P12 (ascent) also sets it (P12.agc:48-49). Check with someone who knows P63 whether MUNRVG ran from ignition or only after the first navigation pass.
- [ ] The OVFIND sentence ("could be read as one of Kepler's") is our reading of KEPLERN's first instruction (`SETPD BOV`, line 606) and the BOV tests at 643, 652, 662, 720, 747, 767; the change log gives no reason. Keep it as stated or soften to "the change log does not say why".
- [x] Phone sine now "Python on a laptop" (CPython x86-64 prints 0.49999999999999994).
- [ ] "In a low lunar orbit, about 1,850 km from the Moon's center": 1,737 km radius + about 110 km altitude; the Apollo 11 CSM orbit was roughly 100 x 120 km. Round figure only.
- [ ] Reader test: can someone who has not read the earlier posts follow "interpreter" and "Kepler" from the one-line definitions here?
- [x] 2026-12-05 owner asked Claude to choose: the static ruler stays and the interactive is not built (its spec stays at the top for a later version). Owner call was: the "Pick your scale" interactive (spec at the top) is the outline's centrepiece and is not built. The post stands on the static table without it.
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
