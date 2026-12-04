# Part 4 "The code as a record": outlines for posts 10 and 11, and the series "How we measured" page

Repo read: `live/sym-blog10/` (article.md, blog/07-frequent-flyers.md, every `*/FINDING.md`, the drafts 03-09 and math-against-the-clock.md for the methods page). AGC quotes checked against Virtual AGC commit b2608ca (`live/apollo12/virtualagc/Comanche055/*.agc` and `Luminary099/*.agc`; the series source, owner decision 2026-12-03). File names and line numbers below are that repository's.

**Source (DECIDED, owner 2026-12-03):** every post cites Virtual AGC b2608ca (link form `https://github.com/virtualagc/virtualagc/blob/b2608ca/<Prog>/<file>#L<a>-L<b>`). This outline was first written against the chrislgarry/Apollo-11 mirror; its citations and quotes have been moved to Virtual AGC and re-checked against that text. Post 10's numbers were measured on the mirror and are being re-run on Virtual AGC (see `post10-virtual-agc-before-after.md`); numbers known to move are marked `<!-- NUMBERS: re-run -->`.

---

## Post 10. Two Spacecraft, One Program

**DRAFTED 2026-12-03:** new file `blog/11-two-spacecraft-one-program.md` (commit ce82412); `article.md` unchanged and still the source for post 8 and the methods page. The draft supersedes this outline where they differ: whole-program sizes; POWERED_FLIGHT 81%; 21 CM-only files; hand-reading counts moved to methods; Figure 4 redrawn by `tools/fig4_png.py` (48 files). Open: the 87-93% label-by-label figure comes from the independent recount (handoffs/agc-apollo-independent-recount-2026-12-03.md), not a repo output; viewer pair links break on rebuild (decision 7).

**OWNER EDITS (review doc, 2026-12-03 evening; follow these over anything below):**
- DECIDED: lead with 81% of links ("of the links between routines GitGalaxy finds in both programs"), then "about half" of code lines with its rule stated (51.4% / 52.3%; 45% counting same-named files only).
- DECIDED: R-700 claim softened to "most of" with the report's full list restored (done in article.md).
- DELETED by owner: §H "Did the twins last? Apollo 12". The post ends at §G. The Apollo 12 finding (8 twin routines changed together; 645 of 690 full twins still identical) is unplaced; at most one line in post 11 §D if wanted.

### 1. Title / subtitle
- **Title:** Two Spacecraft, One Program (keep).
- **Subtitle (SUGGESTED, replaces "Draft framework"):** "Apollo 11's command module and lunar module ran two programs. Underneath, they were one operating system with two different missions on top."

### 2. Message and reader takeaway
- **Message:** Apollo 11's two flight programs are one shared system (executive, interpreter, restarts, display, orbit math), with a mission layer for each vehicle on top, and the places where they differ show exactly where the two jobs differed.
- **Reader takeaway:** "The two Apollo 11 computers ran the same operating system. About half of each program is the same code, wired the same way. The other half is where landing on the Moon and coming home through the atmosphere needed different software. MIT built a product line in 1969."

### 3. Opening (hook)
**Recommended (SUGGESTED, new): Pinball, the program the crews typed into.** In both spacecraft, the program that ran the keyboard and display (Pinball) has 242 vs 243 routines and 2,387 vs 2,385 lines, and links to 15 other files in each program (article.md "The shared skeleton", scan23). Scene: on 20 July Aldrin keyed Verb 16 Noun 68 in Eagle (a one-line link to post 6, which owns the scene), while overhead Columbia's computer ran the same keys, the same verb/noun grammar and, measured routine by routine, the same program. (Do not put Collins at the keyboard at touchdown: he was on relay, "I was missing all the action" (ALSJ 102:58:12), and the first P22 update to search for Eagle came at 103:06:11. Fact check 2026-12-03.) Then turn: "Two crews, two computers, two programs, and underneath them, one piece of software."
- Alternative hooks the draft offers: the product-line reading ("a software engineer's reading of the Apollo source as a product line, decades before the term existed"); the raw-vs-aligned call-graph reveal (Figures 1 to 2a) as a visual hook.
- RESOLVED 2026-12-03 (fact check): not safe. Collins was in orbit on relay at touchdown; his P22 searches began on the next pass. The hook now says "Columbia's computer ran the same Pinball"; if a crew action is wanted, use Collins's P22 search on the next pass (ALSJ a11.postland, 103:06:11).

### 4. Paragraph outline

**A. Two programs, one system (thesis)**
- ¶1 Hook (above): Pinball, the same in both craft.
- ¶2 Set-up: Apollo 11 carried two identical computers (link post 1 for the hardware) running Comanche 055 (command module, *Columbia*) and Luminary 099 (lunar module, *Eagle*). Sizes side by side, from article.md's table: routines 1,532 vs 1,463; lines inside routines 38,575 vs 39,220; call and jump links 3,868 vs 3,964; source files 85 vs 89 <!-- NUMBERS: re-run -->. Point: they *look* like two programs of the same size.
- ¶3 Thesis sentence (draft line 8): "measured routine by routine they are one shared operating system with two different mission layers on top." Give the two headline numbers in plain words (see ¶9-¶10 for the definitions): about half of each program's code lines are also in the other (54%, shared_code/FINDING.md), and where both programs have the same routine, 81% of the connections between routines are identical (article.md).
- ¶4 What "the same" means in this post: the draft's three tests in plain words. *Same parts*: the same routines under the same names. *Same wiring*: they call and jump to each other the same way. *Same proportions*: matching files are the same size. One sentence on how it was measured (GitGalaxy read every routine, call and jump; blind hand readings agree on 8,860 of 8,861 calls), then link the methods page.

**B. The shared skeleton**
- ¶5 Same parts: 967 routine names appear in both programs (article.md). Per-file overlap chart (Figure 4, `figures/4_file_overlap.png`, 47 files with routines in both <!-- NUMBERS: re-run -->): system files at the top (EXECUTIVE, WAITLIST, INTERPRETER, PINBALL), mission programs (P20-P25, P30-P37, P40-P47) at the bottom. Reader instruction: "read the chart top to bottom: the operating system, then the missions."
- ¶6 What exactly is shared, in plain terms (shared_code/FINDING.md, Comanche 055 vs Luminary 099, share of code lines): the interpreter 99.7%, the executive 99%, the waitlist, restarts and self-check identical, Pinball 98%, conic subroutines 98%, orbital integration 96%, telemetry identical, rendezvous targeting P32-P35 91-93%. The article.md list says the same thing by routine: EXECUTIVE, the self-check, restarts, stable orbit, time of free fall and latitude/longitude identical routine for routine; WAITLIST, the INTERPRETER and IMU mode switching 94-96% the same. Use one of the two lists, not both (SUGGESTED: the shared_code line shares, because the reader has just been given "half the code lines").
- ¶7 (CORRECTED 2026-12-03 review: "ELEVEN" is stale in BOTH programs, COREINC 12; LM has 8 sets; the comment is in Sundance, so it shows common descent, not LM copying CM) A carried-over comment as proof of copying (link only; post 5 owns the fact): the lunar module's Executive says `SEVEN SETS OF ELEVEN REGISTERS EACH.` (Luminary099 `EXECUTIVE.agc:162`; Comanche055 `EXECUTIVE.agc:163`, same text). True for the command module, out of date for the lunar module, which had eight sets of twelve. One sentence, link to post 5.
- ¶8 History agrees: MIT's final report R-700 ("MIT's Role in Project Apollo", 1971) says the 1964-67 test ropes each "contained various interface routines common to all": INTERPRETER, EXECUTIVE, WAITLIST, phase table maintenance, fresh start and restart, T4RUPT with DSKY servicing, uplink and downlink, alarm and abort, inflight alignment, PINBALL and self-check (R-700 **Vol. I**, Hand, ed., Oct 1971, **p. 148**; article.md "History and prior work" cites Vol. III and must be corrected). The routines are from 1964-67 system-test ropes built for prelaunch checkout. The draft's list silently drops six of the report's routines: IMU turn-on, failure monitor, optics servicing, IMU mode switching, optics marking, extended verbs. Restore them; most are shared layer too (IMU mode switching is 94-96% the same, ¶6). OWNER: with the full list, does "almost exactly the shared layer the scan finds" still hold, or say "most of it"? Caveat in the same paragraph: the report describes the test ropes (AURORA for the LM, SUNDIAL for the CM), not Comanche and Luminary. OPEN: quote checked in R-700 itself before use (draft says "check each source before citing").

