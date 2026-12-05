# Track review: The machine (posts 01-05), 2026-12-05

One reviewer using four lenses: general reader, publisher, HN skeptic and sentence reviewer. Commit 29539f3, branch integrate-2026-12-03. I read the print copies (blog/proof/01-05) and checked the .md sources for folds, figures and links. I skimmed the 12-04 per-post reviews and the round-2 framing reviews, and I don't repeat points they settled. Owner decisions are not re-argued; where one of them costs something, I say so.

sentence_stats.py --flag, summary:

| Post | Sentences | Mean | >30 words | >40 | Max | Flagged |
|---|---|---|---|---|---|---|
| 01 Fourth Astronaut | 218 | 15.6 | 9% | 0% | 38 | 5 |
| 02 Computer Inside | 136 | 16.0 | 7% | 0% | 39 | 3 |
| 03 Travel tips! | 124 | 15.9 | 7% | 1% | 48 | 5 |
| 04 Every Bit | 139 | 15.3 | 3% | 0% | 34 | 0 |
| 05 Math Against the Clock | 188 | 16.0 | 4% | 0% | 36 | 2 |

The tool found no stock AI tells in any post. Every post is inside the house targets, apart from one 48-word sentence in 03. The problems in this track are structural, not sentence length.

---

## 01 The Fourth Astronaut

**Verdict: ready with changes.** It is a strong tour of the machine. But its subtitle promises the flight track's question, two pseudo-clefts and a "not X. It was Y" survived, and section 4 reads as an orphan in print.

**Title and subtitle.** The title is good and the BBC card earns it. The subtitle "What was this computer, how did the crew talk to it, and how much of the flying was it trusted with?" now overlaps the next track. The three-track pass dropped the trust sentence from the body because "The flight track carries it" (Before-publishing note), but the subtitle still asks it. The body answers "what was it" and "how did the crew talk to it". The machine track's question (what did the hardware refuse, what did they build) appears only in the two lines after the figure. **Should:** "What was this computer, what did its hardware refuse the programmers, and how did the crew talk to it?" (01's subtitle is not one of the owner-protected ones.)

**Opening.** "Each of Apollo 11's two guidance computers held its programs in 72 KB of memory, woven into wire before launch and impossible to change in flight. Would you go to space armed with less than one emoji's worth of data?" The emoji comparison is the owner's and it works on a phone. Its cost: an HN reader will flag a rhetorical-question opener, and "emoji's worth of data" holds only for the picture (the post concedes that an emoji is 4 bytes). The third paragraph sets up the track well: "Like any crewmate, it had limits. The first stretch of this series is about those limits, and about what the programmers built to get around each one." It promises more than 01 then delivers, though. 01 is the tour, and the limits arrive in posts 02-05. One clause would make that honest: "...around each one. This post is the tour; the next four take the limits one at a time."

**Body.** The argument in one sentence: a computer smaller than a picture of a rocket ran the whole flight, through a two-number grammar the crew typed. Two places stall a general reader:
- Section 6's statistics run: "The Pinball file is the second-largest of Luminary 099's 89 source files. It has 2,460 lines of code, not counting blank lines and comments, plus a noun table of 589 more. Together that is about one line in every thirteen of the whole program." Three numbers, and only the last one means anything to a reader. Keep "about one line in every thirteen of the whole program" and move the rest to methods.
- Section 7's twelve numbered phases. This is the longest stretch of list in the track. Phases 3, 4, 5, 9, 10 and 11 are a timestamp, a program number and a burn size each. The memorable parts are the Saturn takeover code, P37, P68 and SURFFLAG ("BYPASS MASS MESS"), P72-P75 and P67's "let go". **Should:** put phases 4, 5, 9, 10 and 11 in a "For the curious: the full timeline" fold, or shorten each to a line under the animation.

Where an engineer objects: "Her team planned for every failure they could imagine, and tested until the plan held" is hagiographic, and the flight track shows a known overlay conflict that flew (03, LNY-81). Write "Her team planned for the failures they could imagine and tested against them." Also, "no files, no disk and no text" makes "no text" ambiguous. Did it have no character set, or no screen? Write "no files, no disk, no screen".

