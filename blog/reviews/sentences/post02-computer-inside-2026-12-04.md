# A Computer Inside the Computer: sentence review (2026-12-04)

Source: `blog/09-computer-inside.md`. Brief: `blog/reviews/sentence-reviewer.md`. Line numbers are .md lines. Code blocks, comments, the iframe and the tail are not reviewed; the glossary is.

## Measurements

| sent | mean | med | >30 | >40 | max | ease | grade | pass | nom% | hedg | th/it | par/s | tell |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 108 | 18.1 | 16 | 16% | 7% | 50 | 53 | 10.3 | 12 | 3.6 | 19 | 0 | 0.27 | 0 |

What stands out: this is the hardest post of the three. Grade 10.3 is above the series range (8 to 10), 16% of sentences run over 30 words against a 10% target, and 7% over 40, two of them at 50. Abstract nouns (3.6 per 100 words) are double post 1's. The long sentences cluster in two paragraphs, L71 (three of the ten flagged) and L77 (two). Fixing those two paragraphs alone would bring the post near the benchmark.

## Pass 1: vivid or murky

### Best five

1. L40 "They designed a better computer, one that thought in vectors and matrices, and ran it as a program inside the real one." The whole post in one picture.
2. L59 "The routine changes language four times in 31 lines." A short count that lands after the code.
3. L71 "Its accumulator even knows what kind of number it holds." A machine part with a surprising habit, in nine words.
4. L96 "Just after touchdown, the landing program switches into interpretive code with the comment "TO INTERPRETIVE AS TIME IS NOT CRITICAL"" A moment on the clock and the programmers' own words.
5. L110 "The listing does not say why." Honest, short, and it follows a long sentence.

### Murkiest ten

1. **L63** "Most of its instructions work on one 15-bit word; a few can move or add a two-word number, but none multiplies two of them, and nothing in the hardware knows what a vector is."
   Rewrite: "Most of its instructions work on one 15-bit word. A few can move or add a two-word number, but none multiplies two of them. Nothing in the hardware knows what a vector is."
   Reason: four ideas on one semicolon; the last clause is the point and deserves its own sentence.
2. **L65** "Navigation needs little else."
   Rewrite: "Navigation is almost all vectors."
   Reason: "little else" than what? The previous sentence ends on what the hardware lacks, so the reader can read it backwards.
3. **L71** "The interpreter also chooses the right bank of working memory for each variable it touches (INTERPRETER.agc, lines 46-49), a chore native code did by hand (Two Thousand Words, Many Tenants explains banks), though the same comment block warns that it "DOES NOT SWITCH SUPERBANKS", a second level of program-memory banking."
   Rewrite: "The interpreter also chooses the right bank of working memory for each variable it touches (INTERPRETER.agc, lines 46-49), a chore native code did by hand." Move the superbank caveat and the cross-link to a footnote.
   Reason: 50 words, two jargon terms the reader has not met, and a "though" that turns away from the point.
4. **L71** "A memory word called `MODE` records whether the result in progress is "+1 FOR TP, +0 FOR DP, OR -1 FOR VECTOR" (triple precision, double precision or vector; ERASABLE_ASSIGNMENTS.agc, line 389), so one instruction, `VXSC`, can scale a vector by a number without being told which operand is which."
   Rewrite: "A memory word called `MODE` records whether the result in progress is "+1 FOR TP, +0 FOR DP, OR -1 FOR VECTOR" (triple precision, double precision or vector; ERASABLE_ASSIGNMENTS.agc, line 389). So one instruction, `VXSC`, can scale a vector by a number without being told which operand is which."
   Reason: the quote and its gloss hold the subject and the payoff 40 words apart.
5. **L77** "Each operand, the address of the number to work on, takes a word of its own; operations on the accumulator alone, such as squaring it, take none, and an operation that finds no address word after it takes its number off the stack."
   Rewrite: "Each operand, the address of the number to work on, takes a word of its own. Operations on the accumulator alone, such as squaring it, take none. An operation that finds no address word after it takes its number off the stack."
   Reason: three rules on one line; "it" and "its" each point at different things.
