# Carry On: sentence review (2026-12-04)

Post 7 of 12, `blog/12-carry-on.md`. Reader-visible prose only (no comments, tables, code blocks, "Before publishing" or "Sources").

## Measurements

```
file                 sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/12-carry-on.md   162  16.8   14   12%    6%   54    67   8.2   18   1.9   20     3  0.26    1
```

Mean and grade sit inside the series band; the share over 30 words (12%) is above the 10% aim, and 6% over 40 is high for this series. The 54-word maximum is the numbered list at lines 63-67, which the tool reads as one sentence (fine as a list). The real problems are the 41-47-word sentences at lines 53, 118, 126, 144 (two), 152 and 167; nearly all carry two ideas and a link.

## Pass 1: vivid or murky

### Best five

1. Line 37: "Eight tries. That was the limit the lunar module's landing guidance gave itself." A number, then what it means. The reader is in the code before knowing it.
2. Line 37: "The line that sets the limit names the man who chose it: `MASK BIT4 # KLUMPP SAYS GIVE UP AFTER EIGHT PASSES`". A person in a line of 1969 code; the sentence steps aside for it.
3. Line 134: "The programmer's comment on that call reads `NO ROOM IN THE INN`". Short, concrete, and the code's own voice does the work.
4. Line 150: "So every checkpoint is kept twice, once as itself and once with every bit flipped, and after each restart the two copies are compared." The reader can picture the mechanism without a word of jargon.
5. Line 189: "In plain words, the hole needs a restart at exactly the wrong instant while a crewman flips a jet switch and flips it back within half a second." Turns a dense comment into a hand, a switch and a clock.

### Murkiest ten

1. **Line 53.** "Our reading is that before ignition nothing is lost by stopping, and the crew and the ground have time to look, while a computer that quits in the middle of a burn leaves the spacecraft without guidance low over the Moon."
   Rewrite: "We read it this way. Before ignition, stopping costs nothing, and the crew and the ground have time to look. A computer that quits in the middle of a burn leaves the spacecraft without guidance low over the Moon."
   Reason: three clauses on a "while" hinge; split, the second picture (low over the Moon) gets its own sentence.

2. **Line 100.** "We then read what each place does next, because the routine called doesn't settle it: some calls that only light the lamp are followed by a flashing question to the crew, and two end the program."
   Rewrite: "The routine called doesn't settle what happens, so we read what each place does next. Some calls that only light the lamp go on to flash a question to the crew, and two end the program."
   Reason: "it" has to be decoded; the passive "are followed by" hides the computer doing it.

3. **Line 114.** "Counted by routine instead, 68 calls go to the routines that only light the lamp; the 58 are those whose next instructions simply continue."
   Rewrite: "68 calls go to the routines that only light the lamp, and in 58 of them the next instructions simply continue."
   Reason: "the 58 are those whose" makes the reader do the subtraction backwards.

4. **Line 118.** "So when anything overflowed in a pass, the program skips the two routines that send those commands, raises alarm 1410, which a comment calls sounding "THE ALARM NON-ABORTIVELY", and tells the steering to stop turning unless the crew is holding attitude themselves (LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:814-828)."
   Rewrite: "So when anything overflowed in a pass, the program skips the two routines that send those commands. It raises alarm 1410, which a comment calls sounding "THE ALARM NON-ABORTIVELY". And it tells the steering to stop turning unless the crew is holding attitude themselves (link unchanged)."
   Reason: 47 words, three actions; one per sentence.

5. **Line 126.** "The landing radar asks this way if its antenna has not moved to its second position partway down, and most of the rest are in the rendezvous radar programs, for example when the command module is more than 400 nautical miles away (...)."
   Rewrite: "The landing radar asks this way if its antenna has not moved to its second position partway down (SERVICER link). Most of the rest are in the rendezvous radar programs, for example when the command module is more than 400 nautical miles away (P20-P25 link)."
   Reason: two radars, two places; give each its own sentence and its own link.

