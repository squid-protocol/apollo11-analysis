---
title: "Taking Apart the Software That Landed on the Moon"
subtitle: "A teardown of the two programs that flew Apollo 11, read three ways."
---

<!--
DRAFT for gitgalaxy.io: series post 0 (the introduction). Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md (trial branch series-frame-trial). Drafted 2026-12-05 from the owner's
theme after the series-framing review (blog/reviews/series-framing-2026-12-05/). Every fact here is told, with its
source, in the post it links to; this page adds no new claim.
-->

> **Draft.** These posts are drafts and still changing. Every quotation of the Apollo code is copied from the Virtual AGC transcription (commit b2608ca) and linked to its lines. [How this series was made](how-this-was-made.md), and how AI was used in it.

[![The lunar module's computer during the powered descent, 4:10 PM EDT on 20 July 1969, as the first 1202 program alarm comes up. A still from the mission cartoon in The Fourth Astronaut.](img/stills/phase-06-alarm.png)](../emulator/landing.html)

I build a code scanner called [GitGalaxy](https://github.com/squid-protocol/gitgalaxy), and I wanted to see what it would make of the software that landed on the Moon. Apollo 11 flew on two programs, one in each spacecraft's guidance computer: Comanche 055 in the command module and Luminary 099 in the lunar module. Their source code is public, digitized and transcribed line by line from printouts through the efforts of [the Virtual AGC project](https://github.com/virtualagc/virtualagc).

The scanner drew the map of every routine, call and jump in both programs and in thirteen other Apollo programs. Before I trusted that map, it was checked against line-by-line readings of the source by AI agents, and by the end the two agreed on 6,005 of 6,006 calls in one check and on all 5,666 in another ([how](how-this-was-made.md)). Then I wrote down what stood out. The two programs looked like twins. Some routines turned up in mission after mission. The same units of memory were booked two and three times over. There were jokes in the comments, and one routine was about leaving the Moon if the engine failed. These routines, their reuse and the system's architecture have stories to tell.

Each guidance computer held its programs in about 72 KB of memory, which was impossible to change in flight. Everything that changed during the flight, from the spacecraft's position to the crew's last keystroke, had to fit in about 4 KB of space. The processor could not multiply two vectors or move a decimal point. There was no operating system of the kind you know, no files, no disk and no library of other people's code to call. The programmers built every tool they needed, and the first five posts take those tools apart to see how each one got around something the hardware would not do.

Inside those limits, the lunar module's computer flew most of the landing, and it was built to keep going through trouble. It also handed the hardest calls back to people. When the alarms went off during the descent, it fell to a 26-year-old guidance officer in Houston to say go or abort. If something failed while the engine was burning, no automatic answer in the code ever turned the engine off. That was left to the crew. Reflections on who owned which decisions, and why, run through the middle posts.

The code also keeps a record of the people who made it, though rarely their names: most of it is unsigned. What they left instead were their arguments, their jokes and their worries in its margins, and a comment still greets anyone entering the engine-burn program with "HELLO THERE." By my count, 25 faults flew in the lunar module's program and were fixed by Apollo 12; most were known before launch, and MIT's paperwork says why those were allowed to fly. The code also shows which parts were written for this flight and which had flown before.

Hardware got better, and most of the bottlenecks that limited the Apollo mission fell away. The last two posts ask which parts of the Apollo architecture became archaic because of that, and which architectural patterns we still use nearly sixty years later. We briefly reflect on what this means for programming: which problems have we still not engineered our way out of?

## How to read the series

The posts run in three tracks, each with its own question, and a closing pair holds the methods up against today's practice. Each post takes one piece of its track's question and follows it to an answer. Seven posts have an interactive component for further exploration and understanding.

Not a programmer? Start with the flight. [Landing on the Moon during a Memory Flush](04-program-alarm.md) needs nothing from the five posts before it, and you can come back for the machine.

**The machine.** What was the hardware? What could it do? How did it do it? 

- [The Fourth Astronaut](06-the-fourth-astronaut.md): what the computer was, and how the crew talked to it.
- [A Computer Inside the Computer](09-computer-inside.md): how they did vector math on a machine that couldn't. Try the [interpreter](../interpreter/index.html): pick a line of interpretive code and take its word apart.
- [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md): how everything that changed in flight fit into 4 KB. Try the [memory map](../memory/index.html): every word of working memory and the routines that share it.
- [Every Bit Had a Price](15-every-bit-had-a-price.md): how they flew to the Moon without floating point.
- [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md): how a four-second calculation fit a two-second beat.

**The flight.** What was the computer trusted to decide, and what did it hand back to people?

- [Landing on the Moon during a Memory Flush](04-program-alarm.md): how the programmers planned for a computer that runs out of room, and how the plan held up when it happened five times during the landing. Try the [landing replay](../emulator/landing.html): watch the scheduler's job slots fill up and each restart clear them.
- [Carry On](12-carry-on.md): what the computer had been told to do when something failed.
- [The Only Way Home](13-the-only-way-home.md): what it could do if the one engine off the Moon failed.
- ["Never Would Happen"](14-never-would-happen.md): whether code should protect astronauts from their own mistakes.

**The record.** What does the code itself say about how it was made, reused, fixed and signed?

- [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md): which faults flew, and why the known ones were allowed to. Try [Bugs that flew](../bugs/index.html): the lines that flew, and the fix that came after.
- [Two Spacecraft, One Program](11-two-spacecraft-one-program.md): how much of the two programs was one. Try [Twin routines](../viewer/index.html): a command module routine beside its lunar module twin.
- [Frequent Flyers](07-frequent-flyers.md): how much of Apollo 11's software was written for Apollo 11. Try [Routine lineage](../lineage/index.html): any routine across the missions, side by side.
- [The People in the Code](10-the-people-in-the-code.md): what the programmers left of themselves in the margins. Try [Easter eggs](../eggs/index.html): the jokes, names and worries in the margins.

**Judged today.** Which of their methods are still ours?

- [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md), on what today's automatic checks would have caught, and at what cost.
- [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md), on Mars Pathfinder's reset and how much of Apollo's design flight software still uses.


---

**Next:** [The Fourth Astronaut](06-the-fourth-astronaut.md)\
The machine, the keyboard the crew spoke to it through, and what it did on each of the eight days.

## Before publishing

- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): the separate "Try it" list merged into the track lists (each interactive page now linked beside its post) and the housekeeping line about stills, code links and methods pages cut; nothing folded.
- [ ] Owner: the series question and title of this page.
- [ ] Owner: the friend aside (EDITOR note above).
- [ ] Retitle links if any post titles change.
- [x] 2026-12-05 owner review notes: start lines removed; Try it lists the landing replay only; Draft box links "How this series was made".
- [x] 2026-12-05 site review: lead still linked to the landing replay, a start line, and a "Try it" list of the interactive pages.
- [x] 2026-12-05 text-dump pass: the faults cut to one sentence (25 flew, fixed by Apollo 12, most known before launch, why they flew); the stills/code-link/methods notes moved after the track lists as one line; "36,864 words (about 72 KB)".
- [x] 2026-12-05 three-track pass: subtitle is now a dek ("read three ways"), no longer the old single series question; the three middle paragraphs now open "The first is the wall", "The second story is about trust" and "The third story is the record", each posing its track's question in prose (the machine paragraph points to the closing pair for what survived); "Each post takes up one question" now names the tracks; map lists and EDITOR slot unchanged.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: opens on the two programs instead of "This series is a teardown."; ordinal track paragraphs ("The first is...", "The second story...", "The third story...") now flow as prose, each with an image (the record paragraph gets "HELLO THERE.", from 13's jokes); "each one was judged safe to fly" replaced by the 25 as defined (fixed by Apollo 12, most known before launch, why the known ones flew); the "Hardware got better" paragraph now only poses the closing pair's question (scheduler/budget/drop list, "Almost nobody...by hand" and "lost arts" cut, so 15 owns the answer); Program Alarm named as a door for landing readers; "The posts about the flight itself carry a still" -> "Several posts" (05, 11, 12 also carry stills); the 17 map line no longer calls all 25 "known"; the two question-title map lines lose "?:" and the 15 line no longer repeats the track question; announcing clause "and the series follows each in turn" cut. Rejected: none. Kept: subtitle, map lists, EDITOR slot.
