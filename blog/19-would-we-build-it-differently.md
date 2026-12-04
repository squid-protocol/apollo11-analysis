---
title: "Would We Build It Differently Today?"
subtitle: "Read through a modern lens, Apollo 11's software architecture mostly holds up. The limits of 1960s computing fell to hardware, and the hard problems moved somewhere else."
---

<!--
DRAFT for gitgalaxy.io: series post 15 (placement is the owner's call). Owner's brief, 2026-12-04: look at the
architecture through a modern lens; which practices are stale; does the design hold up, or would we redo it in a
drastically different style? Owner's expected answer: mostly the same; we solve the same bottlenecks similarly; the
1960s limits were solved by hardware, which moved the bottlenecks; no compact new language or algorithm solves them.
The draft tests that answer section by section and says where it holds and where it does not.
Evidence for the 1969 side: earlier posts (each linked) and Luminary 099 lines quoted here. Evidence for the modern
side: published sources in "Sources"; marked for verification in "Before publishing". No new measurement in this post
except the fault classes, which come from post 14's study.
Not reviewed yet.
-->

> **Draft.** The 1969 facts here come from earlier posts in this series and from the flown code, quoted with line numbers. The comparisons with today's practice rest on published sources listed at the end.

## Hand the brief to a modern team

Give a flight-software team today the brief MIT had in the 1960s. Steer a spacecraft to the Moon and land it. Keep the attitude steady many times a second, navigate every two seconds, answer the crew's keys, and never stop because something went wrong. Then ask what they would build.

The hardware would be unrecognizable. Apollo 11's lunar module flew a computer with 2,048 words of memory it could write to and about 36,000 words of program fixed in woven rope ([The Fourth Astronaut](06-the-fourth-astronaut.md) calls it a 72 KB computer). A modern team would get millions of times more of both.

The software architecture would look familiar. Section by section, the answers below come out much as MIT's did. They include priority scheduling, a fixed set of slots planned in advance, checkpoints and restarts, and a plan for what to drop when time runs out. The parts that look old are mostly the ones that existed to save memory or arithmetic, and hardware retired those.

## Priority scheduling: who runs next

The lunar module's computer ran two kinds of work ([Math Against the Clock](16-math-against-the-clock.md) has the details). *Tasks* were short pieces of code booked to run at a set time; a hardware timer interrupted whatever was running to start each one. *Jobs* were longer calculations, each given a priority number by a part of the program called the Executive. When a job arrived, the Executive compared priorities to see whether a flag "SHOULD BE SET TO SIGNAL A SWITCH" ([EXECUTIVE.agc, lines 197-203](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L197-L203)). The autopilot that held the spacecraft's attitude ran in timer interrupts, above every job.

A modern flight computer runs a real-time operating system with the same shape: interrupts at the top, then tasks in fixed priority order, the most urgent first. The idea held. Two things changed.

First, preemption is now forced. An Apollo job gave way only when it reached a point in its code that checked the flag. Programmers relied on that, and worked around it. The orbit routine Kepler kept its working numbers in fixed places, and its header warns that "AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE / THE INTERRUPTED JOB" ([CONIC_SUBROUTINES.agc, lines 131-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L131-L133)). A modern system stops a lower-priority task at any instruction, and protects shared data with locks instead of with care.

Second, a modern team can prove a schedule meets its deadlines before it flies. The standard method, rate-monotonic analysis, was published by Liu and Layland in 1973, four years after the landing. MIT had the scheduler and lacked the theory, so it measured. Its programmers wrote down what each long calculation cost and kept the two-second cycle inside the budget by hand.

Locks brought a failure Apollo's cooperative design could not have, priority inversion. In 1997, on Mars, the Pathfinder lander kept resetting because a low-priority task held a lock that a high-priority task needed, while a medium-priority task kept the low one from finishing. Engineers on Earth found the cause and uploaded a change that switched on priority inheritance in the operating system. The design was modern, and the bottleneck was a new one that the modern design had created.

## A fixed set of slots, planned in advance

The Executive kept each active job in a *core set*, and the lunar module had eight, "EIGHT SETS OF 12 REGISTERS EACH" ([ERASABLE_ASSIGNMENTS.agc, line 395](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L395)). Jobs that used the vector interpreter also needed one of five scratch areas, called VAC areas. Nothing was allocated at run time. Every word of the 2,048 had owners decided before flight, and jobs that never ran together took turns in the same words ([Two Thousand Words, Many Tenants](08-many-tenants.md)).

Modern safety-critical code makes the same choice on purpose. Gerard Holzmann's "Power of Ten" rules for safety-critical code, written at NASA's Jet Propulsion Laboratory, forbid dynamic memory allocation after initialization. Another of his rules asks for a fixed upper bound on every loop, and Apollo's long calculations capped their tries in the same spirit. Memory is no longer scarce. The rule survives because memory decided at build time can be checked, and memory handed out in flight cannot.

What is gone is the overlay bookkeeping. With memory to spare, nobody lays one program's data over another's. Our [tooling study](18-would-modern-tooling-have-helped.md) found two flown faults that were clashes in shared memory, and 1,332 flags from a simple check of where such clashes could be. Hardware removed that whole class of work.

## Checkpoints and restarts

Programs that mattered left checkpoints as they ran. Each checkpoint call recorded which step a group of work had reached and where to start it again, and the flown program makes 131 of them ([Math Against the Clock](16-math-against-the-clock.md)). When something went wrong, the computer ran a *software restart*. It kept every stored number, emptied the queue of work, and started the protected jobs and tasks again from their last checkpoints. The autopilot's interrupts kept running throughout.

This design holds up well. A modern flight computer has a watchdog timer that forces a restart if the software stops responding, and its software is built to come back from a restart into a known state. Pathfinder's resets in 1997 were this mechanism working as designed. In 2003 Candea and Fox described "crash-only software", programs built so that crashing and restarting is the normal way to recover. Apollo's lunar module did that in 1969, during the landing, five times.

The stale part is how the restart tables were kept. Programmers wrote the checkpoint calls and the tables of where to resume by hand, and a mistake in them was easy to make and hard to see. The throttle bug in [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md), LNY-64, is one such mistake. A modern team would generate those tables from the code, or test every restart point, as part of the build.

## Deciding in advance what to drop

The alarms of the landing were a plan. When the Executive had no core set or no VAC area left to give, it raised alarm 1202 or 1201 and restarted, and the restart kept only the work marked as worth bringing back ([Program Alarm](04-program-alarm.md)). Navigation and steering came back. Displays the crew had asked to keep refreshing did not. For every failure they could foresee, the programmers had decided the response in advance, and the commonest answer was to keep going ([Carry On](12-carry-on.md)).

Modern systems call this graceful degradation, or load shedding, and it is still designed the same way. Someone decides ahead of time which work is essential, and the system drops the rest when it runs short. No algorithm has made that decision automatic, because it depends on the mission.

## What the hardware retired

Several of Apollo's practices did go stale, and hardware retired each of them.

- **The interpreter.** About a third of Apollo 11's code was written for an imaginary vector machine that ran around twenty times slower than the real one. It was there to save memory ([A Computer Inside the Computer](09-computer-inside.md)). With memory to spare, a modern team compiles the vector math straight to machine code.
- **Hand-placed decimal points.** The computer had no floating point. Its programmers placed every binary point by hand and wrote the choice in the margin ([Every Bit Had a Price](15-every-bit-had-a-price.md)). Floating-point hardware, standardized as IEEE 754 in 1985, removed most of that work. Small microcontrollers without it still use fixed point the Apollo way.
- **Memory banks.** Programs switched between banks of memory to reach more than the address field could name. Wider addresses ended that.
- **Overlays.** As above, abundant memory ended them.

The two layers that survived hardware's arrival tell the same story from the other side. Rope memory made the program unchangeable in flight, and fixes went up as data or crew keystrokes. Flight software today still treats code as fixed and changes parameters, though it can now upload new code too. And the command module and lunar module shared one operating system and about half their code ([Two Spacecraft, One Program](11-two-spacecraft-one-program.md)). Flight-software teams today build missions on shared frameworks in much the same way.

## Would a modern language change it?

A modern language would make the code easier to read and review. Few programmers today can read AGC assembly, and fewer can review it quickly. A language with types and named data would also rule out some faults outright.

How many? Our tooling study gives a rough answer for Apollo 11's own faults. Of the 25 faults in the flown program that Apollo 12's fixed, four belonged to the classes that simple automatic checks target, two names for one routine and clashes in shared memory. Those are the classes a type system or a memory-safe language would also close. Most of the other 21 were mistakes of logic and timing, such as a display that overwrote another, a step left out, or a guard that asked the wrong question. A language that compiles cleanly still lets a programmer schedule the wrong task, check the wrong program number, or forget a step in a restart.

So the evidence from this one program points one way. The faults that a better language would remove were a small share of the faults that flew. The rest were found in 1969 by testing, simulators and outside reviewers who read the listings, and those are still how flight software is checked. NASA today runs an independent verification and validation program, the formal descendant of the review TRW did for MIT.

## Where the bottleneck went

Apollo's programmers fought for memory words and machine cycles. Hardware ended that fight. Memory grew by factors of millions, processors became thousands of times faster, and the architecture built around those limits mostly stayed.

The hard problems moved. Scheduling still has to meet deadlines, and a modern scheduler brings new ways to miss them, as Pathfinder showed. Recovery still has to be designed, one restart point at a time. Somebody still has to decide what the spacecraft does when it runs short. Verification now costs more than computing, because there is so much more software to check. The faults that flew on Apollo 11 were mostly the kind that survive any language, and the people who found them worked much as testers and reviewers do now.

| Apollo 11 practice | Today | Verdict |
|---|---|---|
| Priority scheduling, timer-driven tasks above jobs | Fixed-priority real-time operating system | Held up; preemption now forced, deadlines now provable |
| Fixed slots planned before flight (8 core sets, 5 VAC areas) | No dynamic allocation after start-up | Held up, now by rule |
| Checkpoints and software restart | Watchdog restarts, restart into a known state | Held up |
| Planned load shedding (1201, 1202) | Graceful degradation, decided by people | Held up |
| Restart tables kept by hand | Generated or tested in the build | Stale |
| Memory overlays | Not needed | Retired by hardware |
| Vector interpreter to save memory | Compiled code | Retired by hardware |
| Hand-placed binary points | Floating-point hardware | Retired by hardware, except on small chips |
| Fixed code, changes as data | Mostly fixed code, parameter uploads, occasional code patches | Held up, loosened |
| Assembly language | Higher-level languages | Changed; closes a minority of Apollo 11's fault classes |

## Before publishing

- [ ] Owner: title, subtitle and placement (drafted as post 15).
- [ ] Verify the modern-practice sources: Liu and Layland 1973 (J. ACM); Pathfinder (Reeves 1997 account); Holzmann, "The Power of Ten", IEEE Computer, June 2006, rules 2 and 3; Candea and Fox 2003 (HotOS IX); IEEE 754-1985; NASA IV&V program history. Add page numbers and URLs.
- [ ] Check "five times" (restarts during the landing) against Program Alarm's alarm table; "millions of times more memory" and "thousands of times faster" against a named modern flight computer, or soften.
- [ ] Team review (seven reviewers), with a flight-software engineer added to the expert brief.

## Sources

- Terms: [glossary](methods/glossary.md); series rules: [How we measured](methods/index.md). The 1969 facts come from the linked posts and their methods pages.
- Virtual AGC, Luminary 099 (Apollo 11 lunar module), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- The fault classes: [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md) and its [methods](methods/13-the-bugs-that-flew.md#the-three-checks-study).
- C. L. Liu and J. W. Layland, "Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment", *Journal of the ACM* 20(1), 1973.
- G. E. Reeves, "What really happened on Mars?", account of the Mars Pathfinder resets, December 1997.
- G. J. Holzmann, "The Power of Ten: Rules for Developing Safety-Critical Code", *IEEE Computer* 39(6), June 2006.
- G. Candea and A. Fox, "Crash-Only Software", HotOS IX, 2003.
- IEEE 754-1985, standard for binary floating-point arithmetic.