6. **Line 144.** "Alarm 1210, "TWO PROGRAMS USING DEVICE AT SAME TIME" (alarm table, line 981), gives up in one place and restarts in another, so the same number had two answers depending on which part of the program raised it (...)."
   Rewrite: "Alarm 1210, "TWO PROGRAMS USING DEVICE AT SAME TIME" (alarm table, line 981), gives up in one place and restarts in another (links unchanged). The same number had two answers."
   Reason: the "so ... depending on which part" tail restates the first half; cut it to a short line that lands.

7. **Line 144.** "And the timed-task list splits its failures: when the list is full the computer restarts (1203), but when a program asks for a task to run zero or fewer seconds from now, usually a sign of a mistake in that program, it gives the program up (1204)."
   Rewrite: "The timed-task list splits its failures too. When the list is full, the computer restarts (1203). When a program asks for a task to run zero or fewer seconds from now, usually a sign of a mistake in that program, it gives the program up (1204)."
   Reason: colon, "but", and an aside in one breath; the contrast reads better as two parallel sentences.

8. **Line 146.** "The computer's decision instruction, CCS, sends the program four ways, for positive, plus zero, negative and minus zero (its arithmetic has two zeros), and every branch needs an instruction even when the programmer knows only two can occur."
   Rewrite: "The computer's decision instruction, CCS, sends the program four ways, for positive, plus zero, negative and minus zero (its arithmetic has two zeros). Every branch needs an instruction, even when the programmer knows only two can occur."
   Reason: the second half is the point that sets up the trap; let it stand alone.

9. **Line 167.** "There are two, and a crewman starts both: Verb 36, the crew's fresh-start command (...), and a restart during which a crewman is holding the MARK REJECT key and pressing ERROR RESET (...)."
   Rewrite: "There are two, and a crewman starts both. One is Verb 36, the crew's fresh-start command (link). The other is a restart during which a crewman is holding the MARK REJECT key and pressing ERROR RESET (link)."
   Reason: the second item is a whole scene (a hand on two keys) hidden at the end of a colon list.

10. **Line 195.** "The files whose whole job is failure (the alarm routines, the restart machinery, the abort programs, the jet monitor, the feed to the backup computer and the self-test) come to about 2,500 lines."
    Rewrite: "The files whose whole job is failure come to about 2,500 lines: the alarm routines, the restart machinery, the abort programs, the jet monitor, the feed to the backup computer and the self-test."
    Reason: a six-item parenthesis sits between subject and verb; put the number first, the list after.

### Missed awe

- **Line 195, "about one line in fifteen".** The clearest picture of the whole count comes last, after "roughly 7%". Lead with it: "About one line in fifteen of the lunar module's program is there for failure: roughly 7%." Then the method.
- **Line 220.** "Across the five answers, from the lamp to the fresh start, the computer's automatic response to a failure never commands a burning engine off at that moment." The finding of the post arrives after two qualifiers. Rewrite: "No automatic answer, from the lamp to the fresh start, commands a burning engine off at that moment."
- **Line 173, "Every 480 milliseconds".** A bare number. Give it scale from the number itself: "about twice a second, every 480 milliseconds, this small routine read those switches".

### Score

**4 / 5.** The code's own voices (Klumpp, NO ROOM IN THE INN, CCSHOLE, the RCS comment) make the reader see people at work; the middle sections (ladder, give-up) slide into catalogue sentences that pile alarms and links.

## Pass 2: clarity and sentence quality

### Long sentences