**C. How alike: two numbers, two questions (the CM-LM reconciliation lives here)**
- ¶9 Same wiring: between the 967 shared routines, 1,861 links are identical, 209 exist only in Comanche and 225 only in Luminary <!-- NUMBERS: re-run -->: 1,861 of 2,295, **81%** (article.md "The shared skeleton").
- ¶10 **The reconciliation paragraph (the one home for it; post 11 links here).** **State the rule before the number (recount 2026-12-03).** The 54% was measured on the mirror with a different line rule and moves to about 51-52% on definition A <!-- NUMBERS: re-run -->. An independent blind recount on the same def-A lines gets **45%** in order (file to file or whole program) and **64%** if every matching line anywhere counts once (an upper bound that credits common one-liners such as `TC INTPRET`). Our tool's number sits between them; the scripts re-run (branch vagc-tools) is explaining the gap. Until it is explained, post 10 should lead with the rule ("lines found, in the same order, in the partner file"), and may give the range "between 45% and 64% depending on how strictly you match; about half" rather than a single figure. Same for the 81%: say "of the links between routines GitGalaxy finds in both programs" (967 shared names under its routine rule; a label-by-label count gives 730 to 1,986 shared names and 87-93% identical links, so the conclusion holds under every rule tried). Plain version to draft from:
  "You will also see us say the two programs share about half their code (54%). Both numbers are right, because they measure different things. The **54%** is about *code lines*: take every line of instructions in the command module program (comments and blank lines removed, 33,418 lines), compare each file in order with its partner file in the lunar module program, and count the lines found there too: 18,093, or 54.1%; the other direction gives 54.0% (shared_code/FINDING.md). It counts the *whole* program, including the half that flies one particular vehicle (autopilots, re-entry, landing), which has almost nothing in common with the other craft. The **81%** is about *connections*, and only *inside the shared part*: of the calls and jumps that run between two routines both programs have (967 shared names), 81% are present in both. It leaves out every routine only one program has, and it ignores what the instructions say. So: half of the code is shared, and within the shared half the wiring is almost all the same."
  Optional third number for completeness (methods page, not this paragraph): routine names, 967 shared of 2,028 distinct names = 48% overall, 94-100% in the system files (article.md "Before publication" headline decision).
- ¶11 Same proportions and "twins": 691 of the 967 shared-name pairs (71%) are full twins, same name and the same code text or body shape; 82% in the system files, 50% in mission and guidance code (twins/FINDING.md). One sentence on the stability order: where both programs have a routine's neighbours, 95% of its call links survive; comments outlive code text (89% vs 76% <!-- NUMBERS: re-run -->), because "nothing forces a comment to change, so the teams carried the comment across as the spec" (twins/FINDING.md "What it says" 2). The full layer table goes to the methods page.

**D. The pictures: two hairballs that turn out to be one map**
- ¶12 Figure 1 (raw layouts, `figures/1_raw.png`): two dense hairballs that don't look alike. Explain in one line why: a force layout lands the same structure in a different place each time.
- ¶13 Figure 2a (`figures/2_luminary_on_comanche_sfs.png`): a matcher that never reads names (sfs) pairs 1,169 of Luminary's 1,463 routines with Comanche routines; of the pairs whose names can be checked, 85% (694 of 820) come out right <!-- NUMBERS: re-run -->. Placed on Comanche's layout, Luminary takes Comanche's shape. Figure 3a (`figures/3_comanche_on_luminary_sfs.png`) the reverse: 1,166 of 1,532 <!-- NUMBERS: re-run -->, so the alignment doesn't favour one side.
- ¶14 The check that this isn't built in: transplanted links are a quarter to a third as long as random pinning (real/random 0.24-0.35; 1,000 shuffles, none closer than 0.34-0.42; 24-42 standard deviations), and only 1.1-1.4 times a program's own native link length (0.093 Comanche, 0.100 Luminary) <!-- NUMBERS: re-run --> (article.md "Figures", `link_length_vs_random.json`). Plain line: "a program's wiring, drawn on its twin's map, stays almost as tidy as on its own." The name-matched figures (2b, 3b) and the full table go to the methods page.

