# Series outlines: Apollo 11's flight software, in 12 posts

Planning copy (2026-12-03). No length limits yet: the outlines say what goes where, in what order, and leave length for later.

The detailed, beat-by-beat outlines are in three files:

- [Part 1, The machine](part1-the-machine.md): posts 1-4
- [Parts 2-3, The landing and Failure](part2-3-landing-and-failure.md): posts 5-9
- [Part 4, The code as a record](part4-the-code-as-a-record.md): posts 10-11 and the "How we measured" page

Each post's outline has the same nine parts: title, message and reader takeaway, opening, numbered beats with their facts, quotes and sources, interactives and figures, closer and bridge, what it owns and links to, what moves out, and ideas and gaps (NEW / OPEN). Every AGC quote in them was checked against the source by the agent that placed it. The P01 finding below was checked again by hand.

## The series

| # | Post | Draft it comes from | Message | Interactive |
|---|---|---|---|---|
| **Part 1** | **The machine** | | | |
| 1 | The Fourth Astronaut | 06 | A 72 KB computer you talked to in verbs and nouns flew the Moon landing. | mission MP4, verb/noun picker |
| 2 | A Computer Inside the Computer | 09 | A third of the code was written for an imaginary vector machine, trading speed for space so the software fit. | interpreter viewer |
| 3 | Two Thousand Words, Many Tenants | 08 | A spacecraft's working data fit in 4 KB because jobs took turns in the same words, planned on paper and written in the margins. | memory map |
| 4 | Every Bit Had a Price | math-against-the-clock (fixed point, recipes, Encke) | No floating point: the programmers placed every decimal point by hand and spent precision like fuel. | "Pick your scale" (to build) |
| **Part 2** | **The landing** | | | |
| 5 | Math Against the Clock | math-against-the-clock (timing) + 03 + 02's scheduler section | Long math was priced in seconds and cut into slices around a two-second beat; when the slices ran out, the computer threw work away on purpose. | scheduler emulator + "Beat the clock" panel |
| 6 | Program Alarm | 04 | A radar switch and a power flaw overloaded the computer, and it kept flying because it was built to drop work. | landing replay |
| **Part 3** | **Failure** | | | |
| 7 | Carry On | 05 core | For every failure the programmers decided in advance what to do, and they almost always chose "carry on". | the quiz, as a pre-test |
| 8 | The Only Way Home | article.md "Leaving the Moon" + 05 cases 4-5 | After landing there was no abort left and one engine home, and the code for that engine failing was 31 instructions. | "your 31 instructions" exercise |
| 9 | "Never Would Happen" | 05 "What it says about hope" | Where to protect against a mistake in code, and where to trust training, was a guess about people under stress, and the code shows the guess being revised. | none yet |
| **Part 4** | **The code as a record** | | | |
| 10 | Two Spacecraft, One Program | article.md core | Two programs, but underneath one shared system with two mission layers on top. | twin viewer |
| 11 | Frequent Flyers | 07 | Apollo's software was recycled, not rewritten. | lineage viewer |
| 12 | The People in the Code | easter eggs (draft 10) | The programmers left themselves in the code: childish jokes, grand quotes, thinking out loud, snark. | egg viewer (built) |
| + | How we measured | all | Methods, caveats, glossary, factoid tables: one shared page. | none |

## One home per fact

