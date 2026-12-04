# Two Thousand Words, Many Tenants: sentence review (2026-12-04)

Source: `blog/08-many-tenants.md`. Brief: `blog/reviews/sentence-reviewer.md`. Line numbers are .md lines. The tenant table, code blocks, comments, the iframe and the tail are not reviewed.

## Measurements

| sent | mean | med | >30 | >40 | max | ease | grade | pass | nom% | hedg | th/it | par/s | tell |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 111 | 16.9 | 16 | 11% | 4% | 52 | 61 | 9.0 | 13 | 2.4 | 14 | 2 | 0.27 | 0 |

What stands out: the cleanest of the three posts. Mean and grade sit inside the benchmark; 11% over 30 words is just above the 10% target. Four sentences go past 40 (L64 at 52, L157 at 48, L153 at 43, L173 at 42), and each is a list of facts that splits easily. The flagged "It is shared anyway." (L60) is a false alarm: a four-word passive that is one of the best lines in the post.

## Pass 1: vivid or murky

### Best five

1. L50 "In the lunar module's computer, one word of working memory had three names." A puzzle in the first line, with a concrete object.
2. L50 "Nobody minded, because the three never needed the word at the same time, and the programmers wrote that down beside it." People, a rule, and where they wrote it.
3. L60 "It is shared anyway." Four words after a quoted "ESSENTIALLY UNSHARABLE" do more than any adjective could.
4. L119 "When two overlaid tenants run at once, no alarm names the cause; one overwrites the other, and the trouble shows up later, somewhere else." The reader can see the failure happen.
5. L125 "Apollo 11 flew with a known overlay conflict and a way of working around it, and the fix waited for the next version." A plain statement of a striking fact.

Runners-up: L115 "Nobody names a VAC-area word; a job just gets one." and L155 "A "CD" was a punched card, one line of source."

### Murkiest ten

1. **L60** "`TLAND` heads a block of 128 words headed "W-MATRIX PADLOADS": landing targets loaded into the computer on the launch pad (lines 1353-1357)."
   Rewrite: "`TLAND` starts a block of 128 words headed "W-MATRIX PADLOADS", landing targets loaded into the computer on the launch pad (lines 1353-1357)."
   Reason: "heads ... headed" in one clause; the colon makes the gloss look like a new idea.
2. **L60** "On our reading, those numbers had to sit undisturbed in `W`'s words until the landing, so the rendezvous matrix could not be built there until the landing data was finished with."
   Rewrite: "On our reading, those numbers had to sit undisturbed in `W`'s words until the landing, and only then could the rendezvous matrix be built there."
   Reason: "until ... until" and a trailing "finished with".
3. **L64** "The memory was magnetic core, which keeps its contents with the power off, and the computer's restart design relied on that."
   Rewrite: "The memory was magnetic core, which keeps its contents with the power off. The computer's restarts depended on it."
   Reason: "restart design relied on that" is abstract; "that" points at a clause.
4. **L68** "There was nowhere near enough room to give every variable its own word for the whole flight."
   Rewrite: cut it, and let the count make the point (see Missed awe for the L68 rewrite).
   Reason: "There was" opener that tells; the number that shows comes a sentence later.
5. **L103** "A word's *tenants* are the groups of names on it used by different code."
   Rewrite: "We call each group of names that different code uses on one word a *tenant*."
   Reason: the defining sentence for the post's key term reads backwards; "on it used by" stacks two prepositions.
6. **L103** "The methods notes say which way each error runs."
   Rewrite: "The methods notes say whether each shortcut makes our counts too high or too low."
   Reason: "which way each error runs" is jargon for a general reader.
7. **L105** "By that measure 623 of the 1,737 words the lunar module's code uses by name (36%), and 722 of the command module's 1,694 (43%), had two or more tenants."
   Rewrite: "By that measure, two or more tenants shared 623 of the 1,737 words the lunar module's code uses by name (36%), and 722 of the command module's 1,694 (43%)."
   Reason: subject and verb sit 25 words apart with four numbers between them.
8. **L121** "Some of the planned exclusions were enforced by the flight code itself."
   Rewrite: "The flight code itself enforced some of the planned exclusions."
   Reason: passive with a known actor. Same fix at the end of the paragraph: "People checked the rest, in review and in simulation."
9. **L139** "Which tenant may use the word depends on how the matrix is being used at the time."
   Rewrite: "Which tenant may use the word depends on what size `W` is at the time."
   Reason: "how the matrix is being used" is vague; the two quoted headings just showed it is about the 9X9 and 6X6 sizes. (Check with the author that size is the whole rule; if not, keep the original.)
10. **L153** "The same happens across a whole overlay."
    Rewrite: cut it, and start the next sentence "Across a whole overlay, too: a flag for the landing displays, `TRAKLATV`, is tagged PRM, and four other tenants share its word." Or simply cut.
    Reason: "The same" points back at a sentence two lines up and promises an overlay-wide example that turns out to be one flag.

### Missed awe

- **L115, last sentence.** "This is the sharing that ran out during the Apollo 11 landing, and Math Against the Clock explains the 1201 and 1202 alarms it produced." The link from this nearly empty bank to the most famous moment of the landing sits at the end of a paragraph, after "a job just gets one". Lead with it: "The 1201 and 1202 alarms during the Apollo 11 landing came from this bank." Then say what lives there.
- **L68.** "The lunar module program names 1,520 things in erasable memory, many of them several words long." Put the 2,048 next to it so the reader does the sum: "The lunar module program names 1,520 things in erasable memory, many of them several words long, into 2,048 words."
- **L157.** "a constant loaded on the pad, `TOOFEW`, had come to share the throttle's word, making one alarm unreliable" is the most alarming fact in the section and sits in the middle of a 48-word sentence. Give it its own sentence (see Long sentences).

