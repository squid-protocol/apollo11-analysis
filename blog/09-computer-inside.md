---
title: "A Computer Inside the Computer"
subtitle: "A third of Apollo 11's flight software isn't written for the Apollo Guidance Computer at all. It is written for an imaginary machine that is better at vectors, run by a program inside the real one. Why they built it, what it did, and what it cost"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 09). Planning copy, kept in the repo.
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
-->

> **Draft.** The counts come from Virtual AGC's assembled listings of both Apollo 11 programs: every word of program memory, sorted by the kind of code it holds. Our decoding of the interpreter's word format was checked against every interpretive word in both programs (9,171 of 9,171 match). The memory saving in section 5 is a rough sum, not a measurement, and is labelled as one.

## Two languages in one routine

`DELTIME` is a short routine in the lunar module's orbit maths. It works out how long a spacecraft takes to travel a given way around its orbit, and it is called on every pass of the Kepler loop. Here is how it starts (Luminary 099, `CONIC_SUBROUTINES.agc`, line 876):

```
DELTIME		EXIT
		TC	POLY
		DEC	8
		2DEC	.083333334
		...
		TC	INTPRET
		STODL	S(XI)
			XI
		EXIT
		TC	POLY
```

The first word, `EXIT`, isn't an instruction of the Apollo Guidance Computer. It is an instruction of a different, imaginary computer, the *interpreter*, and it means "stop interpreting, the next lines are real machine code". `TC POLY` is real machine code: it evaluates a polynomial quickly. Then `TC INTPRET` hands control back to the imaginary computer, which stores the result (`STODL`) and leaves again for the second polynomial.

So one routine switches between two languages four times in about thirty lines. That is the Apollo 11 software in miniature. About a third of its code is written for a machine that did not physically exist, and the programmers moved in and out of it according to which one suited the job.

### At a glance

| | Lunar module (Luminary 099) | Command module (Comanche 055) |
|---|---|---|
| Words of program memory used | 36,539 of 36,864 (99.1%) | 36,504 of 36,864 (99.0%) |
| Native instructions | 20,732 words | 18,027 words |
| Interpretive code | **11,275 words** | **13,622 words** |
| Data and constants | 4,066 words | 4,307 words |
| Interpretive share of the code (native + interpretive) | **35%** | **43%** |
| Interpretive operations written | 8,263 | 9,863 |
| Size of the interpreter itself | 2,076 words (5.6% of memory) | 2,074 words |
| Interpretive words decoded and checked | 4,167 of 4,167 match | 5,004 of 5,004 match |

About 140 words in each program (0.4%) fit none of the three kinds in our classifier and are left out of the shares.

