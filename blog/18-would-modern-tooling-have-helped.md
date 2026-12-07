---
title: "Would Modern Tooling Have Helped the Apollo 11 Project?"
subtitle: "Would today's automatic checks have caught the faults that flew, and at what cost?"
---

<!--
DRAFT for gitgalaxy.io: series post 14, split from post 13 ("The Bugs That Flew to the Moon") on the owner's call,
2026-12-04, following the publisher review. Text reviewed by the seven-reviewer team as a section of post 13
(blog/reviews/post13-the-bugs-that-flew-2026-12-04/); this post's new framing paragraphs have not been reviewed yet.
Evidence: research/modern-checks/ (REGISTRATION.md 7a253dc, RESULTS.md, AMENDMENT-1.md, AMENDMENT-2.md,
sample-sort.md, amend2.json). Methods: blog/methods/13-the-bugs-that-flew.md, section "The three-checks study".
Credit rule: the faults are MIT's and its reviewers' findings from 1969; the checks and the counts are ours.
-->

<p class="track">Judged today · 1 of 2</p>

> **Draft.** The answer key is our count, from MIT's 1969 records, of 25 faults in Apollo 11's lunar module program that Apollo 12's program had fixed. The checks were written down before we ran them, and two later corrections are dated and published.

## 1,411 flags

An engineer is handed 1,411 flags to review, raised by automatic checks run over the program that landed Apollo 11. A *linter* is a program that reads source code and flags patterns that are often mistakes, and the 1,411 flags come from three simple checks of that kind. Each flag points at code that might be a mistake, and each needs a person to decide it. A few of them mark faults that really flew to the Moon; most are false positives. In a sample we read, about seven in ten were harmless, nearly all the rest could not be settled from the code, and only one was a real hazard. Telling them apart is the engineer's job.

The answer key is the 25 faults told in [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md). By our count from MIT's memos, anomaly reports and change requests, Apollo 11's lunar module flew with 25 faults that Apollo 12's program had fixed.[^when]

[^when]: Most were known before launch, and at least three were reported during or after the flight.

## Three checks, written down first

Modern teams run automatic checks over their code every time they build it. The checks run on the developers' machines and add nothing to the flight computer's load, so Apollo 11's tiny hardware is no obstacle. We wrote down three such checks before running them on the program that flew:

- **Two names for one routine**, an alias check. It flags `ZOOM = P40ZOOMA`, a real fault, on its first run, along with 56 others; every one of those we read was harmless.
- **A cancel or a restart aimed at no scheduled task**, the other half of the `ZOOM` faults. Aiming at nothing is how they went wrong: the restart booked a name that skipped the throttle-up, and the cancel asked for a task that was never booked.
- **Shared memory with two writers**, meaning two names for the same memory, each written by a different part of the program. That is common in languages where memory is managed by hand.

## What they caught

MIT numbered its anomaly reports for this program, LNY-58 to LNY-92, and most of the faults go by those numbers.

| Check | Flown faults it found | Flags raised |
|---|---|---|
| Two names for one routine | LNY-63 and LNY-64, the `ZOOM` faults | 57 |
| Cancel or restart aimed at no scheduled task | LNY-63, and LNY-64's restart entry | 22 |
| Shared memory with two writers | LNY-66 and LNY-74, two memory clashes | 1,332 |
| **All three** | **4 of 25** | **1,411** |

Each check found the faults it was built for. That is the easy half, since we designed the checks knowing those four bugs. The fairer test is the other 21 faults in the flown code, and the checks found none of them. Most were mistakes of logic and timing, such as a display that overwrote another, a step left out, or a guard that asked the wrong question. Two were design choices. A text pattern cannot show any of those. Even one memory clash slipped through: a single name, `TANG`, written both by a radar routine and by the crew's keyboard.

## The work they make

Grouped, the 1,411 flags come down to about 166 separate questions for an engineer. We read a random sample of 65 flags, and only one was a real hazard, the known `ZOOM` restart entry.

