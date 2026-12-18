---
title: "A Computer Inside the Computer"
subtitle: "How do you navigate by vectors on a computer that cannot multiply them?"
---

<!--
DRAFT for gitgalaxy.io: series post 02 (Part 1, "The Machine"), file 09. Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md (trial branch series-frame-trial).
Revised 2026-12-04 after four reviews (blog/reviews/post02-computer-inside-2026-12-04.md) and the owner's outline edits
(blog/outlines/part1-the-machine.md, "Post 2").
Owner brief (2026-12-03): "A Computer Inside the Computer": the interpreter. Draft and setup. Why have a virtual
machine at all? Why was it needed and what did it do?
Every number comes from tools/interpreter_census.py (interpreter/summary.json), run on Luminary 099 and Comanche 055
(Virtual AGC commit b2608ca) with each line's words from Virtual AGC's assembled (yaYUL) listings, saved from
https://www.ibiblio.org/apollo/listings/<prog>/<file>.agc.html, matched to the source by text.
Opcode numbers: the Block II table in Virtual AGC's yaYUL (Pass.c), extracted as name/octal/operand-count facts.
Generated pieces: interpreter/index.html + interpreter/data.js (tools/interpreter_census.py); img/09-languages.svg
(tools/interpreter_chart.py).
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
Line numbers are lines of the Virtual AGC transcription files.
METHODS PAGE (moved out of the body):
- At-a-glance table (interpreter/summary.json): words of program memory used 36,539 / 36,504 of 36,864 (99.1% / 99.0%);
  classified 36,220 / 36,090 (the rest not matched from the listings); native 20,732 / 18,027; interpretive 11,275 /
  13,622; data 4,066 / 4,307; other 147 / 134; interpretive share of code (native + interpretive) 35.2% / 43.0%; of all
  assembled words 30.9% / 37.5%; operations 8,263 / 9,863; INTERPRETER.agc 2,076 / 2,074 words (RTB_OP_CODES not
  included: 130 / 199). "About a third" in the dek = of the instructions; the CM's share is 43%.
- Decoding check: 4,167 / 4,167 and 5,004 / 5,004 opcode words decode to the names in the source. This checks our
  decoder against yaYUL's listings and opcode table (a modern reconstruction), not against 1969 hardware.
- Classifier: sorts lines by operator; operand words an interpretive opcode expects count as interpretive (the Kepler
  loop has a variable named TC). Mixed routine = a labelled routine with both native and interpretive words.
- TRNSPSPD: CM ANGLFIND.agc:298-317, 19 interpretive words; LM ATTITUDE_MANEUVER_ROUTINE.agc:682-702, EXIT + 18 native
  (9 INDEX FIXLOC / DXCH pairs) + TC INTPRET + RVQ = 21 words. Source: twins_v1_literals_offsets/FINDING.md line 54.
- Per-file shares (LM): LUNAR_LANDING_GUIDANCE_EQUATIONS 321 of 915 code words (35%); SERVICER 286 of 1,101 (26%);
  P20-P25 39%.
- Saving model: (8,263 x k) - (11,275 + 2,076) for k = 2, 3. The 8,263 include 610 STORE and 250 EXIT.
- Interpreter shared 99.6% between Comanche 055 and Luminary 099: shared_code/FINDING.md line 19 (outline said 99.7%).
-->

<p class="track">The machine · 2 of 5</p>

> **Draft.** Code quotes come from Luminary 099 (the lunar module's program) and Comanche 055 (the command module's), Virtual AGC transcription, commit b2608ca. Word counts come from Virtual AGC's assembled listings and our own script; the memory saving is a model, and labeled as one.

The hardware the Apollo team used came without an operating system of the kind we know today, and without libraries. It didn't even have instructions for vector math, and navigating in space is mostly just that. So they built each tool they needed out of the few the machine had. It reads like a survival story. Drop a skilled programmer in the wilderness with a knife and some string, and watch them make every other tool on the long walk home.

The most ambitious tool was a whole second computer. The programmers at MIT's Instrumentation Laboratory designed a better computer, one that thought in vectors and matrices, and ran it as a program inside the real one. About a third of the instructions in the flight software were written for that imaginary machine. The real hardware never ran them directly. On a simple addition the imaginary machine ran about twenty times slower than the real one. It was there to save memory. They could have written the vector math directly in the machine's own instructions, and it would have run faster, but it would not have fit. How much over? By our estimate, in a model explained below, roughly 8% to 30% over the lunar module's memory budget. The price of the interpreter was time, and the programmers chose, a few lines at a time, where they could afford to pay it.

