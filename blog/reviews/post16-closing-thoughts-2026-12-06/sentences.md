# Sentence review: 20-closing-thoughts.md (commit c3b0cdc)

Rewrites change no fact, number, quotation or citation, and keep the owner's phrases.

## Measurements

`sentence_stats.py --flag`:

| sentences | mean | median | >30 words | >40 | max | Flesch ease | grade | passives | abstract nouns /100 | hedges | There/It openers | asides/sentence | AI tells |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 59 | 13.8 | 10 | 7% | 0% | 33 | 71 | 6.8 | 8 | 1.6 | 7 | 2 | 0.24 | 0 |

One sentence flagged (line 41, passive plus "It" opener); nothing over 35 words. The mean is just under the 14 to 18 target and the median is 10, so the risk is too many short verdict sentences in a row, not length.

## Pass 1: vivid or murky

### Best five (protect)

1. Line 30: "The hardware could not multiply two vectors, so the programmers built a second computer inside the first one to do it." A lack, then people doing something startling about it.
2. Line 38: "One programmer found a hole in his own code, judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE" (...), and left it open with the cure written beside it." One person, three verbs, his own words.
3. Line 20: "The assembler dropped every comment before the program was woven into wire, so the hope stayed behind on paper". Concrete actor, and "the hope stayed behind" earns the title.
4. Line 51: "A watchdog forces a restart, the restart comes back to a known place, and a list written in advance says what to drop". Three plain steps a newcomer can follow.
5. Line 38: "When the alarms came during the descent, the program restarted and kept flying." Short, after two long sentences, and it lands.

### Murkiest ten

1. **Line 51:** "We still deal with time the way they did, and we still recover the way they did, and both demand the same architecture."
   Rewrite: "A computer that has to answer on time and get back up after a failure is still built the way theirs was."
   Why: three abstractions in a row, right after the owner's line. The concrete sentences that follow do the showing.

2. **Line 41:** "The computer was allowed to give up on its own work and never on the engine".
   Rewrite: "The computer could abandon a calculation. It had no instruction to abandon the engine". (Check the second half against Carry On before using it; if it overstates, cut the sentence and let "PLEASE ENABLE ENGINE" carry the point.)
   Why: hidden actor, vague "its own work", and "X and never Y" is the banned contrast.

3. **Line 41:** "It was not carelessness, because the limits were written down too."
   Rewrite: "The same programmers wrote their limits down."
   Why: the flagged sentence. Passive, unanchored "It", and it answers a charge nobody has made.

4. **Line 38:** "Twenty-five faults flew in the lunar module's program that Apollo 12's program had fixed, and most of them were known before launch".
   Rewrite: "The lunar module's program flew with twenty-five faults that Apollo 12's program went on to fix, and most of them were known before launch".
   Why: "that" seems to attach to "program", and "had fixed" makes Apollo 12 sound earlier than Apollo 11.

