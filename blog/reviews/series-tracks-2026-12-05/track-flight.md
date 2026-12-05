# Track review: The flight (06-09), 2026-12-05

One reviewer, four lenses (general reader, publisher, HN AI-skeptic, sentence reviewer), article by article. Commit 29539f3. I read the print copies in blog/proof/06-09 and used the .md sources to check links and folds. I skimmed the 2026-12-04 per-post reviews and framing round 2 and do not repeat their settled points. `tools/check_quotes.py` passes on all four posts (5, 19, 19 and 9 blocks). Where a claim needed it, I re-read the Luminary 099 lines.

| Post | Sentences | Mean | >30 | >40 | Max | Flesch | Flagged |
|---|---|---|---|---|---|---|---|
| 06 | 145 | 14.7 | 3% | 1% | 44 | 69 | 3 |
| 07 | 175 | 15.6 | 6% | 1% | 54 (a list) | 68 | 3 |
| 08 | 131 | 15.6 | 5% | 1% | 43 (a quote) | 67 | 1 |
| 09 | 154 | 16.3 | 6% | 1% | 46 (a quote) | 63 | 6 |

All four posts meet the house targets, and none has a stock-tell hit. The problems left are structural and factual.

---

## 06 Program Alarm

**Verdict: ready with changes.** It is the strongest post in the track. It needs one code-quote fidelity fix, one date checked, and the in-body hand-offs cut.

**Title + subtitle.** "Why did the computer raise five alarms, and why did it keep flying?" The post answers both halves: the radar plus the display, then the restarts plus Bales's call. Keep.

**Opening.** The cold open works: "'Program Alarm,' Neil Armstrong said, flatly. Four seconds later: 'It's a 1202.'" The alarm-table line pays it off. Paragraph 4 opens with the track's one announcing sentence: "The landing is where the series turns from what the machine could hold to what it was trusted to decide." The next two sentences already carry the track question in story terms ("Whether to let it was a call for people…"). Cut the first one. (could)

**Body.** *Argument:* a radar with no job stole about 13% of a machine that had 10% to spare. The restarts shed the pile-up, and people chose to trust them. *Where a general reader stalls:* "Its mode switch sat away from the computer-controlled setting, in AUTO or SLEW"; the 800-cycle supply; "DELTAH". The clock analogy rescues the phase paragraph. *Where an engineer objects:*
- **The P66 quote silently drops a line.** The source (LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:214-217) reads `CA RODCOUNT / EXTEND / BZF GUILDRET / TCF STARTP66`. The post prints three lines and says "three lines", but its link covers four. Any AGC reader knows BZF needs EXTEND. The series marks its elisions everywhere else. Print all four lines and say "four". (must)
- "Watching the radar outranked steering by it." The fact is right: MONREQ schedules the display job at CHRPRIO, which is priority 30, and SERVICER runs at 20. The sentence is too clever to parse. Use: "The job that refreshed it each second ran at priority 30, navigation at 20." (should)
- **Doubt: Klumpp's fix "flown from Apollo 13".** Memo #140 (4 March 1970) catalogues the problem *in* Luminary 131 / LM131 rev 001, the Apollo 13 rope, five weeks before launch. "Effective in Luminary 1C" may mean a later 1C revision. A SERVICER diff of 099 against 131 did not settle it for me. The fact-checker should confirm that PCR-1013 is in what Apollo 13 flew, or the post should say "from Apollo 14". (should)
- "Nobody in the cockpit knew what a 1202 was" is a universal claim, and the post supports it only with "give us a reading". Source it to Aldrin or Armstrong, or write "The crew asked Houston what it meant." (could)

*Facts listed in a row:* "Afterward" packs the checklist change, PCR 848 and its listing, HUGH B-S, Luminary 131 and Klumpp into about 400 words, and the post's best little-known fact ("the LM could suddenly pitch back to around 45°") comes last. *Folds:* "Myths, checked" is the only fold, and it is reader bait, not a counting rule. Consider unfolding it. (could)

**Closing + footer.** "Nobody in the cockpit had known what a 1202 was, but the program did. … It kept flying." It lands and echoes the opening. But the two in-body hand-offs that framing round 2 asked to cut are still there: "Carry On goes through them." and "The Only Way Home follows that ascent." With the footer, the post hands off three times. **Cut both.** (should) The teaser hooks on the jet-monitor hole, which 07 reaches only in its last third, so a reader who lands on "Eight tries." will wonder where it is. (could)

