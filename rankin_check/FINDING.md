# Do our numbers match MIT's own 1972 count? (2026-12-03)

**Status:** exploratory, not registered. An outside check on `../later_missions/` and `../earlier_missions/`.

![Our count vs Rankin 1972](rankin_vs_ours.svg)

**The check.** Daniel Rankin's 1972 MIT Sloan master's thesis, *A model of the cost of software development for the Apollo spacecraft computer* ([DSpace](https://dspace.mit.edu/handle/1721.1/14107), [full text](https://ibiblio.org/apollo/hrst/archive/1728.pdf)), gives a table on pp. 34-35, *Programming Output of the Software Effort*. For every release it lists the **new words**: "coding or data which has been added or changed from the antecedent release". These are MIT's own counts from its release records, independent of any modern transcription. `rankin_table1.csv` holds the flight releases, transcribed by hand from the page images (the table is printed upside down).

**How we compare.** For a program X on the same line of releases as Apollo 11, Rankin's change between X and Apollo 11 is the sum of new words of the releases in between. Ours is the number of Apollo 11 code lines not present in X (`lines_*.json`). We use Rankin's release-to-program mapping: Colossus I = Colossus 237, Colossus 1A = 249, Colossus 2 = Comanche 045, Colossus 2A = Comanche 055, 2C = Comanche 067, 2D = Comanche 072; Sundance; Luminary 1 = 069, 1A = 099, 1B = 116, 1C = 131, 1D = 178.

| Craft | Apollo | Program (Rankin release) | Source | Rankin: words added or changed between it and Apollo 11 | Ours: Apollo 11 code lines not present | ours / Rankin |
|---|---|---|---|---|---|---|
| CM | 8 | Colossus237 (COLOSSUS I) | original listing | 2,255 | 2,787 | 1.24 |
| CM | 9 | Colossus249 (COLOSSUS 1A) | original listing | 2,145 | 2,576 | 1.2 |
| CM | 10 | Comanche045 (COLOSSUS 2) | reconstruction, checksums match | 110 | 140 | 1.27 |
| CM | 12 | Comanche067 (COLOSSUS 2C) | reconstruction, checksums match | 215 | 222 | 1.03 |
| CM | 13 | Comanche072 (COLOSSUS 2D) | reconstruction, checksums match | 249 | 304 | 1.22 |
| LM | 9 | Sundance306ish (SUNDANCE) | reconstruction, checksums not confirmed | 12,870 | 7,406 | 0.58 |
| LM | 10 | Luminary069 (LUMINARY 1) | original listing | 2,310 | 2,248 | 0.97 |
| LM | 12 | Luminary116 (LUMINARY 1B) | original listing | 700 | 885 | 1.26 |
| LM | 13 | Luminary131 (LUMINARY 1C) | original listing | 850 | 1,024 | 1.2 |
| LM | 14 | Luminary178 (LUMINARY 1D) | reconstruction, checksums match | 1,790 | 2,460 | 1.37 |

## Result

- **The two counts agree.** For every original listing and every checksum-confirmed reconstruction, ours is 0.97 to 1.37 times Rankin's. The changes range 20-fold, from 110 to 2,310 words.
- **Ours tends to be a little higher, which is expected.** The units differ: we count source lines, Rankin counts memory words, and an interpretive source line can hold two operations in one word. We also count a moved line as missing when the move changes its order within the file. Rankin's sum does count a word twice if it changed in two releases, which pushes his number *up*, so that overlap does not explain ours being higher.
- **The transcription worry is small.** The later and earlier findings warn that the listings were typed by editing a neighbouring version, so a missed difference would make versions look more alike: our "not present" count would be *lower* than Rankin's. It is not lower, except for Luminary 069, where it is 3% lower. So the carry-over percentages are not noticeably inflated by transcription.
- **One outlier: Sundance (Apollo 9 LM).** Ours is 0.58 of Rankin's. The Sundance source is a reconstruction attempt that pulled features back from Luminary 69, with checksums not confirmed, so it is expected to look more like Luminary than the flown Sundance did. Read its 78% in `../earlier_missions/` as an upper bound.
- **Rankin also covers releases we cannot measure.** Colossus 2E (Comanche 108, Apollo 14 CM) changed 1,692 words from 2D. No source for it survives.

`tools/rankin_check.py` rebuilds the table, `comparison.csv` and the chart.
