# Track review: The record (posts 10-13)

Reviewer: one reader applying four lenses (general reader, publisher, HN skeptic, sentence reviewer), article by article. Commit 29539f3, branch integrate-2026-12-03. Line numbers are from the print copies in blog/proof/ unless marked "md". Source checks against ../apollo12/virtualagc (b2608ca).

Sentence statistics (`sentence_stats.py --flag`):

| Post | Sentences | Mean | Median | >30 | >40 | Max | Ease | Passive | Tells |
|---|---|---|---|---|---|---|---|---|---|
| 10 Bugs | 124 | 16.0 | 15 | 4% | 2% | 61 (list) | 68 | 13 | 0 |
| 11 Two Spacecraft | 172 | 15.6 | 14 | 6% | 2% | 46 (list) | 60 | 11 | 0 |
| 12 Frequent Flyers | 162 | 17.1 | 16 | 8% | 1% | 43 | 61 | 14 | 0 |
| 13 People | 52 | 14.4 | 12 | 4% | 0% | 32 | 69 | 9 | 0 |

All four are inside the house targets. The flagged "long sentences" are mostly bullet lists that the script joins, so the problems below are about clarity and logic more than length.

Body length, without the Before-publishing list: 10 about 2,080 words; 11 about 3,020; 12 about 2,830; 13 about 790.

---

## 10 The Bugs That Flew to the Moon

**Verdict: ready with changes.** The best-sourced and most gripping post in the track. It has one framing error: it calls all 25 faults "known bugs", and it never explains why a fix finished nine days before launch did not fly.

**Title + subtitle.** "Which known faults flew to the Moon, and why were they allowed to?" The post answers the first half richly. The second half gets two short paragraphs at the very end ("Each fault was fenced in"). The obvious "why" is never answered: revision 100, holding the ZOOM fix, is dated 7 July 1969 (line 97), and Apollo 11 launched on 16 July. A reader will ask why the fixed program did not fly. The answer is almost certainly rope manufacture lead time. Post 13 even says the program was "woven by hand into rope memory", but this post never says so, and the 12-04 review rightly removed the unsourced "too late for Apollo 11". **Fix:** find a source for when Luminary 099's rope was released or manufactured (a Luminary memo, Mindell or Eyles) and add one sentence after line 98. If no source exists, say that. (should)

**Opening.** The hook is excellent: "Due to some stupid coding in the 'master ignition routine'". It has a person, an admission and a quoted document, and the stakes arrive two sentences later ("descending with its engine at low thrust and its landing guidance switched off"). Two problems:

- "The coding was a single line near line 600 of the routine's file". "A line near line 600" is clumsy, and the source gives it exactly: `ZOOM = P40ZOOMA` is line 596 of BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc. **Rewrite:** "The coding was one line, line 596 of the routine's file, in the program that landed Apollo 11. It gives one routine a second name:". The colon before code is a display break, so it is fine. (could)
- Paragraph 2 carries the track introduction: "Read that way, with its paperwork beside it, the code becomes a record of how it was made, carried from flight to flight, fixed and signed. The known bugs are a good place to start reading it." The first sentence is the track's question restated as an abstract four-part list. The second is an announcing sentence. Both read as frame, not story. The paragraph is also where the framing error starts: "Every software team ships with a list of known bugs. The Apollo team's list survives… The line flew to the Moon anyway, along with about two dozen other faults." That presents all 25 as items on a pre-launch known-bugs list. They were not. LNY-89 was filed after the landing, the 22 August overflow was found after the flight, and the radar fault (PCR 848) was never on an anomaly list before flight. The kicker's "most of them before launch" is accurate, but the body then drops the qualifier. **Rewrite of paragraph 2:** "Eyles sent the memo on 11 June 1969, five weeks before launch. The line flew to the Moon anyway. By our count, 24 other faults flew with it that MIT had fixed by Apollo 12, most of them reported before launch on forms that survive, signed and dated, next to the code they describe. Read side by side, the forms and the code show how the program was made, carried from flight to flight, fixed and signed." This cuts "a good place to start". (must, for "known")