![What fills Apollo 11's program memory](img/09-languages.svg)

## 1. The problem: a small computer and a lot of vector maths

The Apollo Guidance Computer was built for control: reading sensors, firing jets, counting time. Its instructions work on one 15-bit word at a time, and it had no instruction to multiply two double-length numbers, let alone two vectors.

Navigation is nothing but vectors. Where is the spacecraft (three numbers)? How fast is it going (three more)? Which way is the platform pointing (a 3×3 matrix)? Every answer had to be precise to many more digits than one 15-bit word holds, so a single coordinate took two words ("double precision"), sometimes three. A routine like "take the cross product of position and velocity, then make it a unit vector" is two lines on paper and dozens of machine instructions.

And all of it had to fit. The fixed memory that held the programs was 36,864 words of woven core rope, and Apollo 11's programs fill 99% of it.

## 2. The answer: invent a better computer, and simulate it

The interpreter is a program, about 2,000 words long, that pretends to be a different computer. That imaginary computer has what navigation needs:

- **Vectors, matrices and long numbers as basic types.** `VLOAD` loads a whole vector, `VXV` takes a cross product, `MXV` multiplies a matrix by a vector, `UNIT` normalises, `DMP` multiplies two double-length numbers, plus `SQRT`, `SIN`, `COS` and their relatives.
- **An accumulator that knows what it holds.** A memory word called `MODE` records whether the result in progress is a "+1 FOR TP, +0 FOR DP, OR -1 FOR VECTOR" (Luminary 099, `ERASABLE_ASSIGNMENTS.agc`, line 389). The instruction set adapts, so `VXSC` can scale a vector by a number without the programmer saying which is which.
- **A stack** (the "push-down list") for intermediate results, so formulas can be written in order without naming every temporary.
- **Index registers** for loops over tables, and branch instructions that test signs, zero and overflow.
- **Memory banking handled for you.** "E-BANK SWITCHING OCCURS WHENEVER GENERAL ERASABLE (100-3777) IS ADDRESSED" (`INTERPRETER.agc`, line 49): interpretive code just names a variable, and the interpreter selects the right bank. In native code that was the programmer's job (see post 08).

The point of all this was compactness. Virtual AGC's manual puts it plainly: "more memory would have been needed for program storage than was actually physically provided within the AGC", and with the interpreter "a larger amount of functionality could be fitted into the same amount of core memory", "because each of the interpreter's instructions represented many AGC assembly-language instructions".

The idea came from Hal Laning, who had written an executive and an interpreter for MIT's earlier Mars-probe computer design (MIT recollections). <!-- UNVERIFIED (fact-check 2026-12-03): MIT News 2019 credits Laning with the executive and with the AGC's programming language, with no mention of Mars or an interpreter; Eyles credits him with the Executive and Waitlist only. Drop the Mars-probe clause or cite a specific transcript. --> The Apollo interpreter itself was written and documented by Charles Muntz: "A List Processing Interpreter for AGC4" (AGC Memo 2, January 1963) and the [*Users Guide to the Block II AGC/LGC Interpreter*](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf) (MIT report R-489, April 1965), whose introduction states the bargain in one sentence: "The limitations of a space-borne guidance computer indicate the desirability of storage savings at the expense of some execution time ... Such a trade-off may be achieved with an interpreter." (p. 1) <!-- EDITOR: Laning's role rests on MIT secondary sources (an MIT conference transcript; MIT News 2019); keep the wording as "the idea came from". -->

## 3. How it worked: two instructions in every word

The trick that makes interpretive code small is its word format. An interpretive opcode is 7 bits, so **two fit in one 15-bit word**. Each operand (the address of the number to work on) takes a word of its own after it, and instructions whose operand is "the top of the stack" need none. Stores are special: one word holds both the store code and the address.

Take the first word of the Kepler loop, `KEPLOOP  DLOAD  DSQ` ("load X, square it"). The assembler turned it into the octal word **63545**. Complement it and you get 14232; split that into two 7-bit fields and subtract one from each (the codes are stored plus one, so that zero can mean "nothing here"): 031 is `DLOAD` and 060 is `DSQ`. We decoded every interpretive opcode word in both programs this way and compared the result with the names written in the source: all 9,171 match.

When the program reaches `TC INTPRET`, the interpreter takes over. Its dispatcher, named `DANZIG` (line 85), fetches the next word, unpacks the opcodes, fetches any operands, switches memory banks if needed, and jumps to a native routine for each opcode. That routine is ordinary machine code. The one for `VXV`, the cross product, is 42 words long (line 1269) and calls the double-precision multiply routine `DMPSUB` six times. Then control returns to `DANZIG` for the next opcode, until `EXIT` drops back into native code.

Measured over the whole program, interpretive code holds **0.73 operations per word**: about 1.4 words per operation, operands included.

## 4. What it cost: time

Every interpretive operation pays for the dispatcher's work before any maths happens, and the maths itself runs as a chain of native subroutine calls. Virtual AGC's manual says interpretive code "required far more execution time than implementing the same functionality directly in AGC assembly language."

The programmers knew it and wrote it into their comments. The Kepler routine, which is almost entirely interpretive, states its own price: "THE AGC COMPUTATION TIME IS APPROXIMATELY .061 SECONDS FOR INITIALIZATION, .065 SECONDS FOR THE FINAL COMPUTATIONS, PLUS .083 SECONDS FOR EACH ITERATION" (`CONIC_SUBROUTINES.agc`, lines 95-96). A fraction of a second sounds small, but post 03 showed how tightly the computer's two-second cycle was packed during the landing.

So they chose per job. Just after the landing, the lunar module program switches into interpretive code with the comment "TO INTERPRETIVE AS TIME IS NOT CRITICAL" (`THE_LUNAR_LANDING.agc`, line 302). And inside the Kepler loop, `DELTIME` steps out of the interpreter for the two polynomials, its hottest arithmetic.

MIT's own figures put a number on it. "A double-precision add order in basic machine language takes about 35 microseconds to be executed, while the analogous interpretive language order has been estimated to take about 660 microseconds" ([R-700, Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), p. 157): nearly twenty times slower. Muntz's 1965 guide lists a cross product (`VXV`) at 4.90 milliseconds ([R-489](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf), p. 55; its opcode list on p. 42 gives 4.98 ms), about what our count of the native code behind it suggests. <!-- EDITOR: R-489's timings are April 1965 design figures; the flown interpreter may differ. -->

## 5. What it saved: memory (a rough sum)

How much memory did the interpreter save? We can't know exactly, because nobody wrote the native version. But we can bracket it.

Native code isn't always bigger. Adding 29.9 seconds to the ignition time is three native words (`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 227-229):

```
		EXTEND
		DCA	D29.9SEC
		DAS	TIG
```

The interpretive version (load, add, store) would take about four. For simple sums native code wins, and that is where the programmers used it. For a cross product it is the other way round: about a word and a half in interpretive code against a 42-word routine plus the work of setting it up and calling it from native code.

If each of the lunar module's 8,263 interpretive operations had instead cost **2** native words, the same work would need about 16,500 words. Interpretive code plus the interpreter itself comes to about 13,400, a saving of about 3,200 words (9% of program memory). At **3** native words per operation, roughly the cost of the add above, the saving is about 11,400 words, 31% of program memory. The command module comes out at 4,000 to 13,900 words (11% to 38%).

Either way the answer matters, because there was no room to spare: both programs fill 99% of their rope. Without the interpreter, the same software would not have fitted.

<!-- EDITOR: the 2-3 words per operation range is a model. Tighten it by hand-writing native versions of a few real interpretive sequences (one scalar formula, one vector formula, one matrix formula) and counting words. -->

## 6. Where each language lives

The split isn't random. It follows what each part of the program does:

- **Almost all interpretive:** the orbit maths. `ORBITAL_INTEGRATION` is 99% interpretive, `CONIC_SUBROUTINES` 99%, and the rendezvous programs (P32-P35) about 90%. In the command module, re-entry control is 90% and the return-to-Earth programs (P37) 93%.
- **Entirely native:** anything that must be fast or talks to hardware. The display and keyboard code (`PINBALL_GAME__BUTTONS_AND_LIGHTS`, about 2,100 words), the autopilots, the 120-millisecond interrupt `T4RUPT_PROGRAM`, the platform mode switching, and of course the interpreter itself.
- **Both:** 188 of the lunar module's routines and 217 of the command module's mix the two, like `DELTIME`.

That is the design in one line: write the maths in the language of maths, and the control in the language of the machine.

## 7. Try it

Pick any orange line to take its word apart: the octal word, the two 7-bit opcodes inside it, and a link to the native routine in the interpreter that carries each one out. The presets start at `DELTIME`, the Kepler loop, the cross product and the dispatcher.

<iframe src="../interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711" title="Apollo 11 interpreter viewer" width="100%" height="1250" style="border:0"></iframe>

<!-- EDITOR: data is split per program (interpreter/data-<prog>.js, about 0.57 MB compressed each, loaded on demand). Hash links: #Program/FILE/line. -->

## 8. Can we trust the numbers?

- **Words per line** come from Virtual AGC's assembled listings, not our own assembly. The listings were made from a slightly different transcription than ours in places, so we matched them to our source by text. That recovers 99.1% of all assembled words. The 0.9% we could not place is spread a few words per file.
- **The word format** is confirmed by decoding: 9,171 of 9,171 interpretive opcode words give back exactly the opcode names in the source.
- **The classifier** sorts lines by their operator, and treats the operand words an interpretive opcode expects as interpretive, whatever they are named. That matters: the Kepler loop has a variable called `TC`, which is also the name of a machine instruction. About 140 words per program fit no category and are left out.
- **The memory saving** in section 5 is a model with a stated assumption, not a measurement.

## 9. What it teaches

**When the hardware is wrong for the problem, change the machine you program.** The Apollo engineers couldn't change the computer, but they could write a better one on top of it. Java's virtual machine, Python's bytecode and WebAssembly are the same idea: a made-up instruction set that suits the programs, run by an interpreter that suits the hardware.

**Pay for abstraction where it is cheap, and don't where it isn't.** The interpreter cost speed. The programmers spent that speed in the orbit maths, which ran in the background, and refused to spend it in the autopilots and the display code. `DELTIME` steps out of the interpreter for its hottest loop, and the landing program steps in "AS TIME IS NOT CRITICAL". Today's version is profiling and dropping into C or assembly for the hot path.

**Compact code was a feature, not an accident.** Two opcodes per word, operands only when needed, banking handled for you: every design choice traded time for space, because space was the resource that ran out first. The programs fill 99% of their memory, so the interpreter wasn't an elegance. It was how the software fitted at all.

## Glossary

- **Native code / machine code:** instructions the Apollo Guidance Computer's hardware runs directly.
- **Interpreter:** a program that reads instructions written for an imaginary machine and carries each one out using native code.
- **Interpretive code:** the instructions for that imaginary machine; written in the same source files, marked off by `TC INTPRET` and `EXIT`.
- **Opcode:** the number that says which operation to do. Interpretive opcodes are 7 bits, two to a word.
- **Operand:** the address of the value an operation works on; one word each in interpretive code.
- **Double precision (DP), triple precision (TP):** a number spread over two or three 15-bit words for more digits.
- **Push-down list:** the interpreter's stack for intermediate results.
- **DANZIG:** the interpreter's dispatcher, which fetches and decodes the next interpretive word.
- **Fixed memory / core rope:** the AGC's program memory, 36,864 words, woven before flight.

## Before publishing

- [x] Designers: Muntz from primary sources (AGC Memo 2, 1963, cited in Lawton & Muntz E-1758; R-489, 1965); Laning from MIT secondary sources, worded as "the idea came from". Tomayko names no author.
- [x] "About 5 ms" traced to R-489's timing table (VXV 4.90 ms, 1965); added with R-700's 35 µs vs 660 µs add. Tomayko has no such figure (and his "24 milliseconds" per instruction is a typo for microseconds).
- [ ] Calibrate the native-cost range in section 5 with three hand-written native versions.
- [x] Fixed memory cited: R-700 Vol. III, Table 2-I (36,864 fixed, 2,048 erasable words).
- [x] Interpreter data split per program and loaded on demand (about 0.57 MB compressed for the first view, was 1.1 MB).
- [ ] Reader test: can someone who has not read posts 01-08 follow sections 1-3?

## Sources

- Charles A. Muntz, [*Users Guide to the Block II AGC/LGC Interpreter*](https://www.ibiblio.org/apollo/hrst/archive/1687.pdf), MIT Instrumentation Laboratory R-489, April 1965 (purpose, p. 1; timing table §X, pp. 54-55, VXV on p. 55).
- MIT Draper Laboratory, [R-700, *MIT's Role in Project Apollo*, Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf) (1972): Table 2-I; interpretive vs basic add times, p. 157.

- Luminary 099 and Comanche 055 source, Virtual AGC transcriptions (commit b2608ca), and Virtual AGC's assembled listings, e.g. [Luminary 099 INTERPRETER.agc](https://www.ibiblio.org/apollo/listings/Luminary099/INTERPRETER.agc.html) and [CONIC_SUBROUTINES.agc](https://www.ibiblio.org/apollo/listings/Luminary099/CONIC_SUBROUTINES.agc.html).
- [Virtual AGC Assembly-Language Manual](https://www.ibiblio.org/apollo/assembly_language_manual.html): the interpreter's purpose, word format, push-down list, `TC INTPRET` and `EXIT`.
- [Virtual AGC project](https://www.ibiblio.org/apollo/); the yaYUL assembler's Block II opcode table (opcode numbers only).
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://klabs.org/history/apollo_11_alarms/eyles_2004/eyles_2004.htm) (2004), for background on the landing software. <!-- OWNER (fact-check 2026-12-03): posts 03-05 cite the doneyles.com version (the 2004 text with later corrections); use https://www.doneyles.com/LM/Tales.html here too for consistency? -->
- This repo: `tools/interpreter_census.py`, `interpreter/summary.json`, `tools/interpreter_chart.py`.
- Earlier posts: [03 Math in Slices](03-math-in-slices.md) (the two-second cycle and the Kepler solve), [08 Two Thousand Words, Many Tenants](08-many-tenants.md) (erasable memory and banking).
