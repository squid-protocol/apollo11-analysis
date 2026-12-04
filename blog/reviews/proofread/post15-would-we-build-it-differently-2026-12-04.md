# Would We Build It Differently Today?: proofread (2026-12-04)

File: `blog/19-would-we-build-it-differently.md`, at commit f7cdb0f. One pass, fresh reader. **No edits made**: this run was asked to list fixes, not apply them. 6 objective fixes, 12 judgment calls. The prose is clean and plain; most items are series consistency and one dropped word.

Checks (on the unedited file): `check_quotes.py` 3 quotes/blocks verified, 0 failed. `sentence_stats.py` 115 sentences, mean 15.1, median 14, >30 words 5%, max 37, grade 8.6, nom% 2.2, th/it 0.10, tells 0. Links: all 11 relative post links resolve, and each link text matches the target's front-matter title exactly (Program Alarm, The Fourth Astronaut, Two Thousand Words, Many Tenants, A Computer Inside the Computer, Two Spacecraft, One Program, Carry On, Every Bit Had a Price, Math Against the Clock, The Bugs That Flew to the Moon, Would Modern Tooling Have Helped the Apollo 11 Project?). `methods/13-the-bugs-that-flew.md#the-three-checks-study` resolves (heading "The three-checks study", L15). `methods/glossary.md` and `methods/index.md` exist. The four Virtual AGC line links point at commit b2608ca, Luminary099, and their quotes verify. Logical punctuation is followed throughout (L52 `"crash-only software",` is correct).

## Corrections to make (objective)

### Typos / missing words
1. L77: `Of the 25 faults in the flown program that Apollo 12's fixed,` -> `Of the 25 faults in the flown program that Apollo 12's program fixed,` (dropped noun; post 18 L21 has the same phrase as "Apollo 12's program fixed"). `that Apollo 12 fixed` also works.

### Punctuation
2. L77: `four belonged to the classes that simple automatic checks target, two names for one routine and clashes in shared memory.` The comma makes the appositive read as a three-item list (classes, two names, clashes). -> `four belonged to the classes that simple automatic checks target: two names for one routine, and clashes in shared memory.`

