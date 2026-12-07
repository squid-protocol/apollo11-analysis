# Proofread: My Closing Thoughts, in the Margins

Draft: `blog/20-closing-thoughts.md` at commit c3b0cdc, read 2026-12-06. Review only; the draft was not edited. One pass. Line numbers are the `.md` file's.

Checks run:

- `python3 -I tools/check_quotes.py <virtualagc> blog/20-closing-thoughts.md` last line: `-- blog/20-closing-thoughts.md: 6 quotes/blocks verified, 0 failed`.
- The six GitHub line links: the `#L` number matches the link text in all six (188, 1065, 91-92, 54, 1362, 278). I also read each line in the checkout; each holds the quoted text.
- Internal links: all eleven targets exist (`04`, `08`, `09`, `10`, `12`, `13`, `15`, `17`, `19`, `00`, `how-this-was-made.md`, `methods/index.md`, `methods/glossary.md`). Link texts match the targets' front-matter titles. "Travel tips!" is the short form three other links in the series already use.
- Spelling is American throughout. No typos, doubled words or unbalanced quotes or brackets found.

## Objective fixes

| # | Line | Before | After | Why |
|---|---|---|---|---|
| 1 | 38 | In Program Alarm I wrote that I am not sure I would have signed off on Apollo 11. | In [Program Alarm](04-program-alarm.md) I wrote, "I am not sure I would have signed off on Apollo 11." | Tense slip ("wrote that I am"). The sentence is word for word in Program Alarm line 284, period included, so a direct quotation fixes the tense without choosing between "am" and "was" for the owner. The bare title also reads as plain words here; every other post title in the piece is a link. (If the owner answers the OWNER note on line 39, this sentence may change anyway.) |
| 2 | 16 | Every line of code quoted here is quoted in an earlier post, named beside it, and links to its line | Every line of code quoted here is also quoted in an earlier post, which is named beside it, and each links to its line | "named beside it" has no clear subject (the line or the post?), and the three-part list is not parallel (is quoted / named / links). |
| 3 | 31 | `... #L91-L92)).` | add the post, in the form bullet 2 uses: `...#L91-L92); [Every Bit Had a Price](15-every-bit-had-a-price.md)).` | The Draft box promises the earlier post is "named beside" every quoted line. This quote names none. It is quoted in Every Bit Had a Price. |
| 4 | 38 | `... #L54)), and left it open` | add the post: `...#L54); [Carry On](12-carry-on.md)), and left it open` | Same promise, same gap. The quote is from Carry On; the Carry On link three sentences later is attached to a different claim. |
| 5 | 30 | (bullet 3 has no citation at all) | end the bullet with `([A Computer Inside the Computer](09-computer-inside.md)).` and take that link out of bullet 1, or leave it in both | Broken parallel: four of the five bullets cite a post or a line, this one cites nothing. The post it summarizes is cited in bullet 1 instead, where it supports only the 99% figure. |
| 6 | 59 | as it retired fixed point and the rope | as it retired fixed point and the program woven into wire | "the rope" is never introduced in this piece; lines 20 and 47 say "woven into wire". A reader who lands here cold has no referent. (Alternative: gloss it once at line 20, "woven into wire, the rope memory".) |
| 7 | 32 | by Don Eyles's estimate | by the estimate of Don Eyles, who wrote the landing code, | Named with no identification. Program Alarm introduces him; this piece does not. Wording of the gloss is the owner's; take it from Program Alarm. |
| 8 | 55 | Margaret Hamilton's account | (add a short identification, as "Never Would Happen" gives it) | Same: named cold. |
| 9 | 41 | names the man who chose the number | (add who Klumpp was, in a few words, as Carry On does) | Same. Note Carry On's own "Before publishing" list still has "Klumpp's role: confirm R-695" open, so keep the gloss no stronger than Carry On's text. |
| 10 | 36, heading 34, and line 8, 70, 72 | red-lining | redlining | American dictionaries (Merriam-Webster) close the word: redline, redlining. The series has no other use to match. It is the owner's phrase, so the owner decides; if changed, change the heading and the body together. |

Bullets under "Hurdle after hurdle" (lines 28-32), summary of the pattern check: the bold labels are all short noun phrases, which holds. The citations do not follow one pattern: bullet 1 two posts, no line; bullet 2 line, then post after a semicolon; bullet 3 nothing; bullet 4 line only; bullet 5 post only. Fixes 3 and 5 bring every bullet to "line if there is a quote; post always".

Checked and left alone:

