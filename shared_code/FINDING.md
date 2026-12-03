# How much code did the command module and lunar module share? (2026-12-03)

**Status:** exploratory, not registered. The same tools as `../later_missions/`, run across the two craft: each mission's CM program against the LM program that flew with it, in both directions.

**Why ask.** The two computers were identical, and both programs came from one MIT team. A reader of the [Shape of Code post](https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/) on Apollo software suggested the two shared low-level code but that the application software "seems to have more different than it was similar". The author replied that he had wondered how much code was shared. Nobody measured it.

## The answer: about half, and steady until the J missions

| Mission | CM / LM program | CM code lines also in the LM program | LM code lines also in the CM program |
|---|---|---|---|
| Apollo 9 | Colossus249 / Sundance306ish | **53.3%** (17,344 of 32,513) | **55.3%** (17,562 of 31,778) |
| Apollo 10 | Comanche045 / Luminary069 | **54.3%** (18,134 of 33,372) | **55.2%** (18,325 of 33,203) |
| Apollo 11 | Comanche055 / Luminary099 | **54.1%** (18,093 of 33,418) | **54.0%** (18,354 of 33,967) |
| Apollo 12 | Comanche067 / Luminary116 | **53.3%** (17,882 of 33,540) | **53.5%** (18,112 of 33,867) |
| Apollo 13 | Comanche072 / Luminary131 | **53.3%** (17,888 of 33,541) | **53.2%** (18,018 of 33,868) |
| Apollo 15-17 | Artemis072 / Luminary210 | **48.3%** (16,242 of 33,599) | **48.8%** (16,477 of 33,734) |
- **About 54% of each craft's code lines are also in the other craft's program.** That holds from Apollo 9 to Apollo 13, then falls to 48% on Apollo 15-17, when Artemis and Luminary 210 both grew separate J-mission features.
- **The shared half is the computer's operating system plus the navigation and rendezvous mathematics.** In Comanche 055 vs Luminary 099:
  - The interpreter (99.7%), the executive (99%), the waitlist, restarts and the self-check are identical in both craft.
  - So are the keyboard and display program Pinball (98%), conic subroutines (98%), orbital integration (96%), and telemetry.
  - The rendezvous targeting programs P32-P35 are 91-93% shared.
- **The unshared half is everything that flies a particular vehicle:**
  - Digital autopilots: the CM's RCS and TVC autopilots, jet selection, and `AUTOMATIC_MANEUVERS` are at 0-14%.
  - Entry: `REENTRY_CONTROL`, `CM_ENTRY_DIGITAL_AUTOPILOT` and P61-P67 are at 1-11%.
  - Thrusting programs: P40-P47 are at 19%.
  - Sextant marking and the CM's own rendezvous navigation P20-P25 are at 10-18%.
  - On the LM side, the landing programs and LM autopilots are the mirror image.
- **Code flowed from the LM to the CM, at least once.** The CM's CSI/CDH rendezvous programs (P32-P33) are the largest block of code new to the CM by Apollo 11 (`../earlier_missions/`). Neither Colossus 237 nor Colossus 249 has them. In the LM they were already there: 85% of Comanche 055's P32-P33 code lines are in Sundance (Apollo 9 LM, Rankin release date 10/68), and 87% are in Luminary 069 (Apollo 10 LM, 3/69). Rankin dates Colossus 2, the first CM release that has them, to 4/69. So the CM's Apollo 10/11 rendezvous code was taken over from the lunar module's.
  - This rests on line matches in the source plus Rankin's release dates. Memos naming the transfer would make it firm; Virtual AGC's PCR/PCN archive is where to look.

## Checks

- **Chance control.** We paired every CM file with a randomly chosen *wrong* LM file (`LS_SHUFFLE`, two seeds). The match fell to 1.2-1.7%. So matching short common instructions by chance adds about 1.5 points, not half the code.
- **Run length.** Counting only runs of at least 4 consecutive identical lines (`LS_MIN_BLOCK=4`) still gives 49% (CM to LM, Apollo 11) and 42% (Apollo 15-17).
- **Transcription.** In a cross-craft comparison the worry is a CM file that was typed starting from an LM file. File headers show only 2 of Comanche 055's 85 files were started from Luminary 131 files; 56 were started from Colossus 249. One of those 2 is the P32-P33 file. Its 85-87% match to Sundance and Luminary 069 is also close to its 91% match to Luminary 099. A typing shortcut can't explain the *dates*: Colossus 249 has no such file at all.
- **The same checks on the within-craft lineages** move the published numbers by 0.3 to 5 points with `LS_MIN_BLOCK=4`, and the wrong-file control gives about 1.5% everywhere:

| Comparison | published | runs of 4+ lines only | wrong-file control (2 seeds) |
|---|---|---|---|
| Comanche 055 -> Comanche 067 | 99.3% | 99.0% | 1.4%, 1.2% |
| Comanche 055 -> Artemis 072 | 82.7% | 77.9% | 1.6%, 1.4% |
| Luminary 099 -> Luminary 210 | 91.1% | 89.2% | 1.5%, 1.7% |
| Comanche 055 -> Colossus 237 | 91.7% | 90.3% | 1.4%, 1.4% |
| Luminary 099 -> Luminary 069 | 93.4% | 92.0% | 1.2%, 1.6% |
| Comanche 055 -> Luminary 099 | 54.1% | 49.4% | 1.7%, 1.7% |
| Artemis 072 -> Luminary 210 | 48.3% | 42.4% | 1.2%, 1.4% |

- **Layer verdicts.** The per-routine verdicts across craft (`*_summary.json`) use the same test as the lineages. "Gone" here means the routine has no counterpart in the other craft: 17% of CM code lines and 11% of LM code lines. A large "weak match" share (26-34%) is expected, because sfs pairs every routine with its nearest structural look-alike even across unrelated programs. Read the line counts above rather than the weak matches.

## Rebuild

For each pair (both directions), run `tools/sfs_pairs.py`, then `tools/lineage_layers.py`, then `tools/line_survival.py`, writing to `shared_code/`, exactly as in `../later_missions/FINDING.md`. The robustness runs are `LS_NO_WRITE=1 LS_SHUFFLE=<seed>` and `LS_NO_WRITE=1 LS_MIN_BLOCK=4` on the same command.
