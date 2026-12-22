# Landing on the Moon during a Memory Flush: sentence review (2026-12-22)

Draft: blog/04-program-alarm.md at f675d22. Read without consulting the 2026-12-04 review. "Owner" marks a passage rewritten on 12-22; rewrites there keep his voice.

## Measurements

205 sentences; mean 14.3 words, median 14; 3% over 30 words, 1% over 40, longest 47. Flesch ease 72, grade 6.8. Passives 10%, abstract nouns 1.6 per 100 words, 19 hedges, 0 stock patterns.

All targets are met except one 47-word sentence (line 219). Length is not this post's problem. The trouble spots are short sentences whose logic slips.

## Pass 1: vivid or murky

### Best five (protect)

1. Line 62: "Picture two clocks ticking at the same speed but not together." It explains the whole fault without a technical word.
2. Line 64: "They counted without end, and each count stole a sliver of the computer's time: about 13% in all." A concrete thief, then the size of the theft.
3. Line 157: "Garman's handwritten list was the human copy of decisions written into the program before launch." It joins the paper and the code in one image.
4. Line 246 (owner): "*Eagle* still had to get off the Moon with the same computer and the same radar." The danger returns in plain words, with no adjective.
5. Line 284 (owner): "A 10% safety margin, during a landing!? That is intense." A real person reacting. Keep the "!?".

### Murkiest ten

1. **Line 159:** "With the stubs and the display gone, the load fell below the drain."
   - Rewrite: "With the stubs and the display gone, the work fit into two seconds again."
   - Reason: by the post's own numbers the load is about 87% and the drain about 13%, so load never falls below drain. The sentence says something false.
2. **Line 284 (owner):** "their computer was half a breath away from shouting, 'I have more work than I have time for, ... so I am going to restart.'"
   - Rewrite: "Even on a good day, their computer was half a breath away from shouting, "I have more work than I have time for, and nowhere left to write it down, so I am going to restart." On this day, it shouted five times."
   - Reason: the reader has just watched it overflow and restart five times, so "half a breath away" takes the climax back. This keeps his phrase and makes it true. The smaller fix is "their computer was in effect shouting". Either way, "write it down" is shorter and clearer than "write down what you want me to do".
3. **Line 45 (owner):** "During lunar descent, two things filled all the slots: the angle counters of a radar with no part in the descent, and a flaw in an interface document."
   - Rewrite: "On the way down, a radar with no part in the descent was stealing the computer's time, because of a flaw in an interface document. Unfinished jobs piled up until every slot was full."
   - Reason: a document cannot fill a slot, and neither can the counters. They take time; unfinished jobs take slots (line 104). It also presents a cause and its effect as two separate things.
4. **Line 49 (owner):** "Whether one should call off the landing was left to the people in Houston."
   - Rewrite: "Whether to call off the landing was left to the people in Houston."
   - Reason: "one" could be a 1202 or a person. If he means the alarm, "Whether a 1202 should call off the landing" also works.
5. **Line 286 (owner):** "They knew the limits of their hardware, and they planned for the day it reached them."
   - Rewrite: "They knew the limits of their hardware, and they planned for the day a flight would reach them."
   - Reason: "it" and "them" each need working out, and "them" first reads as the programmers.
6. **Line 45 (owner):** "The computer had more work waiting than it had slots to keep it."
   - Rewrite: "The computer had more jobs waiting than it had slots to hold them."
   - Reason: "slots to keep it" lacks its "in". "Jobs" is also the word line 47 uses.
7. **Line 98:** "These are Eyles's estimates, not measurements, and on them the margin and the drain were about level."
   - Rewrite: "By these figures, which are Eyles's estimates, the drain used up the whole margin."
   - Reason: "on them ... about level" makes the reader do the subtraction. The next sentence then lands: "The work still fit, with nothing left over."
8. **Line 165 (owner):** "The landing program changed to P64, the approach phase, in which they could move the landing site."
   - Rewrite: "The landing program changed to P64, the approach phase, and now they could tell the computer to land somewhere else."
   - Reason: "move the landing site" is insider shorthand. A newcomer pictures moving the ground.
9. **Line 248 (owner):** "The next crew's program, Apollo 12's, gained a check: if the radar switch was not in its computer setting, zero the radar's counters. Eyles wrote the change request three days after the landing, and it flew four months later."
   - Rewrite: "Eyles wrote the change request three days after the landing, and it flew on Apollo 12 four months later. The program now checked the radar switch, and if it was not in its computer setting, held the radar's counters at zero."
   - Reason: the double possessive stumbles, and the date is the vivid part. "Held at zero" matches the fold (line 278). Keep the footnote on "four months later."
10. **Line 219:** see Long sentences.

### Missed awe

1. **The flaw was known (line 64).** "The problem had been found in launch-site testing of an earlier lunar module, LM-3, and written up, 'but it was never corrected'" ends a paragraph about counters. Give it a paragraph of its own: "The problem had already been found. Launch-site testing of an earlier lunar module, LM-3, turned it up, and it was written up, "but it was never corrected" (Eyles)."
2. **The margin of error (line 130).** Each pass came up only 0.06 seconds short, and that sits in a table inside a fold. After line 100: "Each two-second pass came up about 0.06 seconds short." This is arithmetic on Eyles's estimates, so label it as such.
3. **The last alarm (line 173).** "1202, the last, at about 770 feet, sinking 27 feet a second" exists only in a table row. Use it in line 175: "The last came at about 770 feet, with *Eagle* sinking 27 feet a second (Eyles)."

