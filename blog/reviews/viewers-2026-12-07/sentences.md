# Sentence review: the seven Apollo 11 viewers (commit 5d292b6)

Reviewed 2026-12-07 from the repo files and the rendered live pages. The 1969 code and memo quotations were not reviewed. Citations are `file:line`, or the egg or bug number. Prose dumps: `/home/joe/.claude/jobs/423d14f4/tmp/sentences/prose/`.

## Measured

Target: mean 14 to 18 words, under 10% over 30, nothing over 45.

| Viewer | Sentences | Mean | Median | Over 30 | Over 40 | Longest | Ease | Grade | Passive |
|---|---|---|---|---|---|---|---|---|---|
| Twin routines | 88 | 14.1 | 12 | 2% | 0% | 40 | 63 | 8.0 | 7 |
| Easter eggs | 94 | 14.7 | 13 | 10% | 1% | 40 | 64 | 8.0 | 11 |
| Bugs | 194 | 19.4 | 17 | 15% | 4% | 53 | 54 | 10.5 | 37 |
| Landing replay | 215 | 12.9 | 11 | 5% | 1% | 45 | 68 | 7.0 | 12 |
| Scheduler | 202 | 12.7 | 11 | 2% | 1% | 53 | 67 | 7.1 | 12 |
| Interpreter | 34 | 14.6 | 14 | 6% | 3% | 41 | 59 | 8.7 | 2 |
| Lineage | 50 | 15.3 | 15 | 4% | 2% | 42 | 69 | 7.5 | 9 |
| Memory map | 18 | 16.8 | 18 | 11% | 0% | 36 | 64 | 8.5 | 2 |

"Longest" is a hand count: the script joins a sentence to a quotation that follows it (it reported 75 for bugs, 46 for eggs). A few lines of JavaScript leaked into four dumps and move those means by under one word. Bugs is the only viewer outside the targets.

## 1. Five to protect

1. "Flew, never triggered" (bugs filter). Three words carry the category.
2. "It is never told when to alarm." (landing:208). It earns trust in the model.
3. "A job slot: a few memory cells holding one job's place and priority. The lunar module had 8." (emulator glossary, Core set). Plain word first, then the number.
4. "A variable that moved house, and a note left behind so the next person knows where it used to live." (egg 62). Concrete and dry.
5. "0 pairs match. Loosen the file, kind or search above." (twin:275). An empty state that says what to do.

## 2. Murkiest sentences (★ = the 15 worst overall)

**Twin** (`viewer/index.html`)
- ★ T1 :102 "Pick a routine from one and its likely twin in the other." The control offers ready-made pairs. → "Pick a pair of routines below, or start with one of the six examples."
- ★ T2 :104 "A test counts only if the pair beats 99% of 20,000 random pairs and every other routine in the partner's file; the kind follows from those verdicts." → "A test passes only if the pair scores higher than 99% of 20,000 random pairs and higher than every other routine in the partner's file. The seven results decide the pair's kind."
- ★ T3 :351 "sfs, the name-blind structural matcher, picked this pair: Comanche → Luminary at tier 1; Luminary → Comanche at tier 1." "sfs" and "tier" are explained only in a tooltip. → "The name-blind matcher also picked this pair, in both directions, one step out from its strongest matches."

**Eggs** (`eggs/template.html`, `eggs/eggs.json`)
- ★ E1 template:70 "Pick a voice and click through; each egg opens the 1969 source with the line lit up." "Voice" and "egg" are unexplained. → "Pick one of the four kinds, then step through. Each entry shows the 1969 source with its line highlighted."
- ★ E2 egg 9 "...and 21 lines later sees them out, like a shop door." Filters, "Surprise me" and direct links open it without egg 8. → "Twenty-one lines after its greeting, P40AUTO sees its visitor out, like a shop door." Egg 19 has the same fault ("The routine itself, not just the file title.") → "BURNBABY is also the name of a routine in that file."
- E3 egg 69 "Two counters in P64, the part of the landing where … Mozart's opera." → "P64 is the part of the landing where the commander can click the hand controller to move the landing point. Two of its counters are named ELVIRA and ZERLINA, probably after the two women Don Giovanni pursues in Mozart's opera."