**E. Where the symmetry breaks, and why (four kinds, told big to small: from the job to the programmer's habit)**
- ¶15 Frame: every asymmetry traces to a real difference in the source; four kinds, from "different job" to "different handwriting".
- ¶16 **Kind 1, different missions, different code (tell first: it is the largest).** What has no counterpart at all: 22 Comanche files and 26 Luminary files <!-- NUMBERS: re-run --> after pairing renamed files (article.md "Renamed files"): re-entry, thrust-vector control and the CSM autopilot on one side; landing, ascent, throttle and the LM autopilot on the other. Share of code lines (shared_code/FINDING.md): CM RCS and TVC autopilots, jet selection, AUTOMATIC_MANEUVERS 0-14%; REENTRY_CONTROL, CM_ENTRY_DIGITAL_AUTOPILOT and P61-P67 1-11%; P40-P47 19%; sextant marking and the CM's own P20-P25 10-18%; the LM's landing programs are the mirror image. The rendezvous programs P20-P25 share only 2% of their labels (article.md). Name the LM-only files a general reader enjoys: `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, `THE_LUNAR_LANDING.agc` (file names only; the joke itself is post 12's).
- ¶17 **Kind 2, same entry, a vehicle-specific body (the showcase example).** GIMBAL_LOCK_AVOIDANCE, side by side:
  - Comanche055 `GIMBAL_LOCK_AVOIDANCE.agc:41-43`:
    ```
    # DETECTING GIMBAL LOCK
    LOCSKIRT	EQUALS	WCALC
    WCALC		LXC,1	DLOAD*
    ```
    and line 65: `STORE	BIASTEMP	# ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT`; `QUADROT` (line 83) is the `ROTATION MATRIX FROM S/C AXES TO CONTROL` with `(X ROT = -7.25 DEG)` (line 86).
  - Luminary099 `GIMBAL_LOCK_AVOIDANCE.agc:40-47`:
    ```
    # DETECTING GIMBAL LOCK
    LOCSKIRT	EQUALS	NOGIMLOC

    NOGIMLOC	SET
    			CALCMAN3
    WCALC		LXC,1	DLOAD*
    			RATEINDX	# CHOOSE THE DESIRED MANEUVER RATE
    			ARATE,1		# FROM A LIST OF FOUR
    ```
    (Line 42 is blank in the source; the draft's excerpt drops it.)
  - Point: one entry name for the rest of the program, two vehicle-tuned bodies. The Luminary version sets "no final roll" first and has no axis rotation and no bias.
  - Human-scale detail: the rate menus. Comanche `ARATE` (lines 72-78): .05, .2, .5, 2 DEG/SEC. Luminary `ARATE` (lines 69-75): 0.2, 0.5, 2.0, 10.0 DEG/SEC. The light lunar module could turn five times faster than the command module's fastest choice; the command module had a slow 0.05°/s setting the LM doesn't offer. OPEN: one sentence on *why* (mass, inertia, the CSM's role as a stable platform) needs a source; do not explain without one.
  - Footnote-grade fact: despite the header "DETECTING GIMBAL LOCK", neither file contains a gimbal-lock check in this release; and the per-file chart's 0% for this file is a naming effect (the shared code sits under a different entry label).
- ¶18 (CORRECTED 2026-12-03 review: the CM reaches the same transform through *SMNB*/*NBSM*/TRG*NBSM; only three entries are unused, so not "idle") **Kind 3, same code, used differently.** POWERED_FLIGHT_SUBROUTINES is 83% the same source (article.md; 83% on Virtual AGC by 4-token shingle containment, see the before/after table). Both programs contain the coordinate-conversion helpers `CDU*SMNB`, `TRG*SMNB`, `CDU*NBSM` (Comanche lines 192, 196, 205; Luminary lines 179, 183, 192). In Luminary, landing, alignment and rendezvous code calls them (11 non-comment mentions outside the file, grep on the mirror; re-count on Virtual AGC <!-- NUMBERS: re-run -->); in Comanche the only mention outside the file is a comment (`P20-P25.agc:1641`, `# VECTOR FOR TRG*SMNB INTO MPAC`). Same code on board, idle in one craft. Point: the shared library was carried whole, even the parts one craft never called.
- ¶19 **Kind 4, same algorithm, different handwriting (close the section on it).** CONIC_SUBROUTINES, the Kepler loop, the same spot:
  - Comanche055 `CONIC_SUBROUTINES.agc:801-804`: `STCALL	T` / `BRNCHCTR` / `NEGTOVFL	STCALL	XMIN` / `CMNTOVFL`.
  - Luminary099 `CONIC_SUBROUTINES.agc:812-817`: `STORE	T` / `GOTO` / `BRNCHCTR` / `NEGTOVFL	STORE	XMIN` / `GOTO` / `CMNTOVFL`.
  - Comanche's file has 13 `STCALL`s, Luminary's 2 (count matches the draft; CONIC's code is identical on Virtual AGC); 11 places where Comanche writes `STCALL` and Luminary `STORE` + `GOTO`; whole programs 254 vs 207 <!-- NUMBERS: re-run --> (254/207 counts lines mentioning STCALL, comments included; as an instruction 246/200, both sources). Also explains why Comanche's CONIC has 6 more routines (each `STCALL` leaves a return point, which our scanner counts).
  - Second handwriting example (from twins/FINDING.md, "annotated namesake"): `TRNSPSPD`. Both files carry the same three-line header comment on `TRANSPOS` ("TRANSPOS TRANSPOSES A 3X3 MATRIX … AND LEAVES RESULT IN PD LIST … MATRIX ADDRESS IN XR1": Comanche `ANGLFIND.agc:291-293`, Luminary `ATTITUDE_MANEUVER_ROUTINE.agc:675-677`). Then Comanche does the transpose in interpretive code (`TRNSPSPD	DLOAD	PDDL		# ENTER WITH MATRIX IN PD LIST`, `ANGLFIND.agc:298`), and Luminary drops to machine code (`TRNSPSPD	EXIT			# ENTER WITH MATRIX AT 0 IN PD LIST`, `ATTITUDE_MANEUVER_ROUTINE.agc:682`, then nine `INDEX FIXLOC` / `DXCH` pairs). Same specification, rewritten underneath. Link post 2 (the interpreter) for what "interpretive" means. Note the entry comments differ slightly ("IN PD LIST" vs "AT 0 IN PD LIST"); the twin study's "same comment" is the header block.
- ¶20 (CORRECTED 2026-12-03 review: STCALL is a CM-line change between Colossus 249 and Comanche 045, not two teams' habits; wrap sentence cut) Short wrap of section E: "The differences sit where the jobs differed (landing vs re-entry), plus a few fingerprints of two teams' habits" (draft story beat).

**F. Renamed, not different (one paragraph; table to the methods page)**
- ¶21 Some differences are only names. Eleven <!-- NUMBERS: re-run --> files the name match missed pair up on their code: four <!-- NUMBERS: re-run --> renamed with code intact (e.g. `P32-P33,_P72-P73` ↔ `P32-P35,_P72-P75`), one absorbed (STAR_TABLES inside CONTROLLED_CONSTANTS), one split in two (IMU_CALIBRATION_AND_ALIGNMENT), four rewritten for the other vehicle (SXTMARK sextant ↔ AOTMARK alignment telescope; CSM_GEOMETRY ↔ LEM_GEOMETRY; SERVICER207 ↔ SERVICER; S-band antenna). Routine-level renames: `R60CSM` ↔ `R60LEM` (Comanche `R60,R62.agc:50`, Luminary `R60,R62.agc:113`; "the same attitude-maneuver routine, renamed per vehicle; 6 layers kept" <!-- NUMBERS: re-run --> (5 on both sources)), `R62DISP` ↔ `R62FLASH`, `P40BLNKR` ↔ `P41BLANK` (twins/FINDING.md 5). One sentence, then point to the twin viewer.

**G. Read them yourself (interactive)**
- ¶22 The twin viewer (`viewer/index.html`): pick a file, a kind of pair, or search a name; it shows the measurements first, then both listings. Three suggested pairs to open: `LOCSKIRT`/`WCALC` (kind 2), `TRNSPSPD` (handwriting), `R60CSM` ↔ `R60LEM` (renamed twin). See section 5 below for link format.

**H. Did the twins last? Four months later (Apollo 12; placed here, see the decision below)**
- ¶23 Apollo 12 flew in November 1969 with Comanche 067 and Luminary 116. Of the 572 Apollo 11 full twins that sfs pairs, 542 (95%) are paired again in Apollo 12; 629 of the 691 full twins have instruction text unchanged in both programs (apollo12/FINDING.md).
- ¶24 The strongest evidence that it was run as one system: 8 twins **changed together**, identical in Apollo 11 and identical again in Apollo 12, so the same edit went into both programs: DNDUMP, TESTLOOP, USEMAXDT, INTMCTBS, ERCOM, DSPCOM3, DSPFMEM, CHARALRM. 5 diverged (MAKEPLAY, PROG21, GOMANUR, GAMCOMP, PROCKEY). Caveat in the same paragraph: Comanche 067 is a reconstruction ("Created from Comanche 055"); its instructions match the flown rope, but its names and comments were copied, so this is a statement about code, not names.

**Decision on apollo12/FINDING.md:** it belongs in **post 10**, as the closing section. Its question is "does the CM-LM symmetry hold over time", and its best fact (the same edit made in both programs) is direct evidence for post 10's thesis. Post 11 takes from it only the one fact about the recycling story: the lunar module's stable-orbit programs P38/P39 (and P78/P79) are gone from Luminary 116 (no STABLE_ORBIT file), while the command module kept them. Post 11 already has that removal in its later_missions data (STABLE_ORBIT 4.4% present in Luminary 210).

### 5. Interactive / figures
| Where | What | Reader does | Status |
|---|---|---|---|
| ¶5 | Figure 4, per-file overlap (`figures/4_file_overlap.png`) | reads system files at top, mission at bottom | exists |
| ¶12-¶13 | Figures 1, 2a, 3a: raw, then aligned by structure | compares the "before" and "after" | exist (rendered from pre-merge engine d8f2a8175d on the mirror; re-render from the Virtual AGC re-run in `live/sym-vagc/figures/`) |
| ¶17-¶19 | Side-by-side source excerpts: LOCSKIRT, CONIC STCALL, TRNSPSPD | reads two listings | text exists in article.md (LOCSKIRT, CONIC); TRNSPSPD needs adding |
| ¶22 | Twin viewer `viewer/index.html` (3.7 MB data.json) | picks a pair, reads layer scores then code | exists; deep links are index-based (`#p<n>`), so the suggested pairs need their index looked up or a name-based hash added |
| optional | Small diagram: "one system, two mission layers" (a stacked block: shared base, two towers) | sees the thesis at a glance | NEW, needs drawing |

NEW idea: the lineage viewer (post 11) already supports name links (`#Comanche055/LOCSKIRT@Luminary099`). Either give the twin viewer name-based hashes, or use the lineage viewer for post 10's links too, and keep the twin viewer for its layer scores. Decide before both go live, so readers don't meet two nearly identical tools.

### 6. Closer
Last beat: ¶24 (same edit, both programs, four months later). Then the bridge: "Apollo 12 was not a new program either. Nor was Apollo 11. Most of the code in both spacecraft had flown before, and most of it flew again. Next: Frequent Flyers." Optional last line: the time-of-free-fall comment ("THE TFF ROUTINES NEVER KNOW WHICH ORIGIN APPLIES") as a teaser for post 11's opening.

### 7. Owns / links out
- **Owns:** CM vs LM symmetry in Apollo 11: program sizes table; 967 shared names; 81% identical links; 71% full twins (82%/50%); the shared/unshared breakdown by area (line shares from shared_code); the call-graph alignment and link-length test (headline numbers); the four kinds of break with their excerpts; renamed twins; Apollo 12 twin survival; **the 81%-vs-54% reconciliation paragraph** (¶10).
- **Links out:** post 1 (hardware, memory sizes, Hamilton); post 2 (interpreter, for TRNSPSPD); post 5 (the "SEVEN SETS" comment, the executive); post 6 (V16N68 scene, if the hook uses it); post 11 (sharing across missions, the LM-to-CM crossing); post 12 (the people and jokes, both spacecraft); methods page (layer table, name-matched figures, renamed-files table, corrections, prior work).

### 8. Moves out (from article.md)
| Material | Goes to |
|---|---|
| "Leaving the Moon: how long is the unhappy path?" (LETABORT, P70/P71 439 lines/319 instructions, DVMON, COMFAIL listing, Verb 97) | post 8 |
| Easter-egg viewer paragraph (51 lines, BURN BABY BURN, ENEMA, KLEENEX...) | post 12 |
| "The artifact" block (Hamilton, 4 KB/72 KB, phone photo, "software engineering" term) and "Audio artifacts" | post 1 (already covered there) |
| "In which layers are the twins twins?": full layer table and kind table | methods page (summary table) and twins/FINDING.md (full); post 10 keeps two sentences (¶11) |
| "Renamed files" table (11 counterparts, code/name scores) | methods page (as the file-pairing step behind Figure 4); post 10 keeps ¶21 |
| Name-matched Figures 2b/3b and the full link-length table | methods page |
| "How we measured it" (scanner, routine rule, 39 blind answer keys, 8,860/8,861 calls, 5,826/5,838 jumps) | methods page; post 10 keeps one sentence |
| "Corrections and caveats" (PINBALL 16→15, FALTON 20→14/10, R60CALL 212→46 lines; routine-count rules; PREDICT3; STCALL inflation) | methods page, "Corrections" |
| "History and prior work": novelty, BinDiff, origin analysis, clone-and-own, network alignment, JUXT, Averill, unverified list | methods page "Prior work"; post 10 keeps the R-700 quote (¶8) and may keep one sentence: "Virtual AGC notes the overlap but publishes no comparison" |
| Gemini second readings, "Before publication" checklist | stays in draft notes / methods page provenance |

### 9. Ideas and gaps
- **OPEN, blocker (being closed):** every post 10 number in the draft is from the pre-merge engine d8f2a8175d on the mirror. The re-run on Virtual AGC b2608ca with merged engine fbe02c1647 (PR #9977) is done (`post10-virtual-agc-before-after.md`); its numbers are to be applied to the draft.
- **DECIDED:** one source copy, Virtual AGC b2608ca (owner 2026-12-03). Post 10 was re-run on it (81% holds; `post10-virtual-agc-before-after.md`), so the 54% and 81% in ¶10 now come from the same copy.
- **OPEN:** three different "line" counts for the same program: lines inside routines 39,220 (post 10, LM), code lines 33,967 (post 11, b2608ca, comments and blanks removed), code lines 38,675 (post 7, also removes directives). The methods page must define "code line" once and explain the gap, or the posts must use one count.
- **OPEN:** headline measure (draft checklist): 81% links vs 48% names vs 54% lines. Recommendation: lead with "about half the code" (plain, whole program), then 81% as "and the shared half is wired the same".
- **OPEN:** the 94-96% for WAITLIST/INTERPRETER/IMU mode switching: say what measure (routine names per file?); shared_code gives interpreter 99.7% of lines. Use one.
- **OPEN:** R-700 quote, Retread note ("from writing CM code to writing LM code", Virtual AGC Luminary page), and the Eyles-review "identical" wording: all marked "check each source before citing" in the draft.
- **OPEN:** `GENSCR` ↔ `DDV/BDDV` (twins "To check"): maybe a routine-boundary effect; keep out of the post until checked.
- **NEW:** the TFF comment differs by one comma between the craft: Comanche "SUPPLIES RONE, VONE AND 1/SQRT(MU)" (`TIME_OF_FREE_FALL.agc:40`) vs Luminary "RONE, VONE, AND 1/SQRT(MU)" (line 39). Present in both transcriptions; not worth a beat unless checked against the scans.
- **NEW:** a "spot the difference" mini-quiz at section E: show four routine pairs, reader guesses which kind of break each is, reveal. Cheap (text only), fits the twin viewer.
- **NEW (CORRECTED 2026-12-03: common descent from Sundance, not LM from CM):** the "SEVEN SETS" comment (¶7) is a carried-over comment, the clearest single sign the LM code came from the CM code. Post 5 owns it as a scheduler fact; post 10 can use it as a copying fact with a link. Confirm with post 5's author that both uses are fine.
- **GAP:** the draft never says *who* kept the two lines in step (a shared-code process). Draft: "No source found describes how a shared-code change was carried from one line to the other." The Apollo 12 "changed together" list (¶24) is the evidence we have; say plainly that no document describing the process was found.

---

## Post 11. Frequent Flyers

**DRAFTED 2026-12-03:** `blog/07-frequent-flyers.md` (commit 5f89bce). The draft supersedes this outline where they differ: P32-P33 transfer 85% / 87% holds on definition A too; STARTP66 already exists in Luminary 099 (reworked for the J missions, not added); transcriber headers are 3 (INTERPRETER, P32-P33, P76), not 2. Open owner questions: keep the one Apollo 12 sentence in §D (stable-orbit file gone by Luminary 116)?; print "below Rankin once, by 3% (Luminary 069)"?

### 1. Title / subtitle
- **Title:** Frequent Flyers (keep).
- **Subtitle (SUGGESTED, shorter):** "Apollo's software was recycled, not rewritten: most of Apollo 11's code had flown before, and most of it flew again." (The draft's subtitle also lists "what the two spacecraft shared"; drop it, because post 10 now owns that.)

### 2. Message and reader takeaway
- **Message:** Apollo's flight software was a pair of long-lived programs edited release by release, not a new program per mission, so most of Apollo 11's code had already flown and most of it kept flying until Apollo 17.
- **Reader takeaway:** "91% of Apollo 11's command module code was already in Apollo 8, and 91% of its lunar module code was still on the Moon with Apollo 15-17. Some routines went to the Moon sixteen times. MIT's own 1972 records agree with the count."

### 3. Opening (hook)
Keep the draft's opening, tightened: the time-of-free-fall routine `CALCTFF` went to the Moon sixteen times, in both spacecraft, on every lunar mission we can check, with every one of its code lines on board. Its comment says why it travelled so well:
> `THE TFF SUBROUTINES MAY BE USED IN EITHER EARTH OR MOON CENTERED COORDINATES. THE TFF ROUTINES NEVER`
> `KNOW WHICH ORIGIN APPLIES. IT IS THE USER WHO KNOWS, AND WHO SUPPLIES  RONE, VONE, AND 1/SQRT(MU) AT THE`
>
> Luminary099 `TIME_OF_FREE_FALL.agc:38-39` (as the draft's link says; Virtual AGC's spacing kept, single space after the full stops, two before RONE). `CALCTFF` itself: Luminary099 `TIME_OF_FREE_FALL.agc:393`, Comanche055 `TIME_OF_FREE_FALL.agc:411`, `CALCTFF		CLEAR			# ENTER WITH RTERM IN MPAC`.

Then the turn (draft ¶1): it is tempting to think the software was built for Apollo 11, like a rocket stage built for one flight. It wasn't.

SUGGESTED alternative: open on the 91% first ("When Apollo 8 left for the Moon in December 1968, its computer already held 91% of the code that would fly Apollo 11 seven months later"), then CALCTFF. The CALCTFF quote is the stronger image; keep it first.

### 4. Paragraph outline

**A. The code that kept flying**
- ¶1 Hook: CALCTFF, sixteen trips, the comment (above).
- ¶2 The turn: not written for Apollo 11. Three numbers, each in one plain line (draft "At a glance", later/earlier FINDING): Apollo 8's command module program (Colossus 237, December 1968) already held **92%** of Apollo 11's command module code lines (91.7%: 30,631 of 33,418); Apollo 10's lunar module program (Luminary 069) held **93%** of Apollo 11's lunar module code lines (31,719 of 33,967); Apollo 15-17's lunar module (Luminary 210) still held **91%** (30,939 of 33,967).
- ¶3 Promise of the post: how much carried over, what changed, what crossed between the spacecraft, which routines flew most, and a viewer at the end. "At a glance" table goes here (move the CM-LM sharing row out; see section E).

**B. Recycling was the plan**
- ¶4 MIT kept two growing programs, one per spacecraft, and released a new revision for each flight. Rankin (1972 MIT Sloan thesis): each release was "previous assemblies … modified and augmented with new programs to meet these requirements". OPEN: page number for the quote.
- ¶5 Rankin's table as a flight log for the software: from ECLIPSE (December 1963) through Sundance (Apollo 9), about **143,000** new words coded, though each release held only about 40,000. Code was written, tested, replaced and written again. After that, changes per flight were small: 110 new words from Colossus 2 (Apollo 10) to Colossus 2A (Apollo 11), 215 to Apollo 12, 34 to Apollo 13 (draft section 1). OPEN: "34 to Apollo 13" vs rankin_check table (Comanche 072 = 249 cumulative from Apollo 11, so 249 - 215 = 34: consistent; note it is the 2C-to-2D step).
- ¶6 The family names (draft list): CM Colossus (Apollo 8, 9) → Colossus 2 "Comanche" (Apollo 10-13 and 14, source lost) → Colossus 3 "Artemis" (15-17) → Skylark (Skylab, Apollo-Soyuz); LM Sundance (Apollo 9) → Luminary (10-17). Figure: our own redrawn family tree (Rankin Figure 6 cannot be copied; see Ideas).

**C. Before Apollo 11: 91% already written**
- ¶7 Chart `img/07-lineage.svg`, read from the middle: Apollo 11 = 100% by definition, earlier programs to the left, later to the right.
- ¶8 Command module: Colossus 237 (Apollo 8) 91%, Colossus 249 (Apollo 9) 92%; Comanche 045 (Apollo 10) 99.3%, but it is a reconstruction built from the Apollo 11 program, so near 100% by construction.
- ¶9 Lunar module: Luminary 069 (Apollo 10) 93% (Apollo 10 actually flew LUM69 revision 2, which added a new lunar gravity model and changed 2 of 36 banks; its source does not survive; Virtual AGC Luminary page; Luminary Memo #75). Sundance (Apollo 9) 78%, but an unconfirmed reconstruction (hollow dot; read as an upper bound, rankin_check).
- ¶10 What was new for the first landing (the last 7-8%):
  - LM: `LUNAR_LANDING_GUIDANCE_EQUATIONS` 340 new lines (35% of the file); `TRIM_GIMBAL_CONTROL_SYSTEM` (131 new lines), `R31` (123), `POWERED_FLIGHT_SUBROUTINES` (114); `FLESHPOT`, 108 lines, absent from Luminary 069. Its comment: `# ROUTINE FLESHPOT COMPUTES THE BODY-STABLE MEMBER TRANSFORMATION MATRIX (COMMONLY CALLED XNB) AND STORES` (Luminary099 `POWERED_FLIGHT_SUBROUTINES.agc:315`, as the draft says). Keep the draft's EDITOR caution: say "the routine is new", not "the capability is new".
  - CM: the CSI/CDH rendezvous programs P32-P33 (832 of 851 lines new vs Colossus 249; 838 vs Colossus 237) and about half of the TVC autopilot (`TVCDAPS` 273 new lines incl. the 146-line `PRECOMP`; `TVCINITIALIZE` 103). P32-P33 is set up here and paid off in section E.

**D. After Apollo 11: steady, then a rework**
- ¶11 Table (draft section 3): LM 97.4% (Apollo 12), 97.0% (13), 92.8%* (14), 91.1% (15-17); CM 99.3%* (12), 99.1%* (13), source lost (14), 82.7% (15-17), 69.2%* (Skylab, ASTP). Asterisk = reconstruction (code matches flown checksums; labels and comments copied).
- ¶12 LM changed by editing in place: by Apollo 15-17, 80% of Apollo 11's LM routines keep every line; only 23 of 1,460 keep none. Change sits in rendezvous P20-P25 (575 lines not carried over), the landing displays (`LANDING_ANALOG_DISPLAYS`, 11.5% present), `SERVICER` (66%), `AOTMARK`. Removals: the stable-orbit programs P38/P39 (`STABLE_ORBIT` 4.4% present) and Lambert aimpoint P31 (0%) (later_missions/FINDING.md). Add the Apollo 12 fact here (from apollo12/FINDING.md): the stable-orbit file was already gone from the very next lunar module, Luminary 116, four months after Apollo 11, while the command module kept it. Quote its header as the thing that disappeared: `# STABLE ORBIT RENDEZVOUS PROGRAMS (P38 AND P78)` (Luminary099 `STABLE_ORBIT_-_P38-P39.agc:46`).
- ¶13 CM changed more for the J missions: Artemis reworked rendezvous (P20-P25, 836 lines not carried), burns P40-P47 (730), alignment P51-P53 (585), sextant marking (SXTMARK 34% present); the TPI search was dropped (`TPI_SEARCH` 7.1%; `CONCAUL`, 83 lines, gone). Half of Apollo 11's CM routines still keep every line, 88 keep none. Skylark (Skylab, Soyuz docking) dropped lunar programs: 69%.
- ¶14 Later programs grew by editing, not adding: few routines with no Apollo 11 counterpart: 24 in Luminary 210 (213 lines), 56 in Artemis 072 (669 lines) (a lower bound).

**E. Code that changed spacecraft (replaces "Two spacecraft, one half")**
Decision: post 10 owns what the two craft shared in Apollo 11 and the 81%-vs-54% explanation. Post 11 keeps only what is about *time*: the sharing held steady from flight to flight, and one block of code crossed from the lunar module to the command module.
- ¶15 One short paragraph, no re-explaining: the two programs shared about half their code lines (definition and the reconciliation with the 81% figure: link post 10, ¶10), and that share hardly moved from flight to flight: 53-55% from Apollo 9 to 13, then 48-49% on Apollo 15-17, when Artemis and Luminary 210 both grew separate J-mission features (shared_code/FINDING.md table). Optional small table or a two-line sparkline (NEW). One-line reconciliation pointer for readers who come here first: "That is a share of all code lines; post 10's 81% is a share of the connections inside the shared part. Different measures; see [post 10]."
- ¶16 The crossing: the command module's P32-P33 rendezvous programs (new by Apollo 10/11, section C) were already in the lunar module: 85% of their lines are in Sundance (Apollo 9 LM, Rankin release date October 1968) and 87% in Luminary 069 (March 1969), while neither Colossus 237 nor 249 has them. Rankin dates Colossus 2, the first CM release that has them, to April 1969. So the command module took over the lunar module's rendezvous code.
- ¶17 The paperwork fits but does not say "copied": Bill Tindall's memo 68-PA-T-89 (30 April 1968) pushed "to get the capability back into the command module computer program to compute CSI and CDH rendezvous maneuver targeting"; the Colossus 2 guidance specification adds CSI/CDH targeting under PCR 681, dated 7 January 1969 (R-577, section 5.4). Neither says the code came from the LM; that part is our evidence. (Keep the draft's sentence.)
- ¶18 The honest check (shared_code "Transcription"): could this be a typing shortcut? The Apollo 11 CM's P32-P33 file was itself typed in 2009 starting from a Luminary 131 file: its header reads `Adapted from the Luminary131/ file` / `P32-P35_P72-P75.agc and Comanche055 page` / `images.` (Comanche055 `P32-P33,_P72-P73.agc:11-13`, a Virtual AGC transcriber's `##` note, not 1969 code). But a shortcut can't explain the *dates*: Colossus 249 has no such file at all.
- ¶19 Viewer link: `CSINEXT3` vs Sundance's `CSI/B2` (draft link list).

**F. The frequent flyers**
- ¶20 Count trips like an airline counts miles: every time a computer carrying all of a routine's code lines went to the Moon. CM: Apollo 8, 10, 11, 12, 13, 15, 16, 17; LM: Apollo 10-17. 16 trips we can check (Apollo 14's CM program is lost).
- ¶21 Chart `img/07-moontrips.svg`, the peaks:
  - 16 trips (RESOLVED in draft: about 450 routines and about 5,300 lines in each program, 13% of code lines; was "10,640 lines (16%)"), every trip, both craft, Apollo 8 to 17. Among them: the interpreter's arithmetic (`ROUND`, `UNIT`), the conic solver `GETX`, orbital integration (`DIFEQ+2`), rendezvous targeting (`S33/34.1`, 200 lines), `CALCTFF`.
  - 8 trips: 9,580 lines, every trip in its own spacecraft only; mostly LM.
  - 5 trips (CM): flew Apollo 8-13, reworked for Artemis.
  - 1 trip (LM): changed right after Apollo 11. "Apollo 11's lunar module program was a one-off in its details, even though it was 97% the same as the next."
- ¶22 Landings: the LM landed six times (Apollo 11, 12, 14, 15, 16, 17); (RESOLVED in draft: 1,170 of the 1,460 LM routines, 20,286 lines; was "1,848") touched down all six times. Fix the wording (see OPEN below: 1,170 are LM routines, 678 are CM routines whose code also rode in the LM).

**G. Try it**
- ¶23 The lineage viewer (`lineage/index.html`, iframe preset `#Luminary099/CALCTFF@Colossus237`): load a routine from any of the 15 programs, pick another program, see the closest routine lined up row by row with matching runs coloured; the flight strip shows the routine's match in every program by mission. The five suggested links (draft section 6): CALCTFF vs Apollo 8; CSINEXT3 vs Sundance CSI/B2; FLESHPOT vs Apollo 10; CONCAUL vs Artemis; STARTP66 (Luminary 210) vs Apollo 11.

**H. Can we trust the numbers? (short in the post; the detail goes to the methods page)**
- ¶24 Keep one paragraph and the Rankin chart (`img/07-rankin.svg`): MIT's own 1972 per-release change counts agree with ours within 0.97-1.37x across changes from 110 to 2,310 words; if missed transcription differences were inflating similarity, ours would come out *below* Rankin's, and they don't (except Sundance, 0.58x, hence the hollow dot). One sentence each on reconstructions and chance (wrong-file control about 1.5%), then link the methods page.

### 5. Interactive / figures
| Where | What | Reader does | Status |
|---|---|---|---|
| ¶6 | Family tree of program names (redrawn, not Rankin's Figure 6) | sees two lines of releases | NEW, needs drawing (Rankin's figure may not be copied) |
| ¶7 | `img/07-lineage.svg` (copy of earlier_missions/lineage.svg) | reads backwards and forwards from Apollo 11 | exists |
| ¶15 | Optional sparkline: CM-LM shared lines by mission, 53→55→54→53→53→48% | sees the steady line, then the drop | NEW, small |
| ¶21 | `img/07-moontrips.svg` | reads the peaks | exists (`tools/moontrips_chart.py`) |
| ¶23 | Lineage viewer `lineage/index.html` | loads any routine against any program | exists; `lineage/data.js` is 8.1 MB (2.4 MB compressed); per-pair loading is the open slimming plan |
| ¶24 | `img/07-rankin.svg` | sees ours vs MIT's | exists |

### 6. Closer
Last beat (SUGGESTED, new): back to CALCTFF: "It never knew which body it orbited, so it never had to change." Then the bridge to post 12: the code that travelled carried more than math: names, jokes and the people who wrote them flew too, sixteen times in some cases. "Next: the people in the code."

### 7. Owns / links out
- **Owns:** recycling across missions: 91% (Apollo 8), 93% (Apollo 10 LM), 91% (Apollo 15-17 LM), 81%/68% (CM J missions/Skylab); what was new for Apollo 11; what changed after it; the CM-LM sharing *trend* over missions; the LM-to-CM P32-P33 crossing; Moon trips (CALCTFF, 16 trips, 893 routines/10,640 lines, 1,848 landings); the Rankin check (headline); Rankin's 143,000 words.
- **Links out:** post 10 (what the two craft shared in Apollo 11 and the 81%-vs-54% paragraph); post 4 (fixed-point scales, if CALCTFF's scale levels are mentioned); post 5 (Kepler/Lambert timing); post 2 (interpreter, for `ROUND`, `UNIT`); post 6 (P66, for STARTP66 if the viewer link is explained); post 12 (people); methods page (layer verdicts, reconstructions table, all checks, glossary).

### 8. Moves out (from blog/07)
| Material | Goes to |
|---|---|
| Section 4 table (CM lines in LM / LM lines in CM, six missions) | trend kept as ¶15 (one line or sparkline); full table to the methods page |
| "The shared half is the OS and maths / the other half flies a vehicle" bullets (interpreter, executive, Pinball 98%, conic 96-98%, autopilots 0-19%) | post 10 (¶6, ¶16) |
| At-a-glance row "Code lines the two spacecraft shared, every mission from Apollo 9 to 13: about 54%" | drop from post 11's table (post 10 owns the Apollo 11 figure); keep the trend in ¶15 |
| Section 7 detail (transcription, reconstructions, chance; units note on lines vs words) | methods page; ¶24 keeps the summary |
| Glossary (routine, code line, release/revision, reconstruction, J missions) | methods page glossary |
| "Before publishing" items (lit check, data.js size, reader test) | stay as draft notes |

### 9. Ideas and gaps

- CHECKED 2026-12-03 (recount): Luminary 099's CALCTFF block (165 code lines, label to the line before `T(X)`) is identical in 14 of the 15 programs. The exception is Sundance 306 (Apollo 9 LM, Earth orbit only), which has a slightly different version (167 lines). So "every lunar mission we can check" holds; do not widen it to "every mission". Carry-overs 92/93/91% also agree (recount 91.3 / 93.2 / 90.4% in order on definition A).
- **RESOLVED in draft 5f89bce. Was OPEN, wording fix: "893 routines" and "10,640 lines (16%)" double-count shared code.** `lineage/flights.csv` has one row per routine *per program*: the 893 sixteen-trip routines are 447 Luminary 099 + 446 Comanche 055 rows, mostly twins of each other, and 10,640 lines is 16% of both programs' lines added together (33,418 + 33,967). Say "893 routines across the two programs (about 450 pieces of code, each in both spacecraft)", or count distinct code.
- **RESOLVED in draft 5f89bce. Was OPEN, wording fix: "1,848 of Apollo 11's routines touched down all six times"** is 1,170 LM routines + 678 CM routines whose code was also in the LM program on all six landings (flights.csv). The LM program has only 1,460 routines, so the sentence as drafted reads as if impossible. Say so, or count LM routines only (1,170 of 1,460).
- **OPEN:** count mismatch for the transcription check. shared_code/FINDING.md says only 2 of Comanche 055's 85 files were started from Luminary 131 files. Virtual AGC b2608ca has 3 such headers: two say "Adapted from the Luminary131/ file" (`INTERPRETER.agc:11`, `P32-P33,_P72-P73.agc:11`) and one says "Adapting from the Luminary131/ file" (`P76.agc:11`). The FINDING's 2 probably matched the word "Adapted" only; recount on the content, not the wording.
- **OPEN:** Rankin quote page numbers and the 143,000 figure (draft cites Table 1 and Figure 6, pp. 33-35).
- **OPEN:** "first" claims: the literature check beyond the web (Scholar, Mindell, Eyles) is still undone; no "first" until it is.
- **OPEN:** Tindall's "back" suggests an earlier CM program had some CSI/CDH targeting; ask Virtual AGC for the PCR 681 text (draft EDITOR). Note too that Colossus's alarm table "already names a P32 alarm" (earlier_missions/FINDING.md): worth one clause in ¶16 as a hint that P32 was planned for the CM before the code arrived.
- **NEW:** Apollo 14 has a story the post doesn't use: the only Apollo 14 data point is the LM (Luminary 178, reconstruction), and Rankin counts 1,692 words changed in Colossus 2E (Comanche 108) whose source is lost. One sentence: "the one lunar program we can't read".
- **NEW:** the "changed together" twins (post 10, ¶24) are the cross-craft version of this post's story; a one-line cross-link both ways.
- **NEW:** "Recycled, not rewritten" deserves a plain cost line from Rankin if the thesis gives cost per word or hours (OPEN: check the thesis; do not invent).
- **GAP:** the draft has no single human voice; every source is a table. Candidate: Tindall's memo line (already quoted) or a Rankin sentence on why releases were modified rather than rewritten. OPEN to find.

---

## Series page: How we measured

One page, linked from every post's "Can we trust the numbers?" line and from every number a post cannot explain in a sentence. Posts keep one short trust paragraph; the detail lives here.

### Sections (outline)

1. **What we read**
   - The source: Virtual AGC's hand transcriptions of MIT printouts, commit b2608ca, for every post and all 15 programs (owner decision 2026-12-03). One line on the older chrislgarry/Apollo-11 copy of Apollo 11 that earlier drafts used: it differs in about 20 file names per program and about one line in five of text (re-proofread punctuation and spacing; 212 CM / 246 LM normalised code lines, under 0.7%, later_missions/FINDING.md). Lines starting `##` are the transcribers' notes, not 1969 code.
   - The 15 programs, table: mission, CM program, LM program, original listing or reconstruction, checksum status (merge the tables from later_missions and earlier_missions "Read this first"). Note: transcribers started each file from a neighbouring version, so missed differences would inflate similarity; Rankin check answers it (section 5).
   - Assembled listings used by posts 2 and 3 (Virtual AGC's yaYUL listings; Luminary 099 printout stamped 14 July 1969, from post 3).
2. **How we quote and cite**: AGC quotes exact, typos kept and marked [sic]; file:line links; non-code facts name their source (Mission Report, Eyles, ALSJ, Rankin); model numbers labelled as model output; times in MET and US Eastern (EDT 1969), range zero 13:32:00 GMT 16 July 1969 (blog/README.md).
3. **Counting rules (one definition each)**
   - *Routine*: a label that something calls or stores as an address; jump-only labels are local; ownerless code becomes a per-file unit; the two 2026-12-02 rules; known exception PREDICT3; STCALL inflates Comanche's count (CONIC +6) (article.md).
   - *Code line*: currently three definitions (post 7: not blank, not comment, not assembler directive, 38,675 LM lines; post 11: comments and blanks removed, 33,967 LM lines at b2608ca; post 10: lines inside routines, 39,220). OPEN: pick one or explain all three here.
   - *Word* (posts 1, 2, 3): one 16-bit memory location (15 data + parity); posts 2 and 3 count assembled words, Rankin counts words, post 11 counts lines; why ours runs a little high vs Rankin (an interpretive line can pack two operations in one word; a moved line counts as missing).
   - *Instruction counts* in posts 7 and 8 (P70-P71 439 lines / 319 instructions vs 294 code lines in post 7's count; COMFAIL 31 instructions in 44 code lines; DVMON about 41): state the rule once.
   - *Moon trip* and *landing* (post 11): definition, the 16 checkable trips, and the per-program double counting (see post 11 OPEN).
   - *Alarm calls* (post 7): how the 116 alarm calls and 131 checkpoint calls were counted (`tools/alarm_ladder.py`, `--sites`).
4. **Tools and measures**
   - GitGalaxy scanner (engine fbe02c1647, merged AGC fixes #9977; scans of all 15 programs on b2608ca, identical in routines and links to the d8f2a8175d scans): what it reads (TC, interpretive CALL/STCALL, BANKCALL-style dispatch; TCF, GOTO, branches); proofing: 39 blind answer keys, 8,860 of 8,861 calls and 5,826 of 5,838 jumps agree <!-- NUMBERS: re-run --> (graded on mirror scans); known disagreements (computed jumps, comment-only routines); Gemini second readings (1,823 calls, 1,233 jumps).
   - sfs, the name-blind structural matcher: what it pairs (1,169 / 1,166), 85% right where checkable (694 of 820) <!-- NUMBERS: re-run -->, about 15% wrong by name; the `sfs_pairs.py` vs published-pairs note (apollo12 "Method").
   - **Measures of sameness, one table** (the heart of the page; each row: what it counts, denominator, where used):
     | Measure | What it counts | Apollo 11 CM vs LM | Used in |
     |---|---|---|---|
     | Shared routine names | names in both / distinct names | 967 of 2,028 (48%); 94-100% in system files | post 10 |
     | Identical links | calls/jumps between two shared-name routines present in both | 1,861 of 2,295 (81%) <!-- NUMBERS: re-run --> | post 10 |
     | Full twins | shared-name pairs keeping code text and/or body shape | 691 of 967 (71%) <!-- NUMBERS: re-run --> | post 10 |
     | Code lines present | comment-free lines found in order in the partner file | 54.1% CM→LM, 54.0% LM→CM | posts 10, 11 |
     | Layer verdicts | unchanged / edited / recoded / renamed copy / weak / gone | per lineage tables | post 11 |
     Then link to post 10 ¶10 for the plain reconciliation (do not repeat it here).
   - The seven layers (code text, body shape, comments, literals, data touched, wiring, placement) with their thresholds and the "kept / tie" rule (beats the 99th percentile of 20,000 random pairs and every same-file decoy); the full layer table and kind table from twins/FINDING.md; the v1 literals correction (address offsets like `TC Q +2` were counted as literals; twins_v1_literals_offsets/).
   - File pairing: the renamed-files table (11 counterparts <!-- NUMBERS: re-run -->) from article.md.
   - Line survival (`tools/line_survival.py`) and lineage layers (`tools/lineage_layers.py`): how the two counts differ ("a routine that gained one new line is 'edited' but still 100% present").
   - Call-graph alignment and the link-length test: method, the full four-row table (0.128/0.363, 0.124/0.378, 0.102/0.418, 0.110/0.443 <!-- NUMBERS: re-run -->), random-pinning control, native lengths; name-matched Figures 2b and 3b.
   - Memory map (post 3): how addresses and tenants were assigned (`tools/erasable_map.py`); interpreter census (post 2): classifier, listing matching (99.1% of words placed), opcode decode (9,171 of 9,171), the memory-saving model and its 2-3 words assumption.
   - The scheduler emulator (posts 5 and 6): the assumptions table from post 5 section 8 (autopilot 2 ms / 100 ms, T4RUPT 1 ms / 120 ms, READACCS 3 ms / 2 s, MONDO 50 ms / 1 s, restart 8 ms, Kepler timings from code, priority checks per simulated ms); the preset data table runs (120 simulated seconds each); spare-time sensitivity (13.2% vs 14.7%). The model-vs-flight *table* stays in post 6 (it is story there); this page carries the assumptions and the sensitivity note.
5. **Checks** (one subsection each, numbers as in the FINDING files)
   - Rankin 1972 (rankin_check/FINDING.md): method, the ten-row table, 0.97-1.37x, Sundance 0.58x, why ours runs high, Colossus 2E unmeasurable.
   - Chance control (wrong-file pairing, about 1.5%) and run length (runs of 4+ lines), the seven-row table from shared_code/FINDING.md.
   - Transcription-start worry, cross-craft (file headers; the P32-P33 file; the dates argument).
   - Reconstructions: what a checksum ("bugger word") match does and does not prove (code yes; names, comments, placement no).
   - Post 3's checks (0 of 1,464 / 1,475 addresses differ; PRM-tag check, 26 of 77 read; 96.8% / 95.2% section check) and post 2's checks.
6. **Corrections**: numbers we published earlier that were wrong (PINBALL links 16 → 15 files; FALTON callers 20 → 14 CM / 10 LM; R60CALL 212 → 46 lines, Comanche only; twins v1 literals 79% → 73%); and any later corrections, dated.
7. **Prior work and what is new**: Virtual AGC notes the overlap without a comparison; JUXT (2026); Averill (arXiv 2022, unread); arXiv 2506.11008 and 2201.08230 (single-program); Rankin; Derek Jones (Shape of Code, 2025) and the reader question that prompted shared_code; methods borrowed (BinDiff, Flake 2004 / Dullien and Rolles 2005; origin analysis, Godfrey and Zou 2005; clone-and-own, Dubinsky et al. 2013; network alignment edge correctness, Kuchaiev et al. 2010); the DOOM-dna layer method (E22). State plainly: "no earlier per-routine measurement found in a web search; the book and Scholar check is not done" until it is. Do not cite the dev.to "undocumented bug" post.
8. **Glossary** (below).
9. **Rebuild**: link to the repo and its README rebuild block; data files per post (twins/, apollo12/, later_missions/, earlier_missions/, shared_code/, rankin_check/, lineage/flights.csv, link_length_vs_random.json, memory/, interpreter/, emulator/).
10. **Sources**: one bibliography for the series (Mission Report MSC-00171; Eyles 2004 and *Sunburst and Luminary*; ALSJ / AFJ; Rankin 1972; R-700; R-577; Tindall 68-PA-T-89; Luminary Memos #75, #140, #225; Garman oral history 2001; Hamilton remarks 2001, IEEE Software 2018, MIT News 2026; Tomayko *Computers in Spaceflight*; Safire memo; Virtual AGC pages). Each post keeps its own short source list too.

### What each post contributes to the page
| Post | Draft | Goes to the methods page | Stays in the post |
|---|---|---|---|
| 1 The Fourth Astronaut | 06 | Hardware sources and the R-700 vs Tomayko 55 W / 70 W note; phone-photo and phone-RAM assumptions (typical 12 MP JPEG about 3 MB; 8 GB); bank count from code; glossary (AGC/CMC/LGC, DSKY, Pinball, verb/noun, P-number, V37, rope, core, MET, IMU, AGS, TLI/LOI/TEI); mission times checked against Mission Report Table 3-I | At-a-glance hardware table; memory figures; "Listen" list |
| 2 A Computer Inside the Computer | 09 | "Can we trust the numbers?" (listing match 99.1%, 9,171 decoded, classifier, about 140 unclassified words, `TC` operand trap); the memory-saving model (2-3 words per operation) and its EDITOR note; glossary (native code, interpreter, interpretive code, opcode, operand, DP/TP, push-down list, DANZIG) | At-a-glance table (words, 35%/43%); the bracket in section 5 in plain words |
| 3 Two Thousand Words, Many Tenants | 08 | "Can we trust" (0 addresses differ; tenants estimate too high/too low; PRM check; section check); left-off names (I/O channels, flag bits); glossary (erasable, fixed, word, bank E0-E7, overlay, tenant, PRM/TMP, VAC area, core set) | At-a-glance table; the "CANNOT SHARE WITH L.A.D." story |
| 4 Every Calculation Had a Price | math-against-the-clock | Glossary terms only (fixed point, scale factor / "SCALED AT 2(+24) M", B-notation, iteration, Encke rectification, Kepler, Lambert, conic); no methods content (the "What we could build" section is planning, not methods) | Everything else |
| 5 Math in Slices | 03 | "What the emulator assumes" table; how the preset data table was produced (headless runs, 120 s each); the "TC/TCF PHASCHNG" count rule (120 LM / 111 CM, comments excluded); priority-check simplification | At-a-glance table with code links; factoids (SEVEN SETS comment, PRIO7, CCS NEWJOB, Kepler warning, CHRPRIO) |
| 6 Program Alarm | 04 | Model sensitivity (13.2% vs 14.7% spare time) and the note that the replay is never told when to alarm; MET/EDT convention; "Myths, checked" could also be indexed here | Model-vs-flight table (it is story); At-a-glance; factoids; Myths |
| 7 Carry On | 05 core | "How much of the program is failure" counting rule (38,675 code lines, directives excluded; 1,964 / 2,313 lines; 6.4-7.3%; undercount caveat); alarm-call and checkpoint-call counts and `tools/alarm_ladder.py`; the 294-vs-319 P70-P71 reconciliation | The ladder; the plain share "one code line in 15" |
| 8 The Only Way Home | article.md "Leaving the Moon" + 05 case 5 | Instruction-count rules (P70-P71 439 lines / 319 instructions; COMFAIL 44; DVMON about 41) | The story and the COMFAIL listing |
| 9 "Never Would Happen" | 05 "What it says about hope" | Sources only (Hamilton remarks 2001, MIT Technology Review 2019, Apollo 8 Flight Journal day 5, ALSJ Apollo 14); the Science Friday correction (Hamilton not interviewed there) | The stories |
| 10 Two Spacecraft, One Program | article.md | Scanner method and proofing counts; routine rules; layer and kind tables; renamed-files table; name-matched figures; full link-length table; corrections table; prior work and novelty; the measures-of-sameness table | Thesis numbers; 81% vs 54% reconciliation paragraph; four kinds of break; Apollo 12 |
| 11 Frequent Flyers | 07 | Reconstructions table; line-survival vs layer-verdict explanation; layer-verdict tables; Rankin check full table; chance and run-length checks; units note (lines vs words); glossary (routine, code line, release/revision, reconstruction, checksum/bugger word, J missions, Moon trip) | Headline survival numbers; Rankin chart and one trust paragraph |
| 12 The People in the Code | (built separately) | Whatever its data notes need (tools/eggs_data.py provenance); not outlined here | — |

### One shared glossary (terms to define once; drafts that already define them in brackets)
- **The machine:** AGC (CMC, LGC) [06]; Block II; word (15 bits + parity) [08]; fixed memory / core rope [06, 08, 09]; erasable memory / core [06, 08]; bank (fixed banks; erasable E0-E7) [08]; parity; memory cycle (11.7 µs).
- **The spacecraft and mission:** CM, LM, CSM; *Columbia*, *Eagle*; MET [06]; TLI, LOI, TEI [06]; J missions [07]; IMU [06]; AGS [06]; DSKY [06]; rendezvous radar; landing radar; ullage; gimbal lock.
- **Talking to the computer:** Pinball [06]; verb / noun [06]; P-number / major mode [06]; V37 [06]; Noun 68; program alarm; alarm codes 1201 / 1202.
- **Running many jobs:** Executive; Waitlist; job vs task; priority; core set [08]; VAC area [08]; SERVICER (the 2-second navigation cycle); restart; checkpoint / PHASCHNG; interrupt (T4RUPT etc.).
- **Writing the math:** native / machine code [09]; interpreter [09]; interpretive code [09]; opcode [09]; operand [09]; DP / TP [09]; push-down list [09]; DANZIG [09]; fixed point; scale factor ("SCALED AT"); Kepler problem; Lambert problem; conic; iteration.
- **Memory sharing:** overlay [08]; tenant (our term) [08]; PRM / TMP [08]; EQUALS vs = [08].
- **Failure:** abort; abort programs P70/P71; LETABORT; DVMON; COMFAIL; the alarm ladder (our term).
- **The record and our measures:** transcription; Virtual AGC; yaYUL (assembler); assembled listing; release / revision [07]; reconstruction [07]; checksum ("bugger word") [07]; routine [07]; code line [07; needs one definition]; link (call / jump); GitGalaxy; sfs (structural fingerprint); twin, full twin, edited twin, annotated namesake, re-coded namesake, namesake (name only) [article.md]; layer (code text, body shape, comments, literals, data touched, wiring, placement); line survival; Moon trip (our term) [07].

---

## Summary of structural changes vs the drafts, and top open questions

**Post 10 (article.md):** cut down from a research dossier to one story in eight sections: thesis → shared skeleton → "two numbers, two questions" (the one home for the 81% vs 54% reconciliation) → call-graph pictures → four kinds of break, told largest to smallest (different missions → LOCSKIRT → CDU*NBSM idle code → STCALL and TRNSPSPD handwriting) → renamed twins → viewer → Apollo 12 closer. Leaving the Moon goes to post 8, the eggs to post 12, the artifact and audio block to post 1, and the layer, renamed-files, method, corrections and prior-work material to the methods page. The R-700 quote stays as historical support. apollo12/FINDING.md goes in post 10 (the "changed together" twins); post 11 takes only the stable-orbit removal.

**Post 11 (07):** section 4 "Two spacecraft, one half" becomes "Code that changed spacecraft": the sharing trend over missions in one paragraph (pointing to post 10 for the measure), then the P32-P33 LM-to-CM crossing with Tindall, PCR 681 and the transcription check. The shared/unshared breakdown by area moves to post 10. The trust section shrinks to one paragraph plus the Rankin chart, and the glossary moves to the methods page.

**Top open questions:**
1. Post 10 numbers came from the pre-merge engine on the mirror. The re-run on Virtual AGC b2608ca and the merged engine is done (`post10-virtual-agc-before-after.md`); apply its numbers before the 81% and 54% sit side by side.
2. "Code line" has three definitions across posts 7, 10 and 11 (38,675 / 39,220 / 33,967 for the same LM program). The methods page needs one.
3. Post 11 wording errors: "893 routines / 16%" counts twin code twice (447 LM + 446 CM rows), and "1,848 routines touched down six times" includes 678 CM routines. Reword or recount.
4. DECIDED: links point to Virtual AGC b2608ca; this outline's citations now use its lines.
5. Headline symmetry measure for post 10 (recommended: "about half the code, wired the same"), and whether the twin viewer and lineage viewer should merge or share name-based links.
6. Source checks still owed: R-700 quote, Rankin quote and page, the Collins-at-the-DSKY hook, "first" claims (book and Scholar check), and why the LM's rate menu reaches 10°/s.
