---
title: "Two Spacecraft, One Program"
subtitle: "Apollo 11's command module and lunar module ran two programs. Underneath, they were one operating system with two different missions on top."
---

<!--
DRAFT SHELL for gitgalaxy.io (planned as post 10 of 12, "Two Spacecraft, One Program"). Planning copy, kept in the repo.
Drafted 2026-12-03 from article.md (the study write-up, which stays as is: other posts take material from it) and the
outline in outlines/part4-the-code-as-a-record.md, with the owner's edits of 2026-12-03 evening: lead with 81% of
links, then "about half" with its rule; R-700 "most of" with the full list; the Apollo 12 section (old §H) deleted.
Every number is from the Virtual AGC re-run (b2608ca, GitGalaxy fbe02c1647):
  sym_files output (live/sym-vagc/sym_files.txt; not in the repo)   routines, links, 967 names, 1,861 links, 81%
  shared_code/lines_*_to_*.json, shared_code/FINDING.md             code lines (definition A), per-file shares, 51.4% / 52.3%, 45%
  twins/twin_layers.csv, twins/twin_layers_summary.json             twin kinds and layers
  file_pairs.json                                                   renamed files, files with no counterpart
  sfs_*.json, link_length_vs_random.json                            name-blind matcher, link-length test
  figures/4_file_overlap_chart.json -> figures/4_file_overlap.png   per-file chart (tools/fig4_png.py)
Conventions: AGC quotes copied exactly from the Virtual AGC transcription (typos kept, [sic]) with their lines;
"EDITOR" notes come out before publishing.
-->

> **Draft.** Every number here comes from comparing the two Apollo 11 flight programs routine by routine with GitGalaxy, on the Virtual AGC transcription (commit b2608ca). Quotes are copied from that source and linked to their lines.

## One keyboard, two spacecraft

On 20 July 1969, as *Eagle* came down to the Moon, Buzz Aldrin kept asking its computer for numbers through a keyboard and a little display ([Program Alarm](04-program-alarm.md) tells that story). The program that ran that keyboard was called Pinball. Overhead, *Columbia*'s computer ran Pinball too: the same keys, the same "verb and noun" grammar and, measured routine by routine, the same program. The lunar module's Pinball has 243 routines and 2,460 lines of code; the command module's has 242 routines and 2,461 lines. Ninety-six and a half per cent of those lines are the same in both, in the same order.

<!-- EDITOR: Collins was on relay at touchdown ("I was missing all the action", ALSJ 102:58:12); his P22 searches for Eagle began on the next pass (103:06:11). Do not put him at the keyboard at landing. Post 6 (Program Alarm) owns the Noun 68 scene. -->

Two crews, two computers, two programs. And underneath them, one piece of software.

## Two programs, one system

Apollo 11 carried two identical computers (see [The Fourth Astronaut](06-the-fourth-astronaut.md) for the machine). The command module, *Columbia*, ran a program called Comanche 055. The lunar module, *Eagle*, ran Luminary 099. Side by side they look like two separate programs of about the same size:

| | Comanche 055 (command module) | Luminary 099 (lunar module) |
| --- | ---: | ---: |
| Program files | 83 | 89 |
| Code lines (not blank, not only a comment) | 39,787 | 40,039 |
| Routines | 1,533 | 1,460 |
| Links between routines (calls and jumps) | 3,869 | 3,960 |

Measured routine by routine, they are one shared operating system with two different mission layers on top. Two numbers say how alike they are, and they answer different questions.

- **The wiring is almost the same.** GitGalaxy finds 967 routines with the same name in both programs. Of the links between those routines, **81%** are identical in both: the same routine calls or jumps to the same other routine.
- **About half of the code is the same.** 51.4% of the command module's code lines are also in the lunar module's program, in the same order, and 52.3% the other way. The rule behind that number is in "How alike?" below.