- "Twenty-five" (line 38) is correct at a sentence start; the series writes "25 faults" only mid-sentence.
- "fifteen posts" and "sixty years" match the series ("all fifteen posts" was the old footer of post 15; "nearly sixty years ago" is in post 15's closing).
- "fixed-point numbers" (adjective, hyphen) and "fixed point" (noun, open) match the series.
- "Moon" and "lunar module" match the series.
- Logical punctuation: the period inside "MEANINGLESS." and inside `2(+24) M.` belongs to the source in both cases (CONIC_SUBROUTINES.agc line 92, SERVICER.agc line 1065). Do not move either.
- "[FILE.agc, line N]" is the series' most common citation form.
- The Draft box, the `<p class="track">` line, the footer form ("**Back to the start:**" with a backslash break and a one-line teaser) and the first Sources line match the sibling posts.

## Judgment calls (for the owner)

1. **Line 36, pseudo-cleft.** "What I found was more like red-lining a race car." The house rules ban pseudo-clefts. Plain form: "I found something closer to red-lining a race car." It is built on the owner's phrase, so listed here.
2. **Colon setups before quotations** (lines 29, 31, 41 twice). "the only record of its scale was a comment:", "The warning sits in a routine's header:", "names the man who chose the number:", "it asked:". Four in about 300 words. Carry On uses the same colon before the Klumpp line, so the series tolerates it once; four reads as a habit. The cheapest to drop is "it asked:" (use a comma). The list colons on lines 47 and 55 are ordinary and fine.
3. **Line 41, "This was a show of sheer will and stubbornness. It was not carelessness, because..."** This is "X, not Y" across two sentences, close to the banned "not X but Y". Already on the owner's list as keep or cut; this is one more reason to weigh.
4. **Quoted comments are styled two ways.** Three are in code type (lines 20, 29, 41: TEMPORARY, STORE R, KLUMPP) and three in quotation marks (lines 31, 38, 41: MEANINGLESS, QUITE REMOTE, PLEASE ENABLE ENGINE). The series puts a comment on its own in quotation marks (The People in the Code) and uses code type when the instruction is shown with it (Carry On). All six here are comments alone. If made uniform, rerun check_quotes afterward.
5. **Line 26, "this spacecraft".** No spacecraft has been named yet, and there were two. "a spacecraft" or "the lunar module" would be exact. "impressively difficult" is the owner's phrase and stays.
6. **Line 20, "It flew to the Moon. The comment did not."** "It" has to reach back past the citation to "one call". "The call flew to the Moon." removes the stumble.
7. **Line 20, jargon.** "The assembler" and "woven into wire" arrive in one sentence with no gloss. A cold reader needs about six words: the assembler is the program that turned the typed code into the numbers the computer ran. The glossary has "core rope" but no entry for "assembler" or "watchdog".
8. **Line 51, jargon and passives.** "Memory is owned before flight" is the hardest sentence in the piece for a lay reader (owned by whom?). "A watchdog forces a restart" uses a term the piece does not explain. The three passives in a row hide who acts, though here that is nearly the point (it is true of them and of us).
9. **Line 30, "vectors".** Unexplained. "Multiply two vectors" is how the series says it, so leave it unless the owner wants "the three-part numbers that describe a position or a speed".
10. **Line 55, agreement.** "How the series was made, and how much AI went into it, is on its own page." Two subjects, singular verb. Defensible because the commas make the second an aside; "are on" is safer.
11. **Line 3 and post 15's footer use the same sentence.** "What fifteen posts of reading old code left me with." is this post's subtitle and also the teaser under "Next:" in post 15, so a reader meets it twice in two screens. See the sibling notes below.
12. **Take-home placement.** The piece's own claim (time and recovery still demand the same architecture) is in the fifth section, line 51. For a closing essay that order is a fair choice; noted only because the brief asks.
13. **AI-writing tells.** No cluster of three within 100 words. Single instances only: the short contrast pairs "It flew to the Moon. The comment did not." (line 20) and "The code told me what was decided. It rarely told me why." (line 55), and the paired headings "What changed" / "What stayed". Not worth acting on.

## The two sibling changes in the same commit

**`19-would-we-build-it-differently.md`, footer (lines 277-278).** Form is right: "**Next:**", linked title matching the front matter, backslash break, one-line teaser. One difference from the other footers: every other teaser is a concrete hook from the next post ("Two weak pushes in a row from the only engine off the Moon..."), and this one is the next post's subtitle repeated. A hook in the series' manner would come from the closing post's first paragraph (the `TEMPORARY, I HOPE HOPE HOPE` comment that stayed behind on paper). Judgment call, not an error.

**`00-introduction.md`, the "Closing." entry (lines 64-66).**

- The bullet itself matches the track entries: linked title, colon, lower-case gloss, period.
- Each of the other four labels is followed by a question on the same line ("**The machine.** What did the hardware refuse..."). "**Closing.**" stands alone. Either accept it as the one exception or give it a question.
- Line 33 of the introduction still says "a closing pair holds the methods up against today's practice", meaning the two "Judged today" posts. With a section now labeled "Closing." below it, "closing pair" points at the wrong thing. Objective consistency slip caused by this commit; suggest "a final pair" or "a last pair" on line 33.
- "what the teardown left me with" is first person in a map whose other entries are not. The introduction does use "I" twice elsewhere, so it is not out of voice.
- There are now two blank lines before the `---` (lines 67-68). Harmless in the build; one is enough.
- `blog/README.md` still describes "A 16-post series (an introduction, three tracks of four or five posts, and a closing pair)" and its table stops at post 15. Not part of this commit's brief, but it is now one post behind.

## Reader test

| # | A first-time reader asks | Answered? | Where |
|---|---|---|---|
| 1 | What was so hard about this software? | Yes | "Hurdle after hurdle", five bullets (lines 28-32) |
| 2 | Were they careful or reckless? | Yes, as the author's view | "Red-lining a race car" (lines 36-41). The author's own verdict on signing off is still the open OWNER note on line 39. |
| 3 | What is different for programmers now? | Yes | "What changed" (lines 45-47) |
| 4 | What is the same now? | Yes, briefly | "What stayed" (line 51). The answer leans on three terms a cold reader may not have (priority, owned memory, watchdog); the linked post carries the detail. |
| 5 | Who wrote this, what is "this teardown", and where do I start? | Partly | "This teardown" is used from line 22 with no sentence saying it is a series of posts on the Apollo 11 code; the reader learns it from the subtitle and the footer link only. The author is never named, which matches the other posts. |

Also unanswered by design: the closing question (line 61). The owner's list already carries that choice.

## Content notes (flagged, not changed)

1. **Line 28, "booked two and three times over".** Travel tips! reports that 30% (lunar module) to 35% (command module) of the 2,048 words were shared by two or more jobs, and its opening example is one word with three names. "The working memory was booked two and three times over" reads as all of it. Line 47 then says "booked three times over", which is stronger again and does not match line 28. Suggest the fact-checker rule on both.
2. **Line 28, "99% of the memory they had".** A Computer Inside the Computer says 99% of "program memory" (the fixed 36,864 words). The same bullet then turns to "working memory", so the unqualified "memory" could be read as both kinds.
3. **Line 38, "found a hole in his own code".** Carry On names the author of the monitor (Miller, from line 35 of the file) and says he "left it open and wrote down the cure". "His own code" is consistent with that; noted only because the draft adds "own".
4. **Line 38, "most of them were known before launch".** The Bugs That Flew says "most reported before launch" (19 of the 25, per its editor's note). "Known" is the word that post's review dropped from its subtitle on 2026-12-05. Consider "reported".
5. **Line 41, "Before it tried again to light the one engine".** The Only Way Home says the new countdown "hands the decision back to the crew a second time" with Verb 99. Consistent.
6. **Line 20, line 188.** The People in the Code cites the same comment as lines 187-188. The comment text sits on line 188 alone, so 188 is right; the two posts simply differ.
7. **"fifteen posts" (line 3).** Consistent with the old footer of post 15 ("all fifteen posts", not counting the introduction). The README counts 16 pieces with the introduction. No change needed, but the owner should know both counts are in circulation.
8. **Line 32, "about 13%".** Matches Program Alarm ("left about 13% spare... taking about 13%. These are Eyles's estimates, not measurements").

## Proposed "Before publishing" entry

- [ ] 2026-12-06 proofread (blog/reviews/post16-closing-thoughts-2026-12-06/proofread.md): 10 objective fixes (the "wrote that I am" tense slip, the Draft box sentence, two quotes and one bullet with no post named, "the rope" undefined, Eyles, Hamilton and Klumpp not introduced, "red-lining"), 13 owner calls (one pseudo-cleft, four colon setups, mixed quote styling), "closing pair" in the introduction now ambiguous, and two content notes for the fact-checker ("booked two and three times over", "known before launch"); check_quotes 6 verified, 0 failed.
