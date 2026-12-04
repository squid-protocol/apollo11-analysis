# Never Would Happen: sentence review (2026-12-04)

Post 9 of 12, `blog/14-never-would-happen.md`. Reader-visible prose only, including the two fold-outs (a reader who opens them sees them). Hamilton's 2001 block quote (line 36) and Eyles's quote (line 109) are left as written.

## Measurements

```
file                            sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/14-never-would-happen.md    139  17.7   17   14%    4%   49    62   9.1   19   1.9   17     1  0.31    0
```

The densest of the three posts reviewed today: mean 17.7 and median 17 (the others sit at 14), 14% over 30 words, grade 9.1, 19 passives. All inside the series band, but outside the aim (mean 14 to 18 is met; under 10% over 30 is not). The longest sentences are in the fold-out (line 91, 43 and 49 words) and in the NODOP01 paragraph (line 86). Two flags are quotes and stay (line 36, Hamilton; line 109, Eyles). Asides per sentence (0.31) is the highest of the three: parenthetical citations in mid-sentence.

## Pass 1: vivid or murky

### Best five

1. Line 28: "On Christmas Day 1968, on the way home from the Moon, an astronaut made the same keystroke." A date, a place, a person and one key; the child's mistake comes true.
2. Line 52: "The 01 was the next thing he would type anyway; it went in one step early, as the program number." Explains the slip so the reader could make it too.
3. Line 71: "It sets the gyrocompass going. Nothing asks whether the spacecraft is still on the pad." Two short lines read straight off the code.
4. Line 86: "From the moment the rocket leaves the pad, P01 is locked out, and nothing in the program unlocks it." The fix, stated as plainly as the flaw.
5. Line 132: "The rope could not change." Four words that set up the whole Apollo 14 turn.

Also protect line 136: "The flight programs could guard only against what someone had imagined."

### Murkiest ten

1. **Line 38.** "What went in instead was a sentence in the documentation."
   Rewrite: "A sentence in the documentation went in instead."
   Reason: pseudo-cleft; the plain order is shorter and lands the same fact.

2. **Line 40.** "Her team's habit of asking what a person at the keyboard might do wrong runs through the programs this series reads."
   Rewrite: "Her team kept asking what a person at the keyboard might do wrong, and the programs this series reads show it."
   Reason: an abstract noun ("habit") is the subject; give the team the verb.

3. **Line 48.** "Michael Collins, the capsule communicator that day, who would fly to the Moon on Apollo 11 seven months later, asked whether the crew had keyed "Verb 37 Enter. 01 Enter" (106:30:04)."
   Rewrite: "Michael Collins was the capsule communicator that day; seven months later he would fly to the Moon on Apollo 11. At 106:30:04 he asked whether the crew had keyed "Verb 37 Enter. 01 Enter"."
   Reason: two asides between subject and verb; Collins's future is worth its own clause.

4. **Line 56.** "Houston read up a short procedure to reset it to the values loaded earlier in the flight, and at 108:09:56 Collins confirmed it was "the only thing in the computer memory that is changed"."
   Rewrite: "Houston read up a short procedure to reset it to the values loaded earlier in the flight. At 108:09:56 Collins confirmed the W-matrix was "the only thing in the computer memory that is changed"."
   Reason: two "it"s in one sentence; name the W-matrix once more.

5. **Line 58.** "The command module had 2,048 words of memory it could write to, and programs that never ran at the same time were laid on top of each other in it (Many Tenants tells that story)."
   Rewrite: "The command module had 2,048 words of memory it could write to. Programs that never ran at the same time were laid on top of each other in it ([Many Tenants](08-many-tenants.md) tells that story)."
   Reason: the number with its scale deserves to end a sentence.

6. **Line 71.** "That has a simple explanation in MIT's own records: Colossus 249 was released to the rope manufacturer in October 1968, two months before Apollo 8 flew (MIT R-700, Vol. III, Table 4-II)."
   Rewrite: "MIT's own records show why. Colossus 249 was released to the rope manufacturer in October 1968, two months before Apollo 8 flew (MIT R-700, Vol. III, Table 4-II)."
   Reason: a colon setup with "That" pointing back a sentence.

