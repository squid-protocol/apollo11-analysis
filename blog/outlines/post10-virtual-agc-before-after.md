# Post 10 ("Two Spacecraft, One Program"): every number, mirror vs Virtual AGC (2026-12-03)

**What this is.** `article.md` (sym-blog10, branch blog-10-people) and `twins/FINDING.md` were measured on the
chrislgarry/Apollo-11 mirror with engine d8f2a8175d and the unreproducible local-edit sfs pairs. This folder re-runs
the same pipeline on the series' source: Virtual AGC `b2608ca`, scans at GitGalaxy main `fbe02c1647`
(`../rescan-fbe02c/`), sfs pairs from `tools/sfs_pairs.py` with `SFS_ALIGN=1`. Nothing in the article, any FINDING.md
or any blog draft was edited.

**Short version.** The headline numbers survive: 967 shared names, 48% names, 1,861 shared links, 81% of links,
71% full twins, PINBALL 242 vs 243, STCALL 254 vs 207. What changes:
1. **Two of the eleven "renamed file" counterparts are not renamed in Virtual AGC.** `RTB_OP_CODES` and
   `INTERPRETIVE_CONSTANTS` have the same name in both programs there. The "transcription spelling RT8 vs RTB" claim
   and caveat are false on this source. Eleven counterparts become nine; 32/37 unpaired files become 29/36.
2. **Placement layer: 80% -> 85%** (system 90% -> 96%, mission 60% -> 63%). The mirror spelled the same file
   differently in the two programs (`AGC_BLOCK_TWO_SELF-CHECK` vs `_SELF_CHECK`, `P30-P37` vs `P30_P37`, ...); Virtual
   AGC does not. This moves the layer's rank: placement (85%) now sits above body shape (83%).
3. **Link-length table:** Comanche-on-Luminary random pinning 0.378 -> 0.362 (ratio 0.33 -> 0.35); by name 0.443 ->
   0.413 (ratio 0.25 -> 0.28). Range in the text "0.24 to 0.35" becomes "0.25 to 0.35"; z "24 to 42" becomes "24 to 40".
4. **Renamed twins the name key misses: 50 -> 41.** Same examples survive (R60CSM/R60LEM etc.).
5. **Line citations in "Leaving the Moon" all move** (+6 to +9 lines), and two file names change (BURN, BABY, BURN).
   The COMFAIL listing quoted in the article differs in 3 lines from the Virtual AGC text.

A tool trap found on the way: `twin_layers.py`'s hand list of "system files" spells PINBALL as
`PINBALL_GAME_BUTTONS_AND_LIGHTS`; Virtual AGC spells it `PINBALL_GAME__BUTTONS_AND_LIGHTS` (two underscores). Run
unchanged, it silently moves 235 PINBALL pairs into "mission" (system 642 -> 407, system full twins 82% -> 77%).
All system/mission numbers below use the list plus the Virtual AGC spelling (`_tools/twin_groups.py`, re-run on the
published CSV it reproduces the published table exactly).

## Checks that the comparison is fair

- **Per-program merge = combined scan.** `sym_files.py` was written for one combined scan (scan23). Merging the two
  per-program mirror scans (`_tools/combine_dbs.py`) gives byte-identical output to scan23, so the Virtual AGC run
  through the same merge is comparable.
- **sfs source.** sfs at popan `957cce2` (exported to `_sfs_957cce2/`). With it, `twin_layers.py` on the mirror scans and
  the published sfs files reproduces the published `twin_layers.csv` byte for byte. So every twin change below is
  source + sfs pairs, not the sfs library.
- **sfs pairs.** `sym-later/`'s Apollo 11 sfs files are the published mirror files (same md5 as sym-blog10), so they
  were regenerated. The new pairs equal `sym-blog10/shared_code/sfs_*` (Virtual AGC, d8f2a8175d) pair for pair: the
  method is deterministic and the engine change is a no-op.
- **shared_code.** Re-running `lineage_layers.py` + `line_survival.py` on the fbe02c scans reproduces the published
  `shared_code/*_lines.csv` and `*_routines.csv` byte for byte (18,093 of 33,418; 18,354 of 33,967).

## Number by number

`A` = article.md, `F` = twins/FINDING.md (line numbers in sym-blog10 at 339350b). "Same" = no change.