### Score: 4 out of 5

The clocks, the stolen slivers and the list under the glass can all be seen. The opening explanation (line 45) is the one important place where the picture fails.

## Pass 2: clarity and structure

### Long sentences

- **Line 219 (47 words), split:** "We do not tell the model when to alarm, but we did tune one number to the flight: its spare time after radar lock is 14.7%. At Eyles's "perhaps 13%", it raised alarms with no display up, which the flight did not."
- **Line 278 (39 words), split:** "Because `CCS` subtracts one, bit 2 comes out as bit 1. Bit 1 of channel 12 is "ZERO RR CDU" in the channel list ([link unchanged]), which holds the radar's angle counters at zero."
- **Line 284 (44 words):** the shout may run long because it is one breath. Item 2 above shortens it.

### Stumbles

- **Slots and places (lines 45, 104).** The opening now says "slots", but line 104 still says "kept its place" and "every place was taken". Change to "kept its slot" and "every slot was taken". The old wording matched; the edit broke the echo.
- **"NO CORE SETS" (line 40).** Never explained outside a fold. In line 45, add "(the listing calls them core sets)" after "slots". Line 175 needs the same for VAC areas: "a different kind of space" could be "a different kind of slot, the VAC area,".
- **"LGC" (line 100).** Undefined inside Eyles's quotation. Add "(the LGC is the lunar module's computer)" after it, or introduce the initials earlier.
- **"ROD" (lines 190-193).** The code turns on it, and the text never expands it. In line 187: "the descent rate Armstrong set with a switch, the rate-of-descent or ROD switch."
- **Title payoff (line 2, owner).** A first-time reader waits for a memory flush, and the word arrives only in Eyles's quotation at line 175. One word fixes it, in line 47: "Each time it flushed its queue of jobs, restarted the work that had been marked as essential, and went on steering."
- **Line 165 (owner), "and ... and".** "*Eagle* reached it at 102:41:32 and pitched forward, and the crew could see the ground ahead." Tighter: "*Eagle* reached it at 102:41:32 and pitched forward, bringing the ground ahead into the crew's view."
- **Line 246 (owner), "the firing".** The first mention needs "the engine firing".
- **Heading, line 58 (owner).** "In the system" adds nothing. "What went wrong" is stronger and still his.

### Rhythm and shape

- **The closing paragraph's order (line 284, owner).** The verdict comes in two pieces ("I am on the fence" and "I am not sure I would have signed off"), with the outburst between them. React first, then decide. Suggested ending, using his sentences: "A 10% safety margin, during a landing!? That is intense. After reading this story and really taking it in, I am on the fence. I am not sure I would have signed off on Apollo 11."
- **The last paragraph (line 286, owner).** "Limits" appears twice in three sentences. That repetition is fine. "The programmers had settled it long before" repeats "had prepared" and "they planned", and slows the finish. Cut it, and the last three beats run clean: "Nobody in the cockpit had known what a 1202 was, but the program did. So *Eagle* kept flying, and landed."
- The three acts and their tables keep good pace. No run of same-shaped openers.

### Tells

- Line 45: a colon list that promises "two things"; the rewrite removes it.
- Line 187: "The code that hands over to him is four lines:" introduces a listing. Keep.
- Line 286: "This is engineering that uses the hardware right up to its limits, and it is why the Apollo missions impress me so much" is close to a closing moral, but it is his stated opinion and the landing comes after it. Keep.
- No "not X but Y", pseudo-clefts or "in other words".

### Contradictions and unsupported claims (flagged, not fixed)

1. **"Half a breath away" (line 284)** against five actual overflows. See item 2.
2. **"Had prepared for this" (line 286)** against line 64, where the radar fault was found and "never corrected". The earlier version admitted that nobody had planned for the drain; the new one lost it. "Had prepared for a computer that ran out of room" is true and just as direct.
3. **"The load fell below the drain" (line 159)** against the figure and lines 98-100.
4. **"1202 overloads" (line 49, owner)** leaves out the 1201. "Overloads like this one" covers both.
5. **"Today, a 10% safety margin on compute is considered bad" (line 284, owner)** has no source, and the two quoted "statements" read as real quotations. "I would expect statements like" would mark them as his.
6. **The subtitle (line 3, owner)** calls the overflow a small thing; the ending calls it intense. The joke works as a joke. "Memory overflow" is loose, since the job slots ran out.

### Score: 4 out of 5

The sentences are easy to read. A few of the most important ones, at the start and the end, do not quite say what the post shows.

## Top five changes, in order

1. **Line 284:** fix "half a breath away from shouting", which contradicts the five alarms: "Even on a good day ... On this day, it shouted five times." Then put "That is intense" before "I am on the fence".
2. **Line 45:** say that the radar stole time and unfinished jobs filled the slots. Counters and a document cannot fill slots. Change "place" to "slot" in line 104 to match.
3. **Line 159:** replace "the load fell below the drain" with "the work fit into two seconds again".
4. **Line 286:** "had prepared for a computer that ran out of room"; "planned for the day a flight would reach them"; cut "The programmers had settled it long before."
5. **Lines 47 and 49:** "flushed its queue of jobs", to pay off the title; "Whether to call off the landing was left to the people in Houston."