**Bugs** (`bugs/bugs.json`)
- ★ B1 bug 2 summary (:159) "During Apollo 11 the lunar module's computer integrated an old position-and-velocity record backwards in time while the ground uplinked a new one, and MIT's team in Mission Control recognized it." → "During Apollo 11, while the ground sent up a new position-and-velocity record, the lunar module's computer ran the old one backwards in time. MIT's team in Mission Control recognized it."
- ★ B2 bug 12 what (:1855) "The report's sequence: P70 selected so late … '.3 degrees or 5 degrees'." (45 words, five codes) → "In the report's sequence, P70 is selected so late that the descent fuel runs out. The crew answers a flashing V97N63 (engine failure) with ENTER, then a flashing V99N63 with ENTER again. The second ENTER restores the deadband the crew last set through R03 (V48), '.3 degrees or 5 degrees'."
- ★ B3 bug 5 odds (:778). Three quotations in a row behind "MIT's own runs (Memo #97):", "The report adds:" and "Cost:". Open with a plain sentence ("In MIT's own runs the rocking grew unchecked once, so late that P65 took over first."), then quote.
- ★ B4 bug 11 what (:1730) "In the flown memory map, LPS20.1's storage … 'LMPOS EQUALS RTSTDEX'." (41 words) → "In the flown memory map, LPS20.1 stored the LM's position and velocity (LMPOS, LMVEL) on the same words as the radar-test storage: 'LMPOS EQUALS RTSTDEX'. The Apollo 12 listing notes that LPS20.1 is 'CALLED BY R65'."
- ★ B5 bug 14 (:2172) "(Program Alarm has the sources)", "Program Alarm tells that story." It reads as an alarm; nothing marks a post title. → "(the post 'Program Alarm' has the sources)", linked.
- B6 fix notes, 8 bugs: "Repaired in LUMINARY revision 100 ('…', Memo #91, 7 July 1969), not in the program Apollo 11 flew. Apollo 11 flew revision 99; Apollo 12 flew revision 116." The point comes last and twice. → "Repaired in LUMINARY revision 100, after the revision Apollo 11 flew, 99 (Memo #91, 7 July 1969: '…'). Apollo 12 flew revision 116."

**Landing replay** (`emulator/landing.html`)
- ★ L1 :219 "It was not a telemetry view." It denies a claim the page never made. Cut; start at "Aldrin keyed Verb 16 Noun 68".
- ★ L2 :219 "That took the spare time from about 13% down to 10% or less, below the 13% drain." Two 13% figures with different meanings. → "That cut the spare time from about 13% to 10% or less. The radar was draining 13%, so the computer now had less time than it needed."
- ★ L3 :595 "The timing comes out of the model. The code does not:" "Code" means the 1969 source everywhere else. → "The model gets the timing but not the alarm number. It runs out of VAC areas (1201) where the flight mostly ran out of core sets (1202)."

**Scheduler** (`emulator/index.html`)
- ★ S1 :282 "The orbit job copies R30's: PRIO7, "LESS THAN LAMBERT", a VAC area, repeating after a one-second DELAYJOB, which keeps its core set while it sleeps." → "The orbit job copies the one R30 starts. It runs at priority 7 ("LESS THAN LAMBERT"), uses a VAC area, and repeats after a one-second DELAYJOB. It keeps its core set while it sleeps."
- S2 :284 "Alarm path: BAILOUT1, WHIMPER to ENEMA, every core set freed, restart counter advanced, and only restart groups with an active phase come back, SERVICER from its PHASCHNG." → "An alarm goes from BAILOUT1 through WHIMPER to ENEMA. Every core set is freed and the restart counter advances. Only restart groups with an active phase come back; SERVICER resumes from its PHASCHNG."
- S3 :212 "Each re-requests a PRIO30 MONDO job every second." → "Each display asks for a refresh job (priority 30) every second."

**Interpreter** (`interpreter/index.html`)
- ★ I1 :64 "Pick an orange line to take its word apart and see the native routine that runs it." A lay reader takes "word" as text. → "Pick an orange line. The panel splits its stored number (a 'word') into operations and links to the native routine that runs each one."
- I2 :144 "The assembler stored it complemented." → "The assembler stored it with every bit flipped."
- I3 :75 "Words: the assembled octal contents of each line" → "Third column: the numbers, in octal, that each line became in memory".

**Lineage** (`lineage/index.html`)
- ★ N1 :326 "CALCTFF flew whole on 21 of 22 flights". "Flew whole" is defined only inside the closed "Method details". → "Every code line of CALCTFF flew on 21 of 22 flights".
- N2 :107 "…for both spacecraft. Load a routine from any of them on the left; … The strip in the panel shows where else it flew." → "Fifteen Apollo Guidance Computer programs survive, for the command module and the lunar module, from Apollo 8 (1968) to Skylab and Apollo-Soyuz (1973-75). Pick a routine from one on the left. The right side shows its closest match in another program, line by line. A row of tiles shows which missions carried it."
- N3 :150 "(13 command module, 9 lunar module; Apollo 15, 16 and 17 count three times, Skylark four)" → "(13 command module, 9 lunar module). A program counts once per flight: three times for Apollo 15, 16 and 17, four for Skylark."