5. **Line 31:** "The warning sits in a routine's header: "THE RESULTING SOLUTION WILL BE MEANINGLESS." (...)."
   Rewrite: "Choose a number's scale badly and, one routine's header warns, "THE RESULTING SOLUTION WILL BE MEANINGLESS." (...)." (The condition is post 15's own wording, line 81.)
   Why: the reader is never told what goes wrong or when.

6. **Line 29:** "Every number was a fraction, and the only record of its scale was a comment: `STORE R SCALED AT 2(+24) M.`"
   Rewrite: "Every number was a fraction, and only a comment said what it was a fraction of, as in `STORE R SCALED AT 2(+24) M.`"
   Why: "the only record of its scale" is a noun phrase doing a verb's work, and the colon sets up the quotation.

7. **Line 45:** "Programming has changed a lot since then, and so has what we need from our engineers."
   Rewrite: cut. Open the section with "A good programmer in 1969 had to be part mathematician."
   Why: throat-clearing; the next sentence says it with a person and a year.

8. **Line 47:** "Hardware retired most of what made Apollo's code so hard to write: the fixed-point numbers, the memory booked three times over, the program woven into wire that no one could change in flight."
   Rewrite: "Hardware retired most of the hurdles. The fixed-point numbers are gone, and so are the memory booked three times over and the program woven into wire that no one could change in flight."
   Why: colon setup, 33 words, long abstract subject.

9. **Line 55:** "For the why I needed the people: Eyles's memos, Margaret Hamilton's account, the crew's own words on the transcript."
   Rewrite: "The why came from the people, in Eyles's memos, Margaret Hamilton's account and the crew's own words on the transcript."
   Why: colon setup, and the list after "the people" is three documents.

10. **Line 32:** "During the landing the computer had, by Don Eyles's estimate, about 13% of its time to spare, and a radar with no part in the descent was taking about that much".
    Rewrite: "By Don Eyles's estimate the computer had about 13% of its time to spare during the landing. A radar with no part in the descent was taking about that much".
    Why: an aside splits subject from number, and the two 13s collide unseen after "and".

### Missed awe

1. **Line 32, the two 13s.** The margin and the thief are the same size. Split as above so the radar gets its own short sentence.
2. **Line 38, "most of them were known before launch".** This is the "wait, really?" of the post and it trails after a comma. Give it its own sentence: "... that Apollo 12's program went on to fix. Most of them were known before launch".
3. **Line 41, a computer that says please.** "Before it tried again to light the one engine off the Moon, it asked: "PLEASE ENABLE ENGINE"" hides the request behind a subordinate clause and a colon. Try: "The one engine off the Moon had no backup. Before the computer tried a second time to light it, it asked "PLEASE ENABLE ENGINE"". (Post 13 states the engine had no backup.)

### Score: 3.5 / 5

The bullets and the race-car paragraph make the reader see things. "What changed", "What stayed" and "Sixty more years" mostly assert.

## Pass 2: clarity and structure

### Long sentences (over 35 words)

None. The longest is 33 words (line 47, rewritten above).

### Stumbles

- **Line 20:** "It flew to the Moon." "It" could be the call, the comment or the hope. Say "The call".
- **Line 22:** "those margins". Nothing has yet said that comments are the margins (fix under Tells).
- **Line 28:** "The two programs". Which two? Post 9 has "The two programs that flew to the Moon".
- **Line 38:** "In Program Alarm I wrote". Unlinked, it reads as "during a program alarm, I wrote". Link it as on line 32.
- **Line 41:** "This was a show of sheer will and stubbornness." "This" points at nothing after the sign-off sentence. "Flying anyway was a show of sheer will and stubbornness."
- **Line 51:** "Memory is owned before flight." Owned by whom?
- **Line 55:** the how-this-was-made sentence is housekeeping inside a paragraph about people. Move it below the rule on line 63.
- **Line 59:** "the rope" is never defined here; the post says "woven into wire".
- **Line 16:** "is quoted in an earlier post, named beside it, and links to its line". The list changes grammar and "it" has two referents.
- **Bridge:** "What the code could not tell me" splits the pair "What stayed" and "Sixty more years". Consider moving it up, after "Red-lining a race car".

### Rhythm and shape

- Every section opens with a short verdict and then backs it up (lines 26, 36, 41, 45, 51, 55, 59). Let one or two open on the evidence. Easiest: start "Red-lining a race car" with the twenty-five faults and put the owner's two sentences after the alarms sentence, where the reader has already reached the conclusion.
- Short pairs stack up (lines 20, 26, 51, 55). Keep the owner's; merge the drafter's.
- Lines 47 and 59 say the same thing. Keep the list in 47 and shorten 59 to "Hardware will retire more of what is hard today."

### House-style tells (must go)

- **Line 20:** "It flew to the Moon. The comment did not." Split "X, not Y". Fix: "The call flew to the Moon. The assembler dropped every comment before the program was woven into wire, so the hope stayed behind on paper".
- **Line 22:** "This post is my own note in them." Announcing sentence. Cut it (the title says it) and write: "Comments like that one are the margins of the code, and most of what I learned in this teardown came from them."
- **Line 36:** "I expected the cautious NASA we have come to know. What I found was more like red-lining a race car." Pseudo-cleft and a split "not X but Y". Fix, keeping both owner phrases: "I expected the cautious NASA we have come to know. I found a team red-lining a race car."
- **Line 41:** "It was not carelessness, because the limits were written down too." and "give up on its own work and never on the engine". See murky 3 and 2.
- **Line 41:** "... names the man who chose the number: `KLUMPP SAYS GIVE UP AFTER EIGHT PASSES`". Colon setup. Fix: "`KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` caps the landing guidance at eight tries and names the man who chose the number (...)." Also drop the colon in "it asked: "PLEASE ENABLE ENGINE"".
- **Lines 29, 31, 47, 55:** colon setups, rewritten above.
- **Line 55:** "The code told me what was decided. It rarely told me why." Split contrast. Fix: "The code told me what was decided and rarely why."
- **Line 51:** "No new language has made any of that easy." A section-closing moral with nothing under it. Cut; the paragraph ends well on the citation.
- **Line 31:** a period inside "MEANINGLESS." and another after the citation. Keep the inner one only if it is in the source header.

### Contradictions and unsupported claims (flag only)

- Line 28 says memory was booked "two and three times over"; line 47 says "three times over".
- Line 28 puts the link to A Computer Inside the Computer on the memory bullet; the vector bullet (line 30), that post's subject, has no link.
- Line 41: "the limits were written down too" rests on one example (eight passes). "PLEASE ENABLE ENGINE" is a request, which is a different thing.
- Line 51: "both demand the same architecture" and "No new language has made any of that easy" are asserted, not shown.
- Line 45: "until I watched people work without them". The owner read their code; "watched" may overstate.
- Line 59: "nearly sixty years ago" for 1969 to 2026 (57 years).
- Line 51 lists "Memory is owned before flight" under what stayed; line 47 lists booked memory under what hardware retired. The reader gets no help telling them apart.

### Score: 4 / 5

Short, readable and well ordered. It loses a point for unanchored pronouns, two undefined terms and the repeated verdict-then-proof shape.

## Top five changes, in order

1. **Clear the tells in lines 20, 22, 36, 41 and 55.** "The call flew to the Moon." (drop "The comment did not."); cut "This post is my own note in them."; "I found a team red-lining a race car."; "The same programmers wrote their limits down."; "The code told me what was decided and rarely why." Remove the colon setups on lines 29, 31, 41 (twice), 47 and 55.
2. **Rewrite line 51's second sentence**, the murkiest in the post, right after the owner's "Some things look the same": "A computer that has to answer on time and get back up after a failure is still built the way theirs was." Cut "No new language has made any of that easy."
3. **Give three buried facts their own sentences:** the radar taking about the whole 13% margin (line 32), "Most of them were known before launch" (line 38), and the computer asking "PLEASE ENABLE ENGINE" before a second try at an engine with no backup (line 41).
4. **Fix line 38's two reading traps.** "The lunar module's program flew with twenty-five faults that Apollo 12's program went on to fix", and link "Program Alarm" so it reads as a post title.
5. **Break the verdict-first pattern and the repeat.** Open "Red-lining a race car" on the twenty-five faults with the owner's two sentences after the alarms; cut line 45's first sentence; trim line 59 to "Hardware will retire more of what is hard today." (ends the repeat of line 47 and the undefined "the rope"); move the how-this-was-made sentence below the rule.
