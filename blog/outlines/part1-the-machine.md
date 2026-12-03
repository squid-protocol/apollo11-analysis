# Part 1, "The machine": detailed outlines for posts 1-4

Prepared 2026-12-03 from `sym-blog10` (= origin/main da710fb). Drafts read: `blog/06-the-fourth-astronaut.md`, `blog/09-computer-inside.md`, `blog/08-many-tenants.md`, `math-against-the-clock.md`; eggs from `tools/eggs_data.py`.

## Source and line numbers (DECIDED 2026-12-03)

Every AGC quote and line number below is from Virtual AGC, commit b2608ca (`live/apollo12/virtualagc`, the same text as `live/rescan-fbe02c/src_*`), the series source by the owner's decision of 2026-12-03. The outlines for posts 1 and 4 were first written against the chrislgarry mirror (`live/sym/src_*`); on 2026-12-03 every citation was moved to Virtual AGC by finding the quoted text again, and every quote was re-copied from the Virtual AGC text. Mirror-only wording that changed in the move (for the record):

- `PRM MEANS THAT THE REGISTER IS PERMANENT.  IE., IT` is `PERMANENT,  IE. IT` in Virtual AGC.
- `(THIS IS LOGICAL EQUIVALENCE, NOT SHARING.)` is `NOT SHARING)`.
- `KALCMANU STORAGE, CAN OVERLAY GSAV.` is `KALCMANU STORAGE. CAN OVERLAY GSAV.`
- Comanche `CONIC INTEGRATION STORAGE. -- MAY NOT SHARE WITH SERVICER --` is `-MAY NOT SHARE WITH SERVICER-`.
- Luminary `P32-P35, P72-P75 STORAGE.  -- PERMANENT --` is `-PERMANENT-`.
- The mirror's "MIGNIGHT" [sic] is "MIDNIGHT" in Virtual AGC.
- Page marks (`## Page 393`) and the listing's assembly date are transcriber notes in Virtual AGC (lines starting `##`), not 1969 code: never quote them as AGC.

---

## Post 1. The Fourth Astronaut

**Title / subtitle.** Keep "The Fourth Astronaut". Suggested subtitle (NEW): "Apollo 11 was flown by a 72 KB computer that you talked to in verbs and nouns. Where it sat, what it was made of, how the crew spoke to it, and what its code was saying at each moment of the flight." (The draft's subtitle lists topics; this one states the message.)

**Message.** A computer with 72 KB of program memory, spoken to in two-digit verbs and nouns, flew Apollo 11 from launch to splashdown.

**Reader takeaway.** "The Moon computer had less memory than one photo on my phone, the programs were literally woven into wire, the astronauts talked to it with verb-noun codes like V16 N68, and its code has a line for every moment of the flight, from 'are we on the surface?' to letting go for the parachutes."

**Opening (hook).** The size comparison, in one line, then the picture: "The animated picture further down this page is about 30 times the size of all the program memory that landed on the Moon." (Draft 06 §6: GIF 2,176,513 bytes vs 73,728 bytes = 29.5x.) Then the owner's question, corrected as the EDITOR note suggests: "Would you go to the Moon with less memory than one photo on your phone?" (phone photo ~3 MB, about 40x). Not the emoji line (the draft's own note shows it is backwards: one emoji is 4 bytes).
Alternative hook if the GIF moves to the top: open on the GIF itself as a silent teaser, caption "Everything you see here was run by 72 KB".

### Paragraph outline

**A. Smaller than a photo** (draft §"grandmother" + §6, moved up: the memory comparison is the hook)

- ¶1 The claim. Two copies of the same small computer, one per spacecraft; each with about 72 KB of program memory and 4 KB of working memory; everything the spacecraft knew about position, pointing and engine timing went through those few kilobytes. (Draft 06 ¶1.)
- ¶2 The squares figure: one square = 1 KB; 4 orange (erasable, 2,048 words), 72 blue (fixed rope, 36,864 words = 36 banks of 1,024). Bank count from the code: fixed banks 00 to 43 octal in Luminary 099. Hardware figures: MIT R-700 Vol. III, Table 2-I, p. 27. **Figure: existing kilobyte-squares SVG (draft §6).**
- ¶3 The log-scale bar chart and the plain list: GIF ~30x the program memory; one phone photo ~40x; phone working memory (8 GB) ~2 million x the 4 KB; one emoji = 4 bytes, room for ~18,000. **Figure: existing log-scale SVG.** Keep the honest caveat line "Its programs were small, not *that* small."
- ¶4 One sentence on how it fit, as a signpost to the rest of Part 1: no operating system, no files, no text; a compact made-up language for the vector maths (→ post 2); working memory shared in turns (→ post 3); numbers as fixed-point fractions with every step timed (→ post 4).
- ¶5 At-a-glance table (keep from draft): two AGCs, Comanche 055 / Luminary 099, 72 KB / 4 KB, 16-bit word (15 data + parity), 11.7 µs memory cycle (~40,000 additions a second), ~32 kg (70 lb), ~55 W (R-700; Tomayko p. 34 says 70 W: footnote), DSKY with 19 keys (Tomayko p. 53).

**B. Who built it** (short; keep Hamilton, cut the debate)