**Memory map** (`memory/index.html`)
- ★ M1 :69 "Its colour says how many separate jobs took turns living in it". The page says "tenants" everywhere else, and "job" means something else on the emulator. → "Its color shows how many tenants, meaning separate uses, took turns living in it".
- M2 :83 "A tenant is a group of names on the word that code uses together: two names are one tenant if…" → "A tenant is a group of names for one word that the code uses together. Two names count as one tenant if…"
- M3 :83 "That is an estimate: two names for the same data used in different files count as two tenants, and two different variables used in one file count as one." → "The count is an estimate. Two names for the same data count as two tenants when different files use them. Two different variables count as one when one file uses both."

## 3. Labels and controls

| Viewer | Current | Problem | Replacement |
|---|---|---|---|
| Twin | chips "perfect twin", "same name only", "renamed twin", "wrong guess"; menu "full twin", "namesake (name only)", "disguised copy (renamed)", "structural guess (no layer agrees)" | two names per kind; "layer" appears nowhere else | one name per kind; "no test agrees" |
| Twin | guide "code, its shape, comments, numbers, variables, connections and position"; panel "code text, body shape, comments, literals, data touched, wiring, placement" | two names per test | the guide's words in the panel |
| Twin | "verdict" for a test result and for the pair's kind | one word, two things | "result" per test, "kind" per pair |
| Twin | "Routine pair (from the list the choices above leave)" | instruction in a bracket | "4. Pick a pair" |
| Twin | "Archetype", "Usage: reached / orphan" | jargon | "Role (automatic label)", "Called by anything: yes / no" |
| Twin, eggs, bugs | "‹ Prev" | clipped | "‹ Previous" |
| Bugs | "How likely" | also holds the workaround and how it was found | "Odds and workaround" |
| Bugs | "Happened on Apollo 11"; note openers "Seen." (bug 2), "Happened." (bug 14) | one status, two words | "Happened." in both |
| Emulator | lanes "PRIO30", "PRIO20", "PRIO7" | code names as labels | "Displays (priority 30)", "Navigation (20)", "Orbit math (7)" |
| Emulator | "Step 10 ms", "TIME S", "Apollo 11 drain" | units as words; "drain" unexplained | "Step 0.01 s", "Seconds", "Apollo 11 load" |
| Emulator | link "What the words mean" → heading "Plain words"; link "What happened, and why" → "The flight record beside the model" | link and target differ | same words at both ends |
| Emulator | heads "Core sets", "VAC areas" | captions say "job slots", "scratch pads" | "Job slots (core sets)", "Scratch pads (VAC areas)" |
| Scheduler | "Monitor displays", "Variable SERVICER", "Modern float64", "Iteration" | jargon; text says "passes" | "Displays the crew is watching", "Stretching beat", "Modern arithmetic", "Pass" |
| Interpreter, memory | "Computer" | the choice is a program; lineage says "Program" | "Program" |
| Interpreter | "Jump to label" | "label" unexplained | "Go to a routine" |
| Lineage | "Left lines present on the right" | hard to parse | "Share of the left routine found on the right" |
| Lineage | tiles "no LM", "not there"; menus "CM", "LM" | terse, unexpanded | "no lunar module flew", "not in this program"; spell out |
| Memory | "named, no code uses it by name"; "E3 (switched)"; "165 used · 11 shared" | double "name"; unexplained | "named but never used"; a legend line: "Banks E3 to E7 are switched in one at a time. Shared = two or more tenants." |

## 4. Instructions

- Twin: wrong (T1), then a 150-word guide. Use T1.
- Eggs: present but coded (E1).
- Bugs: missing ("for each one you can read…"). Add "Pick a bug from the list."
- Landing, scheduler: "Hover over anything for a plain explanation; click it to see the 1969 flight code." Good and early. Add "The replay starts on its own; Pause stops it."
- Interpreter: "Pick an orange line…" Well placed (I1).
- Lineage: lede sentence 2, then a four-step guide. Use N2.
- Memory: "Pick a square to see its tenants, the line in the source that put each one there, and the code that uses it." Keep. A failed search shows nothing; add "No variable by that name."

