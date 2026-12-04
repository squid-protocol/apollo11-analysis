# A Computer Inside the Computer: proofread (2026-12-04)

File: `blog/09-computer-inside.md`. One pass, fresh reader. 2 corrections. The post is already tight; I left it nearly alone on purpose.

Checks after editing: `check_quotes.py` 7 verified, 0 failed (the "TC INTPRET" note at L94 is unchanged and is an example, not a quote). `sentence_stats.py` before 124 sentences, mean 15.7, ease 55, grade 9.4, nom% 3.6; after 124, 15.7, ease 56, grade 9.4, nom% 3.5 (no worse). No number or link lost.

## Corrections made

### Typos
None found.

### Grammar
None needed.

### Punctuation
- L96: "so across the whole lunar module program interpretive code averages" -> "so across the whole lunar module program, interpretive code averages". Without the comma, "program interpretive code" reads as one noun phrase.

### Consistency
None needed.

### Clarity (term used before it is defined)
- L42: "and the orbit-prediction loop calls it on every pass" -> "and the Kepler loop, which predicts orbits, calls it on every pass". The post then says "the Kepler loop" three times (L88, L102, L138) without ever saying what it is; this ties the name to the plain description at first use.

### Slop clusters
None found.

## Left alone, for the owner

- L38: "**Draft.** Part 2 of 12." The header comment calls this "post 2 of 12 (Part 1 …)", and the series has 12 posts in 4 parts, so "Part 2 of 12" reads as the wrong word ("Post 2 of 12"). Every other numbered draft box in the series uses the same "Part N of 12" form (posts 3 to 9), so this is a series-wide choice; change all or none.
- L59: "It belongs to the imaginary machine, and means …": the comma before the second verb is optional; kept.
- L94 and L128: serial commas here, while other lists in the series often omit them. Both are clear; not changed.
- L128: "re-entry control" while post 1 says "entry guidance". It names the Comanche file REENTRY_CONTROL, so kept.

## Reader test

1. Why would a computer need a second, imaginary computer inside it? Yes: opening and "A control computer asked to do vector math".
2. What did that imaginary machine do that the real one couldn't? Yes: "An imaginary machine" (vectors, matrices, MODE).
3. How did it save space? Yes: "Two instructions in every word" and the fold-out word.
4. What did it cost? Yes: "What it cost: time" (35 µs vs 660 µs; 4.90 ms per cross product).
5. Did it actually make the software fit? Partly, by design: "What it saved: memory (a model)" gives a 9% to 31% bracket and says plainly that it is a model. The checklist's open reader test (can someone who skipped post 1 follow the first three sections?) holds up: "word", "rope" and "banks" are either explained here or linked.

## Content notes

- L100: "The code's own note agrees: the multiply it calls six times takes '49 MCT = .573 MS.'" Six multiplies at 0.573 ms is about 3.4 ms against Muntz's 4.90 ms for the whole cross product. That is consistent (the rest is dispatch and setup), but "agrees" asks the reader to do that sum. Flagged, not changed.
- L88: I checked the decoding by hand: 14232 octal splits into 0110001 (061) and 0011010 (032); minus one each gives 060 (DSQ) and 031 (DLOAD). The text lists DLOAD first, which matches the order in the source line, not the bit order; fine as written.
- L122: arithmetic checks (8,263 × 2 − 13,351 ≈ 3,200, 9%; × 3 ≈ 11,400, 31%).
