# Every Bit Had a Price: proofread (2026-12-04)

One pass, by a reader who did not draft or edit the post. Line numbers are the edited file's. Checks: `check_quotes.py` 22 verified, 0 failed; numbers and link targets unchanged (only the new checklist line adds numbers); `sentence_stats.py` unchanged except parentheses per sentence 0.25 -> 0.26, from the "(AGC)" added below.

## Corrections made

Typos: none.

Grammar: none.

Punctuation
- 92: "For a spacecraft going to the Moon the biggest position" -> "For a spacecraft going to the Moon, the biggest position" (comma after a long introductory phrase).

Consistency
- 62: "The Apollo Guidance Computer had no floating point" -> "The Apollo Guidance Computer (AGC) had no floating point". "AGC" is used in the body from line 78 on and was never expanded (the draft note's "Virtual AGC" is a name, not an expansion).
- 195: "one per cent" -> "one percent" (American spelling).

Clarity: none needed.

Slop clusters: none found. The closing line (203) is the owner's and was not touched.

## Left alone, for the owner

- 70 and 197: a quoted line ending in its own period, then a citation, then a second period (`MEANINGLESS." ([...]).`). Consistent with the series' logical punctuation; left.
- 82: "shows the idea at its smallest, "17.5 MS, SCALED AT 4 SECONDS"" could take a colon instead of the comma. Style, not error.
- 62: "turned each fraction into meters" reads as if every fraction were a distance; the paragraph is about position, so it holds.
- "the Earth" is used throughout (never bare "Earth"); consistent within the post.

## Reader test

1. Why couldn't the computer store a number the way a laptop does? Answered, 62 and 76-78 (no floating point; fractions with a fixed binary point).
2. How did the programmers keep track of the real size of each number? Answered, 70 and 86 (the "SCALED AT" comments, kept by hand).
3. What went wrong if a scale was chosen badly or a number grew too big? Answered, 70, 88, 119, 123 and 176 (overflow, "MEANINGLESS", OVFIND, the sine's caught overflow).
4. How accurate was the computer's sine, and was it good enough? Answered, 152-180 (two steps high at 30 degrees; four steps worst case; single-word inputs made more pointless).
5. Who chose the scales and the constants? Only partly: "the programmers at MIT's Instrumentation Laboratory", one change-log name (Robertson), and "The listing does not say who chose the constants or how" (176). An honest gap, not one to fill here.

The checklist's own question ("can a newcomer follow 'interpreter' and 'Kepler'?"): yes; each gets a one-line definition at first use (119, 123).

## Content notes

- Arithmetic spot-checked and consistent: 2^24 m = 16,777 km and 6.25 cm steps (84); 4 s / 16,384 = 0.24 ms (82); 2^22 / 2^28 = 1.6 cm and 2^18 / 2^28 = 1 mm (193); 2^42 cs = about 1,390 years (125); 1% of 1,850 km = 18.5 km (195); 0.50012 is two steps of 1/16,384 above 0.5 (163).
- Table step 4 gives the smallest constant as 0.03638 (stored 596/16,384 = 0.036377) while the methods note gives the decimal comment value .0363551; both are right for what they describe, but a reader comparing the two may wonder. Not changed (table data).
