# Series frame (trial, 2026-12-05)

Owner direction 2026-12-05, after the series-framing review (blog/reviews/series-framing-2026-12-05/): the series needs one central question, stated in a new post 00, with every post answering a piece of it. Branch `series-frame-trial`; `integrate-2026-12-03` is untouched so the two can be compared.

## The series question

**What can the code that flew Apollo 11 teach us about building software when the hardware says no?**

The owner's theme, in his words: the engineers worked with hardware as the limiter; we later solved those problems by improving the hardware, but the methods are still the same today when those bottlenecks appear. Some are not: fixed-point calculation is a lost art, and humanity moved on from it. They had no libraries. Their ideas are mostly the same as ours; we haven't built new languages that make all that disappear. And the code shows how humans work.

Three threads run under the question. Every post serves at least one, and its ending says which answer it found:

1. **The limit and the workaround.** What did the hardware refuse them, what did they build instead, and is that answer still ours today or a lost art? (Mostly Parts 1, 2 and 5.)
2. **The fourth astronaut.** What did the computer decide on its own, and what did it hand back to people (the crew, or the controllers in Houston)? (Mostly Parts 2 and 3; post 01 poses it.)
3. **The people.** What does the code record about how it was built and who built it? (Mostly Part 4.)

## Parts (five, same file order; no merges in this trial)

| Part | Posts | Part question |
|---|---|---|
| 1. The machine | 01-04 | What did the hardware leave them, and how did they make it enough? |
| 2. The landing | 05-06 | What did the computer do when there was more work than time? |
| 3. Failure | 07-09 | What did the computer decide, and what did it leave to people? |
| 4. The code as a record | 10, 11, 13 | What does the code say about how it was built, and by whom? |
| 5. Judged today | 14-15 | Which of their methods are still ours? |
| Epilogue | 12 | What did the programmers leave of themselves? (moved to the end 2026-12-05, owner OK) |

Drop "Part N of 12" from the draft notes at the top of each post (the series has 16 posts now, counting 00); write "Post N" if a number is needed.

## Rules for every post

- **Subtitle (dek) = the post's question,** as a question, from the table below (light rewording is fine; the meaning stays).
- **Opening:** sets up that question with a scene, an object, a line of code or a person. **Never a clock or date in the first paragraph.** The "you are here" still (flight posts only) carries the mission time and Eastern time, so the prose does not need them.
- **Ending:** the last paragraph answers the post's question plainly, in a line that echoes the opening where it can. No closing morals, no "lesson", no "not X but Y". Then a navigation footer, exactly this shape, after a horizontal rule:

  ```
  ---

  **Next:** [Title of next post](NN-file.md). One sentence: the next post's question.
  ```
  Post 15's footer points back to [the series introduction](00-introduction.md) instead. The old "X was one budget; Y was another, and [Title] follows the Z" hand-offs go.
- **One home per fact.** A fact told in full in its home post gets one clause and a link elsewhere:

  | Fact | Home |
  |---|---|
  | rope memory, woven, 36,864 words / 72 KB, unchangeable in flight | 01 |
  | the interpreter | 02 |
  | 2,048 words of erasable memory, shared words | 03 |
  | fixed point, scaling by hand | 04 |
  | Executive, Waitlist, the two-second beat, restarts and checkpoints | 05 |
  | the 1201/1202 alarms, their cause (the rendezvous radar), Go/no-go | 06 |
  | the abort ladder, alarm responses, the burning-engine rule | 07 |
  | Hamilton, Lauren, P01 | 09 |
  | ZOOM = P40ZOOMA and the faults that flew | 13 |
  | the tooling study's numbers | 14 |
  | Mars Pathfinder | 15 |
