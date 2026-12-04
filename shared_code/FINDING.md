# How much code did the command module and lunar module share? (2026-12-03; re-run on code-line definition A)

**Status:** exploratory, not registered. The same tools as `../later_missions/`, run across the two craft: each mission's CM program against the LM program that flew with it, in both directions.

**Why ask.** The two computers were identical, and both programs came from one MIT team. A reader of the [Shape of Code post](https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/) on Apollo software suggested the two shared low-level code but that the application software "seems to have more different than it was similar". The author replied that he had wondered how much code was shared. Nobody measured it.

## The answer: about half, and steady until the J missions

**Code lines** are definition A (`tools/code_lines.py`): every source line that is not blank and not only a comment, over the whole program (every `.agc` file except Virtual AGC's `HeaderTemplate`, `MAIN` and `CONTRACT_AND_APPROVALS`): Comanche 055 39,787, Luminary 099 40,039. The last column repeats the share over code lines inside routines only (GalaxyScope routine spans), the measure this page used before 2026-12-03.

| Mission | CM / LM program | CM code lines also in the LM program | LM code lines also in the CM program | inside routines only (CM, LM) |
|---|---|---|---|---|
| Apollo 9 | Colossus249 / Sundance306ish | **51.3%** (19,913 of 38,796) | **54.1%** (20,182 of 37,316) | 53.3%, 55.3% |
| Apollo 10 | Comanche045 / Luminary069 | **51.6%** (20,522 of 39,730) | **53.5%** (20,933 of 39,143) | 54.3%, 55.2% |
| Apollo 11 | Comanche055 / Luminary099 | **51.4%** (20,452 of 39,787) | **52.3%** (20,955 of 40,039) | 54.1%, 54.0% |
| Apollo 12 | Comanche067 / Luminary116 | **50.6%** (20,210 of 39,949) | **51.7%** (20,674 of 39,964) | 53.3%, 53.5% |
| Apollo 13 | Comanche072 / Luminary131 | **50.6%** (20,225 of 39,958) | **51.5%** (20,584 of 39,968) | 53.3%, 53.2% |
| Apollo 15-17 | Artemis072 / Luminary210 | **45.8%** (18,347 of 40,077) | **46.9%** (18,767 of 40,059) | 48.3%, 48.8% |

- **About half of each craft's code lines are also in the other craft's program: 51-54% from Apollo 9 to Apollo 13** (Apollo 11: 51.4% of the CM's, 52.3% of the LM's; 54% counting lines inside routines only). It falls to 46-47% on Apollo 15-17, when Artemis and Luminary 210 both grew separate J-mission features.
- **The shared half is the computer's operating system plus the navigation and rendezvous mathematics.** In Comanche 055 vs Luminary 099:
  - The interpreter (99.6%), the executive (98%), the waitlist (95%), restarts (98%) and the self-check (99%) are nearly identical in both craft.
  - So are the keyboard and display program Pinball (96.5%), conic subroutines (97%), orbital integration (95%), and telemetry (98%).
  - The rendezvous targeting programs P32-P35 are 87-93% shared.
- **The unshared half is everything that flies a particular vehicle:**
  - Digital autopilots: the CM's RCS and TVC autopilots, jet selection, and `AUTOMATIC_MANEUVERS` are at 0-21%.
  - Entry: `REENTRY_CONTROL`, `CM_ENTRY_DIGITAL_AUTOPILOT` and P61-P67 are at 1-8%.
  - Thrusting programs: P40-P47 are at 18%.
  - Sextant marking and the CM's own rendezvous navigation P20-P25 are at 10-18%.
  - On the LM side, the landing programs and LM autopilots are the mirror image.
- **Code flowed from the LM to the CM, at least once.** The CM's CSI/CDH rendezvous programs (P32-P33) are the largest block of code new to the CM by Apollo 11 (`../earlier_missions/`). Neither Colossus 237 nor Colossus 249 has them. In the LM they were already there: 85% of Comanche 055's P32-P33 code lines are in Sundance (Apollo 9 LM, Rankin release date 10/68), and 87% are in Luminary 069 (Apollo 10 LM, 3/69). Rankin dates Colossus 2, the first CM release that has them, to 4/69. So the CM's Apollo 10/11 rendezvous code was taken over from the lunar module's.
  - This rests on line matches in the source plus Rankin's release dates. Memos naming the transfer would make it firm; Virtual AGC's PCR/PCN archive is where to look.

## How the count works, and why it is above a plain file-by-file comparison

**The rule (`tools/line_survival.py`).** Each file of one craft gets one partner file in the other craft (the file that holds most of its routines' successors; else the file of the same name; else a file holding at least a quarter of its distinct code lines); the two files' code lines are aligned in order (Python `difflib`, autojunk off) and matched lines count; then each routine not fully matched is also aligned with its successor routine wherever that sits, and the larger count is kept.

A plain comparison that aligns only files of the same name, with an exact longest-common-subsequence (`diff --minimal`), gives 17,920 lines in both directions: 45.0% of the CM's, 44.8% of the LM's. Starting from that and adding our rule's parts one at a time (Apollo 11, definition A, lines):

| step | CM -> LM | LM -> CM |
|---|---|---|
| same-name files only, exact LCS | 17,920 (45.0%) | 17,920 (44.8%) |
| same, but difflib instead of exact LCS (difflib finds a little less) | -195 | -178 |
| partner files for files without a same-name file (renamed, split and merged files: P32-P33 / P32-P35 +804, ANGLFIND / ATTITUDE_MANEUVER_ROUTINE +395, the IMU test files, SERVICER207 / SERVICER, STAR_TABLES / CONTROLLED_CONSTANTS, FLAGWORD_ASSIGNMENTS / ERASABLE_ASSIGNMENTS, ...) | +2,086 | +2,677 |
| same-name files the successor vote points elsewhere (e.g. CM `RESTART_TABLES`) | -95 | 0 |
| successor pass (code moved to another file or reordered) | +736 | +536 |
| **our count** | **20,452 (51.4%)** | **20,955 (52.3%)** |

So nearly all of the gap is the renamed-file pairing (5.0 and 6.7 points), and the successor check adds 1.8 and 1.3. Whitespace and comment handling are the same in both counts (they agree exactly on the same-name LCS). Counting each line wherever it appears (multiset, no order) would give about 64%.

## Checks

- **Chance control.** We paired every CM file with a randomly chosen *wrong* LM file (`LS_SHUFFLE`, two seeds). The match fell to 1.1-1.5%. So matching short common instructions by chance adds about 1.5 points, not half the code.
- **Run length.** Counting only runs of at least 4 consecutive identical lines (`LS_MIN_BLOCK=4`) still gives 46% (CM to LM, Apollo 11) and 39.5% (Apollo 15-17).
- **Transcription.** In a cross-craft comparison the worry is a CM file that was typed starting from an LM file. File headers show only 3 of Comanche 055's 85 files were started from Luminary 131 files (INTERPRETER, P32-P33, P76); 56 were started from Colossus 249. One of those 3 is the P32-P33 file. Its 85-87% match to Sundance and Luminary 069 is also close to its 91% match to Luminary 099 (all three counted over code lines inside routines; 87% on definition A). A typing shortcut can't explain the *dates*: Colossus 249 has no such file at all.
- **The same checks on the within-craft lineages** move the measured numbers by 0.1 to 6 points with `LS_MIN_BLOCK=4`, and the wrong-file control gives about 1.5% everywhere (whole program; inside routines only in brackets):

| Comparison | measured | runs of 4+ lines only | wrong-file control (2 seeds) |
|---|---|---|---|
| Comanche 055 -> Comanche 067 | 99.3% (99.3%) | 99.2% (99.0%) | 1.1%, 1.4% (1.4%, 1.4%) |
| Comanche 055 -> Artemis 072 | 81.2% (82.7%) | 75.7% (77.9%) | 1.1%, 1.6% (1.5%, 1.5%) |
| Luminary 099 -> Luminary 210 | 90.5% (91.1%) | 88.6% (89.1%) | 1.5%, 1.2% (1.6%, 1.6%) |
| Comanche 055 -> Colossus 237 | 91.3% (91.7%) | 90.2% (90.3%) | 1.0%, 1.3% (1.3%, 1.5%) |
| Luminary 099 -> Luminary 069 | 93.2% (93.4%) | 92.0% (92.0%) | 1.5%, 1.4% (1.7%, 1.5%) |
| Comanche 055 -> Luminary 099 | 51.4% (54.1%) | 46.2% (49.4%) | 1.5%, 1.1% (1.4%, 1.5%) |
| Artemis 072 -> Luminary 210 | 45.8% (48.3%) | 39.5% (42.4%) | 1.2%, 1.4% (1.3%, 1.2%) |

- **Layer verdicts.** The per-routine verdicts across craft (`*_summary.json`) use the same test as the lineages. "Gone" here means the routine has no counterpart in the other craft: 17% of CM code lines and 11% of LM code lines inside routines. A large "weak match" share (26-34%) is expected, because sfs pairs every routine with its nearest structural look-alike even across unrelated programs. Read the line counts above rather than the weak matches.

## Rebuild

For each pair (both directions), run `tools/sfs_pairs.py`, then `tools/lineage_layers.py`, then `tools/line_survival.py`, writing to `shared_code/`, exactly as in `../later_missions/FINDING.md`. Then `python3 -I tools/shared_code_report.py . <robustness dir>` prints the tables on this page. The robustness runs are `LS_NO_WRITE=1 LS_SHUFFLE=<seed>` and `LS_NO_WRITE=1 LS_MIN_BLOCK=4` on the same command.