As a track opener it works. It moves from the flight track to paper, and 09's teaser sets it up ("The series turns to the paper trail").

**Body.** *Argument in one sentence:* Apollo 11's lunar module flew with about 25 faults that MIT fixed by Apollo 12; most were known and fenced in by procedures, and two touched the flight.

- *Where a general reader stalls.* The LNY-89 section (lines 150-176) piles up state vector, P00, P27, MODREG, Verb 96, "SLOAD BHIZ" and "POO" (the source's spelling of P00, unexplained) within about 25 lines. "MIT's support team at Mission Control in Houston recognized what was happening" also skips the event itself: what did the crew or the controllers see? The ZOOM section stalls on "close out the step's restart record" (line 70) and "the restart table booked a task" (line 76). The restart paragraph (lines 73-79) explains it well, but it comes after the code. **Fix:** move "The computer was built to survive restarts…" above the listing, so the reader knows what ZOOM is for before reading P40ZOOMA. (should)
- *Where an engineer objects.* (1) "known" for all 25, above. (2) "by our reading 37 of those changes are repairs". The post never says what makes a change a repair rather than an enhancement, and the methods page only says "By our classification". The 25 depends on that rule. **Fix:** one line in the post or a fold: "A repair is a change whose memo or anomaly report describes wrong behavior in the earlier revision; new features and display changes are not counted." Use whatever rule the catalogue actually applied. (should) (3) "Known, and left in" holds two items, and the second ("Another was found after the flight", line 191) was by definition not known and not left in. It contradicts its own heading. **Fix:** move the 22 August overflow to "The one that showed up" as a coda, or cut it. (should)
- *Facts said twice.* The radar section points the reader to Program Alarm twice in eight lines: "Program Alarm tells that story" (132-133) and "(Program Alarm tells the story)" (140). It also retells 06's "never corrected (Eyles)" and the 13%. **Fix:** keep one pointer, and cut "It had been seen in ground tests… (Eyles)", which 06 owns. (should)
- *Folds.* There are none. Good candidates: the counting rule for 37/23/25, and the LNY-63 second bug (lines 110-124). The LNY-63 story is the most technical stretch, and it adds a second ZOOM fault without adding a new idea.

**Closing + teaser.** "The fence around ZOOM was the 16 keystrokes in Eyles's memo, written out for a crew that never had to type them." It lands: concrete, and ironic without stating a moral. The trouble is that 09's footer already teases "a 16-keystroke recovery in which 'the slightest mistake makes havoc'", so the reader meets the ending in the teaser before the post begins. The paragraph before it opens on a verdict ("Each fault was fenced in.") and then backs it up. That is the thesis-before-evidence shape. The section also sits after the viewer, where many readers will have left. **Fix:** change 09's teaser to TRW reading a printed listing line by line, or to the restart window, and leave the keystrokes for 10's close. Consider putting "Who found them, and why they flew" before "Try it". (should)

The footer teaser to 11 (Pinball, Aldrin, 96.5%) is concrete and does not spoil 11's opening. Good.

**Sentences (murkiest).**
1. Line 23-28 (paragraph 2): rewrite given above.
2. Line 41-43, "Twenty-three of the repairs change code that Apollo 11 carried, and two of them each fixed a pair of faults, so the flown program held 25 faults that Apollo 12's had fixed." **Rewrite:** "Twenty-three of them repair code that flew on Apollo 11. Two of those fixed two faults each, so Apollo 11 flew with 25 faults that Apollo 12's program had fixed."
3. Line 135-136, "The fault began outside the software, in the document that defined how the radar's electronics connected to the computer." Fine, but "Their power ran out of step with the computer's" (130) is vaguer than 06. **Rewrite:** "Their power supply ran out of phase with the computer's, so the counters…"
4. Line 183-186 (44 words, flagged): "MIT ran its own tests… 'No change in the deadband…'". **Split:** "MIT ran its own tests on the flight program. Its answer at the flight software readiness review was 'No change…'."
5. Line 187-189: "The change came in the next program. On the day, Armstrong switched to P66…" The juxtaposition hints that P66 was a response to the rock. **Rewrite:** "The fix came in Apollo 12's program. On Apollo 11 the question did not arise: Armstrong took over in P66…" Use this only if a source supports "did not arise". Otherwise: "The rocking did not appear on Apollo 11, as far as the documents say."

**Figures.** There is one still, of the viewer. In the still (img/17-bug-viewer.png) the code pane shows lines 565-570 ("KILL GROUP 6"), not the amber ZOOM line, so the figure does not show what its caption claims ("the flown Apollo 11 lines lit in amber"). Recrop or scroll it to line 596. The viewer's header still says "One of them caused the landing's 1201 and 1202 alarms", while the post carefully says "lay behind". It also says "key 16 characters" where the post says "16 keystrokes". Make them match. **Missing:** the post's premise is forms "typed… signed and dated". A crop of the LNY-64 form, a NASA/MIT document hosted on ibiblio, would be the single most persuasive image in the track. Check rights first. The viewer link list (lines 205-210) runs in a different order from the post's sections. Matching them would help.

**Top 5 fixes.**
1. Stop calling all 25 "known bugs". Say most were reported before launch, and that LNY-89, PCR 848 and the overflow were not. (must)
2. Answer "why were they allowed to" for the 7 July fix: source the rope lead time, or say there is no source. (should)
3. Give the rule behind "37 repairs" in one line or a fold. (should)
4. Fix 09's teaser so it does not give away 10's last line, and move "The computer was built to survive restarts" above the ZOOM listing. (should)
5. Move or cut the 22 August overflow, which contradicts its heading, and cut the duplicate Program Alarm pointer and the radar retelling. (should)

---

## 11 Two Spacecraft, One Program

**Verdict: ready with changes.** The measurements are clearly and honestly explained, with good controls, but the post is the longest in the track, and a general reader will stall in the wiring section and in an opening that assumes "registers".

**Title + subtitle.** The owner keeps the title. The question subtitle, "How much of them was one?", is answered precisely ("about half", plus 81% of links), which takes the edge off the title's overclaim. It works.

**Opening.** A copied error in a comment is a smart hook for engineers and a good inference ("When two documents share a copying error, they usually share an ancestor."). For a general reader it is cold. "Executive", "job space" and "registers" all arrive in the first two sentences, and the stakes are low (a comment was wrong). Two concrete problems:

- "SEVEN SETS OF ELEVEN REGISTERS EACH." (lunar module, command module). The two bare link labels in parentheses read as clutter in prose. Do the same for "(lunar module, command module)" on line 24.
- "Neither program had that. Each set had 12 registers in both… and the lunar module had eight sets." The reader cannot tell what the command module had. The source (Comanche055 EXECUTIVE.agc, line 168, `NO.CORES DEC 6`) gives seven sets, so the CM comment is wrong only on "ELEVEN". **Rewrite:** "Both were wrong. Each set had 12 registers, and the lunar module had eight sets, not seven." (should)

This comment is also quoted in 05, 06 and 15, as the round-2 general reader noted. As the opening of a record-track post it becomes the fourth appearance. Not fatal, but the cost should be noted to the owner. (could)

The undocking still sits above the opening, but the undocking scene now lives in the closing. Move the still to "One base, two mission layers". (should)

**Body.** *Argument:* the two flight programs are one shared operating base (about half the code, 81% of shared-routine links) with separate mission layers, and the differences fall into four groups.

- *Measurements.* These are well explained. 51.4% has its rule, a sensitivity table (45%, 64%, the chance control of 1.1-1.5%) and an independent recount. 81% is properly restricted in the fold ("counts only links between the 967 routines both programs have under the same name… leaves out every routine only one program has"). One gap matters: the 81% has no baseline. The EDITOR list owes "identical-link share between two releases of the same line (e.g. Luminary 069 vs 099)". Without it, a reader cannot tell whether 81% is high. **Fix:** run the baseline, or add one sentence saying none exists yet. (should)
- *Where an engineer objects.* "Read the chart from top to bottom: first the operating system, then the missions." The chart is sorted by percentage, not by kind, and its 100% block includes P76, Ground Tracking P21 and Stable Orbit P38-P39, which are mission programs. **Rewrite:** "Most of the files at the top are the operating system… most at the bottom are mission programs." (should) The chart also shows Gimbal Lock Avoidance at "0% (1 / 1)", while group 2 says both programs have `WCALC` in that file. Explain it in one clause (the chart counts routine boundaries, and WCALC is not one in the LM), or note it in the caption. (could)
- *Where a general reader stalls.* "The wiring, drawn" (lines 288-311) is the hardest stretch: name-blind matching, 1,164 of 1,460, 86% of 809, 382 of 470, a ratio of 0.35, 1,000 random placements. It ends by admitting that the picture partly produces itself ("Matching by link shape helps produce that, so read the picture as an illustration"). This is the place a reader leaves. **Fix:** keep Figure 3 with a two-sentence caption-level explanation, and move the matcher statistics into a fold or the methods page. (should) Also "STCALL", the parenthetical about return points (lines 221-223) and "LOCSKIRT" lose non-programmers. The STCALL aside about the scanner counting return points belongs in a fold.
- *List-of-facts stretches.* Lines 82-91 and 125-131 are two percentage lists back to back in spirit, separated by forty lines. Each is fine alone. Together with the counting table they make 11 the most numeric post in the series.
- *Folds.* Well chosen: the side-by-side listings, TRNSPSPD, renamed routines and counting rules are all optional depth. "Renamed files and routines" (the unfolded paragraph at 256-266) could move into the same fold as renamed routines.
- *Repetition with 12.* "Has anyone measured this before?" (369-379) and 12's prior-work paragraph (251-255) name the same three items (Rankin, Jones's blog and comment, AGC-Bench) in nearly the same words. Keep it in one post, and point to it from the other or to the methods page. (should)
- 11 says "Frequent Flyers traces the family tree", but 12 has only a release-name fold. The family-tree figure is still owed. **Rewrite:** "Frequent Flyers follows both lines from flight to flight." (could)