**Murkiest sentences.**
1. "Its mode switch sat away from the computer-controlled setting, in AUTO or SLEW, in Eyles's words…" → "The crew had set its mode switch to AUTO or SLEW, not to the computer's setting, LGC, in Eyles's words…"
2. "It was A. Klumpp's PCR-1013, 'Multiple Servicers Avoidance in P66', effective in Luminary 1C…" → "Klumpp wrote the change request himself: PCR-1013, … effective in Luminary 1C…"
3. "Verb 16 Noun 68 was a display Buzz Aldrin keyed in himself, … (the crew's keyboard-and-display unit is described in The Fourth Astronaut)." (40 words) → end at "had worked out." The DSKY photo already shows the unit.
4. "For the ascent from the Moon, two checklist changes kept the rendezvous radar off … (Mission Report §13.1, p. 13-1)." (44 words) → "Two checklist changes protected the ascent. The rendezvous radar stayed off during the firing, and the computer stopped producing altitude data for telemetry, 'to prevent…'."

**Figures.** These are the right four: the still (now correctly at 102:38:22), the DSKY, the spare-time strip and the replay still. Move "Drawn by tools/fig_spare_time.py…" from the strip caption to the methods page. (could)

**Top 5 fixes.**
1. Restore EXTEND in the RODCOUNT quote and say "four lines". (must)
2. Cut both in-body hand-offs. (should)
3. Verify "flown from Apollo 13" for PCR-1013. (should)
4. Give the two priorities in place of "Watching the radar outranked steering by it." (should)
5. Cut the track-announcing sentence in paragraph 4. (could)

---

## 07 Carry On

**Verdict: ready with changes.** The taxonomy is now honest and the engine thread is strong. Three things hold it back: the opening is the most technical in the track, the quiz asks questions the reader has just been told the answers to, and one claim rests on a reconstruction without saying so.

**Title + subtitle.** "When something failed, what had the computer been told to do, and what did it leave to the crew?" The post delivers: five answers, the 116-place ladder, and the engine left to the crew.

**Opening.** "Eight tries." It is a fragment opener, but only one, and the KLUMPP line pays it off. Paragraph 2 is where a general reader stalls: "What happened when eight tries were not enough depended on one thing. The program finds the answer in a small table with one entry per phase…" That is an announcing sentence, then a table the reader never sees, then a code block that uses POODOO before the post defines it. Paragraph 3 rescues it. **Fix:** give the plain answer before the code. "If the tries ran out before ignition, the program gave up. Once the engine was burning, the same failure only lit a lamp and tried again two seconds later. The two answers sit two lines apart:" (should)

**Body.** *Argument:* every foreseeable failure had its answer woven in ahead of time. Half of those answers were "carry on", and none of the automatic ones turned off a burning engine. *Where a general reader stalls:* the ladder table's sixth row ("The last step of giving up, called from inside it"), the CCS and minus-zero traps, and the NONAVKEY/+3/MARK REJECT entrance hunt. *Where an engineer objects:*
- "We found the paragraph word for word in … Luminary 116, 131, 178 and 210, so it flew on every lunar module after Apollo 11's." Luminary 178 survives only as a reconstruction, and post 09 says so. **Fix:** "Luminary 116, 131 and 210, and the reconstructed 178". (should)
- **The quiz answers itself.** The opening just explained items 1 and 2 (1406). Item 3, a full queue, is the 1202 from post 06. Replace them with cases explained later: 1210 with its two answers, and 1204 for a task asked to run zero seconds from now. (should)
- "Give up" gives its breakdown twice ("ten through POODOO, two after lighting the lamp, and 22 traps", then later "Two more places… The other 22 are traps"), with 1210 in between. Give it once. (could)

*Facts listed in a row:* "How much of the program is for failure?" is machine-track material built on rough estimates, and it sits between the post's two best beats, the jet-monitor hole and the engine ending. Move it above "A hole they wrote down", or fold everything except "roughly 7%, one line in fifteen". (should) *Folds:* the quiz answers and "the count, file by file" are both the right things to fold.

**Closing + footer.** "When Klumpp's eight tries ran out with the engine burning, the program lit a lamp, left the throttle where it was and tried again two seconds later. The engine kept burning, and the hand that could stop it was in the cabin." It bookends well, but the paragraph above it says the same thing as a finding. Trim "The engine" to its exception sentence. (could) The footer ("A flag called LETABORT, raised at ignition and lowered by the landing confirmation program, and a routine 31 instructions long") is the driest teaser in the track: two pieces of jargon and no stakes. Try "One engine to lift two men off the Moon, no spare, and 31 instructions for the moment it falters." (should)

