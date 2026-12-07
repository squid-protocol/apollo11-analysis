# Post 16, "My Closing Thoughts, in the Margins": the curious general reader

Reviewed 2026-12-06 from `blog/proof/16-closing-thoughts.txt` (commit c3b0cdc). I read it twice: once as someone who followed the series, once as someone who was sent only this link.

## 1. Verdict

Yes, I would finish it: it is short, the voice is a real person's, and the first and third sections are a pleasure. I would share the series' first post before this one, because landing here cold, the middle (the bullet list, "What stayed") reads like notes for people who already took the course.

## 2. Where I got lost or bored

- **The "Hurdle after hurdle" bullet list.** This is where a cold reader leaves. Five bullets, each one a term I don't know followed by a file name. Having read the series I nod; cold, I understand "not enough memory" and nothing else.
  - "Fixed-point numbers. Every number was a fraction, and the only record of its scale was a comment: `STORE R SCALED AT 2(+24) M.`" I don't know what "scale" means here, and the quote does not help me.
  - "No vector math ... built a second computer inside the first one". The second half is a great image. "Vector" is not explained.
  - "Known overflow risks". Overflow of what?
  - "a radar with no part in the descent was taking about that much". I had to read this three times. Taking about how much of what?
  - "(A Computer Inside the Computer, Travel tips!)". Is "Travel tips!" a post? A joke? It stopped me.
- **"What stayed."** "both demand the same architecture. Work is ranked by priority. Memory is owned before flight. A watchdog forces a restart..." Five short abstract sentences in a row. "Memory is owned" means nothing to me. This is the paragraph the ending depends on, and it is the one I understood least.
- **"woven into wire"** (in the first paragraph) and **"the rope"** (in the last section). Lovely if you read the series; unexplained if you did not. "The rope" appears once, at the very end, with no hint that it is the woven wire.
- **"Twenty-five faults flew in the lunar module's program that Apollo 12's program had fixed."** I had to untangle the sentence order.
- **The file names in brackets**, e.g. "(LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 1362)". On a phone each one is a full line of capitals in the middle of a sentence.

Terms I did not understand: assembler, fixed-point, scaled / scale, vector, overflow, floating-point hardware, libraries, watchdog, architecture (as used here), "memory is owned", "the rope", "working memory booked two and three times over", "passes", "teardown" (I guessed), "Virtual AGC transcription (commit b2608ca)".

## 3. The moments that worked

- **"TEMPORARY, I HOPE HOPE HOPE"** and then "It flew to the Moon. The comment did not." The best thing in the post.
- **"I expected the cautious NASA we have come to know. What I found was more like red-lining a race car."** This overturns the documentary version I know, in plain words. This is the sentence I would repeat to a friend.
- **"QUITE REMOTE, BUT NOT IMPOSSIBLE"**, left open with the cure written beside it. I understood that completely.
- **"KLUMPP SAYS GIVE UP AFTER EIGHT PASSES"** and **"PLEASE ENABLE ENGINE"**. A computer saying please before the one engine that gets them home.
- **"I am not sure I would have signed off on Apollo 11."** Honest, and it made me trust the writer.
- **"The code told me what was decided. It rarely told me why."** Clear and human.

## 4. The opening

Yes, it hooks me, cold or not. A tired programmer's hope note is exactly what I came for. The grey box above it ("Draft. This post is my own view... commit b2608ca") is the opposite: if that stays on the page, it is the first thing I see and it is paperwork.

## 5. Code, tables and figures

There are no figures, and I missed one: a photo of the listing page with the HOPE HOPE HOPE comment would be the single best picture for this post. I read every quote that was plain English (HOPE, REMOTE, KLUMPP, PLEASE, MEANINGLESS). I skipped `STORE R SCALED AT 2(+24) M.` The quotes themselves are short enough for a phone. The long file names are not; they will wrap badly.

## 6. Length

The length is right. Having read the series, I finish. Cold, I would stop at the second or third bullet of "Hurdle after hurdle", and if I survived that, I would skim "What stayed" and jump to the last line.

## 7. Claims that felt asserted rather than shown

- "We still deal with time the way they did, and we still recover the way they did." Who is "we"? One everyday example (my phone, my car, a hospital monitor) would make me believe it.
- "No new language has made any of that easy." Stated flat, no example.
- "most of them were known before launch". A strong claim; here I only have the post title to take on trust.
- "A good programmer in 1969 had to be part mathematician." I believe it, but I was told, not shown.
- "It was not carelessness, because the limits were written down too." Writing a limit down does not by itself prove care. The Klumpp example nearly carries it; the "because" overreaches a little.
- "sheer will and stubbornness". I like the phrase and it is the owner's voice, but what follows it shows care and limits, not stubbornness. The stubbornness is really in the paragraph before.

## 8. The ending

Half works. I like being left with a question, and "another sixty years" is a good frame. But the question turns on the word "architecture", which is the part I understood least, so I cannot even start to answer it. It also feels abrupt after two short lines. One sentence of the owner's own guess, or the question put in plainer words (what will still be done the way they did it?), would let me walk away thinking instead of puzzled. The series opened this post with a person hoping; the ending has no person in it.

## 9. Top 5 fixes

1. **Rewrite the hurdle bullets in plain words first, jargon second.** For example: "Numbers with no decimal point. The programmers had to keep track of where it belonged themselves, in a comment." Drop or swap the `STORE R SCALED` quote. Fix the radar sentence: "a radar that was not needed for the landing was using up about that much".
2. **Make "What stayed" concrete.** Replace the run of five abstract sentences with one picture: what the computer did when the alarms came (dropped the least important jobs, restarted, picked up where it was), then say that a modern car or aircraft still does the same. Say who "we" is.
3. **Move the file names and line numbers out of the sentences** (make the quote itself the link, or use a footnote). Keep the post titles. Explain or remove "Travel tips!".
4. **Give the ending a foothold.** Either add the owner's one-line guess, or reword the question without "architecture", and tie it back to the margin note so it ends with a person.
5. **Help the cold reader in two places:** half a sentence for "woven into wire" at first use (the program was literally threaded by hand through magnets), use the same words instead of "the rope" at the end, and move the "Draft / commit b2608ca" box to the bottom. Add the photo of the HOPE HOPE HOPE line if one exists.
