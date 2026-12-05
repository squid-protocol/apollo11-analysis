# Series framing: the HN skeptic (2026-12-05)

Reviewed: blog/proof/01 to 15 at f795361 (branch integrate-2026-12-03), plus the mission contact sheet.

## 1. The top comment I'd write

> The primary-source work is real: line numbers, the anomaly reports matched to the flown lines, and a linter study that publishes its own 4-of-25 miss. Read two posts in a row, though, and you can see the template: open on a moment from the flight or a quoted line of code, recap the rope and the 2,048 words, go through the facts section by section, then end with a sentence handing off to the next title. Four posts start with Eagle coming down on 20 July, two start on the same `ZOOM = P40ZOOMA` line, and roughly ten end with "X is the next post". The best arguments (the alarms came from mixing a timetable with a priority scheduler; the code hands the hard calls back to the crew) are in the second-to-last section instead of the first paragraph. Good archive, weak essays.

## 2. Structural formula

**Openings (first sentence, shortened):**

| # | Type | First line |
|---|---|---|
| 01 | number + question | "…held its programs in 72 KB… Would you go to space armed with less than one emoji's worth of data?" |
| 02 | number, recap of 01 | "…had 36,864 words of program memory, woven into wire…" |
| 03 | analogy | "Here is a travel hack for the truly broke." |
| 04 | modern contrast, then a time-stamp in paragraph 4 | "Type the distance to the Moon into a laptop…" / "Shortly after 4 PM Eastern on 20 July 1969…" |
| 05 | time-stamp | "At 4:10 PM Eastern on 20 July 1969… 1202." |
| 06 | quote + time-stamp | "'Program Alarm,' Neil Armstrong said, flatly." / "It was 4:10 PM Eastern on 20 July 1969" |
| 07 | number / code line | "Eight tries." |
| 08 | dated scene | "On 18 July 1969… Safire" |
| 09 | anecdote | Hamilton's daughter at the simulator |
| 10 | dated scene | "On 20 July 1969, as Eagle came down…" |
| 11 | code artifact | CALCTFF "went to the Moon 16 times" |
| 12 | code artifact | "BURN, BABY, BURN" |
| 13 | code line + date | "Near line 600… `ZOOM = P40ZOOMA`… On 11 June 1969" |
| 14 | the same code line | "…sits the line `ZOOM = P40ZOOMA`" |
| 15 | dated scene | "In July 1997… Mars Pathfinder" |

Tally: 8 of 15 are anchored to a date or time (04, 05, 06, 08, 09, 10, 13, 15). Four of them sit at the descent (04, 05, 06, 10). There are 5 code-line openings, 1 quote, 1 analogy and 1 question. The worst collisions come in pairs: **05 opens on the 1202, ends on it ("about seven minutes before touchdown… kept steering"), and 06 opens on it again**. That is the same scene three times in about 7,000 words. **13 and 14 open on the same line of code.** Most openings also re-explain the rope or the 2,048 words (02, 03, 07, 08), and readers who binge the series will notice.

**Endings (last line of the body):**

| # | Type | Last line |
|---|---|---|
| 01 | baton | "…a third of the code was written for a computer that didn't exist." |
| 02 | baton | "Working memory was tighter still… shows how the programmers made it go round." |
| 03 | baton | "Memory was one budget. Precision was another, and Every Bit Had a Price follows the bits." |
| 04 | moral + baton | "Precision is… a budget you spend… Bits were one budget. The other was time, and Math Against the Clock follows the seconds." |
| 05 | callback | "…the computer dropped it and kept steering." |
| 06 | baton, then a list | "Carry On is about that decision…" then "Myths, checked" |
| 07 | baton | "…is the next post, The Only Way Home." |
| 08 | callback + baton | "Safire's statement stayed in the files." then hand-off |
| 09 | question + baton | "…would you have spent the memory on the check in 1968?" / "Part 4 reads the code as a record…" |
| 10 | summary + baton | "Frequent Flyers follows it back…" |
| 11 | summary + baton | "Next: … The People in the Code." |
| 12 | moral | "Open the listing and the people are still there." |
| 13 | flat stop | the bug-viewer link list |
| 14 | flat stop | caveats, then "The methods page gives the rules…" |
| 15 | callback | "Pathfinder's fix went up from JPL as a patch that changed one setting." |

Ten of 15 end on a hand-off to the next title. 02, 03 and 04 use one sentence template ("X was one budget; Y was another, and [Title] follows the Z"). That is the kind of structural formula that makes readers think a machine wrote it.

## 3. Thesis per post

