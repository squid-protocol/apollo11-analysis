# Series tracks, 2026-12-05: the HN skeptic

Reviewed: blog/proof/00 to 15 in reading order, commit 29539f3 (integrate-2026-12-03). Recounted against my two framing rounds (series-framing-2026-12-05/ and -round2/). Post numbers are the new proof numbers. In round 2, old 10/11/13/16 were the posts now numbered 11/12/10/13.

## 1. The HN top comments

**On the series:**

> The primary-source work is real. Every quote links to a line, the counts come with their rules, and the authors keep writing "we found no record" where they could have bluffed. 07's "58 places carry on, 14 ask the crew" and 09's Apollo 8 W-matrix check against the actual Colossus 237 assembly are the best things here. But by the third track you can see the structure: each track opens with a sentence about "the series", ends with a paragraph that recites the track question as an answer, and the footer tells you the next post's opening before you get there. The closing claim that Apollo's design "is still the core of flight software" is contradicted by the post's own scheduling section, which says modern flight software "leans further toward the timetable".

**On the piece most likely to be submitted first (10, The Bugs That Flew to the Moon):**

> This is the good kind of Apollo post. It skips the 1202 retelling and reads anomaly reports against the lines they describe. ZOOM = P40ZOOMA, the 16-keystroke recovery, and the "Time" mission effect on LNY-89 are things I hadn't seen. My one gripe: the title says "known faults" and the count says 25, but 25 is "repairs between Luminary 99 and 116, by our reading", and at least two of them (LNY-89, the August ascent-estimator memo) were found after the flight. How many were actually known and signed off before launch? That's the number the title promises.

## 2. Formula at series level

**Openings (first prose line):**