**Murkiest sentences.**
1. "What happened when eight tries were not enough depended on one thing." → cut.
2. "Its author, J. S. Miller in the header, found one way…" → "Its author, named in the header as J. S. Miller, found one way…"
3. "…'QUITE REMOTE, BUT NOT IMPOSSIBLE', provided the crew worked the switches faster than every half-second." → "…and possible only if the crew flipped switches less than half a second apart."
4. "The last step of that path is a jump to WHIMPER, which performs the software restart; that jump is the odd '1' in the ladder table, and it is not a separate failure." → "That path ends in a jump to WHIMPER, the software restart. The jump is part of giving up, not a separate failure." Then drop the row from the table and footnote it.

**Figures.** There is only the still, and its caption is anachronistic: "4:17 PM EDT, mission elapsed time 102:45:40. The lunar module stands on the Moon with a flag beside it." The flag went up on the EVA, hours later. Remove it from the image or the caption. (should) A five-bar ladder figure (58/14/8/34/1), which the 12-04 publisher asked for, would beat the table on a phone. (could)

**Top 5 fixes.**
1. Paragraph 2: plain answer before the code, and cut the announcing sentence. (should)
2. Replace quiz items 1-3. (should)
3. Mark Luminary 178 as a reconstruction. (should)
4. Remove the flag from the phase-7 still or its caption. (should)
5. Move or fold the failure-share section, and rewrite the footer. (should)

---

## 08 The Only Way Home

**Verdict: ready with changes.** It has the best story shape in the track. The code reading is clean: I re-counted 31 instructions and 13 data words in COMFAIL, and R10/R11 re-arms at OCT31 = 25 cs, four times a second (P70-P71.agc:53-55). Two things remain: one claim contradicts 07, and the liftoff paragraph misses its obvious fact.

**Title + subtitle.** "If the one engine off the Moon failed, what could the computer do?" The post's answer is: get out of the way, ask, offer one relight. Keep.

**Opening.** Safire is the owner's call, and paragraph 2 earns it: "Almost none of it tries to fix anything. It gets out of the way and asks the two men in the cabin what to do." The thesis is stated in plain words within the first 150 words, and "like one line of a recipe" is the right gloss. No change.

**Body.** *Argument:* the descent had an exit the crew switched off. The ascent had one engine and no exit, and COMFAIL's plan was to stop interfering and hand over the choice. *Where a general reader stalls:* the acronym paragraph in "The crew switches the exit off" ("Stay for T2", "exited P12", "PGNS … AGS", "AGS to PGNS align"), which holds four facts the post never uses again. Cut "At 102:51:45 … exited P12" and keep the AGS align and Armstrong's quote. (should) *Where an engineer objects:*
- **"COMFAIL2 is the one place in the failure code where the computer commands an engine off… Carry On found no automatic answer that does it."** Post 07 itself shows two other engine-off paths: the crew's fresh start (Verb 36, whose entrance "turns the engine off") and the delayed case of a second hardware restart after a mid-burn fresh start. The claim is contradicted one post earlier. **Fix:** "Apart from the crew's own fresh start, COMFAIL2 is the one place that commands an engine off, and only after the crew has said it failed." (must)
- "Houston asked the crew for 'abort stage, reset' …, a sign that the hardware abort controls still had a part in the climb." This hedges where there is a hard fact. My recollection is that the liftoff call itself pressed ABORT STAGE ("…Abort Stage, Engine Arm, Ascent, Proceed", ALSJ about 124:22:00; I did not re-read it, so verify). Quote that call. It is also the better image for the climax. (should)

*Folds:* the COMFAIL listing is correctly folded behind the exercise. But the counting rule after it ("Of COMFAIL's 44 lines, we counted 31 instructions by hand…") sits *outside* `</details>` (13-the-only-way-home.md:183-185). Under the track's convention it belongs inside. (should)

**Closing + footer.** The liftoff paragraph, then "Safire's statement stayed in the files." This is the best ending in the track; leave it. The footer ("Jim Lovell types 01 one step too early") is vivid, and it does not copy 09's Lauren opening. Keep.