Folds: the verb/noun fold is well chosen. It is reference material, and the main text keeps the one example (V16 N68) that matters. The "Try any pair yourself" sentence ends in a colon that points at a widget the print copy can't show. Fine on the web.

**Closing and footer.** "POOH is the idle program. The rest of the way down belongs to the parachutes. / For eight days the computer had timed and steered the spacecraft's own engine burns, flown most of the descent and steered the re-entry. Its last act was to let go." The Before-publishing note says the closing was "reordered to end on the parachutes after the owner's 'let go' line", but the source (md lines 520-522) still has the parachutes first. Either the note or the text is wrong. Ending on the parachutes is stronger, and "let go" then lands as the turn rather than the moral. Swap the order: summary sentence, "Its last act was to let go.", then "POOH is the idle program. The rest of the way down belongs to the parachutes." The footer ("Thirty-one lines of navigation code that change language four times.") is the best teaser in the track.

**Sentences.**
1. "The AGC was not a lone box. It was the brain of the primary guidance, navigation and control system." This is "not X. It was Y", banned by house style. Rewrite: "The AGC was the brain of a larger system, the primary guidance, navigation and control system." (**must**)
2. "What that display meant on the way down is Program Alarm." This is a pseudo-cleft. Rewrite: "Program Alarm tells what that display meant on the way down." (**must**)
3. "...LETABORT (THE_LUNAR_LANDING.agc:303-305); what clearing it means is The Only Way Home." Another pseudo-cleft. Rewrite: "...LETABORT. The Only Way Home explains why clearing it matters." (**must**)
4. "...stamped with the date it was assembled: 16:27 on 14 July 1969, two days before launch." This is a colon setup, a 24-hour time against the house style of US Eastern "4:27 PM", and it is flagged at 38 words. Rewrite: "The printout we read today is stamped 14 July 1969, two days before launch; it was assembled at 4:27 PM." Confirm that the stamp is Cambridge local time before writing "Eastern". (**should**)
5. "Hugh Blair-Smith, who was there, remembered 'white-haired ladies…', and many had come from the local textile industry and the Waltham Watch Company (Ken Shirriff's history). Machines pointed them to the next ring." The first sentence joins a first-hand memory to a secondary claim, and "them" could mean the ladies or the wires. Rewrite: "Hugh Blair-Smith, who was there, remembered 'white-haired ladies…'. Many had come from the local textile mills and the Waltham Watch Company (Ken Shirriff's history). A machine showed each weaver which ring to thread next." Also cut "so the program had to be finished long before launch". It repeats the Tomayko quote just before it. (**should**)

Also: "The 4 KB of working memory was different: ordinary magnetic core…" is a colon setup. Use "The 4 KB of working memory was ordinary magnetic core, rings that could be flipped either way…". The video's size is given twice, in section 1 ("about six times") and section 7 ("six times the size"). Keep the owner's "I failed" joke in section 7 and cut the section 1 mention.

**Figures.** The rocket, the 72-square memory picture, the log bar chart, the four-computers diagram, the loop, the rope miniature and the mission video are all the right ones. Section 4 ("What it did all day") is one sentence plus the loop figure. On the web it works. In print, and for anyone whose SVG fails, it is an orphan heading. Add one sentence that ties the loop to the track: "That fixed beat, two seconds during powered flight, is what Math Against the Clock is about." The figure caption already points there, but readers don't read captions. The track's 16-versus-15-bit fact lives only in footnote 2, yet 02 and 04 say "15-bit word" without explaining (see Track).

**Top 5 fixes.**
1. Remove the "not a lone box" construction and the two pseudo-clefts (**must**).
2. Change the subtitle so it asks the machine question, not the flight track's trust question (**should**).
3. Fold or shorten five of the twelve flight phases (**should**).
4. Make the closing order match the note: "let go" first, then the parachutes (**should**).
5. Put "16 bits, one of them a check bit" in the main text so that 02 and 04's "15-bit word" has a home (**should**).

---

## 02 A Computer Inside the Computer

**Verdict: ready with changes.** It has the clearest argument in the track, but the third paragraph re-runs 01's map of the track before the thesis arrives.

**Title and subtitle.** "How do you navigate by vectors on a computer that cannot multiply them?" The post answers exactly this. Keep both.