6. **L77** "The interpreter tells the two kinds of word apart by their sign: a word holding two operations is stored inverted (every bit flipped), which makes it negative, while a store word is positive (INTERPRETER.agc, lines 98-101)."
   Rewrite: "The interpreter tells the two kinds of word apart by their sign. A word holding two operations is stored inverted, every bit flipped, which makes it negative; a store word is positive (INTERPRETER.agc, lines 98-101)."
   Reason: colon plus parenthesis plus "which" plus "while" in one breath.
7. **L90** "Over the whole lunar module program, interpretive code averages 0.73 operations per word, about 1.4 words per operation counting operands."
   Rewrite: "Operands take words too, so across the whole lunar module program interpretive code averages about 1.4 words per operation (0.73 operations per word)."
   Reason: right after "two fit in one 15-bit word", 0.73 per word reads as a contradiction until the reader reaches "counting operands".
8. **L94** "Muntz's guide lists the cross product at 4.90 milliseconds (R-489, p. 55), in line with the code's own note that the multiply it calls six times takes "49 MCT = .573 MS." (INTERPRETER.agc, line 939), a memory cycle being 11.7 microseconds."
   Rewrite: "Muntz's guide lists the cross product at 4.90 milliseconds (R-489, p. 55). The code agrees: the multiply it calls six times takes "49 MCT = .573 MS." (INTERPRETER.agc, line 939), at 11.7 microseconds a memory cycle."
   Reason: "in line with" is abstract and "a memory cycle being" is a trailing absolute; the reader loses which "it" calls what.
9. **L114** "Nobody wrote an all-native Apollo program, so the saving can only be estimated, and the cost of the native version depends on the operation."
   Rewrite: "Nobody wrote an all-native Apollo program, so the saving can only be estimated. And the native cost depends on the operation."
   Reason: two ideas, the second of which sets up the examples that follow.
10. **L124** "The interpreter itself was shared infrastructure: 99.6% of its code lines are the same in both spacecraft, as Two Spacecraft, One Program shows."
    Rewrite: "The two spacecraft carried nearly the same interpreter; 99.6% of its code lines match, as Two Spacecraft, One Program shows."
    Reason: "shared infrastructure" is an abstract label for a concrete fact.

### Missed awe

- **L116, last sentence.** "With 99% of both memories already used, even the low end is more room than either program had to spare." This is the strongest line in the model section and it comes after three sentences of percentages and a hedge. Put it first in the paragraph's second half, right after the 9% figure.
- **L88.** "it calls the two-word multiply routine six times": one cross product means six multiplies, plus the dispatcher. It sits at the end of a 30-word sentence. Give it a sentence: "Each cross product calls the two-word multiply routine six times."
- **L94.** 4.90 milliseconds for one cross product has no scale. The post already gives 35 microseconds for a native double add; set them side by side ("a native double-precision add took about 35 microseconds; one interpretive cross product took 4.90 milliseconds"). Do not add a derived ratio without the fact check signing it off.

### Score

**4 / 5.** The opening, `DELTIME` changing language, and the one routine written both ways make the idea visible; the middle sections (L71, L77) turn into specification.

## Pass 2: clarity and sentence quality

### Long sentences (over 35 words)

- **L71** (43, the opcode list). Split before the last item: "...and `UNIT` scales a vector to length one. It also has `SQRT`, `SIN` and `COS`." Otherwise the list switches from "X does Y" to "there are" in its last item.
- **L71** (50, `MODE`). Split; see Murkiest 4.
- **L71** (50, banks). Split and move the superbank caveat; see Murkiest 3.
- **L73** (43, Muntz). "Charles Muntz designed and documented the interpreter. He opened his 1965 *Users Guide to the Block II AGC/LGC Interpreter* with the bargain: "The limitations ..." Keep the quotation whole.
- **L77** (43). Split; see Murkiest 5.
- **L77** (36). Split; see Murkiest 6.
- **L94** (42, the R-700 quote). Keep; the quotation is the sentence, and "MIT's own figures put a number on it" sets it up. Consider cutting that setup (see Tells).
- **L114** (41). "Vector work goes the other way. Loading one vector natively takes about nine words, and each cross product would need a call to a shared routine with its setup: ten words or more, where the interpretive version takes one or two."
- **L116** (45). "If the lunar module's 8,263 interpretive operations had each cost 2 native words, the same work would need about 16,500 words. The interpretive code plus the interpreter take about 13,400. The saving is about 3,200 words, 9% of program memory."
- **L122** (36). "Code that talks to hardware or must react quickly is entirely native. That includes the display and keyboard program (about 2,100 words), the autopilots, the timed interrupt that services the platform and displays, and the interpreter itself."

