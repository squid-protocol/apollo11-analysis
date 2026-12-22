---
title: "How we measured"
subtitle: "Methods, counting rules, model settings and caveats behind the Apollo 11 code series"
---

<!-- Methods pages for the 12-post series. Built 2026-12-04 from the METHODS notes in each post's header comment,
which these pages replace. "EDITOR" notes are for us and come out before publishing. -->

> **Draft.** These pages hold the detail the posts leave out: how each number was counted, what was checked and how, what a model assumes, and what we could not check. Each post links to its own page.

Terms used across the series (rope, erasable, interpreter, core set, VAC area, restart and the rest) are defined once, in the series' own words, in the [glossary](glossary.md).

## Rules for every post

**The source.** Every code quote and line number comes from the Virtual AGC transcription of the programs, [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca. Luminary 099 is the lunar module's program for Apollo 11; Comanche 055 is the command module's. Volunteers typed these back in from printouts of the 1969 listings. Lines that begin `##` are the transcribers' notes and are never quoted as 1969 text.

**Quotes are checked by a program.** `tools/check_quotes.py` finds every quoted code line and every linked line number in a post and compares them with the files at that commit. It reports a quote it cannot find, and a quote found on other lines than the link says. Every post passes before it is committed.

**Code lines.** A *code line* is a source line that is not blank and not only a comment (definition A in `tools/code_lines.py`). Counted over the whole program, Apollo 11 has 40,039 in Luminary 099 and 39,787 in Comanche 055. Studies that work routine by routine count *code lines inside routines* instead, 33,967 of Luminary 099's 40,039 (85%), and say so.

**Anything not from the code names its source.** The main ones are the *Apollo 11 Mission Report* (MSC-00171, 1969), the Apollo Lunar Surface Journal transcript, Don Eyles's "Tales from the Lunar Module Guidance Computer" (2004), the LUMINARY memos, and Daniel Rankin's 1972 MIT thesis. Each post's Sources list gives the links.

**Times.** Mission elapsed time (hours:minutes:seconds since launch) and US Eastern time, which was EDT in July 1969. Range zero, the launch clock's zero, was 13:32:00 GMT on 16 July 1969 (Mission Report), so MET 102:00:00 is 3:32:00 PM EDT on 20 July.

**Models are labeled as models.** The scheduler emulator and the landing replay are our models, not a run of the real program on an emulated AGC. Their numbers are model output, and their assumptions are listed on the [post 5](05-math-against-the-clock.md) and [post 6](06-program-alarm.md) pages.

**Words, not bytes.** The AGC's memory word was 15 bits plus a parity bit. Sizes in the series are given in words.

## Page for each post

| Post | Methods page |
|---|---|
| 1. [The Fourth Astronaut](../06-the-fourth-astronaut.md) | [Glossary, the flight in one table, "software engineering"](01-the-fourth-astronaut.md) |
| 2. [A Computer Inside the Computer](../09-computer-inside.md) | [The interpreter census and the savings model](02-computer-inside.md) |
| 3. [Travel tips! How to visit the Moon when your memory budget says no!](../08-many-tenants.md) | [The memory map and how tenants are counted](03-many-tenants.md) |
| 4. [Every Bit Had a Price](../15-every-bit-had-a-price.md) | [The "SCALED AT" count, the sine tables, the scale table](04-every-bit-had-a-price.md) |
| 5. [How Apollo 11's Computer Budgeted Its Time](../16-math-against-the-clock.md) | [Timing arithmetic, the checkpoint count, the emulator](05-math-against-the-clock.md) |
| 6. [Landing on the Moon during a Memory Flush](../04-program-alarm.md) | [The drain, the descent jobs, the landing replay](06-program-alarm.md) |
| 7. [Carry On](../12-carry-on.md) | [The alarm ladder and how much of the program is for failure](07-carry-on.md) |
| 8. [The Only Way Home](../13-the-only-way-home.md) | [LETABORT, the liftoff mass, the ascent radar](08-the-only-way-home.md) |
| 9. ["Never Would Happen"](../14-never-would-happen.md) | none yet |
| 10. [Two Spacecraft, One Program](../11-two-spacecraft-one-program.md) | [Twin layers, link lengths, renamed routines](10-two-spacecraft-one-program.md) |
| 11. [Frequent Flyers](../07-frequent-flyers.md) | [Reuse across missions, the Rankin check, reconstructions](11-frequent-flyers.md) |
| 12. [The People in the Code](../10-the-people-in-the-code.md) | none yet |
| 13. [The Bugs That Flew to the Moon](../17-the-bugs-that-flew.md) | [The bug catalogue and the viewer](13-the-bugs-that-flew.md) |
| 14. [Would Modern Tooling Have Helped the Apollo 11 Project?](../18-would-modern-tooling-have-helped.md) | [The three-checks study](13-the-bugs-that-flew.md#the-three-checks-study) |
| 15. [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](../19-would-we-build-it-differently.md) | [The fault sort](13-the-bugs-that-flew.md#the-fault-sort-post-15) |

## What we could not check

- No emulator run. There is no yaAGC emulator in this checkout, so nothing here comes from running the flown program. Where a post works a calculation by hand (the sine at 30 degrees in post 4), it says so.
- Transcription. The source is a volunteer transcription. Post 11's page describes the check against MIT's own 1972 counts and its limits.
- Hand readings. Some counts were sorted by hand (post 7's "what happens next", post 3's planned overlays). Each page says which.

## Tools

The scripts are in `tools/` in the repository; each page names the ones it used, and `blog/README.md` lists the rebuild commands.
