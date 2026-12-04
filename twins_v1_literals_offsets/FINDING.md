# Comanche055 vs Luminary099: in which layers are the twin routines twins? (2026-12-02)

> **Archived run, not re-run.** This is the first twin-layer run (literals layer counted address offsets), on an older copy of the Apollo 11 source (not Virtual AGC) at engine d8f2a8175d. Its numbers are superseded by `../twins/FINDING.md` (Virtual AGC `b2608ca`, engine `fbe02c1647`, re-run 2026-12-03). It gives no whole-program line counts.

**Status:** exploratory, not registered. Method follows doom-dna `docs/notes/FUNCTION_IDENTITY_LAYERS.md` (E22), adapted to AGC.
Script: `twin_layers.py` (this folder). Data: per-program GitGalaxy scans at engine d8f2a8175d (`../scan_*`), sfs pairs `../sfs_Comanche055_to_Luminary099.json`.
Per-pair rows: `twin_layers.csv`; counts: `twin_layers_summary.json`.

## Layers measured
- **code text:** own-name-masked 4-token shingles, comments excluded, Jaccard >= 0.6 (E22 F-2)
- **body shape:** sfs `structure` fingerprint; both routines >= 6 lines; an exact match decides only at >= 12 lines
- **comments:** identifier-masked header + body comments, TF-IDF cosine
- **literals:** numeric constants; yaYUL has no string literals, so constants are the literal layer
- **data touched:** non-routine operand symbols (erasable variables, named constants)
- **wiring:** callers + callees conserved through name anchors, >= 3 anchored neighbours (E22's W_N)
- **placement:** same file stem, same previous and next routine

**Name:** the candidate set is the 967 routine names the two programs share (all unique per program), plus 475 renamed pairs proposed by sfs (name-blind).

**Rules:**
- **Kept:** beats the 99th percentile of 20,000 random cross-program pairs AND beats every same-file decoy.
- **Tie:** a decoy scores equal; the layer agrees but cannot single the partner out.
- Role (behaviour) is not measured. That would need the programs run in an AGC emulator.

## Retention per layer (kept or tie, of pairs where the layer is observable), shared-name pairs

| layer | all 967 | system files (642) | mission/guidance (325) |
|---|---|---|---|
| wiring | 95% (564/593) | 97% (389/401) | 91% (175/192) |
| data touched | 91% (839/920) | 97% (593/613) | 80% (246/307) |
| comments | 89% (766/860) | 96% (556/580) | 75% (210/280) |
| body shape | 83% (554/665) | 91% (377/413) | 70% (177/252) |
| placement | 80% (777/967) | 90% (581/642) | 60% (196/325) |
| literals (constants) | 79% (467/593) | 90% (350/391) | 58% (117/202) |
| code text | 76% (711/933) | 88% (542/618) | 54% (169/315) |

| kind | all | system | mission/guidance |
|---|---|---|---|
| full twin | 691 (71%) | 528 (82%) | 163 (50%) |
| edited twin | 70 (7%) | 30 (5%) | 40 (12%) |
| annotated namesake | 104 (11%) | 51 (8%) | 53 (16%) |
| rewired/re-coded namesake | 55 (6%) | 19 (3%) | 36 (11%) |
| namesake (name only) | 47 (5%) | 14 (2%) | 33 (10%) |

"System files" = executive, waitlist, interpreter, PINBALL, restarts, alarms, interrupts, telemetry, extended verbs, IMU mode switching. Everything else = mission/guidance.

## What it says
1. **The twins really are twins:**
   - 71% of shared-name routines are full twins: name kept plus code text and/or body shape, with neither contradicting.
   - In the system files the share is 82%; in the mission and guidance code it is 50%.
2. **Stability order:** wiring > data touched > comments > body shape > placement / literals > code text.
   - **Same as DOOM:** comments outlive code text. Nothing forces a comment to change, so the teams carried the comment across as the spec.
   - **Unlike DOOM:** body shape outlives code text. Here, small edits (a renamed variable, a different erasable cell) change text but not shape.
   - **Wiring is the most stable layer:** where a routine's neighbours exist in both programs, 95% of its call links are conserved.
3. **Annotated namesakes (104; 16% of the mission code):** same name and comments, code rewritten underneath. Examples:
   - **TRNSPSPD (transpose a matrix on the pushdown list):** Comanche does it in interpretive code (`DLOAD`/`STODL`); Luminary rewrote it in basic machine code (`EXIT`, `INDEX FIXLOC`, `DXCH`). Same comment in both.
   - **KEPLERN and LAMBERT:** the CONIC `STCALL` vs `STORE`/`GOTO` style difference.
   - **ALARM and VARALARM, the display-interface routines.**
4. **Name-only namesakes (47, mostly mission code), real source differences:**
   - **ENEMA:** Luminary added an entry point (`GOPROG2`) three lines in, so its ENEMA really is 3 lines against Comanche's 78. Comanche's also checks TVC.
5. **Renamed twins the name key misses** (sfs pairs whose names differ but whose code text or shape agree, 50). Examples:
   - `R60CSM` ↔ `R60LEM`: the same attitude-maneuver routine, renamed per vehicle; 6 layers kept.
   - `R62DISP` ↔ `R62FLASH`, `P40BLNKR` ↔ `P41BLANK`, `ENDMANU` ↔ `GOODMANU`.
   - **To check:** `GENSCR` ↔ `DDV/BDDV` (INTERPRETER, code text 0.74) may be the same code with its routine boundary at a different label in each program, which comes from the routine contract, not a source change.
6. **Wrong sfs guesses go uncorroborated:** of the 475 renamed sfs pairs, 383 (81%) keep no layer at all. This matches the ~15% of sfs pairs that are wrong by name. The layer profile separates sfs's real finds from its wrong guesses.

## Limits
- Two programs from one lab; the layers co-vary (E19), so a profile is evidence, not independent votes.
- Name pairs use unique shared names. Renamed counterparts outside sfs's 1,169 matches are not looked for.
- Literal/data layers are coarse (operand symbols); the comment window takes up to 40 header lines above the label.
- "System files" is a hand list.
