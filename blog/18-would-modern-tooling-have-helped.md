---
title: "Would Modern Tooling Have Helped the Apollo 11 Project?"
subtitle: "Three simple modern checks, run on the code that flew, catch the 4 known faults they were built around and none of the other 21, and leave 1,411 flags to settle."
---

<!--
DRAFT for gitgalaxy.io: series post 14, split from post 13 ("The Bugs That Flew to the Moon") on the owner's call,
2026-12-04, following the publisher review. Text reviewed by the seven-reviewer team as a section of post 13
(blog/reviews/post13-the-bugs-that-flew-2026-12-04/); this post's new framing paragraphs have not been reviewed yet.
Evidence: research/modern-checks/ (REGISTRATION.md 7a253dc, RESULTS.md, AMENDMENT-1.md, AMENDMENT-2.md,
sample-sort.md, amend2.json). Methods: blog/methods/13-the-bugs-that-flew.md, section "The three-checks study".
Credit rule: the faults are MIT's and its reviewers' findings from 1969; the checks and the counts are ours.
-->

> **Draft.** The answer key is MIT's own record of 25 faults in Apollo 11's lunar module program, written down in 1969 and fixed by Apollo 12. The checks were written down before we ran them, and two later corrections are dated and published.

## A bug a linter would flag

In the program that landed Apollo 11 sits the line `ZOOM = P40ZOOMA`, which gives one routine a second name. The computer was built to survive restarts by resuming its work from recorded checkpoints. A restart in the first 26 seconds of the landing burn would have resumed through that second name at the wrong code and left the engine at low thrust. TRW, a contractor hired to check MIT's work, flagged the line from a printed listing in April 1969. MIT logged it as anomaly report LNY-64, and the programmer Don Eyles wrote out a three-step recovery for the crew, one step of which took 16 keystrokes ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) tells the story).

A *linter* is a program that reads source code and flags patterns that are often mistakes, and an alias check of the kind we built flags that line on the first run, along with 56 others. That raises a fair question about the whole program. By our count, Apollo 11's lunar module flew with 25 faults that MIT's memos record and Apollo 12's program fixed. How many would simple automatic checks of today's kind have caught, and at what cost?

## Three checks, written down first

Modern teams run automatic checks over their code every time they build it. The checks run on the developers' machines, so they add nothing to the flight computer's load, and they would suit Apollo 11's hardware as well as any. We wrote down three such checks before running them on the program that flew:

- **Two names for one routine**, the pattern behind `ZOOM = P40ZOOMA`.
- **A cancel or a restart aimed at no scheduled task**, where `ZOOM` led.
- **Shared memory with two writers**, meaning two names for the same memory, each written by a different part of the program.

These are simple checks. Modern tools also include model checkers and timing analysis, which we did not try.

## What they caught

| Check | Flown faults it found | Flags raised |
|---|---|---|
| Two names for one routine | LNY-63 and LNY-64 | 57 |
| Cancel or restart aimed at no scheduled task | LNY-63, and LNY-64's restart entry | 22 |
| Shared memory with two writers | LNY-66 and LNY-74, two memory clashes | 1,332 |
| **All three** | **4 of 25** | **1,411** |

Each check found the faults it was built for, and the flags that pinpoint them are gone in Apollo 12's program. That is the easy half, since we designed the checks knowing those four bugs. The fair test is the other 21 faults in the flown code, and the checks found none of them. Most were mistakes of logic and timing, such as a display that overwrote another, a step left out, or a guard that asked the wrong question. Two were design choices. A text pattern cannot show any of those. Even one memory clash slipped through, Jack Garman's LNY-81, because it involved one name, `TANG`, written both by a radar routine and by the crew's keyboard.

## The work they make

The checks also create work. They raised 1,411 flags, and each needs a person to decide it. The memory flags are pairs of names, and they fall into 87 groups, so an engineer would face about 166 separate questions: 57 aliases, 22 task references and 87 memory groups. We read a random sample of 65 flags. One was a real hazard, the known `ZOOM` restart entry. Of 20 memory flags, 14 were harmless by design and 6 we could not settle from the code. Weighted across the checks, about seven flags in ten were harmless.