| # | The argument it actually makes | Up front? Tested? Answered? |
|---|---|---|
| 01 | None. It's a tour of the machine plus the flight timeline. The title's claim (the computer as crew member) is never argued. | No / no / a pun ("its last act was to let go") |
| 02 | They traded about 20x speed for 9-31% of memory, and wrote slow code where time was cheap. | Yes / yes, as a labelled model / yes. The best-built post. |
| 03 | Sharing was safe because the mission was a fixed sequence of phases: the memory plan is the flight plan written in addresses. | Only in the last section / partly / yes |
| 04 | Precision is a budget you spend. | Last paragraph / the scale examples are a list / yes |
| 05 | A 4.3 s solve had to fit a 2 s beat. Real thesis: the alarms came from mixing a timetable with priority. | The setup is up front; the real thesis is in the second-to-last section / yes / yes |
| 06 | The overload came from an interface spec, the margin was thin, and the planned restarts carried it. | Yes / yes / yes. The narrative works. |
| 07 | For foreseen failures the default was "keep going", and no automatic answer cut a burning engine. | Yes / counted / yes. The middle is a five-rung catalogue. |
| 08 | After landing, the software's only answer to engine failure was to ask the crew. | Yes / yes / yes |
| 09 | Protection against crew error came only after the error happened, and in the end it came from people typing. | The best question is in the last line / yes / no, it's left to the reader |
| 10 | The two programs are one base with two mission layers on top. | Yes / heavily / yes, but it reads as a report |
| 11 | The software was built to be reused across flights, not for one flight. | Implied / numbers / yes |
| 12 | None. It's a list of four voices with a moral at the end. | — |
| 13 | They flew with a known-bugs list like every team, and one of the bugs struck. Why they chose to fly them sits in "Known, and left in". | Half / yes / no |
| 14 | Simple checks catch only what they were designed for (4 of 25, 1,411 flags). | Yes / yes, written down before the run / yes. HN will respect it. |
| 15 | The core design still stands, and the bottleneck moved to verification. | Yes, and the expectation is stated and tested / yes. The title asks a weaker question than the file name. |

## 4. The ending hooks

**Earned:**
- 06 to 07 ("that decision and the hundreds like it"): 07 really is about those decisions.
- 08 to 09 ("the programmers argued about how far the code should protect"): it names an actual argument, and 09 has it.
- 01's "computer that didn't exist" works as a tease.
- 08's Safire callback and 15's Pathfinder callback close the questions their posts opened.

**Hollow:**
- 02, 03 and 04 are the budget relay. The memory / bits / time triad is a real frame, but readers only meet it in the endings. It should be stated at the start of 02.
- 09's "Part 4 reads the code as a record" refers to a parts scheme the reader has never been shown. The drafts still say "Part N of 12" across 15 posts.
- 11's "the names, jokes and people" is a change of topic, not a question.
- The biggest promise the series never asks: **"The Fourth Astronaut."** Posts 07-09 answer it, and the answer is no. The computer carries on, then hands the engine, the abort and the judgement call back to the crew. That is the series' central question, and the series never asks it.

## 5. The journey image

Used as a recurring "you are here" badge, it would come across as a gimmick. Here is why. Map the posts onto the 12 phases. Posts 05, 06, 07, 13 and much of 08 all sit at phases 6-8 (descent and landing). Posts 02-04, 10-12, 14 and 15 have no phase at all (15 is on Mars). Six dots would pile up on one spot, and seven posts would have no dot.

It works under three conditions:
1. **It replaces the time-stamp opening.** Use it instead of the time-stamp sentence, not on top of it.
2. **It carries information.** Show the frame for the phase whose code the post reads, captioned with the running programs (P63/P64/P66, "CM alone in orbit"). This crowd likes P-numbers. A decorative rocket emoji would put them off.
3. **It is used only on the flight-bound arc** (05-09, 13). The other posts get a different marker: where the post sits in the code (interpreter, erasable, Executive, Pinball) or where it sits across missions (Apollo 8 to Skylab for 11).

Post 01 already contains the full 12-phase timeline. It could serve as the series map, with each later post linking back to its frame.

## 6. Top 5 fixes, ranked

1. **Give the series one question and ask it in 01.** "Everything had to be woven into rope months before the flight. What did MIT decide in advance, and what did it leave to the people on board?" That is the fourth-astronaut question, and 15 answers it. Each post's first 150 words should pose its own part of that question.
2. **Retire the relay ending.** End each post on its own answer, or on a real open question like 09's 1968 question. Move "Next: …" into a fixed nav footer. Remove the "one budget… another" template from 02-04.
3. **Vary openings by job, not by clock.** Allow at most three date openings. 05 should open on its own puzzle, the 4.3 s solve inside a 2 s beat, and leave the 1202 to 06. 14 should open on its result or on its written-down plan, not on ZOOM again. 10 should open on Pinball's 96.5% instead of Aldrin at the descent. Cut the rope and erasable-memory recaps from the openings; one cross-link is enough.
4. **Show the arcs.** Use four labelled parts, each opened by a two-sentence intro: Budgets (02-05: program memory, working memory, bits, time), Landing and failure (06-09), The code as a record (10-13, with 12 as a clearly labelled interlude), and Verdicts (14-15). Fix the "Part N of 12" stamps.
5. **Move each buried thesis to the top and make the lists serve it.** 03: "the memory plan is the flight plan". 05: "the alarms came from mixing two schedulers". 09: the 1968 question. 13: why fly known bugs. Retitle 15 to its real question, "Would we build it differently?" Move "For the curious" tables and catalogue sections (01's verb tables, 07's ladder examples, 11's percentages) below the argument or into appendices.