7. **Line 86.** "The bit is called NODOP01, "P01 NOT ALLOWED" (...lines 512-513), and it is set by P11, the program that starts at liftoff (...lines 233-234)."
   Rewrite: "The bit is called NODOP01, "P01 NOT ALLOWED" (link). P11, the program that starts at liftoff, sets it (link)."
   Reason: passive plus two mid-sentence citations; the actor (P11) belongs up front.

8. **Line 86.** "The programmers made sure the lock survives even the crew's own full reset, which in Apollo 8's program put every switch back to its starting value: `MASK	NOP01BIT	# LEAVE NODOP01 FLAG UNTOUCHED` (...)."
   Rewrite: "In Apollo 8's program, the crew's own full reset put every switch back to its starting value. In Apollo 11's, the lock survives it: `MASK	NOP01BIT	# LEAVE NODOP01 FLAG UNTOUCHED` (link)."
   Reason: the sentence jumps from Comanche to Colossus and back inside a "which" clause; the before/after is clearer as two sentences.

9. **Line 101.** "But the same obituary repeats the vanished-navigation story the transcript contradicts, and we have not found the change request that ordered the lock, or Hamilton describing it in her own words."
   Rewrite: "But the same obituary repeats the vanished-navigation story the transcript contradicts. And we have not found the change request that ordered the lock, or Hamilton describing it in her own words."
   Reason: two separate doubts joined by "and"; split so each counts.

10. **Line 132.** "The memory that could, the same 2,048 words that had cost Apollo 8 its W-matrix, was the only way in, and the protection came from people at a keyboard typing into it with the engine running."
    Rewrite: "The memory that could, the same 2,048 words that had cost Apollo 8 its W-matrix, was the only way in. The protection came from people at a keyboard, typing into it with the engine running."
    Reason: the second half is the picture of the section; it is lost after a long appositive.

### Missed awe

- **Line 58, "both start at the same address".** The proof of the W-matrix story is the tail of a clause. Split: "We assembled the program with Virtual AGC's assembler to be sure. Both start at the same address."
- **Line 130, "with the engine burning".** Mitchell typing into the computer while the descent engine fires is the moment of the section, and it sits mid-sentence. Split: "The descent engine lit at 108:02:29. Mitchell keyed the rest of the entries with the engine burning, ending by putting the real landing program's number back."
- **Line 109, "61 DSKY keystrokes".** The number lands at the very end of a two-sentence quote, after "fool the abort monitor ... clean up afterward". Quote only the second sentence, or the first and second as separate quotes with the number given a line of its own in the narration. Cutting the quote's first half changes no words of it.

### Score

**4 / 5.** Lauren, Lovell's goof, "tickety-poo", the solder and the keystrokes give the reader people and moments throughout; the NODOP01 paragraph and the Comanche-dating paragraph slide into citation-heavy mechanics.

## Pass 2: clarity and sentence quality

### Long sentences

