# Fault sort: results (2026-12-04)

Registered: REGISTRATION.md (7905259); Amendment 1 adds reader C (23db57b), both before any reader returned.
Every number below is from score.json (`python3 -I tools/fault_sort_score.py research/fault-sort`).

## Readers

- A, B: Claude agents, same brief, independent (reader-A.json, reader-B.json).
- C: Gemini 4 Neon (High) via `agy`, read-only plan mode, same brief (reader-C-brief.md, raw output reader-C.out;
  reader-C.json is its JSON block saved verbatim).

## Counts per reader (25 faults)

| | Language | Analyzer | Model checking | Needs the spec | Design choice | Tools total (L+A+M) |
|---|---|---|---|---|---|---|
| A | 4 | 3 | 5 | 12 | 1 | 12 |
| B | 3 | 5 | 5 | 11 | 1 | 13 |
| C | 4 | 4 | 5 | 11 | 1 | 13 |

## Agreement

| Pair | Agreement | Cohen's kappa |
|---|---|---|
| A-B (registered, same model family) | 22/25 (0.88) | 0.83 |
| A-C (cross-model) | 24/25 (0.96) | 0.94 |
| B-C (cross-model) | 23/25 (0.92) | 0.89 |

The cross-model pairs agree at least as well as the same-family pair, so agreement is not a same-model artifact.

## Headline

- **Registered lower bound** (A and B agree; all three also agree on the same 22 rows): language 3, analyzer 3,
  model checking 5, needs the spec 10, design choice 1. **Tools: 11 of 25.** Range across readers: 12-13.
- **Majority of three** (reported, not registered): every split row has a 2-of-3 majority. Row 6 (LNY-63) R;
  row 10 (LNY-58) L; row 14 (ACB L2) A. Language 4, analyzer 4, model checking 5, needs the spec 11, design 1:
  **13 of 25 within reach of tools; 11 need someone who knows the intended behavior.**
- Coding faults only (rows 18, 19 removed): agreed 11 of 23; majority 13 of 23.

## Modern hardware alone

All three readers mark 3 rows as faults that could not arise on a modern flight computer: rows 1 and 5 (memory
overlays) and row 24 (PCR 848, radar CDUs stealing memory cycles). Two of three add rows 12 (minus-zero CCS idiom)
and 22 (TANG shared cells): 5 by majority. Readers split most on this field.

## Disagreements

| Row | Fault | A | B | C |
|---|---|---|---|---|
| 6 | LNY-63, KILLTASK under the wrong name | R | A | R |
| 10 | LNY-58, sign-bit flag test in R12 lockout | L | R | L |
| 14 | ACB L2, phase index -1 reads the word before the table | R | A | A |

## Limits

- All three readers know the faults were found; the "team that did not know" rule pushes against hindsight but
  cannot remove it.
- The 25 rows are faults that got past MIT's testing. Faults testing caught are not in the key.
- "Within reach" assumes the team writes the model or the contracts; model checking needs a model of the design.
