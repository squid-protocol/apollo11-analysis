# Series framing, round 2: the HN skeptic (2026-12-05)

Reviewed: blog/proof/00 to 11, 13 to 15, then 16, at 54d45a3 (branch integrate-2026-12-03). Round 1: blog/reviews/series-framing-2026-12-05/hn-skeptic.md.

## 1. The HN top comment I'd write now

> Better than the version that went around last week. The relay endings are gone, there's a real series question, and 07 ("in 58 places it carried on, in 14 it asked the crew") and 14 (a linter study that publishes its 4-of-25 and its own amendments) are the best AGC writing I've seen since Shirriff's rope posts. But the fix has become a new template. Subtitle asks a question, the last paragraph says the subtitle back to you as a sentence ("That is how they flew to the Moon on a computer that could not move a decimal point"), then a footer asks the next subtitle. Read three posts in a row and you can hear it. Post 05 also explains interrupts to me with a doorbell.

## 2. The formula, recounted

**Openings (first prose sentence; the cartoon-still captions are counted separately):**

| # | Type | First line |
|---|---|---|
| 00 | meta | "This series started as a teardown." |
| 01 | number + question | "…held its programs in 72 KB…" / "less than one emoji's worth" |
| 02 | code artifact | "DELTIME is a short routine…" |
| 03 | analogy | "Here is a travel hack for the truly broke." |
| 04 | modern contrast | "Type the distance to the Moon into a laptop…" |
| 05 | code artifact | "The routine that aims the lunar module's burns… carries a stopwatch" |
| 06 | quote | "'Program Alarm,' Neil Armstrong said, flatly." |
| 07 | number | "Eight tries." |
| 08 | dated scene | "On 18 July 1969… Safire" |
| 09 | anecdote | Hamilton's daughter at the simulator |
| 10 | code artifact | "Both of Apollo 11's computers carried the same mistake." |
| 11 | code artifact | "Apollo 8's command module program kept a room for code it did not have." |
| 13 | code artifact + memo | "Due to some stupid coding…" / ZOOM = P40ZOOMA |
| 14 | number | "An engineer is handed 1,411 flags" |
| 15 | dated scene | "In July 1997… Mars Pathfinder" |
| 16 | code artifact | "…lists the code that lights the lunar module's engine as 'BURN, BABY, BURN'." |

Round 1: 8 date/time openings, 5 code-line openings. Now there are 2 dated prose openings (08, 15) and 6 code-artifact openings (02, 05, 10, 11, 13, 16). The clock moved into the captions instead of going away: 05 to 11 all open on a bracketed still carrying a mission time, and **05 and 06 open on the same caption word for word** ("Powered descent… 102:33:05, Sunday 20 July, 4:05 PM EDT… P63 braking, then P64 approach, then P66"). 05's caption is also wrong for its opening, which is Lambert rendezvous targeting, not descent. 13/14 are fixed: ZOOM is 14's second paragraph now, which is fine.

**Endings (last body line before the footer):**

| # | Last line | Type |
|---|---|---|
| 01 | "Part 3 comes back to how much of the flying it was trusted with…" | **defers its own subtitle** (old baton) |
| 02 | "That is why DELTIME changes language four times in 31 lines." | restate + callback |
| 03 | "…that ledger is how everything that changed in flight fit in 2,048 words." | restate |
| 04 | "Scaling by hand is a lost art." | restate ("That is how they flew…"), stacked after a moral |
| 05 | "They also decided, years in advance, which work a restart would drop." | restate ("…fit… because…") |
| 06 | "It kept flying." | callback + restate |
| 07 | "Whether that engine kept burning, the computer left to the crew." | restate ("So when something failed…"), earned |
| 08 | "Safire's statement stayed in the files." | answer + callback |
| 09 | "…would you have spent the memory on the check in 1968?" | open question, not answered |
| 10 | "…81% of the links are the same." | callback + answer |
| 11 | "Even the code that filled Apollo 8's empty room had been written for the lunar module first." | restate + callback |
| 13 | "…the radar that stole time in the descent, and the uplink in LNY-89." | flat; "why" half answered |
| 14 | "The other 21 were found in 1969 by tests, simulators and outside reviewers." | plain answer |
| 15 | "…went with the hardware that demanded them." | restates the series question |
| 16 | "…hoped three times that a call in the landing code was temporary, and it flew." | callback |

**Yes, the fix has become a formula.** 9 of 15 closing paragraphs begin by saying the subtitle back as a statement: 02 ("The Apollo programmers navigated by vectors on a computer that could not multiply them by…"), 03, 04 ("That is how…"), 05 ("…fit… because…"), 06, 07 ("So when…"), 08 ("Had the engine failed…"), 11 ("Little of Apollo 11's software was written for Apollo 11"), 15 ("When the hardware says no…"). 7 of 15 also call back to the opening artifact (02, 06, 08, 10, 11, 15, 16). The arc is now question, then vivid artifact, then evidence, then the subtitle restated, then a callback, then the footer question. Round 1 found ten baton endings; now there are nine restatements. The shape moved, the count didn't.

**Worst:** 04 ends three times: "Precision is… a budget you spend", then "That is how they flew to the Moon on a computer that could not move a decimal point", then "a lost art". 02 mirrors its subtitle clause for clause. 05's answer is a recap of section headings ("priced it… ran it a slice at a time… cut its tries… decided which work a restart would drop"). **Best:** 07, 08 and 14, which answer with a number or a fact instead of the question's own words. 09's open question is still the strongest ending in the series. Don't "fix" it into a restatement.

