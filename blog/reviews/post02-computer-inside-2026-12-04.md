# Post 2, "A Computer Inside the Computer": four reviewer personas (2026-12-04)

Draft reviewed: `blog/09-computer-inside.md` (pre-recut draft; the owner's 2026-12-03 outline edits were not yet applied). Four independent reviews; applied the same day together with the outline edits.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Would finish by skimming the middle. Lost by code and a stats table before any story, the octal decode, section 5's ten numbers, "Can we trust the numbers?", "post 03 / post 08". Loved the imaginary-machine idea, four switches in thirty lines, "TIME IS NOT CRITICAL", twenty times slower, 99% full, Laning and Muntz. |
| Expert | Quotes, decode and census numbers pass. The savings model's top anchor contradicts the draft's own add example (1 word per op, not 3); "one 15-bit word at a time" wrong (DCA/DAS/DXCH); Kepler price quote is post 5's; table rows don't add up; "maths vs control" too clean (landing guidance 35%, SERVICER 26% interpretive); Laning Mars clause unsupported. |
| HN AI-skeptic | Real archive work, but the 9,171 check is yaYUL against yaYUL; the bracket is two assumed points; JVM/WASM lineage is wrong in motive (Speedcoding, SWEET16 share it); about 5 not-X-but-Y, 6 colon setups, 2 pseudo-clefts, TED-style lessons. |
| Publisher | Run with edits once the outline edits are applied: shorter dek, stakes-first opening, Kepler quote out, TRNSPSPD in, 99.7% line, table to methods, lesson 3 cut, links retargeted, Laning clause fixed; about 1,800-2,000 words; 63545 figure; screenshot for phones. |

## Verified and fixed

1. Savings model: the add is 3 native words for 3 interpretive ops; model now stated per kind of operation, labelled our assumption; cross product costed as a call (10+ words), not 42.
2. "One 15-bit word at a time": Block II has DCA, DAS, DXCH, DCS; MP gives a double-length product.
3. Kepler price quote replaced by a link to Math Against the Clock (post 5 owns it).
4. Table rows: 36,220 classified of 36,539 listing words; table moved to METHODS with every row.
5. Word format: positive = store word, negative = opcode pair (INTERPRETER.agc:98-101); +1 offset frees zero for EXIT (:110).
6. Superbank caveat (INTERPRETER.agc:48); RTB named.
7. Maths/control split qualified with summary per-file data (LLGE 35%, SERVICER 26%).
8. TRNSPSPD pair: CM 19 interpretive words vs LM 21 native words (counted from the listings).
9. Interpreter shared between craft: 99.6% (shared_code/FINDING.md:19), not the outline's 99.7%.
10. VXV timing tied to the code's DMPSUB note, "49 MCT = .573 MS." (INTERPRETER.agc:939).
11. Laning Mars-probe clause cut; replaced with the Whirlwind compiler credit, flagged to confirm.
12. JVM/WASM lesson replaced by Speedcoding and SWEET16 (same motive) with the JVM as same mechanism, different motive; lesson 3 cut; AI-tell constructions rewritten.

## Owner calls

1. Dek wording ("it was there to save memory" vs the outline's "would not have fitted").
2. Keep Java/Python in the takeaway as "same mechanism, different motive"?
3. Publish tools/interpreter_census.py alongside the post.