What does "the same" mean here? Three things. *Same parts*: the same routines, under the same names. *Same wiring*: they call and jump to each other the same way. *Same proportions*: matching files are about the same size. GitGalaxy read every routine, call and jump in both programs, and its readings were checked against hand readings of every file. <!-- EDITOR: the hand-reading counts (8,860 of 8,861 calls, 5,826 of 5,838 jumps) were graded on the older mirror copy, not Virtual AGC; they belong on the methods page with that caveat. Link the methods page here once it exists. -->

## The shared skeleton

Start with names. Of the routines in each file both programs contain, how many have a namesake in the other program?

![Figure 1. Routine names shared per file, Comanche 055 vs Luminary 099 (48 files with routines in both programs; GitGalaxy scans of Virtual AGC b2608ca, engine fbe02c1647)](../figures/4_file_overlap.png)

Read the chart from top to bottom: first the operating system, then the missions. At the top, nineteen files share 90% or more of their routine names: the Executive (which runs jobs), the Waitlist (which runs timed tasks), the interpreter, Pinball, restarts, the self-check. At the bottom are the mission programs: rendezvous (P20-P25), engine burns (P40-P47), star alignment (P51-P53).

The code lines tell the same story. In the command module's program, these files are almost entirely also in the lunar module's:

- the interpreter, 99.6% of its code lines (see [A Computer Inside the Computer](09-computer-inside.md));
- the self-check, 99%; the Executive, 98%; restarts, 98%; the Waitlist, 95%;
- Pinball, 96.5%; telemetry, 98%;
- conic subroutines (orbit math), 97%; orbital integration, 95%;
- the rendezvous targeting programs P32-P35, 87-93%.

Some of the copying shows in the comments. Both programs' Executive says "SEVEN SETS OF ELEVEN REGISTERS EACH." ([lunar module](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162-L162), [command module](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L163-L163)). That was true of the command module. The lunar module had more, and its comment came along anyway ([Math in Slices](03-math-in-slices.md) has the details).

History agrees. MIT's final report on its Apollo work says that the test programs it built in 1964-67, to support checkout before launch, each "contained various interface routines common to all. Such routines included INTERPRETER, EXECUTIVE, WAITLIST, PHASE TABLE MAINTENANCE, FRESH START and RESTART, T4RUPT including DSKY servicing, IMU TURN-ON, FAILURE MONITOR, OPTICS servicing, IMU MODE SWITCHING, OPTICS MARKING, EXTENDED VERBS, UPLINK and DOWNLINK, ALARM and ABORT, INFLIGHT ALIGNMENT, PINBALL, AND AGC SELF-CHECK" (R-700, Vol. I, J. A. Hand, ed., October 1971, §10.1, p. 148). Most of that list is the shared layer we measure. The report describes those early test programs, not Comanche and Luminary, so this is the shared layer's ancestry, not a description of the flown code. Virtual AGC adds that an early lunar module program, Retread, marks the point where MIT went "from writing CM code to writing LM code".

## How alike? Two numbers, two questions

**The wiring.** Between the 967 routines both programs have, 1,861 links are identical, 209 are only in the command module and 227 only in the lunar module. That is 1,861 of 2,297, or **81%** of the links between routines GitGalaxy finds in both programs. GitGalaxy's routine rule decides which labels count as routines. Counting label by label instead, with every routine rule we tried, gives 87-93% identical links, so the conclusion does not depend on the rule. (That count is a separate, blind recount written without GitGalaxy and checked against the original assembler; its report and scripts are in [`recount/`](../recount/README.md).)

**The code lines.** You will also see us say the two programs share about half their code. Both numbers are right, because they measure different things.

The "about half" is about *code lines*, over the *whole* program. A code line is a line of source that is not blank and not only a comment. The rule: each file gets one partner file in the other spacecraft. That is usually the file of the same name, but renamed, split and merged files are paired by their content. The two files' lines are lined up in order, and a line counts as shared if it is found there too. On that rule, 20,452 of the command module's 39,787 code lines are also in the lunar module's program (**51.4%**), and 20,955 of the lunar module's 40,039 are in the command module's (**52.3%**). If you compare only files with the same name, you get 45%. The difference is almost all renamed and split files, such as the rendezvous programs P32-P33, which the lunar module's program files as P32-P35.

