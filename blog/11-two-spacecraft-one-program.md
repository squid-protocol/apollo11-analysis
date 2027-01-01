---
title: "Two Spacecraft, One Program"
subtitle: "Apollo 11 flew two programs. What they share is what an Apollo spacecraft could do."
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
Owner's notes 2026-12-06: reshaped from a list of evidence into a lesson on sameness: Venn (Figure 1), the shared core by
part with what each part does and the core drawn per craft (Figure 2, tools/fig_sameness.py, shared_code/core_parts.json),
then what each craft kept, then project design; the shared-comment opening moved into a fold in the design section.
Conventions: AGC quotes copied exactly from the Virtual AGC transcription (typos kept, [sic]) with their lines;
"EDITOR" notes come out before publishing.
Owner's notes 2027-01-01: Figure 2 as an octagon, 2x2, same wiring (green) and unique wiring (red) apart, with percentages;
the two force-layout tangles (old Figures 4 and 5, figures/1_raw.png and 2_luminary_on_comanche_sfs.png) replaced by one
Figure 4 on the same octagon (tools/fig_sameness.py). The old pictures stay in article.md.
-->

<p class="track">The record · 2 of 4</p>

> **Draft.** Every number here comes from comparing the two Apollo 11 flight programs routine by routine with GitGalaxy, our own code scanner, on the Virtual AGC project's transcription of the Apollo Guidance Computer code (commit b2608ca). Quotes are copied from that source and linked to their lines.

## Two spacecraft, two jobs

Apollo 11 carried two identical guidance computers (see [The Fourth Astronaut](06-the-fourth-astronaut.md) for the machine) and gave them very different jobs. *Columbia*, the command module, had to carry three men to the Moon, wait in orbit and bring them home through the atmosphere. *Eagle*, the lunar module, had to land two of them, lift them off again and find *Columbia*. Each computer ran its own program: Comanche 055 in *Columbia*, Luminary 099 in *Eagle*.

One way to understand a program is to hold it against a close relative. What both programs have in common is what any Apollo spacecraft needed to function. And what is unique to each suggests unique functionality. So we laid the two programs side by side and asked three questions: how much is shared, what does the shared part do, and what is unique to each craft?