These are the cold, hard decisions you make when handed too little memory to go to the Moon. You teach the computer to pretend to be a different computer with a more compact language, and then program in that instead. As you would imagine, this makes the system far more complex. Today, we would just upgrade the memory and call it good.

The memory this post saves is program memory: the rope that held the code, fixed before launch. The next post, [Travel Tips](08-many-tenants.md), is about the other kind, the small working memory where every changing number lived, and the very different trick that stretched it.

## A control computer asked to do vector math

The Apollo Guidance Computer was designed to run a spacecraft's equipment: read sensors, fire thrusters, keep time. Most of its instructions work on one 15-bit word. A few can move or add a two-word number, but none multiplies two of them. Nothing in the hardware knows what a vector is.

The spacecraft's position is three numbers (x, y and z), its velocity three more, and the guidance platform's orientation a three-by-three table of nine. Each number needed more digits than one word holds, so it took two words, sometimes three. "Take the cross product of position and velocity, then scale it to length one" is two lines on paper and dozens of machine instructions.

## An imaginary machine

The interpreter is about 2,000 words of real machine code that pretends to be a different computer. That imaginary computer has vectors, matrices and two-word numbers as basic types. Its instructions say so. `VLOAD` loads a whole vector, `VXV` takes a cross product, `MXV` multiplies a matrix by a vector, and `UNIT` scales a vector to length one. It also has `SQRT`, `SIN` and `COS`. It even kept track of whether it was holding a vector or a single number.

<details class="curious">
<summary>For the curious: what else the imaginary machine knew</summary>

**1. Where does it keep results in progress?** On a stack, which it calls the push-down list.

**2. How does it step through tables?** With index registers.

**3. How does it know what kind of number it holds?** A memory word called `MODE` records whether the result in progress is "+1 FOR TP, +0 FOR DP, OR -1 FOR VECTOR" (triple precision, double precision or vector; [ERASABLE_ASSIGNMENTS.agc, line 389](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L389)).

**4. What does that buy?** One instruction, `VXSC`, can scale a vector by a number without being told which operand is which.

**5. What about memory banks?** The interpreter chooses the right bank of working memory for each variable it touches ([INTERPRETER.agc, lines 46-49](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L46-L49)), a chore native code did by hand ([Travel tips!](08-many-tenants.md) explains banks).[^superbank]

</details>

[^superbank]: The same comment block warns that the interpreter "DOES NOT SWITCH SUPERBANKS", a second level of program-memory banking.

MIT's design documents say plainly what this was for. Charles Muntz designed and documented the interpreter, from an idea MIT sources credit to Hal Laning.[^origins] He opened his 1965 *Users Guide to the Block II AGC/LGC Interpreter* with the bargain: "The limitations of a space-borne guidance computer indicate the desirability of storage savings at the expense of some execution time ... Such a trade-off may be achieved with an interpreter." ([R-489](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf), p. 1).