The whole program includes the half that flies one particular vehicle: autopilots, re-entry, landing. That half has almost nothing in common with the other craft, and it pulls the share down to about half.

The **81%**, on the other hand, is about *connections*, and only *inside the shared part*. It counts the calls and jumps between routines that both programs have. It leaves out every routine only one program has, and it ignores what the instructions say.

So: about half of the code is shared, and within the shared half the wiring is almost all the same. <!-- EDITOR: post 11 (Frequent Flyers) links here for this reconciliation; its "54%" table must move to definition A (51-52%) or say "inside routines". -->

<!-- EDITOR (methods page): counting each line wherever it appears, with no order, gives about 64%: an upper bound that credits common one-line instructions. Pairing each file with a wrong partner on purpose gives 1.1-1.5%, so chance matches add little. Routine names: 967 of 2,026 distinct names (48%). -->

**Twins.** Two routines with the same name can still be different code. So we checked each of the 967 name pairs layer by layer: the instructions, the shape of the code, the comments, the data it touches, its calls, its place in the file. 690 of them (71%) are *full twins*: same name and the same code or the same shape. In the system files that rises to 82%; in the mission code it is 50%. At the other end, 45 pairs share nothing but a name. `ENEMA`, a restart routine, is 78 lines in the command module and 3 in the lunar module, because the lunar module added a new entry point three lines in.

The layers do not all last equally well. Where a routine's neighbours exist in both programs, 95% of its call links are kept. The data it touches is kept in 91%, its comments in 90%, its place in the file in 85%, the code text itself in only 76%. Nothing forces a comment to change, so the teams carried the comment across as the specification, even when they rewrote the code under it. <!-- EDITOR: full layer table (all / system / mission) goes to the methods page; twins/FINDING.md has it. -->

## Two hairballs that turn out to be one map

