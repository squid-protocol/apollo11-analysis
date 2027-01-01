---
title: "Math in Slices"
subtitle: "How Apollo 11's computer shared one slow processor, did orbit math between landing chores, and what alarms 1201 and 1202 really meant"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 03). Planning copy, kept in the repo.
Companion piece: 04-program-alarm.md (the exact Apollo 11 landing sequence).
Interactive: ../emulator/index.html. Rebuild: see blog/README.md.
Conventions: every AGC quote is copied exactly from the Virtual AGC transcription (typos kept, marked [sic]);
anything not from the code says where it came from; "EDITOR" notes are for us and come out before publishing.
-->

> **Superseded draft, kept as source material.** This is not part of the published series; its material now lives in post 5 ([How Apollo 11's Computer Budgeted Its Time](../16-math-against-the-clock.md)). The series and its reading order: [README.md](../README.md).

> **Draft.** Prose is first-pass. Facts marked with a code link were checked against the 1969 source. Model numbers come from the emulator on this site. Items under "Before publishing" are still open.

## The short version

The Apollo 11 lunar module had one processor, slower than a modern pocket calculator <!-- UNVERIFIED (fact-check 2026-12-03): no source given; cut, as the outline suggests, or source it. -->, and many jobs that all wanted it at once: steering, navigation, displays, radar reads, and long orbit calculations. It managed by taking turns by rank. Urgent jobs went first; long math ran in the gaps, sliced into pieces that could stop and resume. Every job needed a slot to wait in. When the slots ran out, the computer raised alarm 1202 (no job slot) or 1201 (no scratch pad), dropped everything, and restarted the important work from its last checkpoint, in a fraction of a second.

This page lets you watch that happen.

## At a glance

| | | Source |
|---|---|---|
| Job slots ("core sets") in the lunar module | **8** | [ERASABLE_ASSIGNMENTS.agc:386](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395) |
| Job slots in the command module | **7** | [Comanche055 EXECUTIVE.agc:168](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXECUTIVE.agc#L161-L168) |
| Scratch pads for vector math ("VAC areas") | **5** | [EXECUTIVE.agc:132-152](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L132-L152) |
| Alarm 1201 | no VAC area free | [EXECUTIVE.agc:151-152](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L132-L152) |
| Alarm 1202 | no core set free | [EXECUTIVE.agc:212-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L206-L213) |
| Navigation heartbeat | every **2 s** | [SERVICER.agc:82-83](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L78-L83) |
| Kepler orbit solve, cost | .061 s setup, **.083 s per pass**, at most 20 passes | [CONIC_SUBROUTINES.agc:95-96](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L95-L96) |
| Lambert targeting, cost | **.205 s per pass** | [CONIC_SUBROUTINES.agc:193](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L193) |
| Restart checkpoints (`TC`/`TCF PHASCHNG` calls) | 120 in Luminary099, 110 in Comanche055 | simple count, comments excluded |

**Factoids**

- The Executive's own comment is out of date: "SEVEN SETS OF ELEVEN REGISTERS EACH" ([EXECUTIVE.agc:162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L160-L169)). The lunar module actually had eight core sets of twelve registers (`COREINC DEC 12 # 12 REGISTERS PER CORE SET.`, [EXECUTIVE.agc:323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L323)). The command module's Executive has the same comment; it did have seven sets, but of twelve registers too. The comment is already in Sundance, the Apollo 9 lunar module program, so it came down to both programs from their common past.
- The orbit job's priority comes with a comment that ranks it against other math, not against other jobs: `CAF PRIO7 # LESS THAN LAMBERT` ([R30.agc:275](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/R30.agc#L273-L283)).
- The interpreter, the AGC's built-in language for vector math, checks for a more important job before **every** instruction: `CCS NEWJOB # SEE IF A JOB OF HIGHER PRIORITY IS` / `PRESENT, AND IF SO, CHANGE JOBS.` ([INTERPRETER.agc:92-93](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTERPRETER.agc#L85-L97)). That is what made long math sliceable.
- The command module's code warns that two jobs must not run Kepler's routine at once: "KEPLER MUST NOT BE CALLED DIRECTLY SINCE AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE THE INTERRUPTED JOB. THEREFORE THE USER MUST CALL CSMCONIC OR LEMCONIC WHICH GUARANTEES NO INTERRUPTS AND WHICH..." ([Comanche055 CONIC_SUBROUTINES.agc:136-137](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/CONIC_SUBROUTINES.agc#L136-L137)). Slicing was allowed; sharing was not.
- A display the crew asks to watch refreshes every second at priority 30 (`CHRPRIO OCT 30000 # EXEC PRIORITY OF CHARIN`, [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428)). Navigation runs at 20. So looking at a number on the display outranked flying the spacecraft. That matters in the [landing story](../04-program-alarm.md).

## Try it

<iframe src="../../emulator/index.html" title="AGC scheduler emulator" style="width:100%;height:1400px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the emulator full screen](../../emulator/index.html). It has a two-minute guided tour. Hover over anything for a plain explanation; click it to see the 1969 code.

Things to try:

1. **Coasting.** No navigation job. The orbit calculation has the computer nearly to itself and finishes each solve almost in one piece.
2. **Powered descent.** Navigation takes half the machine every two seconds. The same orbit solve now comes in pieces with gaps between them.
3. **Overload.** Navigation needs 1,900 ms of every 2,000, three displays are up, and hardware steals a quarter of the cycles. Watch navigation copies pile into the slots until alarm 1201.
4. **Switch to 7 core sets** (the command module) under overload.
5. **Try a poor first guess** for Kepler and count the extra passes.
6. **Press Apollo 11 drain, then switch the scheduler design** between As flown, Boxcar and Variable SERVICER (section 7).

## 1. One processor, many jobs

<!-- EDITOR: open with a concrete moment, e.g. the DSKY's COMP ACTY light flickering during descent. -->

Every job in the AGC had a priority number. The Executive, the scheduler at the heart of the software, always ran the highest-priority job that was ready. A new job took over only if it ranked **strictly higher**, and only at a moment when the running job checked in ([EXECUTIVE.agc:197-200](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L194-L204)).

The alternative, common in real-time systems then and now, is a time-sliced design: each task gets a fixed turn in a fixed cycle. Don Eyles, who wrote much of the landing software, calls it a "boxcar" structure. Its weakness is that when the work no longer fits the cycle, the cycle breaks. The AGC's priority design bends instead. The low-priority work falls behind, and everything above it keeps running. Which design to use was a real choice, with a real cost each way; [section 7](#priority-or-timing) comes back to it.

Navigation and guidance (SERVICER) was the biggest job in the landing, so it ranked low, at 20, and got whatever time was left. Short jobs ranked above it: a gyro correction at 21, displays and keystrokes at 30, radar reads at 32.

## 2. A clock that never waits

Some work could not wait for its turn in the queue. Waitlist tasks were tiny timed routines fired by a hardware clock. They jumped ahead of every job, did a few instructions' worth of work, and got out of the way. The most important was READACCS: every two seconds it read the accelerometers and asked the Executive to start a fresh copy of SERVICER ([SERVICER.agc:82-109](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L86-L109)).

READACCS ran on time whether or not the last SERVICER had finished. That is the seed of every alarm in this story.

## 3. Two kinds of room

A job waiting for the processor still needs somewhere to keep its place: its program address, its priority and a few working registers. In the AGC that place was a **core set**. The lunar module had eight. A job that did vector math in the interpreter also needed a **VAC area**, a 43-word scratch pad plus one word marking it in use. There were five, 220 words in all ([ERASABLE_ASSIGNMENTS.agc:444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)).

- No VAC area free when an interpreter job asks for one: **alarm 1201**.
- No core set free when any job asks for one: **alarm 1202**.

Both mean the same thing in plain words: more work was waiting than the computer had room to hold.

## 4. Long math in slices

Orbit math was the long work. Predicting where a spacecraft will be after a given time means solving Kepler's equation, which has no direct formula: the computer guesses, checks and refines. The code gives its own cost: .061 seconds to set up and .083 seconds per pass, with a limit of 20 passes. A worst-case solve would take nearly two seconds of computing, the length of a whole navigation beat.

Because the interpreter checked for more important work before every instruction, the solve did not have to fit anywhere. It could run in whatever gaps the higher-priority jobs left, then pick up exactly where it stopped. The emulator runs a real version of that solve: the universal-variable Kepler equation with the code's bracketed search, in 28-bit fixed-point arithmetic.

**Data from the emulator** (120 simulated seconds per preset; Luminary's 8 core sets; the orbit job repeats every second as R30's display does):

| Preset | Idle | Orbit solves finished | Computing per solve | Clock time per solve | Pieces per solve | Alarms |
|---|---|---|---|---|---|---|
| Coasting | 70.5% | 93 | 0.28 s | 0.30 s | 7 | none |
| Powered descent | 28% | 61 | 0.28 s | 1.0 s | 6 | none |
| Overload | 0% | 0 (9 thrown away by restarts) | n/a | n/a | n/a | first after 7.7 s; 9 restarts |

The same 0.28 seconds of math stretches to a full second of clock time during powered descent. Under overload it never finishes: each restart throws the half-done solve away.

<!-- EDITOR: honest caveat to keep in the published version: the real descent (Eyles's Table 1) shows no orbit job running during the landing. The emulator pairs the descent beat with R30's orbit job to show slicing; the landing piece uses the real job list. -->

> **What the emulator changes from the flight.** During the actual Apollo 11 descent, no orbit job was running: the job list Don Eyles gives for the landing has none. The emulator pairs the descent's navigation beat with the orbit display job (R30) the crew used at other times, to show how long math gets sliced. The [landing replay](../04-program-alarm.md) uses the real descent job list.

## 5. How the alarms happen

Raise navigation's work past what fits in two seconds, and the next READACCS starts a new SERVICER before the old one has finished. The old copy still holds its core set and VAC area. Both copies have the same priority, so neither can push the other aside, and the Executive runs whichever sits in the lowest-numbered slot ([EJSCAN, EXECUTIVE.agc:393-403](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L393-L403)). Unfinished copies pile up, one more every two seconds, until a request finds no room ([BAILOUT1, ALARM_AND_ABORT.agc:194](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L194-L201)).

In the emulator's overload preset, the first alarm comes 7.7 seconds in, and then one about every 13 seconds after that.

## 6. The restart: losing work on purpose

An alarm here is not a crash. The alarm routine hands off to a software restart, which marks every core set free ([FRESH_START_AND_RESTART.agc:516-524](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L516-L524)), adds one to a restart counter, REDOCTR ([line 215](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L212-L215)), and then restarts only the jobs that registered a checkpoint. SERVICER's first instruction is such a checkpoint: `TC PHASCHNG # RESTART REREADAC + SERVICER` ([SERVICER.agc:184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L182-L187)).

So a restart keeps the newest navigation pass and throws away the unfinished copies, along with any job that never registered a checkpoint, such as the orbit solve or a display the crew had keyed in. The load falls, and flying continues. The restart scheme was designed to protect against hardware glitches. On Apollo 11 it also shed an overload no one had planned for.

## 7. Priority or timing: what a different design would have done {#priority-or-timing}

Hal Laning designed the AGC's Executive in the mid-1960s, and he chose priority over a timetable on purpose. Eyles describes what he avoided: in a "boxcar" executive, "the computations must be divided up explicitly between time slices", every change to any function can force the whole timetable to be redone, and "[w]orst of all, a boxcar executive is a brittle system during operation. It breaks down completely as soon as any function takes longer than the time it is allocated."

The priority design had its own price, and Eyles names it: it "was not deterministic in the sense that what executed when could be determined a priori". You could not write down in advance which instruction would run at which millisecond. You had to understand and test the system's behavior as a whole.

**The AGC was actually a mix of the two.** Jobs ran by priority, but navigation was tied to a fixed timetable: READACCS fired every two seconds, on time, and started a new SERVICER whether or not the last one was done. The alarms come from exactly that join. The timed part kept asking for work, and the priority part had no room left to queue it.

### Running all three

The emulator's **Scheduler design** switch runs the same load under each design. Boxcar and variable SERVICER never flew, so they are sketches built from Eyles's descriptions (details in section 8). Each run is 120 simulated seconds, or 60 navigation beats:

Variable SERVICER was real enough to be built and tested. Eyles described it in [Luminary Memo 139](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf) (3 March 1970): "The READACCS task has disappeared ... The Servicer job is no longer set up at fixed intervals by READACCS; it is continuously running. When it finishes ... it simply starts over. Because Servicer is only one long job, not a series of jobs, it can never overlap itself." A minimum-period rule (`PGMIN`, two seconds) made it wait if a pass ended early. So its guidance period is two seconds or the length of a pass, whichever is longer; the emulator gets the same timing by rescheduling the accelerometer read when a pass ends. It ran in the test program ZERLINA but never flew: every flown lunar module program we have, from Luminary 099 to Luminary 210 (Apollo 15-17), still starts SERVICER from the fixed two-second `READACCS` task, and none contains `PGMIN`.

| Load | As flown (priority + fixed 2 s beat + restarts) | Boxcar (fixed slices; late work cut off) | Variable SERVICER (beat stretches) |
|---|---|---|---|
| Powered descent (no drain) | 60 of 60 guidance passes; 60 orbit solves | 60 of 60; only **30** orbit solves, because unused slice time sits idle | 60 of 60; 60 orbit solves |
| **Apollo 11 drain** (13% stolen, 10% spare before the drain) | **51** passes; 2 alarms (1201) and restarts | **0** passes: every frame overruns | **57** passes; no alarms; the period stretches to 2.13 s |
| Overload (25% stolen, 3 displays) | 26 passes; 9 alarms and restarts | 0 passes | 36 passes; no alarms; the period stretches to 3.41 s |

What the runs show:

- **The boxcar falls off a cliff.** With no cycles stolen it completes every pass. With 5% stolen it completes none, because navigation's slice is now too short every single frame. The 5% threshold is ours: we sized the slice with almost no slack, and a real design would leave more. But the cliff does not depend on the slack. Once the drain is bigger than the slack, every frame fails, not just some. That is Eyles's "breaks down completely".
- **As flown, the computer bends.** Navigation loses a few passes to restarts, raises the alarms the crew saw, and keeps steering. Low-priority work (the orbit math) starves first.
- **Variable SERVICER rides it out.** It never alarms. Guidance just runs a little slower, about every 2.1 seconds under the Apollo 11 drain. It also completes more guidance passes than the flown design, because it doesn't throw away half-finished copies.
- **One thing the boxcar does better:** it protects the orbit math's slice, so the long calculation still finishes under the drain (30 solves), while both priority designs starve it to zero.

**How far to trust these runs:**

- The boxcar is our sketch, not a design anyone proposed for this computer. Its result depends on our rule that late work is cut off; a timetable that let a late frame run on would fail more gently.
- Variable SERVICER looks free here, and it would not have been. The model counts finished passes, not how well the lander was steered, and a guidance period of 2.1 to 3.4 seconds means slower steering updates.
- Each cell is one run of a deterministic model with estimated job costs, and small changes move the counts. Read the ranking, not the exact numbers.

So the debate has an Apollo 11 answer, at least in this model. A strict timetable would have stopped producing guidance outright. A stretchable beat would have landed without alarms. The design that flew sat in between: it alarmed, then recovered.

<!-- EDITOR: a short modern paragraph could go here (how today's flight software splits time: fixed partitions vs rate-monotonic priorities). Cite a real source before adding it; nothing in this draft supports it yet. -->

## 8. What the emulator assumes

The code gives the Kepler and Lambert timings, priorities, slot counts and the restart path. It does not give the cost of every other job, so those are round numbers:

| Item | Value | From |
|---|---|---|
| Autopilot interrupt | 2 ms every 100 ms | assumed |
| T4RUPT (display and hardware checks) | 1 ms every 120 ms | assumed |
| READACCS | 3 ms every 2 s | period from code, cost assumed |
| Display refresh (MONDO) | 50 ms every 1 s | period from code, cost assumed |
| Restart | 8 ms | assumed |
| Kepler | .061 s setup, .083 s per pass, .065 s finish | code |
| Priority checks | once per simulated millisecond, not per instruction | simplification |

## Before publishing

- [ ] The Comanche comment continues on line 138; decide whether to quote the rest.
- [ ] Decide whether the emulator embed is an iframe or a link on gitgalaxy.io; both pages are self-contained HTML.
- [ ] Machine specs, if added (word size, memory, cycle time), need a citation; none are in this draft.
- [ ] Check the "slower than a pocket calculator" line or cut it.
- [ ] Section 7: the boxcar and variable-SERVICER runs are our sketches of designs that never flew. Have someone who knows real cyclic executives check the boxcar's cut-off rule (a frame that slips instead of cutting off would behave differently).
- [x] Section 7: Luminary Memo 139 found and cited (Virtual AGC, 3 March 1970). Its timing matches the emulator's sketch; the mechanism (one looping job, `PGMIN` = 2 s) is now described. "Never flew" checked in the code: no `PGMIN` in Luminary 099, 116, 131, 178 or 210.
- [ ] Re-run the data table if the emulator changes (tools: headless probe; see blog/README.md).

## Sources

- Luminary099 and Comanche055 source, Virtual AGC transcription, [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (public domain). File names and line links above are that commit's.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html) (2004): Laning's Executive and the boxcar comparison, variable SERVICER, the descent job list.
- Don Eyles, [LUMINARY Memo #139, "Description of Variable Servicer"](https://www.ibiblio.org/apollo/Documents/LUM139_text.pdf), MIT Draper Laboratory, 3 March 1970 (Virtual AGC document library).
- This site's companion pieces: [Mathematics Against the Clock](../../math-against-the-clock.md) and [Program Alarm](../04-program-alarm.md).