## 5. Jargon before explanation

- Twin: routine, sfs, tier, literals, wiring, layer, PageRank, fan-in.
- Eggs: egg, voice, P00, P64, restart, bank register, gain.
- Bugs: restart (used in bug 1, defined in bug 10), P63, Servicer, TIG, LGC, TRW, MIT/IL, PCR, LUMINARY 1A, erasable, the V97N40 notation, the 102:33:05 clock.
- Landing: scheduler, MET (in the NOW line before its definition), P63, Verb 16 Noun 68, Waitlist, MONDO, DUMMYJOB, high gate, drain.
- Scheduler: Kepler, SERVICER, MONDO, Boxcar, Lambert, float64, "KEPLOOP bracket on x (√m)", TAU.
- Interpreter: word, opcode, operand, octal, assembled, complemented, dispatcher, label.
- Lineage: the six program family names, CM, LM, ASTP, J missions, "reconstruction".
- Memory: tenant (defined only in the bottom note), bank, switched, erasable, "E5,1400".

## 6. Every sentence over 35 words

- Twin :104 "We checked the method rather than every answer: …" (40). Split: "We checked the method, since we could not check every answer. Where the names can be compared, the name-blind matcher agrees 86% of the time (694 of 809). A separate recount, written without these tools, redid the post's main figures."
- Twin :146 "Verdicts: match = …" (37). Keep: a definition list in a closed panel.
- Egg 69 (36): E3. Egg 1 (40): end the sentence at 'BURN, BABY, BURN', then "The phrase began as Los Angeles DJ Magnificent Montague's on-air catchphrase and became the slogan of the 1965 Watts riots." Egg 71 (37): keep, mostly quotation.
- Bugs template:88 lede (36). Split: "MIT or its reviewers wrote down each bug here in 1969. Pick one to read the lines that flew, the fix that came after, and who reported it and when."
- Bug 4 what "At ignition its exit was set …" (36). Split after "P63DISPS": "That entry goes straight to the display. It skips the test of FLUNDISP, …"
- Bug 5 what "TRW found that late in P64 …" (42). Keep the quotations; move the two sources into a following sentence.
- Bug 5 odds, bug 11 what, bug 12 what (41 to 53): B3, B4, B2. Bug 5 day: new sentence at "The report's disposition".
- Bug 13 what "Bad starting conditions could …" (37): split before "and make the guidance exit". Bug 13 fix note (43): "Assembly Control Board request L2 went into LUMINARY revision 102, after the program Apollo 11 flew. Its purpose: '…' (Memo #91, 7 July 1969)."
- Bug 14 summary, what, odds (36, 37, 37): split each at the semicolon or at ", so".
- Bugs 2 day, 8 odds, 10 what, 12 odds: keep. Each is two sentences the script joined.
- Landing :221 "In P64 (from 102:41:32) …" (38). Split: "… even with no display, so the alarms came back. They stopped when Armstrong took attitude control (ATT HOLD) and then selected P66, which needed less computing."
- Landing :222 Sources (45): keep, a citation list. Landing :275, :276 (38, 36): split at the semicolon and at ", so which".
- Scheduler :294 boxcar (53). Split in three: the timetable, why that size, the cut-off rule.
- Interpreter :66 (41) and :81 (36) repeat each other. Keep :66, delete :81.
- Lineage :148 (36): give the bracket its own sentence. Lineage :149 (42): set as a four-line list.
- Memory :83 "Areas the computer hands out …" (36). Split at the semicolon; link "post 03".

## 7. House-style tells

- "Not X but Y": egg 34 "Not a function but a flag:"; egg 29 "Not magic:"; egg 19 "The routine itself, not just the file title."; twin :103 "by algorithm, not read one by one"; twin :114 "Read the verdict, not the number:"; landing :214 "Priority, not time slots"; landing :219 "It was not a telemetry view."; scheduler :289 "illustrative round numbers, not measurements:"; bug 5 fix note "Not a coding error: a known behaviour".
- Colon setups: twin :102 "Apollo 11 carried two programs:"; eggs template:70 "they left themselves in it:"; "The report's cause:", "The report's sequence:", "The report's disposition:" (bugs 5, 6, 10, 11, 12); scheduler :155 "It managed by taking turns:".
- Closing quip: egg 66 "The word 'somehow' does a lot of work." Landing :274 "One point of spare time is the difference between no alarms and constant alarms." is a finding; keep.
- Hype and filler: scheduler :155 "the famous 1201 alarm"; emulator :767 "the work is simply lost".