| # | Device | First line |
|---|---|---|
| 00 | meta | "This series is a teardown." |
| 01 | number + question (owner's) | "…held its programs in 72 KB of memory, woven into wire…" |
| 02 | code artifact | "DELTIME is a short routine…" |
| 03 | analogy | "Here is a travel hack for the truly broke." |
| 04 | modern contrast | "Type the distance to the Moon into a laptop…" |
| 05 | dated scene + code | "Eagle lifted off the Moon at 1:54 PM Eastern on Monday 21 July…" |
| 06 | quote | "'Program Alarm,' Neil Armstrong said, flatly." |
| 07 | number fragment + code | "Eight tries." |
| 08 | dated scene | "On 18 July 1969, two days before the landing…" |
| 09 | anecdote | Hamilton's daughter at the simulator |
| 10 | memo + code | "The programmer Don Eyles opened a memo… with an admission." |
| 11 | code artifact | "Both of Apollo 11's computers carried the same mistake." |
| 12 | dated scene + code | "When Apollo 8 left for the Moon in December 1968…" |
| 13 | code artifact | "Adler and Eyles signed the code that lights the lunar module's engine." |
| 14 | number | "An engineer is handed 1,411 flags…" |
| 15 | dated scene | "In July 1997, soon after it landed, NASA's Mars Pathfinder…" |

The openings vary well. Code artifacts lead 6 posts (02, 07, 10, 11, 13, half of 05), and dated scenes are back up from 2 to 4 (05, 08, 12, 15). Seven posts still open on a bracketed still with a mission time (05 to 09, 11, 12). 05's caption no longer copies 06's, which is fixed. But 05's first sentence ("1:54 PM Eastern on Monday 21 July") now repeats 08's caption ("Monday 21 July 1969 at 1:54 PM EDT"). 11's undocking still has nothing to do with its argument. 00 says the stills belong to "the posts about the flight itself", but 05, 11 and 12 carry them too.

**Endings (last body line):**

| # | Last line | Type |
|---|---|---|
| 01 | "Its last act was to let go." | summary + kicker (owner's) |
| 02 | "…SWEET16 that ran inside the Apple II." | plain fact |
| 03 | "…in the one file everyone had to edit." | fact |
| 04 | "Precision is not a property… a budget you spend…" | moral (owner's; now ends once) |
| 05 | "…it waited there for a beat that ran long." | **track recap** + kicker |
| 06 | "It kept flying." | callback + subtitle restated |
| 07 | "…the hand that could stop it was in the cabin." | callback + kicker |
| 08 | "Safire's statement stayed in the files." | callback |
| 09 | "…would you have spent the memory on the check in 1968?" | **track recap**, then question |
| 10 | "…written out for a crew that never had to type them." | callback + kicker |
| 11 | "…seven sets of eleven registers." | callback |
| 12 | "…so it never needed changing." | kicker (spoiled by 11's footer) |
| 13 | "…hoped three times that a call… was temporary, and it flew." | **track recap** + bookend |
| 14 | "So was the ZOOM line, in a memo TRW's engineers sent MIT…" | plain answer |
| 15 | "Pathfinder's fix went up from JPL as a patch that changed one setting." | **series recap** + callback |

Recount against round 2: subtitle restatements fell from 9 to 5 (05, 06, 09, 13, 15), which is real progress. Callbacks to the post's own opening are unchanged at 7 (06, 07, 08, 10, 11, 13, 15). A new count: 7 posts end on a short cadenced kicker clause (01, 05, 06, 07, 10, 12, 13).

**Yes, the three-track rework has a template of its own.** Its moves:

1. **A track-opening signpost about "the series"** in 4 of 4 first posts: 01 "The first stretch of this series is about those limits…"; 06 "The landing is where the series turns from what the machine could hold to what it was trusted to decide."; 10 "…the code becomes a record of how it was made, carried from flight to flight, fixed and signed."; 14 "Until now the series has read the code on its own terms." Two footers repeat the move: 09 "The series turns to the paper trail…" and 13 "The series turns to today's tools…". So "the series turns" appears 3 times.
2. **A track-closing recap that recites the track question as its answer** in 4 of 4 last posts: 05 "The machine would never give them more time. So they built…"; 09 "Where they drew the line between their own decisions and the crew's…"; 13 "Most of it had been carried forward…, some of it flew with known faults fenced in, and parts of it were signed."; 15 "The design MIT built… is still the core of flight software". Each one is followed by a kicker.
3. **A footer teaser that tells you the next opening.** 9 of 15 footers preview the next post's first scene or artifact: 02→03 (TLAND/"ESSENTIALLY UNSHARABLE"), 04→05 (twenty tries), 05→06 ("a little over seven minutes from the surface", word for word), 08→09, 09→10, 11→12, 12→13, 13→14, 14→15. The reader meets each hook twice. 11's footer goes further and gives away 12's punch line ("because it never knew which body it was falling toward" against 12's last line "It never knew which body it was falling toward"). Six teasers are verbless noun phrases (00, 01, 06, 07, 14, 15).
4. **Repeated furniture.** 24 "For the curious" folds; 9 "Try it / Your turn / Read them yourself" sections; "Can we trust the numbers?" twice (12, 14); "Has anyone measured this before? Not that we found." twice (11, 12); "Read the chart from…" twice (11, 12).

## 3. Arguments

| # | Thesis | |
|---|---|---|
| 01 | List (a field guide). The subtitle still asks "how much of the flying was it trusted with?" and the trust sentence was cut | subtitle unanswered |
| 02 | Twenty times slower for 9-31% of memory, paid only where time was cheap | yes |
| 03 | The memory plan is the flight plan written in addresses | yes |
| 04 | Precision is a budget | yes (still a list of scale examples) |
| 05 | The alarms came from mixing a timetable with priority | yes, but the ending recaps the track instead |
| 06 | Interface flaw, thin margin, planned restarts | yes |
| 07 | Keep going by default; the burning engine is the crew's | yes, best in series |
| 08 | After landing, the software's answer to engine failure was to ask | yes |
| 09 | Protection came after the error, and from people | yes |
| 10 | Faults were fenced in, not fixed | yes; "known" undefined |
| 11 | One shared base, two mission layers | yes |
| 12 | 91% was there before Apollo 11 | yes |
| 13 | The margins were the one place with no budget | yes, then bolted-on recap |
| 14 | Simple checks: 4 of 25, 0 of the fair 21 | yes, but the ending leads with the 4 |
| 15 | The core stands; the bottleneck moved to checking | asserted; its own test is never scored |

**Track questions.** *The machine* gets real answers with numbers: 02's model, 03's 36%/43%, 04's sine table, 05's 1.2 s against 4.3 s. *The flight* is the strongest: 07's 116-place ladder, 08's COMFAIL and 09's before-and-after listings answer "what was it trusted to decide" with evidence. *The record* is half framing. "Reused" is answered twice (11 and 12 run the same method, the same prior-work paragraph and the same viewer). "Fixed" is 10. "Made" is answered nowhere. "Signed" is 13, a list of jokes whose last paragraph pins reuse and faults onto it with no evidence of its own. *Judged today*: 14 answers. 15 sets a test ("drastically different if it changes at least one of four things") and never scores it. By its own table, scheduling ("leans further toward the timetable"), recovery ("plus safe mode") and language ("Changed") all changed, which on its own rule makes the design drastically different. It then concludes "still the core".

**Series-wide claims the evidence doesn't carry:**

- **"still the core of flight software"** (15) / "None of them replaces the priority scheduler". The scheduling section says ARINC 653 gives "each application a fixed slice of every cycle". Time partitioning does replace priority at the top level. **must**
- **15's opening**: "Every part of what went wrong, and of the fix, has a counterpart in Apollo 11's lunar module computer". The fix was priority inheritance, sent up as an in-flight patch. The post's own last paragraph and 14's footer say Apollo could not have taken it. **must**
- **"known faults"** (00, 10 subtitle, 15 "the 25 known faults that flew"); 14's draft note says "MIT's own record of 25 faults". The 25 is your count of repairs between revisions 99 and 116 ("by our reading"), and it includes faults found after the flight (LNY-89, the 22 August memo). 00's "why each one was judged safe to fly" claims a sign-off for all 25. Give the before-launch count, or say "faults later fixed". **must**
- **15's "Modern tools reach about half the faults, 11 to 13 of 25"** comes from "three readers", which are two Claude agents and a Gemini agent. Agreement between models is not validation, and HN will lead with this. Say "three AI models" in the first sentence of the result, and either get one human pass or drop the "about half". **should**
- **00**: "its engineers still reach for the ideas the Apollo programmers wrote by hand" implies a lineage. Priority scheduling and checkpoints were reinvented independently. Write "reach for the same ideas". **could**
- **12**: "Code that crossed between spacecraft was the rare case", while 11's headline is that half of each program is in the other. Both are true (common ancestor against later transfer), but the sentence reads as a contradiction. Add "after the split". **should**
- **14**'s "The trade" leads with "Four of the 25 flown faults would probably have been stopped". The body has already said those four were designed in. Lead with "none of the 21 it wasn't built for". **should**

## 4. AI tells in today's sentences

- 00 "Read that closely, the code tells three stories, and the series follows each in turn." / "The first is the wall…" / "The second story is about trust." / "The third story is the record…" *Announced triplet.* Plainer: "The series runs in three parts: the machine, the flight, and the record the code keeps." Then start each paragraph on its content.
- 00 "Other answers really are gone." / "The last two posts sort the survivors from the lost arts." *Intensifier; cute pairing.* Plainer: "Others are gone." / "The last two posts say which is which."
- 06 "The landing is where the series turns from what the machine could hold to what it was trusted to decide." *Signpost; "X is where" frame.* Cut it. The next sentence ("The computer had been told long before the flight to keep going…") does the work.
- 10 "Every software team ships with a list of known bugs." *Truism opener.* Then "Read that way, with its paperwork beside it, the code becomes a record of how it was made, carried from flight to flight, fixed and signed. The known bugs are a good place to start reading it." *Grandiose "becomes"; the track question recited as a four-verb list; signpost.* Plainer: keep "The Apollo team's list survives, typed on forms, signed and dated, and so does the code it describes", then cut to the next section.
- 13 "And they are full of people." *Sentiment beat.* "The programmers spent that freedom on their names, their reading, their doubts and their tempers." *Same-rhythm list.* "Set beside the listings… the code keeps its own history. Most of it…, some of it…, and parts of it were signed." *Track recap triplet.* Plainer: end after "the margins were the one place with no budget", plus one example.
- 13 opens "Adler and Eyles signed the code that lights the lunar module's engine" and closes "Adler and Eyles signed the code that lights the engine, under a Garter motto…" and "TEMPORARY… It flew to the Moon" / "…temporary, and it flew." *Bookend repeated in a 1,190-word post.* Cut the last two sentences of 13.
- 05 "The machine would never give them more time. So they built a way to lose work safely… and it waited there for a beat that ran long." *Lyrical kicker on a recap.* Plainer: end on "The alarms came from that mix", the real thesis, or on the 131 checkpoint calls.
- 05 "In the meeting's terms, the orbit math paused for breath…" **Orphan.** The meeting-chair simile was cut, but this callback to it survived. Fix: "So the orbit math gave way every couple of operations." **must**
- 05, the "a modern X does Y / Apollo did Z" section opener, still used 6 times: video game, doorbell, modern OS, timeout, "503… like a restaurant that stops taking names", "An overloaded modern service sheds load". Round 2 asked for one. Keep the 503.
- 05 "Fitting a four-second calculation into a two-second beat is a problem a busy website would recognize." *Reader-flattering bridge* (round 2 flagged it in different words). Cut.
- 02 "It reads like a survival story. Drop a skilled programmer in the wilderness…" and "did something that sounds like a joke." *Announced framing*, flagged in round 2 and still there. Cut both.
- 14 "Until now the series has read the code on its own terms." *Signpost.* Cut and start on "A linter is a program…".
- 15 "Four additions change the picture, and they are real." *Defensive tag.* Write "Modern teams added four things." "The line between the machine and its people did turn around." *Emphatic "did".* Write "The line between machine and crew has moved." "No new language or algorithm has made scheduling, recovery or the choice of what to drop easy." / "…far more software than Apollo carried, in more combinations, on hardware whose timing is harder to predict." *Two triplets back to back.* Keep one. "We expected… and the sections below test that expectation instead of assuming it." *Self-certifying.* Either score the test or cut the sentence.

## 5. Repeated phrases and facts

- "woven into wire before launch and impossible to change in flight": 00 and 01, word for word. The rope-woven-months-before point appears in 9 posts (00, 01, 02, 05, 07, 08, 09, 13, 15), and "months before" in 8. Keep 01 as home and use a bare cross-reference elsewhere.
- **The restart, explained 5 times**: 05 ("It is not a reboot. The program stays in memory…"), 06 ("It is not a reboot. The restart empties…"), 07 ("A restart throws every job away and resumes the protected ones…"), 10 ("A restart emptied its queue of work, then started again…"), 15 ("A software restart kept every stored number, emptied the queue…").
- **The rendezvous radar / PCR 848, told 3 times**: 06 (home), 10 "The one that struck" (13%, interface document, and "but it was never corrected" (Eyles) word for word as in 06), 15 ("PCR 848, flew about four months after the landing").
- "EIGHT SETS OF 12 REGISTERS EACH": 05, 11 and 15. The stale "seven sets" comment: 06 (myths) and 11 (opening and close).
- "131 checkpoint calls": 05, 07, 15. Eyles's "could not shed load": 06 and 15.
- "no library of other people's code to call": 00 and 15. "lost art(s)": 00, 04 subtitle, 15 close.
- "26-year-old guidance officer": 00 and 06; "a guidance officer in Houston": 15.
- The prior-work paragraph (Rankin, Derek Jones on The Shape of Code, AGC-Bench (Raj, 2026)): 11 and 12, nearly identical.
- 00's "could not multiply two vectors" against 02's "no instruction for multiplying two vectors, and navigating to the Moon is mostly vector arithmetic", then again in 02: "Navigation is mostly vectors."

## 6. Top 8 fixes, ranked

1. **Make 15's conclusion match 15's evidence** (must). Score the four-point test in the table, or drop it. Change "still the core of flight software" to something the scheduling section supports, e.g. "The priority scheduler gave way to timetables on top; the rest of MIT's design is still how flight software recovers." Cut "Every part… has a counterpart" from the opening.
2. **Define "known" and the 25** (must). In 10, give how many of the 25 were logged before launch and how many after. Carry that wording into 00, 14's draft note ("our count from MIT's memos", not "MIT's own record") and 15. Fix 00's "why each one was judged safe to fly".
3. **Break the track template** (should). Cut the "series" signpost from 06, 10 and 14 (keep 01's, the owner's opening, and make it two sentences). Cut the track recaps in 05, 13 and 09's penultimate paragraph. Let 05 end on its thesis and 13 on the "no budget" line. Keep 15's recap, since it ends the series.
4. **Stop the footers spoiling openings** (should). Rewrite at least 5 of the 9 so they pose the next post's question instead of its first artifact, and remove the CALCTFF punch line from 11's footer.
5. **Fix 05's orphan "meeting's terms" and cut its modern-analogy openers to one** (must for the orphan, should for the rest). Cut the "busy website" bridge.
6. **One home per fact** (should). Explain the restart once (05). Elsewhere write "restarted (Math Against the Clock)". Retell the radar fully in 06 only, and cut 10's section to two sentences. Cut the rope refrain to 01 plus cross-references. Merge 11's and 12's prior-work paragraphs into the methods page.
7. **Say LLMs plainly in 15** (should): "three AI models (two Claude, one Gemini)" in the result sentence, a human check or a softer "about half", and no "readers". In 14's "The trade", lead with 0 of 21.
8. **Smaller ones** (could): 01's subtitle still asks the trust question that 01 no longer answers (cut that clause or restore one sentence); 13's repeated bookend; 00's claim about which posts carry stills; 02's "survival story" and "sounds like a joke"; 15's "and they are real".