[^origins]: Muntz's first memo on it, in January 1963, was titled "A List Processing Interpreter for AGC4", for an earlier version of the computer. Laning, with Neal Zierler, had written one of the first algebraic compilers, for MIT's Whirlwind computer, working by 1953 ([Knuth and Trabb Pardo, 1976](https://apps.dtic.mil/sti/citations/ADA032123)).

## What it saved: memory (a model)

By our estimate, the interpreter saved the lunar module between 3,200 and 11,400 words of program memory.

Why does it save anything? Interpretive code packs an operation into well under two words: about 1.4 on average in the lunar module, counting address words, or 0.73 operations per word (["How it worked"](#how-it-worked-two-instructions-in-every-word), below, shows how). Native code, the real machine's own instructions, needs several words for the same vector work.

That comes to 9% to 31% of the lunar module's program memory, in a program that already used 99% of it.

<details class="method">
<summary>How we counted: the memory saving</summary>

Nobody wrote an all-native Apollo program, so the saving can only be estimated. Here is the lunar module.

**1. How many operations?** 8,263 interpretive operations.

**2. What would each cost natively?** Simple arithmetic costs about one native word per operation; vector work costs far more, since loading one vector natively takes about nine words. We assume 2 to 3 native words per operation on average: 16,526 to 24,789 words.

**3. What does the interpretive version cost?** 11,275 words of interpretive code plus the 2,076-word interpreter: 13,351.

**4. The difference.** 16,526 − 13,351 = 3,175, about 3,200 words (9% of the 36,864-word program memory), up to 24,789 − 13,351 = 11,438 (31%). The command module comes out at 11% to 38%. Both rates are our assumption, and probably low: hand-written native versions of three flight sequences (a load and square, a vector add, a cross product) came to 3 to 5.6 native words per operation.

Every count here comes from our script, [tools/interpreter_census.py](https://github.com/squid-protocol/apollo11-analysis/blob/main/tools/interpreter_census.py), run on Virtual AGC's assembled listings; it writes [interpreter/summary.json](https://github.com/squid-protocol/apollo11-analysis/blob/main/interpreter/summary.json).

</details>

<!-- EDITOR: calibrate the 2-3 words per operation by hand-writing native versions of a few real interpretive sequences (one scalar, one vector, one matrix formula). Expert review: the rate should be set per kind of operation (scalar about 1, data moves about 1.4, vector operations several), weighted by the opcode mix in interpreter/summary.json. -->

## What it cost: time

Before any arithmetic happens, every interpretive operation is first read and looked up, and only then does the native code that carries it out run. That costs time. According to MIT's own figures, "A double-precision add order in basic machine language takes about 35 microseconds to be executed, while the analogous interpretive language order has been estimated to take about 660 microseconds" ([R-700, Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), p. 157). For an add, that is about nineteen times slower.

Vector work took longer still. A cross product took about 5 milliseconds ([R-489](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf), p. 55), and the code's own comments price even the small pieces; the two-word multiply is "49 MCT = .573 MS." ([INTERPRETER.agc, line 939](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L939)).

<details class="curious">
<summary>For the curious: reading ".573 MS", the two-word multiply</summary>

**1. What is an MCT?** One memory cycle, 11.7 microseconds. Every instruction takes a whole number of them.

**2. What does the routine compute?** Each number is two words, a major part and a minor part: *a* = *a*₁ + *a*₀·2⁻¹⁴, and the same for *b*. Their product is

*ab* = *a*₁*b*₁ + (*a*₁*b*₀ + *a*₀*b*₁)·2⁻¹⁴ + *a*₀*b*₀·2⁻²⁸

four products of single words, which is all the hardware's `MP` can do. Here is the routine, schoolbook long multiplication in base 16,384:

```
DMPSUB          INDEX   ADDRWD          # GET MINOR PART OF OPERAND AT C(ADDRWD).
                CA      1
                TS      MPAC    +2      # THIS WORKS FOR SQUARING MPAC AS WELL.
                CAF     ZERO            # SET MPAC +1 TO ZERO SO WE CAN ACCUMULATE
                XCH     MPAC    +1      # THE PARTIAL PRODUCTS WITH DAS
                TS      MPTEMP          # INSTRUCTIONS.
                EXTEND
                MP      MPAC    +2      # MINOR OF MPAC X MINOR OF C(ADDRWD).

                XCH     MPAC    +2      # DISCARD MINOR PART OF ABOVE RESULT AND
                EXTEND                  # FORM MAJOR OF MPAC X MINOR OF C(ADDRWD).
                MP      MPAC
                DAS     MPAC    +1      # GUARANTEED NO OVERFLOW.
                
                INDEX   ADDRWD          # GET MAJOR PART OF ARGUMENT AT C(ADDRWD).
                CA      0
                XCH     MPTEMP          # SAVE AND BRING OUT MINOR OF MPAC.
DMPSUB2         EXTEND  
                MP      MPTEMP          # MAJOR OF C(ADDRWD) X MINOR OF MPAC.
                DAS     MPAC    +1      # ACCUMULATE, SETTING A TO NET OVERFLOW.

                XCH     MPAC            # SETTING MPAC TO 0 OR +-1.
                EXTEND
                MP      MPTEMP          # MAJOR OF MPAC X MAJOR OF C(ADDRWD).
                DAS     MPAC            # GUARANTEED NO OVERFLOW.
                TC      Q               # 49 MCT = .573 MS. INCLUDING RETURN.
```

<small>[INTERPRETER.agc, lines 914-939](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L914-L939)</small>

It does the four multiplications from the smallest up. The minor × minor product lands below the last word kept, so the routine throws away its low half ("DISCARD MINOR PART OF ABOVE RESULT"). The two middle products are added with `DAS`, a two-word add, and then the major × major. What is left is a three-word answer in `MPAC`.

**3. Where do 49 cycles come from?** Counting each instruction's cycles (2 for most, 3 for `MP` and `DAS`, 1 for `EXTEND` and `TC`):

| Instructions | Count | Cycles each | Cycles |
|---|---|---|---|
| `INDEX`, `CA`, `TS`, `CAF`, `XCH` | 11 | 2 | 22 |
| `MP` | 4 | 3 | 12 |
| `DAS` | 3 | 3 | 9 |
| `EXTEND` | 4 | 1 | 4 |
| `TC Q` (the return) | 1 | 1 | 1 |
| **Total** | | | **48** |

The comment's 49 is one more; the likeliest is the `TC DMPSUB` that called it. And 49 × 11.7 µs = 573 µs, the comment's ".573 MS". (Cycle counts from the instruction timing table in Virtual AGC's emulator, `yaAGC/agc_engine.c`.)

A cross product needs six of these multiplies: 6 × 49 = 294 cycles, about 3.4 ms of the 4.90 ms Muntz's guide lists for the whole operation.

</details>

So they chose a language for each job. Just after touchdown, the landing program switches into interpretive code with the comment "TO INTERPRETIVE AS TIME IS NOT CRITICAL" ([THE_LUNAR_LANDING.agc, line 302](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L302)).

`DELTIME` shows the same choice made inside one routine. This short routine in the lunar module's flight program works out how long a spacecraft takes to travel part of its orbit. The Kepler loop, which calculates where a spacecraft will be after a given time, calls it on every pass. In 31 lines it changes language four times.

```
DELTIME         EXIT
                TC      POLY
                DEC     8
                2DEC    .083333334
                ...
                TC      INTPRET
                STODL   S(XI)
                        XI
                EXIT
                TC      POLY
```

<small>[CONIC_SUBROUTINES.agc, line 876 on](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L876-L906) (Luminary 099)</small>

`EXIT` belongs to the imaginary machine and means "stop interpreting; what follows is real machine code". `TC POLY` is real machine code, a fast routine for a polynomial ([Every Bit Had a Price](15-every-bit-had-a-price.md) shows a polynomial like it computing the sine). `TC INTPRET` hands control back to the imaginary machine, which stores the result and leaves again for a second polynomial.

## How it worked: two instructions in every word

Interpretive code is small because two instructions fit in one memory word. An interpretive operation code is 7 bits long and a word holds 15, so each word carries two of them. The address of the number an instruction works on gets a word of its own.

When the program reaches `TC INTPRET`, a routine named `DANZIG` takes over. It reads the next word, splits out the two instructions, runs a piece of real machine code for each, and comes back for the next word, until an `EXIT` drops back into ordinary machine code.

<details class="curious">
<summary>For the curious: following one word through the interpreter</summary>

The first line of the Kepler loop is `KEPLOOP DLOAD DSQ`, "load X, square it" ([CONIC_SUBROUTINES.agc, lines 711-712](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L711-L712)). The assembler turned it into the octal word 63545, with the address of X in the word after it. Here is what the interpreter does with them, in order.

Here is the heart of the interpreter's loop, where every interpretive word arrives:

```
NEWOPS          INDEX   LOC                     # ENTRY TO BEGIN BY PICKING OP CODE PAIR.
                CA      0                       # MAY BE AN OPCODE PAIR OR A STORE CODE.
                CCS     A                       # TEST SIGN AND GET DABS(A).
                TCF     DOSTORE                 # PROCESS STORE CODE.

LOW7            OCT     177

                TS      EDOP                    # OP CODE PAIR.  LEAVE THE OTHER IN EDOP
                MASK    LOW7                    # WHERE CCS EDOP WILL HONOR IT NEXT.

OPJUMP          TS      CYR                     # LOWWD ENTERS HERE IF A RIGHT-HAND OP
                CCS     CYR                     # CODE IS TO BE PROCESSED.  TEST PREFICES.
                TCF     OPJUMP2                 # TEST SECOND PREFIX BIT.

                TCF     EXIT                    # +0 OP CODE IS EXIT.
```

<small>[INTERPRETER.agc, lines 98-112](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L98-L112)</small>

**1. Is it a pair of operations or a store?** `NEWOPS` fetches the word and tests its sign with `CCS A`. A store instruction packs its code and its address into one word and is positive: `TCF DOSTORE`. A word holding two operations is stored with every bit flipped, which makes it negative. In bits, 63545 is 110 011 101 100 101: the first bit is 1, so it is negative and holds two operations.

**2. Which two?** `CCS` does two jobs at once. For a negative word it leaves the size minus one: flip the bits, 001 100 010 011 010 = 14232, then subtract one, 14231. The codes are stored plus one, so that zero is free to mean `EXIT` (line 112, "+0 OP CODE IS EXIT"), and this subtraction undoes the plus one for the right-hand code. Then:

- `TS EDOP` stores 14231 in `EDOP`, a register that shifts whatever is stored in it seven places right, so it now holds the left-hand code, 061.
- `MASK LOW7` keeps the low seven bits of 14231: 0 011 001 = 031, `DLOAD`. It runs first.
- On the next trip round the loop, `CCS EDOP` finds 061 waiting and subtracts one: 060, `DSQ`.

<figure class="scroll-x">
<img src="img/09-word-63545.svg" width="100%" alt="The single word 63545 holds two instructions. Flipped bit by bit it reads 14232; after the sign bit, its two 7-bit fields read 061 and 032, and one less than each gives 060, DSQ (square it, run second), and 031, DLOAD (load X, run first).">
<figcaption>The word 63545 from <code>KEPLOOP DLOAD DSQ</code> (Luminary 099, CONIC_SUBROUTINES.agc, line 711), taken apart in four steps: its bits, the bits flipped, the split into a sign and two 7-bit fields, and one subtracted from each field. The colours mark the two fields, not the two spacecraft. Drawn by <code>tools/word_figures.py</code>.</figcaption>
</figure>

**3. Run them.** `OPJUMP` sends each code to its machine code: `DLOAD`'s first, which takes the next word as the address of X, then `DSQ`'s, which squares what is already loaded and needs no address. Two operations, two words. Then the loop reads the next word, until an `EXIT` hands control back to ordinary machine code.

</details>

## Where each language lives

<figure class="scroll-x">
<img src="img/09-languages.svg" width="100%" alt="Two bars, one per program, splitting the assembled words of program memory by kind. Lunar module (Luminary 099): native instructions 57%, interpretive code 31%, data and constants 11%. Command module (Comanche 055): native 50%, interpretive 38%, data 12%.">
<figcaption>What fills each program's memory, counted over all assembled words, data included (about 36,000 in each). The colours mark kinds of word, not the two spacecraft. Drawn by <code>tools/interpreter_chart.py</code> from <code>interpreter/summary.json</code>.</figcaption>
</figure>

The split follows time pressure more than subject. Math went into the interpreter where it could afford to run slowly, so the orbit math is almost all interpretive. Code that talks to hardware or must react quickly is entirely native: the display and keyboard program, the autopilots, the timed interrupt that services the platform and displays, and the interpreter itself.

The landing is the telling case: all math, but against the clock. Its guidance equations are only 35% interpretive, and SERVICER, the navigation loop that ran every two seconds during powered flight, 26%.

<details class="method">
<summary>How we counted: the numbers behind the split</summary>

**1. How interpretive is the orbit math?** `ORBITAL_INTEGRATION` and `CONIC_SUBROUTINES` are 99% interpretive, the rendezvous programs about 90%, and in the command module the re-entry control 90%.

**2. How big is the all-native display program?** The display and keyboard program is about 2,100 words, none of them interpretive.

**3. How often do the two languages share a routine?** In the lunar module, 188 routines mix the two languages, like `DELTIME`; in the command module, 217. The routine boundaries are from the [GitGalaxy](https://github.com/squid-protocol/gitgalaxy) scan; sorting each line into native, interpretive or data is our own script's work.

</details>

## Try it

<figure class="narrow-only">
<a href="../interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711"><img src="img/09-viewer-still.png" alt="The interpreter viewer open on line 711 of the lunar module's CONIC_SUBROUTINES, the KEPLOOP line: the listing marks almost every line orange for interpretive code, and the side panel takes the word 63545 octal apart into its two 7-bit opcodes, DLOAD first and DSQ second, each with a link to the native routine that runs it."></a>
<figcaption>The interpreter viewer, open on the word 63545 in the Kepler loop. <a href="../interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711">Open the viewer</a> to take any orange line apart.</figcaption>
</figure>

<iframe class="wide-only" src="../interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711" title="Apollo 11 interpreter viewer" width="100%" height="1250" style="border:0"></iframe>

Pick any orange line in the [interpreter viewer](../interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711) to take its word apart: the octal word, the two operation codes inside it, and a link to the native routine that carries each one out. The presets start at `DELTIME`, the Kepler loop, the cross product and the dispatcher.

## Then and now

The interpreter has relatives. In 1953 IBM's [Speedcoding](https://www.softwarepreservation.org/projects/FORTRAN/paper/p4-backus.pdf) gave the 701 instructions it lacked, at the cost of speed, though to save programmers' time rather than memory. The closest relative was built for the same squeeze: in 1977 Steve Wozniak wrote [SWEET16](https://archive.org/details/BYTE_Vol_02-11_1977-11_Sweet_16/page/n151), an imaginary machine that ran inside the Apple II and made his code smaller at the cost of speed.

Nowadays, memory isn't the bottleneck it used to be. We still use virtual machines, but to solve different problems. Java's virtual machine and Python's bytecode use the same mechanism today, for different reasons. Java compiles a program for an imaginary machine so that the same file runs unchanged on any hardware with a Java virtual machine, which can also check the code before it runs it. Modern ones translate the busiest parts into native code as they go, so the speed price mostly disappears. Python turns source code into bytecode so its interpreter does not have to re-parse the text each time a line runs, and saves that bytecode to skip the step next time. I think it's notable that over sixty years the use case switched, and it makes me wonder how often this happens with technology. Different problems, same solution.

<details>
<summary>Glossary</summary>

- **Native code:** instructions the computer's hardware runs directly.
- **Interpreter:** a program that reads instructions written for an imaginary machine and carries each one out using native code.
- **Interpretive code:** the instructions for that imaginary machine, written in the same source files; entered with `TC INTPRET` (or a call from interpretive code) and left with `EXIT`.
- **Operation code (opcode):** the number that says which operation to do. Interpretive codes are 7 bits, two to a word.
- **Operand:** the address of the value an operation works on; one word each in interpretive code.
- **Double precision, triple precision:** a number spread over two or three 15-bit words for more digits.
- **Push-down list:** the interpreter's stack.
- **DANZIG:** the interpreter's dispatcher.

</details>

---

**Next:** [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md)\
In June 1969 a NASA engineer found two parts of Apollo 11's lunar module program sharing the same words of memory, and the fix waited for the next version.

## Before publishing

- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): the cross-product and two-word-multiply timings merged into one sentence (the Math Against the Clock pointer cut), the repeated 1.4-words line cut (its 0.73 figure moved to "What it saved"), and the 99.6% shared-interpreter line cut (Two Spacecraft, One Program owns it); nothing folded.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post02-computer-inside-2026-12-04.md): 2 corrections; "Kepler loop" named where first used, one comma added to stop a misreading.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post02-computer-inside-2026-12-04.md): long sentences in the interpreter and cost sections split, superbank caveat moved to a footnote, 0.73-per-word line reframed, colon setups and the profiler "lesson" frame cut.
- [x] 2026-12-04 review fixes, checked in source and summary.json: "one 15-bit word at a time" corrected (DCA/DAS/DXCH); savings model no longer anchored on the add (1 word per op); cross product costed as a call, not 42 words; VXV "plus a shared tail"; sign rule for opcode vs store words (INTERPRETER.agc:98-101); +1 offset frees zero for EXIT (:110); superbank caveat; RTB named; "every word" claims dropped; table moved to METHODS with the 36,220-of-36,539 split; Kepler price quote replaced by a link (post 5 owns it); TRNSPSPD pair added with word counts; landing guidance and SERVICER shares qualify the math/control split; 99.6% shared line; JVM framing replaced by Speedcoding and SWEET16; third lesson cut; links by title.
- [x] 2026-12-05 owner review (print copy) applied: opening rewritten to lead with the memory limit (savings figure from the model, 9% to 31% LM); sections reordered to saved / cost / how it worked; TRNSPSPD both-ways section cut (the methods page and the METHODS comment above still describe it, and post 11 tells it); "predicts orbits" to "calculates orbits".
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): dek is now the post's question; opening moved from the rope recap (post 01 owns it; one clause and a link remain) to `DELTIME` switching language four times in 31 lines (checked, lines 876-906); owner's memory-first paragraph and survival image kept; thesis line added at the end of the opening; ending answers the question and echoes `DELTIME`; old hand-off replaced by the Next footer; glossary moved above "Then and now"; "Part 2 of 12" dropped; profiler and Java/Python glossed. The 36,864 and 2,048 figures now live in posts 01 and 03 (2,048 stays in the footer question).
- [x] 2026-12-05 three-track pass: opening (`DELTIME`) unchanged; closing no longer echoes `DELTIME` or ends on the "paid for the convenient language" lesson, and now ends on Speedcoding and SWEET16 (same facts, reordered); Next teaser now the touchdown time stored over the "ESSENTIALLY UNSHARABLE" W matrix (post 03, line 1348/1359).
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opening reordered to the owner's memory-first paragraph and survival image, then the second computer, then `DELTIME` (no longer opens on a code block); the recap of posts 03 and 04, the rope link, "woven into wire" and "sounds like a joke" cut; "EXIT is not... It belongs" rewritten; POLY pointer now says 04 shows a polynomial like it (04 shows POLLEY and the unnamed Hastings POLY); Kepler gloss matched to 04/05; MCT expanded; dispatcher and VLOAD sentences restructured; repeated 1.4-words explanation and "Navigation is mostly vectors" cut; Java/Python now "same mechanism, for different reasons"; ending now the profiler line (timings written into comments, slow language where the clock could spare it) after Speedcoding/SWEET16; glossary moved below the ending; Next teaser no longer previews 03's opening (now LNY-81, from 03's middle). Rejected: none. Not done: the 63545 word figure and phone still (figure work).
- [x] 2026-12-05 owner review notes: folds thinned to one line each.
- [x] 2026-12-05 technical folds: ".573 MS" fold shows DMPSUB (914-939) with the four partial products, the 48-cycle count (49 with the call) and VXV's formula comment, 6 x 49 = 294 MCT = 3.44 ms of Muntz's 4.90; word-63545 fold shows DANZIG/NEWOPS (85-112), the 15-bit binary, CCS's diminished magnitude 14231, EDOP's 7-place shift (self-check line 342) and MASK LOW7; saving fold relabelled "How we counted" with exact sums (3,175 / 11,438; CM 4,030 / 13,893; the reviewer's 3,126 used the rounded 13,400); split fold relabelled; BURN,_BABY,_BURN link text in backticks.
- [x] 2026-12-05 text-dump pass: opening saving said in words; "What it saved" now range, question, answer, with a five-step estimate fold; cost section split into the add and the cross product with the MCT chain folded; imaginary-machine details, per-file shares and the 1963 memo/Laning detail moved to folds and a footnote.
- [x] 2026-12-18 Laning confirmed (prototype 1952, usable on Whirlwind by May 1953; Knuth & Trabb Pardo, STAN-CS-76-562, 1976; Backus called it the first operating algebraic compiler, Knuth credits Glennie's AUTOCODE first, so "one of the first"). Zierler named; source linked (DTIC page blocks scripts, link not machine-tested; backup en.wikipedia.org/wiki/Laning_and_Zierler_system).
- [x] 2026-12-18 Speedcoding (Backus, J. ACM 1(1) 1954, presented Sept 1953) and SWEET16 (Byte, Nov 1977) sourced and linked. CORRECTED: Speedcoding's motive was programmer time, not memory; SWEET16 is now the same-squeeze relative.
- [x] 2026-12-18 closed by the owner's own text ("different problems, same solution"); motives checked: JVM portability, bytecode verifier, JIT; Python bytecode = no re-parsing (the portability clause was wrong, .pyc is version-bound, and is cut).
- [ ] Owner call: dek. Checked 2026-12-18: "How do you navigate by vectors on a computer that cannot multiply them?" reads true (MP multiplies single words only); "it was there to save memory" now lives in the opening, not the dek.
- [x] 2026-12-18 tools/interpreter_census.py (on origin/main, da710fb) linked from the saving fold; a rerun on fresh yaYUL listings reproduces every number in the post (data-word counts differ slightly: LM 4,081 vs 4,066, not used in the text).
- [x] 2026-12-05 figure added: img/09-viewer-still.png (the interpreter viewer open on word 63545, DLOAD/DSQ; shown on phones and in print in place of the iframe).
- [x] 2026-12-05 figure added: img/09-word-63545.svg (the word 63545 as 15 bits, flipped to 14232, split into sign + two 7-bit fields 061/032, minus one: 060 DSQ, 031 DLOAD).

- [x] Designers: Muntz from primary sources (AGC Memo 2, 1963, cited in Lawton & Muntz E-1758; R-489, 1965); Laning from MIT secondary sources, worded as "the idea came from". Tomayko names no author.
- [x] "About 5 ms" traced to R-489's timing table (VXV 4.90 ms, 1965); added with R-700's 35 µs vs 660 µs add. Tomayko has no such figure (and his "24 milliseconds" per instruction is a typo for microseconds).
- [x] 2026-12-18 calibrated: three hand-assembled native versions (DLOAD/DSQ at CONIC_SUBROUTINES:711, VLOAD/VAD/STORE at P51-P53:1764, VXV/VAD/VSR2/STORE at LUNAR_LANDING_GUIDANCE_EQUATIONS:453) cost 3.0-5.6 native words per op vs 1.0-1.33 interpretive; control ops (STORE, CALL, EXIT, GOTO) cost 0-2, so 2-3 kept as a low estimate and the fold says so (source: blog/reviews/fact-check-2026-12-18/post09/native.agc). Over-budget range from the model: LM 7.7-30.1%, now "roughly 8% to 30%".
- [x] Fixed memory cited: R-700 Vol. III, Table 2-I (36,864 fixed, 2,048 erasable words).
- [x] Interpreter data split per program and loaded on demand (about 0.57 MB compressed for the first view, was 1.1 MB).
- [ ] Reader test (cold machine read 2026-12-18, a person's read still owed): "word" never explained; "lunar module" used before the body says each spacecraft had its own computer; "about a third of the instructions" beside 35%/43% of code (the CM's 43% is not a third); opening says "about twenty times slower", body "nineteen" (both 660/35 = 18.9). Program vs working memory now stated at the end of the opening.

## Sources

- How we measured: [methods for this post](methods/02-computer-inside.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Charles A. Muntz, [*Users Guide to the Block II AGC/LGC Interpreter*](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf), MIT Instrumentation Laboratory R-489, April 1965 (purpose, p. 1; timing table §X, pp. 54-55, VXV on p. 55).
- MIT Draper Laboratory, [R-700, *MIT's Role in Project Apollo*, Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf) (1972): Table 2-I; interpretive vs basic add times, p. 157.

- Luminary 099 and Comanche 055 source, Virtual AGC transcriptions (commit b2608ca), and Virtual AGC's assembled listings, e.g. [Luminary 099 INTERPRETER.agc](https://www.ibiblio.org/apollo/listings/Luminary099/INTERPRETER.agc.html) and [CONIC_SUBROUTINES.agc](https://www.ibiblio.org/apollo/listings/Luminary099/CONIC_SUBROUTINES.agc.html).
- [Virtual AGC Assembly-Language Manual](https://www.ibiblio.org/apollo/assembly_language_manual.html): the interpreter's purpose, word format, push-down list, `TC INTPRET` and `EXIT`.
- [Virtual AGC project](https://www.ibiblio.org/apollo/); the yaYUL assembler's Block II opcode table (opcode numbers only).
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm) (2004), for background on the landing software. <!-- OWNER (fact-check 2026-12-03): posts 03-05 cite the doneyles.com version (the 2004 text with later corrections); use https://www.doneyles.com/LM/Tales.html here too for consistency? -->
- This repo: `tools/interpreter_census.py`, `interpreter/summary.json`, `tools/interpreter_chart.py`.
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md), [Every Bit Had a Price](15-every-bit-had-a-price.md), [Math Against the Clock](16-math-against-the-clock.md), [Two Spacecraft, One Program](11-two-spacecraft-one-program.md).