![Figure 2. Each program's call graph, laid out on its own. Every dot is a routine and every line a call or jump. Blue: routines both programs have; orange: routines only one has.](../figures/1_raw.png)

Draw each program's call graph on its own and you get two dense hairballs that look nothing alike. That says little: a computer layout puts the same structure in a different place every time it runs.

![Figure 3. Luminary 099 placed on Comanche 055's layout, matched by structure only (name-blind)](../figures/2_luminary_on_comanche_sfs.png)

So we used a matcher that never reads names. It compares only the shape of each routine and of its calls. It pairs 1,164 of the lunar module's 1,460 routines with routines in the command module. Where a pair can be checked by name, 86% are right (694 of 809). Put each matched lunar module routine where its partner sits in the command module's picture, and the lunar module takes on the command module's shape.

![Figure 4. Comanche 055 placed on Luminary 099's layout, matched by structure only](../figures/3_comanche_on_luminary_sfs.png)

The reverse works just as well (1,162 of the command module's 1,533 routines), so the match does not favour one side.

Is that built in? Pinning matched routines to their partners' places makes the pictures look alike by design. The test is whether the links stay short. On the twin's map, real links are a quarter to a third as long as when the same routines are pinned at random (0.25 to 0.35 of the random length). In 1,000 random shuffles, none came close (the shortest was 0.34 to 0.39 of the picture's width, against 0.10 to 0.13 for the real links). And a link drawn on the twin's map is only 1.1 to 1.4 times as long as on its own program's map. In plain words: a program's wiring, drawn on its twin's map, stays almost as tidy as on its own. <!-- EDITOR: methods page: the full table (sfs and name matching, both directions), z = 24 to 40, Figures 2b/3b (matched by name); data link_length_vs_random.json. -->

## Where the two programs differ, and why

Every difference traces to a real difference in the source. There are four kinds, from "different job" to "different handwriting".

### 1. Different missions, different code

This is the biggest. After pairing renamed files, 21 command module files and 26 lunar module files have no counterpart at all. On one side: re-entry, thrust-vector control and the command module's autopilots. On the other: landing, ascent, the throttle and the lunar module's autopilots, in files with names like `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc` and `THE_LUNAR_LANDING.agc` (the people behind those names are in [The People in the Code](10-the-people-in-the-code.md)).

Even files with the same name can hold different code. In the command module:

- the autopilots, jet selection and automatic maneuvers share 0-21% of their code lines with the lunar module;
- re-entry (`REENTRY_CONTROL`, the entry autopilot, P61-P67) shares 1-8%;
- the engine-burn programs P40-P47 share 18%;
- sextant marking and its own rendezvous navigation, P20-P25, share 10-18%.

The rendezvous file P20-P25 has 85 routines in one program and 146 in the other, and only 2% of their names are shared. The lunar module's landing programs are the mirror image.

### 2. Same entry, a vehicle-specific body

The rest of each program reaches the attitude-maneuver rates through one name, `LOCSKIRT`. Behind that name, each spacecraft has its own code. Here is the command module ([Comanche055 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 41-46](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L41-L46)):

```
# DETECTING GIMBAL LOCK
LOCSKIRT	EQUALS	WCALC
WCALC		LXC,1	DLOAD*
			RATEINDX
			ARATE,1
		SR4	CALL		# COMPUTE THE INCREMENTAL ROTATION MATRIX
```

And the lunar module ([Luminary099 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 40-47](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L40-L47)):

```
# DETECTING GIMBAL LOCK
LOCSKIRT	EQUALS	NOGIMLOC

NOGIMLOC	SET
			CALCMAN3
WCALC		LXC,1	DLOAD*
			RATEINDX	# CHOOSE THE DESIRED MANEUVER RATE
			ARATE,1		# FROM A LIST OF FOUR
```

In the lunar module, `LOCSKIRT` first sets a flag for "no final roll" and then falls into its own `WCALC`. The command module's version also turns the rates into its own control axes, with a "ROTATION MATRIX FROM S/C AXES TO CONTROL" ([Comanche055, line 83](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L83-L83)), and adds an "ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT" ([line 65](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L65-L65)). The lunar module's has neither.

The most human detail is the menu of turning speeds. The command module offers ".05 DEG/SEC" up to "2 DEG/SEC" ([Comanche055, lines 72-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L72-L78)). The lunar module offers "0.2 DEG/SEC" up to "10.0 DEG/SEC" ([Luminary099, lines 69-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L69-L75)). The lunar module could turn five times faster than the command module's fastest choice, and the command module had a very slow setting the lunar module did not offer. <!-- EDITOR: a sentence on WHY (mass, inertia, the CSM as a stable platform) needs a source; do not explain without one. Despite the header "DETECTING GIMBAL LOCK", neither file has a gimbal-lock check in this release; Figure 1's 0% for this file is a naming effect (the shared code sits under a different entry label). -->

### 3. Same code, used differently

The file of powered-flight helper routines is mostly the same in both programs (81% of the command module's code lines are in the lunar module's file). Both contain the same coordinate-conversion helpers, `CDU*SMNB`, `TRG*SMNB` and `CDU*NBSM`, which turn a direction between the spacecraft's own axes and the guidance platform's. In the lunar module, landing, alignment, rendezvous and burn code call them in ten places, for example "ROTATE LOS AT MARKTIME FROM SM TO NB." in rendezvous navigation ([Luminary099 `P20-P25.agc`, line 3426](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L3426-L3426)). In the command module, the only mention outside the file is a comment: "VECTOR FOR TRG*SMNB INTO MPAC" ([Comanche055 `P20-P25.agc`, line 1641](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P20-P25.agc#L1641-L1641)). The same code was on board both spacecraft, and idle in one. The shared library was carried whole, even the parts one craft never called.

### 4. Same algorithm, different handwriting

The last kind is the smallest: two teams' habits. In the orbit math, at the same spot in Kepler's equation, the command module writes ([Comanche055 `CONIC_SUBROUTINES.agc`, lines 801-804](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/CONIC_SUBROUTINES.agc#L801-L804)):

```
		STCALL	T
			BRNCHCTR
NEGTOVFL	STCALL	XMIN
			CMNTOVFL
```

and the lunar module writes ([Luminary099 `CONIC_SUBROUTINES.agc`, lines 812-817](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L812-L817)):

```
		STORE	T
		GOTO
			BRNCHCTR
NEGTOVFL	STORE	XMIN
		GOTO
			CMNTOVFL
```

`STCALL` means "store, then go on to". The lunar module's programmers wrote the same thing as two instructions, `STORE` then `GOTO`. In this file the command module uses `STCALL` 12 times and the lunar module once; in 11 places one writes `STCALL` where the other writes `STORE` and `GOTO`. Across the whole programs it is 246 against 200. (Each `STCALL` also leaves a return point, which our scanner counts as a routine; that is why the command module's file has 19 routines to the lunar module's 13.)

A second example is a routine that turns a 3-by-3 matrix on its side, `TRNSPSPD`. Both programs carry the same header comment, "TRANSPOS TRANSPOSES A 3X3 MATRIX" ([Comanche055 `ANGLFIND.agc`, line 291](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L291-L291); [Luminary099 `ATTITUDE_MANEUVER_ROUTINE.agc`, line 675](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L675-L675)). Then they part ways. The command module does it in the interpreter's language ([Comanche055 `ANGLFIND.agc`, lines 298-303](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L298-L303)):

```
TRNSPSPD	DLOAD	PDDL		# ENTER WITH MATRIX IN PD LIST
			2
			6
		STODL	2
		STADR
		STODL	6
```

The lunar module drops into the machine's own instructions, nine pairs of `INDEX FIXLOC` and `DXCH` that swap the numbers in place ([Luminary099 `ATTITUDE_MANEUVER_ROUTINE.agc`, lines 682-688](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L682-L688)):

```
TRNSPSPD	EXIT			# ENTER WITH MATRIX AT 0 IN PD LIST
		INDEX	FIXLOC
		DXCH	12
		INDEX	FIXLOC
		DXCH	16
		INDEX	FIXLOC
		DXCH	12
```

Same specification, rewritten underneath. ([A Computer Inside the Computer](09-computer-inside.md) explains the two languages.)

So the differences sit where the jobs differed, landing against re-entry, plus a few fingerprints of two teams' habits.

## Renamed, not different

Some differences are only names. Nine files that a name match misses pair up on their code:

- two were renamed with their code intact: the rendezvous programs `P32-P33,_P72-P73` and `P32-P35,_P72-P75`, and `ANGLFIND` and `ATTITUDE_MANEUVER_ROUTINE`;
- the command module's star tables sit, almost whole, inside the lunar module's `CONTROLLED_CONSTANTS`;
- one command module file, `IMU_CALIBRATION_AND_ALIGNMENT`, was split into two lunar module files;
- four do the same job for a different vehicle and were rewritten: sextant marking and the lunar module's alignment telescope (`SXTMARK` and `AOTMARK`), the two geometry files, the two `SERVICER` files and the two S-band antenna files.

Routines were renamed too. The matcher that never reads names finds 41 routine pairs with different names whose code or shape still agree. `R60CSM` and `R60LEM` are the same attitude-maneuver routine, renamed for each vehicle; they keep five layers out of six measurable (shape, comments, data, calls and place in the file). `P40BLNKR` and `P41BLANK` are another pair. <!-- EDITOR: the renamed-files table (code and name scores) goes to the methods page. Not R62DISP/R62FLASH: Luminary keeps R62DISP as an alias (`R62DISP EQUALS R62FLASH`, R60,R62.agc:576), so it is not a clean rename. -->

## Read them yourself

The twin viewer puts any routine from one program beside its twin in the other. It shows the measurements first, then both listings. Pick a file or a kind of pair, or search for a name.

<iframe src="../viewer/index.html#cm=WCALC&lm=NOGIMLOC" title="Apollo 11 twin viewer: command module and lunar module routines side by side" style="width:100%;height:1500px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the viewer in its own tab](../viewer/index.html). Three pairs to start with:

- [`WCALC` and `NOGIMLOC`](../viewer/index.html#cm=WCALC&lm=NOGIMLOC): the same entry with a vehicle-specific body (kind 2 above).
- [`TRNSPSPD`](../viewer/index.html#r=TRNSPSPD): same comment, different handwriting.
- [`R60CSM` and `R60LEM`](../viewer/index.html#cm=R60CSM&lm=R60LEM): a twin with two names.

<!-- EDITOR: the twin viewer only takes index links (#p<n>); these indices are for viewer/data.json as of 2026-12-03 (1,437 pairs) and break if the data is rebuilt. The lineage viewer (post 11) takes routine names; decide whether to merge the two viewers or give this one name links (outline README decision 7). -->

Neither program was written from scratch. Most of the code in both spacecraft had flown before, and most of it flew again. Next: [Frequent Flyers](07-frequent-flyers.md).

## Has anyone measured this before?

Not that we found. Daniel Rankin's 1972 MIT thesis counted how many words changed in each release of the programs. Derek Jones re-plotted Rankin's counts on *The Shape of Code* in 2025 and, in the comments, wondered how much code the two spacecraft shared. AGC-Bench (Raj, 2026) checks whether its benchmark routines appear word for word in Comanche 055 and Luminary 099, but does not compare the two programs. Virtual AGC notes the overlap but publishes no comparison. The methods we use are not new: matching call graphs is how binary-diffing tools work, and comparing products copied from one code base is a known kind of study. Applying them to Apollo is what we have not seen before. <!-- EDITOR: AGC-Bench URL unverified (fact-check 2026-12-03); preprint not fully read. Mindell and Sunburst and Luminary not yet searched. Never say "first". -->

## Before publishing

- [ ] Cold-reader test (owner decision 9): can someone who has not read the other posts follow "How alike? Two numbers, two questions"?
- [ ] AGC-Bench: find and verify the URL; read the preprint before citing it.
- [ ] Check *Digital Apollo* (Mindell) and *Sunburst and Luminary* (Eyles) before any claim about how MIT kept the two programs in step. No source found yet describes how a shared-code change was carried from one program to the other.
- [x] The label-by-label link count (87-93% identical) now cites the independent recount in `recount/` (report, scripts, `analyse.out`), owner decision 2026-12-03.
- [ ] Re-grade the hand readings (the 39 blind answer keys) against the Virtual AGC scans, or say on the methods page that they were graded on the older copy.
- [x] Viewer deep links now go by routine name (`#r=NAME`, `#cm=CM&lm=LM`), so they survive a rebuild of `viewer/data.json`; old `#p<n>` links still work.
- [ ] Methods page: the full twin-layer table, the renamed-files table, Figures 2b/3b (matched by name), the link-length table, the corrections (PINBALL 15 files, FALTON 14/10, R60CALL 46 lines).
- [x] Figure 1 (per-file chart) redrawn from `figures/4_file_overlap_chart.json` with `tools/fig4_png.py` (48 files).
- [x] Numbers moved to the Virtual AGC re-run (outlines/post10-virtual-agc-before-after.md, outlines/numbers-rerun-2026-12-03.md).

## Sources

- Apollo 11 flight programs Comanche 055 (command module) and Luminary 099 (lunar module), Virtual AGC transcription: [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca; [Luminary page](https://www.ibiblio.org/apollo/Luminary.html) (Retread note).
- J. A. Hand, ed., *MIT's Role in Project Apollo*, Final Report R-700, Vol. I, MIT Charles Stark Draper Laboratory, October 1971, §10.1, p. 148: [PDF](https://web.mit.edu/digitalapollo/Documents/Chapter5/mitroleapollovi.pdf).
- Apollo Lunar Surface Journal, Apollo 11 post-landing (Collins on relay, the P22 update): <https://apollojournals.org/alsj/a11/a11.postland.html>.
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972: [DSpace](https://dspace.mit.edu/handle/1721.1/14107).
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Akash Raj, "AGC-Bench", preprint, 2026 (URL unverified).
- Our studies in this repo: `shared_code/` (code lines), `twins/` (twin layers), `file_pairs.json` (renamed files), `link_length_vs_random.json` and `figures/` (call-graph pictures), `viewer/` (twin viewer).
