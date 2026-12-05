---
title: "Two Spacecraft, One Program"
subtitle: "Apollo 11 flew two programs. How much of them was one?"
---

<!--
DRAFT SHELL for gitgalaxy.io (post 10, "Two Spacecraft, One Program"). Planning copy, kept in the repo.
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
Series frame 2026-12-05 (blog/outlines/series-frame-2026-12-05.md): reframed as an investigation, opening on the shared
out-of-date comment (publisher, reviews/series-framing-2026-12-05/publisher.md).
Conventions: AGC quotes copied exactly from the Virtual AGC transcription (typos kept, [sic]) with their lines;
"EDITOR" notes come out before publishing.
-->

<p class="track">The record · 2 of 4</p>

> **Draft.** Every number here comes from comparing the two Apollo 11 flight programs routine by routine with GitGalaxy, our own code scanner, on the Virtual AGC transcription (commit b2608ca). Quotes are copied from that source and linked to their lines.

## A shared mistake

Both of Apollo 11's computers carried the same mistake. In the command module, the Executive, the part of the program that runs jobs, labels its job space ["SEVEN SETS OF ELEVEN REGISTERS EACH."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L163-L163) The lunar module's Executive [says the same](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162-L162).

The comment is wrong twice. A set is one job's scratch space, and both programs used 12 registers per set, not eleven: the command module's code says ["12 REGISTERS PER CORE SET."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L322-L322), and the lunar module's [says the same](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323-L323). And the lunar module had eight sets, not seven. Its memory map says ["EIGHT SETS OF 12 REGISTERS EACH"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L395-L395), where the command module's says ["SEVEN SETS OF 12 REGISTERS EACH."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L1646-L1646)

