# Comanche055 vs Luminary099: in which layers are the twin routines twins? (2026-12-02; re-run 2026-12-03)

**Status:** exploratory, not registered. Method follows doom-dna `docs/notes/FUNCTION_IDENTITY_LAYERS.md` (E22), adapted to AGC.
Script: `twin_layers.py` (this folder). Data: Virtual AGC `b2608ca`, per-program GitGalaxy scans at engine `fbe02c1647` (`../scan_*`), sfs pairs `../sfs_Comanche055_to_Luminary099.json` from `tools/sfs_pairs.py` with `SFS_ALIGN=1` (sfs `957cce2`).
Re-run 2026-12-03 on that source; the run before it used an older copy of the source (not Virtual AGC), engine d8f2a8175d and the earlier sfs pairs (1,169) of `tools/sfs_match.py`.
**Line counts:** this study works routine by routine. Its line-based layers (code text, comments, literals) use the lines inside each routine's GalaxyScope span; it gives no whole-program line counts.
Per-pair rows: `twin_layers.csv`; counts: `twin_layers_summary.json`.

## Layers measured
- **code text:** own-name-masked 4-token shingles, comments excluded, Jaccard >= 0.6 (E22 F-2)
- **body shape:** sfs `structure` fingerprint; both routines >= 6 lines; an exact match decides only at >= 12 lines
- **comments:** identifier-masked header + body comments, TF-IDF cosine
- **literals:** numbers in data words (DEC, 2DEC, DEC*, 2DEC*, OCT, 2OCT, OCTAL); yaYUL has no string literals. Corrected 2026-12-02: v1 also counted address offsets such as `TC Q +2`, which scored 1.00 on '+2' (v1 output kept in `../twins_v1_literals_offsets/`)
- **data touched:** non-routine operand symbols (erasable variables, named constants)
- **wiring:** callers + callees conserved through name anchors, >= 3 anchored neighbours (E22's W_N)
- **placement:** same file stem, same previous and next routine

**Name:** the candidate set is the 967 routine names the two programs share (all unique per program), plus 470 renamed pairs proposed by sfs (name-blind; 1,164 sfs pairs in all, 694 of them on a shared name).

**Rules:**
- **Kept:** beats the 99th percentile of 20,000 random cross-program pairs AND beats every same-file decoy.
- **Tie:** a decoy scores equal; the layer agrees but cannot single the partner out.
- Role (behaviour) is not measured. That would need the programs run in an AGC emulator.

## Retention per layer (kept or tie, of pairs where the layer is observable), shared-name pairs

| layer | all 967 | system files (642) | mission/guidance (325) |
|---|---|---|---|
| wiring | 95% (564/593) | 97% (389/401) | 91% (175/192) |
| data touched | 91% (838/920) | 97% (592/613) | 80% (246/307) |
| comments | 90% (772/860) | 96% (559/580) | 76% (213/280) |
| placement | 85% (820/967) | 96% (616/642) | 63% (204/325) |
| body shape | 83% (552/666) | 91% (375/414) | 70% (177/252) |
| code text | 76% (711/933) | 88% (544/618) | 53% (167/315) |
| literals (data-word constants) | 73% (161/221) | 88% (98/112) | 58% (63/109) |

| kind | all | system | mission/guidance |
|---|---|---|---|
| full twin | 690 (71%) | 529 (82%) | 161 (50%) |
| edited twin | 70 (7%) | 30 (5%) | 40 (12%) |
| annotated namesake | 106 (11%) | 52 (8%) | 54 (17%) |
| rewired/re-coded namesake | 56 (6%) | 18 (3%) | 38 (12%) |
| namesake (name only) | 45 (5%) | 13 (2%) | 32 (10%) |

"System files" = executive, waitlist, interpreter, PINBALL, restarts, alarms, interrupts, telemetry, extended verbs, IMU mode switching (22 files, matched by normalised file name, so Virtual AGC's `PINBALL_GAME__BUTTONS_AND_LIGHTS` with two underscores counts; the run stops if a listed file is missing). Everything else = mission/guidance.

## What it says
1. **The twins really are twins:**
   - 71% of shared-name routines are full twins: name kept plus code text and/or body shape, with neither contradicting.
   - In the system files the share is 82%; in the mission and guidance code it is 50%.
2. **Stability order:** wiring > data touched > comments > placement > body shape > code text > literals (literals measurable for only 221 pairs). On the older copy placement ranked below body shape (80%): that copy spelled some files differently in the two programs (`AGC_BLOCK_TWO_SELF-CHECK` / `_SELF_CHECK`, `P30-P37` / `P30_P37`), which broke the same-file test; Virtual AGC spells them alike.
   - **Same as DOOM:** comments outlive code text. Nothing forces a comment to change, so the teams carried the comment across as the spec.
   - **Unlike DOOM:** body shape outlives code text. Here, small edits (a renamed variable, a different erasable cell) change text but not shape.
   - **Wiring is the most stable layer:** where a routine's neighbours exist in both programs, 95% of its call links are conserved.
3. **Annotated namesakes (106; 17% of the mission code):** same name and comments, code rewritten underneath. Examples:
   - **TRNSPSPD (transpose a matrix on the pushdown list):** Comanche does it in interpretive code (`DLOAD`/`STODL`); Luminary rewrote it in basic machine code (`EXIT`, `INDEX FIXLOC`, `DXCH`). Same comment in both.
   - **KEPLERN and LAMBERT:** the CONIC `STCALL` vs `STORE`/`GOTO` style difference.
   - **ALARM and VARALARM, the display-interface routines.**
4. **Name-only namesakes (45, mostly mission code), real source differences:**
   - **ENEMA:** Luminary added an entry point (`GOPROG2`) three lines in, so its ENEMA really is 3 lines against Comanche's 78. Comanche's also checks TVC.
5. **Renamed twins the name key misses** (sfs pairs whose names differ but whose code text or shape agree, 41). Examples:
   - `R60CSM` ↔ `R60LEM`: the same attitude-maneuver routine, renamed per vehicle; 5 layers kept (body shape, comments, data, wiring, placement).
   - `R62DISP` ↔ `R62FLASH`, `P40BLNKR` ↔ `P41BLANK`, `ENDMANU` ↔ `GOODMANU`.
   - **To check:** `GENSCR` ↔ `DDV/BDDV` (INTERPRETER, code text 0.74) may be the same code with its routine boundary at a different label in each program, which comes from the routine contract, not a source change.
6. **Wrong sfs guesses go uncorroborated:** of the 470 renamed sfs pairs, 382 (81%) keep no layer at all. This matches the ~15% of sfs pairs that are wrong by name. The layer profile separates sfs's real finds from its wrong guesses.

## Limits
- Two programs from one lab; the layers co-vary (E19), so a profile is evidence, not independent votes.
- Name pairs use unique shared names. Renamed counterparts outside sfs's 1,164 matches are not looked for.
- The data layer is coarse (operand symbols) and literals are rare (data words only); the comment window takes up to 40 header lines above the label.
- "System files" is a hand list (in `twin_layers.py`).
