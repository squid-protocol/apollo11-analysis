# How much of Apollo 11's code flew again? (2026-12-03; re-run on engine fbe02c1647 and code-line definition A)

**Status:** exploratory, not registered. Extends `../twins/` (the layer method) and `../apollo12/` (Apollo 12) to every later mission whose program survives. The backward half (Apollo 8-10) is `../earlier_missions/`, with a whole-programme chart.

**Question.** Apollo 11 flew Comanche 055 in the command module (CM) and Luminary 099 in the lunar module (LM). Routine by routine, how much of that code is still in the programs that flew Apollo 12 to 17, Skylab and Apollo-Soyuz?

## The answer

![Apollo 11 code lines still present in later programs](survival.svg)

**Code lines** here are definition A (`tools/code_lines.py`): every source line that is not blank and not only a comment, over the whole program (every `.agc` file except Virtual AGC's `HeaderTemplate`, `MAIN` and `CONTRACT_AND_APPROVALS`): Comanche 055 has 39,787, Luminary 099 40,039. The routine-by-routine columns and the per-file tables count only the code lines inside routines (GalaxyScope routine spans: CM 33,418, LM 33,967) and say so.

- **Lunar module: almost all of it.** 97% of Apollo 11's LM code lines are still in Apollo 12 and 13, 92.5% in Apollo 14 and **90.5% in Apollo 15-17** (Luminary 210). Very little was deleted. The change came from editing routines in place: by Apollo 15-17, 80% of the Apollo 11 LM routines keep every line, and only 23 of 1,460 keep none.
- **Command module: almost all of it until the J missions, then a real rework.** 99% is still in Apollo 12 and 13. Both are reconstructions, so read the caveat below. **Artemis 072 (Apollo 15-17) keeps 81%**: half of the Apollo 11 CM routines keep every line, and 88 keep none. Skylark 048 (Skylab, Apollo-Soyuz) keeps 68%. Those were Earth-orbit missions, so lunar programs were dropped.
- **What changed is concentrated** in a few areas:
  - **Rendezvous:** P20-P25 in both craft. The CM's TPI search (`TPI_SEARCH`) and the LM's stable-orbit programs P38/P39 and Lambert aimpoint P31 are gone.
  - **CM thrusting and alignment:** P40-P47, P51-P53 and sextant marking.
  - **LM landing:** the landing displays (`LANDING_ANALOG_DISPLAYS`), `SERVICER` and `AOTMARK`.
- **Later programs grew mostly by editing, not by adding routines.** Few routines in the later programs have no Apollo 11 counterpart: 24 in Luminary 210 (213 lines) and 56 in Artemis 072 (669 lines). This is a lower bound, because a routine the matcher wrongly pairs with an Apollo 11 one is not counted as new.

## Read this first: where each program's source comes from

| Mission | CM program | LM program |
|---|---|---|
| Apollo 11 | Comanche 055: original listing | Luminary 099: original listing |
| Apollo 12 | Comanche 067: **reconstructed** from Comanche 055 and dumps of the flown rope modules | Luminary 116: original listing |
| Apollo 13 | Comanche 072: **reconstructed** from Comanche 067 and changelogs; bank checksums match NASA drawing 2021153G | Luminary 131: original listing |
| Apollo 14 | Comanche 108: **not available** | Luminary 178: **reconstructed** from Luminary 131, 210 and Zerlina 56; checksums match NASA drawing 2021152N |
| Apollo 15-17 | Artemis 072: original listing | Luminary 210: original listing |
| Skylab 2-4, ASTP | Skylark 048: **disassembled** from flown rope dumps; labels and comments from Artemis 072 | (no LM) |

In a reconstruction, the instructions reproduce the flown binary, because the checksums match. So the code measures (code lines, code text, body shape) are fair. But labels, comments and layout were copied from the program it was rebuilt from, so names, comments and placement are inherited by construction.

The clean tests are the original listings: Luminary 116, 131 and 210, and Artemis 072.

**Even the original listings were typed by editing a predecessor.** The file headers say:
- **Luminary 116** was "Created from Luminary 99" (88 of 90 files).
- **Luminary 210** was created from Luminary 131 (87 of 91 files).
- **Artemis 072** was "Adapted from corresponding Comanche 055 file" (79 of 85 files).

Each file was then corrected against the scanned listing, and the comments were proofed by side-by-side diff against the scans ("Comment-text proofed using ProoferComments ... side-by-side diff of Luminary 69/99/116/131/210").

So a difference that the transcribers missed would survive as Apollo 11 text and push the numbers here up. We did not check how Virtual AGC verified the code itself. Treat the survival figures as upper bounds of what the printouts show, most of all for comments and names. **Checked since:** our code-line counts agree with MIT's own 1972 per-release change counts (Rankin's thesis) to within 1.19-1.68x (0.97-1.37x counting lines inside routines only), so the inflation of the code figures is small (`../rankin_check/`). Sundance is the exception. The 99% for Apollo 12 and 13 CM says the binaries barely changed. It cannot say whether the original authors kept the Apollo 11 names.

