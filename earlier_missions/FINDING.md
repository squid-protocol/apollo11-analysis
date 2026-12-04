# How much of Apollo 11's code was already written by Apollo 8, 9 and 10? (2026-12-03; re-run on engine fbe02c1647 and code-line definition A)

**Status:** exploratory, not registered. The backward half of `../later_missions/` (same tools, same engine, same transcription). Together they trace Apollo 11's code from Apollo 8 to Skylab.

![Share of Apollo 11's code lines present in each mission's program](lineage.svg)

## The answer

**Code lines** are definition A (`tools/code_lines.py`): every source line that is not blank and not only a comment, over the whole program (every `.agc` file except Virtual AGC's `HeaderTemplate`, `MAIN` and `CONTRACT_AND_APPROVALS`): Comanche 055 39,787, Luminary 099 40,039. Routine-level columns and the per-file tables count code lines inside routines only (CM 33,418, LM 33,967) and say so.

- **Most of Apollo 11 was already written.** Apollo 8's command module program (Colossus 237, December 1968) already holds **91%** of Apollo 11's command module code lines. Apollo 10's lunar module program (Luminary 069, May 1969) holds **93%** of Apollo 11's lunar module code lines.
- **The last 7-9% is what made the landing mission.**
  - **Lunar module:** what was new between Apollo 10 and 11 is mostly the landing:
    - `LUNAR_LANDING_GUIDANCE_EQUATIONS`: 340 new lines, 35% of the file's code lines inside routines.
    - `TRIM_GIMBAL_CONTROL_SYSTEM`, `R31` and `POWERED_FLIGHT_SUBROUTINES`.
    - `FLESHPOT` (108 lines), absent from Luminary 069.
  - **Command module:** what was new after Apollo 8 and 9 is mostly rendezvous and engine control:
    - The CSI/CDH programs P32-P33 (P72-P73 when the command module is the active vehicle) are almost entirely new. Colossus has no such file, though its alarm table already names a P32 alarm.
    - The TVC autopilot (`TVCDAPS`, including the 146-line `PRECOMP`) and `TVCINITIALIZE` are about half new.
- **Apollo 10's command module was nearly Apollo 11's.** Comanche 045 holds 99.3%. But it is a reconstruction from Comanche 044/055, so its names and comments are inherited by construction; only its code, confirmed by bank checksums, is evidence.
- **Apollo 9's lunar module program is a different branch.** Sundance holds 77%. Its source is a best-effort reconstruction whose checksums are *not* confirmed, so treat that point as rough.
- **Across the whole programme**, the curve is flat in the middle and slopes at the edges. Apollo 11's code was about 91% written by Apollo 8 and about 90% still flying on Apollo 15-17 (lunar module, 90.5%). The command module dropped to 81% on the J missions and 68% on Skylab.

## Read this first: where each program's source comes from

| Mission | CM program | LM program |
|---|---|---|
| Apollo 8 | Colossus 237: original listing; files typed from Colossus 249, then corrected against the Colossus 237 scans | (no LM) |
| Apollo 9 | Colossus 249: original listing; first files typed from Luminary 131 files, then corrected | Sundance 306: **reconstruction attempt** from the mixed-revision SundanceXXX + features from Luminary 69 (memos, checklists, GSOPs); **checksums not confirmed** |
| Apollo 10 | Comanche 045: **reconstructed** from Comanche 044 (itself from 055); checksums match NASA drawing 2021153D | Luminary 069: original listing; files typed from Luminary 99, then corrected against the scans (comment-proofed) |

The same caveat as in `../later_missions/` applies to the original listings. Because the transcribers started from a neighbour's files, a missed difference would survive as a shared line, so the figures are **upper bounds of what the printouts show**. **Checked since:** our code-line counts agree with MIT's own 1972 per-release change counts (Rankin's thesis) to within 1.19-1.68x (0.97-1.37x counting lines inside routines only), so the inflation of the code figures is small (`../rankin_check/`). Sundance is the exception.

## Reading the measures backwards

The tools are the same as in `../later_missions/FINDING.md`, which explains them. Apollo 11 stays program A, so every number is a share of Apollo 11's code. The direction of reading flips:
- **"already present":** the line is in the earlier program.
- **"gone":** the routine is *not yet* in the earlier program, i.e. **new by Apollo 11**.
- **"routines in the earlier program that Apollo 11 dropped":** what the later-missions tables call "new routines".

## How much of Apollo 11 already existed

| Craft | Mission | Program | Source | Apollo 11 code lines already present (whole program) | routines with every line (inside routines) | with none |
|---|---|---|---|---|---|---|
| CM | Apollo 8 | Colossus237 | original listing (typed from Colossus 249 files, then checked against scans) | **91.3%** (36,335 of 39,787) | 1,267 of 1,533 (82.6%) | 38 |
| CM | Apollo 9 | Colossus249 | original listing | **91.9%** (36,581 of 39,787) | 1,305 of 1,533 (85.1%) | 36 |
| CM | Apollo 10 | Comanche045 | reconstructed from Comanche 044/055; checksums match drawing 2021153D | **99.3%** (39,492 of 39,787) | 1,511 of 1,533 (98.6%) | 0 |
| LM | Apollo 9 | Sundance306ish | reconstruction attempt from SundanceXXX + Luminary 69; not checksum-confirmed | **77.1%** (30,869 of 40,039) | 941 of 1,460 (64.5%) | 54 |
| LM | Apollo 10 | Luminary069 | original listing (typed from Luminary 99 files, then checked against scans) | **93.2%** (37,301 of 40,039) | 1,244 of 1,460 (85.2%) | 12 |

## Routine by routine: layer verdicts (share of Apollo 11 code lines inside routines)

| Craft | Mission | Program | unchanged | edited | recoded | renamed copy | weak match | gone | routines in the earlier program that Apollo 11 dropped |
|---|---|---|---|---|---|---|---|---|---|
| CM | Apollo 8 | Colossus237 | 1,243 (63.4%) | 159 (25.9%) | 54 (3.9%) | 6 (0.5%) | 33 (2.9%) | 38 (3.4%) | 10 (494 lines) |
| CM | Apollo 9 | Colossus249 | 1,277 (70.8%) | 128 (18.1%) | 52 (4.6%) | 7 (0.8%) | 28 (2.0%) | 41 (3.8%) | 12 (585 lines) |
| CM | Apollo 10 | Comanche045 | 1,508 (95.7%) | 22 (4.2%) | 2 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (0.1%) | 1 (5 lines) |
| LM | Apollo 9 | Sundance306ish | 888 (34.1%) | 234 (36.9%) | 164 (16.0%) | 16 (1.1%) | 96 (8.2%) | 62 (3.8%) | 24 (225 lines) |
| LM | Apollo 10 | Luminary069 | 1,213 (63.2%) | 152 (29.2%) | 53 (4.8%) | 8 (0.7%) | 14 (1.1%) | 20 (1.1%) | 11 (189 lines) |

## Layers kept (shared-name pairs; kept of observable)

| Program | code text | body shape | comments | literals | data | wiring | placement |
|---|---|---|---|---|---|---|---|
| Colossus237 (Apollo 8) | 92.9% | 66.2% | 94.8% | 86.6% | 92.3% | 93.2% | 98.0% |
| Colossus249 (Apollo 9) | 93.6% | 65.2% | 94.6% | 87.2% | 92.3% | 93.2% | 97.8% |
| Comanche045 (Apollo 10) | 99.7% | 66.7% | 95.9% | 91.5% | 93.8% | 94.6% | 99.8% |
| Sundance306ish (Apollo 9) | 79.2% | 58.8% | 93.2% | 71.5% | 87.7% | 91.1% | 91.6% |
| Luminary069 (Apollo 10) | 93.7% | 65.4% | 94.9% | 82.5% | 91.4% | 93.4% | 96.7% |

## Where Luminary069 lacked most (Apollo 11 files by code lines inside routines not yet present)

| Apollo 11 file | code lines inside routines | already present | new by Apollo 11 |
|---|---|---|---|
| LUNAR_LANDING_GUIDANCE_EQUATIONS | 964 | 64.7% | 340 |
| P20-P25 | 3,176 | 91.0% | 286 |
| P40-P47 | 896 | 76.8% | 208 |
| P51-P53 | 1,627 | 89.9% | 164 |
| TRIM_GIMBAL_CONTROL_SYSTEM | 379 | 65.4% | 131 |
| R31 | 203 | 39.4% | 123 |
| POWERED_FLIGHT_SUBROUTINES | 262 | 56.5% | 114 |
| ORBITAL_INTEGRATION | 789 | 88.7% | 89 |
| AOSTASK_AND_AOSJOB | 720 | 88.5% | 83 |
| SERVICER | 1,205 | 93.1% | 83 |
| GROUND_TRACKING_DETERMINATION_PROGRAM_-_P21 | 109 | 34.9% | 71 |
| BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE | 680 | 90.0% | 68 |

Largest Apollo 11 routines with none of their lines in Luminary069 (new by Apollo 11):
FLESHPOT (POWERED_FLIGHT_SUBROUTINES, 108), R21LEM7 (P20-P25, 31), QUALITY1 (ORBITAL_INTEGRATION, 24), RRNBMPAC (LEM_GEOMETRY, 14), FLAGS (ALARM_AND_ABORT, 10), SETITCTR (ORBITAL_INTEGRATION, 9), VECPNT1 (R60,R62, 6), P66VERTA (LUNAR_LANDING_GUIDANCE_EQUATIONS, 5), CLOCPLAY (DISPLAY_INTERFACE_ROUTINES, 3), 1406ALM (LUNAR_LANDING_GUIDANCE_EQUATIONS, 3), R21LEM13 (P20-P25, 3), 1406POO (LUNAR_LANDING_GUIDANCE_EQUATIONS, 1)

## Where Colossus249 lacked most (Apollo 11 files by code lines inside routines not yet present)

| Apollo 11 file | code lines inside routines | already present | new by Apollo 11 |
|---|---|---|---|
| P32-P33,_P72-P73 | 851 | 2.2% | 832 |
| TVCDAPS | 481 | 43.2% | 273 |
| P20-P25 | 2,618 | 90.3% | 254 |
| FRESH_START_AND_RESTART | 729 | 83.3% | 122 |
| P11 | 527 | 80.5% | 103 |
| TVCINITIALIZE | 217 | 52.5% | 103 |
| P37,P70 | 1,259 | 92.1% | 100 |
| P51-P53 | 1,356 | 93.1% | 94 |
| ORBITAL_INTEGRATION | 744 | 88.4% | 86 |
| P34-P35,_P74-P75 | 1,043 | 92.8% | 75 |
| INTEGRATION_INITIALIZATION | 664 | 88.9% | 74 |
| GROUND_TRACKING_DETERMINATION_PROGRAM_-_P21 | 100 | 38.0% | 62 |

Largest Apollo 11 routines with none of their lines in Colossus249 (new by Apollo 11):
PRECOMP (TVCDAPS, 146), CSINEXT3 (P32-P33,_P72-P73, 104), K2. (P32-P33,_P72-P73, 57), VAC5STOR (FRESH_START_AND_RESTART, 53), CSINEXT2 (P32-P33,_P72-P73, 48), P33/P73C (P32-P33,_P72-P73, 40), ADVANCE (P32-P33,_P72-P73, 28), QUALITY1 (RTB_OP_CODES, 27), S22DSPP (P20-P25, 24), CSI/B2 (P32-P33,_P72-P73, 23), DISDVLVC (P32-P33,_P72-P73, 16), S32/33.1 (P32-P33,_P72-P73, 16)

## Where Colossus237 lacked most (Apollo 11 files by code lines inside routines not yet present)

| Apollo 11 file | code lines inside routines | already present | new by Apollo 11 |
|---|---|---|---|
| P32-P33,_P72-P73 | 851 | 1.5% | 838 |
| TVCDAPS | 481 | 42.8% | 275 |
| P20-P25 | 2,618 | 90.3% | 255 |
| FRESH_START_AND_RESTART | 729 | 80.1% | 145 |
| P37,P70 | 1,259 | 90.2% | 123 |
| P11 | 527 | 80.5% | 103 |
| P51-P53 | 1,356 | 92.8% | 98 |
| TVCINITIALIZE | 217 | 55.3% | 97 |
| ORBITAL_INTEGRATION | 744 | 88.4% | 86 |
| INTEGRATION_INITIALIZATION | 664 | 88.7% | 75 |
| P34-P35,_P74-P75 | 1,043 | 92.8% | 75 |
| GROUND_TRACKING_DETERMINATION_PROGRAM_-_P21 | 100 | 38.0% | 62 |

Largest Apollo 11 routines with none of their lines in Colossus237 (new by Apollo 11):
PRECOMP (TVCDAPS, 146), CSINEXT3 (P32-P33,_P72-P73, 104), K2. (P32-P33,_P72-P73, 57), VAC5STOR (FRESH_START_AND_RESTART, 53), CSINEXT2 (P32-P33,_P72-P73, 48), P33/P73C (P32-P33,_P72-P73, 40), NEWZCMP1 (MEASUREMENT_INCORPORATION, 32), CSI/B (P32-P33,_P72-P73, 32), ADVANCE (P32-P33,_P72-P73, 28), QUALITY1 (RTB_OP_CODES, 27), S22DSPP (P20-P25, 24), CSI/B2 (P32-P33,_P72-P73, 23)

## Checks

- **Spot checks:** each of these is absent from the earlier source, as reported:
  - Colossus 249 has no P32/P33 file, and `CSINEXT3`, `PRECOMP` and `ADVANCE` appear in neither Colossus listing.
  - `FLESHPOT` is absent from Luminary 069.
- **Scans:** all five scans completed without errors. Engine `fbe02c1647` (scans identical in routines, spans, links and body shapes to the earlier `d8f2a8175d` scans), sfs popan `957cce2`, source Virtual AGC `b2608ca`. All the same as `../later_missions/`.

## Rebuild

The steps are as in `../later_missions/FINDING.md`, with these lineages: Comanche055 -> Colossus237, Colossus249, Comanche045; Luminary099 -> Sundance306ish, Luminary069. Write the outputs to `earlier_missions/`, then run `python3 -I tools/earlier_missions_report.py .`, which also draws `lineage.svg` from both folders.