A program is built from *routines*, named pieces that each do one job. A *link* is one routine handing work to another, by calling it or jumping to it. We ran both programs through [GitGalaxy](https://github.com/squid-protocol/gitgalaxy), which lists every routine and every link, then read the source wherever the scan pointed.

| | Comanche 055 (command module) | Luminary 099 (lunar module) |
| --- | ---: | ---: |
| Program files | 83 | 89 |
| Code lines (not blank, not only a comment) | 39,787 | 40,039 |
| Routines | 1,533 | 1,460 |
| Links between routines (calls and jumps) | 3,869 | 3,960 |

Side by side, they look like two separate programs of about the same size.

## How much is shared

![Figure 1. Routine names in Comanche 055 and Luminary 099, drawn to scale: 967 names are in both programs, 566 only in the command module's and 493 only in the lunar module's (GitGalaxy scans of Virtual AGC b2608ca, engine fbe02c1647).](img/11-venn.svg)

About two of every three routines in each program have a twin of the same name in the other: 967 routines, which we will call the shared core. Three numbers say how alike the two programs are:

- **Two-thirds of the routines are shared by name.** 967 of the command module's 1,533 routines and of the lunar module's 1,460.
- **About half of the code is the same.** 51.4% of the command module's code lines are also in the lunar module's program, in the same order, and 52.3% the other way. The share of lines is lower than the share of names because a shared name does not promise identical code behind it.
- **The shared core is wired almost the same way.** Of the links between those 967 routines, 81% are identical: the same routine calls or jumps to the same other routine. For a baseline, we ran the same count on two releases of one program, the lunar module's programs for Apollo 11 and Apollo 12 (Luminary 099 and Luminary 116): 97% of their links are identical. Counting only the shared core, those two releases agree on 99%.

<details class="curious">
<summary>For the curious: has anyone measured this before?</summary>

Not that we found. Daniel Rankin's 1972 MIT thesis counted how many words changed in each release of the programs. Derek Jones re-plotted Rankin's counts on *The Shape of Code* in 2025 and, in the comments, wondered how much code the two spacecraft shared. Virtual AGC notes the overlap but publishes no comparison. The methods we use are not new: matching call graphs is how binary-diffing tools work, and comparing products copied from one code base is a known kind of study. We have not seen them applied to Apollo. <!-- EDITOR: AGC-Bench (Raj, 2026) cut 2027-01-01: no trace of it found online. Mindell and Sunburst and Luminary not yet searched. Never say "first". -->

</details>

## What the shared core does

The shared core is a list of what any Apollo spacecraft had to be able to do, whatever its mission. We sorted its 967 routines into parts by the file each one sits in. The grouping is ours, not that of MIT, whose Instrumentation Laboratory wrote both programs.

| Part of the shared core | What it does | Shared routines | Links inside the part that are identical |
| --- | --- | ---: | ---: |
| Jobs and timers | Decides what runs next: the Executive, the Waitlist and the timer housekeeping | 77 | 92% |
| Restarts and alarms | Recovers from trouble: restart, the alarm routines and the self-check | 69 | 85% |
| Interpreter | Runs the vector-math language most of the navigation is written in | 118 | 94% |
| Keyboard and display | Reads the crew's keys and writes the display: Pinball, its verbs and its nouns | 325 | 96% |
| Guidance platform | Switches on, aligns and corrects the gyroscope platform | 101 | 81% |
| Orbit math | Predicts where a spacecraft will be: conics, integration, time of free fall | 100 | 86% |
| Rendezvous and burns | Plans the burns that bring two spacecraft together, and runs an engine burn | 126 | 71% |
| Other shared routines | Telemetry, uplink, attitude maneuvers and smaller pieces | 51 | 85% |

The first four rows are an operating system: something to schedule the work, something to recover when it goes wrong, a language for the math and a way to talk to the crew. The next three are skills both spacecraft needed. Each had a gyroscope platform to keep aligned. Each had to know its own orbit. And each had to be able to plan a rendezvous.

*Eagle* was meant to fly up to *Columbia*. If it couldn't, *Columbia* could go and get it, because it carried nearly the same programs for planning the burns (P32 to P35). NASA's rules for the flight made that a condition of flying apart. *Columbia*'s guidance platform and computer, the "IMU AND CMC", were on the list of "MINIMUM CAPABILITIES FOR LM RESCUE", and without them the two craft were not to separate (rule 15-5; LM is the lunar module). About two hours before the landing, Houston read Michael Collins, alone in *Columbia*, the burn times for a rescue if *Eagle* had to abandon its descent.

Figure 2 draws the shared core for each spacecraft. Every dot is a routine, and it sits in the same place in all four drawings. On the left, in green, is the wiring both programs have. On the right, in red, is the wiring only that program has.

<div class="scroll-x wide">

![Figure 2. The 967 routines both programs have, grouped into the eight parts of the table and set at the corners of an octagon. Top row: Columbia (Comanche 055). Bottom row: Eagle (Luminary 099). Green lines (a, c) are the 1,861 links both programs have: 90% of Columbia's links in the shared core and 89% of Eagle's. Red lines (b, d) are links only that program has: 209 in Columbia's (10%) and 227 in Eagle's (11%). Not drawn: the 566 routines only Columbia has and the 493 only Eagle has. Drawings a and c are the same on purpose. About two-thirds of the green links run inside a part, so the dots hide many of them. The positions are for reading only.](img/11-core-map.svg)

</div>

The green web is the same for both spacecraft, and it is most of the picture: about nine in ten of each program's links in the shared core. (The 81% above is lower because it counts both programs' unique links at once.) The red lines are where the two programs differ. About two-thirds of them run between parts, and the links that cross from one file to another are the ones that changed most: 71% of those are identical, against 91% of the links that stay inside one file.

Figure 3 shows the same thing file by file: how many routine names each file shares.

<div class="scroll-x">

![Figure 3. Routine names shared per file, Comanche 055 vs Luminary 099 (48 files with routines in both programs; GitGalaxy scans of Virtual AGC b2608ca, engine fbe02c1647).](../figures/4_file_overlap.png)

</div>

Of the 48 files, 19 share 90% or more of their routine names. About half of those belong to the operating system, among them the Executive (which runs jobs), the Waitlist (which runs timed tasks), the interpreter, Pinball, restarts and the self-check. The rest are mostly small orbit, alignment and mission files, such as Stable Orbit (P38-P39). Most of the files at the bottom are mission programs: rendezvous (P20-P25), engine burns (P40-P47), star alignment (P51-P53).

The code lines agree. Take Pinball, the program that ran the keyboard and little display through which Buzz Aldrin kept asking *Eagle*'s computer for numbers during the landing ([Landing on the Moon during a Memory Flush](04-program-alarm.md) tells that story). *Columbia*'s computer ran Pinball too, with the same keys, the same "verb and noun" grammar and almost the same code. Pinball's main file has 243 routines in the lunar module and 242 in the command module. Of its 2,460 lines of code, 96.5% are the same in both, in the same order.

<!-- EDITOR: Collins was on relay at touchdown ("I was missing all the action", ALSJ 102:58:12); his P22 searches for Eagle began on the next pass (103:06:11). Do not put him at the keyboard at landing. Post 6 (Program Alarm) owns the Noun 68 scene. -->

<details class="method">
<summary>How we counted: the per-file shares</summary>