## Two ways of counting

1. **Code lines still present** (`tools/line_survival.py`). Each Apollo 11 file is compared in order, line by line, with its partner file in the later program, with comments and blank lines removed. The partner is the file that holds most of its routines' successors, because file names are spelled differently between programs; failing that, the file of the same (normalised) name; failing that, the file holding at least a quarter of its distinct code lines (for files without routines that were renamed or merged). Every code line of the file counts, inside routines or not (tables, erasable assignments). Each matched line is credited to the Apollo 11 routine it sits in. The count does not depend on where the later program draws routine boundaries. Code that moved to another file is caught by also comparing each routine with its successor.
2. **The layer method** (`tools/lineage_layers.py`, the same test as `../twins/twin_layers.py`). Each Apollo 11 routine is paired with its successor: the same name, or, if the name is gone, the name-blind structural match from sfs. The pair is then tested layer by layer. A layer counts as "kept" only if it beats 99% of 20,000 random pairs and every other routine in the successor's file:
   - **code text:** 4-token sequences of the instructions, at least 60% shared
   - **body shape:** sfs structural fingerprint
   - **comments, literals** (numbers in data words), **data** (variables touched), **wiring** (callers and callees), **placement** (same file and neighbours)

   Each routine then gets one verdict:
   - **unchanged:** instruction text identical
   - **edited:** code text or body shape kept
   - **recoded:** same name, but neither code text nor body shape kept
   - **renamed copy:** a different name, same code
   - **weak match:** sfs pairs it under a new name, but no code layer agrees
   - **gone:** no successor at all

The two counts answer different questions. A routine that gained one new line counts as "edited" in the layer verdict, but still has 100% of its Apollo 11 lines present.

## How much of Apollo 11 is still there

| Craft | Mission | Program | Source | Apollo 11 code lines still present (whole program) | routines with every line (inside routines) | with none |
|---|---|---|---|---|---|---|
| CM | Apollo 12 | Comanche067 | reconstructed from Comanche 055 + flown rope dumps | **99.3%** (39,508 of 39,787) | 1,471 of 1,533 (96.0%) | 1 |
| CM | Apollo 13 | Comanche072 | reconstructed from Comanche 067 + changelogs; checksums match | **99.1%** (39,423 of 39,787) | 1,456 of 1,533 (95.0%) | 1 |
| CM | Apollo 15-17 | Artemis072 | original listing | **81.2%** (32,301 of 39,787) | 768 of 1,533 (50.1%) | 88 |
| CM | Skylab, ASTP | Skylark048 | disassembled flown ropes; labels from Artemis 072 | **68.3%** (27,174 of 39,787) | 666 of 1,533 (43.4%) | 150 |
| LM | Apollo 12 | Luminary116 | original listing | **97.5%** (39,020 of 40,039) | 1,319 of 1,460 (90.3%) | 13 |
| LM | Apollo 13 | Luminary131 | original listing | **97.0%** (38,836 of 40,039) | 1,301 of 1,460 (89.1%) | 11 |
| LM | Apollo 14 | Luminary178 | reconstructed from Luminary 131/210 + Zerlina 56; checksums match | **92.5%** (37,035 of 40,039) | 1,231 of 1,460 (84.3%) | 24 |
| LM | Apollo 15-17 | Luminary210 | original listing | **90.5%** (36,240 of 40,039) | 1,176 of 1,460 (80.5%) | 23 |