**Opening.** Paragraph 1 is a fine hook: "In 31 lines it changes language four times." Paragraph 2 decodes EXIT / TC POLY / TC INTPRET clearly. Paragraph 3 then stalls: "Memory was the bottleneck… (The Fourth Astronaut describes the rope)… (Every Bit Had a Price)… (Travel tips! How to visit the Moon when your memory budget says no!)… It reads like a survival story. Drop a skilled programmer in the wilderness with a knife and some string…" That is three sibling links and a recap of the other posts, which 01's "Four tricks" list already gave. The reader who came from 01 reads it twice, and a cold reader gets a table of contents. **Should:** cut it to "Memory was the bottleneck. The two programs that flew filled 99% of a program memory woven into wire before launch. The hardware had no instruction for multiplying two vectors, and navigating to the Moon is mostly vector arithmetic. It reads like a survival story. Drop a skilled programmer…" Then paragraph 4 ("The most ambitious tool was a whole second computer") comes straight after the knife and string, which is where it belongs.

**Body.** The argument in one sentence: they wrote a slower, vector-minded machine in software because it saved a tenth to a third of the memory, and they paid in time only where time could be spared.

Where a general reader stalls: "The code's own note agrees: the two-word multiply, which each cross product calls six times, takes '49 MCT = .573 MS.' (INTERPRETER.agc, line 939), at 11.7 microseconds a memory cycle." MCT is never expanded, and the sentence makes the reader do the arithmetic. Also the decode fold's "subtract one from each (codes are stored plus one, so that zero is free to mean EXIT)". It is fine inside a fold.

Where an engineer objects:
- "Java's virtual machine and Python's bytecode… work the same way, though mostly so that programs can move between computers." HotSpot compiles to native code, and CPython's bytecode is not there for portability. Rewrite: "Java's virtual machine and Python's bytecode use the same mechanism, for different reasons." (**should**)
- "TC POLY is real machine code, a fast routine for a polynomial (the one Every Bit Had a Price describes)." 04 shows POLLEY, the single-precision sine. POLY (INTERPRETER.agc:1039) appears in 04 only unnamed, behind the "HASTINGS POLYNOMIAL". A reader who follows the link won't find POLY. Rewrite: "(Every Bit Had a Price shows this kind of polynomial at work in the sine)." (**should**)
- "MIT sources credit the idea to Hal Laning" names no source. The Before-publishing item for the Laning citation is still open. (**should**, already logged)

Repetition inside the post: "about 1.4 words" per operation appears in "What it saved" and again at the end of "How it worked" ("about 1.4 words per operation (0.73 operations per word)"). The two-codes-per-word format is explained in both sections too. Keep both in "How it worked" and have "What it saved" say only "about 1.4 words on average (how, below)".

Folds: the savings model in a fold is right, because the headline range and the "our assumption" caveat stay in the main text. The one-word decode is right in a fold. The Glossary fold sits between "Try it" and "Then and now" and breaks the run to the ending. Move it below the ending, or drop it in favor of the series glossary that 01 links.

**Closing and footer.** "In 1977 Steve Wozniak did it again, with an imaginary machine called SWEET16 that ran inside the Apple II." This ends on a fact and lands. The footer teaser (TLAND on an "ESSENTIALLY UNSHARABLE" matrix) is good. In the footer and in paragraph 3, the full title "Travel tips! How to visit the Moon when your memory budget says no!" appears three times in one post. The owner keeps the title. In body cross-references, use "Travel tips!" after the first full mention.

**Sentences.**
1. "EXIT is not an instruction of the Apollo Guidance Computer. It belongs to an imaginary machine…" This is "not X. It is Y". Rewrite: "EXIT belongs to an imaginary machine that exists only in software, and means 'stop interpreting; what follows is real machine code'." (**must**, house style)
2. "Every interpretive operation pays for the dispatcher, the part of the interpreter that reads each operation and jumps to the native code that carries it out, before any arithmetic happens." The aside splits the verb from its time. Rewrite: "Before any arithmetic happens, every interpretive operation passes through the dispatcher, which reads the operation and jumps to the native code that carries it out."
3. The MCT sentence above. Rewrite: "The code's own note prices the two-word multiply, which each cross product calls six times, at '49 MCT = .573 MS.': 49 memory cycles of 11.7 microseconds."
4. "That imaginary computer has vectors, matrices and two-word numbers as basic types: VLOAD loads…, VXV…, MXV…, and UNIT…" is flagged at 37 words. Split after "basic types." and use "Its instructions say so: VLOAD loads…"
5. "Those two rates are our assumption, not a measurement, and the mix of operations decides where the truth falls." Keep the caveat but shorten: "Both rates are our assumption; the mix of operations decides where the truth falls."

