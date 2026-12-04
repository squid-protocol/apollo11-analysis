---
title: "How we measured: Frequent Flyers"
subtitle: "Methods for post 11: the fifteen programs, how reuse is counted, the check against MIT's 1972 counts, and the controls"
---

> **Draft.** Methods for [Frequent Flyers](../07-frequent-flyers.md). Series-wide rules are on [How we measured](index.md). The studies are `earlier_missions/`, `later_missions/`, `shared_code/` and `rankin_check/` in the repository (exploratory, not registered).

## The fifteen programs

All from Virtual AGC at commit b2608ca, scanned by GitGalaxy engine fbe02c1647. Code lines are definition A.

| Mission | Command module | Lunar module |
|---|---|---|
| Apollo 8 | Colossus 237: original listing (files typed from Colossus 249, then corrected against the scans) | (no LM) |
| Apollo 9 | Colossus 249: original listing | Sundance 306: **reconstruction attempt**, checksums not confirmed |
| Apollo 10 | Comanche 045: **reconstructed** from Comanche 044; checksums match | Luminary 069: original listing (files typed from Luminary 099, then corrected) |
| Apollo 11 | Comanche 055: original listing | Luminary 099: original listing |
| Apollo 12 | Comanche 067: **reconstructed** from Comanche 055 and flown rope dumps | Luminary 116: original listing |
| Apollo 13 | Comanche 072: **reconstructed**; checksums match | Luminary 131: original listing |
| Apollo 14 | Comanche 108: not available | Luminary 178: **reconstructed**; checksums match |
| Apollo 15-17 | Artemis 072: original listing | Luminary 210: original listing |
| Skylab 2-4, ASTP | Skylark 048: **disassembled** from flown rope dumps; labels and comments from Artemis 072 | (no LM) |

In a reconstruction whose checksums match, the instructions reproduce the flown binary, so code measures are fair. Its labels, comments and layout were copied from the program it was rebuilt from, so name and comment measures are not.

## How a line counts as reused

For each pair of programs, files are paired (same name, or a partner file for renamed, split and merged files), lines are matched in order with a longest-common-subsequence diff, and a final pass finds code moved to another file. A line of Apollo 11 counts as present in the other program if it is matched. `shared_code/FINDING.md` gives the step-by-step build-up for the command module and lunar module comparison.

## Command module and lunar module, mission by mission

| Mission | CM / LM program | CM code lines also in the LM program | LM code lines also in the CM program | Inside routines only (CM, LM) |
|---|---|---|---|---|
| Apollo 9 | Colossus 249 / Sundance 306 | 51.3% | 54.1% | 53.3%, 55.3% |
| Apollo 10 | Comanche 045 / Luminary 069 | 51.6% | 53.5% | 54.3%, 55.2% |
| Apollo 11 | Comanche 055 / Luminary 099 | 51.4% | 52.3% | 54.1%, 54.0% |
| Apollo 12 | Comanche 067 / Luminary 116 | 50.6% | 51.7% | 53.3%, 53.5% |
| Apollo 13 | Comanche 072 / Luminary 131 | 50.6% | 51.5% | 53.3%, 53.2% |
| Apollo 15-17 | Artemis 072 / Luminary 210 | 45.8% | 46.9% | 48.3%, 48.8% |

## Controls

- **Chance.** We paired every file with a randomly chosen wrong partner (two seeds). Matches fell to about 1.1-1.6%, so short common instructions matching by chance add about 1.5 points.
- **Run length.** Counting only runs of 4 or more identical lines moves the results by 0.1 to 6 points; CM to LM for Apollo 11 falls from 51.4% to 46.2%.

| Comparison | Measured | Runs of 4+ lines only | Wrong-file control (2 seeds) |
|---|---|---|---|
| Comanche 055 → Comanche 067 | 99.3% | 99.2% | 1.1%, 1.4% |
| Comanche 055 → Artemis 072 | 81.2% | 75.7% | 1.1%, 1.6% |
| Luminary 099 → Luminary 210 | 90.5% | 88.6% | 1.5%, 1.2% |
| Comanche 055 → Colossus 237 | 91.3% | 90.2% | 1.0%, 1.3% |
| Luminary 099 → Luminary 069 | 93.2% | 92.0% | 1.5%, 1.4% |
| Comanche 055 → Luminary 099 | 51.4% | 46.2% | 1.5%, 1.1% |
| Artemis 072 → Luminary 210 | 45.8% | 39.5% | 1.2%, 1.4% |

## The check against MIT's 1972 counts

Daniel Rankin's 1972 MIT thesis, *A model of the cost of software development for the Apollo spacecraft computer* ([DSpace](https://dspace.mit.edu/handle/1721.1/14107)), gives the words added or changed in each release (pp. 34-35). For a program on the same line of releases as Apollo 11, Rankin's change is the sum of the releases in between; ours is the number of Apollo 11 code lines not present in that program.

| Craft | Apollo | Program (Rankin's release) | Source | Rankin's words changed | Our lines not present | Ours / Rankin | Inside routines only |
|---|---|---|---|---|---|---|---|
| CM | 8 | Colossus 237 (COLOSSUS I) | original listing | 2,255 | 3,452 | 1.53 | 2,787, 1.24 |
| CM | 9 | Colossus 249 (COLOSSUS 1A) | original listing | 2,145 | 3,206 | 1.49 | 2,576, 1.20 |
| CM | 10 | Comanche 045 (COLOSSUS 2) | reconstruction | 110 | 295 | 2.68 | 140, 1.27 |
| CM | 12 | Comanche 067 (COLOSSUS 2C) | reconstruction | 215 | 279 | 1.30 | 222, 1.03 |
| CM | 13 | Comanche 072 (COLOSSUS 2D) | reconstruction | 249 | 364 | 1.46 | 304, 1.22 |
| LM | 9 | Sundance 306 (SUNDANCE) | reconstruction, not confirmed | 12,870 | 9,170 | 0.71 | 7,406, 0.58 |
| LM | 10 | Luminary 069 (LUMINARY 1) | original listing | 2,310 | 2,738 | 1.19 | 2,248, 0.97 |
| LM | 12 | Luminary 116 (LUMINARY 1B) | original listing | 700 | 1,019 | 1.46 | 885, 1.26 |
| LM | 13 | Luminary 131 (LUMINARY 1C) | original listing | 850 | 1,203 | 1.42 | 1,024, 1.20 |
| LM | 14 | Luminary 178 (LUMINARY 1D) | reconstruction | 1,790 | 3,004 | 1.68 | 2,460, 1.37 |

The units differ (source lines against memory words), so we expect the same size, not the same number. A missed transcription difference would push our count *below* Rankin's. Inside routines, only Luminary 069 is below, by 3%, and its transcription was started from Luminary 099's files. On whole-program lines none is below. The post prints the inside-routines ratio, 0.97 to 1.37 times, leaving out Comanche 045 (rebuilt from Apollo 11's program, so it cannot test anything) and Sundance (unconfirmed reconstruction, which is why its 77% is drawn as a hollow dot). The check stops at Apollo 14 and cannot vouch for the Apollo 15-17 or Skylab figures. `tools/rankin_check.py` rebuilds the table.

## Prior work

Not that we found: no earlier routine-by-routine measure of Apollo code reuse. The nearest are Rankin's own per-release counts; Derek Jones's re-plot of them on *The Shape of Code* (9 February 2025); and AGC-Bench (Raj, 2026), which reports that the widely copied chrislgarry repository differs from Virtual AGC in 40 of 145 shared files.

<!-- EDITOR: AGC-Bench URL still to verify (owner decision 2026-12-03). -->
