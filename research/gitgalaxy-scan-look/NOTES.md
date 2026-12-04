# GitGalaxy scan of Luminary 099 vs the 25 flown faults (EXPLORATORY)

**Exploratory look, not a registered study.** No hypothesis was written down before the data was read, 46 routine
signals and 22 file signals were tried, and the analysis choices (size controls, sensitivity checks) were made while
looking at results. Treat everything here as a lead to register and test elsewhere, not as a finding.

- Scan: GitGalaxy engine `fbe02c1647` on Virtual AGC `b2608ca` Luminary099 (`rescan-fbe02c/scan_Luminary099/`).
- Faults: `research/modern-checks/key.json` (25 rows, file + line ranges); categories = majority of readers A/B/C in
  `research/fault-sort/score.json` (rows 6 -> R, 10 -> L, 14 -> A).
- Script: `tools/scan_fault_look.py` (run with `python3 -I`, read-only DB). Output: `results.json` (all numbers),
  `run_output.txt` (stdout). Every number below is copied from those two files.

## Method in one paragraph

A fault range maps to every routine in the same file whose span (start_line .. start_line+loc-1) overlaps it. Each
numeric routine signal is scored by AUC (chance a fault routine outranks a non-fault routine; 0.5 = no signal), with a
two-sided permutation p (10,000 relabellings, seed 1969). Because fault routines are big, three size controls:
**strat** = AUC within loc quintiles, labels shuffled within quintile; **linew** = "faults fall per line" null, where
the same number of routines is drawn with probability proportional to loc, 10,000 times; **resid** = AUC of rank(signal)
after regressing out rank(loc), run only on dense signals (it gives spurious results for mostly-zero or near-constant
counts, so those are skipped). Holm and Bonferroni at 0.05 over the signals in each family.

## What maps where

- 22 of 25 faults land in at least one routine; 29 distinct routines carry a fault (27 for the 23 coding faults).
- Not mapped: rows 1 (LNY-66) and 5 (LNY-74) are in `ERASABLE_ASSIGNMENTS.agc`, which has no routines (it is the
  memory map); row 15 (LNY-76, `PINBALL_NOUN_TABLES.agc:726`) lies in a table between routines. Rows 6, 21 and 24 each
  have one secondary range between routines but map through their other ranges.
- Routines cover 39,301 of 65,695 lines (60%); 80 of 92 files have routines.
- Two routines carry two faults each: `T4RUPT_PROGRAM:LAMPTEST` (rows 24, 25) and `BURN_BABY_BURN:IGNITION` (6, 21).

## Findings

### 1. Raw "risk" signals all point at faults, and almost all of it is size

12 of 46 routine signals pass Holm on the raw test (loc AUC 0.746, complexity 0.687, token_mass 0.748, fan_out 0.763,
impact 0.716, ...). Under the per-line null almost all of that disappears: if faults simply land on lines at random,
the expected loc AUC is already 0.819 and complexity 0.721 (observed 0.687, p_linew 0.51). Only 3 of 46 pass Holm
under the per-line null, 5 of 45 under loc quintiles. `keyword_density` is the cleanest example of the size trap: raw
AUC 0.305 (p 0.0002, passes Holm), per-line null expects exactly 0.305 (p 0.9985).

### 2. The one signal that survives every size control: scheduling / restart machinery

`arch_concurrency` (the AGC rule counts `PRIOn`, `EXEC`, `TC NOVAC`, `TC WAITLIST`, `TC FINDVAC`, `ENDOFJOB`,
`PHASCHNG`, `AWAKE`, `SLEEP`, `VARDELAY`: job and task scheduling plus restart-phase changes):

| test | AUC | p | Holm (m) |
|---|---|---|---|
| raw | 0.699 | 0.0001 | pass (46) |
| loc quintiles | 0.663 | 0.0003 | pass (45) |
| per-line null (null mean 0.552) | 0.699 | 0.0003 | pass (46) |
| 23 coding faults only, per-line null | 0.703 | 0.0007 | pass (46) |
| leave one fault file out, per-line null | 0.673-0.713 | worst 0.0097 (drop BURN_BABY_BURN) | not corrected |

16 of 29 fault routines contain at least one such instruction, against 8.07 expected from their share of lines
(other routines: 252 of 1,431). Faults touched: rows 3, 4, 6, 7, 8, 13, 16, 18, 21, 22, 23, 24, 25.
`def_cleanup` (`ENDOFJOB`, `RESUME`) also passes all three: quintiles AUC 0.62 p 0.001, per-line p 0.0008, coding-only
per-line p 0.0006, leave-one-file-out worst p 0.0061. It overlaps `arch_concurrency` (both count `ENDOFJOB`), so this
is one signal, not two. `arch_globals` (flagword use) passes quintiles (AUC 0.619, p 0.0011) but not the per-line null
(p 0.0055, fails Holm).

How solid: n = 29 routines from 22 faults, Holm-corrected, size-controlled two ways, survives dropping any one file.
Still exploratory (signal chosen post hoc from 46), and the reading is open: it may mean "faults live where the program
schedules jobs and sets restart points" (many of the 25 are restart, task-cancel or display-timing faults: rows 6, 7,
21, 22, 24) or simply "faults live in mission-phase logic rather than in math libraries", since phase logic is what
schedules jobs. File level agrees weakly: `risk_concurrency` AUC 0.716 raw, quintiles 0.708 p 0.0252, per-line p 0.0273,
not Holm-significant (15 fault files of 92).

### 3. Faults are not in the hubs: low PageRank, low fan-in