### Headline and shared skeleton (`sym_files.py` on `combined_vagc.db`, output `sym_files.txt`)

| Where | Number | Published (mirror) | Virtual AGC | Note |
|---|---|---|---|---|
| A:8, A:85 | links between shared routines identical | 81% | 81% (0.81) | same |
| A:85 | identical links / only C / only L | 1,861 / 209 / 225 | 1,861 / 209 / 227 | L-only +2 |
| A:79 | routines C / L | 1,532 / 1,463 | 1,533 / 1,460 | |
| A:80 | lines inside routines C / L | 38,575 / 39,220 | 38,579 / 39,301 | GalaxyScope loc |
| A:81 | call and jump links C / L | 3,868 / 3,964 | 3,869 / 3,960 | |
| A:82 | source files C / L | 85 / 89 | 85 / 92 | Virtual AGC Luminary adds `CONTRACT_AND_APPROVALS.agc`, `HeaderTemplate.agc` and has `GENERAL_LAMBERT_...` as `LAMBERT_AIMPOINT_GUIDANCE`. Under definition A's exclusions: 83 / 89 |
| A:84, A:271, F:16 | shared routine names | 967 | 967 | same |
| A:382 | names shared overall | 48% | 48% (0.48; 967 of 2,026) | same |
| A:382 | names shared in system files | 94-100% | 94-100% | same |
| A:23, A:86 | PINBALL routines | 242 vs 243 | 242 vs 243 | same |
| A:86 | PINBALL lines | 2,387 vs 2,385 | 2,390 vs 2,385 | C +3 |
| A:86, A:361 | PINBALL links to other files | 15 in each | 15 in each (8 out, 9 in, 15 either) | same; `_tools/facts.py` |
| A:87 | identical routine for routine (EXECUTIVE, self-check, restarts, stable orbit, TFF, lat/long) | 100% names | 100% names | same; also 100%: DOWN-TELEMETRY, GROUND_TRACKING (P21), INFLIGHT_ALIGNMENT, P76, PINBALL_NOUN_TABLES, PLANETARY_INERTIAL_ORIENTATION, SINGLE_PRECISION |
| A:87 | WAITLIST, INTERPRETER, IMU mode switching | 94-96% | 94%, 94%, 96% | same |
| A:89 | Figure 4: files with routines in both | 47 | 48 | `RTB_OP_CODES` now pairs by name. 19 files at >= 90% (same). Chart data: `figures/4_file_overlap_chart.json` (`chart_gen.py`); the PNG itself is not made by any repo tool, so it was not re-rendered |
| A:89 | Figure 4 caption | "scan23 of chrislgarry/Apollo-11, engine d8f2a8175d" | Virtual AGC b2608ca, engine fbe02c1647 | caption must change |
| Fig 4 rows | per-file rows that moved | T4RUPT L 29 routines / 824 lines, 0.45; KALCMANU C 12 / 202, 0.38 | T4RUPT L 26 / 913, 0.47; KALCMANU C 13 / 197, 0.36 | all other rows: loc changes of 1-7 lines, same share. Full diff in `sym_files.txt` |

### Renamed files (`_tools/pair_files_vagc.py` -> `file_pairs.json`)

`tools/pair_files.py` cannot run on Virtual AGC: its hard-coded counterpart list names `INTERPRETIVE_CONSTANT`
(KeyError). The copy drops the two pairs that now share a name and spells `IMU_PERFORMANCE_TESTS_2`.

| Where | Number | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:97 | files without a same-name partner C / L | 32 / 37 | 29 / 36 (35 without HeaderTemplate) | same-name pairs 53 -> 56 |
| A:97, A:381 | counterparts found | eleven | nine | INTERPRETIVE_CONSTANTS and RTB_OP_CODES are same-name pairs now |
| A:101 | P32-P33,P72-P73 / P32-P35,P72-P75: code, names | 0.64, 0.66 | 0.63, 0.66 | |
| A:102 | INTERPRETIVE_CONSTANTS / _CONSTANT | renamed, 0.59 | **same name in both**; code 0.74 (0.85 contained) | row leaves the table |
| A:103 | RT8_OP_CODES / RTB_OP_CODES | transcription spelling, 0.58 (97%), 0.56 | **both `RTB_OP_CODES`**; 0.58 (97%), 0.56 | row leaves the table |
| A:104-110 | ANGLFIND, STAR_TABLES, IMU split, S-band, geometry, SERVICER, SXTMARK | as published | same values | IMU file is `IMU_PERFORMANCE_TESTS_2` (article spells `TEST_2`) |
| A:112 | "Four files renamed with code intact, two more reorganised" | 4 + 2 | 2 + 2 | |
| A:114 | still unpaired after pairing C / L | 22 / 26 | 21 / 26 (+ HeaderTemplate) | C loses CONTRACT_AND_APPROVALS (Virtual AGC LM has it too) |
| A:114 | RCS DAP vs DAPIDLER code | 0.06 | 0.06 (only reciprocal-best left among unpaired) | same |

