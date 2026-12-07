---
title: "Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?"
subtitle: "Which of their methods are still ours, and which are gone?"
---

<!--
DRAFT for gitgalaxy.io: series post 15 (placement is the owner's call). Owner's brief, 2026-12-04: look at the
architecture through a modern lens; which practices are stale; does the design hold up, or would we redo it in a
drastically different style? Owner's expected answer: mostly the same; we solve the same bottlenecks similarly; the
1960s limits were solved by hardware, which moved the bottlenecks; no compact new language or algorithm solves them.
Rewritten 2026-12-04 after an eight-reviewer pass (blog/reviews/post15-would-we-build-it-differently-2026-12-04/,
sentences/ and proofread/): the prior is stated in the body and tested against four questions; the concessions
(timetables returning, redundancy, safe mode, partitioning, verification tools) have their own section; the
language claim is limited to what post 14 measured; Kepler's lock, the AGC's hardware watchdog and the P64 restart
limit are corrected. Modern-practice claims still need the fact-check's source list applied (see Before publishing).
Frame 2026-12-05 (blog/outlines/series-frame-2026-12-05.md): last post of the series; it answers the series question
from 00. Owner's theme is the spine: hardware was the limiter, the same bottlenecks today get the same methods, some
methods are a lost art, they had no libraries, and no new language makes the hard parts disappear.
-->

<p class="track">Judged today · 2 of 2</p>

> **Draft.** The 1969 facts come from earlier posts in this series and from the flown code, quoted with line numbers. The comparisons with today's practice rest on published sources listed at the end.

## A reset on Mars

In July 1997, soon after it landed, NASA's Mars Pathfinder lander began resetting its computer, losing data each time. Every part of what went wrong has a counterpart in Apollo 11's lunar module computer of 1969.

Engineers at JPL reproduced the problem on a copy of the hardware on Earth. A low-priority task held a shared resource that a high-priority task needed, and medium-priority tasks kept the low-priority one from finishing and letting go. A check that the high-priority work finished on time caught the stall and reset the machine. The fix went up from Earth as a small software patch that changed one setting in the operating system and switched on *priority inheritance*. With it, a task holding a resource borrows the priority of the most urgent task waiting for it.

Apollo's computer too ran work by priority, guarded shared data with a lock, had a hardware watchdog, and recovered by restarting. Much of its architecture is recognizable and still in use today. The parts that are unique, or harder to recognize, are where its engineers were working around the limits of their hardware, limits that modern technology has since removed.

## Four parts of the design

We look at four parts of the design and ask whether modern practice would replace any of them:

1. **Scheduling:** how the computer decides what runs next.
2. **Memory:** who owns each piece of memory, and when that is decided.
3. **Recovery:** what happens when something goes wrong.
4. **Language and checking:** what the program is written in, and how it is checked.

Spoiler: they walked the unpaved paths we now run on.

## Scheduling: priority, with the timetable coming back

The lunar module's computer ran two kinds of work ([Math Against the Clock](16-math-against-the-clock.md) has the details). Short *tasks* started on a hardware timer. Longer *jobs* ran by priority under a part of the program called the Executive, and gave way only at points where their code checked for a waiting switch. Where two jobs could not safely share working memory, the program made the second one wait.

<details class="curious">
<summary>For the curious: one lock in the flown program, and how it could stall</summary>

**1. Where is it?** The orbit routine's entrances use a lock called `INTSTALL`. [Math Against the Clock](16-math-against-the-clock.md) shows its code: a test of two bits in a flag word, then a claim that sets them.

**2. What does it do to a second caller?** It puts the second caller to sleep. When the first is done, INTWAKE wakes every job waiting on the lock and releases it ([INTEGRATION_INITIALIZATION.agc, lines 792-799 and 824-834](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L792-L834)).

**3. How could that stall, the way Pathfinder's did?** Say a low-ranked job holds the lock and a high-ranked job asks for it and goes to sleep. Every job ranked between the two now outranks the holder, so the holder runs only in the time they leave, and the high-ranked job waits on all of them. This is *priority inversion*. The usual fix, and the one Pathfinder's team switched on with its patch, is *priority inheritance*: while a job holds a lock that a higher-ranked job wants, it borrows the higher rank. INTSTALL has no such step. It puts the caller to sleep and does nothing to the holder's rank.

**4. Why did it not bite?** The flown program used the lock in few places, only around the orbit routines, so the window for a stall was small. That is our reading; we know of no flight where it happened.

</details>

A modern flight computer runs a real-time operating system that does the same jobs with stronger tools. The operating system forces a switch at any instruction, instead of waiting for the running code to check. Shared data sits behind locks, and the locks bring Pathfinder's failure with them. Apollo's lock could in principle have produced the same kind of stall, though the flown program kept its use narrow.

The bigger change runs the other way. Modern flight software leans further toward a fixed timetable, in which every piece of work gets a fixed slot in a fixed cycle.

MIT's Hal Laning, who designed the Executive, avoided a fixed timetable. Even so, the flown program mixed the two, with navigation tied to a two-second beat and everything else by rank ([Math Against the Clock](16-math-against-the-clock.md), "Timetable or priority").

<details class="curious">
<summary>For the curious: timetables today, and the theory that came later</summary>

**1. What did Apollo's programmers call a timetable?** A "boxcar" executive, in Don Eyles's word. That is the kind Laning avoided.

**2. Which modern systems use one?** JPL's F Prime and NASA's core Flight System can run their regular work in fixed-rate groups driven by a clock. Avionics built to the ARINC 653 standard goes further and gives each application a fixed slice of every cycle.

**3. When could anyone prove a priority schedule meets its deadlines?** Only from 1973, four years after the landing, when Liu and Layland published the theory behind it, rate-monotonic scheduling: give the work that repeats most often the highest rank.

**4. What does the theory promise?** For *n* repeating pieces of work, each due before it next repeats, rate-monotonic ranks meet every deadline if the processor is busy no more than

*n* × (2^(1/*n*) − 1) of the time.

That is 100% for one piece of work, 2 × (√2 − 1) = 82.8% for two, 78.0% for three, and it falls toward ln 2 = 69.3% as *n* grows. Past that bound the schedule may still work, but it has to be checked case by case. Apollo's ranks were set by importance, not by how often work repeated (navigation every two seconds sat below the crew's keystrokes), so the bound does not apply to it directly.

**5. How do teams check a schedule in practice?** They still measure how long each piece of work takes and keep a margin, much as MIT estimated what each long calculation cost and fitted the work into the two-second beat.

</details>

## Memory: owned before flight

Every one of the 2,048 words of writable memory had owners decided before flight. Programs that never ran together took turns in the same words, an arrangement called an *overlay* ([Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md)). Even the working space the Executive lent to jobs as they ran came from a pool whose size was fixed before flight.

<details class="curious">
<summary>For the curious: the Executive's pool</summary>

**1. Where did the Executive keep a job?** Each active job sat in a *core set*, and the lunar module had eight, "EIGHT SETS OF 12 REGISTERS EACH" ([ERASABLE_ASSIGNMENTS.agc, lines 386-395](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395)). The twelve are MPAC, a seven-word working accumulator, then MODE, LOC (where the job is in its program), BANKSET, PUSHLOC and PRIORITY.

**2. What else did some jobs need?** Jobs that used the vector interpreter also needed one of five scratch areas, called *VAC areas*, each 43 words with a use register in front of it ([lines 444-455](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L444-L455)).

**3. How big was the pool?** All of it was fixed before flight:

8 core sets × 12 words = 96 words  
5 VAC areas × (43 + 1) words = 220 words

That is 316 of the 2,048 words of writable memory, about 15%, set aside so that up to eight jobs could exist at once, running, waiting or asleep. A ninth job was alarm 1202; a sixth VAC area, alarm 1201. [Math Against the Clock](16-math-against-the-clock.md) shows the two searches that hand them out.

</details>

Safety-critical code today makes the same choice by rule. Gerard Holzmann's "Power of 10" rules, written at NASA's Jet Propulsion Laboratory, forbid handing out memory after start-up, because memory fixed at build time can be checked and memory handed out in flight cannot. Perseverance's flight computer, a RAD750, has about 65,000 times the lunar module's writable memory, so overlays are gone.[^ratio] Two of the flown faults in our [tooling study](18-would-modern-tooling-have-helped.md) were overlay clashes, a kind of fault that flat memory removes.

[^ratio]: It also has about 29,000 times the lunar module's program memory.

## Recovery: restarts, spares and safe mode

The lunar module could restart itself two ways. Its hardware could force a restart, for instance when a program stopped checking in with a watchdog. Its software could also restart on purpose, keeping every stored number and starting the protected work again from its last checkpoint. During the landing it did so five times, once for each 1201 and 1202 alarm ([Program Alarm](04-program-alarm.md)).

<details class="curious">
<summary>For the curious: the two kinds of restart</summary>

**1. What made the hardware restart?** A 1971 MIT memo lists eight conditions, among them a parity failure in memory, "TC TRAP" (a program caught jumping to itself) and the "Night Watchman" ("NEWJOB register not tested within a specified interval") ([LUMINARY Memo #225](https://www.ibiblio.org/apollo/Documents/LUM225-PV_text.pdf), 8 July 1971). The Night Watchman is a watchdog, and the test it watches for is the same `CCS NEWJOB` that lets jobs take turns ([Math Against the Clock](16-math-against-the-clock.md)).

**2. Where does a hardware restart land?** At a fixed address, headed "COMES HERE FROM LOCATION 4000, GOJAM." Its first instruction counts the restart: `GOPROG INCR REDOCTR # ADVANCE RESTART COUNTER.` ([FRESH_START_AND_RESTART.agc, lines 212-215](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L212-L215)).

**3. How does the software restart itself on purpose?** Through WHIMPER:

```
WHIMPER         CA      TWO
                AD      Z
                TS      BRUPT
                RESUME
                TC      POSTJUMP        # RESUME SENDS CONTROL HERE
                CADR    ENEMA
```

<small>[ALARM_AND_ABORT.agc, lines 149-154](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L149-L154)</small>

`CA TWO` and `AD Z` (Z is the program counter) give the address of the `TC POSTJUMP` line, and `TS BRUPT` plants it where `RESUME`, the return from an interrupt, looks for its next instruction. `RESUME` runs the planted jump, which leaves for ENEMA, the software restart.

**4. What did a software restart keep?** Every stored number. It emptied the queue of work and started the protected jobs again from their last checkpoints; the flown program makes 131 checkpoint calls.

</details>

Modern flight software recovers the same way, from watchdog timers to software built to come back into a known state.[^crashonly] Apollo's restarts were the gentler kind. They kept memory and lost no navigation.

[^crashonly]: In 2003 Candea and Fox named the idea "crash-only software", programs designed so that crashing and restarting is the normal way to recover.

Two parts of Apollo's recovery did not age well. The tables of where to resume were written by hand, and a mistake in one could hide for months; the throttle bug in [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) was one. A modern team would generate those tables from the code or test every restart point in the build. Furthermore, a restart could only drop work that was marked as droppable. In the last phase of the approach, Eyles writes, the restart "could not shed load", and the alarms stopped only when Armstrong's choices eased the computer's work.

A restart is only as good as the program's record of what it was doing. Beside the restart tables, that record was the number of the running program and about 170 one-bit flags, kept in a block of memory the listing names `STATE` ([ERASABLE_ASSIGNMENTS.agc, line 241](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L241)). Any routine could set or test any flag, and more than 600 lines of the program name one. Which combinations made sense was written nowhere in the code. A modern team would keep the program number and many of the flags. It would also write the legal states and the moves between them in one table, often generate the code from it, and have a checker walk every path.[^statecharts]

[^statecharts]: The usual notation for such tables, the statechart, was published by David Harel in 1987. JPL was generating flight code from statecharts by 2006, and its F Prime framework builds a state machine from a declared table.

<details class="curious">
<summary>For the curious: one flag question that went wrong, and what a state table changes</summary>

**1. What did the flown code ask?** Before stepping the stored position backwards in time, the orbit routine checked whether that was allowed. The check applied only when the program number was zero, which is P00, the idle program:

```
		SLOAD	BHIZ
			MODREG
			+3
		GOTO
			TIMESTEP
```

<small>[INTEGRATION_INITIALIZATION.agc, lines 762-766](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L762-L766)</small>

`MODREG` holds the number of the running program. Any number but zero and `GOTO TIMESTEP` skips the check.

**2. Why was that the wrong question?** The condition that mattered was "the idle integration is running", and on Apollo 11 it was running while the program number read 27, during an uplink ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) tells what it cost). The program number stood in for a state that had no name of its own.

**3. What did Apollo 12's program ask?** It gave the state a name, one more flag:

```
                BOFF            BON                            # NO BACKWARDS INTEGRATION
                                POOHFLAG                       # WHEN IN POO
                                TIMESTEP
                                PRECIFLG
                                TIMESTEP
```

<small>[Luminary 116, INTEGRATION_INITIALIZATION.agc, lines 749-753](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/INTEGRATION_INITIALIZATION.agc#L749-L753)</small>

**4. Would a modern state machine have caught it?** Not by itself. All three readers in the fault sort later in this post put this fault among those that only someone who knew the intended behavior could catch, and a state table does not know the intent either. What the table changes is where the question gets asked. "Idle integration running" would be a named state from the start, and an uplink arriving in that state would be a row that someone had to fill in or leave visibly empty.

</details>

## Where modern teams build differently

Modern practice typically adds four things.

- **Spare computers.** The lunar module carried one main computer and a separate, simpler Abort Guidance System that could abort a landing and fly the ascent if the main one failed. Crewed and critical spacecraft still fly redundant computers.
- **Safe mode.** For most faults, Apollo's programmers chose to keep going ([Carry On](12-carry-on.md)). A robotic spacecraft today usually does the opposite, except during events such as a landing or an orbit insertion. It stops what it is doing, turns to keep its power and its radio link to Earth, and waits for instructions. A crewed vehicle today would be the fairer comparison, and we did not make it.
- **Walls between programs.** Partitioned avionics gives each application its own memory and its own slice of compute time, so one cannot starve or overwrite another.
- **Checking tools.** Model checkers explore every ordering of concurrent events in a model of the design, which is where timing bugs hide, and Holzmann's SPIN is one. Static analyzers and code generated from verified models also catch faults before flight.

<details class="curious">
<summary>For the curious: the Shuttle's five computers, and what walls would not have stopped</summary>

**1. How far did spare computers go?** The Space Shuttle went further than the lunar module, with four computers running the same software and comparing results, plus a fifth running separately written backup software.

**2. Would walls between programs have stopped Apollo 11's alarms?** No. They would not have stopped the rendezvous radar, which stole cycles in the hardware below any software. They do stop the software version of the same problem.

</details>

## What better tools buy

A modern language would make the code easier to read and review, and some faults could not be written in it at all. To count them, three AI readers, working alone, sorted the 25 flown faults from [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) by the cheapest modern technique that would have caught each one before flight, if the team did not already know about the fault. No person repeated the sort to check it. <!-- EDITOR: methods page and research/fault-sort/ record no human check of the sort; owner to confirm this sentence or name the person who checked it. -->

<figure class="scroll-x">
<img src="img/19-fault-sort.svg" width="100%" alt="By the majority of three AI readers, modern tools reach 13 of the 25 faults that flew: 4 by a modern language, 4 by an analyzer or contracts, 5 by model checking. 11 needed someone who knew the intended behavior, and 1 was a design choice. Of the 4 faults the previous post's checks caught, 2 fall to an analyzer, 1 to model checking and 1 needs the intended behavior.">
<figcaption>The 25 flown faults, one square each, coloured by the cheapest technique the majority of three AI readers (two Claude agents, one Gemini agent) named for each. An outline marks the 4 that the three checks in <a href="18-would-modern-tooling-have-helped.md">the previous post</a> caught. Drawn by <code>tools/fault_waffle.py</code> from research/fault-sort/score.json.</figcaption>
</figure>

Modern tools reach about half the faults, 11 to 13 of 25.

What they reach depends on the tool. A modern language or an analyzer catches mostly faults born of 1960s tricks, such as two programs sharing cells to save memory. Model checking catches restart and timing faults, but someone must first write a model of the design. The other 11 needed someone who knew what the program was supposed to do, such as a radar check that raised a false alarm during a routine zeroing.

The count favors the tools. The 25 are only the faults that got past MIT's testing, and the readers knew each one had been found.

<details class="method">
<summary>How we counted: how the sort was run</summary>

**1. Who were the readers?** Three AI models, each working alone: two Claude agents and one Gemini agent.

**2. What was fixed before they started?** The categories and the scoring were written down before any reader started ([methods](methods/13-the-bugs-that-flew.md#the-fault-sort-post-15)).

**3. How often did they agree?** On 22 of the 25 faults. The Gemini reader agreed with each Claude reader at least as often as the two Claude readers agreed with each other.

**4. What else fell into each group?** Among the language and analyzer catches was a jump that lands in the middle of the wrong kind of code. Among the faults that needed the intended behavior were a wrong alarm class and a deadband left over from an earlier phase.

**5. What were the counts?**

| Cheapest technique that catches it | All three agree | Majority of three |
|---|---|---|
| A modern language | 3 | 4 |
| An analyzer or contracts | 3 | 4 |
| Model checking a model of the design | 5 | 5 |
| Only someone who knows the intended behavior | 10 | 11 |
| A design choice, not a defect | 1 | 1 |

</details>

A better language buys fewer bugs of some kinds. It buys no memory and no machine time, and those were Apollo's bottlenecks. The faults that hurt modern missions include the old kinds too. Ariane 5 (1996, an overflow in reused code) and Mars Climate Orbiter (1999, pound-seconds where newton-seconds were expected) were lost to the two kinds of mistake Apollo's programmers fought by hand, in the notes in the margins of their code ([Every Bit Had a Price](15-every-bit-had-a-price.md)).

<details class="curious">
<summary>For the curious: two modern losses to the old kinds of mistake</summary>

**1. What happened to Ariane 5?** It broke up in 1996 when a number too large for its 16-bit slot overflowed in reused code, and both inertial units failed the same way because they ran the same software.

**2. And to Mars Climate Orbiter?** It was lost in 1999 when one team's software produced pound-seconds and another's expected newton-seconds.

**3. Did Apollo reuse code too?** Reuse was Apollo's habit too: most of Apollo 11's code was already in earlier missions' programs ([Frequent Flyers](07-frequent-flyers.md)), and reused code still flies, at the cost Ariane 5 showed.

</details>

## Where the bottleneck went

Here is the scorecard: each part of Apollo 11's design beside how flight software is built today.

| Apollo 11, 1969 | Today | Still used? |
|---|---|---|
| Jobs by priority; timed tasks above them | Priority operating system underneath, fixed timetables on top | Yes |
| All memory owned before flight | No memory handed out in flight | Yes |
| Restart from checkpoints; hardware watchdog | Watchdogs, restart into a known state | Yes |
| Planned list of work to keep when short | Graceful degradation; safe mode | Yes, and expanded |
| Restart tables kept by hand | Generated or tested in the build | No |
| Program state in a program number and one-bit flags | State machines written as tables, often generated and checked | Yes, and expanded |
| One computer, plus a separate backup computer | Redundant, voting, or partitioned computers | Yes, and expanded |
| Interpreter to save memory | Compiled code; interpreters kept for command scripts | Purpose changed |
| Fixed-point numbers, the binary point placed by hand | Floating-point hardware | Retired by hardware, except on small chips |
| Memory banks and overlays | Large flat memory | Retired by hardware |
| Assembly language, read by reviewers | Higher-level languages, analyzers, reviewers | No, flight code is written in other languages now |
| Program woven into rope, fixed at launch | Software that can be patched in flight | Retired by hardware |

It is striking to see the same hurdles calling for the same design practices today as they did nearly sixty years ago. Scheduling and recovery are hard. No new language or algorithm has saved us, or is likely to. Everything else? Hopefully it can be retired by hardware, and maybe by some smart engineers.

---

**Next:** [My Closing Thoughts, in the Margins](20-closing-thoughts.md)\
Hurdle after hurdle, a race car at its red line, and one question about the next sixty years.

## Before publishing

- [x] 2026-12-06 owner ("Let's make those changes", after the closing post's review): the sentence "humanity will always be battling time and the forces of corruption" moved to My Closing Thoughts, in the Margins, so the series does not end twice. Scorecard row corrected to "Planned list of work to keep when short": the restart brings back the groups that left a checkpoint and drops the rest (FRESH_START_AND_RESTART.agc 332-343; Math Against the Clock: "a decision ... about what to keep"); found by the closing post's fact-checker.
- [x] 2026-12-06 owner's proof notes: opening now says much of the architecture is recognizable and still in use (the "team handed MIT's brief" test sentence cut); "Spoiler: they walked the unpaved paths we now run on."; the timetable's reason, the Pathfinder-reboot contrast and the "All four are built around Apollo's design" paragraph cut; heading "Where modern teams build differently"; scorecard verdicts simplified by the owner (Yes / Yes, and expanded / No / Retired by hardware); everything after the scorecard (hardware-retired paragraph and its IEEE 754 footnote, IV&V sentence, the records fold, "The two fixes traveled differently", the part-by-part score) replaced by the owner's closing paragraph (the owner's view; "sixty years" written as "nearly sixty": 1969 to 2026). The fault-sort caption no longer points at the previous post's figure, which the owner cut. Sources for the cut passages are left in the list.
- [x] 2026-12-06 owner asked for the flags-as-state passage ("add it"): one paragraph at the end of Recovery, a fold on LNY-89 as the worked example, one scorecard row. Worded as "program state in a program number and flags", not "the AGC was a state machine" (nobody designed it as one). Counts from `python3 -I tools/flag_census.py VIRTUALAGC_DIR`: Luminary 099 has 14 flag words, 169 named flag slots (209 slot headers found, 40 spare; 14 x 15 = 210), and 619 code lines naming a flag (flag names only, the BIT names used with MASK not counted, so a floor). The fold's verdict is the fault sort's: all three readers put row 20 (LNY-89) in "only someone who knows the intended behavior" (research/fault-sort/reader-A/B/C.json). Modern side: Harel 1987, Benowitz, Clark and Watney 2006, F Prime's state-machine pages (see Sources); checked by web search of titles and abstracts on 2026-12-06, the papers themselves not read in full.
- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the roadmap paragraph, the repeated safe-mode paragraph (its crewed-comparison admission moved onto the Safe mode bullet) and the prose that restated the scorecard's hardware rows; trimmed the tasks-and-jobs recap; folded the fault-sort table into "How we counted", and the Shuttle's computers, the radar caveat, the Ariane 5 and Mars Climate Orbiter details with the reuse callback, and MIT's record-keeping into three new "For the curious" folds.
- [x] Owner 2026-12-04: title "Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?".
- [ ] Owner: placement (drafted as post 15).
- [x] 2026-12-04: fact-check applied (Pathfinder per Jones and Reeves 1997; Power of 10 rules 2-3; Liu and Layland; Candea and Fox; IEEE 754 format; Perseverance RAD750 memory ratios; restart-kept-autopilot claim removed; core sets lent from a fixed pool).
- [x] 2026-12-04: claims added in the rewrite verified (fact-check-2.md); wording narrowed on the Pathfinder patch, safe mode and SPIN; sources added. Was: F Prime and cFS fixed-rate groups, ARINC 653 partitioning, Shuttle four-plus-one computers, the lunar module's Abort Guidance System role, SPIN, Ariane 5 (1996) and Mars Climate Orbiter (1999) causes, robotic safe-mode behavior, interpreters flown for command scripts. Add sources.
- [x] 2026-12-04: the guess replaced by the registered three-reader fault sort (research/fault-sort/RESULTS.md; owner asked for the Gemini reader).
- [x] 2026-12-05: series frame applied (blog/outlines/series-frame-2026-12-05.md): subtitle is the frame question; the opening paragraph poses it; the owner's theme (hardware as the limiter, no libraries, the lost arts) named in the opening and in "Where the bottleneck went"; the last paragraph answers the series question as a callback to 00; footer back to 00.
- [x] 2026-12-05 three-track pass: opening no longer re-asks the dek (Pathfinder scene, then the test stated as a sentence; "This post tests" reworded); closing paragraph that listed the surviving methods cut (it echoed 00 item for item; "Where the bottleneck went" already says what stayed and what went); the trust line now turns before the end (safe mode, in brief, since the body's Safe mode bullet tells it); the last line is Pathfinder's one-setting patch beside PCR 848 in Apollo 12's rope; footer teaser replaced (it described The People in the Code, left from the old order).
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: the four-part test no longer says one change makes a design "drastically different"; it is scored in "Where the bottleneck went" and reported as it comes out (memory and recovery stayed, scheduling and language/checking changed), with one sentence conceding the tests are broad (onboard command scripts, in-flight patching); "still the core of flight software" cut and "None of them replaces the priority scheduler" rescoped (the scheduler now runs beneath timetables); opening's "and of the fix" cut (Apollo could not take the patch); table row added for rope vs in-flight patching; overlay claim corrected (LNY-66 and LNY-74 were overlays, LNY-81 was one name with two writers: research/fault-sort/RESULTS.md, catalogue rows 1, 5, 22); "caught 4" -> the 4 the checks were built around and none of the other 21; fault-sort readers named as AI models in the first sentence and "No person repeated the sort" stated (methods page records none; EDITOR note for the owner); trust paragraph scoped to uncrewed craft, with the crewed comparison named as not made; record track answered (reuse with Frequent Flyers and Ariane 5, faults and signatures with The People in the Code, version control, NASA IV&V now used in the body); last two sentences reversed so the series ends on Apollo 12's rope, PCR 848 kept to one clause + link to Program Alarm; three long sentences split; "instead of assuming it", "The short version is this table.", "and they are real" and "did turn around" cut; "no library of other people's code" no longer repeats 00. Rejected: none.
- [x] 2026-12-05 figure added: img/19-fault-sort.svg (the 25 flown faults in post 14's squares, coloured by the majority fault sort: 4 language, 4 analyzer, 5 model checking, 11 intent, 1 design choice).
- [x] 2026-12-05 text-dump pass: "What better tools buy" split into headline, kinds and caveat with a "how the sort was run" fold; Memory and Recovery lead with the idea, detail in folds; scheduling leads with why timetables returned; the table moved to "Where the bottleneck went" as the scorecard; record-keeping paragraph rebuilt; Candea and Fox, IEEE 754 and the program-memory ratio moved to footnotes.
- [x] 2026-12-05 owner review notes: folds thinned to one line each (restart fold: memo list cut to three examples, memory-test aside cut, WHIMPER explained in two sentences).
- [x] 2026-12-05 technical folds: lock fold adds priority inversion and inheritance (INTSTALL has none); timetable fold adds the Liu-Layland bound n(2^(1/n)-1) (100%, 82.8%, 78.0%, ln 2 = 69.3%) and why it does not apply to Apollo's ranks; pool fold gives the core-set layout and 96 + 220 = 316 of 2,048 words; restart fold lists Memo #225's eight hardware-restart conditions (read from the PDF), the GOJAM landing (FRESH_START_AND_RESTART 212-215) and WHIMPER's BRUPT/RESUME trick (ALARM_AND_ABORT 149-154); sort fold relabelled 'How we counted'; the Pathfinder source's to-do note removed; fault-sort caption says 'an outline' (light on the dark site).
- [x] 2026-12-04: eight-reviewer pass applied (structure, concessions, Kepler lock, hardware watchdog, P64 restart limit, language claim scoped, "millions" removed, "five times" confirmed against Program Alarm).

## Sources

- Terms: [glossary](methods/glossary.md); series rules: [How we measured](methods/index.md). The 1969 facts come from the linked posts and their methods pages.
- Virtual AGC, Luminary 099 (Apollo 11 lunar module), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- The fault classes: [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md) and its [methods](methods/13-the-bugs-that-flew.md#the-three-checks-study).
- C. L. Liu and J. W. Layland, "Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment", *Journal of the ACM* 20(1):46-61, January 1973, <https://doi.org/10.1145/321738.321743>. Rate-monotonic priority assignment: Section 4, Theorem 2; utilization bound: Section 5, Theorem 5.
- M. Jones, "What really happened on Mars Rover Pathfinder", 7 December 1997 (report of David Wilner's keynote at the IEEE Real-Time Systems Symposium): <https://www.cs.cornell.edu/courses/cs614/1999sp/papers/pathfinder.html>; also archived from Microsoft Research: <https://web.archive.org/web/2015/http://research.microsoft.com/en-us/um/people/mbj/Mars_Pathfinder/Mars_Pathfinder.html>.
- G. E. Reeves, "What really happened on Mars? -- Authoritative Account", email of 15 December 1997 (sections "The Failure" and "How Was the Problem Corrected"): <https://web.archive.org/web/2015/http://research.microsoft.com/en-us/um/people/mbj/Mars_Pathfinder/Authoritative_Account.html>.
- G. J. Holzmann, "The Power of 10: Rules for Developing Safety-Critical Code", *IEEE Computer* 39(6):95-97, June 2006, <https://doi.org/10.1109/MC.2006.212>; author's copy (NASA/JPL Laboratory for Reliable Software): <https://spinroot.com/gerard/pdf/P10.pdf>, Rules 2 and 3.
- G. Candea and A. Fox, "Crash-Only Software", 9th Workshop on Hot Topics in Operating Systems (HotOS IX), Lihue, Hawaii, May 2003, USENIX: <https://www.usenix.org/conference/hotos-ix/crash-only-software>.
- IEEE Std 754-1985, "IEEE Standard for Binary Floating-Point Arithmetic", 1985, <https://doi.org/10.1109/IEEESTD.1985.82928>.
- NASA, Katherine Johnson Independent Verification and Validation Facility (founded 1993): <https://www.nasa.gov/katherine-johnson-ivv-facility/>.
- NASA, Mars 2020 Perseverance rover components, "Brains" (RAD750, 256 MB DRAM, 2 GB flash): <https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/>.
- P. Volante, LUMINARY Memo #225, "Failure Protection of the PGNCS/AGS RR Data Transfer", 8 July 1971, hardware restart conditions: <https://www.ibiblio.org/apollo/Documents/LUM225-PV_text.pdf>.
- JPL, F Prime user manual, "Rate Group" design pattern: <https://fprime.jpl.nasa.gov/devel/docs/user-manual/design-patterns/rate-group/>.
- NASA Goddard, core Flight System Scheduler application (SCH), README: <https://github.com/nasa/SCH>.
- Federal Aviation Administration, "Commercial Off-The-Shelf Real-Time Operating System and Architectural Considerations", DOT/FAA/AR-03/77, February 2004, Sections 3.3.1 and 4.3 (ARINC 653 time partitioning): <https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/air_software/03-77_COTS_RTOS.pdf>.
- R. C. Ferguson, B. L. Peterson and H. C. Thompson, "System Software Framework for System of Systems Avionics", United Space Alliance, NASA NTRS 20070018869, Section 2 (ARINC 653 space and time partitioning): <https://ntrs.nasa.gov/api/citations/20070018869/downloads/20070018869.pdf>.
- P. M. Kurten, "Apollo Experience Report: Guidance and Control Systems: Lunar Module Abort Guidance System", NASA TN D-7990, July 1975: <https://ntrs.nasa.gov/api/citations/19750018954/downloads/19750018954.pdf>.
- NASA Johnson Space Center, "Computers at NASA", NP-1994-11-001JSC, 1994 (Shuttle PASS redundant set and BFS): <https://webharvest.gov/peth04/20041027050759/http:/www.jsc.nasa.gov/news/factsheets/computers.pdf>.
- J. E. Tomayko, *Computers in Spaceflight: The NASA Experience*, NASA CR-182505, 1988, Chapter 4 (Shuttle computers; BFS kept separate from PASS): <https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch4-4.html> and <https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch4-5.html>.
- NASA, Orion "Avionics and Software" (four flight computer modules; dissimilar backup flight software): <https://www.nasa.gov/reference/avionics-and-software/>.
- Aviation Week, "Dragon's 'Radiation-Tolerant' Design", 20 November 2012 (interview with SpaceX's John Muratore): <https://aviationweek.com/dragons-radiation-tolerant-design>.
- NASA, *Basics of Space Flight*, Chapter 11, "Fault Protection and Safing": <https://science.nasa.gov/learn/basics-of-space-flight/chapter11-1/>.
- NASA Software Engineering Handbook, topic 9.10, "Initialization - Safe Mode" (JPL requirement: "a safe, sustainable, ground commandable mode"): <https://swehb.nasa.gov/x/eQMfBg>.
- JPL, "Juno Spacecraft in Safe Mode for Latest Jupiter Flyby", 19 October 2016: <https://www.jpl.nasa.gov/news/juno-spacecraft-in-safe-mode-for-latest-jupiter-flyby-scientists-intrigued-by-data-from-first-flyby/>.
- D. Harel, "Statecharts: A Visual Formalism for Complex Systems", *Science of Computer Programming* 8(3):231-274, 1987, <https://doi.org/10.1016/0167-6423(87)90035-9>.
- E. Benowitz, K. Clark and G. Watney, "Auto-coding UML Statecharts for Flight Software", 2nd IEEE International Conference on Space Mission Challenges for Information Technology (SMC-IT), July 2006: <https://resolver.caltech.edu/CaltechAUTHORS:20110120-111850915>.
- F Prime (JPL), state machines: <https://fprime.jpl.nasa.gov/latest/docs/how-to/define-state-machines/>.
- G. J. Holzmann, "The Model Checker SPIN", *IEEE Transactions on Software Engineering* 23(5):279-295, May 1997, <https://doi.org/10.1109/32.588521>.
- J. L. Lions (chair), "Ariane 5 Flight 501 Failure: Report by the Inquiry Board", ESA and CNES, Paris, 19 July 1996: <https://esamultimedia.esa.int/docs/esa-x-1819eng.pdf>; text copy: <https://www.di.unito.it/~damiani/ariane5rep.html>.
- Mars Climate Orbiter Mishap Investigation Board, "Phase I Report", NASA, 10 November 1999, Section 4 (root cause): <https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf>.
- NASA, "Virtual Machine Language Controls Remote Devices", *Spinoff* 2013 (VML interprets operator-written scripts on board): <https://ntrs.nasa.gov/api/citations/20140000107/downloads/20140000107.pdf>.
- ECSS, "Space engineering: Spacecraft on-board control procedures", ECSS-E-ST-70-01C, 16 April 2010: <https://ecss.nl/wp-content/uploads/standards/ecss-e/ECSS-E-ST-70-01C16April2010.pdf>.
- JPL, Mars Pathfinder mission status, 15 July 1997 (resets on July 5, 10, 11 and 14), copy of the mission site: <https://www.andrew.cmu.edu/user/dc88/default.html>.
- D. Eyles, "Tales from the Lunar Module Guidance Computer", AAS 04-064, 2004 (P64 restarts "could not shed load"; PCR 848 dated 23 July 1969, ref. 24): <https://www.doneyles.com/LM/Tales.html>.