## Routine by routine: layer verdicts (share of Apollo 11 code lines inside routines)

| Craft | Mission | Program | unchanged | edited | recoded | renamed copy | weak match | gone | new routines in the later program |
|---|---|---|---|---|---|---|---|---|---|
| CM | Apollo 12 | Comanche067 | 1,458 (90.3%) | 57 (9.1%) | 15 (0.4%) | 0 (0.0%) | 2 (0.2%) | 1 (0.0%) | 5 (75 lines) |
| CM | Apollo 13 | Comanche072 | 1,440 (88.7%) | 66 (10.1%) | 23 (1.0%) | 0 (0.0%) | 2 (0.2%) | 2 (0.0%) | 7 (103 lines) |
| CM | Apollo 15-17 | Artemis072 | 711 (31.0%) | 323 (42.2%) | 311 (15.9%) | 19 (1.6%) | 102 (6.3%) | 67 (2.9%) | 56 (669 lines) |
| CM | Skylab, ASTP | Skylark048 | 610 (24.2%) | 310 (38.1%) | 319 (15.8%) | 21 (2.0%) | 159 (14.1%) | 114 (5.8%) | 67 (1,153 lines) |
| LM | Apollo 12 | Luminary116 | 1,289 (74.6%) | 105 (21.9%) | 36 (1.5%) | 5 (0.4%) | 9 (0.9%) | 16 (0.7%) | 15 (125 lines) |
| LM | Apollo 13 | Luminary131 | 1,264 (69.4%) | 118 (26.5%) | 45 (2.0%) | 5 (0.4%) | 13 (1.2%) | 15 (0.5%) | 15 (124 lines) |
| LM | Apollo 14 | Luminary178 | 1,190 (62.0%) | 142 (28.6%) | 65 (4.4%) | 5 (0.4%) | 30 (3.1%) | 28 (1.5%) | 22 (183 lines) |
| LM | Apollo 15-17 | Luminary210 | 1,129 (56.5%) | 162 (30.7%) | 97 (6.9%) | 6 (0.7%) | 41 (3.4%) | 25 (1.7%) | 24 (213 lines) |

## Layers kept (shared-name pairs; kept of observable)

| Program | code text | body shape | comments | literals | data | wiring | placement |
|---|---|---|---|---|---|---|---|
| Comanche067 (Apollo 12) | 97.9% | 68.9% | 97.3% | 86.6% | 93.5% | 94.1% | 99.0% |
| Comanche072 (Apollo 13) | 97.2% | 68.7% | 96.6% | 86.3% | 93.3% | 94.1% | 98.7% |
| Artemis072 (Apollo 15-17) | 64.0% | 59.3% | 88.2% | 62.6% | 83.7% | 86.3% | 83.3% |
| Skylark048 (Skylab, ASTP) | 59.4% | 56.3% | 88.5% | 59.2% | 81.6% | 86.6% | 80.8% |
| Luminary116 (Apollo 12) | 95.7% | 66.4% | 95.9% | 79.8% | 92.4% | 94.3% | 97.1% |
| Luminary131 (Apollo 13) | 94.9% | 65.8% | 95.8% | 79.8% | 92.2% | 94.1% | 97.0% |
| Luminary178 (Apollo 14) | 92.4% | 65.2% | 95.0% | 79.4% | 91.2% | 93.5% | 95.3% |
| Luminary210 (Apollo 15-17) | 88.8% | 64.8% | 94.2% | 77.6% | 89.9% | 92.8% | 93.3% |