Most of that work comes from the memory check. With 2,048 words of erasable memory, MIT laid whole sections of memory over one another on purpose, because their owners never ran together ([Travel tips!](08-many-tenants.md) maps them). Whether two programs can run at the same time is written in mission plans and crew procedures, and the code does not say. Every rule we tried for thinning the flags automatically also threw out a real fault. Requiring two fully separate writers, for instance, dropped the clash behind LNY-74, because one file writes both of its names. A modern team would settle each group by hand and then write the answer into the code, exception by exception.

This is the trouble with legacy languages: they have few of the built-in tools that modern languages come with. The engineers had a map of who used which memory, but it was recorded in memos and in minds, not in the code.

<details class="method">
<summary>How we checked: can we trust the numbers?</summary>

- **The checks are ours and simple.** They read the source text; they do not run the program. Model checkers and timing analysis, which aim at the faults these missed, were not tried. Writes through index registers, subroutines or the crew's keyboard are invisible to them, and number scaling was not checked.
- **We knew four answers.** Three checks were designed around the `ZOOM` bugs and the two memory clashes, so only the 21 other faults are a fair test.
- **The rules were written down first.** Before running anything we committed the checks and their scoring (a *registration*), so they could not be tuned to the answer. Later changes are dated *amendments* beside the original. Amendment 1 read each "catch" by hand: every flag scored as catching one of the 21 sat near the fault without pointing at it, so the fair test scores zero. Amendment 2 fixed a gap in the scheduler list (5 fewer flags) and grouped the memory flags; the registered numbers (1,416 flags) are kept alongside.
- **One person read the sample**, 65 flags, without blinding: the reader knew what the study was testing, which can tilt close calls. About seven in ten were harmless, and the sample cannot rule out that up to about 17% of the memory flags, roughly 210, are real.

</details>