**How much of each shared file is the same?** In the command module's program, these files are almost entirely also in the lunar module's:

- the interpreter, 99.6% of its code lines (see [A Computer Inside the Computer](09-computer-inside.md));
- the self-check, 99%; the Executive, 98%; the restart routine, 98%; the Waitlist, 95%;
- Pinball's main file, 96.5%; telemetry, 98%;
- conic subroutines (orbit math), 97%; orbital integration, 95%;
- the rendezvous targeting programs P32-P35, 87-91%.

</details>

The shared core is older than either program. MIT's final report on its Apollo work says that the test programs it built in 1964-67, to support checkout before launch, each "contained various interface routines common to all. Such routines included INTERPRETER, EXECUTIVE, WAITLIST, ... PINBALL, AND AGC SELF-CHECK" (R-700, Vol. I, J. A. Hand, ed., October 1971, §10.1, p. 148). Most of that list is the shared core we measure. The report describes those early test programs, not Comanche and Luminary, so the list shows the shared core's ancestors.

Two lines of programs came from that common base: Colossus and then Comanche for the command module, Sundance and then Luminary for the lunar module. From Apollo 9 to Apollo 13 they kept about half their code in common ([Frequent Flyers](07-frequent-flyers.md) follows both lines from flight to flight).

<details class="curious">
<summary>For the curious: the full list, and where MIT switched</summary>

**1. What else is on MIT's list?** In full, the routines "common to all" were: "INTERPRETER, EXECUTIVE, WAITLIST, PHASE TABLE MAINTENANCE, FRESH START and RESTART, T4RUPT including DSKY servicing, IMU TURN-ON, FAILURE MONITOR, OPTICS servicing, IMU MODE SWITCHING, OPTICS MARKING, EXTENDED VERBS, UPLINK and DOWNLINK, ALARM and ABORT, INFLIGHT ALIGNMENT, PINBALL, AND AGC SELF-CHECK".

**2. Is there a marker of the switch to lunar module work?** Virtual AGC adds that an early lunar module program, Retread, marks the point where MIT went "from writing CM code to writing LM code".

</details>

## What each spacecraft kept for itself

A common ancestor explains much of the sameness, and some code crossed over later: the rendezvous programs P32 and P33 were in the lunar module's line first. The differences say what made each spacecraft itself. We sorted them into four groups, from different jobs down to different wording, and followed each back as far as the source goes.

### 1. Different missions, different code

This group is the biggest, and it is the two outer parts of Figure 1. Pairing renamed files leaves 21 command module files and 26 lunar module files with no counterpart at all. On one side: re-entry, thrust-vector control and the command module's autopilots. On the other: landing, ascent, the throttle and the lunar module's autopilots. Their files have names like `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc` and `THE_LUNAR_LANDING.agc` (the people behind those names are in [The People in the Code](10-the-people-in-the-code.md)).

Even files with the same name can hold different code. The file for rendezvous navigation, P20-P25, has 85 routines in the command module and 146 in the lunar module, and only 2% of their names are shared.

<details class="method">
<summary>How we counted: the shares, file by file</summary>

The command module's autopilots share at most about a quarter of their code lines with the lunar module's, and its re-entry code almost none. The lunar module's landing programs are the mirror image.

**How much of the command module's mission code is also in the lunar module's?**

- the autopilots, jet selection and automatic maneuvers share 0-24% of their code lines with the lunar module's;
- re-entry (`REENTRY_CONTROL`, the entry autopilot, P61-P67) shares 1-8%;
- the engine-burn programs P40-P47 share 18%;
- sextant marking and its own rendezvous navigation, P20-P25, share 10-18%.

</details>

<details class="method">
<summary>How we counted: the renamed files and routines</summary>

Nine pairs of files have different names but still match, by their code or by their job. Some kept most of their code under the new name, such as the rendezvous programs. Four were largely rewritten to do the same job for the other vehicle, such as the command module's sextant marking and the lunar module's telescope marking, so they pair by role more than by code.

**1. Which files kept their code?** The rendezvous programs (`P32-P33,_P72-P73` and `P32-P35,_P72-P75`) and the attitude files (`ANGLFIND` and `ATTITUDE_MANEUVER_ROUTINE`) were renamed with most of their code. The command module's star tables sit, almost whole, inside the lunar module's `CONTROLLED_CONSTANTS`, and one command module file was split into two.

**2. Which were rewritten?** Sextant and telescope marking (`SXTMARK` and `AOTMARK`), the two geometry files, the two `SERVICER` files and the two S-band antenna files.

**3. Were routines renamed too?** Yes. Matching by code and shape alone, without names, turns up 41 pairs of routines with different names. `R60CSM` and `R60LEM` are the same attitude-maneuver routine, renamed for each vehicle; they agree on five of the six layers we could measure (shape, comments, data, calls and place in the file). <!-- EDITOR: the renamed-files table (code and name scores) goes to the methods page. Not R62DISP/R62FLASH: Luminary keeps R62DISP as an alias (`R62DISP EQUALS R62FLASH`, R60,R62.agc:576), so it is not a clean rename. -->