### Stumbles

- **L71** "push-down list" and "index registers" arrive in one sentence; the second is never explained in the body or the glossary. Cut "and index registers for stepping through tables" or add it to the glossary.
- **L88** "The one for `VXV`": "the one" means "the piece of real machine code" from the sentence before, which ended on "each operation". "The native code for `VXV`" is clearer.
- **L96** "`DELTIME` leaves the interpreter for its two polynomials, its busiest arithmetic." Two "its" with different owners. "...for its two polynomials, the busiest arithmetic in the loop."
- **L110 into L112**: "For moving numbers around, the interpreter saved almost nothing" comes before the section that says the saving is a model. A reader may wonder how "almost nothing" was measured. The TRNSPSPD word counts (19 vs 21) answer it; say "19 words against 21" again here.
- **L122** "188 of the lunar module's routines and 217 of the command module's mix the two languages, like `DELTIME`." A sentence opening on a numeral. "In the lunar module, 188 routines mix the two languages, like `DELTIME`; in the command module, 217."
- **L136** "Java's virtual machine and Python's bytecode use the same mechanism, though mostly so that programs can move between computers." "the same mechanism" is vague after two named interpreters; "work the same way" is plainer.

### Rhythm

- L71 is a single paragraph of six sentences, three of them over 40 words. Break it after "...`SIN` and `COS`." and again after the `MODE` sentence.
- L94: three sentences in a row each built around a citation in brackets. The reader hits a link, a page number and a line number in every one.
- L122: five sentences, four of which open on a subject noun phrase followed by numbers ("The orbit maths...", "Code that talks...", "Its guidance equations...", "The split follows..."). One reordered opening would help.

### Tells

- **L136** "The Apollo version's lesson is the one modern programmers learn with a profiler: pay for the convenient language where time is cheap, and drop to the machine where it is not." TED-talk lesson plus colon setup at a section end. The facts in L96 to L110 already make this point. Cut, or keep only "Pay for the convenient language where time is cheap, and drop to the machine where it is not" as the paragraph's last plain statement without the "lesson" frame.
- **L94** "MIT's own figures put a number on it:" colon setup. Cut the setup and start "According to MIT, "A double-precision add order ..."" (keep "has been estimated"; MIT did not claim a measurement).
- **L122** "The split follows time pressure more than subject: maths went into the interpreter where it could afford to run slowly." Colon used as a reveal. "The split follows time pressure more than subject. Maths went into the interpreter where it could afford to run slowly."
- **L40** "did something that sounds like a joke." Mildly tells the reader how to react, but the next sentence earns it. Keep.
- **L98** "The clearest evidence is one routine written both ways." A setup line, but short and followed by facts. Keep.

### Score

**3 / 5.** The ideas are laid out in a sensible order and the glossary helps, but grade 10.3, two 50-word sentences and unexplained terms (superbanks, index registers) make L71 to L94 a slog for a reader new to computers.

## Top five changes, in order

1. Break up L71: split the `MODE` and banks sentences, end the opcode list cleanly, move the superbank caveat to a note.
2. Split L77's two rule sentences into one rule per sentence.
3. Reframe L90 so 0.73 operations per word does not seem to contradict "two in every word".
4. Cut the profiler lesson at L136 and the colon setups at L94 and L122.
5. Bring L116's last sentence ("even the low end is more room than either program had to spare") forward, and split L116's 45-word model sentence.