| Fact | Home | Everyone else |
|---|---|---|
| 72 KB / 4 KB, phone-photo comparison, DSKY, verb/noun, core rope | 1 | one line + link |
| The interpreter, two opcodes per word, "TIME IS NOT CRITICAL" | 2 | link |
| Erasable sharing, overlays, PRM/TMP | 3 | link |
| Fixed-point scales, "SCALED AT", approximation recipes, Encke | 4 | link |
| Kepler/Lambert timing comments, the conic price list, the twenty-try cap | 5 | link (2 no longer quotes ".083 s") |
| Scheduler, core sets and VAC areas, what 1201/1202 mean, restarts, checkpoint counts, the "seven sets" comment | 5 | link (3, 6, 7 no longer re-explain) |
| Landing timeline, radar switch, Noun 68, Bales and Garman | 6 | link |
| Alarm ladder (116 calls), how much of the program is failure | 7 | link |
| LETABORT, ascent engine, DVMON, COMFAIL (44 code lines, 31 instructions), Safire memo | 8 | link |
| P01 story (Hamilton, Lauren, Lovell), Apollo 14 solder | 9 | link |
| CM vs LM: 81% of links, 54% of code lines, and why both are true | 10 | 11 keeps a one-line pointer |
| Recycling across missions (91% / 91% / CALCTFF's 16 trips), Rankin check, code that changed spacecraft | 11 | link |
| Margin personality, joke names, quotes | 12 | others keep a quote only if it serves their own argument |
| "Can we trust the numbers?", model vs flight, emulator assumptions, glossaries, at-a-glance tables | How we measured | link |

## Decisions for the owner

**DECIDED (owner, 2026-12-03 evening): all ten recommendations taken.**
   1. Posts 4/5 recut kept (decision 0 below).
   2. Post 4 title: "Every Bit Had a Price".
   3. Post 5 title: "Math Against the Clock".
   4. `math-against-the-clock.md` stays until posts 4 and 5 are drafted.
   5. Post 10 leads with 81% of links, then "about half" of code lines with its rule.
   6. R-700: "most of", full list restored (article.md done).
   7. Hamilton's note: "mid course", her written spelling (draft 05 done).
   8. Mission animation: MP4, not GIF.
   9. Cold-reader test of posts 3, 5 and 10 before publishing.
   10. "First": keep "not that we found"; cite Rankin 1972, Shape of Code 2025, AGC-Bench 2026 (drafts done).
   - Owner edits from the review doc (emoji opening for post 1, post 2 message, post 4 AI parallel deleted plus a worked-example idea, post 5's 2 s vs 4 s question, post 9 interactive deleted, post 10 §H deleted) are written at the top of each post's outline.
   - DECIDED (owner, 2026-12-03 late): the Rankin check prints the ratio counting **lines inside routines, 0.97-1.37x**; the whole-program 1.19-1.68x goes to the methods page with the reason (whole-program lines include erasable assignments, which hold no memory words).
   - DECIDED (owner, 2026-12-03 night): post 1 shows the Noto 3D rocket picture with an Apache-2.0 credit; post 11 keeps its one Apollo 12 sentence and prints "below Rankin once, by 3% (Luminary 069)"; post 10 cites the independent recount, now in the repo at `recount/`.

0. **DECIDED (2026-12-03): posts 4 and 5 recut along bits vs seconds.**
   - The old post 4 ("Every Calculation Had a Price") and post 5 ("Math in Slices") told one story twice: post 4 priced the math and handed over a "why the time mattered" bridge; post 5 opened by linking back to those prices to explain why they existed.
   - Now **post 5, "Math Against the Clock"**, carries the whole time thread: the price list → the two-second beat → priorities → slices (with Kepler's capped search beside the slicing that made the cap matter) → 1201/1202 → the restart → timetable vs priority. "Beat the clock" becomes a panel of the existing emulator, not a second tool.
   - **Post 4, "Every Bit Had a Price"**, keeps the precision thread: fixed point, Earth/Moon scales, short recipes, Encke, the AI-quantization closer.
   - Why not merge both whole: the result would carry two messages (bits and seconds) and about 60 beats. Bits are a property of the machine (Part 1); seconds lead straight into the landing (Part 2).
   - Trade-offs: post 5 becomes the longest outline (41 beats; if it reads long, cut §H the design comparison, not the price list); post 4 gets shorter and all its interactives are still to build (option: fold its recipes into post 2 and make it short).
   - Series count stays 12. Cross-references in posts 1-3, 11 and the methods lists are updated. Previous outlines: git a8d0942.

1. **DECIDED (owner, 2026-12-03): the series source is Virtual AGC, commit b2608ca** (github.com/virtualagc/virtualagc).
   - The chrislgarry mirror is no longer cited.
   - The two copies differ in about 20 file names per program (e.g. `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`). About one line in five differs in text, because Virtual AGC was re-proofread (punctuation, spacing, `DON'T` vs `DONT`, `(14D)` vs `(140)`).
   - So every quote must be found again in the Virtual AGC text, not just re-numbered.
   - Done so far: the egg viewer (all eggs re-located and re-verified; egg 1 now cites the program's table of contents, because the "BURN, BABY, BURN" heading line is not in Virtual AGC's file).
   - Posts 2, 3 and 11 already cite b2608ca. Still to move: the outlines' citations for posts 1, 4 and 10, and drafts 03-06.
2. **DECIDED (owner, 2026-12-03): the 81% vs 54% explanation lives in post 10.** Post 11 keeps a one-line pointer.
3. **DECIDED (owner, 2026-12-03): "code line" = definition A** for every whole-program number. The options, on Virtual AGC, Apollo 11 lunar module:
   - A. Not blank and not only a comment, whole program: **40,039** (command module 39,787).
   - B. A minus assembler directives (BANK, SETLOC, BLOCK, EBANK=, COUNT): 38,483 (post 7's rule; 38,675 was the mirror).
   - C. Lines inside routines the engine found (post 11's survival counts): 33,967, i.e. only 85% of A.
   - Chosen: **A**. Anyone can reproduce it with a text editor, it needs no engine and no directive list, and percentages then mean "of the program".
   - Studies that work routine by routine say "code lines inside routines" and give the 85% coverage once, on the methods page.
4. **Re-scan on one engine and one source: scans done 2026-12-03.**
   - All 15 programs were scanned on Virtual AGC b2608ca with GitGalaxy main fbe02c1647 (includes the AGC merge, #9977), into `live/rescan-fbe02c/` (see PROVENANCE.txt there).
   - **The merged engine changes nothing:** for all 15 programs the routines, line spans, call/jump links, data references and body shapes are identical to the d8f2a8175d scans. So post 11's numbers stand.
   - **Post 10's numbers move because of the source.** They came from the mirror, where Luminary 099 has 1,463 routines over 39,220 lines; Virtual AGC has 1,460 over 39,301.
   - **Post 10 re-run on Virtual AGC: done** ([before/after table](post10-virtual-agc-before-after.md); outputs in `live/sym-vagc/`). The reproducible sfs method (`sfs_pairs.py`, `SFS_ALIGN=1`) replaced the uncommitted local sfs edit.
   - **Headline numbers hold:** 967 shared names, 48% of names, 1,861 identical links (81%), 71% full twins, PINBALL 242 vs 243, P20-P25 2%. POWERED_FLIGHT_SUBROUTINES is 83% on Virtual AGC (81% on the mirror).
   - **What moves:** renamed files 11 -> 9 (RTB_OP_CODES and INTERPRETIVE_CONSTANTS have the same name in both programs on Virtual AGC); placement layer 80% -> 85%; link-length ratios 0.24-0.35 -> 0.25-0.35; name-blind matcher 1,169/1,463 -> 1,164/1,460.
   - **Claims to fix in post 10** (both sources): STCALL 254/207 counts comment mentions; as an instruction it is 246/200 (checked by hand). R60CSM/R60LEM keeps 5 layers, not 6. twins/FINDING.md says 47 name-only namesakes, but its own table says 45.
   - **54% on line definition A:** about 51-52% (CM->LM 20,452 of 39,787; LM->CM 20,786 of 40,039). Lines outside routines are only 37-40% shared.
   - **Tool fixes owed:**
     - `pair_files.py` hard-codes mirror file names.
     - `viewer_data.py` expects a `sufficient` flag that SFS_ALIGN output lacks.
     - `twin_layers.py`'s system-file list misses Virtual AGC's `PINBALL_GAME__BUTTONS_AND_LIGHTS`; run unchanged, it silently moves 235 pairs into "mission".
     - Patched copies are in `live/sym-vagc/_tools/`.
5. **The quiz (post 7).** The outline keeps it in the post as a pre-test, drops item 9 (it gives away post 8), and moves the P01 question to post 9.
6. **Two moved eggs need context in post 1.**
   - P37 (return to Earth) works only outside the Moon's sphere of influence. Did it run on Apollo 11?
   - The Saturn takeover applies "during the coasting phase of S-IVB attached" (after Earth orbit, not at launch). Was it ever used?
   - Both are placed with caveats in the Part 1 outline.
7. **Two viewers.** The twin viewer only takes index links (#p<n>); the lineage viewer takes routine names. Merge them, or give both name links.
   - DECIDED (owner, 2026-12-03 night): name links first. The twin viewer now takes `#r=NAME` (same name in both craft) or `#cm=CMNAME&lm=LMNAME`, and writes these to the address bar; old `#p<n>` links still work. Merging the two viewers is deferred.

## Errors found in the drafts (fix when writing)

- **02 (post 4):**
  - "239 SCALED AT" should be 194, in both copies.
  - "KEEP HONEST FOR SQRT" is in TIME_OF_FREE_FALL.agc:194, not INTERPRETER.agc.
  - POLY is at line 1027 in the mirror, not 995.
  - "XKFPNEW" in the mirror's Kepler comment is probably a transcription slip (Comanche has XKEPNEW).
- **03 (post 5):**
  - The software restart does not add one to the restart counter, REDOCTR (FRESH_START_AND_RESTART.agc:206). That line is on the hardware-restart path. The 1201/1202 restart enters at ENEMA (line 281).
  - Checkpoint counts: 03 says 120, 05 says 131. Both are right, but they count different things: 120 calls of one kind, plus 11 of two other kinds. Comanche's 111 needs a recount on the same rule.
- **03 / 02:** Comanche's comment says Kepler's wrapper "GUARANTEES NO INTERRUPTS". It actually works like a lock (one job at a time). "Slicing allowed, sharing not" still holds; word it carefully.
- **07 (post 11):**
  - "893 routines / 16%" counts twin code twice: 447 lunar module rows plus 446 command module rows.
  - "1,848 routines touched down all six times" includes 678 command module routines. The lunar module has only 1,460, so the sentence reads as impossible.
- **Transcriber headers:** shared_code/FINDING.md says 2 of Comanche's files were started from Luminary 131. The local copy has 3 such headers (INTERPRETER, P76, P32-P33).
- **08 (post 3) vs the egg viewer:** the margin quotes are cited about 14-17 lines apart. This is the transcription question (decision 1).

## New findings the outlines bring in

- **Post 9: the P01 guard appears between Apollo 8 and Apollo 11 (checked by hand 2026-12-03).**
  - Comanche 055's P01 entry, GTSCPSS, tests the "no P01" flag. If it is set: `TC POODOO` / `OCT 1521  # NODO ALARM FOR P01 - P11 ALREADY DONE` (IMU_CALIBRATION_AND_ALIGNMENT.agc:868-874). The alarm table lists 1521 as "P01 ILLEGALLY SELECTED" (ASSEMBLY_AND_OPERATION_INFORMATION.agc:948). P11, the launch program, sets the flag (P11.agc:225-226).
  - Colossus 237 (Apollo 8) GTSCPSS goes straight into the program, with no flag test and no 1521 anywhere.
  - Colossus 249 (Apollo 9) has no check either (per the Part 2-3 agent).
  - OPEN: whether Lovell's error caused the change (Hamilton interviews, change-request records).
- **Post 8:** the abort-allowed flag (LETABORT) is set in exactly one place, at descent ignition, and never again after landing. The engine-failure routine (COMFAIL) runs at priority 25, above navigation's 20, with its own restart checkpoint.
- **Post 2:** TRNSPSPD is interpreter code in the command module (ANGLFIND.agc:293) and machine code in the lunar module (ATTITUDE_MANEUVER_ROUTINE.agc:676). That is a real same-routine-both-ways pair, and a first data point for the memory-saving estimate. The interpreter itself is 99.7% identical in both spacecraft.
- **Post 4:** a price list for every conic routine: Kepler, Lambert, time-theta .292 s, time-radius .363 s, apsides .103 s (CONIC_SUBROUTINES.agc:302/411/528).
- **Post 1:** P68 sets the on-the-surface flag (THE_LUNAR_LANDING.agc:298), and SERVICER asks "ARE WE ON THE SURFACE?" (SERVICER.agc:208). Two moved eggs become one small story.
- **Post 10:** the closer from apollo12/FINDING.md: 8 twin routines changed together in Apollo 12, the same edit made in both spacecraft.
- **Post 12:** ELVIRA and ZERLINA, two counters in P64, probably named for Don Giovanni.

## Post 12, The People in the Code (built; draft 10)

Built as an interactive piece: [draft](../10-the-people-in-the-code.md), [viewer](../../eggs/index.html).

- **Message:** the programmers left themselves in the code.
- **Opening:** NOLI SE TANGERE under BURN, BABY, BURN; then "TEMPORARY, I HOPE HOPE HOPE", which flew.
- **Four voices**, one paragraph each, with the best two or three quotes:
  - childish jokes (22 eggs)
  - grand quotes (7)
  - thinking out loud (13)
  - snark (10)
- **The viewer**, embedded.
- **"Shared along with the code":** the jokes in both programs (Blair-Smith, SORRY., Shakespeare, MR.KLEAN, LET:S SEE YOU DO). Links to post 10.
- **Closer:** none of it was needed to fly, and it went anyway. Alternatives are in the draft.
- **Receives** from post 3 the five margin quotes the Part 1 outline hands over. Three are already eggs 60-62; add the other two as eggs if wanted.
- **OPEN:**
  - Sources for the Don Giovanni and Eliot readings.
  - The transcription choice (the viewer uses the mirror).
- The "weight of it" eggs are now placed in posts 1, 6 and 8 (see each outline). Their numbers are retired in `tools/eggs_data.py`.