| Line | Words | Verdict |
|---|---|---|
| 36 | 39 | Keep: Hamilton's quote. |
| 56 | 36 | Split (murky #4). |
| 58 | 36 | Split (murky #5). |
| 86 | 38 | Split (murky #8). |
| 91 | 43 | Split: "Verb 37 in Colossus 237 did refuse new programs at awkward moments, with alarm 1520 ("V37 REQUEST NOT PERMITTED AT THIS TIME"). If the engine was burning, it switched to the idle program (links)." |
| 91 | 49 | Split at the semicolon: "...listed as "P01 OR P07 ILLEGALLY SELECTED" (line 996). The new number belongs to a renumbering of the whole list." |
| 103 | 46 | Split: "In the lunar module the question never came up. Luminary 099, Apollo 11's lunar module program, has no program 01 in its Verb 37 table at all (link), so the same keystrokes there would only have lit the operator error light." |
| 107 | 44 | Split: "When the crew tapped the panel next to the button, the signal went away, then came back. That "suggested that the abort switch problem was caused by a stray piece of solder floating around in the switch" (link)." |
| 109 | 46 | Keep: the length is Eyles's quote (see Missed awe). |
| 132 | 37 | Split (murky #10). |
| 132 | 37 | Keep: the quoted phrase carries it. |

Also line 99, two sentences over 30 that the tool did not flag: "...as the next command module releases after Colossus 249 (R-700, Table 4-II), though that table lists releases to the manufacturer, not every internal revision." Split at "though": "...(R-700, Table 4-II). That table lists releases to the manufacturer, not every internal revision." And "Virtual AGC rebuilt Comanche 44, and then 45, starting from Comanche 055, and the rebuilt 045 matches NASA's recorded checksums; its P01 entry has the same instructions (...)." Split: "Virtual AGC rebuilt Comanche 44, and then 45, starting from Comanche 055. The rebuilt 045 matches NASA's recorded checksums, and its P01 entry has the same instructions (link)."

### Stumbles

- **Line 86.** "every switch" means every flag; the paragraph has just said "one bit in a word of flags". A lay reader may picture a cockpit switch. "every flag" would be consistent (wording only; the fact is unchanged).
- **Line 99.** "Comanche 44" and "045" name the same series two ways in one paragraph; pick one form.
- **Line 99.** "Because it was built partly from the very program we are comparing it with, it is weak evidence on its own." Three "it"s; "The rebuild started from the very program we are comparing it with, so on its own it is weak evidence."
- **Line 103.** "The objection she reported deserves its due." Which objection? It is three paragraphs back in line 36. "The objection Hamilton reported, more software to debug, had real weight." uses only her quoted words.
- **Line 107.** "two years later" sits right after a paragraph about the lunar module and Apollo 11; the reader has to work out "later than Apollo 8". "On Apollo 14, two years after Apollo 8, ..."
- **Line 130.** "octal digits" is the post's one undefined term. The sentence still works if the reader skips it; a four-word gloss is possible but adds. Leave unless another review asks.
- **Line 109.** "The monitor, though, skips the button if the program already running is P71" depends on post 8. The fold-out code (line 115-123) shows it; fine.

### Rhythm

- Lines 44-56 move by mission clock ("At 106 hours 27 minutes", "106:30:04", "Half an hour later", "106:48:29", "107:00:38", "107:05:51", "107:38:44", "108:09:56"). It reads as a log, which suits a transcript, but three timestamps in line 54 alone is heavy. Keep the times; vary where they sit (one at the start, the rest at the end).
- Line 86 is a seven-sentence paragraph with two sentences over 35 words and three citations. Break after "nothing in the program unlocks it."
- Lines 136 and 38 both use the "What X was Y" shape for the same sentence in the documentation; fix both (see Tells).

### Tells

- **Line 38, pseudo-cleft.** "What went in instead was a sentence in the documentation." (murky #1)
- **Line 101, pseudo-cleft.** "What the code cannot tell us is why." Rewrite: "The code cannot tell us why."
- **Line 136, pseudo-cleft.** "What she was allowed was a sentence in the documentation". Rewrite: "She was allowed a sentence in the documentation, and more than thirty years later she said she was glad it had been there."
- **Line 71, colon setup.** "That has a simple explanation in MIT's own records:" (murky #6)
- **Line 58, colon setup.** "The memory plan made the same bet as the missing check: P01 would never run once the ship had left the pad." Rewrite: "The memory plan made the same bet as the missing check, that P01 would never run once the ship had left the pad."
- **Line 103, "not X".** "so leaving P01 unguarded was not a foolish bet." A judgment by negation; "so leaving P01 unguarded was a reasonable bet" says it directly. Owner's call; it is the post's one concession to the other side.
- **Line 132.** "Eyles notes that the lesson stuck." Stock phrase; "Eyles notes it did not end there." or cut, since the next sentence shows it.

### Score

**3 / 5.** The story is easy to follow, but the code sections stack citations and mid-sentence asides, three pseudo-clefts remain, and the reader has to hold Comanche/Colossus numbers straight.

## Top five changes, in order

1. Remove the three pseudo-clefts (lines 38, 101, 136) and the two colon setups (lines 58, 71).
2. Line 86: split the NODOP01 paragraph; P11 as the subject that sets the bit, and the before/after reset as two sentences.
3. Line 130: split so "with the engine burning" gets its own sentence; consider trimming the Eyles quote so "61 DSKY keystrokes" lands.
4. Line 99: split both long sentences and use one form for Comanche 44/045.
5. Lines 56, 58, 132: split each at "and"/"," so the W-matrix, the 2,048 words and the people at the keyboard each end a sentence.