**Figures.** The post has no figure apart from a 1,250 px iframe, which a phone can't use. The 12-04 publisher asked for a figure of the 63545 word. It is still the missing picture: one word split into two 7-bit fields, with the bits flipped. A static image of it, or a still of the viewer, would let a phone reader see "two instructions in every word". **Should.**

**Top 5 fixes.**
1. Cut paragraph 3's recap of the other posts (**should**).
2. Replace "EXIT is not… It belongs" (**must**).
3. Add a static figure for the word decode or the viewer, for phones (**should**).
4. Fix the JVM/Python line and the POLY cross-reference (**should**).
5. Remove the repeated 1.4-words and word-format explanations; move the glossary out of the run to the ending (**could**).

---

## 03 Travel tips! How to visit the Moon when your memory budget says no!

**Verdict: ready with changes.** This is the best-built post in the track: hook, rule, evidence, failure, ledger. The fixes are local.

**Title and subtitle.** They are the owner's and they deliver. "Triple-book" sets up both the TLAND word and the five-tenant word. The cost to note is that the long title is clumsy as a cross-reference in other posts (02, and 01's list). Use the short form there.

**Opening.** "Here is a travel hack for the truly broke. Book one hotel room for three guests whose stays never overlap." That is the clearest analogy in the track, and paragraph 2 makes it concrete at once (W / TLAND / AZIMUTH). "Nobody minded, because the three never needed the word at the same time, and the programmers wrote that down beside it." Good. The opening sets up the argument (a planned ledger, kept in the margins) and the closing pays it off.

**Body.** The argument in one sentence: with 2,048 words for everything, the programmers booked over a third of named memory to several jobs by flight phase, wrote the rules next to the names, and still let one known clash fly.

Where a general reader stalls: "Bank E1 looks almost empty on our map: 78 of its 256 words are used by name, each by one tenant. Yet its sharing is the kind that ran out during the Apollo 11 landing, and Math Against the Clock explains the 1201 and 1202 alarms it produced." The reader doesn't yet know what VAC areas are (the next sentence says), so "its sharing is the kind that ran out" comes before its explanation. Reorder: "Bank E1 looks almost empty on our map, with 78 of its 256 words used by name. Most of the bank holds the restart tables and the five VAC areas, scratch spaces the job scheduler lends to jobs while they run. Nobody names a VAC-area word; a job just gets one. Those areas ran out during the Apollo 11 landing; Math Against the Clock explains the 1201 and 1202 alarms that followed." (**should**) The open EDITOR note asks to label E1 "lent at run time" on the chart. Do it, because the text now points the reader at that white bank. (**should**)

Where an engineer objects: little. The method fold states its bias direction, Keil C51 is the right modern relative, and LNY-81 is the honest payoff. One HN pounce is that "More than a third of the working memory that Apollo 11's code names was shared" arrives in paragraph 2, before the reader learns that a "tenant" is a per-file heuristic. The fold covers it, and the draft note says "'Tenant' is our word". Acceptable.

Folds: both are well chosen. The method fold sits just before its headline number, and Rankin's 6-7 estimate makes a good curious aside.

**Closing and footer.** "The Apollo programmers had no such tool. They kept the rules next to the names, PRM, TMP, 'MAY NOT SHARE WITH SERVICER', 'DO NOT DISTURB THE ORDER', in the one file everyone had to edit." It lands, but the list in apposition after "names," reads as if PRM were a name. Use parentheses: "They wrote the rules beside the names (PRM, TMP, 'MAY NOT SHARE WITH SERVICER', 'DO NOT DISTURB THE ORDER'), in the one file everyone had to edit." The footer teaser (position as three plain fractions) is a good bridge into 04.