### Consistency
3. L67: the bullet head says `**Hand-placed decimal points.**`, but its body says "placed every binary point by hand" and the table (L96) says "Hand-placed binary points". -> `**Hand-placed binary points.**` (Post 15's own subtitle says "decimal point" loosely, but its body defines the binary point; within this post the two words now name one thing.)
4. L42: `also needed one of five scratch areas, called VAC areas.` is the definition of a series term, and *core set* in the sentence before is italicized. Post 8 (L115) italicizes *VAC areas* at its definition. -> `called *VAC areas*.`

### Term or acronym not introduced in this post
5. L75: `Few programmers today can read AGC assembly` is the only use of "AGC" in the body and it is never expanded here (the glossary has "AGC (Apollo Guidance Computer)"). -> `Few programmers today can read the assembly language of the Apollo Guidance Computer (AGC),` or simply `can read Apollo's assembly language`.
6. L79: `the review TRW did for MIT.` TRW appears nowhere else in this post; a reader who skipped post 13 does not know who TRW is. Post 13 (L53) introduces it as "TRW, a contractor hired to check MIT's work". -> `the review that TRW, a contractor, did of MIT's code.` (or `the outside review that the contractor TRW did for MIT.`)

## Left alone, for the owner (judgment)

- L30 vs L32-34, "tasks" means two things. L30 defines Apollo *tasks* (short, timer-started code) as distinct from *jobs*; two sentences later "then tasks in fixed priority order" and L34 "stops a lower-priority task" use the modern RTOS sense, which matches Apollo's *jobs*. A careful reader will stumble. Possible: L32 `then tasks in fixed priority order` -> `then the rest of the work in fixed priority order`; L34 `stops a lower-priority task` -> `stops lower-priority work`. Not done: it changes the author's wording in two places.
- L42 "Jobs that used the vector interpreter" uses the interpreter before L66 explains it (an imaginary vector machine). Post 9 is linked only at L66. Could add the link at L42 or write "the interpreter (see below)". Left: adding words.
- L46 "What is gone is the overlay bookkeeping": "overlay" is not defined in this post; L42 describes the practice ("took turns in the same words") without naming it. Possible: `What is gone is the bookkeeping of these overlays, data laid over other data.` Also a pseudo-cleft; a plain `The overlay bookkeeping is gone.` would do.
- L34 `Programmers relied on that, and worked around it.` The comma before a compound predicate is optional; the series usually omits it. Harmless; left.
- L38 `a failure Apollo's cooperative design could not have, priority inversion.` A colon (`could not have: priority inversion.`) is the series' usual tool for a closing appositive. Left: the comma is not wrong.
- L44 "safety-critical code" twice in one sentence (`Modern safety-critical code makes the same choice ... rules for safety-critical code`). Could cut the second: `Gerard Holzmann's "Power of Ten" rules, written at NASA's Jet Propulsion Laboratory, forbid ...`.
- L50 "Programs that mattered left checkpoints" is vague (which mattered?). Post 16 is the authority; maybe `The programs that had to survive a restart left checkpoints`. Left.
- L67 "Floating-point hardware, standardized as IEEE 754 in 1985": IEEE 754 standardized the number format and arithmetic, not the hardware. `Floating-point hardware, whose arithmetic was standardized as IEEE 754 in 1985,` is more exact; adds words.
- L71 "The two layers that survived hardware's arrival" — "layers" is unclear (the two things are fixed code and a shared operating system). `The two practices that survived ...` reads plainer.
- L89 table "No dynamic allocation after start-up" vs L44 "after initialization"; "startup" (closed) is the commoner American form. Trivial.
- L58 "commonest": "most common" is more usual American, but post 12's subtitle and body use "commonest", so it is series-consistent. Left.
- Slop cluster, L83-85: staged short lines ("Hardware ended that fight." / "The hard problems moved."), a triple anaphora ("still has to ... still has to ... still has to"), and a closing summary that restates the post. Three-plus tells in about 110 words. The take-home is real and the end of a post is where a summary belongs, so I would keep it; if anything goes, cut "Hardware ended that fight." (the next sentence carries it). Related pattern, not a cluster: most sections end on a short moral line (L32 "The idea held. Two things changed.", L38, L44, L52, L60). Each alone is fine.

## Reader test

1. Would a modern team build Apollo's software differently? Yes: L26 states the answer up front; the table (L87-98) gives it row by row.
2. Which 1960s practices still hold, and why? Yes: the scheduling, fixed-slots, checkpoints and load-shedding sections, each with the modern counterpart and reason.
3. What became obsolete, and what killed it? Yes: "What the hardware retired" (L62-69), plus "The stale part" for hand-kept restart tables (L54).
4. Would a modern programming language have prevented Apollo 11's bugs? Yes: L73-79, with the 4-of-25 figure.
5. If memory and speed are no longer the limits, what is? Partly. L85 names scheduling, recovery design, deciding what to drop and verification, but "Verification now costs more than computing" is asserted without a source or figure. No modern flight computer is named anywhere, so "millions of times more" (L24, L83) has nothing concrete behind it; the checklist (L104) already notes this. Reported, not added.

## Content notes (flagged, not changed)

- **Memory clashes: two or three?** L46 says the tooling study "found two flown faults that were clashes in shared memory", and L77 says four of the 25 "belonged to the classes" the checks target. Post 14's methods (methods/13, Amendment 2) record a third memory clash, LNY-81 (`TANG`), that the check missed. So at least five of the 25 belong to those classes; four were caught. Suggest L46 `found two flown faults` -> `caught two flown faults`, and L77 `four belonged to the classes` -> `four were caught by simple automatic checks aimed at two classes`, or similar. Owner to word.
- L46 "1,332 flags from a simple check": correct as the registered C3 count, but post 14 and its methods say those group into 87 name groups (about 166 questions across all checks). Quoting the raw 1,332 here alongside post 14's grouped figure may read as a different number. Consider "1,332 flagged pairs" or the grouped figure.
- L77 "Those are the classes a type system or a memory-safe language would also close." Memory safety stops out-of-bounds and use-after-free errors; it does not by itself stop two routines that are allowed to share an overlay from writing the same storage. A language with scoped, typed data would. Worth a reviewer's read; the claim may be broader than the evidence.
- L79 "NASA today runs an independent verification and validation program, the formal descendant of the review TRW did for MIT." The IV&V program dates from 1993 (post-Challenger recommendations); "formal descendant" of TRW's 1969 review is an interpretive link, not a documented lineage. Soften (`a formal version of the review ...`) or source it. Already partly covered by the checklist's "NASA IV&V program history".
- L71 "Flight-software teams today build missions on shared frameworks in much the same way." No source in the list (e.g. NASA's cFS or JPL's F Prime). Add one or keep it general.
- L44 "Apollo's long calculations capped their tries in the same spirit": no citation in this post; if it comes from post 16 or post 12, a link would carry it.
- L52 "Apollo's lunar module did that in 1969, during the landing, five times." Confirmed against Program Alarm (L43: five alarms, 1202, 1202, 1201, 1202, 1202, each a restart). The checklist item at L104 can be ticked on that basis.
- L54 "The throttle bug ..., LNY-64, is one such mistake." Confirmed: post 13 L51 shows the restart table rebooking `ZOOM`, an alias that ran only the last three instructions.
- Header comment (L14) says the fault classes come from "post 14's study"; that is file 18 (series post 14), consistent with Sources L111. No change.
- Not applied: the "Before publishing" line. When the fixes are made, add at the top of that list: `- [x] 2026-12-04 proofread (blog/reviews/proofread/post15-would-we-build-it-differently-2026-12-04.md): 6 corrections; dropped word at L77, list colon, binary point, VAC areas italic, AGC and TRW introduced.`