- ¶6 Designed at the MIT Instrumentation Laboratory, built by Raytheon (Tomayko p. 39); programs written at MIT; Margaret Hamilton led the onboard flight software, later as director of its Software Engineering Division. Her "began to use the term 'software engineering'" (MIT News, 2026). One clause for the counter-history (the phrase was in use by 1966 and named NATO's 1968 conference; her own IEEE Software 2018 "would become known years later") — or move that nuance to the methods page and keep only the MIT News line. Her death, 30 September 2026, at 90 (MIT News).
- ¶7 The rhetorical line from the draft, kept: "When 72 KB of code is the only thing standing between three people and the void, is programming engineering or an act of faith?" Answer: engineering: plan for every failure you can imagine, test until the plan holds (→ Part 3, posts 7-9).
- ¶8 Why we can read it: Virtual AGC typed the MIT printouts back in by hand; the full source of both programs can be read, assembled and run.

**C. Four computers on one rocket** (draft §2)

- ¶9 Apollo 11 flew four digital computers, not two. **Figure: existing "where the computers sat" SVG.** CM *Columbia*: AGC no. 1 under the lower-equipment-bay floor, two DSKYs (main panel and lower bay), sextant and telescope, IMU (Tomayko pp. 34, 53). Service module: no computer. LM *Eagle*: one AGC, one DSKY between the crewmen, IMU, landing and rendezvous radars. AGS by TRW, a separate smaller backup able to fly Eagle to orbit (Virtual AGC yaAGS page). LVDC by IBM in the Instrument Unit flew the Saturn V to TLI; the AGC watched (Virtual AGC LVDC page).
- ¶10 The two AGCs were the same machine with different programs. One sentence + link: "how alike the two programs are is post 10". (Do NOT give the 81% figure here.)

**D. What it did all day: the loop** (draft §3, trimmed)

- ¶11 Read sensors, do the math, command engines and jets, show the crew, repeat on a beat. **Figure: existing "How the AGC worked" SVG** (inputs: IMU, radars/sextant, hand controllers, DSKY keys, uplink; inside: rope, core, Executive, Waitlist, Interpreter; outputs: engine, RCS, DSKY, needles, telemetry).
- ¶12 Replace the draft's three-word glossary (job/task, restart, interpreter) with one sentence of links: the beat and the job scheduler (→ post 5), the interpreter (→ post 2). The LM "navigation every two seconds, autopilot ten times a second" fact is post 5's; here say "on a fixed beat" and link. (Draft checklist item already says "link there".)

**E. Programs you could hold: core rope** (draft §4)

- ¶13 How rope stores bits: thread a wire through a ring = 1, around it = 0; many wires per ring. **Figure: existing two-ring rope SVG.**
- ¶14 Who wove it: Raytheon, mostly women; Hugh Blair-Smith (who was there): "white-haired ladies with gentle voices and an infinitely patient dexterity"; many from the local textile industry and the Waltham Watch Company (Ken Shirriff's history, secondary).
- ¶15 The consequence: software "had to be delivered months before a scheduled mission so that the rope could be properly manufactured and tested" (Tomayko p. 38). Rope can't change in flight, which also made it safe: no stray signal, power cut or radiation could rewrite it. Hook for the memory theme: the 4 KB of working memory was ordinary magnetic core that kept its state with power off (→ post 3 for how it was shared).
- ¶16 (Optional, NEW) Tie to the flown listing date: Luminary 099 was assembled "16:27 JULY 14, 1969", two days before launch. That date is the listing's own notation, which Virtual AGC copies into a transcriber's `##` note at the top of each file (e.g. `INTERRUPT_LEAD_INS.agc:28`): cite it as printed on the listing, not as a line of code. Careful: that is the assembly listing, not the rope manufacturing date; keep it as "the printout we read is stamped two days before launch" (post 3's draft says the same thing; one home: here).

**F. Talking to it: Pinball, verbs and nouns** (draft §5; the heart of the message)

- ¶17 The DSKY and the program behind it, named in the source `# LOG SECTION - PINBALL GAME BUTTONS AND LIGHTS` (`PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:46`). One of the largest routines aboard: 3,798 lines in Luminary 099 plus a 906-line noun table <!-- NUMBERS: re-run --> (draft 06, mirror counts; OPEN: re-count on Virtual AGC under the chosen line definition).
- ¶18 The grammar: every command a two-word sentence, verb (what to do) + noun (what to do it to), each two digits. Example keyed by the crew: `VERB 1 6 NOUN 6 8 ENTR`; V16 = monitor decimal (about once a second); N68 = slant range to landing site, time to go in braking, radar-minus-computer altitude. Code: `STOVL DELTAH # INITIALIZE DELTAH FOR V16N68 DISPLAY` (`THE_LUNAR_LANDING.agc:111`). Do NOT tell the landing story of N68 here (post 6 owns it); this is grammar only.
- ¶19 The computer talks back in the same grammar by **flashing** a verb/noun: V50 "please perform", V99 "please enable engine".
- ¶20 The programmers knew how it sounded: the Shakespeare quote above Pinball's code, misattributed (Virtual AGC note gives *Henry VI* Part 2, Act IV, Scene VII). Quote exactly, `PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:226-232` (line 230 is the transcribers' page mark `## Page 393`, left out):
  ```
  # THE FOLLOWING QUOTATION IS PROVIDED THROUGH THE COURTESY OF THE AUTHORS.
  #
  #	::IT WILL BE PROVED TO THY FACE THAT THOU HAST MEN ABOUT THEE THAT
  # USUALLY TALK OF A NOUN AND A VERB, AND SUCH ABOMINABLE WORDS AS NO
  # CHRISTIAN EAR CAN ENDURE TO HEAR.::
  #					HENRY 6, ACT 2, SCENE 4
  ```
  (This is a margin joke, but it directly serves this post's argument, so it stays here; post 12 links to it rather than repeating it.)
- ¶21 Verb families table (keep): 01-05 display octal; 06 display decimal; 11-16 monitor; 21-25 load; 30-37 control, no noun (35 lamp test, 36 fresh start, 37 change program); 40-99 extended. Nouns 01-39 "normal", 40-99 "mixed" (up to three different quantities at once: how one landing display could show speed, altitude rate and altitude together).
- ¶22 Real pairs the software put up itself (keep the draft's table, 9 rows, each linked to its line): V06 N63 (`LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1467`), V06 N64 (:1468), V06 N60 (:1469), V16 N68 (`THE_LUNAR_LANDING.agc:111`), V05 N09 alarm codes (`ALARM_AND_ABORT.agc:106`), V06 N43 after touchdown (`THE_LUNAR_LANDING.agc:323`, "ASTRONAUT:  NOW LOOK WHERE YOU ENDED UP"), V50 N25 (`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:926`; Virtual AGC's comment reads "DISPLAY V50N25", the mirror had "DISPLAYS"), V06 N33 (`P30,P37.agc:94`), V37 E 63 E (`ASSEMBLY_AND_OPERATION_INFORMATION.agc:211`). Lines re-verified in Virtual AGC b2608ca, 2026-12-03.
- ¶23 Not every pair is legal, and Pinball checks: OPR ERR. Keep the five-row table: V05 N68 (decimal-only noun, DCOMPTST, PINBALL:1267), V06 N09 ("ALARM IF DEC DISP WITH OCTAL ONLY NOUN", PINBALL:1385), V03 N04 ("NOUN COMP L/ VERB COMP", PINBALL:1264), V25 N68 (no-load noun, ASSEMBLY_AND_OPERATION_INFORMATION:281-289), V21 N36 (clock times must be loaded all three, PINBALL:1747-1755).
- ¶24 **Interactive: the verb/noun picker** (exists: `blog/img/06-verbnoun.js`, `tools/verbnoun_data.py`; 78 verbs, 84 nouns from Luminary 099). Reader picks a verb and a noun; the mock DSKY shows registers, flashes COMP ACTY for monitor verbs, lights OPR ERR with the rule and a source link when the pair is illegal. Presets: V16N68, V06N63, V05N09, V06N43, V05N68, V06N09, V25N68, V37. Keep the disclaimer: verdicts apply the code's rules, not a run of Pinball.

**G. The flight, moment by moment: what the code said** (draft §1 moved to the end and expanded with the nine "weight of it" eggs; this is the post's climax)

- ¶25 Intro: not to scale (Moon ~30 Earth-widths away); what the picture gets right is the program numbers, each a real program in the code that flew. **Figure: mission GIF** (`blog/img/06-mission.gif`, MP4 alternative 0.4 MB vs 2 MB) placed here, then the walk in prose, one short beat per phase, each with the program each computer ran (from the draft's phase table, all METs checked against the Mission Report Table 3-I; EDT = MET + 9:32 AM 16 July) and, where there is one, the line of code for that moment. Quote eggs exactly, with file:line. The phase table itself can stay below as a reference ("the whole flight in one table").

  1. **Launch, MET 000:00:00, Wed 16 Jul 9:32 AM.** CM: P11, Earth orbit insertion monitor; the Saturn's own computer flies the rocket. LM: off, folded inside its adapter.
  2. **Earth orbit and the push toward the Moon (TLI), MET 002:44:16, 12:16 PM.** Saturn fires the burn; the AGC monitors. **Egg "Flying the Saturn by hand"** (`Comanche055/P11.agc:795-799`):
     ```
     #	DURING THE COASTING PHASE OF SIVB ATTACHED, THE
     #	ASTRONAUT MAY REQUEST SATURN TAKEOVER THROUGH
     #	EXTENDED VERB 46 (BITS 13,14 OF DAPDATR1 SET ).
     #	THE CMC REGARDS RHC COMMANDS AS BODY-AXES RATE
     #	COMMANDS AND IT TRANSMITS THESE TO SATURN AS DC
     ```
     (continues at 801-803, after a `## Page 548` transcriber mark: "VOLTAGES.  THE VALUE OF THE CONSTANT RATE COMMAND / IS 0.5 DEG/SEC.") Point: the crew could steer the rocket through the CM computer's hand controller, and they asked for it with an extended verb (ties back to section F). NOTE: the comment says "COASTING PHASE OF SIVB ATTACHED", so it belongs with Earth-orbit/TLI coast, not with liftoff; the egg's blurb ("while the command module still rides on the rocket") is fine, but don't place it at launch. OPEN: was Saturn takeover used on Apollo 11? (Probably not; say "could", not "did".)
  3. **Coasting out, days 1-3.** CM: P23 star sightings, P52 realign, P40 corrections. LM: off.
  4. **Into lunar orbit (LOI), MET 075:49:50, Sat 19 Jul 1:21 PM.** CM P40, service engine burn behind the Moon, out of radio contact.
  5. **Undocking, MET 100:12:00, Sun 20 Jul 1:44 PM.** CM P20/P22. LM wakes: P52 align, P40 for the descent orbit burn.
  6. **Powered descent, MET 102:33:05, 4:05 PM.** LM: P63 braking, P64 approach, P66 rate of descent; alarms 1202 and 1201 (one clause, link to post 6 for the story, post 5 for what they mean). **Egg "Below 25,000 feet"** (`Luminary099/SERVICER.agc:663-667`):
     ```
     # LRHTASK IS A WAITLIST TASK SET BY READACCS DURING THE DESCENT BRAKING
     # PHASE WHEN THE ALT TO THE LUNAR SURFACE IS LESS THAN 25,000 FT.  THIS
     # TASK CLEARS THE ALTITUDE MEASUREMENT MADE DISCRETE AND INITIATES THE
     # LANDING RADAR MEASUREMENT JOB (LRHJOB) TO TAKE A ALTITUDE MEASUREMENT
     # 50 MS PRIOR TO THE NEXT READACCS TASK.
     ```
     One line of plain English: below about 25,000 ft the landing radar starts measuring the real distance to the surface. Nothing more (radar story = post 6).
  7. **Landing, MET 102:45:40, 4:17 PM.** CM: P22, Collins hunting for *Eagle* through the sextant. LM: three eggs in sequence, which tell the moment better than any prose:
     - **"P68: landing confirmation"** (`THE_LUNAR_LANDING.agc:282-284`): `#	****************************************` / `#	P68: LANDING CONFIRMATION` / `#	****************************************`. A whole program for one event.
     - It sets the on-the-surface flag: `SET	CLEAR` / `SURFFLAG` / `LETABORT` (lines 303-305; SURFFLAG on 304). Mention SURFFLAG only; **LETABORT is post 8's** (don't explain it here, or add "(what clearing LETABORT means is post 8)").
     - **"Remember where we landed"** (`THE_LUNAR_LANDING.agc:314`): `SETPD	VLOAD		# COMPUTE RLS AND STORE IT AWAY`. RLS = landing-site position, kept for the trip home.
     - Then the display: `CAF	V06N43*		# ASTRONAUT:  NOW LOOK WHERE YOU ENDED UP` (line 323), V06 N43 = latitude, longitude, altitude (already in section F's table; refer back).
     - **"Are we on the surface?"** (`SERVICER.agc:208`): `MASSMON		CS	FLAGWRD8	# ARE WE ON THE SURFACE?`, with line 211 `BZF	MOONSPOT	# YES:  BYPASS MASS MESS`. Point: from now on the navigation loop asks this question every pass, and the answer is the flag P68 just set (NEW link between two eggs: lines 303-304 set SURFFLAG, SERVICER:208-209 tests SURFFBIT).
     Do NOT use "Time is not critical" (line 302) here: post 2 uses it as its speed-vs-space example; post 12 keeps the egg.
  8. **Liftoff from the Moon, MET 124:22:00, Mon 21 Jul 1:54 PM.** LM P12 powered ascent; CM P20 tracking, with mirror programs P72-P75 ready to fetch Eagle. One clause, link to post 8 (ascent engine story).
  9. **Rendezvous and docking, MET 128:03:00, 5:35 PM.** LM P20 radar, P32-P35; CM P20.
  10. **Heading home (TEI), MET 135:23:42, Tue 22 Jul 12:55 AM.** CM P40 behind the Moon; LM ascent stage left in lunar orbit. **Egg "P37: return to Earth"** (`Comanche055/P37,P70.agc:50-57`): `# PROGRAM DESCRIPTION - P37, RETURN TO EARTH` and the next lines, "A RETURN TO EARTH TRAJECTORY IS COMPUTED PROVIDED THE CSM IS OUTSIDE THE LUNAR SPHERE OF INFLUENCE AT THE / TIME OF IGNITION." Frame: the CM carried its own program for working out a way home "from wherever they are", whose answer feeds "SPS PROGRAM (P40) OR RCS PROGRAM (P41)" (line 57). OPEN: P37 is for returns outside the Moon's sphere of influence, so it was not the program for TEI; place it under "coasting home" as a standing backup, and check (Mission Report / flight plan) whether it ran on Apollo 11. Do not claim it did.
  11. **Coasting home, days 6-8.** CM P23, P52, one small P40 correction.
  12. **Entry and splashdown, MET 195:03:06 to 195:18:35, Thu 24 Jul 12:35 to 12:50 PM.** CM P61-P67 entry guidance. Three eggs, in flight order:
     - **"Distance to splashdown"** (`Comanche055/P61-P67.agc:63`): `#		RTGO	THETAH/360		RANGE ANGLE TO SPLASH FROM EMSALT	EMSALT IS PAD LOADED`. The guidance keeps the angle still to go to the splash point.
     - **"Entry at 18,000 feet per second"** (`P61-P67.agc:362`): `#		4.  SELECT FINAL PHASE  P67  IF NO UP-CONTROL SOLUTION EXISTS WITH VL > 18000 FPS.`; the same block at line 358 uses 27,000 ("SELECT FINAL PHASE P67 IF V < 27000 FPS WHEN .2G OCCURS.").
     - **"The computer lets go"** (`P61-P67.agc:458-461`, the MOD NO. line 459 left out): `# PROGRAM-	P67` / `# MOD BY-	R. HIRSCHKOP` / `# FUNCTION-	TO TERMINATE STEERING WHEN THE CM VELOCITY WRT EARTH = 1000 FT/SEC`, and line 463 `# EXIT-		TO POOH` (back to the idle program). This is the closer.
- ¶26 The two quirks from the draft, kept as a short aside after the walk: P63/P64 mean different things in the two spacecraft (LM landing braking; CM entry initialisation); and the CM's mirror-image rendezvous programs P72-P75.

**H. Listen** (draft §7) — keep as a box at the end, after the closer: BBC *13 Minutes to the Moon* ep. 5 "The fourth astronaut" (12 June 2019; gives the post its title: say so in one line); Science Friday 2016 (Nathalia Holt). Drop Radiolab (wrong episode, per EDITOR note).

### Interactive / figures

| Where | What | Status |
|---|---|---|
| §A | Kilobyte squares; log-scale comparison bars | exist (inline SVG in draft) |
| §C | Where the computers sat | exists |
| §D | The AGC loop diagram | exists |
| §E | Core rope two-ring diagram | exists |
| §F | Verb/noun picker with mock DSKY | exists (`06-verbnoun.js`); needs the spot-check of ten verdicts against yaAGC+yaDSKY (draft checklist) |
| §G | Mission GIF / MP4 | exists (`tools/mission_gif.py`); NEW: add the egg quote for each phase to the GIF's lower panel, or make a clickable phase strip that shows the code line for that moment (build: small JS strip over the 12 phases, each with its program numbers and egg excerpt + link) |

### Closer

The last line of the flight software's job: P67 "TO TERMINATE STEERING WHEN THE CM VELOCITY WRT EARTH = 1000 FT/SEC", then exit to POOH; the rest of the way down belongs to the parachutes. Suggested key sentence: "After eight days, the fourth astronaut's last act was to let go." Bridge to post 2: "All of that (the navigation, the landing, the rendezvous, the trip home) had to fit in 72 KB. One trick made it fit: a third of the code was written for a computer that didn't exist."

### Owns / links out

- **Owns:** memory sizes (72 KB / 4 KB; 36,864 / 2,048 words), hardware table, phone/GIF/emoji comparisons; where the four computers sat; core rope and its weavers; DSKY, Pinball, verb/noun grammar, OPR ERR, picker; the mission GIF and phase table with METs/EDT; the nine moved eggs; the Shakespeare quote; the assembly date of the Luminary listing.
- **Links:** post 2 (interpreter), post 3 (sharing the 4 KB), post 4 (fixed-point, timed maths), post 5 (beat, scheduler, restarts, what 1201/1202 mean), post 6 (landing, N68, radar), post 8 (ascent, LETABORT, P72-P75 rescue), post 10 (how alike the two programs are), post 12 (the rest of the eggs).

### Moves out

- §3's "three words" glossary (job/task, restart, interpreter) → one link sentence; definitions to the methods/glossary page and posts 2/5.
- "Navigation every two seconds, autopilot ten times a second" → post 5.
- The Glossary and "Before publishing" → methods page.
- Hamilton "software engineering" provenance nuance (Oettinger 1966, NATO 1968) → methods page footnote, unless the owner wants it in the text.
- Sources list stays per post (short).

### Ideas and gaps

- NEW: SURFFLAG link: P68 sets it (`THE_LUNAR_LANDING.agc:303-304`), SERVICER asks "ARE WE ON THE SURFACE?" (`SERVICER.agc:208`). Two eggs become one small story.
- NEW: Saturn takeover uses **extended verb 46**: a real use of the verb grammar outside the landing; worth a sentence in section F too.
- NEW: interactive phase strip (see table).
- OPEN: P37 on Apollo 11: backup only? (see beat 10).
- OPEN: Saturn takeover: available on Apollo 11, used? (Mission Report.)
- OPEN: phone comparisons stated as "typical" (12 MP JPEG ~3 MB; 8 GB RAM) or a named phone (draft checklist).
- OPEN: verb/noun picker spot-check vs yaAGC (draft checklist).
- OPEN: Pinball 3,798 lines / 906-line noun table <!-- NUMBERS: re-run -->, re-count on Virtual AGC.
- OPEN: GIF cheesiness check by the owner; GIF vs MP4.
- Length note: the post will be long because of figures; text beats in §G are short (one or two lines each) by design.

---

## Post 2. A Computer Inside the Computer

**Title / subtitle.** Keep title. Suggested shorter subtitle (NEW): "A third of Apollo 11's code was written for an imaginary vector machine. It ran about twenty times slower, and without it the software would not have fitted."

**Message.** About a third of the code was written for an imaginary vector machine, trading speed for space so the software fit in its 72 KB.

**Reader takeaway.** "The Apollo programmers couldn't change their computer, so they wrote a better one on top of it (two instructions per word, vectors built in), paid for it in speed, and spent that speed only where time didn't matter. Java and Python do the same thing today."

**Opening (hook).** `DELTIME`, two languages in thirty lines (draft opening, kept). `Luminary099/CONIC_SUBROUTINES.agc:876`: `DELTIME		EXIT			# MPAC=XI (+6), 0D=XSQ (+34 OR +32 -N1)`, then `TC POLY` ... `TC INTPRET` / `STODL S(XI)` / `EXIT` / `TC POLY`. Point: `EXIT` is not an AGC instruction; it is an instruction for a machine that doesn't exist, meaning "stop interpreting". Excerpt checked in Virtual AGC (lines 876-906).

### Paragraph outline

**A. Two languages in one routine** (hook)

- ¶1 The DELTIME excerpt and a plain reading, line by line: EXIT (leave the imaginary machine), TC POLY (real machine code, fast polynomial), TC INTPRET (back in), STODL (store the result), EXIT again. It is called on every pass of the Kepler loop (just say "the orbit-prediction loop"; the Kepler timing is post 4's, link).
- ¶2 The scale of it: about a third of the code is for a machine that never physically existed; programmers stepped in and out by which suited the job.
- ¶3 At-a-glance table (keep, from `interpreter/summary.json` via `tools/interpreter_census.py`): rope used 36,539 / 36,504 of 36,864 (99.1% / 99.0%); native 20,732 / 18,027 words; interpretive **11,275 / 13,622** words; data 4,066 / 4,307; interpretive share of code **35% (LM) / 43% (CM)**; operations written 8,263 / 9,863; interpreter itself 2,076 words (5.6%) / 2,074. **Figure: `img/09-languages.svg`** (exists). Move the "decoded and checked 9,171 of 9,171" row and the "~140 unclassified words" note to the methods page.

**B. The problem: a control computer asked to do vector maths** (draft §1)

- ¶4 The AGC was built for control: one 15-bit word at a time, no instruction to multiply two double-length numbers, let alone vectors.
- ¶5 Navigation is all vectors: position (3 numbers), velocity (3), platform orientation (3x3 matrix); each number double precision (two words), sometimes three. "Cross product then unit vector" = two lines on paper, dozens of machine instructions.
- ¶6 And it all had to fit: 99% of the rope full (link to post 1 for the 72 KB; don't restate sizes).

**C. The answer: invent a better computer and simulate it** (draft §2)

- ¶7 The interpreter is ~2,000 words of program that pretends to be another computer, which has what navigation needs (bulleted):
  - vectors, matrices, long numbers as basic types: `VLOAD`, `VXV`, `MXV`, `UNIT`, `DMP`, `SQRT`, `SIN`, `COS`;
  - an accumulator that knows what it holds: `MODE		ERASE			# +1 FOR TP, +0 FOR DP, OR -1 FOR VECTOR.` (`ERASABLE_ASSIGNMENTS.agc:389`); so `VXSC` scales a vector by a number without being told which is which;
  - a stack (the push-down list);
  - index registers and sign/zero/overflow branches;
  - banking handled for you: `# E-BANK SWITCHING OCCURS WHENEVER GENERAL ERASABLE (100-3777) IS ADDRESSED.` (`INTERPRETER.agc:49`); link to post 3 for what banks are (post 3 owns banks).
- ¶8 The purpose was compactness. Virtual AGC manual: "more memory would have been needed for program storage than was actually physically provided within the AGC"; "each of the interpreter's instructions represented many AGC assembly-language instructions".
- ¶9 Who: idea from Hal Laning (MIT secondary sources: worded "the idea came from"); written and documented by Charles Muntz (AGC Memo 2, Jan 1963; R-489, April 1965). R-489 states the bargain in one sentence: "The limitations of a space-borne guidance computer indicate the desirability of storage savings at the expense of some execution time ... Such a trade-off may be achieved with an interpreter." Suggest using this as the post's pull quote.

**D. How it worked: two instructions in every word** (draft §3)

- ¶10 Word format: 7-bit opcodes, two per 15-bit word; each operand a word of its own; stack operands need none; stores pack code and address in one word.
- ¶11 Worked decode: `KEPLOOP		DLOAD	DSQ` (`CONIC_SUBROUTINES.agc:711`) assembled to octal **63545**; complement → 14232; split into two 7-bit fields, subtract one each → 031 = `DLOAD`, 060 = `DSQ`. (Possible small figure NEW: the 15 bits drawn as two coloured 7-bit fields.)
- ¶12 The dispatcher: `DANZIG		CA	BANKSET` (`INTERPRETER.agc:85`) fetches, unpacks, fetches operands, switches banks, jumps to a native routine per opcode. `VXV		EXTEND` (`INTERPRETER.agc:1269`) is 42 words of native code calling `DMPSUB` (line 914) six times. Then back to DANZIG until EXIT.
- ¶13 Density: 0.73 operations per word over the whole program, ~1.4 words per operation including operands.

**E. What it cost: time** (draft §4)

- ¶14 Every operation pays the dispatcher before any maths, then runs as a chain of native calls. Virtual AGC manual: "required far more execution time than implementing the same functionality directly in AGC assembly language."
- ¶15 MIT's numbers: "A double-precision add order in basic machine language takes about 35 microseconds to be executed, while the analogous interpretive language order has been estimated to take about 660 microseconds" (R-700 Vol. III p. 156): nearly 20x. Muntz's guide: `VXV` 4.90 ms (R-489 p. 54; 1965 design figures). This is post 2's own timing evidence. The Kepler ".083 SECONDS FOR EACH ITERATION" quote is **post 4's**: replace the draft's quotation with one linking sentence ("post 4 shows the programmers pricing whole routines this way, down to .083 seconds per pass").
- ¶16 So they chose per job. `TC	INTPRET		# TO INTERPRETIVE AS TIME IS NOT CRITICAL` (`THE_LUNAR_LANDING.agc:302`), just after touchdown. And DELTIME steps out of the interpreter for its two polynomials, the hottest arithmetic. (One home for "TIME IS NOT CRITICAL" in the argument: here. Post 4 links; post 12 keeps the egg.)
- ¶17 NEW, the strongest example of the choice: the same routine written both ways. `TRNSPSPD` (transpose a matrix on the push-down list) is interpretive in the CM (`Comanche055/ANGLFIND.agc:298`: `TRNSPSPD	DLOAD	PDDL		# ENTER WITH MATRIX IN PD LIST`) and was rewritten in native code in the LM (`Luminary099/ATTITUDE_MANEUVER_ROUTINE.agc:682`: `TRNSPSPD	EXIT			# ENTER WITH MATRIX AT 0 IN PD LIST`, then a run of `INDEX FIXLOC` / `DXCH`). Source: `twins_v1_literals_offsets/FINDING.md` line 54. OPEN: why (LM attitude maneuvers more time-critical?); say only what the code shows unless a source explains it.

**F. What it saved: memory (a bracketed estimate)** (draft §5)

- ¶18 Nobody wrote the native version, so bracket it. Native isn't always bigger: adding 29.9 s to ignition time is three native words (`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:227-229`: `EXTEND` / `DCA	D29.9SEC` / `DAS	TIG`). The interpretive version would be ~4. A cross product goes the other way: ~1.5 words interpretive vs a 42-word routine plus call setup.
- ¶19 The bracket: at 2 native words per op, LM saving ~3,200 words (9% of rope); at 3, ~11,400 (31%). CM: 4,000-13,900 words (11-38%). Label as a model.
- ¶20 The conclusion that carries the message: both programs fill 99% of their rope; at either end of the bracket, without the interpreter the software would not have fitted.

**G. Where each language lives** (draft §6)

- ¶21 Almost all interpretive: orbit maths (`ORBITAL_INTEGRATION` 99%, `CONIC_SUBROUTINES` 99%, rendezvous P32-P35 ~90%; CM re-entry control 90%, P37 93%).
- ¶22 Entirely native: anything fast or hardware-facing: Pinball (~2,100 words), autopilots, the 120 ms `T4RUPT_PROGRAM`, IMU mode switching, the interpreter itself.
- ¶23 Both: 188 LM routines, 217 CM routines mix them, like DELTIME. Key sentence (keep): "write the maths in the language of maths, and the control in the language of the machine."
- ¶24 NEW one-liner: the interpreter is 99.7% identical in the two spacecraft (`shared_code/FINDING.md` line 19); link to post 10 for the comparison. Shows it was infrastructure, not mission code.

**H. Try it** (draft §7)

- ¶25 **Interactive: interpreter viewer** (exists: `interpreter/index.html`, data split per program, ~0.57 MB compressed). Reader clicks any interpretive (orange) line to see its octal word, the two 7-bit opcodes, and a link to the native routine that executes each. Presets: DELTIME, the Kepler loop, the cross product, DANZIG. Hash links `#Program/FILE/line`: the default `#Luminary099/CONIC_SUBROUTINES/711` is a Virtual AGC line number, consistent with the series source.

**I. What it teaches** (draft §9, shortened to two points)

- ¶26 Change the machine you program: Java's JVM, Python bytecode, WebAssembly: a made-up instruction set that suits the programs, run by an interpreter that suits the hardware.
- ¶27 Pay for abstraction where it is cheap: today's version is profiling and dropping into C or assembly for the hot path. (Drop the third lesson, "compact code was a feature", or fold it into ¶20; it repeats the message.)

### Interactive / figures

- `img/09-languages.svg` (what fills program memory): exists, §A.
- Interpreter viewer iframe: exists, §H.
- NEW small figure for §D: the 15-bit word 63545 split into two 7-bit opcodes (static SVG; can be generated from the viewer's decoder).
- NEW (optional) "two versions" side-by-side: TRNSPSPD interpretive (CM) vs native (LM), with word counts for each from the listings; a real measured pair would also calibrate §F (see gaps).

### Closer

Key sentence: "The interpreter wasn't an elegance. It was how the software fitted at all." Bridge to post 3: "The interpreter saved program memory. Working memory was even tighter: 2,048 words for everything that changed in flight, and the programmers made it go round by letting jobs take turns in the same words."

### Owns / links out

- **Owns:** interpretive share (35% / 43%), words per kind, interpreter size; word format and decode; DANZIG, VXV cost; R-700 35 µs vs 660 µs; R-489 4.90 ms and its trade-off sentence; "TIME IS NOT CRITICAL" as the per-job choice; DELTIME hook; memory-saving bracket; where each language lives; TRNSPSPD (NEW).
- **Links:** post 1 (72 KB, rope), post 3 (erasable banks), post 4 (Kepler .083 s timing and fixed-point), post 5 (the two-second beat; how interpretive jobs yield and why they need VAC areas), post 10 (interpreter identical in both craft).

### Moves out

- Kepler ".061 / .065 / .083 SECONDS" quote (draft §4) → post 4; replace with a link.
- "post 03 showed how tightly the computer's two-second cycle was packed" → link to post 5 (renumbered).
- §8 "Can we trust the numbers?" (listing match 99.1%, 9,171/9,171 decode, classifier rules incl. the `TC`-named variable, ~140 unclassified words) → methods page.
- Glossary, Before publishing → methods page.
- "Decoded and checked" row of the at-a-glance table → methods page.

### Ideas and gaps

- OPEN: calibrate the 2-3 native words per operation with three hand-written native versions (scalar, vector, matrix formula) (draft checklist). NEW shortcut: TRNSPSPD exists in both forms in the flown code; count its words in both listings as a first real data point.
- OPEN: reader test: can someone who hasn't read posts 1 (and 3) follow §B-§D?
- OPEN: R-489 timings are 1965 design figures; flown interpreter may differ (EDITOR note).
- OPEN: Laning attribution rests on MIT secondary sources.
- NEW: one sentence that the interpreter is also where long maths could be paused (yield point before every interpretive instruction, `INTERPRETER.agc:92`: `CCS	NEWJOB			# SEE IF A JOB OF HIGHER PRIORITY IS`): a second benefit of the imaginary machine. But this is scheduler material (post 5's home); here only a one-line pointer.

---

## Post 3. Two Thousand Words, Many Tenants

**Title / subtitle.** Keep title ("words", not "kilobytes", per the draft note). Suggested subtitle (NEW, shorter): "All the working data of a Moon landing fit in 2,048 words because jobs took turns in the same words, planned on paper and written into the margins of the code."

**Message.** A spacecraft's working data fit in 4 KB because jobs took turns in the same words, planned on paper and written in the margins.

**Reader takeaway.** "Over a third of the words in Apollo 11's working memory had more than one owner. The programmers could share them only because they knew which programs never ran at the same time, and they wrote that knowledge into the code next to each word. When the plan was wrong, nothing warned you, and they caught several clashes in testing."

**Opening (hook).** One word, three jobs: lunar-module word E5,1400.
- `TLAND		EQUALS	W		# I(2)	NOMINAL TIME OF LANDING` (`ERASABLE_ASSIGNMENTS.agc:1359`): the landing time.
- The same word is the first word of `W`, a 162-word matrix of how unsure the computer is about where the other spacecraft is (rendezvous navigation).
- And `AZIMUTH` in `# SYSTEM TEST ERASABLES.  CAN OVERLAY W MATRIX.	(127D)` (line 1595).
Three jobs, no conflict, because you don't rendezvous while you land and you don't run factory tests in lunar orbit.

### Paragraph outline

**A. One word, three jobs** (hook, as above)

- ¶1 The hook.
- ¶2 What this post measures: how much of the working memory was shared this way, how it was kept safe, why the idea still matters.
- ¶3 At-a-glance table (keep, from `memory/summary.json` via `tools/erasable_map.py`): 2,048 words each; 1,520 / 1,550 names; 1,737 / 1,694 words used by name; **623 (36%) / 722 (43%) shared by 2+ jobs**; mean 1.61 / 1.65 tenants per used word; max 5 tenants (5 words LM, 17 CM). Move the "addresses vs listing: 0 differ" row to methods (keep one clause "every address checked against the assembled listing"). **Figure: `img/08-tenants.svg`** (exists).

**B. A very small house** (draft §1, trimmed: sizes are post 1's)

- ¶4 Two kinds of memory: programs in woven rope that can't change (link post 1); everything that changes (position, speed, program, what the crew typed) in 2,048 erasable words. State "about 4 KB" once with a link to post 1, no re-derivation.
- ¶5 Eight banks of 256 words, E0-E7; E0-E2 always reachable; E3-E7 "switched": select the bank first ("like walking to another floor"). Post 3 is the home for banks (post 2 links here).
- ¶6 Not nearly enough room for a word per variable: the LM program names 1,520 things in erasable memory, many several words long. So rooms do double duty.

**C. The house rules** (draft §2)

- ¶7 Two kinds of second name (`ERASABLE_ASSIGNMENTS.agc:57-65`; Virtual AGC text):
  ```
  #	EQUALS	OFTEN IMPLIES THE SHARING OF REGISTERS (DIFFERENT NAMES
  #		AND DIFFERENT DATA).  EXAMPLE.
  ...
  #	=	MEANS THAT MULTIPLE NAMES HAVE BEEN GIVEN TO THE SAME DATA.
  #		(THIS IS LOGICAL EQUIVALENCE, NOT SHARING)  EXAMPLE.
  ```
  So `TLAND EQUALS W` is a tenancy agreement, not a nickname.
- ¶8 The permanence tags (lines 82-92; Virtual AGC text; line 90 is the transcribers' page mark `## Page 91`, left out):
  ```
  #			PRM	MEANS THAT THE REGISTER IS PERMANENT,  IE. IT
  #				IS USED DURING THE ENTIRE MISSION FOR ONE
  #				PURPOSE AND CANNOT BE SHARED.
  #			TMP	MEANS THAT THE REGISTER IS USED TEMPORARILY OR
  #				IS A SCRATCH REGISTER FOR THE ROUTINE TO WHICH
  #				IT IS ASSIGNED.  ...                          THUS
  #				IT MAY BE SHARED WITHANY OTHER ROUTINE WHICH
  #				IS NOT ACTIVE IN PARALLEL.
  ```
  "WITHANY" [sic]. Key sentence: the last line is the whole safety rule: share only with code that never runs at the same time. Counts: LM tags 77 PRM, 152 TMP; CM 99 and 356.
- ¶9 Each section heading is a small agreement with its terms written in: `# KALCMANU STORAGE. CAN OVERLAY GSAV.		(18D)` (Luminary 1147); `# CONIC INTEGRATION STORAGE. -MAY NOT SHARE WITH SERVICER-	(6D)` (Comanche 2365); `# R31 (V83) STORAGE. -SHARES WITH INTEGRATION STORAGE-	(24D)` (Comanche 2358; the draft attributed this without a program/line). These headings are rules, so they stay here, not in post 12.

**D. Who lives where** (draft §3)

- ¶10 Method in one plain paragraph: worked out every name's address as the assembler did, checked each against Virtual AGC's assembled listing (all agree: 1,464 LM, 1,475 CM), then found every line of code that uses each name. Details → methods page.
- ¶11 Tenant defined: groups of names on one word used by different code (one file using two names, or `=`, counts as one tenant). E5,1400 has three.
- ¶12 Result: **36%** (LM) and **43%** (CM) of used words shared by 2+ jobs; about one in five or six had 3+ tenants (348 LM, 283 CM).
- ¶13 MIT's own estimate was higher: Rankin 1972, "Each eraseable location is used for an average of 6 to 7 different variables during the course of exercising all of the programs in the assembly. This is possible since many of the programs are specific to certain mission phases" (thesis p. 37; "eraseable" [sic] as printed, OPEN: confirm spelling on the page). He gives no method; ours is stricter (named words only, grouped into tenants, VAC areas/core sets/push-down list left out). Keep this short; the comparison detail → methods.

**E. Two kinds of sharing** (draft §4: the analytical core)

- ¶14 **Lent at run time.** Bank E1 is almost white on the map: 78 of 256 words used by name, each by one tenant, because E1 holds the five VAC areas (44-word work spaces the Executive hands to jobs) and E0 the core sets. Nobody names a VAC word; a job just gets one. When too many jobs asked at once there was none free: one sentence, "that is what ran out during the landing; post 5 explains the 1201 and 1202 alarms." (Brief: link, don't re-explain.)
- ¶15 **Planned on paper.** E4, E5, E7 are the dark banks: 1.9-2.7 tenants per used word in the LM. Overlays: whole sections stacked because their owners never run together. `# ******* OVERLAY NUMBER 1 IN EBANK 5 *******` (line 1353); overlays 0-3 on the same 256 words of E5.
- ¶16 The per-bank table (keep, 8 rows, LM vs CM mean tenants).
- ¶17 The two fail differently (key paragraph): lending is checked by the machine (alarm, restart); planning is checked by people: if two tenants ever ran at once, nothing would sound; one would quietly overwrite the other. "That is why the planned half carries so much writing."
- ¶18 It wasn't hypothetical: overlay clashes caught in simulation before flight. LNY-44 (March 1969): "An erasable conflict between R65 and MIDTOAVE", symptom "1201 Alarm, possibly followed by other anomalous behavior", fix "Unshare R65 and MIDTOAVE erasables". LNY-66 (May 1969): "Indeterminate Program behavior occurs when R04 or R77 is run simultaneously with P25", cause "Erasable overlay". LNY-81 (June 1969, logged by Jack Garman): "Sharing of erasables between the radar reposition task ... and Noun 73". None found reported in flight. (Garman: name only, "who appears in post 6"; post 6 owns him.)
- ¶19 The cost, from Rankin: "It is a major task to assure that no unforeseen conflicts arise from such intensive usage. Even minor changes in coding dictate comprehensive retesting."

**F. Five tenants in one word** (draft §5)

- ¶20 CM word E5,1610, five tenants from five parts of the flight (keep the table): `W` word 137 of 162 (P20-P25, measurement incorporation, orbital integration); `DVLOS`/`DELTAR`/`TINTSOI` (P34-P35, P38-P39, nouns); `IT` (TPI search); `STARSAV1` "RESTART STAR SAVE." (P51-P53); `UP1` (P32-P33). Verified in Virtual AGC: `STARSAV1	EQUALS	DVLOS		# I(6)TMP RESTART STAR SAVE.` (Comanche `ERASABLE_ASSIGNMENTS.agc:2502`).
- ¶21 LM word E7,1702: `UT` (thrust direction, P40-P47), `RLMSRCH` (rendezvous radar search, P20-P25), `P21BASER` (P21), `E2` (AGS setup / orbit integration), `TRAKLATV` (landing display flag).
- ¶22 Read it the programmers' way: could any two of these ever run at the same moment? The answer had to be no, every time, for every word, and every new routine had to fit the plan. **Link to the interactive** (the iframe opens on E5,1610).

**G. When "permanent" meant "for this phase"** (what's left of draft §6 "People in the margins": at most two quotes that serve the argument)

- ¶23 Quote 1, permanence bent by plan: the LM section `# P32-P35, P72-P75 STORAGE.  -PERMANENT-	(6)` (line 2176) holds return addresses tagged PRM; thirteen lines later the throttle moves in on top: `/AFC/		EQUALS	NORMEX		# B(2)TMP THROTTLE` (line 2189). Rendezvous and powered descent never run together, so "permanent" meant permanent for that phase. The tags were a reasoning tool for people who knew when to bend them.
- ¶24 Fragility, with evidence: May 1970, TRW's review of Luminary 163 found pad-loaded `TOOFEW` had come to share this same word (E7,1464) with `/AFC/`, making one alarm unreliable, and reported "several erasable memory conflicts which prejudice the operational capability of the program" (Norton, TRW, 23 May 1970).
- ¶25 Quote 2, the plan reaches into code far from the assignment file: `# DO NOT DISTURB THE ORDER OF THESE CDS, OVERLAYS HAVE BEEN MADE.` (`CONIC_SUBROUTINES.agc` LM 1078, CM 1083). A "CD" was a punched card, one line of source.
- ¶26 One sentence pointing to post 12 for the rest of the margin voices ("THESE PROBABLY CAN SHARE ...", "THIS WAS ONCE IN E5 ...").

**H. Try it** (draft §7)

- ¶27 **Interactive: memory map** (exists: `memory/index.html` + `memory/data.js`): pick any word to see its tenants, the line that placed each, and the code that uses it; switch computers; search a name. Opens on `#Comanche055/E5,1610`. Needs `../memory/` deployed beside the article.

**I. What it teaches** (draft §9; keep all three, they are the post's payoff)

- ¶28 Scarcity forces you to know your program's timeline: the memory plan is the mission timeline written in addresses.
- ¶29 Write the contract next to the thing it protects: PRM, TMP, "MAY NOT SHARE WITH SERVICER", "DO NOT DISTURB THE ORDER": beside the names, in the one file everyone edited.
- ¶30 Let the machine check what it can, and say plainly what it can't: run-time lending checked by alarms; planned overlays by review and comments. Today: per-phase memory arenas, `union` types, linker overlays, ownership-tracking type systems. Same question: who else is using this, and when?

### Interactive / figures

- `img/08-tenants.svg`: exists, §A.
- Memory map iframe: exists, §H; consider a second inline link at §F (E5,1610) and §A (E5,1400) so readers can jump straight to the hook word.
- NEW: a tiny "mission timeline vs overlay" figure: one bank (E5) as a bar, overlays 0-3 as layers, coloured by the mission phase whose programs use them. It would show ¶28's lesson directly. Needs the program-phase table (see OPEN).

### Closer

¶30's question, then a bridge to post 4: "Memory was one budget. Time was the other: every step of the navigation maths had a price in seconds, and the programmers wrote the price next to the code."

### Owns / links out

- **Owns:** erasable banks E0-E7 and switching; EQUALS vs =; PRM/TMP; tenant counts (36% / 43%, per-bank table); run-time lending vs planned overlays; LNY-44/-66/-81 and Norton/TRW clashes; Rankin's 6-7 variables and the retesting quote; E5,1400, E5,1610, E7,1702; "permanent" bent (`/AFC/`); "DO NOT DISTURB THE ORDER".
- **Links:** post 1 (sizes, rope, core), post 2 (interpreter does bank switching for you), post 5 (VAC areas, core sets, 1201/1202, restarts), post 6 (Garman), post 12 (other margin comments).

### Moves out

- §6 "People in the margins" quotes → post 12: "THESE PROBABLY CAN SHARE MID-COURSE VARIABLES." (1071); "(POSSIBLY RINIT & VINIT CAN OVERLAY DELVEET1 & 2 ABOVE)" (1249); "E EQUALS DAPTREG6 # TIME SHARE WITH VERROR" (1907); "AM ... THIS WAS ONCE IN E5 OVERLAYING OGC" (1973); "CAN OVERLAY GSAV WITH CARE, USED DURING POWERED DESCENT ONLY." (1157) (this last one could alternatively stay in §C as a rule-with-terms; owner's call).
- §4's VAC/1201/1202 explanation → post 5 (one-sentence link left).
- §8 "Can we trust the numbers?" (address check, tenant estimate errors both ways, the R-OTHER/R(CSM) and MODECADR/OPTCADR cases, the 26-of-77 PRM check, 96.8% / 95.2% section check, excluded I/O channels and flag bits) → methods page. Keep one sentence in the post: "Our tenant count is an estimate; the methods page shows it errs both ways by about a point."
- "Luminary 099's printout is stamped 14 July 1969" → post 1 owns it.
- Memory sizes from R-700 → post 1.
- Glossary, Before publishing → methods.

### Ideas and gaps

- OPEN: §F claim that E5,1610's five tenants are never active together: confirm against a program-phase table (draft checklist). Needed for the NEW timeline figure too.
- OPEN: reader test without posts 1-2.
- OPEN: unread leads: LNY-20 "V85 Erasable Conflict", L-1D-08 (draft checklist). LNY-74 is cited in the checklist but not in the text: decide whether to add it.
- OPEN: Rankin's "eraseable" spelling as printed.
- NEW: the PRM check result is also a good story beat if trimmed: "in the LM, 23 words tagged 'cannot be shared' are shared, every one by a planned overlay, and the file says so: `CANNOT SHARE WITH L.A.D.` (line 2405)". Could go after ¶23 as evidence that bending was planned, with the rest of the check on the methods page.

---

## Post 4. Every Calculation Had a Price

(Source: `math-against-the-clock.md`, repo root, draft 2026-12-02.)

**Title / subtitle.** New title per series plan: "Every Calculation Had a Price". Subtitle (NEW): "No floating point, a fraction of a second per step, twenty tries at most: how Apollo 11 budgeted its mathematics like fuel." (Old title "Mathematics Against the Clock" could become a section head.)

**Message.** With no floating point and every step priced in seconds, Apollo's orbital maths was budgeted like fuel.

**Reader takeaway.** "The programmers wrote the cost of each calculation into the code, in seconds; they chose where each number's decimal point sat by hand; they used short approximations and capped the number of tries; and they saved bits by computing only the small difference from a simple orbit. Precision was something you spent."

**Opening (hook).** The draft's own recommended lead, the Lambert comment pair: a mathematician's guarantee beside a stopwatch.
- `# LY .105 SECONDS FOR INITIALIZATION, .069 SECONDS FOR FINAL COMPUTATIONS, PLUS .205 SECONDS FOR EACH ITERATION.` (`Luminary099/CONIC_SUBROUTINES.agc:193`; the line before ends "THE AGC COMPUTATION TIME IS APPROXIMATE-")
- `TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS.` (line 226)
Arithmetic: .105 + 20 x .205 + .069 = 4.274 s, "about 4.3 seconds" of a computer that also had to fly the spacecraft. Key sentence: "Twenty iterations is four seconds."

### Paragraph outline

**A. The price list** (draft "The question", expanded: NEW)

- ¶1 The hook (Lambert), plain-English: Lambert's problem = what velocity gets me from here to there in a given time.
- ¶2 Kepler, the routine that predicts where a spacecraft will be: `# GUESS, XKFPNEW.  THE AGC COMPUTATION TIME IS APPROXIMATELY .061 SECONDS FOR INITIALIZATION, .065 SECONDS FOR THE` / `# FINAL COMPUTATIONS, PLUS .083 SECONDS FOR EACH ITERATION.` (lines 95-96; "XKFPNEW" [sic]: Virtual AGC reads XKFPNEW too, and so does Comanche's copy of the same comment (`Comanche055/CONIC_SUBROUTINES.agc:100`); the variable itself is XKEPNEW (line 113). Both programs in both transcriptions, so the slip is probably in the 1969 listing: mark [sic]). **Post 4 is the one home for this quote** (post 2 links here).
- ¶3 NEW: the whole conic price list. Every subroutine in the section is priced (`CONIC_SUBROUTINES.agc`, LM): Kepler (.061 + .083/iteration + .065; 95-96), Lambert (.105 + .205/iteration + .069; 192-193), Time-theta ".292 SECONDS" (311), Time-radius ".363 SECONDS" (420), Apsides ".103 SECONDS" (537). Section headers: `PROGRAM DESCRIPTION - TIME-THETA SUBROUTINE` (293), `TIME-RADIUS` (395), `APSIDES` (519). **Figure NEW: a "menu" or receipt graphic** listing each routine and its price, with a bar against the two-second beat.
- ¶4 Why a price list at all, in one sentence: long maths never ran alone; it shared the computer with a two-second navigation beat and urgent work, so designers had to know whether an answer would be ready in time (full mechanism → post 5; see bridge §F).
- ¶5 The machine in one line, linking post 1 for sizes: 15-bit words, ones'-complement, **no floating point**, ~40,000 additions a second. (Drop the draft's three-bullet machine spec: post 1 owns it.)

**B. No floating point: every number carries an invisible exponent** (draft §"Fixed point")

- ¶6 The programmer fixes each quantity's binary point in advance; the stored value is a fraction between -1 and +1; the comment records the scale: `STCALL	R1S		# STORE R SCALED AT 2(+24) M.` (`SERVICER.agc:1065`). Formula: real value = stored fraction x 2^k. Count of "SCALED AT" in Luminary 099: **194** occurrences of the phrase, on 191 lines, over all its program files (every `.agc` except HeaderTemplate, MAIN, CONTRACT_AND_APPROVALS; none in `##` notes); Comanche 055: 68. Recounted on Virtual AGC 2026-12-03; the mirror gives the same. The draft's 239 had no traceable method and is corrected to 194 in math-against-the-clock.md.
- ¶7 Double precision: two words, 28 bits. The scale changes with the body orbited (`INTEGRATION_INITIALIZATION.agc:120-127`, the EARTH/MOON exponent columns: position 2^29 / 2^27 m, velocity 2^7 / 2^5 m/cs, time 2^28 cs). Keep the draft table: position range ~537,000 km at Earth vs ~134,000 km at Moon, smallest step 2 m vs 0.5 m; velocity 12,800 vs 3,200 m/s; time ~31 days, 1 cs. Point: Earth scale just reaches the Moon (384,000 km); near the Moon the same bits buy four times the precision.
- ¶8 One code, any body: the section header says "ONLY ONE SET OF CODING IS USED, WHETHER THE / EARTH, MOON, OR ANY OTHER CELESTIAL BODY IS SPECIFIED AS THE CENTRAL BODY OF THE PROBLEM, PROVIDED ONE OBSERVES / THE INHERENT SCALE CHANGE REQUIRED IN POSITION, VELOCITY, MU, AND TIME" (`CONIC_SUBROUTINES.agc:48-50`, NEW quote, stronger than the draft's line 80 "ACCEPTING THE INHERENT SCALE FACTOR CHANGES IN POSITION AND VELOCITY"; use one).
- ¶9 The cost of a wrong scale: "ANY OF THESE LIMITS ARE EXCEEDED, THE RESULTING SOLUTION WILL BE MEANINGLESS." (`CONIC_SUBROUTINES.agc:92`); and the section's restriction "THE ONLY LIMITATION ... IS THE SCALING / LIMIT OF EACH PARAMETER ... THESE SCALING LIMITS WERE CHOSEN SO THAT ALL FEASIBLE TRAJEC- / TORIES COULD BE HANDLED." (`CONIC_SUBROUTINES.agc:59-61`, NEW). The overflow guard: `# MOD. NO. - 4 (JAN 1969) BY ROBERTSON:  CLEAR OVFIND AT KEPLER ENTRY` (`CONIC_SUBROUTINES.agc:73`): a fix made six months before the flight. Triple precision exists where 28 bits weren't enough (`INTERPRETER.agc:310`, `# 01 - TRIPLE PRECISION ADD TO MPAC.`).
- ¶10 **Interactive "Pick your scale"** (to build): slide the exponent k for position; watch resolution and maximum range change; flip Earth/Moon; push a value over the top and see "MEANINGLESS".

**C. Good enough, then stop: short recipes** (draft §"Approximation", first half)

- ¶11 No function is exact; each is a short recipe tuned for the range it will see.
- ¶12 Single-precision sine: three-term odd polynomial x(C1 + C3x² + C5x⁴), four multiplies, two adds (`SINGLE_PRECISION_SUBROUTINES.agc`, `SPSIN` line 40, `POLLEY` line 54); cosine is sine shifted by a half: `SPCOS		AD	HALF		# ARGUMENTS SCALED AT PI` (line 39).
- ¶13 Double-precision sine: fold into ±90°, then `SN1		EXTEND			# SET UP TO EVALUATE HASTINGS POLYNOMIAL` (`INTERPRETER.agc:2682`); Cecil Hastings, *Approximations for Digital Computers* (1955) (OPEN: verify book title/year).
- ¶14 Square root: one of two straight lines as a first guess, then Newton refinement (`INTERPRETER.agc`, `SQRTSUB` line 2505 onward). "KEEP HONEST FOR SQRT" is not in INTERPRETER.agc: the exact words are Comanche's (`Comanche055/P61-P67.agc:1100`, the egg → post 12); Luminary's is `TIME_OF_FREE_FALL.agc:191` (`VSQ	DCOMP		# KEEP MPAC+2 HONEST FOR SQRT.`). Both are callers of SQRT. (Fixed in the math draft.)
- ¶15 One engine for all: the interpreter's `POLY` evaluates any power series from a coefficient table (`INTERPRETER.agc:1039`; the "DOUBLE PRECISION POLYNOMIAL EVALUATOR" header is at `INTERPRETER.agc:1006`). POLY is basic machine code, called with `TC POLY`, not an interpretive opcode. (Fixed in the math draft.)
- ¶16 **Interactive "How many terms of sine?"** (to build): add/drop terms, see error curve vs instructions spent.

**D. Searching with a budget: Kepler's loop** (draft §"Approximation", second half)

- ¶17 Kepler's equation has no closed form, so it is solved by search on a universal variable x (works for circles, ellipses, hyperbolas). Each pass of `KEPLOOP		DLOAD	DSQ` (line 711) turns x into a flight time with an 8th-degree series (`DELTIME`, line 876; link to post 2, which opens on DELTIME), compares with the time wanted, and pulls in one side of a bracket: `STORE	XMAX		# MOVE MAX BOUND IN` (line 744) or `STORE	XMIN		# MOVE MIN BOUND IN` (764). Stops when the time error is under EPSILONT.
- ¶18 Budget rule 1: a good first guess is worth more than a faster algorithm; pass the last answer; a bad one is replaced "BY KEPLER TO A POOR BUT VALID GUESS." (`CONIC_SUBROUTINES.agc:118`).
- ¶19 Budget rule 2: a hard cap. Back to the hook: "TWENTY ITERATIONS ARE SUFFICIENT ..." = ~4.3 s.
- ¶20 **Interactive "Beat the clock"** (to build; the draft's best idea, and the post's centrepiece): solve a Kepler problem inside a two-second bar; each iteration spends 0.083 s; toggle "start from last answer" vs "poor but valid guess"; watch the bracket close. Engine: the ~40-line Python port of KEPLOOP from "What we could build", ported to JS, with an option to run in emulated 28-bit fixed point at Earth/Moon scales, and the AGC source line shown beside each step.

**E. Spend bits only on what is small** (draft §"Precision against capacity")

- ¶21 Encke: the path is almost a perfect conic (which Kepler computes); integrate only the small difference (the pull of the flattened Earth or Moon). `# CSMPREC AND LEMPREC PERFORM ORBIT INTEGRATION BY THE ENCKE METHOD TO THE TIME INDICATED IN TDEC1` / `# ACCELERATIONS DUE TO OBLATENESS ARE INCLUDED.  NO W-MATRIX INT. IS DONE.` (`INTEGRATION_INITIALIZATION.agc:478-479`).
- ¶22 Why it matters in fixed point: a small number can sit at a small scale, so the same 28 bits resolve it far more finely.
- ¶23 Rectification, when the difference grows: `RECTEST` (`ORBITAL_INTEGRATION.agc:531-542`, comments split across lines; quote as it stands): "1) EITHER TDELTAV OR TNUV EQUALS OR … EXCEEDS 3/4 IN MAGNITUDE" ... "OR" ... "2) ABVAL(TDELTAV) EQUALS OR EXCEEDS / .01(ABVAL(RCV))": near overflow, or the position deviation reaches 1% of the distance from the body's centre. Start over from a fresh conic.
- ¶24 Same thinking for the Moon's position: no table, a formula. `# THE SIMPLIFIED POSITION VECTOR OF THE MOON IS` (`LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.agc:69`): mean longitude growing steadily, minus two periodic corrections with periods 27.5545 and 32 days (line 74). Constants: "FUDGE FACTORS TO MINIMIZE THE DEVIATION" (line 59), and each sine/cosine pair stored as one constant (same line: "THEY ARE STORED AS ONE CONSTANT (CMOD), SINCE").
- ¶25 Constants loaded for the year: "LOS  (RAD) IS THE LONGITUDE OF THE SUN FOR MIDNIGHT JUNE 30TH OF THE PARTICULAR YEAR." (line 48; the mirror's "MIGNIGHT" is not in Virtual AGC, so no [sic]). Drop the "assembled 16:27 JULY 14, 1969" line (post 1 owns it; link).
- ¶26 **Interactive "Encke vs brute force"** (to build, lower priority): integrate a lunar orbit in 28-bit fixed point both ways; drag the 1% rectification threshold.

**F. Bridge: why the time mattered** (the draft's "Why they timed it" collapses to ONE paragraph; its content belongs to post 5)

- ¶27 One paragraph: these prices existed because a Kepler or Lambert solve was a low-priority job that the computer paused and resumed many times while urgent work cut in; the navigation loop woke every two seconds and everything had to fit around it. "How the computer cut long maths into slices, and what happened on Apollo 11 when the slices ran out, is the next part of the story (post 5)." Optionally one teaser quote, kept here because it is about the maths, not the scheduler: Comanche "KEPLER MUST NOT BE CALLED DIRECTLY SINCE AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE" (`Comanche055/CONIC_SUBROUTINES.agc:136`); or the Luminary section rule "THE CONIC SUBROUTINES CANNOT BE ALLOWED / TO INTERRUPT EACH OTHER.  IT IS UP TO THE USER TO GUARANTEE THIS CONDITION." (Luminary099 `CONIC_SUBROUTINES.agc:64-65`, NEW). Owner's call; if used here, post 5 links back rather than repeating it.

**G. The modern parallel: AI models in 8 and 4 bits** (short closer, per brief)

- ¶28 The closest living descendant of "SCALED AT 2(+24) M" is a quantized AI model: numbers cut from 32-bit floats to 8 or 4 bits, each block carrying a scale factor: the AGC's invisible exponent, now stored with the data instead of in a comment.
- ¶29 Three-row mapping (trim the draft's four-row table): per-quantity scale ↔ per-block scale; overflow "MEANINGLESS" ↔ outlier values needing special handling; Encke's small deviation at fine scale ↔ low-precision corrections to a base model. Drop the "two-second beat, eight job slots ↔ tokens per second" row (scheduler is post 5's).
- ¶30 Closing key sentence (keep, it's the message): "Precision is not a property of the mathematics. It is a budget you spend, and the Apollo programmers wrote down where they spent every bit and every second."
- (Cut or footnote: SGP4 satellite tracking and drone flight controllers. Keep one if the owner wants a second parallel; SGP4 ↔ LSPOS's "SIMPLIFIED POSITION VECTOR" is the neater one.)

### Interactive / figures

| Where | What | Reader does | Status |
|---|---|---|---|
| §A | Price list ("receipt" of conic routines vs a 2-s bar) | reads/hover | NEW, static SVG, easy |
| §B | Fixed-point scale table | reads | exists (markdown table) |
| §B | Pick your scale | slides k, flips Earth/Moon, overflows | to build (from "What we could build") |
| §C | How many terms of sine? | adds/drops terms, sees error vs cost | to build |
| §D | **Beat the clock** (Kepler in a 2-s bar, guess toggle, bracket animation, 28-bit option, source line per step) | runs the solve | to build; centrepiece; Python port of KEPLOOP proposed in draft is the engine |
| §E | Encke vs brute force | drags 1% threshold | to build, optional |
| — | Staged-computation emulator | — | already built (`emulator/index.html`), but it belongs to post 5; link only from §F |

### Closer

¶30 sentence. Bridge to Part 2 / post 5: "A four-second Lambert solve on a computer that had to fly the spacecraft every two seconds: the answer was to cut the maths into slices. Next: how one processor shared itself, and what happened when the slices ran out during the landing."

### Owns / links out

- **Owns:** Kepler and Lambert timing comments (.061/.083/.065; .105/.205/.069; twenty iterations; ~4.3 s); the full conic price list (NEW); fixed-point scaling, the Earth/Moon scale table, "SCALED AT" count, MEANINGLESS, OVFIND fix, triple precision; sine/cosine/Hastings/sqrt/POLY recipes; KEPLOOP bracket, POOR BUT VALID GUESS; Encke and rectification; LSPOS, fudge factors, year-specific Sun constant; the AI-quantization parallel.
- **Links:** post 1 (machine sizes, listing date), post 2 (DELTIME, interpreter speed cost, "TIME IS NOT CRITICAL"), post 5 (two-second beat, Executive, yield points, core sets/VAC, restarts, emulator), post 12 (KEEP HONEST egg).

### Moves out

- "The machine, in round numbers" bullets → post 1 (link).
- **"Execution budgets: the two-second heartbeat"** section → post 5: "WAIT TWO SECONDS FOR READACCS" (`SERVICER.agc:82`), core sets / VAC areas table, "EIGHT SETS OF 12 REGISTERS EACH" (`ERASABLE_ASSIGNMENTS.agc:395`), 1202 "NO CORE SETS AVAILABLE" (`EXECUTIVE.agc:212`), 1201 "NO VAC AREAS" (`EXECUTIVE.agc:152`), the out-of-date "SEVEN SETS OF ELEVEN REGISTERS EACH" comment (`EXECUTIVE.agc:162`; `NO.CORES DEC 7` LM line 167 vs `DEC 6` CM line 168) (a nice finding post 5 should keep), "budget alarms" framing.
- "TO INTERPRETIVE AS TIME IS NOT CRITICAL" paragraph → post 2 (link). Both now cite `THE_LUNAR_LANDING.agc:302`.
- **"Why they timed it"** four layers (Waitlist/READACCS "SET UP SERVICER JOB" `SERVICER.agc:109`, "APPROXIMATELY 70 MILLISECONDS" `SERVICER.agc:91`, Executive priorities, yield point `INTERPRETER.agc:92` "SEE IF A JOB OF HIGHER PRIORITY IS", checkpoints `SERVICER.agc:184` "RESTART REREADAC + SERVICER", basic code checking NEWJOB at `R30.agc:281` / `P20-P25.agc:2720`) → post 5, leaving the one-paragraph bridge (§F).
- "What we could build" → mined into the interactives table above; the planning text itself → drop from the post (keep in repo notes).
- "Built: the staged-computation emulator" → post 5.

### Ideas and gaps

- NEW: the price list figure (§A) and the section-header quotes (¶8, ¶9, ¶27) found in `CONIC_SUBROUTINES.agc:39-65`.
- NEW: OVFIND clear was "JAN 1969", six months before the flight: a small human beat about a late fix.
- RESOLVED 2026-12-03: "SCALED AT" count is 194 (see ¶6 for what is counted); the math draft is corrected.
- RESOLVED 2026-12-03: "XKFPNEW" is in Virtual AGC too, in both programs' copies of the comment (Luminary 95, Comanche 100); keep it with [sic]. Only a check of the scanned page could say whether 1969 or both transcribers wrote it.
- RESOLVED 2026-12-03: `POLY` is `INTERPRETER.agc:1039`; "KEEP HONEST FOR SQRT" is Comanche `P61-P67.agc:1100` (Luminary's variant `TIME_OF_FREE_FALL.agc:191`); both fixed in the math draft.
- OPEN: the draft's own header says "Background facts not taken from the code (machine specifications, the Hastings book, the modern parallels) are approximate and still to be checked": Hastings 1955 title; quantization claims (keep general); SGP4 if kept.
- OPEN: the ~4.3 s figure assumes all twenty iterations plus init and final; say "at most about 4.3 seconds".
- OPEN: Does any code or document show a Lambert solve actually hitting the cap in flight? If not, say it's the budgeted worst case.
- The draft has no "Before publishing" list or sources section; it needs one in the same form as the other drafts (R-700 for machine figures; Hastings; any quantization reference).

---

## Methods page ("How we measured"): what goes there from Part 1

- Post 1: hardware figure sources and the 55 W vs 70 W note; Hamilton/"software engineering" provenance; verb/noun picker method and its disclaimer; glossary (AGC/CMC/LGC, DSKY, Pinball, P-number, MET, IMU, AGS, TLI/LOI/TEI); time conversion rule (MET + range zero 13:32:00 GMT).
- Post 2: listing match (99.1% of words placed), 9,171/9,171 decode check, classifier rules (operand words, the variable named `TC`), ~140 unclassified words, the native-cost model for the saving bracket, R-489 timing caveat.
- Post 3: address check (1,464 / 1,475, 0 differ), excluded names (constants, I/O channels, flag bits), tenant definition and its errors both ways (R-OTHER/R(CSM), V-OTHER/V(CSM), MODECADR/OPTCADR), the PRM check (1 of 99 CM, 26 of 77 LM; 23 planned overlays), the section check (96.8% / 95.2%; 20 and 35 words), Rankin comparison.
- Post 4: how "SCALED AT" was counted; the 4.3 s arithmetic; fixed-point resolution table derivation.
- Series-wide: which transcription and commit every line number refers to (see top of this file).