**Sentences.**
1. The 48-word sentence: "In May 1970 a TRW review of a later revision, Luminary 163, found that a constant loaded on the pad, TOOFEW, had come to share the throttle's word, making one alarm unreliable, and reported '…'". Split it: "In May 1970 a TRW review of a later revision, Luminary 163, found that a pad-loaded constant, TOOFEW, had come to share the throttle's word, which made one alarm unreliable. The review reported 'several erasable memory conflicts which prejudice the operational capability of the program' (Norton, TRW)." (**should**)
2. "We call each group of names that different code uses on one word a tenant." This is hard to parse. Rewrite: "When code in different source files uses names on the same word, we call each file's group of names a tenant." Then cut "The source files are large, so where two variables share a file we merge them", which says the same thing again.
3. "Here whole sections are laid on top of each other, overlays, because the programmers had worked out that their owners never run together." Rewrite: "Here whole sections, called overlays, are laid on top of each other, because the programmers had worked out that their owners never run together."
4. "So TLAND EQUALS W puts different data on the same word; it is not another name for the matrix." This is close to "X; not Y". Rewrite: "So TLAND EQUALS W puts different data on the matrix's first word."
5. "Sharing a word between two jobs requires knowing they never run together. The Apollo programmers could answer that because…" Nothing was asked, so "answer that" has no question. Rewrite: "…could know it because…"

Proof note: "W‘s" in the TLAND paragraph renders with a left quote (code span followed by an apostrophe). Check the HTML.

**Figures.** The tenants chart is the right figure. It needs the E1 label (above). The 1,150 px iframe needs the phone still that the 12-04 publisher asked for.

**Top 5 fixes.**
1. Reorder the E1 paragraph so VAC areas come before the alarms (**should**).
2. Label E1 on the chart (**should**).
3. Split the TRW sentence (**should**).
4. Clarify the tenant definition sentence (**should**).
5. Put the closing list in parentheses, and add a phone still for the memory map (**could**).

---

## 04 Every Bit Had a Price

**Verdict: ready with changes.** The opening is the most concrete in the track and the scale tables are excellent. The problems are a promise to 05 that 05 doesn't keep and a fold that cuts a sentence off at its colon.

**Title and subtitle.** The title is perfect. The subtitle is the owner's: "The lost art of computing with fixed decimal points, and all the weird issues that pop up with it." Cost to note: the post rightly says "binary point" everywhere, and an engineer will snipe at "decimal points" in the dek. Everything else delivers ("weird issues" = OVFIND, the 1 July clock, the sine's last bit).

**Opening.** "Type the distance to the Moon into a laptop, 384,400,000 meters, and add one millimeter. Python answers 384400000.001." This is a real hook: concrete, checkable, and it says what the post is about. Paragraph 2 explains floating point in plain words. Paragraph 3: "We have it that good and hardly notice. Honestly, I never appreciated floating-point computation until this article." The owner's voice is welcome, but "this article" is self-referential. "until I read this code" keeps the voice and points at the evidence. (**could**) Then "STORE R SCALED AT 2(+24) M." arrives within 250 words. Good.

**Body.** The argument in one sentence: with no floating point, every quantity got a hand-chosen power-of-two scale, and the programmers traded range for precision quantity by quantity, writing each choice in a comment.

Where a general reader stalls: the sine fold's "Take 30° as a fraction of a half-turn (1/6 is not exact in binary; the word holds 2,731/16,384)". It is fine in a fold. In the main text, "read together as one number with 28 bits of size" is an odd phrase. Use "28 bits for the size".

Where an engineer objects:
- "How much time the swap saved is measured in Math Against the Clock." **05 never mentions QUICTRIG or the sine.** I grepped every post and methods page. The note at the top of 04 ("its seconds are post 5's") shows this was planned but never written. Either add two sentences to 05's time-budget section with the QUICTRIG saving and a source, or end 04's sentence at "…digits the input never had." (**must**)
- "Every number it held was a fraction between minus one and one." Ones' complement and integer-as-fraction moved to methods; acceptable.
- I recomputed the sine steps in 14-bit arithmetic (tools/post4/spsin_machine.py constants). The table is right: 0.75012 and then 0.50012. A reader with a calculator who uses the rounded values shown will get 0.75006, because each product is truncated. One clause would head off the email: "(each product cut to 14 bits, so a calculator using these rounded values gets slightly different digits)". (**could**)