None of the 29 fault routines is in the top 20 or the top 5% by PageRank or by fan-in. The top hubs are operating
system plumbing: `BANKCALL` (fan-in 193), `INTPRET` (152), `ENDOFJOB` (116), `POSTJUMP` (58), `DANZIG`, `TASKOVER`,
`PHASCHNG` (89). PageRank AUC 0.345 (fault routines rank lower; raw p 0.0033), quintiles 0.372 p 0.0205, per-line null
mean 0.458 p 0.0262. Nominal only: does not pass Holm, and leave-one-file-out worst p is 0.1438. Most fault routines
have fan-in 1 (fan-in AUC 0.393, raw p 0.0365, nothing after size control). The flown faults sat in the leaves (the
mission-phase code), not in the heavily reused core. 79.3% of fault routines call a top-20 PageRank hub vs 40.8% of
other routines, but that is just fan-out (big routines call `BANKCALL`), not tested.

### 4. Fan-out looks strong until the strictest size control

`func_fan_out`: raw AUC 0.763, resid 0.673 (p 0.0013, the only dense signal passing Holm, m = 9), quintiles 0.702
(p 0.0003, Holm pass), but per-line null mean 0.680, p 0.1107; leave-one-file-out worst p 0.2621. 16 of 29 fault
routines sit in the top loc quintile, where quintile binning still leaves a wide size range. Read: mostly size.

### 5. Nothing separates fault categories

Per fault (mean percentile over its routines), no signal differs by fault-sort category: Kruskal-Wallis p 0.53 to
0.87 across loc, complexity, PageRank, fan-in, fan-out, token_mass, z-score, impact; language+analyzer faults (L/A,
n = 6) vs the rest (n = 16) p 0.24 to 0.94. Category n is 1 to 10, so this says nothing either way.

### Smaller notes

- Archetypes: 6 fault routines are "Many-Argument Workhorses" vs 1.33 expected by count but 6.67 by lines (size again);
  0 "Parameter Forwarders" vs 1.68 by lines. The archetype names come from modern-language clusters ("args" on AGC
  counts register operands like `CA A`), so they are labels, not meanings.
- `complexity` and `struct_branch` are the same number on AGC (identical AUCs everywhere).
- File level (n = 15 fault files of 92, small): 5 of 22 pass Holm raw (total_loc 0.844, internal_dependency_links 0.807,
  import_count, function_count, betweenness); 0 pass after any size control. Best size-controlled:
  internal_dependency_links quintiles 0.742 p 0.0113, per-line p 0.0166.
- `state_flux` (stores: `TS`, `XCH`, ...) passes Holm under the per-line null (p 0.0003) but in the other direction
  (observed 0.59 vs null mean 0.763: fewer stores than size predicts) and fails the quintile test (0.43, p 0.1977).
  Unstable; ignore.

## Things that look like scanner problems on AGC (notes, not filed)

1. **"Orphan / unused" flags hit the busiest routines.** `usage_status = 1` ("nothing names it", a same-file name test
   in `detector.py`) is set on 338 routines; 262 of them have resolved callers in the same scan's call graph, 256 in
   files with popularity > 0. They include `BANKCALL` (fan-in 193), `ENDOFJOB` (116), `PHASCHNG` (89), `DOWNFLAG`,
   `POSTJUMP`, `UPFLAG`, `IBNKCALL`, `FINDVAC`. Every file's `state_unreferenced` equals its count of these flags
   (92 of 92 files). AGC is one assembly with no imports, so a same-file test is the wrong scope, and the
   imported-file "heal" in galaxyscope did not clear them. 5 fault routines carry the flag.
2. **Debt markers are all false positives.** 75 markers, all class `fragile`: 70 are display-format pictures
   (`XXX.XX DEG`), 2 are a bit-layout diagram (`TL0 1AD XXX CJW GGG`), 1 is a 2009 transcriber date `2009-05-XX`,
   1 is `BUG OUT HERE IN 1ST PASS` (1960s slang for "exit here", P20-P25:4699), 1 is a 2017 Virtual AGC transcriber
   note about a comment typo (RCS_FAILURE_MONITOR:15). Real 1969 debt markers: 0.
3. **"Commented-out code" rule fires on prose.** The AGC dead-code rule (`# TCF|CCS|INDEX|BZF|BZN|CA|CS`) has 36 hits:
   20 are trailing comments on live instructions ("`CA ONE  # INDEX IF CSM DOCKED`"), 16 are full-line comments,
   a mix of prose ("INDEX REGISTERS X1, X2 ARE USED ...") and calling-convention notes. 22 files get a nonzero
   `risk_dead_code`.
4. **Fan-in misses address references (expected, but it skews PageRank).** 164 routines have fan-in 0; 158 of them are
   named as an operand elsewhere, mostly via address constants (`CADR` 59, `2CADR` 30, `FCADR` 30, `GENADR` 13,
   `-2CADR` 8, `ADRES` 5), that is, tasks, jobs and restart points reached by address. GitGalaxy does not call them
   dead at routine level (`state_unreferenced` and `sec_dead_code` are 0 for every routine), but fan-in and PageRank
   undercount them; 3 fault routines (`LUNLAND`, `CONTABRT`, `LANDJUNK`) have fan-in 0. There are 21 plain `TC`/`TCF`
   uses of fan-in-0 names (`dead_code.tc_tcf_examples`); the ones read by eye are self-loops (`VERB69 TC VERB69`) and
   display recycle words, but a few (e.g. `TC GTSQRT`) may be real call-resolution misses; not checked one by one.

## Not done

No registration, no second reader, no Luminary 116 comparison, no check of whether `arch_concurrency` predicts the
post-flight fixes (LNY-xx fixed after Apollo 11) as an out-of-sample test. That last one is the obvious next step if
finding 2 is worth registering.