### Where the symmetry breaks (`sym_files.txt`, `file_pairs.json`, `_tools/facts.py`, grep)

| Where | Number | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:122 | P20-P25 labels shared | 2% | 2% (0.02; 85 vs 146 routines) | same |
| A:123 | POWERED_FLIGHT_SUBROUTINES "same source" | 83% | 83% (4-token shingle containment) | the mirror gives 0.81 by the same measure, so the published 83% has no traceable producer on the mirror; on Virtual AGC it is `file_pairs.json` code_containment. Line survival gives 81% (C->L) |
| A:123 | `CDU*NBSM`, `CDU*SMNB`, `TRG*SMNB` routines only in Luminary | yes | yes (4, 3, 2 callers) | same |
| A:129 | GIMBAL_LOCK_AVOIDANCE name share | 0% | 0% | same; code identical between sources |
| A:130, A:369 | CONIC routines C vs L | +6 (19 vs 13) | +6 (19 vs 13) | same |
| A:130 | STCALL C / L | 254 / 207 | 254 / 207 | same. Producer = lines containing "STCALL" anywhere, comments included; as an instruction it is 246 / 200 (CONIC 12 / 1, not 13 / 2) on both sources |
| A:184 | CONIC STCALL C / L | 13 / 2 | 13 / 2 | same (same comment caveat) |
| A:184 | "11 places" STCALL vs STORE+GOTO | 11 | not recomputed | CONIC code lines are identical between sources (0 normalised diffs), so it cannot have moved |

### Leaving the Moon (code text compared mirror vs Virtual AGC with `norm()` from line_survival.py)

| Where | Number | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:190 | P70 + P71 lines / instructions | 439 / 319 | 439 / 319 | same (file `P70-P71.agc`) |
| A:190 | LETABORT citation | `THE_LUNAR_LANDING.agc:297-299` | `THE_LUNAR_LANDING.agc:303-305` | |
| A:196 | ascent failure handling | `ASCENT_GUIDANCE.agc:364-365`, 2 lines | `ASCENT_GUIDANCE.agc:371-372`, 2 lines | |
| A:197 | DVMON size | ~41 instructions | unchanged | SERVICER code identical (DVMON label at line 271, was 262) |
| A:197 | DVMON armed | `P12.agc:55` | `P12.agc:62` | |
| A:198 | COMFAIL | `BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc:595-645`, 44 instructions | `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:604-654`, 44 instructions | file name changes |
| A:205-255 | COMFAIL listing | as quoted | 3 text differences | line 216 the mirror has a stray leading space before `TS DISPDEX`; line 240 comment is `# KILL ZOOM, IN CASE IT'S STILL TO COME` (comma); line 246 is `## Page 743` (Virtual AGC marks page numbers with `##`) |
| A:261 | Verb 97 | `ASSEMBLY_AND_OPERATION_INFORMATION.agc:267` | `...:276` | text same |

### Twin layers (`twin_layers.py` -> `twins/`, regrouped with `_tools/twin_groups.py` -> `twins/twin_groups_fixed.json`)

Kept or tie, of pairs where the layer is observable; all / system (642) / mission (325) as in the article.