The [methods page](methods/13-the-bugs-that-flew.md#the-three-checks-study) gives the rules, both amendments, the counts, and links to every flag.

## The trade

Of the 21 faults the checks were not built around, they caught none. The four they were built for would probably have been stopped before a listing was printed, at the price of about 166 questions for engineers who knew which programs could run together. Broader tools reach further, and the next post sorts all 25 faults by the cheapest modern technique that could have caught each.

In 1969 the 21 were found by tests, simulators, outside reviewers and the flight itself. So was the `ZOOM` line, in a memo TRW's engineers sent MIT in April 1969 after reading a printed listing.

---

**Next:** [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md)

## Before publishing

- [x] 2026-12-06 last line (owner: "Please do", after the openings-and-closings review): the pointer to the next post moved up, so the post ends on TRW's engineers reading a printed listing (same sentences, reordered).
- [x] 2026-12-06 owner's proof notes: linter definition moved into the opening paragraph ("most are false positives", "only one"); the alias bullet cut to real against harmless (worded as "every one of those we read was harmless": 20 of the other 53 unconfirmed flags were read, sample-sort.md, not all 56); "common in languages where memory is managed by hand"; "gone in Apollo 12's program" cut; "fairer test"; "exception by exception"; new paragraph on legacy languages (the memory map lived in memos and minds), placed at the end of "The work they make" above the fold; the figure (img/18-checks-trade.svg, file kept) and the Next teaser line cut.
- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the "last two posts" signpost, the "These are simple checks" paragraph (the fold and "The trade" say it) and the recap of the opening at the head of "The work they make"; nothing folded.
- [ ] Owner: placement (drafted as post 14, after "The Bugs That Flew to the Moon").
- [x] 2026-12-04: light review of the new parts applied (blog/reviews/post14-would-modern-tooling-have-helped-2026-12-04/light-review.md): subtitle names the 4 as the designed-for faults; linter defined and scoped to our alias check; restart, TRW, Eyles and LNY labels introduced; 16 keystrokes as one of three steps; "by our count"; LNY-64 reading credit, LNY-81 miss and "about 210 of 1,269" disclosed.
- [x] 2026-12-05 owner review notes: trust fold thinned (LNY-64 credit, LNY-81/Garman, the 57/22/87 split, the 210 derivation cut; the invisible-writes caveat kept as one sentence).
- [x] 2026-12-05 series frame (blog/outlines/series-frame-2026-12-05.md): subtitle is now the post's question; new opening on an engineer facing the 1,411 flags (publisher's arc), with ZOOM cut to one clause and a link to post 13, its home (the 26-second window, TRW's April 1969 listing read, LNY-64 and Eyles's 16-keystroke recovery are told there); "Can we trust the numbers?" and the methods-page line moved above "The trade", which now ends the post; Next footer to post 15. New opening not yet reviewed.
- [x] 2026-12-05 three-track pass: opening no longer ends on a question or re-asks the dek; a short paragraph introduces the closing pair (the code set beside today's practice); the faults are named as the 25 in The Bugs That Flew to the Moon, with the link, for readers arriving from The People in the Code; closing now ends on TRW's April 1969 listing read (told in post 13); teaser for post 15 rewritten around Pathfinder and the rope.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: the 25 defined per the series rule (our count from MIT's records, fixed by Apollo 12, four found during or after the flight; draft box no longer says "MIT's own record"); opening and "The work they make" say what the other three in ten were (mostly undecided, one real hazard; AMENDMENT-2 section 4); LNY, the alias check and Garman glossed at first use; 1,269 explained as 1,332 less the 63 flags at known faults (RESULTS.md); "Until now the series..." signpost and "On these three checks, the trade comes out like this." cut; "The trade" leads with 0 of 21 and points to 15's fault sort; "found by tests, simulators and outside reviewers" now includes the flight itself (LNY-89 was seen on Apollo 11); "Can we trust the numbers?" heading merged into the fold title; footer no longer gives away 15's rope ending (now a middle hook: Power of 10 and the fault sort); "where ZOOM led" and the Amendment 1 sentence rewritten. Rejected: none. Not done: a scale for the 166 questions (no source; the post gives it as a count of questions).
- [x] 2026-12-05 figure added: img/18-checks-trade.svg (the checking work, 1,411 flags to 166 questions to 1 real hazard in 65 read, beside the 25 flown faults with the 4 designed-for catches).
- [x] 2026-12-05 text-dump pass: answer-key paragraph trimmed (ZOOM demonstration moved under the alias check, LNY numbering above the table, "during or after the flight" to a footnote); "The work they make" cut to three ideas with its arithmetic in the fold; fold amendments split one per bullet; LNY-81/Garman moved into the fold; the forward pointer now ends "The trade".
- [x] 2026-12-05 technical folds: the trust fold relabelled "How we checked"; registration, amendments and blinding each explained in one plain clause; Sources: "in this repo" now "The study's own files", methods link labelled by post title.

## Sources

- How we measured: [methods for The Bugs That Flew and this post](methods/13-the-bugs-that-flew.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- The study's own files: [registration](../research/modern-checks/REGISTRATION.md) (committed before the run), [results](../research/modern-checks/RESULTS.md), [Amendment 1](../research/modern-checks/AMENDMENT-1.md), [Amendment 2](../research/modern-checks/AMENDMENT-2.md), [sample](../research/modern-checks/sample-sort.md); code `tools/modern_checks.py`, `tools/modern_checks_amend2.py`.
- The answer key: [catalogue-099-116.md](../research/fixes-after-apollo11/catalogue-099-116.md), from LUMINARY memos #87-#108 and MIT/IL Software Anomaly Reports (ibiblio).
- Virtual AGC, source code of Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- MIT/IL Software Anomaly Report LNY-64 (C. Schulenberg, 28 April 1969, citing TRW memo A-201 of 23 April 1969): <https://www.ibiblio.org/apollo/Documents/LNY-64.pdf>; LNY-81: <https://www.ibiblio.org/apollo/Documents/LNY-81.pdf>.