</details>

### 2. Same entry, a vehicle-specific body

Both programs call one name, `LOCSKIRT`, to choose how fast to turn the spacecraft. Behind that name, each has its own code.

The two menus of turning speeds differ. The command module offers ".05 DEG/SEC" up to "2 DEG/SEC" ([Comanche055, lines 72-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L72-L78)). The lunar module offers "0.2 DEG/SEC" up to "10.0 DEG/SEC" ([Luminary099, lines 69-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L69-L75)). The lunar module's fastest setting was five times the command module's, and the command module had a very slow setting the lunar module did not offer. <!-- EDITOR: a sentence on WHY (mass, inertia, the CSM as a stable platform) needs a source; do not explain without one. Despite the header "DETECTING GIMBAL LOCK", neither file has a gimbal-lock check in this release; Figure 3's 0% for this file is a naming effect (the shared code sits under a different entry label). -->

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

**2. How are the turning speeds stored?** As fractions of 22.5 degrees a second, the scale written after each `$` in both menus ([Comanche055, lines 72-78](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L72-L78); [Luminary099, lines 66-75](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L66-L75)). Work two of them:

- 2 degrees a second is stored as 2 ÷ 22.5 = `.0888888889`, the command module's fastest choice.
- 10 degrees a second is stored as 10 ÷ 22.5 = `.4444444444`, the lunar module's fastest. It is still under half of full scale, so the products that follow have room.
- The turn time is angle ÷ rate: a 90° turn takes 45 s at 2°/s and 9 s at 10°/s.

**3. What extra steps does the command module's take?** It turns the rates into its own control axes, with a ["ROTATION MATRIX FROM S/C AXES TO CONTROL"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L83-L83). It adds an ["ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L65-L65). The lunar module's has neither.

</details>

### 3. Same code, reached differently

The file of powered-flight helper routines is mostly the same in both programs: four-fifths of the command module's code lines are also in the lunar module's file. Both carry the same helpers for converting a direction between the spacecraft's own axes and the guidance platform's.

The two programs reach those helpers through different doors. Both use one set of entry points. The lunar module also uses three more, in ten places, that the command module never touches. The library was carried whole, including doors one craft never used.

<details class="curious">
<summary>For the curious: the doors, by name</summary>

