---
title: "Taking Apart the Software That Landed on the Moon"
subtitle: "What can the code that flew Apollo 11 teach us about building software when the hardware says no?"
---

<!--
DRAFT for gitgalaxy.io: series post 0 (the introduction). Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md (trial branch series-frame-trial). Drafted 2026-12-05 from the owner's
theme after the series-framing review (blog/reviews/series-framing-2026-12-05/). Every fact here is told, with its
source, in the post it links to; this page adds no new claim.
-->

This series started as a teardown. We took the source code of the two programs that flew Apollo 11, Comanche 055 in the command module and Luminary 099 in the lunar module. Then we read it the way an engineer reads someone else's product, routine by routine, with a code scanner and by eye. The code is public, transcribed line by line from printed listings by the Virtual AGC project.

The first thing a teardown shows is the wall everyone was working against. Each guidance computer held its programs in 36,864 words of memory, woven into wire before launch and impossible to change in flight. Everything that changed during the flight, from the spacecraft's position to the crew's last keystroke, had to fit in 2,048 words more. The processor had no instruction for multiplying two vectors, and navigating to the Moon is mostly vector arithmetic. It could not move a decimal point. There was no operating system of the kind you know, no files, no disk and no library of other people's code to call. Every tool the programmers needed, they built.

<!-- EDITOR (owner): a possible aside here about a friend, a former NASA engineer who did all of that math and now leads instrument design. Owner is thinking it over; leave the slot empty until he decides. -->

Hardware got better, and most of that wall came down. Many of the answers stayed. When a modern system runs short of time or memory, its engineers still reach for the ideas the Apollo programmers wrote by hand. A scheduler runs the most important work first. Each task gets a time budget. There is a plan for what to drop when there is too much to do, and there are checkpoints to restart from. Other answers really are gone. Almost nobody today places a decimal point by hand, or plans which jobs may share each word of memory. Better hardware retired those skills, and this series shows what they looked like.

A teardown also shows what the machine was trusted to decide. The lunar module's computer flew most of the landing, and it was built to keep going through trouble. It also handed the hardest calls back to people. When the alarms went off during the descent, it fell to a 26-year-old guidance officer in Houston to say go or abort. When something failed, no automatic answer in the code turned off a burning engine. That was left to the crew. Where that line sat, and why, runs through the middle of the series.

And a teardown shows the people. The programmers left their arguments, their jokes and their worries in the margins of the code. MIT kept a record of the faults that flew anyway, and of why each one was judged safe to fly.

## How to read the series

Each post asks one question in its subtitle and answers it at the end. The posts about the flight itself carry a still from a cartoon of the mission, showing where the spacecraft were and what each computer was running. Every code quote links to its line in the source, and each post has a "How we measured" page for readers who want the method.

**Part 1. The machine.** What did the hardware leave them, and how did they make it enough?

- [The Fourth Astronaut](06-the-fourth-astronaut.md): what the computer was, and how the crew talked to it.
- [A Computer Inside the Computer](09-computer-inside.md): how they did vector math on a machine that couldn't.
- [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md): how everything that changed in flight fit in 2,048 words.
- [Every Bit Had a Price](15-every-bit-had-a-price.md): how they flew to the Moon without floating point.

**Part 2. The landing.** What did the computer do when there was more work than time?

- [Math Against the Clock](16-math-against-the-clock.md): how a four-second calculation fit a two-second beat.
- [Program Alarm](04-program-alarm.md): why the computer raised five alarms, and why it kept flying.

**Part 3. Failure.** What did the computer decide, and what did it leave to people?

- [Carry On](12-carry-on.md): what the computer had been told to do when something failed.
- [The Only Way Home](13-the-only-way-home.md): what it could do if the one engine off the Moon failed.
- ["Never Would Happen"](14-never-would-happen.md): whether code should protect astronauts from their own mistakes.

**Part 4. The code as a record.** What does the code say about how it was built, and by whom?

- [Two Spacecraft, One Program](11-two-spacecraft-one-program.md): how much of the two programs was one.
- [Frequent Flyers](07-frequent-flyers.md): how much of Apollo 11's software was written for Apollo 11.
- [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md): which known faults flew, and why they were allowed to.

**Part 5. Judged today.** Which of their methods are still ours?

- [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md): what today's automatic checks would have caught, and at what cost.
- [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md): which methods are still ours, and which are gone.

**Epilogue.** [The People in the Code](10-the-people-in-the-code.md): what the programmers left of themselves in code that had to work.

---

**Next:** [The Fourth Astronaut](06-the-fourth-astronaut.md). What was this computer, and how much of the flying was it trusted with?

## Before publishing

- [ ] Owner: the series question and title of this page.
- [ ] Owner: the friend aside (EDITOR note above).
- [ ] Retitle links if any post titles change.
