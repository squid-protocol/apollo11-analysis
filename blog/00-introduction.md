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

This series is a teardown. We took the source code of the two programs that flew Apollo 11, Comanche 055 in the command module and Luminary 099 in the lunar module. Then we read it the way an engineer reads someone else's product, routine by routine, with a code scanner and by eye. The code is public, transcribed line by line from printed listings by the Virtual AGC project. Read that closely, the code tells three stories, and the series follows each in turn.

The first is the wall everyone was working against. Each guidance computer held its programs in 36,864 words of memory, woven into wire before launch and impossible to change in flight. Everything that changed during the flight, from the spacecraft's position to the crew's last keystroke, had to fit in 2,048 words more. The processor could not multiply two vectors or move a decimal point. There was no operating system of the kind you know, no files, no disk and no library of other people's code to call. Every tool the programmers needed, they built, and the opening posts take those tools apart to see how each one got around something the hardware would not do.

<!-- EDITOR (owner): a possible aside here about a friend, a former NASA engineer who did all of that math and now leads instrument design. Owner is thinking it over; leave the slot empty until he decides. -->

Hardware got better, and most of that wall came down. Many of the answers stayed. When a modern system runs short of time or memory, its engineers still reach for the ideas the Apollo programmers wrote by hand. A scheduler runs the most important work first. Each task gets a time budget. There is a plan for what to drop when there is too much to do, and there are checkpoints to restart from. Other answers really are gone. Almost nobody today places a decimal point by hand, or plans which jobs may share each word of memory. Better hardware retired those skills. The last two posts sort the survivors from the lost arts.

The second story is about trust. The lunar module's computer flew most of the landing, and it was built to keep going through trouble. It also handed the hardest calls back to people. When the alarms went off during the descent, it fell to a 26-year-old guidance officer in Houston to say go or abort. When something failed, no automatic answer in the code turned off a burning engine. That was left to the crew. Where that line sat, and why, runs through the middle of the series.

The third story is the record the code keeps of the people who made it. The programmers signed their work and left their arguments, their jokes and their worries in its margins. MIT kept a record of the faults that flew anyway, and of why each one was judged safe to fly. The code also shows which parts were written for this flight and which had flown before.

## How to read the series

The posts run in three tracks, each with its own question, and a closing pair holds the methods up against today's practice. Each post takes one piece of its track's question and follows it to an answer. The posts about the flight itself carry a still from a cartoon of the mission, showing where the spacecraft were and what each computer was running. Every code quote links to its line in the source, and each post has a "How we measured" page for readers who want the method.

**The machine.** What did the hardware refuse the programmers, and what did they build instead?

- [The Fourth Astronaut](06-the-fourth-astronaut.md): what the computer was, and how the crew talked to it.
- [A Computer Inside the Computer](09-computer-inside.md): how they did vector math on a machine that couldn't.
- [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md): how everything that changed in flight fit in 2,048 words.
- [Every Bit Had a Price](15-every-bit-had-a-price.md): how they flew to the Moon without floating point.
- [Math Against the Clock](16-math-against-the-clock.md): how a four-second calculation fit a two-second beat.

**The flight.** What was the computer trusted to decide, and what did it hand back to people?

- [Program Alarm](04-program-alarm.md): why the computer raised five alarms during the landing, and why it kept flying.
- [Carry On](12-carry-on.md): what the computer had been told to do when something failed.
- [The Only Way Home](13-the-only-way-home.md): what it could do if the one engine off the Moon failed.
- ["Never Would Happen"](14-never-would-happen.md): whether code should protect astronauts from their own mistakes.

**The record.** What does the code itself say about how it was made, reused, fixed and signed?

- [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md): which known faults flew, and why they were allowed to.
- [Two Spacecraft, One Program](11-two-spacecraft-one-program.md): how much of the two programs was one.
- [Frequent Flyers](07-frequent-flyers.md): how much of Apollo 11's software was written for Apollo 11.
- [The People in the Code](10-the-people-in-the-code.md): what the programmers left of themselves in the margins.

**Judged today.** Which of their methods are still ours?

- [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md): what today's automatic checks would have caught, and at what cost.
- [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md): which methods are still ours, and which are gone.

---

**Next:** [The Fourth Astronaut](06-the-fourth-astronaut.md)\
The machine, the keyboard the crew spoke to it through, and what it did on each of the eight days.

## Before publishing

- [ ] Owner: the series question and title of this page.
- [ ] Owner: the friend aside (EDITOR note above).
- [ ] Retitle links if any post titles change.
- [x] 2026-12-05 three-track pass: subtitle is now a dek ("read three ways"), no longer the old single series question; the three middle paragraphs now open "The first is the wall", "The second story is about trust" and "The third story is the record", each posing its track's question in prose (the machine paragraph points to the closing pair for what survived); "Each post takes up one question" now names the tracks; map lists and EDITOR slot unchanged.
