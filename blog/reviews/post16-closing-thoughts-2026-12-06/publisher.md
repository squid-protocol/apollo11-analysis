# Publisher review: "My Closing Thoughts, in the Margins" (post 16)

Draft `blog/20-closing-thoughts.md` at c3b0cdc, read against the outline, the owner's notes, all of post 00 and the openings and closings of posts 13 and 15. 2026-12-06.

## 1. Decision

**Run with changes.** The series needs one page in the owner's own voice, and the owner's notes hold three lines worth a post (the race car, "shielded ourselves from the math", the sixty-year question). The draft buries them under a recap: about 45% of the body restates posts 13, 15 and the bullet-listed posts, the opening is post 13's opening almost word for word, and the one new thing the post could say (the sign-off answer) is still an empty OWNER slot. Cut to about 550-650 words, lead with the race car, and get the owner's sentence before scheduling.

## 2. Headline and dek

Title stays. "In the Margins" pays off only if the margin image appears once near the top and once near the end, so keep one margin quote, no more.

The dek "What fifteen posts of reading old code left me with." is flat. "Old code" undersells the subject, it ends on a preposition, and it promises a recap. Alternatives, in order of preference:

1. "Apollo 11 was closer to red-lining a race car than the cautious NASA we have come to expect."
2. "We have shielded ourselves from the math. We have not escaped the clock."
3. "The comments never flew. They are the part I will remember." (the outline's second option)

Post 15's footer and the introduction's map line both copy the dek, so change all three together.

## 3. The first 100 words

They do not earn the click. A reader arriving from post 15 read "a programmer marked a call 'TEMPORARY, I HOPE HOPE HOPE'. It flew to the Moon." three posts ago, and "the assembler dropped every comment" in the same post's close. The opening then announces itself ("This post is my own note in them"). Lead with the owner's best line and let the margin quote be the closing beat of the paragraph:

> The Apollo program was more like red-lining a race car than the cautious NASA we have come to expect. The two programs filled 99% of the memory they had. Every number was a fraction, and its scale lived in a comment. Twenty-five faults flew in the lunar module's program, most of them known before launch. In the landing code, one programmer marked a call `TEMPORARY, I HOPE HOPE HOPE`, and it flew to the Moon. I spent this series reading margins like that one, and this is my own note in them.

That also removes the "I expected X. What I found was Y" pair, which breaks two house rules at once (a pseudo-cleft, and "not X but Y" across two sentences).

## 4. Length and structure

**Target: 550-650 words.** The outline asked for 1,000; the material supports less, and a short last page is a strength after 80,000 words.

**Headings:** seven headings in 820 words is one every 115 words, and on a phone the page reads as a slide deck. Use three at most ("Hurdle after hurdle", "What changed, what stayed", "Sixty more years"), or none.

**Hurdles: prose, not bullets.** The owner's note is a run of fragments with a rhythm ("Not enough memory. Fixed point numbers, no native vector math, known overflow risks, limited safety margins."). The bullet list turns that into a recap table, each item re-arguing a post with a line citation, which the outline itself ruled out ("no post-by-post recap"). Write one paragraph that keeps the fragments and links each to its post by name. Drop the line-level citations here; the linked posts carry them.

**Cut:**
- The opening two paragraphs as written (post 13's opening and closing).
- From "Red-lining a race car": the Klumpp line, "never on the engine" and "PLEASE ENABLE ENGINE". These are post 7's and post 8's best moments, replayed at one sentence each with nothing added. Keep the 25 faults and "QUITE REMOTE, BUT NOT IMPOSSIBLE", which is the evidence for the race-car claim.
- The second paragraph of "What changed" ("Hardware retired most of what made..."), which is post 15's scorecard and repeats again in "Sixty more years".
- The five-item list in "What stayed" ("Work is ranked by priority. Memory is owned before flight..."), which is post 15's scorecard rows read aloud. One sentence and the link is enough.
- "No new language has made any of that easy", which is post 15's "No new language or algorithm has saved us".
- "What the code could not tell me" as a section (see 6).

**Running order:** race car and the margin quote; hurdle after hurdle; known and flown, ending on the owner's sign-off sentence; shielded from the math; time and recovery; the question.

## 5. Pull quotes

1. "The Apollo program was more like red-lining a race car than the cautious NASA we have come to expect."
2. "We have shielded ourselves from the math."
3. "Given another sixty years, what will we still share in architecture with Apollo 11?"

All three are the owner's. Nothing the drafter added is quotable, which is the right way round. Do not pull "allowed to give up on its own work and never on the engine"; it belongs to Carry On.

## 6. Standalone and series fit

**Does the series need it?** Yes, at this length. Every other post says "we measured". This is the only place the builder says what he thinks, and the introduction's map already lists it. It does not stand alone for a cold reader and should not try to; it is a last page.

**Conflict with post 15.** Real. Post 15 already ends in first-person reflection: "the same hurdles", "nearly sixty years ago", "No new language or algorithm has saved us", and "humanity will always be battling time and the forces of corruption". This draft says all four again in weaker words, so the series ends twice. My call: post 15 keeps the verdict ("Scheduling and recovery are hard... Everything else? Hopefully it can be retired by hardware") and gives up the "humanity... time and the forces of corruption" sentence to this post, where it sets up the question. That is what the outline proposed and the draft did not do. It is the owner's biggest sentence and it is currently spent on a scorecard footer.

**"What the code could not tell me."** Not in the owner's notes, and it interrupts the run from "what stayed" to the question. Cut the section. Keep "The code told me what was decided. It rarely told me why." as one sentence beside the margin quote if the owner likes it, and move the how-this-was-made link to the footer.

## 7. The ending

Run it on the question. It is the owner's, it is a real question, and it obeys the no-closing-moral rule better than any of the outline's candidate last lines. Two conditions. The question must be the last line, with no "Hardware will retire more..." throat-clear restating section four in front of it; the "time and corruption" sentence is the better setup. And do not add the owner's guess after it; if the owner has a guess, it goes before the question.

## 8. Rights, legal, fact-check

- **Rights:** low risk. The quotes are short comments from public-domain flight code via Virtual AGC, linked at a pinned commit. No images.
- **Named people:** Klumpp and Eyles appear only through the source and Eyles's own published estimate. Fine.
- **"One programmer found a hole in his own code"**: the comment is unsigned. "His" and "his own code" are assumptions. Write "a programmer described a hole in the code".
- **"It was not carelessness"**: an editorial judgment on named, some living, engineers; safe as opinion, but see line edit 5.
- **"the cautious NASA"**: MIT's Instrumentation Laboratory wrote the software. The owner's "The Apollo program" is the accurate subject; keep it.
- **Fact-check:** every figure traces to a sibling (99% post 2; booked two and three times post 3; 13% and 13% post 6, both Eyles's estimates; 25 faults post 10). Three items to verify or soften: "A good programmer in 1969 had to be part mathematician" (a new generalization, not in any post; post 4 says it as the owner's opinion); "We still deal with time the way they did" (post 15's scheduling row is "yes, with timetables coming back", not "the same"); "Apollo 11 landed nearly sixty years ago" (57; acceptable, and post 15 uses it).
- **The Draft box** ("It adds no new facts") is a note to reviewers. Remove before publishing.

## 9. Line edits

1. "I expected the cautious NASA we have come to know. What I found was more like red-lining a race car." Replace with the owner's own sentence (section 3).
2. "It flew to the Moon. The comment did not." A "not X" turn on a line post 13 already owns. Cut.
3. "Most of what I learned in this teardown came from those margins." Overclaims; the scanner and the readings did most of it. Cut.
4. "This teardown showed me how impressively difficult it was... It was hurdle after hurdle." Restore the owner's fragment: "Hurdle after hurdle."
5. "It was not carelessness, because the limits were written down too." Drafter's sentence, and a "not X" construction. Cut it; "QUITE REMOTE, BUT NOT IMPOSSIBLE" with the cure beside it makes the point without being told.
6. Four colon setups: "was a comment: `STORE R...`", "chose the number: `KLUMPP...`", "it asked: 'PLEASE ENABLE ENGINE'", "so hard to write: the fixed-point numbers...". All against house style; most go with the cuts above.
7. "In Program Alarm I wrote that I am not sure I would have signed off on Apollo 11." As it stands this is a citation of the owner by the drafter. It needs the owner's next sentence or it should go.
8. "A good programmer in 1969 had to be part mathematician." Mark as view: "It looks to me as if a good programmer in 1969 had to be part mathematician."
9. "We still deal with time the way they did, and we still recover the way they did, and both demand the same architecture." Closer to the owner and to post 15: "Some things look the same: how we deal with time and recovery, and the architecture that requires", recast without the colon.
10. "No vector math" bullet is the only hurdle with no link; moot if the list becomes prose, otherwise link A Computer Inside the Computer.

## 10. Still open before scheduling

- **Owner, blocking:** the sign-off sentence. After the whole series, would you have signed off? Without it the post says nothing the series has not said.
- **Owner:** does "humanity will always be battling time and the forces of corruption" move here from post 15? I recommend yes.
- **Owner:** the dek (and mirror it in post 15's footer and the introduction's map).
- **Owner:** read the cut version aloud as your own voice.
- **Owner:** keep or cut "It was not carelessness" (I say cut) and the "what the code could not tell me" section (I say cut).
- **Desk:** remove the Draft box and the HTML comment; verify the three soft claims in section 8; run the quote checker after the cuts; confirm the README's "16-post series... closing pair" wording now that there is a closing post after the pair.