## Where Luminary210 differs most (Apollo 11 files by code lines inside routines not carried over)

| Apollo 11 file | code lines inside routines | still present | not carried over |
|---|---|---|---|
| P20-P25 | 3,176 | 81.9% | 575 |
| LANDING_ANALOG_DISPLAYS | 468 | 11.5% | 414 |
| SERVICER | 1,205 | 66.0% | 410 |
| AOTMARK | 515 | 51.7% | 249 |
| STABLE_ORBIT_-_P38-P39 | 225 | 4.4% | 215 |
| LUNAR_LANDING_GUIDANCE_EQUATIONS | 964 | 80.6% | 187 |
| P51-P53 | 1,627 | 93.7% | 103 |
| ORBITAL_INTEGRATION | 789 | 87.6% | 98 |
| EXTENDED_VERBS | 953 | 91.5% | 81 |
| P70-P71 | 278 | 71.2% | 80 |
| LAMBERT_AIMPOINT_GUIDANCE | 61 | 0.0% | 61 |
| P-AXIS_RCS_AUTOPILOT | 787 | 94.0% | 47 |

Largest Apollo 11 routines with none of their lines in Luminary210:
P31 (LAMBERT_AIMPOINT_GUIDANCE, 56), JUNCTN2 (STABLE_ORBIT_-_P38-P39, 45), SETPOS (SERVICER, 33), PREC/TT (STABLE_ORBIT_-_P38-P39, 25), QUALITY1 (ORBITAL_INTEGRATION, 24), SETPOS1 (SERVICER, 14), DSPLY81 (STABLE_ORBIT_-_P38-P39, 12), INTRPVP (STABLE_ORBIT_-_P38-P39, 12), SETITCTR (ORBITAL_INTEGRATION, 9), P65START (LUNAR_LANDING_GUIDANCE_EQUATIONS, 7), R12LITES (P20-P25, 7), REVN1645 (LAMBERT_AIMPOINT_GUIDANCE, 5)

## Where Artemis072 differs most (Apollo 11 files by code lines inside routines not carried over)

| Apollo 11 file | code lines inside routines | still present | not carried over |
|---|---|---|---|
| P20-P25 | 2,618 | 68.1% | 836 |
| P40-P47 | 1,615 | 54.8% | 730 |
| P51-P53 | 1,356 | 56.9% | 585 |
| TPI_SEARCH | 420 | 7.1% | 390 |
| PINBALL_GAME__BUTTONS_AND_LIGHTS | 2,209 | 82.4% | 389 |
| IMU_CALIBRATION_AND_ALIGNMENT | 1,027 | 77.6% | 230 |
| P34-P35,_P74-P75 | 1,043 | 80.1% | 208 |
| SXTMARK | 311 | 34.4% | 204 |
| STABLE_ORBIT_-_P38-P39 | 218 | 7.8% | 201 |
| EXTENDED_VERBS | 684 | 70.9% | 199 |
| DISPLAY_INTERFACE_ROUTINES | 628 | 76.9% | 145 |
| T4RUPT_PROGRAM | 843 | 83.7% | 137 |

Largest Apollo 11 routines with none of their lines in Artemis072:
CONCAUL (TPI_SEARCH, 83), HACKWLST (TVCSTROKETEST, 40), RECT.1 (P20-P25, 32), CHECKG (IMU_CALIBRATION_AND_ALIGNMENT, 29), QUALITY1 (RTB_OP_CODES, 27), LATAZCHK (IMU_CALIBRATION_AND_ALIGNMENT, 25), TERMP03 (SXTMARK, 21), IMUTEST (IMU_CALIBRATION_AND_ALIGNMENT, 20), PIPACHK (IMU_CALIBRATION_AND_ALIGNMENT, 19), NVSUBSY1 (PINBALL_GAME__BUTTONS_AND_LIGHTS, 19), S52.3 (P51-P53, 18), BIS (TPI_SEARCH, 17)

