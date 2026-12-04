---
title: "How we measured: Every Bit Had a Price"
subtitle: "Methods for post 4: the SCALED AT count, the sine error tables and the scale table"
---

> **Draft.** Methods for [Every Bit Had a Price](../15-every-bit-had-a-price.md). Series-wide rules are on [How we measured](index.md).

## Counting "SCALED AT"

We counted occurrences of the phrase "SCALED AT" in every Luminary 099 `.agc` file except the transcribers' non-program files (HeaderTemplate, MAIN, CONTRACT_AND_APPROVALS): **194 occurrences on 191 lines**, none of them on a `##` transcriber line. Comanche 055 has 68. Recounted on 4 December 2026 with `grep -o` at commit b2608ca. The programmers wrote scales in other ways too (`B-1`, `*2(24)M`, the `E:` and `M:` columns), and those are not counted, so the phrase undercounts how often a scale was written down.

## The sine table

**The polynomial in exact arithmetic.** Worst error over −90 to +90 degrees on a grid of 200,001 points, in ordinary 64-bit arithmetic. The textbook (Taylor) rows use the terms of sin(πy/2). The AGC row uses the program's three constants, C1/2 = .7853134, C3/2 = −.3216147 and C5/2 = .0363551 ([FIXED-FIXED_CONSTANT_POOL.agc, lines 181, 208 and 131](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L131); the same values are in Comanche 055 at lines 178, 205 and 127), doubled.

| Terms | Worst error |
|---|---|
| Taylor, 1 term | 0.571 |
| Taylor, 2 terms | 0.0752 |
| Taylor, 3 terms | 0.00452 |
| Taylor, 4 terms | 0.000157 |
| AGC's three constants | 0.000108, worst at ±90° |

One step of a single-precision word is 1/16,384 = 0.000061.

**The machine row.** `tools/post4/spsin_machine.py` (written for the expert review) runs the same polynomial with the constants as stored in octal, 31103, 65552 and 01124 (12867, −5269 and 596 over 16,384), and truncates every product. Worst error 0.00025, about 4.2 steps, at 87.8°. Above 88.64° the doubling (DDOUBL) overflows and the routine's ARG90 path returns ±POSMAX.

**The 30-degree walk-through** in the post models the AGC's arithmetic as follows: the angle is rounded to 14 bits, every product is truncated toward zero to 14 bits, and sums are exact. It is our model, not a run on an emulated AGC.

<!-- EDITOR: re-run SPSIN on yaAGC with A = 2731 (octal 05253) before publishing and replace the walk-through if the last digit differs. -->

## Double-precision sine

The five coefficients are at [INTERPRETER.agc, lines 2689-2697](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L2689-L2697). In ordinary arithmetic the five-term polynomial stays within 5.4 × 10⁻⁹ of the sine over ±90 degrees; one double-precision step, 2⁻²⁸, is 3.7 × 10⁻⁹.

## The scale table

For a double-precision quantity scaled at 2^*k* meters, the largest value is 2^*k* m and the smallest step is 2^(*k*−28) m. The values of *k* come from [INTEGRATION_INITIALIZATION.agc, lines 120-137](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L120-L137) and [SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065).
