---
title: "My Closing Thoughts, in the Margins"
subtitle: "What taking apart the software that flew Apollo 11 left me with."
---

<!--
DRAFT for gitgalaxy.io: closing post of the series, after post 15. Owner's title and owner's notes of 2026-12-06
(hurdle after hurdle; red-lining a race car, not the cautious NASA we expect; sheer will and stubbornness; we have
shielded ourselves from the math; time and recovery look the same; the closing question about another 60 years).
Outline: blog/outlines/closing-thoughts-in-the-margins.md. Rules: first person, no new facts, every code line is one
an earlier post already quotes, no post-by-post recap. Drafted by Claude from the owner's notes; not yet reviewed.
-->

<p class="track">Closing</p>

> **Draft.** This post is my own view. Every fact in it comes from an earlier post in the series, linked where it is used, and every line of code quoted links to its line in the Virtual AGC transcription (commit b2608ca).

This teardown of the software that flew Apollo 11 showed me how impressively difficult it was to get a spacecraft to do anything, let alone go to the Moon. Hurdle after hurdle.

There was not enough memory. The two programs filled 99% of their program memory ([A Computer Inside the Computer](09-computer-inside.md)). More than a third of the working memory the lunar module's code names was booked to two or more jobs ([Travel tips!](08-many-tenants.md)). Numbers were fixed-point fractions, and in the code the only record of a number's scale was a comment such as `STORE R SCALED AT 2(+24) M.` ([SERVICER.agc, line 1065](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1065)). The hardware had no native vector math, so the programmers designed a second computer that did, and ran it as a program inside the first to save memory. Overflow was a known risk. One routine's header warns that past its limits "THE RESULTING SOLUTION WILL BE MEANINGLESS." ([CONIC_SUBROUTINES.agc, lines 91-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L91-L92); [Every Bit Had a Price](15-every-bit-had-a-price.md)).

The safety margins were thin. Don Eyles, one of the authors of the landing software, estimated that once the landing radar locked on, the computer had about 13% of its time to spare. A second radar, with no part in the descent, was taking about 13% ([Program Alarm](04-program-alarm.md)).

## Red-lining a race car

The Apollo program was more like red-lining a race car than the cautious NASA we have come to expect.

By our count, the lunar module's program flew with 25 faults that Apollo 12's program went on to fix. Most had been reported before launch ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md)). When the alarms came during the descent, the program restarted and kept flying. In [Program Alarm](04-program-alarm.md) I wrote, "I am not sure I would have signed off on Apollo 11."
<!-- OWNER: after the whole series, is that still how you feel? One sentence here in your words would be the one new thing this post says. -->

This was a show of sheer will and stubbornness. The machine was at its limit, and the people around it wrote everything down. Each fault that flew was fenced in with a note, a procedure or a workaround. One comment judges a hole in the jet monitor "QUITE REMOTE, BUT NOT IMPOSSIBLE" ([RCS_FAILURE_MONITOR.agc, line 54](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L54)) and gives the cure beside it ([Carry On](12-carry-on.md)). In the code that lands the spacecraft, a call is marked `TEMPORARY, I HOPE HOPE HOPE` ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 188](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L188); [The People in the Code](10-the-people-in-the-code.md)). They wrote their doubts in the margins and flew anyway.

## What changed, and what stayed

Programming has changed a lot since then, and so has what we need from our engineers. We have shielded ourselves from the math. Floating-point hardware, libraries and languages now do the scaling that Apollo's programmers did by hand. The shield has holes. Ariane 5 was lost to an overflow and Mars Climate Orbiter to a mix-up of units. Those are the two kinds of mistake Apollo's programmers fought by hand ([Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md)).

But some things look the same. A computer that has to answer on time and get back up after a failure is still built much the way theirs was, and the same post goes through it part by part.

Apollo 11 landed 57 years ago. Given another sixty years, what will we still share in architecture with Apollo 11?

---

**Back to the start:** [Taking Apart the Software That Landed on the Moon](00-introduction.md)\
The map of the whole series, and the 36,864 woven words where the teardown began.

## Before publishing

- [x] 2026-12-06 drafted from the owner's notes and title, on the outline's rules (first person, no new facts, each point pinned to an already-quoted line). The owner's phrases kept: "impressively difficult", "hurdle after hurdle", "red-lining a race car", "the cautious NASA we have come to expect", "sheer will and stubbornness", "shielded ourselves from the math", "some things look the same", and the closing question.
- [x] 2026-12-06 seven-reviewer pass applied (blog/reviews/post16-closing-thoughts-2026-12-06/; each factual claim checked against the source and the earlier posts before use). Rebuilt in the owner's order of ideas and cut from about 820 to about 480 words: three sections instead of seven; the hurdles are prose in the owner's rhythm; the opening no longer repeats The People in the Code; the drafter's antitheses, colon setups, the "not carelessness" sentence and the invented "watched people work without them" are gone; "come to expect" restored. Restatements brought back to what the earlier posts say: 99% is program memory; "more than a third ... booked to two or more jobs" (was "two and three times over"); the scale comment is the only record "in the code"; the interpreter was run "to save memory"; 13% is Eyles's estimate after the landing radar locked on; "by our count" and "reported before launch" for the 25 faults; no "his own code" (the comment is unsigned). Cut as replays or over-compressed: the eight-tries line, "never on the engine", "PLEASE ENABLE ENGINE" (Verb 99 comes before every ignition, not only a relight), the "What stayed" list, and the "What the code could not tell me" section. Two concessions the expert and the skeptic both asked for are in, in one sentence each: the machine was at its limit while the people wrote everything down, and the shield from the math has holes (Ariane 5, Mars Climate Orbiter, from Modern-Day Standards).
- [x] 2026-12-06 not applied, with reasons: the publisher's dek (the race-car sentence) because it would repeat the body's key line; the fact-checker's line 187-188 for the HOPE comment (the source has it on 188-189, so The People in the Code was corrected instead); moving "battling time and the forces of corruption" here from Modern-Day Standards (owner's call).
- [ ] Owner: read it as your own voice and change anything that is not how you would say it.
- [ ] Owner: the sign-off sentence (see the OWNER note under "Red-lining a race car"). Three reviewers call it the one new thing the post could say.
- [ ] Owner: the race-car thesis. The expert, the skeptic and the publisher all say the evidence shows a careful, documented process on a machine at its limit. The post now says both in "The machine was at its limit, and the people around it wrote everything down." Keep, sharpen or cut.
- [ ] Owner: the ending. The publisher says end on the unanswered question; the skeptic and the general reader want your own guess after it.
- [ ] Owner: "red-lining" (your spelling) or "redlining" (American dictionaries).
- [ ] Owner: should "humanity will always be battling time and the forces of corruption" move here from Modern-Day Standards, so the series does not end twice?
- [ ] Later check: Modern-Day Standards' scorecard row "Planned list of work to drop when short". The fact-checker reads the code and Math Against the Clock as a list of what to keep (FRESH_START_AND_RESTART.agc 332-343); not changed here.

## Sources

- How we measured: [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Virtual AGC, Luminary 099 (Apollo 11 lunar module), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- Every fact here is from the linked posts, which list their own sources.
- [How this series was made](how-this-was-made.md), and how AI was used in it.