- **List posts become arguments:** state the thesis near the top, use the catalogue sections as evidence for it, and move method/counting detail behind a short "How we counted" section near the end or onto the methods page.
- **Readers have never programmed.** A modern comparison (web server, JavaScript, Python) gets one plain-words gloss, or is replaced by an everyday one; keep the owner's modern framing in 05.
- **Keep every fact, number, code quote and citation as it is.** Quotes stay verbatim; `python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/<post>.md` must pass. Prefer cutting to adding. House style: American spelling, no colon setups, no "not X but Y", no pseudo-clefts, no closing morals, times in US Eastern.

## Post by post

Stills are in `blog/img/stills/` (from `tools/mission_gif.py . --stills`). Place a still directly under the front matter / draft note, before the first paragraph, as `![alt text](img/stills/phase-NN.png)` with alt text that says the phase, the mission and Eastern times and what each computer ran (read them off the image).

| # | File | Question (dek) | Opening | Still | Ending answers with |
|---|---|---|---|---|---|
| 00 | 00-introduction.md | the series question | the teardown | none (whole film in 01) | the map of the series |
| 01 | 06-the-fourth-astronaut.md | What was this computer, how did the crew talk to it, and how much of the flying was it trusted with? | keep (72 KB, emoji) | full film stays in section 7; no header still | keep "let go"; add one line that the trust question returns in Part 3 |
| 02 | 09-computer-inside.md | How do you navigate by vectors on a computer that cannot multiply them? | NEW: not the rope (01 owns it); an artifact such as DELTIME switching language four times in 31 lines | none | they built a second computer in software and paid in time |
| 03 | 08-many-tenants.md | How did everything that changed in flight fit in 2,048 words? | keep (hotel) | none | the margin ledger |
| 04 | 15-every-bit-had-a-price.md | How do you fly to the Moon on a computer that cannot move a decimal point? | keep (laptop); cut the 20 July clock line | none | the answer; cut the closing moral; note it is the one method in the series that is truly gone |
| 05 | 16-math-against-the-clock.md | How do you fit a four-second calculation into a computer that must steer every two seconds? | NEW: Lambert's stopwatch (not the 1202, which 06 owns) | phase-06.png (descent, before the alarm) | price, slice, cap, and plan what to drop; do NOT end on the 1202 |
| 06 | 04-program-alarm.md | Why did the computer raise five alarms, and why did it keep flying? | keep Armstrong; cut the clock sentence | phase-06-alarm.png | move "Myths, checked" above "Afterward"; end on the answer |
| 07 | 12-carry-on.md | When something failed, what had the computer been told to do, and what did it leave to the crew? | keep "Eight tries" or the burning engine | phase-07.png | the engine belongs to the crew |
| 08 | 13-the-only-way-home.md | If the one engine off the Moon failed, what could the computer do? | keep Safire (it is a story opening; the date may stay in the second sentence) | phase-08.png | keep "Safire's statement stayed in the files." |
| 09 | 14-never-would-happen.md | Should code protect astronauts from their own mistakes? | keep Hamilton/Lauren | none (Apollo 8; re-captioned still owed) | keep the question to the reader; replace "Part 4 reads..." with the footer |
| 10 | 11-two-spacecraft-one-program.md | Apollo 11 flew two programs. How much of them was one? | NEW: the shared out-of-date comment "SEVEN SETS OF ELEVEN REGISTERS EACH" (publisher's draft in the review) | phase-05.png (undocking) | one base, two mission layers; not a recap |
| 11 | 07-frequent-flyers.md | How much of Apollo 11's software was written for Apollo 11? | NEW: Apollo 8's empty room for P32-P33 (publisher's draft) | none (mission strip owed) | recycling was the plan; CALCTFF coda |
| 12 | 10-the-people-in-the-code.md | What did the programmers leave of themselves in code that had to work? | keep BURN, BABY, BURN (12 owns it; 13 stops opening there) | none | cut "Why it matters" moral; end on a person |
| 13 | 17-the-bugs-that-flew.md | Which known faults flew to the Moon, and why were they allowed to? | NEW: Eyles's "stupid coding" memo, a confession | none | end on "Each fault was fenced in..."; the viewer list moves above it |
| 14 | 18-would-modern-tooling-have-helped.md | Would today's automatic checks have caught them, and at what cost? | NEW: not ZOOM (13 owns it); an engineer facing 1,411 flags | none | end on "The trade"; caveats move above it |
| 15 | 19-would-we-build-it-differently.md | Which of their methods are still ours, and which are gone? | keep Pathfinder | none | the series answer, plainly, as a callback to 00 (not a moral) |

## Owner calls left open by this trial

- Fold 14 into 15 (publisher): owner said not yet (2026-12-05). Post 12 moved to the end as the epilogue (done).
- Don Eyles as the series' guide (general reader): owner said not now (2026-12-05).
- The owner's friend (a former NASA engineer, now leading instrument design) as an aside in 00: an EDITOR note marks the spot.
- Mission strip (post 11) and Apollo 8 still (post 09): made 2026-12-05, `tools/mission_gif.py . --stills`.

## Round 2 (2026-12-05, after the merge into integrate-2026-12-03)

Reviews: blog/reviews/series-framing-2026-12-05-round2/ (general reader, publisher, HN skeptic). All three found the
same new formula: each question met about four times (previous footer, dek, body, ending) and nine endings restating
their dek. Applied:

- Footers keep the link and add a one-line teaser that does not copy the next dek (pandoc hard break; fixes "?." / "!.").
- Endings stop restating the question: 02 ends on DELTIME's price, 03 on the margin ledger, 04 on the owner's
  "Precision..." line (the "retired for good" line that contradicted 15 is cut), 05 on the drop plan, 07 and 11 lose
  their restating first sentences; 01 answers its own question in its last paragraph instead of handing it to Part 3.
- 15 closes the trust thread (safe mode is the one choice that turned around) and no longer calls itself "the question
  this series ends on"; 16 gains the no-budget margin (comments never went into the rope).
- One home per fact: PCR 848 told in 06 (13 links, 15 drops "three days after"); Hamilton's death in 01 only; 00's
  vector sentence shortened (02 owns it).
- 05: similes cut to the doorbell and the restaurant (the meeting chair, parcel, caller and save points went);
  "Anyone who has kept a busy website running" cut; own still (phase 9, P34).
- Still fix: phase-06-alarm.png is stamped at the first 1202 (102:38:22, 4:10 PM EDT), not ignition.
- 06: "a radar with nothing to do" -> the counters of a radar with no part in the descent (Eyles: the drain ran
  whether or not the radar was powered).

Not done (owner calls): series-question wording ("teach us" invites a lesson; publisher offers "What did the hardware
refuse Apollo 11's programmers, and what did they do instead?"); statement deks of 03, 04, 05 (owner's; 00 now says
"takes up one question" instead of promising a question subtitle); "For the curious" folds for the counting sections.

## Three tracks (owner, 2026-12-05, evening)

The owner: "we have really done software archaeology and project history and have more than 1 guiding question."
The single series question is retired. Three tracks, each with its own question, then a closing pair:

| Track | Question | Posts (proof numbers) |
|---|---|---|
| The machine | What did the hardware refuse the programmers, and what did they build instead? | 01-05 |
| The flight | What was the computer trusted to decide, and what did it hand back to people? | 06-09 |
| The record | What does the code itself say about how it was made, reused, fixed and signed? | 10 The Bugs That Flew (leads, owner's choice), 11 Two Spacecraft, 12 Frequent Flyers, 13 The People in the Code |
| Judged today | Which of their methods are still ours? | 14 Tooling, 15 Architecture (ends the series, back to the start) |

Each post carries a track kicker ("The record · 1 of 4"). Openings and closings were reworked per track for variety
(no two openings in a track share a device; at most one question opening and one question ending per track; the first
post of a track introduces it, the last lands its question once; footers tease with a concrete hook).