**Closing + teaser.** "Both copies of the Executive still described their job space as seven sets of eleven registers." It is a clean bookend, and in a well-built ending it is the one that most earns its callback. The teaser to 12, though, is 12's last line word for word: "because it never knew which body it was falling toward" (teaser) against "It never knew which body it was falling toward, so it never needed changing." (12's close). **Fix:** tease 12's opening instead, which is not spoiled: "When Apollo 8 left for the Moon, its command module program kept a room for code it did not have." (should)

**Sentences (murkiest).**
1. Line 139-140, "The rest of each program reaches the attitude-maneuver rates through one name, LOCSKIRT." **Rewrite:** "Both programs call one name, LOCSKIRT, to choose how fast to turn the spacecraft. Behind that name each has its own code."
2. Line 258, "Nine files that a name match misses pair up on their content or their job." **Rewrite:** "Nine files have different names in the two programs but still pair up, by their code or by their job."
3. Line 269-270, "The matcher that never reads names finds 41 routine pairs with different names whose code or shape still agree." **Rewrite:** "Matching by code and shape alone, without names, turns up 41 pairs of routines that were renamed."
4. Line 346-349, "Whichever rule you take, the half of each program that flies one particular vehicle… has almost nothing in common with the other craft, and that holds the share near half." **Rewrite:** "Under every rule, the vehicle-specific half of each program (autopilots, re-entry, landing) shares almost nothing with the other craft. That is what holds the total near half."
5. Line 47-49, "Counted line by line and link by link, the two programs turn out to be one shared base with two different mission layers on top." This states the verdict before the evidence (the house's thesis-first pattern). It can stay if the next paragraph shows the evidence quickly, which it does. Keep, but cut "turn out to".

**Figures.** Figure 1 is right and readable. It needs a phone check (48 bars). Figure 2 says only "two tangles look nothing alike, and that says little". A figure the text itself dismisses is a candidate to cut. Keep Figure 3 alone. (could) The undocking still belongs at the close.

**Top 5 fixes.**
1. Move the matcher statistics in "The wiring, drawn" into a fold, keep Figure 3 and consider cutting Figure 2. (should)
2. Change the teaser to 12 so it does not quote 12's last line. (should)
3. Opening: say what the command module had (seven sets of 12), and drop the bare "(lunar module, command module)" labels. (should)
4. Give the 81% a baseline, or say there is none. Fix "first the operating system, then the missions". (should)
5. De-duplicate the prior-work paragraph with 12. Move the undocking still to the close. (should)

---

## 12 Frequent Flyers

**Verdict: needs work.** The data and the Rankin cross-check are the track's strongest method, but the headline answer, "7-9% new for the first landing", is mis-stated for the command module, and the opening spends four different 91%s in 35 lines.

**Title + subtitle.** "How much of Apollo 11's software was written for Apollo 11?" This is the right question. The post's answer is "The last 7-9%, new for the first landing" (line 119). For the lunar module that is fair: 93% of the code was already in Luminary 069, two months earlier. For the command module it is not. The 8-9% is the share missing from Apollo 8 and 9's programs, so it includes everything added for Apollo 10. Rankin, quoted in this post, counts 2,035 new words for Apollo 10 and "only 110" for Apollo 11. The post's own command module example contradicts the claim. "the CSI/CDH rendezvous programs P32 and P33 from the opening" is listed as new for the first landing, yet the post dates the first command module release with that code (Colossus 2, which is Comanche) to April 1969. That release is Apollo 10's line. **Fix:** "Of the lunar module's code, about 7% was new since Apollo 10's program two months earlier, mostly the landing itself. Of the command module's, about 8-9% was new since Apollo 9, but Rankin's counts put almost all of that in Apollo 10's release (2,035 words) and only 110 words in Apollo 11's." Move P32/P33 out of the "new for the first landing" bullets, or label them "new since Apollo 9". (must)

**Opening.** "A room with no code" is a real mystery with a quoted header and memory map, and the reader wants to know where the code was. Two problems:

- "CSI and CDH rendezvous programs" (line 26-27) is never expanded anywhere in the post. Give the plain meaning once: "the programs that plan the chase's first two engine burns".
- Paragraph 2 abandons the mystery for the thesis, and the numbers collide: "91% of the code lines that would fly in Apollo 11's command module" (31), "about 91% of Apollo 11's lunar module code was still on board" (33; the table says 90.5%), then "91% in Luminary 099" (48, the P32-P33 file) and "a little better (91%)" (63). Four 91%s measure four different things. A reader will merge them. **Fix:** cut the Apollo 15-17 sentence from the opening (the table carries it), and give the P32-P33 shares as counts or with "of the file". (must)

"Code that crossed between spacecraft was the rare case, and code that stayed put was the common one." This is a tidy antithesis that tells the reader the answer before the mystery is solved. Cut it. The "One block crossing over is the exception" paragraph (68) already says it in its place. (should)

**Body.** *Argument:* most of Apollo 11's software had flown before and kept flying, because MIT grew two programs by editing them flight to flight, and one block even crossed from one spacecraft to the other.

- *Measurements.* These are explained well: the code-line rule fold, the wrong-partner control (1.5%), the runs-of-four sensitivity, the Rankin size check with its honest limits ("it cannot vouch for the Apollo 15-17 or Skylab figures"), and starred reconstructions. Two bases (whole program against "inside routines", about 85%) alternate, and the post flags each switch, which is correct but tiring. Fine as is.
- *Where a general reader stalls.* "J missions" (line 71) is used before it is explained (line 172). "Recycling was the plan" is the round-2 general reader's skip point. It holds Rankin's word counts, of which the best fact ("about 143,000 new words for programs that each held at most about 40,000") is the track's most striking number and is buried mid-paragraph. Lead the section with it. "That part is our evidence" (58) is murky; see below.
- *Where an engineer objects.* The 7-9% (above). Also "Could it be a typing shortcut instead?" is a rhetorical-question opener, and the series' HN reader counts these. **Rewrite:** "A typing shortcut is the other possible explanation."
- *Structure.* The title section, "The frequent flyers", comes last, after "How we counted" and "Can we trust the numbers?". The reader reaches the payoff after the methods. Keep the CALCTFF close, but move the trip counts up, right after "After Apollo 11", and leave only CALCTFF as the coda after the methods. Or fold all of "Can we trust" except its first paragraph. (should)
- *Folds.* All well chosen (release names, code line, Rankin check). The footnotes are good.

**Closing + teaser.** The CALCTFF comment and "It never knew which body it was falling toward, so it never needed changing." This is owner-kept and a fine last line, but 11's teaser has already used it (see 11). The teaser to 13 (ENEMA, KLEENEX, MR.KLEAN, Shakespeare) is lively and quotes 13's first "voice" rather than its opening. Good.

**Sentences (murkiest).**
1. Line 29-31: "The missing code would turn up in the other spacecraft first. Code that crossed between spacecraft was the rare case…" **Rewrite:** "The missing code was already flying, in the other spacecraft." Then cut the rare/common sentence.
2. Line 57-58, "Neither document says the code came from the lunar module; that part is our evidence." **Rewrite:** "Neither document says the code came from the lunar module. That comes from our comparison of the code."
3. Line 233-236 (43 words, flagged): "They are the same size; ours is 0.97 to 1.37 times his… so differences the typists missed can add only a few points of similarity." **Split:** "They are the same size: ours runs 0.97 to 1.37 times his, across changes of 215 to 2,310 words. His changes are a few percent of each program, so a difference the typists missed can add only a few points." The colon here introduces a measurement, not a setup. If house style forbids it, use a full stop.
4. Line 211-213 (40 words, flagged): "We pair each Apollo 11 file with its counterpart…" Split after "in order".
5. Line 279-280, "8 trips: 12% of the code. Mostly code that flew every trip in its own spacecraft only." **Rewrite:** "8 trips: 12% of the code, mostly routines that flew on every trip of one spacecraft and never in the other."

**Figures.** The mission strip is excellent: phone-wide but legible, with the legend in the image. The lineage chart and moon-trips chart are the right ones. The Rankin chart's axis label does not yet say "inside routines" (an open item). This matters because the post makes a point of the basis. The redrawn family tree is still owed. The mission strip mostly covers it, so the owed figure could be dropped.

**Top 5 fixes.**
1. Correct "7-9% new for the first landing" for the command module, and move P32/P33 out of that list. (must)
2. Untangle the four 91%s in the opening, and cut the Apollo 15-17 sentence there. (must)
3. Expand CSI/CDH once, and define J missions at first use. (should)
4. Move the trip counts ahead of the methods sections, keeping CALCTFF as the coda. (should)
5. Lead "Recycling was the plan" with the 143,000-against-40,000 fact, cut the rare/common antithesis and the rhetorical question. (should)

---

## 13 The People in the Code

**Verdict: ready with changes.** It is short, warm and readable. It is the one post a non-programmer will share. But the quotes are mostly listed rather than shown in context, and the closing repeats the opening almost word for word.

**Title + subtitle.** "What did the programmers leave of themselves in code that had to work?" The post delivers this: signatures, four voices, shared jokes. Good.

**Opening.** "Adler and Eyles signed the code that lights the lunar module's engine." It is concrete and quotable, with the Garter motto, a Latin warning and "TEMPORARY, I HOPE HOPE HOPE. It flew to the Moon." Paragraph 2 ("tested in simulation… woven by hand into rope memory… And they are full of people") sets up the contrast well. One snag: "NOLI SE TANGERE" is garbled Latin (the phrase is *noli me tangere*). Latin readers will notice, and the series marks typos with [sic] elsewhere. Add "[sic]", or a clause saying it is a garbled "touch me not". (should)

**Body.** *Argument:* even in code with no room for error, the programmers left jokes, quotations, doubts and snark in the margins, and much of it flew in both spacecraft.

- *List-of-facts.* Each "voice" paragraph is a string of quotes with little context. A general reader cannot parse "HOPEFULLY ?GUIDSUB DID NOT / CLOBBER RATT1 AND VATT1", and "THE PHILOSOPHY OF GUILDENSTERN" is left unexplained. The source shows the joke: the routine's label is split across two lines as `GUILDEN` / `STERN` (LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, lines 144-145), and the "philosophy" is the rule for switching between P66 and P67 when the commander moves the throttle or attitude switch. One sentence would turn a puzzle into a delight. (should) The post says "Each egg shows the lines around it, so you can see what the joke sits next to", but the prose never does this once. **Fix:** tell one egg in full, with what the code around it does. "TEMPORARY, I HOPE HOPE HOPE" is the obvious one: it sits on a call to STOPRATE in the landing guidance. (should)
- *A missed link to the track's data.* The "HOPE HOPE HOPE" comment is in Luminary 069, 099, 116 and 131, and is gone by 178 (checked in b2608ca). So the "temporary" call flew on Apollo 10 through 13 before someone took it out. That one fact joins 13 to 12's lineage measurements and gives the track a closing beat drawn from the record. Verify it with the lineage viewer before using it. (could, high value)
- *Engineer objection.* "None of this was needed to fly, and none of it went into the rope". Labels such as ENEMA did go in as addresses, just not as names. This is defensible as written, since "this" means the wording. Could.
- The Shakespeare attribution error (the program says Act 2, Scene 4; it is 4.7) is in Sources only. It is a human, charming fact, so move a clause into "Grand quotes". (could)
- *Folds.* None, and none are needed at 790 words.

**Closing + teaser.** The closing paragraph does three things. It makes the no-budget point ("the margins were the one place with no budget", a good callback to 04). It recaps the track ("Most of it had been carried forward… some of it flew with known faults fenced in, and parts of it were signed"). And it restates the opening almost verbatim ("Adler and Eyles signed the code that lights the engine, under a Garter motto and a Latin warning… hoped three times that a call in the landing code was temporary, and it flew"). The recap is a tidy triplet, the HN tell, and the restatement is the "ending restates the opening" pattern earlier rounds flagged. **Fix:** keep the no-budget sentences, and replace the recap with one concrete sentence that answers the track question. Then end on the unsigned programmer, said once, in new words, or on the Apollo 10-13 life of the "temporary" call if verified. Drop the second Adler and Eyles sentence. (should)

Also, "some of it flew with known faults fenced in" repeats 10's framing. If 10 is fixed (not all were known), fix it here too: "some of it flew with faults MIT had found and fenced in".

The teaser to 14 ("a simple alias check flags ZOOM = P40ZOOMA on its first run, along with 56 others") is strong, and it nicely brings back 10's opening line. Good.

**Sentences (murkiest).** The prose is the cleanest in the track (0 flagged).
1. Line 77-79, "Set beside the listings of earlier flights and the anomaly forms, the code keeps its own history." This is abstract. **Rewrite:** "Set beside earlier listings and the anomaly forms, the same code shows where it came from, what was wrong with it and who wrote it."
2. Line 24-25, "Some signed their work, as Adler and Eyles did. The rest we sorted into four voices." It is unclear whether "the rest" means the rest of the people or the rest of the material. **Rewrite:** "A few signed their work, as Adler and Eyles did. Everything else they left falls into four voices."
3. Line 73-74, "In a program where every word had an owner and every bit a price, the margins were the one place with no budget." Keep it. It is one of the track's best sentences.

**Figures.** There is only the egg viewer iframe, and no still for print or RSS. Add a still of the viewer open on one egg, as 10 has. (should) The EDITOR item to deep-link 3-4 eggs from the prose is still open. Do it, because it is the cheapest way to "show the context".

**Top 5 fixes.**
1. Rewrite the closing so it does not restate the opening or recap the track as a triplet. (should)
2. Show one egg in context ("HOPE HOPE HOPE" on STOPRATE), and explain the GUILDEN/STERN pun. (should)
3. Mark "NOLI SE TANGERE" [sic]. (should)
4. Add a viewer still, and deep-link 3-4 eggs. (should)
5. Verify and use the Apollo 10-13 life of the "temporary" call. Fix "known faults" to match 10. (could)

---

## The track

**Does it hold together and answer its question?** Mostly, yes. The track question is "What does the code itself say about how it was made, reused, fixed and signed?" 10 answers "fixed", 11 and 12 answer "reused" and "made", and 13 answers "signed". The order works. 10 is the most narrative and the best opener after the flight track. 11 and 12 are the numeric middle. 13 is the light coda, which suits a track that ends before the judged-today pair. The weak point is that the track's two numeric posts sit back to back and together run to about 5,800 words of percentages. A reader who came for stories meets 51.4%, 52.3%, 81%, 96.5%, 99.6%, 91%, 92%, 93%, 99.3%, 97.5%… in a row. Cutting the wiring section of 11 and moving 12's trip counts up (above) would ease that more than any reordering.

**Repetition within the track.**
- *Teasers spoil closings twice.* 09's teaser gives away 10's last image (the 16 keystrokes), and 11's teaser quotes 12's last line. 12's and 13's teasers are fine. Rule of thumb: tease an opening or a middle, never the coda. (should)
- *Prior work* (Rankin, Jones, AGC-Bench) appears twice, in 11 and 12. Rankin is introduced from scratch in both. (should)
- *The same file appears in three of four posts:* BURN,_BABY,_BURN (10's code, 11's file-name aside, 13's opening). See below.
- *"Known faults fenced in"* (13) echoes 10's "Each fault was fenced in". That is a deliberate callback, and it is fine once 10's "known" is fixed.
- *The register comment* that opens 11 is the fourth quotation of it across the series (05, 06, 15).
- *The radar/1202 story* in 10 retells 06 (13%, "never corrected", PCR 848) with two pointers to 06. Trim to one pointer.

**10 and 13 both open on Don Eyles, three posts apart. Does it matter?** Less than it seems. The two openings are different kinds of moment: 10 opens on Eyles's memo apologizing for "stupid coding" in the master ignition routine, and 13 opens on Adler and Eyles signing that same routine. Three posts apart, a reader will notice the name. They will notice more that both openings are about the same file, and right now neither post acknowledges the other. Left as is, it reads as an accident. Acknowledged, it is a bookend. The track opens with the author of the ignition code admitting a mistake in it and closes with him signing it under a warning not to touch it. **Recommendation:** keep both openings (the owner has kept 13's BURN, BABY, BURN opening, and Eyles is not a series guide, which this does not make him). Add one clause in 13 that names the link, for example after the Latin warning: "(the same file whose ZOOM line Eyles had called 'stupid coding' in June 1969; see The Bugs That Flew)". Then make sure 13's closing does not end on Adler and Eyles a second time, which makes three Eyles beats in one track end. One more Eyles mention matters more than either opening: 10's radar paragraph cites "(Eyles)" for 06's material. Cutting that keeps Eyles in 10 to his own memos. (could)

**Ranked track-level fixes.**
1. 12's command module "7-9% new for the first landing" contradicts its own Rankin numbers and P32/P33 dating. (must)
2. 10's "known bugs" framing covers faults found during and after the flight. 13's recap inherits it. (must)
3. Teasers (09 to 10, 11 to 12) give away the next post's last line. (should)
4. Deduplicate prior work (11/12), the radar retelling (10/06) and the double Program Alarm pointer. (should)
5. Lighten the numeric middle: fold 11's matcher statistics, move 12's trip counts up, and lead "Recycling was the plan" with 143,000 against 40,000. (should)