## How to read the layer table

- **Comments, data and wiring outlast the code text.** By Apollo 15-17, 89% of the LM's same-name routines still pass code text, 94% comments, 90% data and 93% wiring. The routines kept their purpose, variables and callers while their instructions were edited.
- **Body shape is the strictest layer.** It reaches only about 65 to 69% even between near-identical programs. That is because short routines with exactly the same shape as a file-mate count as a tie, not a keep, as in the twin study. Read it across missions, not as an absolute.
- **In the reconstructions** (Comanche 067 and 072, Luminary 178, Skylark 048), the comment and placement layers are inherited by construction.

## Method and caveats

- **Scans:** GitGalaxy main at engine `fbe02c1647` (includes the AGC merge, gitgalaxy#9977), one scan per program, `.agc` files only, run from a folder outside any git repository. For all 15 programs these scans are identical in routines, spans, links and body shapes to the earlier scans at engine `d8f2a8175d`, so the layer verdicts and the inside-routines columns did not move; the whole-program shares are new (definition A).
- **Source:** every program, including Apollo 11, comes from Virtual AGC (github.com/virtualagc/virtualagc, commit `b2608ca`), so all of them are one transcription project at one moment.
  - Since 2026-12-03 every study in this repo uses this source.
- **sfs:** `tools/sfs_pairs.py` with `SFS_ALIGN=1`, at popan `957cce2`, exactly as in `../apollo12/`. Check: on the old baseline it reproduced that study's Comanche 055 to 067 pairs exactly (1,373 pairs, same tiers).
- **Line survival counts lines in order within paired files.** Code that was both moved to another file and reordered can be undercounted. Lines outside any routine span (about 15% of each program) get the file comparison only, not the successor check.
- **Routine boundaries are GalaxyScope's.** When a later program folds a label into its neighbour (e.g. Artemis's POODOO now includes ABORT2), the layer verdict sees a changed routine; line survival does not.
- **Spot checks:** each of these is absent from the later source, as reported:
  - Luminary 210: P31, JUNCTN2 and SETPOS, plus the stable-orbit and Lambert aimpoint files.
  - Artemis 072: CONCAUL and HACKWLST, plus the TPI_SEARCH and TVCSTROKETEST files.

## Rebuild

```
# 1. Source (outside any git repo): <dir>/src_<prog>/<prog>/*.agc for the ten programs, from virtualagc b2608ca; link src_<prog> into this repo
# 2. Scan each program (engine fbe02c1647):
GITGALAXY_DISABLE_GIT_HISTORY=1 PYTHONPATH=<engine> python -c "import sys; sys.argv=['galaxyscope','src_<prog>','--output','<repo>/scan_<prog>']; from gitgalaxy.galaxyscope import main; main()"
# 3. For each lineage A -> B (Comanche055 -> Comanche067, Comanche072, Artemis072, Skylark048; Luminary099 -> Luminary116, 131, 178, 210):
SFS_ALIGN=1 SFS_SRC=<sfs src> python tools/sfs_pairs.py . A B later_missions/sfs_A_to_B.json
SFS_SRC=<sfs src> python -I tools/lineage_layers.py . A B later_missions/sfs_A_to_B.json later_missions
python3 -I tools/line_survival.py . A B later_missions > later_missions/lines_B.json
# 4. Tables and chart
python3 -I tools/later_missions_report.py .
```

**Files:**
- `sfs_A_to_B.json`: the sfs pairs.
- `A_to_B_pairs.csv`: every candidate pair, with its layer scores.
- `A_to_B_routines.csv`: one verdict per Apollo 11 routine.
- `A_to_B_lines.csv`: code lines and lines still present, per Apollo 11 routine.
- `A_to_B_summary.json` and `lines_B.json`: totals.
- `survival.svg`: the chart.
