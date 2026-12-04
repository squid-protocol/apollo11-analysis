# Post 4, "Every Bit Had a Price": four reviewer personas (2026-12-04)

Draft reviewed: `blog/15-every-bit-had-a-price.md` at 9b5cbbc (first draft). Four independent reviews; applied the same day.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Stops around the sine. Loves the Eagle opening, "the comment is the only place that says so", 1,024 m vs 6 cm, the Earth/Moon table, Robertson's 1969 fix, MEANINGLESS, three terms beating four. Lost by file links in every sentence, exponents, the half-turn paragraph, the Encke and LSPOS code names. |
| Expert | Scale arithmetic and most quotes hold. The sine error row is the idealised polynomial, not the machine (worst 0.00025 at 87.8 deg, clamped above 88.6); overflow called "garbage" while the shown routine uses it; LSPOS "saves a word" wrong; QUICTRIG trade overstated; two line refs off. |
| HN AI-skeptic | Taylor comparison is a straw man unless framed; error-table method hidden; 30-degree example is a model; one's complement missing; "garbage" contradicts OVFIND; closing line reads as a "not X, it's Y" closer. All scale figures recomputed and correct. |
| Publisher | Run with edits; keep the title, shorten the dek, MEANINGLESS into the opening, name MIT, scales before the sine, about 2,300 words, bit-ruler and sine-error figures; yaAGC run is the blocker. |

## Definite errors (verified)

1. Sine table AGC row was exact-arithmetic only; the machine (stored octal constants, truncated products) is 0.00025, about 4 steps, worst near 88 deg, with ARG90 clamping above 88.6 deg (re-run, tools/post4/spsin_machine.py). The 30-degree example (2 steps) exceeded the table's "worst anywhere" (about 2): contradiction removed.
2. Overflow "garbage": SPSIN relies on the TS overflow skip and ARG90 (SINGLE_PRECISION_SUBROUTINES.agc:40-70).
3. LSPOS stores amplitude and phase (AARG, BARG, CARG; :82); no word saved.
4. MUNFLAG is line 77 (citation moved out); TIME_OF_FREE_FALL quote is line 189.
5. ZONE3LIM is a firing-time limit, "HEIGHT OF MINIMUM IMPULSE ZONE" (ERASABLE_ASSIGNMENTS.agc:1927), not a delay.

## Imprecise

- QUICTRIG: gimbal angles are single words, so the double-precision path bought little; its cost is mostly interpreter overhead.
- 30-degree error is mostly the rounding of 1/6, not the formula; stored constants shown (0.03638, -0.32159, 0.78534).
- OVFIND set by any interpretive overflow (division too); the Jan 1969 reason marked as our reading.
- TEPHEM is the time from the 1 July before launch; three words because a late-year launch would exceed 31 days.
- Encke "extra tug" narrowed to lunar orbit; third-body pull added for cislunar.
- One's complement stated; "every quantity" softened.

## Not done

- yaAGC run of the 30-degree example: the emulator is not in this partial checkout. The table is labelled as our model in the text; the machine row is a simulation of the documented instruction behaviour.

## Owner calls

1. Closing key sentence kept as written (HN objects).
2. "Pick your scale" not built; publisher recommends a static bit-ruler figure for launch.
