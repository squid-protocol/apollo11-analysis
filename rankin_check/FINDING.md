# Do our numbers match MIT's own 1972 count? (2026-12-03; re-run on code-line definition A)

**Status:** exploratory, not registered. An outside check on `../later_missions/` and `../earlier_missions/`.

![Our count vs Rankin 1972](rankin_vs_ours.svg)

**The check.** Daniel Rankin's 1972 MIT Sloan master's thesis, *A model of the cost of software development for the Apollo spacecraft computer* ([DSpace](https://dspace.mit.edu/handle/1721.1/14107), [full text](https://ibiblio.org/apollo/hrst/archive/1728.pdf)), gives a table on pp. 34-35, *Programming Output of the Software Effort*. For every release it lists the **new words**: "coding or data which has been added or changed from the antecedent release". These are MIT's own counts from its release records, independent of any modern transcription. `rankin_table1.csv` holds the flight releases, transcribed by hand from the page images (the table is printed upside down).

**How we compare.** For a program X on the same line of releases as Apollo 11, Rankin's change between X and Apollo 11 is the sum of new words of the releases in between. Ours is the number of Apollo 11 code lines not present in X (`lines_*.json`). **Code lines** are definition A (`tools/code_lines.py`): every line that is not blank and not only a comment, whole program (Comanche 055: 39,787; Luminary 099: 40,039). The last column gives the count over code lines inside routines only (CM 33,418, LM 33,967), the measure this page used before; it leaves out erasable assignments and tables, which hold no fixed-memory words. We use Rankin's release-to-program mapping: Colossus I = Colossus 237, Colossus 1A = 249, Colossus 2 = Comanche 045, Colossus 2A = Comanche 055, 2C = Comanche 067, 2D = Comanche 072; Sundance; Luminary 1 = 069, 1A = 099, 1B = 116, 1C = 131, 1D = 178.

| Craft | Apollo | Program (Rankin release) | Source | Rankin: words added or changed between it and Apollo 11 | Ours: Apollo 11 code lines not present | ours / Rankin | inside routines only: ours, ours / Rankin |
|---|---|---|---|---|---|---|---|
| CM | 8 | Colossus237 (COLOSSUS I) | original listing | 2,255 | 3,452 | 1.53 | 2,787, 1.24 |
| CM | 9 | Colossus249 (COLOSSUS 1A) | original listing | 2,145 | 3,206 | 1.49 | 2,576, 1.2 |
| CM | 10 | Comanche045 (COLOSSUS 2) | reconstruction, checksums match | 110 | 295 | 2.68 | 140, 1.27 |
| CM | 12 | Comanche067 (COLOSSUS 2C) | reconstruction, checksums match | 215 | 279 | 1.3 | 222, 1.03 |
| CM | 13 | Comanche072 (COLOSSUS 2D) | reconstruction, checksums match | 249 | 364 | 1.46 | 304, 1.22 |
| LM | 9 | Sundance306ish (SUNDANCE) | reconstruction, checksums not confirmed | 12,870 | 9,170 | 0.71 | 7,406, 0.58 |
| LM | 10 | Luminary069 (LUMINARY 1) | original listing | 2,310 | 2,738 | 1.19 | 2,248, 0.97 |
| LM | 12 | Luminary116 (LUMINARY 1B) | original listing | 700 | 1,019 | 1.46 | 885, 1.26 |
| LM | 13 | Luminary131 (LUMINARY 1C) | original listing | 850 | 1,203 | 1.42 | 1,024, 1.2 |
| LM | 14 | Luminary178 (LUMINARY 1D) | reconstruction, checksums match | 1,790 | 3,004 | 1.68 | 2,460, 1.37 |

## Result

- **The two counts agree in size.** For every original listing and every checksum-confirmed reconstruction, ours is 1.19 to 1.68 times Rankin's on definition A, except Comanche 045, a 110-word change, where it is 2.68. Counting only lines inside routines it is 0.97 to 1.37 times. The changes range 20-fold, from 110 to 2,310 words, and ours follows them.
- **Ours is higher, which is expected.** The units differ: we count source lines, Rankin counts memory words, and an interpretive source line can hold two operations in one word. Definition A also counts erasable assignments and other lines that are not fixed-memory words, which is why it runs higher than the inside-routines count (for Comanche 045, 155 of our 295 lines are outside routines). We also count a moved line as missing when the move changes its order within the file. Rankin's sum does count a word twice if it changed in two releases, which pushes his number *up*, so that overlap does not explain ours being higher.
- **The transcription worry is small.** The later and earlier findings warn that the listings were typed by editing a neighbouring version, so a missed difference would make versions look more alike: our "not present" count would be *lower* than Rankin's. On definition A it is never lower (Luminary 069 is the closest, 1.19); counting inside routines only, Luminary 069 is 3% lower. So the carry-over percentages are not noticeably inflated by transcription.
- **One outlier: Sundance (Apollo 9 LM).** Ours is 0.71 of Rankin's (0.58 inside routines). The Sundance source is a reconstruction attempt that pulled features back from Luminary 69, with checksums not confirmed, so it is expected to look more like Luminary than the flown Sundance did. Read its 77% in `../earlier_missions/` as an upper bound.
- **Rankin also covers releases we cannot measure.** Colossus 2E (Comanche 108, Apollo 14 CM) changed 1,692 words from 2D. No source for it survives.

`tools/rankin_check.py` rebuilds the table, `comparison.csv` and the chart.