**Murkiest sentences.**
1. "Choosing a new program stops the navigation job, and with it the routine that watched the abort buttons" → "Choosing any new program stopped the navigation job, and the abort watch ran inside it, so the watch stopped too."
2. "COMFAIL serves the landing too, so that step may still be waiting (The Bugs That Flew to the Moon tells ZOOM's story)." → "ZOOM belongs to the descent, and COMFAIL serves the descent too, so the step may still be pending." Move the pointer to the end of the paragraph.
3. "The ascent guidance honors that second flag. Its only lines about a failed engine are a test…" → "The ascent guidance's only lines about a failed engine are a test of that second flag, which skips its display 'IF ENGINE FAILURE IS … INDICATED.'"

**Figures.** There is only the still (its time is correct). A small box diagram would carry the flow of "What MIT wrote, step by step" better on a phone than three paragraphs do: thrust check → COMFAIL → flashing V97 → terminate / proceed / data in → COMFAIL2 → V99. (could)

**Top 5 fixes.**
1. Reconcile "the one place" with 07's fresh-start and delayed-restart findings. (must)
2. Replace the "abort stage, reset" inference with the ABORT STAGE press at liftoff, verified. (should)
3. Move the 31/13 counting paragraph inside the fold. (should)
4. Cut the T2/P12 sentence. (should)
5. Add the COMFAIL flow diagram. (could)

---

## 09 Never Would Happen

**Verdict: ready with changes.** The primary-source work is the series at its best: assembling Colossus 237 to show the W-matrix overlap, and the absent NODOP01. Three things are left: a broken nested quote, a misleading time phrase, and a last section that summarizes.

**Title + subtitle.** "Should code protect astronauts from their own mistakes?" Fair, and the last line hands the "should" to the reader (owner kept). The Apollo 14 section answers a different question, people protecting the code, and the subtitle never prepares the reader for it. One option: "…and who protects the code?" (could)

**Opening.** Lauren, then "Hamilton wanted the flight software to refuse. On Christmas Day 1968 … an astronaut made the same keystroke." The hook is strong, and the P01/platform gloss is the clearest technical paragraph in the track. Paragraph 5 sags: "Hamilton's team kept asking what a person at the keyboard might do wrong, and the programs this series reads show it. P01 is one of those warnings, followed into the code." It asserts with no example. Cut it. (should)

**Body.** *Argument:* the guard Hamilton was refused is absent from both command module programs finished before Apollo 8 and present in Apollo 11's, and the memory plan made the same bet as the missing check. *Where a general reader stalls:* "When did the lock arrive?" (R-700, Comanche 44/45, rebuilt, checksums, circularity). It is necessary honesty, but it is the densest stretch. *Where an engineer objects:*
- "The night before the landing … Houston saw the computer reading the ABORT button as pressed." The post's own checklist gives 104:29:57, about 12:30 AM EST on 5 February, and PDI was at 108:02:29. That is about three and a half hours before, not "the night before". Write "About three and a half hours before the descent began…". (should)
- "The memory that could, the same 2,048 words that had cost Apollo 8 its W-matrix, was the only way in." Apollo 8's 2,048 words were in a command module computer, and Apollo 14's fix went into the lunar module's. **Fix:** "The memory that could change, 2,048 words here as in Apollo 8's command module, was the only way in." (should)
- "MIT's own records show why." They show *when*. Use "explain the timing". (could)

*Folds:* both are well chosen. "The full before and after" holds the V37 path, P07, the six files and Artemis. "The check the trick relied on" pays off 08's LETABORT, which is good track stitching.

**Proof error.** The Hamilton block quote nests straight double quotes (14-never-would-happen.md:43: `say "You can't do that."`), and the proof renders it `say”You can’t do that.”`, with the space lost and the quote mark reversed. Use single quotes inside and re-check the HTML. (must)

**Closing + footer.** "What nobody foresaw" summarizes: "The flight programs could guard only against what someone had imagined. Where they drew the line … moved from one flight to the next. By Apollo 11 … On Apollo 14 …" The first sentence is close to a closing moral, and the rest repeats the body. Keep "People at a keyboard kept the lunar module's program from acting on a switch it had no way to doubt.", Hamilton's sentence and her gladness, and the question. Cut the rest. (should) The footer turns the series cleanly to the record track.