Folds: the scales fold creates a broken sentence. "The orbit integration's header lists them; each small number is a power of two, typed on the line above its 2:" With the fold closed, that colon points at nothing, and "typed on the line above its 2" means nothing without the code. The EDITOR note also says the tab-aligned block won't line up on a phone. Rewrite the lead-in to stand alone: "The orbit integration's header lists both sets, and the table below gives them in plain units." Move "each small number is a power of two, typed on the line above its 2" inside the fold. (**should**) The sine-steps fold and the three-terms fold are well chosen. The main text keeps the result ("two steps of its last bit high"; "three terms beat four textbook ones"), and the work sits behind the fold.

**Closing and footer.** "A laptop gives every number 64 bits and never asks. On the AGC the sine got one word and three terms, even during the landing, and the date got three words. / Precision is not a property of the mathematics. It is a budget you spend…" The owner's line stays. The sentence before it does the real landing, so the ending works. The footer teaser for 05 ("twenty tries at a fifth of a second each, on a computer that had to steer every two seconds") is accurate and makes the reader want to go on.

**Sentences.**
1. "A bit is a single 0 or 1. The AGC kept everything in words of 15 bits (The Fourth Astronaut describes the rest of the machine)." A reader fresh from 01's "words of 16 bits" sees a contradiction. Rewrite: "…in words of 15 bits, plus a check bit that arithmetic never sees." (**should**; see Track)
2. "The orbit integration's header lists them; each small number is a power of two, typed on the line above its 2:" This is the fold fix above.
3. "The phrase 'SCALED AT' appears 194 times in Luminary 099 and 68 times in Comanche 055, by our count, and the programmers wrote scales in other ways too." It ends the paragraph weakly. Rewrite: "By our count the phrase 'SCALED AT' appears 194 times in Luminary 099 and 68 in Comanche 055, and those are only the scales written that way."
4. "The routine expects that overflow: it catches it and returns the largest value a word can hold, just under one (lines 40-70)." This is a colon setup. Rewrite: "The routine expects that overflow, catches it and returns the largest value a word can hold, just under one."
5. "Our reading is that before the change, an overflow left over from the caller's own arithmetic could have been taken for one of Kepler's." Fine as a hedge. Keep it.

**Figures.** No figures. A bit-ruler (one 15-bit word, with the step size at 2^24 m single word versus double word) was the 12-04 publisher's ask and is still "not built". It is the one picture that would make "1,024 meters versus 6 cm" visible on a phone. Also, the code block of scales needs an image or a reflow for phones (EDITOR note open). (**should**)

**Top 5 fixes.**
1. Keep or cut the QUICTRIG promise to 05 (**must**).
2. Make the scales lead-in work with the fold closed (**should**).
3. Reconcile 15 and 16 bits with 01 in one clause (**should**).
4. Add the bit-ruler figure, and reflow or replace the tab-aligned scale table for phones (**should**).
5. Change "until this article" to "until I read this code" (**could**).

---

## 05 Math Against the Clock

**Verdict: needs work (small).** The content is strong and well sourced, but a leftover reference to a deleted analogy is a visible break. Six sections also open on the same modern-analogy template, and the ending claims more than the code shows.

**Title and subtitle.** The title is good. The subtitle is the owner's ("How Apollo 11 implemented priority scheduling, interrupts and overflows on a limited compute budget"). Its cost: "implemented … overflows" reads as if overflow were a feature they built. If the owner is willing, "and overflow handling" fixes it without changing the voice. The body delivers all four items.

**Opening.** "Eagle lifted off the Moon at 1:54 PM Eastern on Monday 21 July and set off after Columbia." This is a clock-stamp opening, which earlier rounds asked the series to avoid, and 01 has already given this exact time ("Liftoff from the Moon: … 1:54 PM"). The real hook is the next sentence: "The routine that aimed the lunar module's burns to close the gap carries a stopwatch in its header." **Should:** "After Eagle left the Moon it had to catch Columbia, and the routine that aimed its burns carries a stopwatch in its header." Paragraph 2 (busy website) sets up the argument well. Paragraph 3 ("The 4.3 seconds are seconds of computing on an otherwise idle machine") is the honest caveat. It is in the right place.

