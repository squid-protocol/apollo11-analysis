# Do the Apollo 11 twins survive into Apollo 12? (2026-12-02; re-run 2026-12-03 on Virtual AGC Apollo 11 and engine fbe02c1647)

**Status:** exploratory, not registered. Follows the twin study in `../twins/FINDING.md`: the same 1,437 Apollo 11 candidate pairs (967 shared names + 470 proposed by sfs), followed into the Apollo 12 programs. All four programs, Apollo 11 included, are Virtual AGC `b2608ca`. **Line counts:** this study compares routines (GalaxyScope routine spans); it gives no whole-program line counts.

**Question.** The Apollo 11 command module program (Comanche055) and lunar module program (Luminary099) share hundreds of twin routines. Four months later, Apollo 12 flew Comanche067 and Luminary116. Are the same routines still twins, as measured by sfs (name-blind structural matching)?

**Answer: almost all of them.**
- Of the 572 Apollo 11 full twins that sfs pairs in Apollo 11, **540 (94%)** are paired again in Apollo 12.
- Across all 967 shared-name pairs, sfs pairs 694 in Apollo 11 and 660 in Apollo 12. 656 are paired in both, 38 drop out and 4 appear.
- At the code level, **645 of the 690 full twins have instruction text unchanged from Apollo 11 in both programs**.
- Word-for-word identical CM/LM routines: 686 in Apollo 11, 665 in Apollo 12.

## Read this first: what the Apollo 12 source is

- **Luminary116 (LM)** is a faithful transcription of an original listing (Virtual AGC; each file cites its listing pages). A fair test.
- **Comanche067 (CM)** is a **reconstruction**. No listing survives: Virtual AGC disassembled dumps of the flown rope modules and wrote the source "Created from Comanche 055" (file headers). The instructions are real (they reproduce the rope dump), but **labels, comments and layout were carried over from Comanche055**.
  - So on the CM side, a name still being there says little, and file placement and comments are inherited by construction.
  - sfs matches on structure, not names, and the code-text comparison below excludes comments. So the CM results are meaningful for the code, not for the names.

## Programs

| | Apollo 11 | Apollo 12 |
|---|---|---|
| CM routines | Comanche055: 1,533 | Comanche067: 1,538 |
| LM routines | Luminary099: 1,460 | Luminary116: 1,458 |
| Names shared by CM and LM | 967 | 951 |
| sfs pairs CM↔LM (same tool) | 1,164 | 1,167 |
| ...of which the two names agree | 694 | 677 |

Names carried forward: 1,530 of Comanche055's into Comanche067 (expected: reconstruction), 1,430 of Luminary099's into Luminary116.

## The twins, by Apollo 11 kind

| Apollo 11 kind | pairs | names in both Apollo 12 programs | sfs pair in Apollo 11 | sfs pair in Apollo 12 | in both | code unchanged in both programs |
|---|---|---|---|---|---|---|
| full twin | 690 | 681 | 572 | 541 | 540 | 645 |
| edited twin | 70 | 68 | 52 | 50 | 49 | 53 |
| annotated namesake | 106 | 103 | 46 | 46 | 44 | 92 |
| rewired/re-coded namesake | 56 | 56 | 23 | 22 | 22 | 46 |
| namesake (name only) | 45 | 42 | 1 | 1 | 1 | 35 |
| disguised copy (renamed) | 41 | 38 | 41 | 29 | 29 | 33 |
| renamed, context only | 47 | 46 | 47 | 26 | 26 | 29 |
| structural guess (no layer agrees) | 382 | 372 | 382 | 191 | 191 | 292 |
| **all** | 1437 | 1406 | 1164 | 906 | 902 | 1225 |

- "sfs pair in Apollo 12": the Apollo 11 pair (a, b) is followed into Apollo 12 by sfs's own lineage matches (Comanche055→Comanche067, Luminary099→Luminary116), and the two successors are matched to each other by sfs Comanche067→Luminary116.
- "code unchanged": the routine's instruction text (comments and blank lines removed) is the same in Apollo 12 as in Apollo 11, in both the CM and the LM program.
- The weak kinds behave as in Apollo 11: the name-only namesakes are still not structural matches (1 of 45), and the structural guesses lose the most (382 → 191), as expected for pairs no layer supported. (Every renamed pair is an sfs pair in Apollo 11 by construction: the twin study and this page now use the same sfs run.)

## The 38 shared-name twins sfs loses

| Why | count | routines |
|---|---|---|
| The LM program no longer has the routine | 10 | the stable-orbit rendezvous routines P38/P39/P78/P79 (STABLE_ORBIT: P78, P39, P39/P79A, JUNCTN2, PREC/TT, DSPLY81, INTRPVP, VNDSPLY), SETXTACT, S3435.25 |
| The code changed in at least one program | 6 | DNDUMP, VB64, PROG21 (both changed); V37KLEAN, S34/35.2, MOONMX (LM changed) |
| Code identical in both programs: matcher noise | 22 | mostly tiny display routines (DSPB, DSPC, DPINSF2/DPINSF4, 2ROUND, +DECSGN, READLO1, ...) and self-check loops (FXFX, COMMFX, SIDLOOP) |

