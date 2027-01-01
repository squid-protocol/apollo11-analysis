---
title: "How we measured: Two Spacecraft, One Program"
subtitle: "Methods for post 10: twin routines layer by layer, link lengths against chance, and renamed routines"
---

> **Draft.** Methods for [Two Spacecraft, One Program](../11-two-spacecraft-one-program.md). Series-wide rules are on [How we measured](index.md). The full study is `twins/FINDING.md` in the repository (exploratory, not registered).

## The data

Luminary 099 and Comanche 055 at Virtual AGC commit b2608ca, each scanned by GitGalaxy (engine fbe02c1647) into routines, calls and jumps. Routines were paired two ways: by name (the 967 names both programs have, each unique within its program), and without reading names, by sfs, GitGalaxy's structural-fingerprint matcher, which pairs routines by their code shape and links alone (1,164 pairs, 694 of them on a shared name, 470 renamed).

## Links

The 81% in the post counts links between the 967 shared-name routines: 1,861 links are in both programs, 209 only in the command module, 227 only in the lunar module, so 1,861 of 2,297.

**Baseline: two releases of one program.** The same rule (`tools/link_share.py`) was applied to pairs of releases of the same program, each scanned by GitGalaxy the same way. A link is a (from routine, to routine, call or jump) triple; only links whose two ends are routine names both programs have are counted; the share is links in both programs over links in either.

| Pair | Shared routine names | Links in both | Only in first | Only in second | Identical |
|---|---:|---:|---:|---:|---:|
| Comanche 055 and Luminary 099 (the post's 81%) | 967 | 1,861 | 209 | 227 | 81.0% (of 2,297) |
| Luminary 099 and Luminary 116 (Apollo 11 and 12) | 1,430 | 3,785 | 56 | 77 | 96.6% (of 3,918) |
| Luminary 099 and Luminary 131 (Apollo 11 and 13) | 1,427 | 3,769 | 65 | 83 | 96.2% (of 3,917) |
| Luminary 069 and Luminary 099 (Apollo 10 and 11) | 1,418 | 3,694 | 77 | 113 | 95.1% (of 3,884) |
| Colossus 249 and Comanche 055 (Apollo 9 and 11) | 1,457 | 3,519 | 93 | 89 | 95.1% (of 3,701) |

The post quotes the Luminary 099 and 116 row. One difference to keep in mind: two releases share almost all their routine names (1,430 of Luminary 099's 1,460), so their count covers nearly the whole program, while the two spacecraft share 967 names, about two-thirds of each program's. Counting only the routines the command module also has (950 of the 967 names are still in Luminary 116), the two lunar module releases agree on 2,020 of 2,040 links, 99.0%. Programs that Virtual AGC reconstructed rather than transcribed from a printout were left out of the baseline.

## Twins, layer by layer

For each pair we asked, layer by layer, whether the two routines still agree. A layer is **kept** if the pair beats the 99th percentile of 20,000 random cross-program pairs and every decoy routine from the same file; it is a **tie** if a decoy scores the same.

| Layer | How it is measured |
|---|---|
| code text | own-name-masked 4-token shingles, comments excluded, Jaccard ≥ 0.6 |
| body shape | sfs structure fingerprint; both routines ≥ 6 lines; an exact match decides only at ≥ 12 lines |
| comments | identifier-masked header and body comments, TF-IDF cosine |
| literals | numbers in data words (DEC, 2DEC, OCT and the like); the assembler has no strings |
| data touched | operand symbols that are not routines (working-memory variables, named constants) |
| wiring | callers and callees conserved, with at least 3 anchored neighbours |
| placement | same file, same previous and next routine |

Kept or tie, of the shared-name pairs where the layer can be measured:

| Layer | All 967 | System files (642) | Mission and guidance (325) |
|---|---|---|---|
| wiring | 95% (564/593) | 97% (389/401) | 91% (175/192) |
| data touched | 91% (838/920) | 97% (592/613) | 80% (246/307) |
| comments | 90% (772/860) | 96% (559/580) | 76% (213/280) |
| placement | 85% (820/967) | 96% (616/642) | 63% (204/325) |
| body shape | 83% (552/666) | 91% (375/414) | 70% (177/252) |
| code text | 76% (711/933) | 88% (544/618) | 53% (167/315) |
| literals | 73% (161/221) | 88% (98/112) | 58% (63/109) |

| Kind of pair | All | System | Mission and guidance |
|---|---|---|---|
| full twin | 690 (71%) | 529 (82%) | 161 (50%) |
| edited twin | 70 (7%) | 30 (5%) | 40 (12%) |
| annotated namesake (same comments, code rewritten) | 106 (11%) | 52 (8%) | 54 (17%) |
| rewired or re-coded namesake | 56 (6%) | 18 (3%) | 38 (12%) |
| namesake in name only | 45 (5%) | 13 (2%) | 32 (10%) |

"System files" is a hand list of 22 files: the Executive, Waitlist, the interpreter, Pinball, restarts, alarms, interrupts, telemetry, extended verbs and IMU mode switching. Everything else counts as mission and guidance code. Behaviour is not measured; that would need the programs run on an emulated AGC.

**A boundary effect, not evidence.** ENEMA is 3 lines in the lunar module and 78 in the command module because Luminary added an entry label (GOPROG2) three lines in, which ends the routine there for the scanner.

## Link lengths against chance

The figures draw one program's routines where their partners sit in the other program's picture, and measure how long each link is. If the two programs were wired differently, the links would be as long as for a random placement.

| Layout | Pairs | Links | Mean length, real | Mean, shuffled | Ratio | z |
|---|---|---|---|---|---|---|
| Luminary on Comanche (sfs) | 1,164 | 3,267 | 0.128 | 0.367 | 0.35 | 26.1 |
| Comanche on Luminary (sfs) | 1,162 | 3,033 | 0.125 | 0.362 | 0.347 | 24.0 |
| Luminary on Comanche (by name) | 967 | 2,074 | 0.101 | 0.412 | 0.245 | 40.0 |
| Comanche on Luminary (by name) | 967 | 2,055 | 0.115 | 0.413 | 0.279 | 36.7 |

No shuffle was as short as the real layout. The shuffle only moves routines at random; a stronger test (a shuffle that keeps each routine's number of links, or an unrelated program) has not been run, so these numbers illustrate the picture and support no claim beyond it. Data: `link_length_vs_random.json`.

## Renamed routines

The name-blind matcher finds 41 pairs with different names whose code text or body shape still agree. Examples: `R60CSM` and `R60LEM`, the same attitude-maneuver routine renamed for each vehicle (5 layers kept); `P40BLNKR` and `P41BLANK`; `ENDMANU` and `GOODMANU`. `R62DISP` and `R62FLASH` also pair up, but Luminary keeps R62DISP as an alias (`R62DISP EQUALS R62FLASH`, [R60,R62.agc, line 576](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R60,R62.agc#L576)), so it is not a clean rename. Of the 470 renamed sfs pairs, 382 (81%) keep no layer at all; those are the matcher's wrong guesses.

## Limits

- Two programs from one laboratory, and the layers move together, so a profile is evidence, not seven independent votes.
- Renamed partners outside sfs's 1,164 matches are not looked for.
- The 39 hand-read answer keys used to check the matcher were graded on an older copy of the source, not on Virtual AGC.

<!-- EDITOR: owed from the post's notes: the corrections (PINBALL 15 files, FALTON 14/10, R60CALL 46 lines) and Figures 2b/3b (matched by name). -->