| Line | Words | Verdict |
|---|---|---|
| 53 | 41 | Split (murky #1). |
| 63-67 | 54 | Keep: it is a numbered list, not a sentence. |
| 100 | 36 | Split (murky #2). |
| 118 | 47 | Split (murky #4). |
| 126 | 46 | Split (murky #5). |
| 144 | 44 | Cut the tail (murky #6). |
| 144 | 47 | Split (murky #7). |
| 146 | 38 | Split (murky #8). |
| 152 | 44 | Split: "It resets the autopilot and the jets and puts the program flags back to their starting values, except a few it is told to keep. One of those is whether the lunar module is on the surface: `CA SURFFBIT # DO NOT ALTER SURFFLAG ON FRESH START.`" |
| 167 | 42 | Split (murky #9). |
| 173 | 44 | Keep: the quoted header is the content, and the lead-in is short. |
| 189 | 36 | Split: "The author judged the combination "QUITE REMOTE, BUT NOT IMPOSSIBLE", provided the crew worked the switches faster than every half-second. Miller left it open and wrote down the cure: reverse the switch and put it back, slowly." |
| 191 | 39 | Split: "We found the paragraph word for word in the later flown lunar module programs we have, Luminary 116, 131, 178 and 210. So it flew on every lunar module after Apollo 11's and was aboard for five more landings." |

### Stumbles

- **Line 39.** "The program looks it up in a small table" comes right after "depended on one thing", so "it" could be the thing or the answer. Name it: "The program finds the answer in a small table with one entry per phase."
- **Line 114.** "One reader made that split, by hand" reads at first as one of the blog's readers. "One of us made that split by hand" is plainer.
- **Line 118.** "This is the place the 1406 alarm jumps to during a burn." "This" could be the overflow check or the throttle sentence before it. "The 1406 alarm jumps to this same code during a burn."
- **Lines 144-146.** The count of 34 give-ups is assembled across "Ten places", "Two of the ten", "Two more places" and "The other 22". The reader loses the sum. One bridging line at the top of the section ("34 places give up: ten through POODOO, two after the lamp, and 22 traps") would hold it together; that number is the table's own.
- **Line 154 to 167.** "upper entrance" depends on reading the code block's two `TCF` lines as top and bottom. Line 167 says "the one that turns the engine off", which helps; keep that wording close to the code.
- **Line 216.** "None of this could be trusted until it had been broken on purpose, in simulation, and that work left no lines in the program at all." The subject jumps from the line count to testing, with no bridge, at the end of a numbers section. See Tells.

### Rhythm

- Lines 132-134: "Eight places drop...", then "Another is...", then "Another is..." Two "Another is" openers in a row read like a list without the list. Join: "Another is the list of timed tasks running out of room...; a third is the jet autopilot still running when its next turn comes round."
- Lines 144 and 146 both open on "Two" ("Two of the ten", "Two more places"). Cut the first (see Tells).
- Line 140 is a nine-sentence paragraph mixing POODOO, SERVICER's ground state and WHIMPER. Break before "SERVICER is the job that measures..."

### Tells

- **Line 53, pseudo-cleft.** "what chose between them was whether the engine was lit." Rewrite: "The same failure got opposite answers, depending only on whether the engine was lit."
- **Line 144, stock phrase.** "Two of the ten are worth a closer look." Cut; the next sentence starts the closer look.
- **Line 216, lesson at section end.** "None of this could be trusted until it had been broken on purpose..." It closes the count with a moral rather than a fact from the code, and other reviews should confirm it. Cut, or move to "The engine" section with a source.
- **Line 140, "not X. Y."** "If it is running, POODOO does not kill it. It disconnects SERVICER..." Mild; it reports what the code does. Could be "If it is running, POODOO disconnects it from the guidance and leaves it running..."
- No "In other words", "It's worth noting", or "Here's the thing" found.

### Score

**3 / 5.** The opening and the last three sections read in one breath; the ladder and give-up sections stack alarms, asides and links into 40-plus-word sentences and make the reader keep a running total.

## Top five changes, in order

1. Split the five 44-47-word sentences at lines 118, 126, 144 (two) and 152 into one action per sentence (murky #4-#7, long-sentence table).
2. Add one line at the top of "Give up the program, keep navigating" that states 34 = 10 + 2 + 22, and cut "Two of the ten are worth a closer look" (line 144).
3. Line 53: split "Our reading is..." into three sentences and drop the pseudo-cleft "what chose between them was".
4. Line 220: lead with the finding, "No automatic answer, from the lamp to the fresh start, commands a burning engine off at that moment."
5. Line 195: open the count with "about one line in fifteen", move the six-file list after the number, and cut or source line 216.