| Where | Layer | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:285, F:27 | wiring | 95 / 97 / 91 (564/593) | 95 / 97 / 91 (564/593) | same |
| A:286, F:28 | data touched | 91 / 97 / 80 (839/920) | 91 / 97 / 80 (838/920) | |
| A:287, F:29 | comments | 89 / 96 / 75 (766/860) | **90** / 96 / **76** (772/860) | |
| A:288, F:30 | body shape | 83 / 91 / 70 (554/665) | 83 / 91 / 70 (552/666) | random cutoff 0.78 -> 0.798 |
| A:289, F:31 | placement | 80 / 90 / 60 (777/967) | **85 / 96 / 63** (820/967) | file names agree more on Virtual AGC (see top) |
| A:290, F:33 | code text | 76 / 88 / 54 (711/933) | 76 / 88 / **53** (711/933) | |
| A:291, F:32 | literals | 73 / 88 / 58 (161/221) | 73 / 88 / 58 (161/221) | same; A:276 "221 of the 967" same |
| A:295, F:37 | full twins | 691 (71%) / 528 (82%) / 163 (50%) | 690 (71%) / 529 (82%) / 161 (50%) | headline same |
| A:296, F:38 | edited twins | 70 (7%) / 30 (5%) / 40 (12%) | 70 (7%) / 30 (5%) / 40 (12%) | same |
| A:297, F:39 | annotated namesakes | 104 (11%) / 51 (8%) / 53 (16%) | 106 (11%) / 52 (8%) / 54 (17%) | |
| A:298, F:40 | re-coded namesakes | 57 (6%) / 20 (3%) / 37 (11%) | 56 (6%) / 18 (3%) / 38 (12%) | |
| A:299, F:41 | namesakes (name only) | 45 (5%) / 13 (2%) / 32 (10%) | 45 (5%) / 13 (2%) / 32 (10%) | same |
| A:301, F:48 | system vs mission full twins | 82% vs 50% | 82% vs 50% | same (needs the PINBALL spelling fix; unfixed: 77% vs 68%) |
| F:49, A:306 | stability order | wiring > data > comments > shape > placement > text > literals | wiring 95 > data 91 > comments 90 > placement 85 > shape 83 > text 76 > literals 73 | placement moves up past body shape; A:306's "layers peel off" order (text, constants, shape, comments, wiring) is unaffected |
| F:16, F:63 | renamed sfs candidate pairs | 475 | 470 | |
| A:305, F:63 | renamed sfs guesses keeping no layer | 383 (81%) | 382 (81%) | same % |
| F:59 | renamed twins the name key misses | 50 | 41 | 20 lost (mostly sfs no longer proposes them), 11 new |
| A:304, F:60-62 | R60CSM/R60LEM, R62DISP/R62FLASH, P40BLNKR/P41BLANK, ENDMANU/GOODMANU, GENSCR/DDV/BDDV 0.74 | present | present, same scores | |
| A:304, F:60 | R60CSM/R60LEM "6 layers kept" | 6 | **5** (B C D W P; code text 0.447 not kept) | wrong on both sources |
| A:302, F:54-56 | TRNSPSPD, KEPLERN, LAMBERT, ALARM, VARALARM annotated namesakes | yes | yes | same |
| F:58 | ENEMA 3 vs 78 lines, name only | yes | yes | same |
| F:57 | "Name-only namesakes (47 ...)" | 47 | 45 | F:57 disagrees with its own table (45) on both sources |
| — | name-pair kinds that changed | — | 9 pairs | WAITLIST full -> edited twin; T(X), ENDT(X) full -> annotated; SUPDXCHZ, DMP annotated -> full; 4 others |

### Name-blind matching and link length (`sfs_*.json`, `link_length.py` -> `link_length_vs_random.json`, `render_graphs.py` -> `figures/`)

| Where | Number | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:315, F:67 | sfs pairs, Luminary-on-Comanche direction | 1,169 of 1,463 | 1,164 of 1,460 | method change alone (mirror, sfs_pairs.py) also gives 1,164 |
| A:315 | right by name | 85% (694 of 820) | 86% (694 of 809) | |
| A:316 | reverse direction | 1,166 of 1,532 | 1,162 of 1,533 | |
| A:323 | L on C, sfs: links / real / random / ratio | 3,288 / 0.128 / 0.363 / 0.35 | 3,267 / 0.128 / 0.367 / 0.35 | |
| A:324 | C on L, sfs | 3,055 / 0.124 / 0.378 / 0.33 | 3,033 / 0.125 / 0.362 / 0.35 | |
| A:325 | L on C, name | 2,072 / 0.102 / 0.418 / 0.24 | 2,074 / 0.101 / 0.412 / 0.25 (0.245) | |
| A:326 | C on L, name | 2,055 / 0.110 / 0.443 / 0.25 | 2,055 / 0.115 / 0.413 / 0.28 | |
| A:330 | "a quarter to a third" | yes | yes (0.245-0.35) | |
| A:330 | shortest of 1,000 shuffles | 0.34 to 0.42 | 0.335 to 0.393 | |
| A:330 | z | 24 to 42 SD | 24 to 40 SD | |
| A:331 | own links C / L | 0.093 / 0.100 | 0.091 / 0.102 | |
| A:331 | transplanted / native | 1.1 to 1.4 | 1.1 to 1.4 | same |
| A:332 | name matching stronger (0.24) | 0.24 | 0.25 and 0.28; sfs 0.35 both ways | still stronger |
| A:378 | "real links 0.24 to 0.35 of random" | 0.24-0.35 | 0.25-0.35 | |