**Murkiest sentences.**
1. "Hamilton's team kept asking … P01 is one of those warnings, followed into the code." → cut.
2. "The rebuild started partly from the very program we are comparing it with, so on its own it is weak evidence. So the lock was certainly on Apollo 11 and probably on Apollo 10." → "The rebuild started partly from Comanche 055 itself, so it cannot settle the question alone. The lock was certainly on Apollo 11, and probably on Apollo 10."
3. "In Apollo 8's program, the crew's own full reset put every flag back…" 07 calls this the fresh start; use one term: "a fresh start (Carry On)".
4. "By Apollo 17 Eyles was testing 'erasable memory programs', snippets … 'to handle certain malfunctions — …'" (37 words) → split before the second quotation: "Their purpose was 'to handle…'."

**Figures.** The Apollo 8 still is the best in the track, and its time checks out (7:51 AM EST, 21 December + 106:27:28 = 6:18 PM EST, 25 December). The two GTSCPSS listings serve as the before-and-after figure. Nothing is missing.

**Top 5 fixes.**
1. Fix the nested quote in the Hamilton block quote. (must)
2. Replace "The night before the landing" with about three and a half hours before. (should)
3. Cut "What nobody foresaw" down to the Apollo 14 line, Hamilton and the question. (should)
4. Fix "the same 2,048 words" (CM vs LM). (should)
5. Cut paragraph 5. (should)

---

## The track

**Does it hold together?** Yes, and better than either neighboring track. The question ("what was the computer trusted to decide, and what did it hand back to people?") gets four answers that build on each other:
- 06: in an overload the computer restarted and kept flying, and Houston decided to let it.
- 07: every foreseeable failure had a pre-woven answer, and the engine was always left to the crew.
- 08: on the one failure with no exit, the computer stepped aside and asked.
- 09: the line between crew and computer moved from flight to flight. The code guarded the crew from itself (P01), and the crew guarded the code (Apollo 14).

The links do real work. 08 sets up LETABORT and 09's fold pays it off. 07 defines POODOO and 09 reuses it, and the engine-off thread runs through 07 and 08. The four openings differ in shape (voice loop, number, dated scene, anecdote). Three of the four endings land on an image: "It kept flying.", "the hand that could stop it was in the cabin" and "Safire's statement stayed in the files." Only 09 slides back into summary.

**Repetition within the track.**
- *The engine belongs to the crew* is stated four times: 07's "The engine" section, 07's closer, 08's COMFAIL2 paragraph, and 08's "Carry On found no automatic answer". Keep 07's closer and one corrected clause in 08.
- *What a restart does* is explained in 06 ("It is not a reboot. The restart empties the computer's queue…"), in 07 ("A job, here, is a piece of work… A restart throws every job away…") and in 08 (a clause). In 07, cut the two definition sentences down to the pointer. (should)
- *Fresh start* in 07 is called *full reset* in 09. Use one term. (should)

**Repetition with 05 Math Against the Clock.**
- 05 already explains the whole mechanism: eight core sets ("EIGHT SETS OF 12 REGISTERS EACH"), five VAC areas, what 1201 and 1202 mean ("They are the computer's 503, and the two alarms of the Apollo 11 landing"), the piling-up SERVICER copies, and the restart ("It is not a reboot."). 06 repeats "It is not a reboot." word for word, re-explains the pile-up as "stubs", and its myths fold argues seven against eight core sets again. **In 06:** drop "It is not a reboot." and cut the restart paragraph to what the landing adds: the monitor kill at FRESH_START_AND_RESTART.agc:559 and Noun 68 vanishing. **In 05** (for the machine reviewer): cut "and the two alarms of the Apollo 11 landing". (should)
- 05's footer copies 06's cold open: "The flight begins a little over seven minutes from the surface of the Moon, with Neil Armstrong asking Houston for a reading on a 1202." 06 then says "a little over seven minutes from the surface" and "Give us a reading on the 1202", so a reader going in order hears the post's best asset twice in a minute. Tease something else in 05's footer, such as the radar with nothing to do. (should)
- PCR 848 and the radar cause recur in 10 and 15 (noted in framing round 2). 06 owns them, and the other posts need one clause each.

**Track top 3.**
1. Fix the factual seams between adjacent posts: 08's "the one place" against 07's findings (must), and 07's reconstructed Luminary 178 against 09's own caveat (should).
2. De-duplicate 06 against 05: the restart paragraph, "It is not a reboot", and 05's footer that spoils 06's opening. (should)
3. Cut 06's in-body hand-offs and rewrite 07's footer, so each post ends on its own image plus one teaser. (should)