The 22 unchanged ones are not real losses. sfs pairs routines partly by their neighbours, and when nearby code moves, small look-alike routines (DPINSF2 and DPINSF4 are near copies) can swap partners.

**The real change is in the LM:** Luminary116 has no STABLE_ORBIT file at all. The stable-orbit rendezvous programs (P38, P39 and their other-vehicle versions P78, P79) are gone from the lunar module program, while the reconstructed Comanche067 still carries them.

Gained in Apollo 12 (paired only there): IMUATTCK, COAALIGN (annotated namesakes), HAVEGUES (full twin), CAL53A (edited twin).

## Names that are not in both Apollo 12 programs (17)

- **16 removed from the LM** (still in Comanche067): the stable-orbit routines above, plus LUNVEL, P31, REGODSPR, SETMAXDB, SETXTACT, S3435.25.
- **1 removed from both:** QUALITY1 (Apollo 11: RTB_OP_CODES in the CM, ORBITAL_INTEGRATION in the LM); its code (`BOF DLOAD` on MOONFLAG) is in neither Apollo 12 program.

## Twins that changed in both programs

14 full twins changed in both the CM and the LM between Apollo 11 and 12:
- **3 changed together:** identical in Apollo 11 and identical again in Apollo 12, so the same edit went into both programs: DNDUMP, ERCOM, CHARALRM.
- **5 diverged:** identical in Apollo 11, different in Apollo 12: MAKEPLAY, PROG21, GOMANUR, GAMCOMP, PROCKEY.
- **6 were already different** in Apollo 11 and changed again in both: PRIOENT, FINDVAC2, P21PROG1, SQRTSUB, HAVEGUES, P76.

The run before 2026-12-03 used an older copy of the Apollo 11 source (not Virtual AGC) and found 21; the 7 extra (among them TESTLOOP, USEMAXDT, INTMCTBS, DSPCOM3, DSPFMEM) were transcription differences between the two copies, not 1969 edits. The same holds for the 4 respellings it listed (P00KLEAN / POOKLEAN and others): Virtual AGC spells them alike in Apollo 11 and 12.

## Method and caveats

- **Scans:** GitGalaxy main at engine `fbe02c1647`, per program (identical in routines, spans, links and body shapes to the earlier `d8f2a8175d` scans). Source: Virtual AGC (github.com/virtualagc/virtualagc, commit `b2608ca`), `.agc` files only, all four programs.
  - The Apollo 12 source must be scanned from a folder outside any git repository: GalaxyScope lists files through git, and this repo ignores `src_*` (a first attempt mapped 0 files).
- **sfs:** `tools/sfs_pairs.py`, sfs main (`popan` `957cce2`; the sfs source is unchanged since 2026-11-14). It is the same Layer-1 matcher as `tools/sfs_match.py`, but it also returns the pairs.
  - The first Apollo 11 pairs came from a local sfs edit (`include_matches`, `tools/sfs_match.py`) that is in no commit. Since 2026-12-03 every sfs file in the repo, `../sfs_*.json` included, comes from `sfs_pairs.py` with `SFS_ALIGN=1` on Virtual AGC: 1,164 Apollo 11 pairs, 694 name-agreeing, identical to `apollo12/sfs_Comanche055_to_Luminary099.json`.
  - So every number on this page and in `../twins/` comes from the same sfs run. The run is deterministic (repeated run, identical pairs).
- **Code comparison:** per routine, from GalaxyScope's start line and length. A rename inside a routine counts as a change.
- **Not measured here:** the full seven-layer twin test (`twins/twin_layers.py`) for Apollo 12. Comments, placement and names are inherited on the CM side, so that test would overstate CM persistence.

## Rebuild

```
# Apollo 12 source, outside any git repo, e.g. ../apollo12/src_Comanche067/Comanche067/*.agc and src_Luminary116/Luminary116/*.agc
GITGALAXY_DISABLE_GIT_HISTORY=1 PYTHONPATH=<engine at fbe02c1647> python -c "import sys; sys.argv=['galaxyscope','src_Luminary116','--output','<repo>/scan_Luminary116']; from gitgalaxy.galaxyscope import main; main()"
SFS_ALIGN=1 SFS_SRC=<sfs src> python tools/sfs_pairs.py . Comanche067 Luminary116 apollo12/sfs_Comanche067_to_Luminary116.json   # and the other three pairs
python3 -I tools/apollo12_twins.py . <apollo12 src dir>     # writes twins_in_apollo12.json, prints the tables above
```

Files: `sfs_<A>_to_<B>.json` (four sfs runs, with tiers: 0 = seed, 1-3 = extension hop) and `twins_in_apollo12.json` (one row per Apollo 11 candidate pair, with its Apollo 12 successors and outcomes).