00 promises "Each post asks one question in its subtitle". The subtitles of 03 ("Learn how the travel-maxxers…"), 04 ("The lost art of…") and 05 are not questions, so each of those has a question bolted into its opening paragraph. 03 breaks its own hotel analogy to ask it.

## 3. Thesis per post

| # | Argument | Up front / answered |
|---|---|---|
| 01 | None. Still a field guide, and it hands its own question to Part 3. | asked / deferred |
| 02 | Twenty times slower for 9-31% of memory, paid only where time was cheap. | yes / yes |
| 03 | The memory plan is the flight plan written in addresses. | still in "The ledger", near the end / yes |
| 04 | Precision is a budget. | in the subtitle as "lost art"; the body is still a scale-example list / yes |
| 05 | The alarms came from mixing a timetable with priority. | **still second-to-last section**; the ending answers a weaker question (how it fit) |
| 06 | Interface flaw, thin margin, planned restarts carried it. | yes / yes |
| 07 | Keep going by default; the burning engine is the crew's. | yes / yes, the series' best |
| 08 | After landing, the software's answer to engine failure was to ask. | yes / yes |
| 09 | Protection came after the error, from people typing. | yes / left to the reader (good) |
| 10 | One base, two mission layers. | yes / yes; still reads as a report |
| 11 | Built for reuse, not for one flight. | yes / yes |
| 13 | Known faults were fenced in, not fixed. | half / "why" gets one paragraph |
| 14 | Simple checks catch what they were written for: 4 of 25, 1,411 flags. | yes / yes |
| 15 | The core stands; the bottleneck moved to checking. | yes / yes, but three questions (title, subtitle, "build it differently?") |
| 16 | None. A list of four voices. | — |

## 4. Do 00, 15 and the epilogue deliver the series question?

Half. 00 states three threads: what stayed and what went, what the machine was trusted to decide, and the people. 15 closes the first thread, but its last paragraph repeats 00's third paragraph almost list for list (rank the work, time budgets, plan what to drop, checkpoints; hand-placed decimal points and overlays gone). The answer is given before the evidence and then repeated after it. That's a summary sandwich, not an argument earned. The second thread, the fourth-astronaut question that 00 says "runs through the middle", is answered in 07 to 09, and 15 never comes back to it. 15's "Safe mode" bullet is the obvious hook: Apollo chose "carry on" where robots now choose "stop and wait". The epilogue doesn't touch the series question at all. It has one: comments weren't in the rope, so the margin was the only place on board with no budget, and that's where the people went. Say that and 16 earns its place.

## 5. Tells introduced by the rewrites

- **05, the gloss per concept.** "the way a doorbell interrupts whoever is home"; "like a meeting chair who cuts a speaker off mid-sentence"; "the way a caller hangs up after so many rings"; "like a restaurant that stops taking names"; "like the save points in a video game". That's five similes in one post, each in the same paragraph shape: a modern X does Y, [simile], then "Apollo 11's computer did Z". *Name:* explain-everything filler, plus a repeated paragraph template. Readers who know what a preemptive kernel is will feel talked down to. *Plainer:* keep one, the 503, because it carries the argument about a fixed pool. Cut the rest to definitions: "An interrupt stops the running code, runs a short handler, and returns."
- **05:** "Anyone who has kept a busy website running knows the shape of the problem." *Name:* reader-flattering bridge. *Plainer:* delete it; the stopwatch already poses the problem.
- **02:** "It reads like a survival story. Drop a skilled programmer in the wilderness with a knife and some string…" and "did something that sounds like a joke." *Name:* announced framing. *Plainer:* "So they built the tools themselves. The biggest was a second computer."
- **14 / 15:** "That raises a fair question…" / "That raises the question this series ends on." *Name:* signposted question, used twice. *Plainer:* just ask it.
- **01, 10, 11:** "This post is a field guide…", "This post follows the shared mistake down…", "This post traces every routine…". *Name:* the essay describing itself. *Plainer:* cut the sentence and start the next section.
- **Repeated phrases:** "lost art" (04 subtitle, 04 close, 15 close); "code that had to work" (00, then 16 three times); 00's "no instruction for multiplying two vectors, and navigating to the Moon is mostly vector arithmetic" appears again in 02, word for word, despite the "one home per fact" rule.

## 6. Top 5 fixes, ranked

1. **Break the restatement close.** In at least half the posts, end on the strongest number or fact, the way 07, 08 and 14 do, and never repeat the subtitle's own words. Cut 04 to one ending. 05 should close on its real thesis (the timetable-plus-priority mix caused the alarms) rather than a recap.
2. **Close the fourth-astronaut thread in 15** with two or three sentences contrasting Apollo's "carry on, ask the crew" with modern safe mode. Fix 01's "Part 3 comes back to…" so 01 answers its own subtitle, or drop that clause from the subtitle.
3. **Cut 05's similes to one** and remove the "modern X / Apollo Z" paragraph template from at least three sections.
4. **Make the stills earn their place:** a different caption for 05 (rendezvous targeting, or none), so 05 and 06 don't open on the same 4:05 PM block. Consider dropping the captions from 10 and 11, where the cartoon carries no argument.
5. **Give the epilogue an argument** (the margin was the only part of the program with no budget) and make 00's convention true: either turn the subtitles of 03, 04 and 05 into questions, or stop promising "each post asks one question in its subtitle".