### Method, corrections, caveats

| Where | Item | Published | Virtual AGC | Note |
|---|---|---|---|---|
| A:362 | FALTON callers | 14 C, 10 L | 14, 10 | same |
| A:363 | R60CALL 46 lines (P20-P25), R60LEM 24 lines | yes | yes | R60LEM is in `R60,R62.agc` (mirror `R60_62.agc`) |
| A:368 | PREDICT3 a local label | yes | yes | |
| A:68 | proofing: 39 keys, 8,860 of 8,861 calls, 5,826 of 5,838 jumps | — | **not reproduced** | the keys were graded against mirror scans; regrading against Virtual AGC (`grade_blind.py`) is outside this pipeline. The function rows are identical across engines, but the source differs |
| A:375 | Gemini readings: 1,823 calls, 1,233 jumps agree | — | not reproduced | same reason |

## Definition A: the CM-LM shared-code share (the 54%)

Definition A: lines that are not blank and not only a comment, in every `.agc` file except `HeaderTemplate.agc`,
`MAIN.agc`, `CONTRACT_AND_APPROVALS.agc`.

`tools/line_survival.py`'s matching can be applied to whole files with no new matching logic (`_tools/line_survival_whole.py`):
- **File pass:** the same `norm()` and `difflib.SequenceMatcher` (autojunk off), but every definition-A line of the
  file is aligned, not just lines inside routine spans.
- **Partner file:** line_survival's rule (the file holding most of the routine successors), else the same name. Files
  with no routines and no same-name partner use the `file_pairs.json` counterpart (STAR_TABLES -> CONTROLLED_CONSTANTS;
  the IMU split is matched against both LM files joined).
- **Successor pass:** unchanged, for lines inside routines. Lines outside every routine get the file pass only.

| | CM -> LM | LM -> CM |
|---|---|---|
| published (inside routines) | 54.1% (18,093 of 33,418) | 54.0% (18,354 of 33,967) |
| definition A | **51.4% (20,452 of 39,787)** | **51.9% (20,786 of 40,039)** |
| of which inside routines | 18,070 of 33,418 | 18,349 of 33,967 |
| of which outside routines | 2,382 of 6,369 (37%) | 2,437 of 6,072 (40%) |
| definition A, no counterpart fallback | 51.1% (20,338) | 51.6% (20,672) |

So about 51-52% on definition A. Lines outside routines (erasable assignments, constant pools, tables, downlink
lists) are shared less (37-40%), which pulls the share down about 2.5 points. Inside routines, whole-file alignment
matches 23 and 5 fewer lines than the routine-span alignment (18,070 vs 18,093). Data: `shared_code/defA_*.json`.

## Article text that is false or must change for Virtual AGC

- **False on Virtual AGC:** A:103 and A:370, "transcription spelling RT8_OP_CODES vs RTB_OP_CODES" (both are RTB).
  A:102, INTERPRETIVE_CONSTANTS "renamed" (same name). A:97 and A:381 "eleven counterparts" (nine), A:112 "four renamed"
  (two).