Most of that work comes from the memory check. With 2,048 words of erasable memory, MIT laid whole sections of memory over one another on purpose, because their owners never ran together ([Many Tenants](08-many-tenants.md) maps them). Whether two programs can run at the same time is written in mission plans and crew procedures, and the code does not say. Every rule we tried for thinning the flags automatically also threw out a real fault. Requiring two fully separate writers, for instance, dropped the clash behind LNY-74, because one file writes both of its names. A modern team would settle each group by hand and then write the answer into the code, overlay by overlay.

## The trade

On these three checks, the trade comes out like this. Four of the 25 flown faults would probably have been stopped before a listing was printed, at the price of about 166 questions for engineers who knew which programs could run together. The other 21 were found in 1969 by tests, simulators and outside reviewers.

## Can we trust the numbers?

- **The checks are ours and simple.** They read the source text; they do not run the program. A team with a model checker or timing analysis would aim at the logic and timing faults these missed, and we did not try those tools.
- **We knew four answers.** Two checks were designed around the `ZOOM` bugs and one around the two memory clashes, so those catches show only that the checks work. The 21 other faults are the fair test.
- **Two corrections came after the run**, both dated. Amendment 1 read each "catch" by hand and found that every catch among the 21 was a flag that only sat near a fault. It also credited the restart check with LNY-64's restart entry, which the registered rule scored as a miss because the entry sits outside the fault's listed lines. Amendment 2 fixed a gap in our scheduler list, which removed 5 false flags, grouped the memory flags, and recorded a memory clash the checks missed, Jack Garman's LNY-81. The registered numbers (1,416 flags) are kept alongside.
- **One person read the sample**, 65 flags, without blinding. Of the 20 memory flags read, 6 could not be settled from the code, and the sample cannot rule out that up to about 17% of memory flags, about 210 of 1,269, are real.
- **Some writes are invisible to the checks**, such as writes through index registers, subroutines or the crew's keyboard. Number scaling and overflow were not checked.

The [methods page](methods/13-the-bugs-that-flew.md#the-three-checks-study) gives the rules, both amendments, the counts, and links to every flag.

## Before publishing

- [ ] Owner: placement (drafted as post 14, after "The Bugs That Flew to the Moon").
- [x] 2026-12-04: light review of the new parts applied (blog/reviews/post14-would-modern-tooling-have-helped-2026-12-04/light-review.md): subtitle names the 4 as the designed-for faults; linter defined and scoped to our alias check; restart, TRW, Eyles and LNY labels introduced; 16 keystrokes as one of three steps; "by our count"; LNY-64 reading credit, LNY-81 miss and "about 210 of 1,269" disclosed.

## Sources

- How we measured: [methods for posts 13 and 14](methods/13-the-bugs-that-flew.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- The study, in this repo: [registration](../research/modern-checks/REGISTRATION.md) (committed before the run), [results](../research/modern-checks/RESULTS.md), [Amendment 1](../research/modern-checks/AMENDMENT-1.md), [Amendment 2](../research/modern-checks/AMENDMENT-2.md), [sample](../research/modern-checks/sample-sort.md); code `tools/modern_checks.py`, `tools/modern_checks_amend2.py`.
- The answer key: [catalogue-099-116.md](../research/fixes-after-apollo11/catalogue-099-116.md), from LUMINARY memos #87-#108 and MIT/IL Software Anomaly Reports (ibiblio).
- Virtual AGC, source code of Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- MIT/IL Software Anomaly Report LNY-64 (C. Schulenberg, 28 April 1969, citing TRW memo A-201 of 23 April 1969): <https://www.ibiblio.org/apollo/Documents/LNY-64.pdf>; LNY-81: <https://www.ibiblio.org/apollo/Documents/LNY-81.pdf>.