The same comment is already in [Sundance](https://github.com/virtualagc/virtualagc/blob/b2608ca/Sundance306ish/EXECUTIVE.agc#L140), the Apollo 9 lunar module program, and nobody updated it. When two documents share a copying error, they usually share an ancestor.

## The two programs

Apollo 11 carried two identical guidance computers (see [The Fourth Astronaut](06-the-fourth-astronaut.md) for the machine). The command module, *Columbia*, ran a program called Comanche 055. The lunar module, *Eagle*, ran Luminary 099. A program is built from *routines*, named pieces that each do one job. Side by side, the two look like separate programs of about the same size.

| | Comanche 055 (command module) | Luminary 099 (lunar module) |
| --- | ---: | ---: |
| Program files | 83 | 89 |
| Code lines (not blank, not only a comment) | 39,787 | 40,039 |
| Routines | 1,533 | 1,460 |
| Links between routines (calls and jumps) | 3,869 | 3,960 |

A *link* is one routine handing work to another, by calling it or jumping to it. Counted line by line and link by link, the two programs are one shared base with two different mission layers on top. Two numbers say how alike they are:

- **About half of the code is the same.** 51.4% of the command module's code lines are also in the lunar module's program, in the same order, and 52.3% the other way.
- **Where both programs have the same routine, the wiring is almost the same.** 967 routine names appear in both programs (48% of all the distinct names). Of the links between those routines, 81% are identical: the same routine calls or jumps to the same other routine. We have no baseline to set it against yet, such as the share between two releases of the same program.

## The shared skeleton

Figure 1 shows, file by file, how many routine names the two programs share.

<div class="scroll-x">

![Figure 1. Routine names shared per file, Comanche 055 vs Luminary 099 (48 files with routines in both programs; GitGalaxy scans of Virtual AGC b2608ca, engine fbe02c1647)](../figures/4_file_overlap.png)

</div>

Most of the files near the top belong to the operating system. There, 19 files share 90% or more of their routine names: the Executive (which runs jobs), the Waitlist (which runs timed tasks), the interpreter, Pinball, restarts and the self-check. A few small mission programs, such as Stable Orbit (P38-P39), share as much. Most of the files at the bottom are mission programs: rendezvous (P20-P25), engine burns (P40-P47), star alignment (P51-P53).

The code lines tell the same story. Take Pinball, the program that ran the keyboard and little display through which Buzz Aldrin kept asking *Eagle*'s computer for numbers during the landing ([Program Alarm](04-program-alarm.md) tells that story). *Columbia*'s computer ran Pinball too, with the same keys, the same "verb and noun" grammar and almost the same code. Pinball's main file has 243 routines in the lunar module and 242 in the command module. Of its 2,460 lines of code, 96.5% are the same in both, in the same order.

<!-- EDITOR: Collins was on relay at touchdown ("I was missing all the action", ALSJ 102:58:12); his P22 searches for Eagle began on the next pass (103:06:11). Do not put him at the keyboard at landing. Post 6 (Program Alarm) owns the Noun 68 scene. -->

<details class="method">
<summary>How we counted: the per-file shares</summary>

**How much of each shared file is the same?** In the command module's program, these files are almost entirely also in the lunar module's:

- the interpreter, 99.6% of its code lines (see [A Computer Inside the Computer](09-computer-inside.md));
- the self-check, 99%; the Executive, 98%; the restart routine, 98%; the Waitlist, 95%;
- Pinball's main file, 96.5%; telemetry, 98%;
- conic subroutines (orbit math), 97%; orbital integration, 95%;
- the rendezvous targeting programs P32-P35, 87-93%.

</details>

The shared layer is older than either program. MIT's final report on its Apollo work says that the test programs it built in 1964-67, to support checkout before launch, each "contained various interface routines common to all. Such routines included INTERPRETER, EXECUTIVE, WAITLIST, ... PINBALL, AND AGC SELF-CHECK" (R-700, Vol. I, J. A. Hand, ed., October 1971, §10.1, p. 148). Most of that list is the shared layer we measure. The report describes those early test programs, not Comanche and Luminary, so the list shows the shared layer's ancestors.

From that common base the two lines grew apart flight by flight: Colossus and then Comanche for the command module, Sundance and then Luminary for the lunar module ([Frequent Flyers](07-frequent-flyers.md) follows both lines from flight to flight).

<details class="curious">
<summary>For the curious: the full list, and where MIT switched</summary>

**1. What else is on MIT's list?** In full, the routines "common to all" were: "INTERPRETER, EXECUTIVE, WAITLIST, PHASE TABLE MAINTENANCE, FRESH START and RESTART, T4RUPT including DSKY servicing, IMU TURN-ON, FAILURE MONITOR, OPTICS servicing, IMU MODE SWITCHING, OPTICS MARKING, EXTENDED VERBS, UPLINK and DOWNLINK, ALARM and ABORT, INFLIGHT ALIGNMENT, PINBALL, AND AGC SELF-CHECK".

**2. Is there a marker of the switch to lunar module work?** Virtual AGC adds that an early lunar module program, Retread, marks the point where MIT went "from writing CM code to writing LM code".

</details>

## Where the two programs differ, and why

A common ancestor explains the sameness. We sorted the differences into four groups, from different jobs down to different wording, and followed each back as far as the source goes.

### 1. Different missions, different code

This group is the biggest. Pairing renamed files leaves 21 command module files and 26 lunar module files with no counterpart at all. On one side: re-entry, thrust-vector control and the command module's autopilots. On the other: landing, ascent, the throttle and the lunar module's autopilots. Their files have names like `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc` and `THE_LUNAR_LANDING.agc` (the people behind those names are in [The People in the Code](10-the-people-in-the-code.md)).

Even files with the same name can hold different code. The command module's autopilots share at most about a fifth of their code lines with the lunar module's, and its re-entry code almost none.

The rendezvous file P20-P25 has 85 routines in one program and 146 in the other, and only 2% of their names are shared. The lunar module's landing programs are the mirror image.

<details class="method">
<summary>How we counted: the shares, file by file</summary>

**How much of the command module's mission code is also in the lunar module's?**

- the autopilots, jet selection and automatic maneuvers share 0-21% of their code lines with the lunar module;
- re-entry (`REENTRY_CONTROL`, the entry autopilot, P61-P67) shares 1-8%;
- the engine-burn programs P40-P47 share 18%;
- sextant marking and its own rendezvous navigation, P20-P25, share 10-18%.

</details>

### 2. Same entry, a vehicle-specific body

Both programs call one name, `LOCSKIRT`, to choose how fast to turn the spacecraft. Behind that name, each has its own code.

The two menus of turning speeds differ. The command module offers ".05 DEG/SEC" up to "2 DEG/SEC" ([Comanche055, lines 72-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L72-L78)). The lunar module offers "0.2 DEG/SEC" up to "10.0 DEG/SEC" ([Luminary099, lines 69-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L69-L75)). The lunar module could turn five times faster than the command module's fastest choice, and the command module had a very slow setting the lunar module did not offer. <!-- EDITOR: a sentence on WHY (mass, inertia, the CSM as a stable platform) needs a source; do not explain without one. Despite the header "DETECTING GIMBAL LOCK", neither file has a gimbal-lock check in this release; Figure 1's 0% for this file is a naming effect (the shared code sits under a different entry label). -->

The command module's version also does extra steps that the lunar module's lacks.

<details class="curious">
<summary>For the curious: the two listings side by side</summary>

**1. Where does the name lead in each program?** The command module ([Comanche055 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 41-46](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L41-L46)):

```
# DETECTING GIMBAL LOCK
LOCSKIRT        EQUALS  WCALC
WCALC           LXC,1   DLOAD*
                        RATEINDX
                        ARATE,1 
                SR4     CALL            # COMPUTE THE INCREMENTAL ROTATION MATRIX
```

And the lunar module ([Luminary099 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 40-47](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L40-L47)):

```
# DETECTING GIMBAL LOCK
LOCSKIRT        EQUALS  NOGIMLOC

NOGIMLOC        SET
                        CALCMAN3
WCALC           LXC,1   DLOAD*
                        RATEINDX        # CHOOSE THE DESIRED MANEUVER RATE
                        ARATE,1         # FROM A LIST OF FOUR
```

In the lunar module, `LOCSKIRT` first sets a flag for "no final roll" and then falls into its own `WCALC`.

**2. How are the turning speeds stored?** As fractions of 22.5 degrees a second, the scale written after each `$`. `RATEINDX` picks one: 0, 2, 4 or 6, stepping two words at a time because each rate is a double word (`2DEC`). The command module's menu:

```
ARATE           2DEC    .0022222222     # = .05 DEG/SEC

                2DEC    .0088888889     # = .2 DEG/SEC
                
                2DEC    .0222222222     # = .5 DEG/SEC
                
                2DEC    .0888888889     # = 2 DEG/SEC                $22.5 DEG/SEC
```

<small>[Comanche055 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 72-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L72-L78)</small>

The lunar module's:

```
# THE FOUR SELECTABLE FREE FALL MANEUVER RATES SELECTED BY
# LOADING RATEINDX WITH 0, 2, 4, 6, RESPECTIVELY

ARATE           2DEC    .0088888888     # = 0.2 DEG/SEC         $ 22.5 DEG/SEC

                2DEC    .0222222222     # = 0.5 DEG/SEC         $ 22.5 DEG/SEC
                
                2DEC    .0888888888     # = 2.0 DEG/SEC         $ 22.5 DEG/SEC
                
                2DEC    .4444444444     # = 10.0 DEG/SEC        $ 22.5 DEG/SEC
```

<small>[Luminary099 `GIMBAL_LOCK_AVOIDANCE.agc`, lines 66-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L66-L75)</small>

Check two: 2 ÷ 22.5 = 0.0888…, and 10 ÷ 22.5 = 0.4444…. The fastest rate is still under half of full scale, so there is room for the products that follow. Both versions then work out how long the turn takes: the angle times `ANGLTIME` (100 × 2<sup>-19</sup> = 0.000190735, written `100B-19`, a "FUDGE FACTOR TO CONVERT … MANEUVER ANGLE TO MANEUVER TIME", [Luminary099, lines 77-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L77-L78)), divided by the chosen rate (`DMP DDV*`). The physics is just time = angle ÷ rate: a 90° turn takes 45 s at 2°/s, and 9 s at the lunar module's 10°/s.

**3. What extra steps does the command module's take?** It turns the rates into its own control axes, with a ["ROTATION MATRIX FROM S/C AXES TO CONTROL"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L83-L83). It adds an ["ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L65-L65). The lunar module's has neither.

</details>

### 3. Same code, reached differently

The file of powered-flight helper routines is mostly the same in both programs: four-fifths of the command module's code lines are also in the lunar module's file. Both carry the same helpers for converting a direction between the spacecraft's own axes and the guidance platform's.

The two programs reach those helpers through different doors. The lunar module uses one set of entry points, in ten places, that the command module never touches; the command module uses different ones. The library was carried whole, including doors one craft never used.

<details class="curious">
<summary>For the curious: the doors, by name</summary>

**1. Which doors does the lunar module use?** The short entries `CDU*SMNB`, `TRG*SMNB` and `CDU*NBSM`, in ten places in its landing, alignment, rendezvous and burn code. One is in rendezvous navigation: ["ROTATE LOS AT MARKTIME FROM SM TO NB."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L3426-L3426)

**2. Which does the command module use?** It never uses those three. It reaches the same conversion through others, `*SMNB*` and `*NBSM*`, from its sextant and burn code ([Comanche055 `P20-P25.agc`, line 1642](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P20-P25.agc#L1642-L1642)) and its [antenna code](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/S-BAND_ANTENNA_FOR_CM.agc#L73-L73).

**3. What is behind the doors?** Six entry points, two to three instructions each, all funnelling into one routine, `AX*SR*T`, that does the actual rotation. The doors differ only in where the angles come from and which way to turn:

```
CDU*SMNB        EXIT
                TC      CDUTRIGS
                TCF     C*MM*N1

TRG*SMNB        EXIT
                TC      CD*TR*GS
C*MM*N1         TC      MPACVBUF        # AX*SR*T EXPECTS VECTOR IN VBUF
                CS      THREE           # SIGNAL FOR SM TO NB TRANSFORMATION
C*MM*N2         TC      AX*SR*T
                TC      INTPRET
                VLOAD   RVQ
                        VBUF

CDU*NBSM        EXIT
                TC      CDUTRIGS
                TCF     C*MM*N3

TRG*NBSM        EXIT
                TC      CD*TR*GS
C*MM*N3         TC      MPACVBUF        # FOR AX*SR*T
                CA      THREE           # SIGNAL FOR NB TO SM TRANSFORMATION
                TCF     C*MM*N2
...
*SMNB*          EXIT
                TCF     C*MM*N1

*NBSM*          EXIT
                TCF     C*MM*N3
```

<small>[Luminary099 `POWERED_FLIGHT_SUBROUTINES.agc`, lines 179-200 and 212-216](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L179-L216); the command module's file has the same six doors at lines 192-231</small>

Read it door by door:

- `CDU*` doors first call `CDUTRIGS`, which reads the platform's gimbal angles live from the CDU counters and takes their sines and cosines.
- `TRG*` doors call `CD*TR*GS` instead, which uses angles saved earlier at `CDUSPOT`, for instance the angles at the moment of a star mark.
- The `*SMNB*` and `*NBSM*` doors skip the trigonometry altogether and reuse the last sines and cosines. The header says why: "JUST AS CD*TR*GS NEED BE CALLED ONLY ONCE FOR EACH SERIES OF TRANSFORMATIONS USING THE SAME ANGLES" ([lines 206-207](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L206-L207)), so a run of conversions pays for the sines once.
- The direction is one number in the accumulator: `CS THREE` leaves −3 for stable member to navigation base, `CA THREE` leaves +3 for the reverse, and `AX*SR*T` reads the sign.

So the lunar module's choice of `CDU*SMNB` and the command module's of `*SMNB*` is a choice of when to recompute the sines, not a different rotation.

</details>

### 4. Same algorithm, different wording

The last group is the smallest. In the orbit math, at the same spot in Kepler's equation, the command module writes ([Comanche055 `CONIC_SUBROUTINES.agc`, lines 801-804](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/CONIC_SUBROUTINES.agc#L801-L804)):

```
                STCALL  T
                        BRNCHCTR
NEGTOVFL        STCALL  XMIN
                        CMNTOVFL
```

and the lunar module writes ([Luminary099 `CONIC_SUBROUTINES.agc`, lines 812-817](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L812-L817)):

```
                STORE   T
                GOTO
                        BRNCHCTR
NEGTOVFL        STORE   XMIN
                GOTO
                        CMNTOVFL
```

`STCALL` stores a result and then calls the next routine; here it does the same job as the lunar module's `STORE` then `GOTO`. In this file the command module uses `STCALL` 12 times and the lunar module once.

We first read this as two teams' habits. The command module's own older programs say otherwise. Colossus 249, which flew Apollo 9, has [the lunar module's `STORE` and `GOTO` lines](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus249/CONIC_SUBROUTINES.agc#L844-L849). The `STCALL` version [first appears in Comanche 045](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche045/CONIC_SUBROUTINES.agc#L776-L779), the Apollo 10 command module program. So someone went through the command module's code between those two flights and folded pairs of instructions into one. We found no record of why.

<details class="curious">
<summary>For the curious: the STCALL counts, and a second example</summary>

**1. How often does each program use `STCALL`?** Across the whole program, Colossus 249 uses `STCALL` 206 times and Comanche 045 244 times (Comanche 055: 245; Luminary 099: 200).

**2. Does it change our counts?** Each `STCALL` also leaves a return point, which our scanner counts as a routine. That is why the command module's orbit-math file has 19 routines to the lunar module's 13.

**3. Is there another example?** Yes: `TRNSPSPD`, which transposes a 3-by-3 matrix (swaps its rows and columns). Both programs carry the same header comment, "TRANSPOS TRANSPOSES A 3X3 MATRIX" ([Comanche055 `ANGLFIND.agc`, line 291](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L291-L291); [Luminary099 `ATTITUDE_MANEUVER_ROUTINE.agc`, line 675](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L675-L675)). Then they part ways. The command module does it in the interpreter's language ([Comanche055 `ANGLFIND.agc`, lines 298-303](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L298-L303)):

```
TRNSPSPD        DLOAD   PDDL            # ENTER WITH MATRIX IN PD LIST
                        2
                        6
                STODL   2
                STADR
                STODL   6
```

The lunar module drops into the machine's own instructions, nine pairs of `INDEX FIXLOC` and `DXCH` that swap the numbers in place ([Luminary099 `ATTITUDE_MANEUVER_ROUTINE.agc`, lines 682-688](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L682-L688)):

```
TRNSPSPD        EXIT                    # ENTER WITH MATRIX AT 0 IN PD LIST
                INDEX   FIXLOC
                DXCH    12
                INDEX   FIXLOC
                DXCH    16
                INDEX   FIXLOC
                DXCH    12
```

</details>

The source does not say which version came first: each spacecraft's family of programs keeps its own from Apollo 8 and 9 on. ([A Computer Inside the Computer](09-computer-inside.md) explains the two languages.)

## Renamed files and routines

Nine files have different names in the two programs but still pair up, by their code or by their job. Some kept most of their code under the new name, such as the rendezvous programs. Four were largely rewritten to do the same job for the other vehicle, such as the command module's sextant marking and the lunar module's telescope marking, so they pair by role more than by code.

<details class="method">
<summary>How we counted: the renamed files and routines</summary>

**1. Which files kept their code?** The rendezvous programs (`P32-P33,_P72-P73` and `P32-P35,_P72-P75`) and the attitude files (`ANGLFIND` and `ATTITUDE_MANEUVER_ROUTINE`) were renamed with most of their code. The command module's star tables sit, almost whole, inside the lunar module's `CONTROLLED_CONSTANTS`, and one command module file was split into two.

**2. Which were rewritten?** Sextant and telescope marking (`SXTMARK` and `AOTMARK`), the two geometry files, the two `SERVICER` files and the two S-band antenna files.

**3. Were routines renamed too?** Yes. Matching by code and shape alone, without names, turns up 41 pairs of routines with different names. `R60CSM` and `R60LEM` are the same attitude-maneuver routine, renamed for each vehicle; they agree on five of the six layers we could measure (shape, comments, data, calls and place in the file). `P40BLNKR` and `P41BLANK` are another pair. <!-- EDITOR: the renamed-files table (code and name scores) goes to the methods page. Not R62DISP/R62FLASH: Luminary keeps R62DISP as an alias (`R62DISP EQUALS R62FLASH`, R60,R62.agc:576), so it is not a clean rename. -->


</details>

## Read them yourself

The twin viewer puts any routine from one program beside its twin in the other. It shows the measurements first, then both listings. Pick a file or a kind of pair, or search for a name.

<iframe src="../viewer/index.html#cm=WCALC&lm=NOGIMLOC" title="Apollo 11 twin viewer: command module and lunar module routines side by side" style="width:100%;height:1100px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the viewer in its own tab](../viewer/index.html). Three pairs to start with:

- [`WCALC` and `NOGIMLOC`](../viewer/index.html#cm=WCALC&lm=NOGIMLOC): the same entry with a vehicle-specific body (group 2 above).
- [`TRNSPSPD`](../viewer/index.html#r=TRNSPSPD): same comment, different handwriting.
- [`R60CSM` and `R60LEM`](../viewer/index.html#cm=R60CSM&lm=R60LEM): a twin with two names.

## The wiring, drawn

<div class="scroll-x wide">

![Figure 2. Each program's call graph, laid out on its own. Every dot is a routine and every line a call or jump. Blue dots: routines both programs have; orange dots: routines only one has. Grey lines: links both programs have; orange lines: links only this program has. The panel subtitles count each caller-to-callee pair once (3,826 and 3,926 links); the table above counts every call or jump (3,869 and 3,960), because some routines call the same routine more than once.](../figures/1_raw.png)

</div>

Drawn on its own, each program's web of routines and links is a tangle, and the two tangles look nothing alike. That says little, because the layout software puts the same structure somewhere different every time it runs.

<div class="scroll-x wide">

![Figure 3. Left: Comanche 055's own layout, the same picture as Figure 2's left panel. Right: Luminary 099 on that layout, matched by structure only (name-blind): its 1,164 matched routines sit where their partners sit, and the rest settle around their neighbors.](../figures/2_luminary_on_comanche_sfs.png)

</div>

So we matched routines without reading their names, by the shape of each routine and its links alone, and drew each lunar module routine where its partner sits in the command module's picture. Read the picture as an illustration of the shared wiring; the 81% of matching links above is the measurement.

<details class="method">
<summary>How we checked: how well the name-blind matching works</summary>

**1. How many routines got a partner?** The matcher pairs 1,164 of the lunar module's 1,460 routines (and, the other way, 1,162 of the command module's 1,533).

**2. When we can check by name, how often is it right?** 86% of the time (694 of 809 pairs).

**3. Where are the doubtful ones?** Among the 470 pairs whose names differ, 382 agree on nothing but shape, so many of those are probably wrong.

**4. Do the links really line up?** On the borrowed map the lunar module's links are about a third as long (0.35) as when the same routines are placed at random, and none of 1,000 random placements came close.

**5. Why is the picture still only an illustration?** Matching by link shape helps produce that short-link result, so it cannot also prove the wiring is shared.

</details>

<!-- EDITOR: methods page: Figure 4 (Comanche on Luminary, ../figures/3_comanche_on_luminary_sfs.png, ratio 0.347), the name-matched maps (ratio 0.245 / 0.28), z = 24 to 40, Figures 2b/3b; data link_length_vs_random.json. A stronger null (degree-preserving shuffle, or an unrelated program) is owed before any claim beyond illustration. -->

## How we counted

GitGalaxy read every routine, call and jump in both programs. The rules are below, with how much the answers move when they change. A separate recount, written without GitGalaxy, checked the main figures. <!-- EDITOR: the old line "checked against hand readings of every file" is gone: those keys (8,860 of 8,861 calls, 5,826 of 5,838 jumps) were graded on the older mirror copy. Methods page, with that caveat, until re-graded on Virtual AGC. -->

<details class="method">
<summary>How we counted: the rules, and how much they move the answers</summary>

**Code lines.** A code line is a line of source that is not blank and not only a comment. Each file is paired with one partner file in the other program, usually the file of the same name; renamed, split and merged files are paired by their content. The two files' lines are lined up in order, and a line counts as shared if it is found in the partner too. Here is how much the answer moves with the rule:

| Way of counting | Command module code lines also in the lunar module's program |
| --- | ---: |
| Partner files, lines in order (the headline) | 51.4% (20,452 of 39,787) |
| Same-named files only, lines in order | 45% |
| Any matching line anywhere, order ignored (an upper bound) | about 64% |
| Each file against a deliberately wrong partner (chance) | 1.1-1.5% |

The gap between 45% and 51% is almost all renamed and split files, such as the rendezvous programs P32-P33, which the lunar module's program files as P32-P35. The separate recount gets the same 45% for same-named files. Under every rule, the vehicle-specific half of each program (autopilots, re-entry, landing) shares almost nothing with the other craft. That is what holds the total near half.

**Links.** The 81% counts only links between the 967 routines both programs have under the same name. Of those 2,297 links, 1,861 are in both, 209 only in the command module and 227 only in the lunar module. The count leaves out every routine only one program has, every renamed routine, and what the instructions say. Which labels count as routines matters too. The separate recount, written without GitGalaxy, draws routine boundaries two other ways and gets 79-85% on the same measure. Its report and scripts are in [`recount/`](../recount/README.md). <!-- EDITOR: post 11 (Frequent Flyers) links here for this reconciliation. Methods page: the recount's per-side figures (87-93%) are identical / one side, not identical / all, so they are not comparable with 81%. Still owed: a baseline, the identical-link share between two releases of the same line. -->

**Twins.** A shared name does not mean shared code. So we compared each of the 967 name pairs layer by layer: the instructions, the shape of the code, the comments, the data it touches, its calls and its place in the file. 690 pairs (71%) are full twins, matching on the code or on its shape. That is 82% in the system files and 50% in the mission code. At the other end, 45 pairs share nothing but a name. Comments held up better than code: where both routines have them, they match in 90% of pairs, against 76% for the code text. One reading is that a comment was kept as the specification while the code under it changed, but the source does not say so. <!-- EDITOR: full layer table (all / system / mission; calls 95%, data 91%, place 85%; the comment figure counts ties) goes to the methods page; twins/FINDING.md has it. ENEMA (78 lines vs 3) is a routine-boundary effect of the LM's new GOPROG2 label: methods page, not evidence. -->


</details>

## Has anyone measured this before?

Not that we found. Daniel Rankin's 1972 MIT thesis counted how many words changed in each release of the programs. Derek Jones re-plotted Rankin's counts on *The Shape of Code* in 2025 and, in the comments, wondered how much code the two spacecraft shared. AGC-Bench (Raj, 2026) checks whether its benchmark routines appear word for word in Comanche 055 and Luminary 099, but does not compare the two programs. Virtual AGC notes the overlap but publishes no comparison. The methods we use are not new: matching call graphs is how binary-diffing tools work, and comparing products copied from one code base is a known kind of study. We have not seen them applied to Apollo. <!-- EDITOR: AGC-Bench URL unverified (fact-check 2026-12-03); preprint not fully read. Mindell and Sunburst and Luminary not yet searched. Never say "first". -->

## One base, two mission layers

![Still 5 of the Apollo 11 mission cartoon, undocking: Eagle and Columbia split up in orbit around the Moon at mission time 100:12:00, Sunday 20 July, 1:44 PM EDT. The command module computer (Comanche 055) runs P20/P22 tracking as Collins flies on alone; the lunar module computer (Luminary 099) wakes up for a P52 alignment and the P40 descent-engine burn (DOI).](img/stills/phase-05.png)

When *Eagle* undocked from *Columbia* in lunar orbit, the two computers parted, each with its own copy of the Executive, the Waitlist, the interpreter, Pinball and the orbit math. On top of that base, *Eagle*'s carried landing and ascent, and *Columbia*'s carried re-entry. Only *Columbia*'s came home.

---

**Next:** [Frequent Flyers](07-frequent-flyers.md)\
By Apollo 9, MIT had written more than three times as much code as either computer could hold, and had replaced most of it.

## Before publishing

- [x] 2026-12-05 text-dump pass: opening split into comment / two errors / Sundance-and-ancestor paragraphs with links on the quoted words; detail (per-file shares, mission-code shares, MIT's full list and Retread, LOCSKIRT internals, helper entry names, STCALL counts, renamed-file list) moved into step-style folds; wiring fold rebuilt as five questions.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opening now says what the hardware had (12 words per set in both; the command module's seven sets from Comanche055 ERASABLE_ASSIGNMENTS line 1646, the lunar module's eight), bare link labels replaced by program and line; Figure 1 text no longer claims an operating-system-then-missions order (the 100% block includes P21, P38-P39, P76); the 81% gets a plain "no baseline yet" sentence (none on the methods page); "The wiring, drawn" statistics moved into a For-the-curious fold; ending no longer echoes the opening (ends on Columbia's copy coming home); undocking still moved to the closing section; footer now hooks 12's middle (143,000 words) instead of its last line; four murky sentences rewritten (LOCSKIRT, renamed files, renamed routines, "under every rule"), "turn out to" cut, "traces the family tree" fixed; rejected: none. Figure 2 link counts (3,826 / 3,926) disagree with the table: the table's 3,869 / 3,960 is right (live/sym-vagc/sym_files.txt, BEFORE_AFTER.md); the figure is the figures fixer's.
- [x] 2026-12-05 three-track pass: opening ends on the shared-ancestor sentence (the "This post follows…" line cut; the undocking moved to the close); closing now ends on the undocking scene and the uncorrected comment, not on a restatement of half and 81% (both stay in the body); teaser to Frequent Flyers now CALCTFF's 16 trips, so it no longer previews that post's opening.
- [x] 2026-12-05 series frame applied: question subtitle; opening on the shared Executive comment (re-checked against b2608ca; Sundance306ish `EXECUTIVE.agc` line 140); undocking still; Aldrin moved to the Pinball paragraph, no clock; wiring and "How we counted" moved late; ending answers, then the Next footer.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post10-two-spacecraft-one-program-2026-12-04.md): 4 corrections; one dangling modifier, "kind" made "group" to match the four groups, "nineteen" as a numeral.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post10-two-spacecraft-one-program-2026-12-04.md): long sentences split (links count, recount, gimbal, coordinate entries, renamed files), pronouns fixed, 96.5% moved up, pseudo-cleft and double "not" removed.

- [ ] Cold-reader test (owner decision 9): can someone who has not read the other posts follow "How alike? Two numbers, two questions"?
- [ ] AGC-Bench: find and verify the URL; read the preprint before citing it.
- [ ] Check *Digital Apollo* (Mindell) and *Sunburst and Luminary* (Eyles) before any claim about how MIT kept the two programs in step. No source found yet describes how a shared-code change was carried from one program to the other.
- [x] The label-by-label link count (87-93% identical) now cites the independent recount in `recount/` (report, scripts, `analyse.out`), owner decision 2026-12-03.
- [ ] Re-grade the hand readings (the 39 blind answer keys) against the Virtual AGC scans, or say on the methods page that they were graded on the older copy.
- [x] Viewer deep links now go by routine name (`#r=NAME`, `#cm=CM&lm=LM`), so they survive a rebuild of `viewer/data.json`; old `#p<n>` links still work.
- [ ] Methods page: the full twin-layer table, the renamed-files table, Figures 2b/3b (matched by name), the link-length table, the corrections (PINBALL 15 files, FALTON 14/10, R60CALL 46 lines).
- [x] Figure 1 (per-file chart) redrawn from `figures/4_file_overlap_chart.json` with `tools/fig4_png.py` (48 files).
- [x] Review pass 2026-12-03 (`reviews/post10-two-spacecraft-one-program-2026-12-03.md`) applied, each error checked against b2608ca: CM reaches the shared transform through `*SMNB*`/`*NBSM*`/`TRG*NBSM` (not idle); STCALL is a CM-line change between Colossus 249 and Comanche 045 (not two teams); "ELEVEN" stale in both programs (COREINC 12; LM 8 sets; same comment in Sundance); recount compared on the same measure (79-85%, analyse.out), "original assembler" dropped; hand-readings claim removed; shown maps' ratio 0.35, 382 of 470 different-name pairs flagged; restart routine and Pinball main file named; AGS-aware "guidance computers"; counting table with the controls; lineage paragraph; formula headings and recaps removed.
- [ ] Owner call kept: the title "Two Spacecraft, One Program" (HN says it overclaims; the subtitle now says "about half their code").
- [ ] Baseline for the 81%: identical-link share between two releases of the same line (e.g. Luminary 069 vs 099).
- [x] Numbers moved to the Virtual AGC re-run (outlines/post10-virtual-agc-before-after.md, outlines/numbers-rerun-2026-12-03.md).
- [x] 2026-12-05 technical folds: all listings re-copied verbatim with tabs expanded (columns now line up); LOCSKIRT fold adds both rate tables with the 22.5 deg/s scale worked (2/22.5, 10/22.5) and ANGLTIME (100 x 2^-19); SMNB doors fold shows the six entry points funnelling into AX*SR*T and what each door does. Methodology folds relabelled "How we counted"/"How we checked".

## Sources

- How we measured: [methods for this post](methods/10-two-spacecraft-one-program.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Apollo 11 flight programs Comanche 055 (command module) and Luminary 099 (lunar module), Virtual AGC transcription: [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca; [Luminary page](https://www.ibiblio.org/apollo/Luminary.html) (Retread note).
- J. A. Hand, ed., *MIT's Role in Project Apollo*, Final Report R-700, Vol. I, MIT Charles Stark Draper Laboratory, October 1971, §10.1, p. 148: [PDF](https://web.mit.edu/digitalapollo/Documents/Chapter5/mitroleapollovi.pdf).
- Apollo Lunar Surface Journal, Apollo 11 post-landing (Collins on relay, the P22 update): <https://apollojournals.org/alsj/a11/a11.postland.html>.
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972: [DSpace](https://dspace.mit.edu/handle/1721.1/14107).
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Akash Raj, "AGC-Bench", preprint, 2026 (URL unverified).
- Our studies in this repo: `shared_code/` (code lines), `twins/` (twin layers), `file_pairs.json` (renamed files), `link_length_vs_random.json` and `figures/` (call-graph pictures), `viewer/` (twin viewer).