- **False on both sources:** A:304 / F:60 "6 layers kept" for R60CSM/R60LEM (5). F:57 "47" name-only namesakes (45).
- **Source statements:** A:64 ("one GitGalaxy scan of ... chrislgarry/Apollo-11"), A:89 caption, F:4 (engine and scans),
  A:371 ("engine fixes not yet merged": now merged as #9977 and in fbe02c), A:379 (re-run item: done here).
- **File names to change:** `BURN_BABY_BURN--MASTER_IGNITION_ROUTINE.agc` -> `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`;
  `IMU_PERFORMANCE_TEST_2` -> `IMU_PERFORMANCE_TESTS_2`; `P32–P33, P72–P73` files are `P32-P33,_P72-P73.agc` /
  `P32-P35,_P72-P75.agc`; chart labels P30-P37, P34-35/P74-75, R60-62 now come from `P30,P37`, `P34-P35,_P74-P75`,
  `R60,R62` (`chart_gen.py`'s `nice()` renames will not match the comma forms); STABLE_ORBIT is
  `STABLE_ORBIT_-_P38-P39.agc`; PINBALL is `PINBALL_GAME__BUTTONS_AND_LIGHTS.agc`.
- **Line citations:** THE_LUNAR_LANDING 297-299 -> 303-305; ASCENT_GUIDANCE 364-365 -> 371-372; P12 55 -> 62;
  COMFAIL 595-645 -> 604-654; ASSEMBLY_AND_OPERATION_INFORMATION 267 -> 276.
- **Quotes re-found in Virtual AGC:** all GIMBAL_LOCK_AVOIDANCE quotes ("DETECTING GIMBAL LOCK", "COMPUTE THE
  INCREMENTAL ROTATION MATRIX", "ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT", "CHOOSE THE DESIRED MANEUVER RATE", "FROM
  A LIST OF FOUR", LOCSKIRT/NOGIMLOC/QUADROT) are present word for word; the CONIC excerpts are code only and the
  CONIC code is identical; "PERFORM ENGINE FAIL PROCEDURE" and "BYPASS DISPLAYS IF ENGINE FAILURE IS / INDICATED."
  are present. The COMFAIL block needs the 3 edits listed above.
- **Code differences that touch cited files** (normalised code, mirror -> Virtual AGC): Luminary POWERED_FLIGHT
  `SINSLOC` -> `SINESLOC`; PINBALL `DSPOCTWO` -> `DSPOCTWD` in both programs; BURN BABY BURN `CA 6`/`CA 0` -> `CAF`.
  None changes a quoted line.

## Not reproduced, and why

- Proofing counts (A:68, A:375): need regrading the answer keys against Virtual AGC scans.
- Figure 4 PNG: `chart_gen.py` emits a chart component (`figures/4_file_overlap_chart.json`), not the PNG; no repo
  tool renders the PNG.
- "11 places" in CONIC (A:184): no script; the CONIC code is identical between sources, so it holds.
- DVMON "about 41 instructions" (A:197): no script; SERVICER code identical, so it holds.
- Viewer pages: `viewer/data.json` is rebuilt (1,437 pairs; was 1,442) with `_tools/viewer_data_vagc.py` (reads the
  missing sfs `sufficient` flag as None); the HTML inlining step was not run.

## Files and commands (this folder)

- `scan_*`, `src_*`: symlinks into `../rescan-fbe02c/`. `_sfs_957cce2/`: sfs source from popan 957cce2.
- `SFS_ALIGN=1 SFS_SRC=_sfs_957cce2/structural-fingerprint-scanner/src python tools/sfs_pairs.py . A B sfs_A_to_B.json` (both directions; selfscan venv)
- `python -I tools/twin_layers.py . twins` (selfscan venv); `python3 -I _tools/twin_groups.py twins/twin_layers.csv twins/twin_groups_fixed.json`
- `python3 -I _tools/combine_dbs.py combined_vagc.db scan_*/…master.db`; `python3 -I tools/sym_files.py combined_vagc.db sym_files_rows.json > sym_files.txt`
- `python3 -I _tools/pair_files_vagc.py . file_pairs.json`; `python3 -I _tools/viewer_data_vagc.py . viewer/data.json`
- `python3 tools/link_length.py .`; `python3 tools/render_graphs.py . figures`; `python3 -I tools/chart_gen.py sym_files_rows.json figures/4_file_overlap_chart.json`
- `lineage_layers.py` + `line_survival.py` -> `shared_code/` (both directions); `_tools/line_survival_whole.py` -> `shared_code/defA_*.json`
- `_tools/facts.py combined_vagc.db <src root> vagc`: PINBALL file links, FALTON, R60CALL/R60LEM, COMFAIL, STCALL.
- `_check_mirror_twins/`: the mirror re-run that reproduces the published twin CSV.
