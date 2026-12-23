# Landing on the Moon during a Memory Flush: proofread, round 2 (2026-12-22)

Draft: blog/04-program-alarm.md at f14d1dd. Review only; nothing edited. `check_quotes.py`: 8 quotes/blocks verified, 0 failed. I also matched the Eyles, Garman and ALSJ quotations in the body against the downloaded texts; no wording errors found. The Mission Report quotations were not checked (its OCR is poor).

## Objective fixes

Terms and people used before they are introduced (most come from the reorder):

1. **Line 202, P66.** This is its first use in the running text, and the only gloss is inside a closed fold (line 181). "and in P66 the computer only held the descent rate Armstrong set with a switch" -> "and in P66, the rate-of-descent program, the computer only held the descent rate he set with a switch"
2. **Lines 151, 198 and 254, VAC area.** Never explained in this post. It first appears in a fold (151), before the 1201 section.
   - Line 198: "the same overload, except that a different kind of space ran out first" -> "the same overload, except that a different kind of space ran out first: the five VAC areas, scratch memory that big jobs such as navigation held as well as a slot"
   - Line 151: "still holding its core set and its VAC area" -> "still holding its slot (its core set) and its VAC area, a block of scratch memory"
3. **Lines 40 and 198, Executive.** It is in the opening code line and in Eyles's quotation, and is never explained. Line 45, "So the computer flushed its queue of jobs" -> "So the Executive, the program that ran the queue of jobs, flushed it," and make the rest of the sentence agree. Or add a gloss at 198: "(the Executive was the computer's job scheduler)".
4. **Line 192, Charlie Duke.** Named without a role. "the reply from Charlie Duke in Houston" -> "the reply from Charlie Duke, the astronaut in Houston who spoke to the crew"
5. **Line 192, "the back room".** Unexplained. "He asked the back room" -> "He asked the specialists in the back room"
6. **Line 37, *Eagle*.** Never identified as the lunar module. "*Eagle* was" -> "Their lunar module, *Eagle*, was"
7. **Line 68, Cambridge.** Not tied to the MIT laboratory. "The simulator in Cambridge" -> "The laboratory's simulator in Cambridge, Massachusetts,"

References that lost their target:

8. **Line 190, footnote [^monsave].** "The line reads" has no antecedent, because the body no longer mentions a line. -> "The line of code that does it reads"
9. **Line 202, "He flew about the last 2 minutes 20 seconds".** The sentence before is about the alarm. -> "Armstrong flew about the last 2 minutes 20 seconds"
10. **Line 60, "shows the code behind them".** "them" reaches back across a numbered list. -> "shows the code behind these steps"
11. **Line 167, timeline.** "The radar is already draining about 13%" is followed by "Landing radar data good". -> "The rendezvous radar is already draining about 13%"

Consistency:

12. **Line 74 against its own footnote.** "a few months before the flight" (Garman's phrase), but the footnote says May or June 1969, or the final simulation. The flight was on 16 July. -> "In a simulation not long before the flight"
13. **Line 45, "4:17:40 PM".** First clock time in the running text, with no zone or date (only the draft note and image text have them). -> "landed at 4:17:40 PM Eastern on 20 July 1969"
14. **Lines 237, 247, 248 and 252, "38:18" and similar.** The hour is dropped without a word, beside "102:38:26". Caption: "at 38:18" -> "at 102:38:18". Table: add "(minutes and seconds after 102 hours)".
15. **Line 202, pseudo-cleft (house rule).** "What ended the alarms was the way Armstrong chose to fly." -> "The way Armstrong chose to fly ended the alarms."

## Links, captions, folds and footnotes

- Every internal link in this post resolves, and its text matches the target's current title.
- Every published-series post, the methods pages, README, the bug viewer and the landing replay link here with the new title. Built HTML agrees.
- Old title remaining: `blog/STATUS.md` line 15 (link), and lines 52 and 60 (text). Also the superseded drafts `03-math-in-slices.md:184` and `05-when-to-give-up.md:95, 645`; these can stay unless they are published.
- Outside this post: `emulator/template.html`, `emulator/index.html` and `memory/index.html` still call post 5 "Math Against the Clock".
- "the fold below lists all five" (237) is correct. "the 'about 13%' above" (115) and "the comment above" (298) are correct.
- Footnotes all resolve. In the built page they come after Sources, as pandoc does. The definition of [^margin] (304) sits in "Afterward" while its only reference is in the next section (308); move it below line 308 so it stays with its text.
- Methods page: "myth box" -> "'Myths, checked' fold". Its last EDITOR note says the replay still keys Verb 5 Noun 9; I found no such keying in `emulator/landing.html`, and the post's checklist (339) says it was removed. Delete the note.

## Judgment calls

- **"Myths, checked" (222)** now sits inside "Armstrong takes the load off", where four of its five items do not belong. End of "Watch it happen" or after "Afterward" would suit it better.
- **"Slot" and "core set".** The body says slot, the folds say core set. The gloss at line 45 covers it, but 151 and 254-260 are a long way down; fix 2 repeats the link once.
- **"attitude hold" (202)** is explained only in the timeline fold. A short gloss would help, for example "attitude hold, which left the pointing to him".
- **"twelve words of memory" (45)**: a lay reader may take "words" literally. "twelve memory cells" avoids it.
- **"a 16/68" (188)**: the link to Verb 16 Noun 68 is left to the reader, 67 lines after the term.
- **Line 66** has "landing software" twice and "write"/"writes" twice in one sentence. -> "About a year before Apollo 11, writes Don Eyles, one of its authors, the programmers were asked to build the landing software so that ..."
- The chart caption (159) mentions the restart dropping "his display" before the text tells it (188). It reads all right after "What filled the slots".
- No clusters of AI-writing tells found.

## Reader test

1. What is a 1202? Yes, lines 37-45.
2. Why did the computer run out of room? Yes, "What filled the slots".
3. Why did it keep flying? Yes, the four steps (53-58) and "Braking".
4. Why did the alarms stop? Yes at 200-202, though it needs fix 1.
5. How does a 1201 differ from a 1202? Only partly: the text says "a different kind of space", and the fold uses a term the post never defines (fix 2).

## Content notes (flagged, not changed)

- **Line 229, "the others were acknowledged".** Too strong for five alarms. ALSJ has "Roger. Copy." after the second and one "Roger. 1202. We copy it." for the last two. The same transcript entry, stamped 102:42:41, opens "Eagle, looking great. You're Go." That is two seconds before the fourth alarm on the Mission Report's clock, so it need not answer an alarm, but a reader who checks will find a third "Go". The methods table omits those words too.
- **Line 78, "By Buzz Aldrin's account, the list never reached the crew".** Aldrin does not mention a list. He says that "whatever the flight director people had known about this alarm potential", he "was not made aware of that". Line 47 states "Nobody had told the two men in the cockpit" as fact, but the source is Aldrin speaking for himself.
- **Post 5's teaser (`16-math-against-the-clock.md:433`)** promises "two engineers kept a handwritten list". This post says Garman's group wrote it and never says two.

## Proposed "Before publishing" entry

- [x] 2026-12-22 proofread, round 2 (blog/reviews/post06-memory-flush-2026-12-22-round2/proofreader.md): 15 corrections; P66, VAC area, Executive, Duke and *Eagle* introduced at first use, references broken by the reorder repaired, clock times given a zone.