## 8. Consistency across the seven

- American spelling: "colour" (twin :116, :140, :147; lineage :115, :142; memory :69), "maths" (interpreter :64), "neighbouring" (landing :174, scheduler :177), "behaviour" (bugs.json :788), "centre" (bugs.json :1216, :1217; eggs.json :1479), "recognises" (lineage :147).
- "Comanche055", "Luminary099" (twin, eggs, emulator) against "Comanche 055", "Luminary 099" (bugs, interpreter, memory, lineage).
- "Pick", "Choose" and "Load" name one act. Use "Pick".
- "click through" (eggs), "Click a tile" (lineage, twice), "click it" (emulator) on pages phones use; only twin says "(or tap)".
- The 2-second cycle is "beat", "tick", "frame", "pass" and "guidance period". The orbit job is "Kepler", "orbit calculation", "orbit math", "orbit job" and "solve". Pick one each.
- Method notes carry six titles ("How these were found", "How this is counted.", "Method details", …). Use one.
- AI credit: "An AI model (Anthropic's Claude Opus)" (twin, interpreter), "An AI agent (Anthropic's Claude)" (eggs), none on the other four.
- Listing legend: twin "gap: the other side has extra lines here", lineage "hatched: nothing opposite".
- Times: landing gives the mission clock and the Eastern time once. Bugs gives 12 mission-clock times with neither.
- Dates are day-month ("20 July 1969") on every page; American style is "July 20, 1969". Owner's call.

## 9. Contradictions and unsupported claims (flagged, not fixed)

- Twin :104 "470 renamed pairs" (967 + 470 = 1,437); twin :148 "475 renamed pairs".
- Twin :104 "Many of the 470 renamed pairs … are probably wrong". The menu puts 382 of them under "structural guess", four in five.
- Landing :173 tooltip: priority 30 "is the highest priority here"; the page lists LRHJOB, LRVJOB and HIGATJOB at 32.
- Landing :175: lane "Not used in descent", tooltip describes the Kepler job.
- Landing :208 "Any alarm you see comes from job slots running out"; the model's alarms are 1201, scratch pads by the page's glossary.
- Landing :186 tooltip "Simulated seconds since the start." on a register that shows MET (from the source; hover not tested).
- Emulator :594, :616 "press Replay the landing". No such button exists.
- Interpreter: an "(empty)" second opcode still shows "runs it" (CONIC_SUBROUTINES line 876).
- Bugs footer "Luminary 099 rev. 1" against "revision 99" in the notes: two numbering schemes, unexplained.
- Bug 4 odds "the day before launch": its citation shows no date.

## 10. Scores (clarity of words, 1 to 5)

Landing replay 4. Scheduler 4. Easter eggs 4. Lineage 3.5. Memory map 3.5. Twin routines 3 (two vocabularies). Interpreter 3 (assumes "word", "opcode", "octal"). Bugs 3 (exact but dense).

## 11. Top ten changes, in order

1. **Bugs.** Open every "What could go wrong" and "How likely" with a plain sentence before the quotations; split the notes over 40 words (bugs 5, 11, 12, 13).
2. **Twin.** One name for each of the eight kinds and seven tests across chips, menu, guide and panel; drop "layer"; fix the instruction (T1) and the 470/475 mismatch.
3. **Landing.** Rename the PRIO lanes in plain words and correct the two tooltips ("highest priority here"; Kepler under "Not used in descent").
4. **All.** American spelling: colour, maths, neighbouring, behaviour, centre, recognises.
5. **Landing.** Cut "It was not a telemetry view."; rewrite the two-13% sentence (L2) and the "The code does not" note (L3).
6. **Bugs.** Explain the mission clock once, with the Eastern time; name and link the "Program Alarm" post; define restart, TRW and the verb-noun codes at first use; add "Pick a bug from the list."
7. **Memory.** Say "tenants" in the lede in place of "jobs"; explain "(switched)" and "shared"; show a no-match message.
8. **Interpreter.** Explain "word" and "opcode" in the lede (I1); replace "complemented"; delete the duplicate method note; rename "Computer" to "Program".
9. **Eggs.** Make eggs 8, 9 and 19 stand alone; remove "Not a function but a flag", "Not magic:" and "does a lot of work"; split eggs 69 and 1; replace "voice" and "egg" in the lede.
10. **Lineage and all.** Replace "flew whole", "Left lines present on the right" and "no LM"; spell out CM and LM; "pick" or "tap" for "click" and "Previous" for "Prev" on every page.