### Score

**4 / 5.** The three-name word, the "unsharable" word that is shared, and the anomaly reports give the reader real objects and people; L99 to L105 slip into counting method and stacked numbers.

## Pass 2: clarity and sentence quality

### Long sentences (over 35 words)

- **L64** (52). "Everything in the computer that changed during a flight lived in 2,048 words of *erasable* memory: where the spacecraft was, how fast it was going, which program was running, what the crew had typed. That is about 4 KB counting each word's parity bit (The Fourth Astronaut describes both of the computer's memories)." Moves the list after the verb so the subject and "lived" are adjacent.
- **L103** (37). "Our grouping is coarse. Names used in the same source file, or declared the same data with `=`, count as one tenant. The source files are large, so where two variables share a file we merge them."
- **L111** (39, Rankin quote). Keep. The quotation is the sentence and must stay whole.
- **L117** (36, E4). "E4 has no numbered overlays. Its header says it "IS, FOR THE MOST PART RESERVED FOR PAD LOADED AND UNSHARABLE ERASE." (line 1010), and its sharing comes from a few sections laid over others by name."
- **L125** (36, Garman). Keep; one person, one month, one quotation. It reads as one breath.
- **L153** (43). "In the lunar module, 23 names tagged "cannot be shared" sit on shared words, every one by an overlay the file plans. The file keeps track of the clash by name: "CANNOT SHARE WITH L.A.D." (line 2405), L.A.D. being the landing displays."
- **L157** (48). "In May 1970 a TRW review of a later revision, Luminary 163, found that a constant loaded on the pad, `TOOFEW`, had come to share the throttle's word. That made one alarm unreliable. The review reported "several erasable memory conflicts which prejudice the operational capability of the program" (Norton, TRW)."
- **L173** (42). "FORTRAN's `COMMON` and `EQUIVALENCE` statements let programmers place variables on the same storage. Linkers for small microcontrollers, such as Keil's for the 8051, work out from the call tree which functions can never be active together, and overlay their variables automatically."

### Stumbles

- **L60** "On our reading": the only hedge on a reading of the code in the opening. If the reasoning is solid, drop it; if not, keep it but move the sentence after the line 1595 quote, which is the stronger evidence.
- **L66** "for E3 to E7 the code had to select the bank first" then "The interpretive language ... did that selecting": "selecting" as a noun is a small snag. "did that for the programmer".
- **L99** "the lunar module file tags 77 PRM and 152 TMP of its 1,520, the command module 99 and 356 of 1,550." The second half drops its verb and its tag names. "...the command module file tags 99 PRM and 356 TMP of its 1,550."
- **L103 to L105**: the method comes before the reader knows why it matters. Consider putting L105's headline result (36% and 43%) first, then the method.
- **L113 to L117**: the section is "Two kinds of sharing", but the reader meets the first kind (VAC areas) and the second (overlays) without either being named as a kind. L119 "The two kinds fail differently" then refers back. Name them as they arrive: "The first kind is lending..." / "The second kind is overlays...". (Keep it to the post's own terms.)
- **L123** "They did not catch everything first time." "They" last referred to "people" at the end of L121, two sentences and a code quote earlier. "The reviewers did not catch everything first time."
- **L139** "The file shows another dividing line: `W` is not always its full size." Colon setup and a vague "dividing line". "The file shows that `W` is not always its full size."

### Rhythm

- **L121**: four sentences in a row open "The [noun] ..." ("The extended verbs...", "The system tests...", "The landing program...", "The rest of the plan..."). It reads as a list, which it is; consider making it one: "The extended verbs run one at a time...; the system tests refuse...; the landing program shuts down...".
- **L123 to L125**: "In March 1969", "In May:", "In June 1969". A chronology, so the repetition is honest; to vary one, change "In May:" to "Two months later:" (March to May, as the post dates them).
- **L169 to L175**: four short paragraphs in a row, each two or three sentences, each ending on a summary. The section reads as a lecture after a post that showed.

### Tells

- **"What it teaches"** (heading, L167) and **L173** "The question is the one in the Apollo margins: who else is using this word, and when?" TED-talk lesson plus colon setup at the end of a section. The question itself is good; drop the frame: "Who else is using this word, and when? The Apollo programmers wrote the answer in the margins."
- **L171** "the conditions sat in the one file everyone had to edit, not in a separate design document." A "not X" construction. Cut the last clause: "the conditions sat in the one file everyone had to edit."
- **L139** "The file shows another dividing line:" colon setup (see Stumbles).
- **L60** "It is shared anyway." A punchy short line, but only one, and it is earned. Keep.
- **L111** "The lab's own estimate was higher." Short opener, earned by the quote that follows. Keep.

### Score

**4 / 5.** Clear in the opening and in the anomaly-report section; the method paragraph (L103), the stacked counts (L99, L105) and the lecture ending are where a non-programmer would slow down.

## Top five changes, in order

1. Bring the 1201/1202 link forward in L115, and set 1,520 names against 2,048 words in L68.
2. Split the four 40-plus sentences (L64, L157, L153, L173), giving `TOOFEW` its own sentence.
3. Rewrite the tenant definition (L103) and move the 36% and 43% headline ahead of the method.
4. Fix the passives and pronouns in L121 and L123 ("The flight code itself enforced", "The reviewers").
5. Drop the lesson framing at L167 to L173 and the "not in a separate design document" clause (L171).
