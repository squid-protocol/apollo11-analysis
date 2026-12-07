---
title: "My Closing Thoughts, in the Margins"
subtitle: "What fifteen posts of reading old code left me with."
---

<!--
DRAFT for gitgalaxy.io: closing post of the series, after post 15. Owner's title and owner's notes of 2026-12-06
(hurdle after hurdle; red-lining a race car, not the cautious NASA we expect; sheer will and stubbornness; we have
shielded ourselves from the math; time and recovery look the same; the closing question about another 60 years).
Outline: blog/outlines/closing-thoughts-in-the-margins.md. Rules: first person, no new facts, every code line is one
an earlier post already quotes, no post-by-post recap. Drafted by Claude from the owner's notes; not yet reviewed.
-->

<p class="track">Closing</p>

> **Draft.** This post is my own view. It adds no new facts. Every line of code quoted here is quoted in an earlier post, named beside it, and links to its line in the Virtual AGC transcription (commit b2608ca).

## A note in the margin

In the code that landed Apollo 11, a programmer marked one call `TEMPORARY, I HOPE HOPE HOPE` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 188](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L188)). It flew to the Moon. The comment did not. The assembler dropped every comment before the program was woven into wire, so the hope stayed behind on paper ([The People in the Code](10-the-people-in-the-code.md)).

Most of what I learned in this teardown came from those margins. This post is my own note in them.

## Hurdle after hurdle

This teardown showed me how impressively difficult it was to get this spacecraft to do anything, let alone go to the Moon. It was hurdle after hurdle.

- **Not enough memory.** The two programs filled 99% of the memory they had, and the working memory was booked two and three times over ([A Computer Inside the Computer](09-computer-inside.md), [Travel tips!](08-many-tenants.md)).
- **Fixed-point numbers.** Every number was a fraction, and the only record of its scale was a comment: `STORE R SCALED AT 2(+24) M.` ([SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065); [Every Bit Had a Price](15-every-bit-had-a-price.md)).
- **No vector math.** The hardware could not multiply two vectors, so the programmers built a second computer inside the first one to do it.
- **Known overflow risks.** The warning sits in a routine's header: "THE RESULTING SOLUTION WILL BE MEANINGLESS." ([CONIC_SUBROUTINES.agc, lines 91-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L91-L92)).
- **Thin safety margins.** During the landing the computer had, by Don Eyles's estimate, about 13% of its time to spare, and a radar with no part in the descent was taking about that much ([Program Alarm](04-program-alarm.md)).

## Red-lining a race car

I expected the cautious NASA we have come to know. What I found was more like red-lining a race car.

Twenty-five faults flew in the lunar module's program that Apollo 12's program had fixed, and most of them were known before launch ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md)). One programmer found a hole in his own code, judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE" ([RCS_FAILURE_MONITOR.agc, line 54](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L54)), and left it open with the cure written beside it. When the alarms came during the descent, the program restarted and kept flying. In Program Alarm I wrote that I am not sure I would have signed off on Apollo 11.
<!-- OWNER: after the whole series, is that still how you feel? One sentence here in your words would be the one new thing this post says. -->

This was a show of sheer will and stubbornness. It was not carelessness, because the limits were written down too. One line caps the landing guidance at eight tries and names the man who chose the number: `KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 1362](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1362)). The computer was allowed to give up on its own work and never on the engine ([Carry On](12-carry-on.md)). Before it tried again to light the one engine off the Moon, it asked: "PLEASE ENABLE ENGINE" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 278](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L278); [The Only Way Home](13-the-only-way-home.md)).

## What changed

Programming has changed a lot since then, and so has what we need from our engineers. A good programmer in 1969 had to be part mathematician. We have shielded ourselves from the math. Floating-point hardware, libraries and languages do it for us, and I did not appreciate that until I watched people work without them.

Hardware retired most of what made Apollo's code so hard to write: the fixed-point numbers, the memory booked three times over, the program woven into wire that no one could change in flight.

## What stayed

Some things look the same. We still deal with time the way they did, and we still recover the way they did, and both demand the same architecture. Work is ranked by priority. Memory is owned before flight. A watchdog forces a restart, the restart comes back to a known place, and a list written in advance says what to drop ([Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md)). No new language has made any of that easy.

## What the code could not tell me

The code told me what was decided. It rarely told me why. For the why I needed the people: Eyles's memos, Margaret Hamilton's account, the crew's own words on the transcript. The comments were as close as the code came, which is why I kept going back to the margins. How the series was made, and how much AI went into it, is on [its own page](how-this-was-made.md).

## Sixty more years

Apollo 11 landed nearly sixty years ago. Hardware will retire more of what is hard today, as it retired fixed point and the rope.

Given another sixty years, what will we still share in architecture with Apollo 11?

---

**Back to the start:** [Taking Apart the Software That Landed on the Moon](00-introduction.md)\
The map of the whole series, and the 36,864 woven words where the teardown began.

## Before publishing

- [x] 2026-12-06 drafted from the owner's notes and title, on the outline's rules (first person, no new facts, each point pinned to an already-quoted line). The owner's phrases kept: "impressively difficult", "hurdle after hurdle", "red-lining a race car", "the cautious NASA", "sheer will and stubbornness", "shielded ourselves from the math", and the closing question.
- [ ] Owner: read it as your own voice and change anything that is not how you would say it.
- [ ] Owner: the sign-off sentence (see the OWNER note under "Red-lining a race car").
- [ ] Owner: "It was not carelessness, because the limits were written down too" is the drafter's sentence, added so the race-car image does not read as recklessness. Keep or cut.
- [ ] Owner: the post ends on your question and does not answer it. Say if you want your own guess as the last line.
- [ ] Review: not yet read by the review team.

## Sources

- How we measured: [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Virtual AGC, Luminary 099 (Apollo 11 lunar module), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- Every fact here is from the linked posts, which list their own sources.