**1. Which doors does the lunar module use?** The short entries `CDU*SMNB`, `TRG*SMNB` and `CDU*NBSM`, in ten places in its landing, alignment, rendezvous and burn code. One is in rendezvous navigation: ["ROTATE LOS AT MARKTIME FROM SM TO NB."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P20-P25.agc#L3426-L3426)

**2. Which does the command module use?** It never uses those three. It reaches the same conversion through doors the lunar module uses too, `*SMNB*` and `*NBSM*`, from its tracking, sextant and burn code ([Comanche055 `P20-P25.agc`, line 1642](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P20-P25.agc#L1642-L1642)) and its [antenna code](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/S-BAND_ANTENNA_FOR_CM.agc#L73-L73).

**3. What is behind the doors?** Six entry points, two to three instructions each, all funneling into one routine, `AX*SR*T`, that does the rotation. Three of them:

```
CDU*SMNB        EXIT
                TC      CDUTRIGS
                TCF     C*MM*N1

TRG*SMNB        EXIT
                TC      CD*TR*GS
C*MM*N1         TC      MPACVBUF        # AX*SR*T EXPECTS VECTOR IN VBUF
                CS      THREE           # SIGNAL FOR SM TO NB TRANSFORMATION
C*MM*N2         TC      AX*SR*T
...
*SMNB*          EXIT
                TCF     C*MM*N1
```

<small>[Luminary099 `POWERED_FLIGHT_SUBROUTINES.agc`, lines 179-200 and 212-216](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L179-L216); the command module's file has the same doors at lines 192-231</small>

`CDU*SMNB` reads the gimbal angles live and takes their sines and cosines (`CDUTRIGS`); `TRG*SMNB` uses angles saved earlier, such as at a radar mark; `*SMNB*` skips the trigonometry and reuses the last sines. `CS THREE` leaves −3 in the accumulator, the signal for stable member to navigation base. The rotation behind every door is the same.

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

We first read this as two teams' habits. The command module's own older programs say otherwise. Between the Apollo 9 and Apollo 11 programs, someone went through the command module's orbit math and folded pairs of instructions into one. We found no record of why.

<details class="curious">
<summary>For the curious: when STCALL arrived, the counts, and a second example</summary>

**1. When did the command module's wording change?** Colossus 249, which flew Apollo 9, has [the lunar module's `STORE` and `GOTO` lines](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus249/CONIC_SUBROUTINES.agc#L844-L849). The `STCALL` version is [in place in Comanche 045](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche045/CONIC_SUBROUTINES.agc#L776-L779), the Apollo 10 command module program, and in Comanche 044 before it. Both of those are Virtual AGC's reconstructions, built from the Apollo 11 program.

**2. How often does each program use `STCALL`?** Across the whole program, Colossus 249 uses `STCALL` 207 times and Comanche 045 245 times (Comanche 055: 246; Luminary 099: 200). Most of the rise, 26 of 38, is the P32-P33 file, which was new to the command module; the orbit math file accounts for 11.

**3. Does it change our counts?** A call is enough to make our scanner count a label as a routine; the interpreter's `GOTO` is not. `STCALL` calls its destination, so six labels count as routines in the command module's file. The lunar module has the same six labels but reaches them with `GOTO` or a branch. That is why the command module's orbit-math file has 19 routines to the lunar module's 13.

**4. Is there another example?** Yes: `TRNSPSPD`, which transposes a 3-by-3 matrix (swaps its rows and columns). Both programs carry the same header comment, "TRANSPOS TRANSPOSES A 3X3 MATRIX" ([Comanche055 `ANGLFIND.agc`, line 291](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L291-L291); [Luminary099 `ATTITUDE_MANEUVER_ROUTINE.agc`, line 675](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc#L675-L675)). Then they part ways. The command module does it in the interpreter's language ([Comanche055 `ANGLFIND.agc`, lines 298-303](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ANGLFIND.agc#L298-L303)):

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

For `TRNSPSPD`, the source does not say which version came first: each spacecraft's family of programs keeps its own from Apollo 8 and 9 on. ([A Computer Inside the Computer](09-computer-inside.md) explains the two languages.)

</details>

## Read them yourself

The twin viewer puts any routine from one program beside its twin in the other. It shows the measurements first, then both listings. Pick a file or a kind of pair, or search for a name.

<iframe src="../viewer/index.html#cm=WCALC&lm=NOGIMLOC" title="Apollo 11 twin viewer: command module and lunar module routines side by side" style="width:100%;height:1100px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the viewer in its own tab](../viewer/index.html). Three pairs to start with:

- [`WCALC` and `NOGIMLOC`](../viewer/index.html#cm=WCALC&lm=NOGIMLOC): the same entry with a vehicle-specific body (group 2 above).
- [`TRNSPSPD`](../viewer/index.html#r=TRNSPSPD): same comment, different handwriting.
- [`R60CSM` and `R60LEM`](../viewer/index.html#cm=R60CSM&lm=R60LEM): a twin with two names.

## The whole programs, drawn

Figure 2 left out the routines only one spacecraft has: 566 of *Columbia*'s 1,533 and 493 of *Eagle*'s 1,460. Figure 4 puts them back, in the middle of the same octagon.

<div class="scroll-x wide">

![Figure 4. The two whole programs on Figure 2's octagon. The eight groups around the outside are the 967 shared routines, in the same places in both drawings. The dots in the middle are the routines only that program has: 566 in Columbia's (Comanche 055) and 493 in Eagle's (Luminary 099). Green lines are the 1,861 links both programs have: 48% of Columbia's 3,869 links and 47% of Eagle's 3,960. Red lines are links only that program has. The positions are for reading only.](img/11-whole-map.svg)

</div>

The middle leans on the shared core. Of the links that touch it, about six in ten run outward, from a routine only that spacecraft has to one that both have (1,110 of 1,799 in *Columbia*'s program, 1,115 of 1,872 in *Eagle*'s).

<details class="method">
<summary>How we checked: would the programs still match without the names?</summary>

Figures 2 and 4 pair routines by name. We also paired them without reading the names, by the shape of each routine and its links alone, using GitGalaxy's structural-fingerprint matcher.

**1. How many routines got a partner?** The matcher pairs 1,164 of the lunar module's 1,460 routines (and, the other way, 1,162 of the command module's 1,533).

**2. When we can check by name, how often is it right?** 86% of the time (694 of 809 pairs).

**3. Where are the doubtful ones?** Among the 470 pairs whose names differ, 382 agree on none of the layers we checked, so many of those are probably wrong.

**4. Do the links really line up?** We drew the command module's whole program, then put each lunar module routine where its partner sits. There the lunar module's links are about a third as long (0.35) as when the same routines are placed at random, and none of 1,000 random placements came close.

**5. Why is this only a cross-check?** Matching by link shape helps produce that short-link result, so it cannot also prove the wiring is shared. The matching links counted by name are the measurement.

</details>

<!-- EDITOR: methods page: the mirror figure (Comanche on Luminary, ../figures/3_comanche_on_luminary_sfs.png, ratio 0.347), the name-matched maps (ratio 0.245 / 0.28), z = 24 to 40, Figures 2b/3b; data link_length_vs_random.json. A stronger null (degree-preserving shuffle, or an unrelated program) is owed before any claim beyond illustration. -->

## How we counted

The rules are below, with how much the answers move when they change. <!-- EDITOR: the old line "checked against hand readings of every file" is gone: those keys (8,860 of 8,861 calls, 5,826 of 5,838 jumps) were graded on the older mirror copy. Methods page, with that caveat, until re-graded on Virtual AGC. -->

<details class="method">
<summary>How we counted: the rules, and how much they move the answers</summary>

**The table of sizes.** The routine and link counts are the scan's; the file and line counts come from a short script of ours.

**Code lines.** A code line is a line of source that is not blank and not only a comment. Each file is paired with one partner file in the other program (renamed and split files are paired by content), the two files' lines are lined up in order, and a line counts as shared if the partner has it too. How much the answer moves with the rule:

| Way of counting | Command module code lines also in the lunar module's program |
| --- | ---: |
| Partner files, lines in order (the headline) | 51.4% (20,452 of 39,787) |
| Same-named files only, lines in order | 45% |
| Any matching line anywhere, order ignored (an upper bound) | about 64% |
| Each file against a deliberately wrong partner (chance) | 1.1-1.5% |

**"Only" in one program.** We mean that the scan counts the name as a routine in one program and not in the other. A label the scan does not count as a routine is left out, so up to 63 of *Columbia*'s 566 and 30 of *Eagle*'s 493 also exist as labels in the other program.

**Links.** The 81% counts only links between the 967 routines both programs have under the same name: 1,861 of 2,297 are in both. A separate recount, written without GitGalaxy, draws routine boundaries two other ways and gets 79-85%; its report and scripts are in [`recount/`](../recount/README.md). <!-- EDITOR: post 11 (Frequent Flyers) links here for this reconciliation. Methods page: the recount's per-side figures (87-93%) are identical / one side, not identical / all, so they are not comparable with 81%. -->

**The parts of the shared core.** A routine's part is the file it sits in, in the command module's program; the list of files in each part, and the counts behind the table and Figure 2, are in [`shared_code/core_parts.json`](../shared_code/core_parts.json), written by `tools/fig_sameness.py`. The same link counted in both programs is one where caller, callee and kind (call or jump) all match.

**Twins.** Of the 967 name pairs, 690 (71%) match on the code or on its shape, layer by layer; 45 share nothing but a name. <!-- EDITOR: full layer table (all / system / mission; calls 95%, data 91%, place 85%; the comment figure counts ties) goes to the methods page; twins/FINDING.md has it. ENEMA (78 lines vs 3) is a routine-boundary effect of the LM's new GOPROG2 label: methods page, not evidence. Cut 12-05 owner notes: 82%/50% system/mission split, comments 90% vs code 76% and the specification reading. -->

</details>

## What a shared base buys

The code cannot say why MIT built the two programs this way. The record says the operating system's routines came first, and the comparison suggests what the arrangement gave the project.

**One thing to learn.** Both spacecraft had the same keyboard, the same display and the same grammar of verbs and nouns, run by a Pinball that is 96.5% the same code. A crewman who knew the computer in one spacecraft did not have to learn a second keyboard or grammar for the other, only its own programs and some different verbs and nouns.

**One thing to troubleshoot.** The Executive is 98% the same in both programs, the interpreter 99.6% and the self-check 99%. A fault understood in one computer's operating system was likely to be understood in the other's. The Executive that ran out of room during *Eagle*'s landing ([Landing on the Moon during a Memory Flush](04-program-alarm.md)) was, almost line for line, the Executive in *Columbia*.

**The differences sit where the spacecraft differ.** About a third of the routines only one craft has are in whole files the other lacks: 21 files in the command module's program and 26 in the lunar module's. The rest sit in files both have. Inside the shared core, the wiring differs most in the guidance platform and in the rendezvous and burns.

**The price is two copies.** The base was copied into each program, not shared from one place, and copies drift. Someone reworded the command module's orbit math between Apollo 9 and Apollo 11, and the lunar module's copy kept the older wording (group 4 above). And a mistake made before the split is carried by both.

<details class="curious">
<summary>For the curious: a mistake both programs carry</summary>

In the command module, the Executive labels its job space ["SEVEN SETS OF ELEVEN REGISTERS EACH."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L163-L163) The lunar module's Executive [says the same](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L162-L162).

The comment is wrong in both programs, and wrong twice in the lunar module's. A set is one job's scratch space, and both programs used 12 registers per set, not eleven: the command module's code says ["12 REGISTERS PER CORE SET."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L322-L322), and the lunar module's [says the same](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323-L323). And the lunar module had eight sets, not seven. Its memory map says ["EIGHT SETS OF 12 REGISTERS EACH"](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L395-L395), where the command module's says ["SEVEN SETS OF 12 REGISTERS EACH."](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L1646-L1646)

The same comment is already in [Retread 44](https://github.com/virtualagc/virtualagc/blob/b2608ca/Retread44/EXECUTIVE.agc#L130), the program where MIT turned from command module to lunar module work, and nobody updated it.

</details>

## Twins with separate roles

![Still 5 of the Apollo 11 mission cartoon, undocking: Eagle and Columbia split up in orbit around the Moon at mission time 100:12:00, Sunday 20 July, 1:44 PM EDT. The command module computer (Comanche 055) runs P20/P22 tracking as Collins flies on alone; the lunar module computer (Luminary 099) wakes up for a P52 alignment and the P40 descent-engine burn (DOI).](img/stills/phase-05.png)

When *Eagle* undocked from *Columbia* in lunar orbit, the two computers parted as twins with separate roles. Each carried its own copy of the shared core: the Executive, the Waitlist, the interpreter, Pinball, the platform routines, the orbit math and the rendezvous. Around it, *Eagle*'s program carried landing and ascent, and *Columbia*'s carried re-entry. Only *Columbia*'s came home.

---

**Next:** [Frequent Flyers](07-frequent-flyers.md)\
By Apollo 9, MIT had written more than three times as much code as either computer could hold, and had replaced most of it.

## Before publishing

- [x] 2027-01-01 second fact-check of the rewritten lines (fact-checker-round2.md): three fold wordings fixed.
- [x] 2027-01-01 seven-reviewer pass (blog/reviews/post10-two-spacecraft-one-program-2027-01-01/), each claim re-checked before applying: "parts carried over whole" cut (1,000 random groupings of the files: 24% show as big a gap; replaced by same-file 91%, 1,021 of 1,119, against cross-file 71%, 840 of 1,178); common-ancestor and "grew apart" story corrected (P32-P33 crossed from the lunar module; share flat Apollo 9-13); "whole files" is a third (197 of 566, 180 of 493); rescue source is rule 15-5 (guidance), not 16-7 (main engine); doors, STCALL mechanism and counts, 85%, 0-24%, 87-91%, 382, "wrong twice" fixed.
- [ ] Undocking still: no source found yet for *Columbia* running "P20/P22 tracking" at undocking (tools/mission_gif.py).

- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the body's repeat of the STCALL scan quirk and of the separate recount (both in folds); folded the prior-work survey, both call-graph figures with their text, the renamed-files paragraph (now under group 1), the Colossus 249 and Comanche 045 STCALL history, the TRNSPSPD which-came-first note, two of the three mission-code examples and the table's counting note.
- [x] 2026-12-05 owner review notes: folds thinned to one line each (LOCSKIRT rate menus to one worked pair; doors listing cut to three doors; counting-rules fold: 82/50 split, comment-vs-code and link breakdown cut).
- [x] 2026-12-05 text-dump pass: opening split into comment / two errors / Sundance-and-ancestor paragraphs with links on the quoted words; detail (per-file shares, mission-code shares, MIT's full list and Retread, LOCSKIRT internals, helper entry names, STCALL counts, renamed-file list) moved into step-style folds; wiring fold rebuilt as five questions.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opening now says what the hardware had (12 words per set in both; the command module's seven sets from Comanche055 ERASABLE_ASSIGNMENTS line 1646, the lunar module's eight), bare link labels replaced by program and line; Figure 1 text no longer claims an operating-system-then-missions order (the 100% block includes P21, P38-P39, P76); the 81% gets a plain "no baseline yet" sentence (none on the methods page); "The wiring, drawn" statistics moved into a For-the-curious fold; ending no longer echoes the opening (ends on Columbia's copy coming home); undocking still moved to the closing section; footer now hooks 12's middle (143,000 words) instead of its last line; four murky sentences rewritten (LOCSKIRT, renamed files, renamed routines, "under every rule"), "turn out to" cut, "traces the family tree" fixed; rejected: none. Figure 2 link counts (3,826 / 3,926) disagree with the table: the table's 3,869 / 3,960 is right (live/sym-vagc/sym_files.txt, BEFORE_AFTER.md); the figure is the figures fixer's.
- [x] 2026-12-05 three-track pass: opening ends on the shared-ancestor sentence (the "This post follows…" line cut; the undocking moved to the close); closing now ends on the undocking scene and the uncorrected comment, not on a restatement of half and 81% (both stay in the body); teaser to Frequent Flyers now CALCTFF's 16 trips, so it no longer previews that post's opening.
- [x] 2026-12-05 series frame applied: question subtitle; opening on the shared Executive comment (re-checked against b2608ca; Sundance306ish `EXECUTIVE.agc` line 140); undocking still; Aldrin moved to the Pinball paragraph, no clock; wiring and "How we counted" moved late; ending answers, then the Next footer.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post10-two-spacecraft-one-program-2026-12-04.md): 4 corrections; one dangling modifier, "kind" made "group" to match the four groups, "nineteen" as a numeral.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post10-two-spacecraft-one-program-2026-12-04.md): long sentences split (links count, recount, gimbal, coordinate entries, renamed files), pronouns fixed, 96.5% moved up, pseudo-cleft and double "not" removed.

- [ ] Cold-reader test (owner decision 9): can someone who has not read the other posts follow "How alike? Two numbers, two questions"?
- [x] AGC-Bench: cut 2027-01-01 (owner), no trace of it found online.
- [ ] Check *Digital Apollo* (Mindell) and *Sunburst and Luminary* (Eyles) before any claim about how MIT kept the two programs in step. No source found yet describes how a shared-code change was carried from one program to the other.
- [x] The label-by-label link count (87-93% identical) now cites the independent recount in `recount/` (report, scripts, `analyse.out`), owner decision 2026-12-03.
- [ ] Re-grade the hand readings (the 39 blind answer keys) against the Virtual AGC scans, or say on the methods page that they were graded on the older copy.
- [x] Viewer deep links now go by routine name (`#r=NAME`, `#cm=CM&lm=LM`), so they survive a rebuild of `viewer/data.json`; old `#p<n>` links still work.
- [ ] Methods page: the full twin-layer table, the renamed-files table, Figures 2b/3b (matched by name), the link-length table, the corrections (PINBALL 15 files, FALTON 14/10, R60CALL 46 lines).
- [x] Figure 1 (per-file chart) redrawn from `figures/4_file_overlap_chart.json` with `tools/fig4_png.py` (48 files).
- [x] Review pass 2026-12-03 (`reviews/post10-two-spacecraft-one-program-2026-12-03.md`) applied, each error checked against b2608ca: CM reaches the shared transform through `*SMNB*`/`*NBSM*`/`TRG*NBSM` (not idle); STCALL is a CM-line change between Colossus 249 and Comanche 045 (not two teams); "ELEVEN" stale in both programs (COREINC 12; LM 8 sets; same comment in Sundance); recount compared on the same measure (79-85%, analyse.out), "original assembler" dropped; hand-readings claim removed; shown maps' ratio 0.35, 382 of 470 different-name pairs flagged; restart routine and Pinball main file named; AGS-aware "guidance computers"; counting table with the controls; lineage paragraph; formula headings and recaps removed.
- [ ] Owner call kept: the title "Two Spacecraft, One Program" (HN says it overclaims; the subtitle now says "about half their code").
- [x] Baseline for the 81%: identical-link share between two releases of the same line (e.g. Luminary 069 vs 099).
- [x] Numbers moved to the Virtual AGC re-run (outlines/post10-virtual-agc-before-after.md, outlines/numbers-rerun-2026-12-03.md).
- [x] 2026-12-05 technical folds: all listings re-copied verbatim with tabs expanded (columns now line up); LOCSKIRT fold adds both rate tables with the 22.5 deg/s scale worked (2/22.5, 10/22.5) and ANGLTIME (100 x 2^-19); SMNB doors fold shows the six entry points funneling into AX*SR*T and what each door does. Methodology folds relabelled "How we counted"/"How we checked".

## Sources

- How we measured: [methods for this post](methods/10-two-spacecraft-one-program.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Apollo 11 flight programs Comanche 055 (command module) and Luminary 099 (lunar module), Virtual AGC transcription: [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca; [Luminary page](https://www.ibiblio.org/apollo/Luminary.html) (Retread note).
- J. A. Hand, ed., *MIT's Role in Project Apollo*, Final Report R-700, Vol. I, MIT Charles Stark Draper Laboratory, October 1971, §10.1, p. 148: [PDF](https://web.mit.edu/digitalapollo/Documents/Chapter5/mitroleapollovi.pdf).
- Apollo Lunar Surface Journal, Apollo 11 post-landing (Collins on relay, the P22 update): <https://apollojournals.org/alsj/a11/a11.postland.html>.
- NASA Manned Spacecraft Center, *Flight Mission Rules, Apollo 11 (AS-506/107/LM-5)*, April 16, 1969 edition, rule 15-5, p. 15-2: [PDF](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/A11MissionRules.pdf).
- Apollo Flight Journal, Apollo 11 day 5 (the "CSM rescue PAD", read up at 100:49:29): <https://apollojournals.org/afj/ap11fj/17day5-undock-doi.html>.
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972: [DSpace](https://dspace.mit.edu/handle/1721.1/14107).
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Our studies in this repo: `shared_code/` (code lines), `twins/` (twin layers), `file_pairs.json` (renamed files), `link_length_vs_random.json` and `figures/` (call-graph pictures), `viewer/` (twin viewer).
