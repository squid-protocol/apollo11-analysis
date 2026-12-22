# Landing on the Moon during a Memory Flush: proofread (2026-12-22)

Draft `blog/04-program-alarm.md` at f675d22, review-only. Line numbers are that file's.

## Objective fixes

1. **45** (new) Missing preposition. "more work waiting than it had slots to keep it" -> "more work waiting than it had slots to keep it in".
2. **49** (new) The post's own list includes a 1201. "to keep going through 1202 overloads" -> "to keep going through overloads like these".
3. **49** (new) "Whether one should call off the landing": "one" reads first as "a person". -> "Whether an alarm should call off the landing was left to the people in Houston."
4. **159** (old) "With the stubs and the display gone, the load fell below the drain." This compares the wrong two things: the load is about 87% and the drain about 13%. The margin section (98) says load plus drain was then about level with the time available. -> "With the stubs and the display gone, the work fit again."
5. **284** (new) "was half a breath away from shouting" disagrees with 47 and the rest of the post: the computer did raise the alarm and restart, five times. -> "their computer was in effect shouting" (the previous wording), or "their computer shouted, five times,".
6. **165** (new) "about 7,400 feet up" is Eyles's figure and is unmarked. The note at 33 covers only event times, and the Mission Report's text gives 7,129 feet for high gate. -> "about 7,400 feet up (Eyles)".

## Judgment calls (owner)

- **Title.** "Memory flush" is never used in the body. The nearest text is Eyles's "flushed the Executive queue" (175) and "cleared its queue of jobs" (47). Using "flushed" at 47 ("Each time it flushed its queue of jobs") would explain the title in the opening.
- **Subtitle.** "Memory overflow" is right for the job slots, but the post's explanation is a shortage of time that then filled the slots. Fine as a joke; line 45 is where a reader learns what overflowed.
- **45** "slots" twice in the paragraph, and "During lunar descent" lacks an article ("During the descent" is plainer).
- **286** "they planned for the day it reached them": "it" is the hardware and "them" the limits, so the reader has to work it out. Suggest "they planned for the day the work reached them". "Limits" comes three times in two sentences.
- **284** "10%" is Eyles's margin with the display up, before the radar's 13%; the margin after the drain was nothing. The reader has just learned that, so "A 10% safety margin, during a landing!?" understates it. "Safety margin" is also new here; the post says "margin" or "spare" everywhere else.
- **Unexplained terms a non-programmer meets.** "LGC" in Eyles's quote (100) is never expanded (lunar module guidance computer). "Executive" (39, 175) is never said to be the job scheduler. "Core set" and "VAC area" (132) are used in a fold before 223-229 explains them. "Grumman" (90) is not identified as the lunar module's builder. Each needs a few words once; the post is meant to stand alone.
- **187** "Switching the autopilot to attitude hold, Eyles writes, was 'easing the computational burden'": the quoted participle fits badly. "eased the load (Eyles)" reads better, if the quotation can go.

No cluster of AI-writing tells. The first-person voice, "That is intense" and "!?" left alone.

## Reader test

1. What is a 1202? Answered (39, 45), and against 1201 at 175 and 227.
2. What caused it? Answered (60-64, 98-104).
3. Why did they keep going, and who decided? Answered (155-157).
4. Why did the alarms stop? Answered (187).
5. What is the "memory flush" in the title? **Not answered by name**; see the title note.

## Content notes (flagged, not changed)

- **45** says the counters and the document flaw "filled all the slots". The counters stole time; unfinished navigation passes filled the slots (102-104). The flaw is also the cause of the counting, not a second thing beside it, and the display that tipped the balance is missing. Suggest: "During the descent, the counters of a radar with no part in it were stealing the computer's time, because of a flaw in an interface document, and unfinished work filled the slots."
- **49** is supported by Mission Report §13.1: it had been decided before flight that "bailout-type alarms" would not prevent continuing the flight.
- **246** matches Mission Report §13.1, quotation included.
- All Mission Report event times in the three tables match Table 5-I (page image read).
- Eyles and ALSJ quotations matched the downloaded texts. Garman's were not rechecked; his PDF is not among the sources.

## Links, footnotes, structure

- `check_quotes.py`: 8 verified, 0 failed.
- All relative links and images exist, and every series link's text matches its target's current title. All Virtual AGC line links land on the lines described. Other external URLs were not fetched.
- Footnotes `monsave`, `p66`, `pcr848`: each has one reference and one definition.
- Headings agree with their sections, including the new "What went wrong in the system". Nothing links to the old heading's anchor. Fold summaries agree with their contents ("six instructions" and the five-alarm table counted).
- Footer: "Next: Carry On" is the right post and title; the teaser matches Carry On's jet-monitor section, and "QUITE REMOTE, BUT NOT IMPOSSIBLE" is in its quoted comment. "The flight · 1 of 4" is right.
- The built `blog/04-program-alarm.html` still has the old title and old first heading: rebuild.

## Where the old title "Program Alarm" survives

Reader-facing, change:

- `README.md`: 80
- `blog/README.md`: 20 (series table), 81
- `blog/00-introduction.md`: 33, 45
- `blog/06-the-fourth-astronaut.md`: 165, 299
- `blog/06-the-fourth-astronaut-short.md`: 96, 123
- `blog/07-frequent-flyers.md`: 258
- `blog/08-many-tenants.md`: 205, 226, 320
- `blog/10-the-people-in-the-code.md`: 70
- `blog/11-two-spacecraft-one-program.md`: 98, 396
- `blog/12-carry-on.md`: 165, 387
- `blog/13-the-only-way-home.md`: 158
- `blog/16-math-against-the-clock.md`: 135, 318, 382, 432 (Next footer), 489
- `blog/17-the-bugs-that-flew.md`: 141, 239
- `blog/19-would-we-build-it-differently.md`: 112
- `blog/methods/06-program-alarm.md`: 2 (page title), 6
- `blog/methods/08-the-only-way-home.md`: 28
- `blog/methods/index.md`: 38
- `bugs/spec.json`: 944, 945 (source; `bugs/bugs.json` 2172-2173 and `bugs/index.html` are built from it)
- `emulator/template.html`: 364 (source of the link in `emulator/landing.html`)

The replay's own title, owner's choice: `emulator/template.html` 6 ("Program Alarm: the Apollo 11 Landing, Replayed") and `README.md` 69, which repeats it.

Superseded drafts, optional: `blog/03-math-in-slices.md` 184; `blog/05-when-to-give-up.md` 95, 645, and its template `blog/src/05-when-to-give-up.md` 46, 329.

Planning and internal: `blog/STATUS.md` 15, 52, 60 (61 also describes an old subtitle); `blog/PLAN-publication-2026-12-04.md` 3, 27, 28, 37, 38; `blog/img/PHOTO-CANDIDATES.md` 41; `tools/eggs_data.py` and `eggs/eggs_data.py` 169-170; `tools/fig_spare_time.py` 2; editor comments at `blog/11` 100, `blog/16` 24, `blog/17` 11; checklist at `blog/16` 456. Dated history entries in "Before publishing" lists can stay.

Leave: Armstrong's and Aldrin's words, "PROGRAM ALARM 1202" on the banner, and the glossary's "Program alarm" (the term, not the post).

## Proposed "Before publishing" entry

- [ ] 2026-12-22 proofread (blog/reviews/post06-program-alarm-2026-12-22/proofreader.md): 6 corrections proposed; old title still in 19 reader-facing source files; HTML needs a rebuild.