**Body.** The argument in one sentence: one slow processor got a price list, interrupts, a ranked cooperative scheduler, capped searches and a restart that kept the state, and the one thing it lacked (a stretchable beat) is where the alarms came from.

Where a general reader stalls:
- **"In the meeting's terms, the orbit math paused for breath every couple of operations."** No meeting exists in the post. Commit e44d9a8 cut the "meeting chair who cuts a speaker off mid-sentence" analogy from the scheduling section, but this callback survived. **Must.** Rewrite: "So the orbit math paused every couple of operations to let a more urgent job in."
- "SETITCTR shows that the code knew when the beat was running. Nothing in READACCS asks whether the last SERVICER has finished." The section on overflow opens with a callback to a routine from two sections earlier, then pivots. Rewrite: "The code knew when the beat was running; SETITCTR checks. Yet nothing in READACCS asks whether the last SERVICER has finished."
- "In our runs the same 0.28 seconds of computing per solve…" Same as what? Use "the stand-in's 0.28 seconds of computing per solve".

Where an engineer objects:
- "The alarms came from that mix. The timed half kept handing over work, and the ranked half ran out of room to queue it." On landing day the shortage started with time stolen by the rendezvous radar's counter interrupts. The mix is why lost time turned into lost room. The post defers the day to Program Alarm, which is right, but this sentence states a cause. Rewrite: "That mix is why a shortage of time became a shortage of room: the timed half kept handing over work, and the ranked half ran out of places to queue it." (**should**)
- "The flown mix had no way to stretch the beat, so the programmers planned for it to overrun." The restart (ENEMA, checkpoints) was a general recovery design for any fault, not a plan for overruns. The sentence overclaims intent. Rewrite: "The flown mix had no way to stretch the beat, so an overrun would end in a restart." (**should**)
- "It is not a reboot. The program stays in memory…" This is "not X. Y" across two sentences. Rewrite: "The restart leaves the program in memory, along with the spacecraft's position and velocity…" (**must**, house style)

List and template stretch: six of the ten sections open on a modern scene before the Apollo version. "A video game draws a new picture…", "In a modern computer, a timer…", "A modern operating system ranks…", "A modern service gives up…", "A website's servers can work on only so many…" and "An overloaded modern service sheds load." The HN reader will name the template by section 3. Keep three: the game frame, the 503, and load shedding. In the others, open on the AGC fact and put the modern word in a clause afterward. For example: "The lunar module's computer split its work into tasks and jobs. A task was a few instructions… (A modern programmer would call the trigger an interrupt.)" (**should**)

Folds: the SETITCTR fold is well chosen, and the main text states the twenty-versus-five finding without it. Too little is folded elsewhere. The INTSTALL/mutex paragraph and the R30 "HOLDS OFF CCS NEWJOB" paragraph are both engineer-grade detail in a section a general reader is still following. Either could go in a fold. (**could**)

**Closing and footer.** "The machine would never give them more time. So they built a way to lose work safely, with a restart that kept the spacecraft's numbers and checkpoints that said what to bring back. It was woven into the rope months before launch, and it waited there for a beat that ran long." The rope callback is a good image and closes the track's arc from 01's rope. "The machine would never give them more time" is close to a moral, and with the "planned for it to overrun" sentence above it, the ending tells rather than shows. With the rewrite above, the ending holds. The footer ("with Neil Armstrong asking Houston for a reading on a 1202") is a strong hand-off into the flight track.

**Sentences.**
1. The meeting sentence (above). (**must**)
2. "Even a higher one does not stop the running job; the running job gives way when it next looks at the flag, goes to sleep, or ends." Rewrite: "Even a higher one waits until the running job next looks at the flag, goes to sleep, or ends."
3. "What else can end in a restart, and what the deeper 'fresh start' clears, is in Carry On." This is a pseudo-cleft. Rewrite: "Carry On covers what else can end in a restart, and what the deeper 'fresh start' clears." (**must**)
4. "Designers of real-time software still weigh the same trade; Does the Apollo 11 Architecture Stand Up to Modern-Day Standards? follows it into today's flight software." A question-mark title in mid-sentence trips the reader. Rewrite: "Designers of real-time software still weigh the same trade, and the series' last post follows it into today's flight software."
5. "It was woven into the rope months before launch, and it waited there for a beat that ran long." It is flagged for an "it" opener, but keep it. The flag is a false lead; the antecedent is clear.

**Figures.** The header still is phase-09 from 01's mission animation (rendezvous). It fits the opening, but it is a frame the reader has already seen in 01, and it shows nothing about scheduling. The post's own picture is the emulator strip, and "Watch it" still has an EDITOR placeholder for a still. **Should:** use a still of the emulator in Powered descent, with the orbit job broken into six pieces, as the header, or at least at "Watch it". The ranks table, price table and code snippets are all the right ones.

**Top 5 fixes.**
1. Rewrite the dangling "In the meeting's terms" (**must**).
2. Fix the "It is not a reboot" and the Carry On pseudo-cleft (**must**).
3. Rewrite "The alarms came from that mix" and "planned for it to overrun" so they claim only what the code shows (**should**).
4. Break the modern-analogy-first template in at least three sections, and drop the 1:54 PM clock opening that repeats 01 (**should**).
5. Add an emulator still, ideally as the header in place of 01's phase frame (**should**).

---

## The track

**Does it answer its question?** "What did the hardware refuse the programmers, and what did they build instead?" Four of the five answer it squarely, each with one refusal and one answer:

- 02: no vector instructions, so they built a machine in software.
- 03: 2,048 words, so they booked memory by phase.
- 04: no floating point, so they scaled every quantity by hand.
- 05: one slow processor, so they built prices, ranks, caps and restart.

01 is the tour, and its third paragraph rightly says so. Its subtitle still asks the flight track's trust question, though. Fixing that subtitle (01, fix 2) is the single change that makes the track title-to-title coherent. The order works: 02, 03 and 04 are the three resources (memory, memory, precision) and 05 is time. 05's closing image (the restart woven into the rope months before launch) returns to 01's rope.

**Promises between posts that don't hold.**
- 04 tells the reader that the QUICTRIG saving "is measured in Math Against the Clock". It isn't (**must**).
- 02 says POLY is "the one Every Bit Had a Price describes", but 04 shows POLLEY (**should**).
- Bit width. 01 says "words of 16 bits" in the main text and keeps 15 for footnote 2. 02 then says "15-bit word" four times and 04 says "words of 15 bits" with a link back to 01. A reader who skips footnotes thinks the series contradicts itself. Fix it once in 01's main text: "words of 16 bits, one of them a check bit, so programmers speak of a 15-bit word" (**should**).

**Repetition within the track.**
- The track map is told twice: 01's "Four tricks" list, then 02's paragraph 3 with the same three sibling links. Keep 01's and cut 02's.
- "A compact made-up language for vector math" appears almost word for word in 01 and 05. In 05, the interpreter gloss could be just "(A Computer Inside the Computer)".
- "99% full" appears twice in 02.
- "Woven into wire before launch" appears in 01's first line, 02's paragraph 3 and 05's last line. Two of those are fine. 02's is the one to cut, along with the recap.
- 1:54 PM liftoff appears in 01's phase 8 and 05's first line.
- The 1201/1202 alarms are handled with discipline. 01 and 03 point, 05 explains the mechanism, and Program Alarm keeps the day. Leave it alone.
- Kepler is glossed three times (02 "which calculates orbits", 04 and 05 "where a spacecraft will be after a given time"). That's fine for posts that must stand alone; use 04 and 05's gloss in 02 too.

**Sibling references.** Each post links three to five siblings in the main text by full title. 02 has six such references in about 2,200 words. "Travel tips! How to visit the Moon when your memory budget says no!" is 12 words, and inside a parenthesis it breaks the sentence. A house rule would fix this across the track: full title in footers only, and a short name in the main text ("Travel tips!", "the last post").

**Voice and variety.** The openings vary well: emoji, code listing, hotel, laptop, stopwatch. The endings vary too: parachutes, SWEET16, the one file, the budget line, the rope. The weakest structural tic is 05's modern-first sections. The strongest piece is 03, and the one most at risk of losing a phone reader is 01's section 7.

**Phones.** The track has three iframes over 1,100 px tall, a tab-aligned code table (04), and two posts (02, 04) with no static figure at all. Before launch, each interactive needs a still, and 04 needs the bit-ruler. That is the largest launch-readiness gap in the track.
