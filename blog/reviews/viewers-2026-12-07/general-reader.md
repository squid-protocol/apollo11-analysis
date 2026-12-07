# Viewer review: the curious general reader

Reviewed 2026-12-07 on the live pages (https://gitgalaxy.io/apollo-11/), phone (390x844) first, then a 1280x800 laptop. Who I am: forties, a nurse, know the documentary version of Apollo 11, read on my phone, have never programmed. Screenshot names refer to `/home/joe/.claude/jobs/423d14f4/tmp/general-reader/`.

Not tested: real finger scrolling and pinch (the driver clicks and scrolls by script), the sliders in the scheduler emulator, dragging the lineage flight strip sideways, and the iframe versions inside the posts on a laptop. On the phone I confirmed posts 08, 10 and 11 hide the iframe and give links instead.

One pattern runs through five of the seven and is my biggest complaint: **on the phone I tap something, the answer loads far below the screen, and the page does not move.** It looks like nothing happened.

## 1. Twin routines (viewer/)

1. **First 10 seconds.** No. The title is "Comanche055 ↔ Luminary099: twin routines side by side". Two names I do not know, before any reason to care. The subtitle helps ("Apollo 11 carried two programs: Comanche055 in the command module and Luminary099 in the lunar module") but then "The measurements come first" lost me. The "How to read this" box fills more than a whole phone screen before I can touch anything.
2. **What I tapped.** From the post link `#r=TRNSPSPD` I landed at the very top, on the instructions; the routine I was sent to see starts about two and a half screens down (twin-dl-0.png to twin-dl-2.png). I tapped the chip "edited twin: BAILOUT": the chip got an outline and nothing else changed on screen (twin-after-chip.png); the result was below. I tapped the underlined "PageRank" and got a clear plain definition (twin-tip-pagerank.png); that worked well. I typed "landing" in the search: "0 pairs match. Loosen the file, kind or search above." (twin-search-landing.png). It only knows code names. A "perfect twin" is painted red-brown on both sides, which reads as "error".
3. **Terms I did not understand.** routine, kind, annotated namesake, disguised copy, sfs, name-blind structural matcher, tier 0, body shape, literals, wiring, placement, pass mark, label line, complexity, fan-in / fan-out, PageRank (until tapped), archetype, "Parameter Forwarders", "Interface Declarations", usage "reached", .agc.
4. **Phone.** It fits; nothing spills sideways. But the two code columns are so narrow that every line breaks into three or four pieces, with the line number on its own row (twin-dl-4.png). It is readable letter by letter and unreadable as a comparison. Chips are 35 px tall, a bit small.
5. **What worked / where I left.** On the laptop the two listings side by side with matching green bands (twin-desktop-dl-2.png) made the idea click at once. On the phone I would have left at the seven test cards ("score 0.29 · pass mark above 0.80").

## 2. Easter eggs (eggs/)

1. **First 10 seconds.** Yes. "The software that landed on the Moon was written by people, and they left themselves in it: childish jokes, grand quotes..." I knew what it was and wanted in. "Pick a voice and click through" told me what to do.
2. **What I tapped.** The post link `#egg-52` opened the right egg, but the whole first screen is title and filter buttons; the egg starts at the bottom edge (eggs-dl-0.png). The blurb is lovely. Then the code: the lit line is cut off at "THE FOLLOWING QUOTATION IS PROVID" and the Shakespeare lines run off the right edge (eggs-dl-1.png). The punchline is the part I cannot see without dragging the box sideways. The box also shows raw web code: `<a href="http://www.ibiblio.org/` and `<small>&mdash;Ron Burkey`, which looks broken. "Surprise me" changed the egg, but I was left looking at the new code with its title and explanation above the screen (eggs-after-surprise.png). The "Snark" filter worked. There is no search box.
3. **Terms.** Luminary099, Comanche055, .agc, "noun 43", BANKCALL, IMU.
4. **Phone.** Fits. Buttons are a good size (44 px). Code scrolls sideways inside its box, which is sane, but the joke is usually in the part off-screen.
5. **What worked / where I left.** "NOW LOOK WHERE YOU ENDED UP", addressed to the astronaut. I would have stayed for ten or more eggs. On the laptop the left list did not show the selected egg 64; it showed eggs 10 to 18 (d-eggs.png).

## 3. Bugs that flew (bugs/)

1. **First 10 seconds.** Yes. "Apollo 11's computer was not perfect, and its programmers knew it." The filter names are perfect: "Happened on Apollo 11 (2)", "Flew, never triggered (11)", "Known, left in (1)".
2. **What I tapped.** `#bug-14` opened "The radar that stole the computer's time" with four plain cards: What could go wrong, When, How likely, On Apollo 11 (bugs-dl-1.png, bugs-dl-2.png). The two tabs "The code that flew" and "The fix" worked and are a satisfying before-and-after (bugs-fix-tab.png). The coloured note on the code is cut off on the phone: "Apollo 11: NORRGMON does nothing about the" (bugs-dl-3.png), and the fix code is cut off on the right too. "Program Alarm has the sources" names another post but did not look like a link. There are no tap-for-definition words on this page at all.
3. **Terms.** ECDUs, LGC, PCR 848, memory cycle, NORRGMON, restart table, P63, LUMINARY Memo.
4. **Phone.** The best of the seven. Text is large, cards stack well.
5. **What worked / where I left.** "the defense came three days after the landing." I never needed the code to get the story. I would not have left.

## 4. Landing replay and scheduler emulator (emulator/)

1. **First 10 seconds.** Landing replay: yes. "About seven minutes before touchdown... the landing nearly ended in an abort." It starts playing by itself, which is right. But "Hover over anything" is said to someone holding a phone. Scheduler: a guided tour opens by itself ("Welcome aboard the lunar module"), which is exactly what I needed.
2. **What I tapped.** "Jump to next event" is the best button on the site: each press moves the NOW box to the next real moment ("Aldrin keys Verb 16 Noun 68..."). I tapped a job slot: nothing visible happened; the code had loaded about 3,000 px further down (land-click-core.png, land-srcbox.png). "What the words mean" jumped to the glossary properly. At the first alarm the NOW box said "Flight record 38:22: 1202 alarm" while the big display beside it showed "PROG ALARM 1201", and the same box said "Navigation is keeping up" (land-jump-3.png). I thought it was a mistake. The explanation (the model runs out of a different thing than the flight did) exists, far below. At the end: "Model alarms: 4 (flight: 5)". In the scheduler the nine tour steps all worked on the phone and scrolled me to each part (tour-3.png, tour-7.png); after "Finish" I was left deep in the page at a code panel (tour-end.png).
3. **Terms.** MET (explained, but late), P63, P64, P66, PRIO30 / PRIO20 / PRIO7, SERVICER, Kepler, core sets, VAC areas, COMP ACTY, interrupts, stolen, DELTAH, MONDO, stubs, boxcar, Variable SERVICER, restart-protected.
4. **Phone.** The landing page is about nine screens long. The chart rows read only "PRIO30, PRIO20, PRIO7"; the laptop adds "SERVICER" and "Radar, gyro, keys, displays" under them (land-desktop.png), and the phone drops those. At the start two time labels collide: "37:2037:22" (land-top-chart.png). Buttons are a good size.
5. **What worked / where I left.** Watching the green navigation row fill the whole strip as the alarm approaches. The tour line "The computer does not crash. It drops every job... and keeps flying." I would have left the landing page when the chart labels meant nothing to me, if "Jump to next event" had not kept me.

## 5. Interpreter (interpreter/)

1. **First 10 seconds.** No. The title "A computer inside the computer" is intriguing. Then: "Pick an orange line to take its word apart and see the native routine that runs it." I do not know what a word is here, or why I would take one apart.
2. **What I tapped.** The post link went straight to the explanation card, which is the right behaviour (interp-dl-0.png). The card says "One 15-bit word holds two interpretive opcodes. The assembler stored it complemented." I typed "landing" in "Jump to label" and pressed Enter: nothing happened and no message appeared (interp-search-landing.png). The DANZIG chip changed the file, but the page stayed at the top and I had to scroll to find it (interp-preset-danzig.png).
3. **Terms.** native, interpretive, opcode, operand, octal, complement, 15-bit word, vector, matrix, assembler, dispatcher, DANZIG, label, DLOAD, DSQ, 2DEC, "assembled octal contents".
4. **Phone.** The listing is a scrolling box inside the scrolling page, three and a half times wider than the screen; the comments are always off to the right (interp-1.png). Tap rows are small.
5. **What worked / where I left.** The orange-blue-green bar ("14 native words, 971 interpretive") is the one thing I understood: this file is almost all the second language. I left at the card.

## 6. Routine lineage (lineage/)

1. **First 10 seconds.** Half. "Fifteen Apollo Guidance Computer programs survive, from Apollo 8 (1968) to Skylab" is a good hook. "Load a routine from any of them on the left" is not something I know how to want.
2. **What I tapped.** The post link loaded the right pair but left me at the top, above another full-screen "How to read this". Scrolling down, the flight strip is the payoff: "CALCTFF flew whole on 21 of 22 flights, including 16 of the 16 Moon trips we can check, and landed on the Moon 6 times" (lin-2.png). Nothing says what CALCTFF does; the file name TIME_OF_FREE_FALL is the only hint. The identical code is all red-brown, which again looks like a warning. A small "right" tag sits on top of the Apollo 8 tile's text. On the phone the strip is cut off after Apollo 11. The chip "new for Apollo 11" loaded something called FLESHPOT, below the screen, with no scroll (lin-chip-result.png). Searching "landing" offered one cut-off entry, "<LUNAR_LANDING_GUIDANC" (lin-search-landing.png).
3. **Terms.** routine, Colossus, Luminary, Sundance, Artemis, J missions, LM, CM, closest match, matching run, counterpart, "original listing", "same n…" (cut off).
4. **Phone.** Fits. Code wraps into fragments as in the twin viewer. "Next routine ›" breaks onto three lines.
5. **What worked / where I left.** The strip of missions with little moons. I would have left after reading that one sentence, satisfied.

## 7. Memory map (memory/)

1. **First 10 seconds.** Yes, mostly. "Every square below is one word. Its colour says how many separate jobs took turns living in it." The tenant idea is friendly. "Word" needed half a sentence.
2. **What I tapped.** A yellow square: it grew and lit up, and nothing else changed on screen (mem-after-tap.png). The answer was about a screen and a half down. Once found, it was fun: one square shared by BURN,_BABY,_BURN, the landing displays and others (mem-card-1.png). The post link on the phone dropped me in the middle of the answer, at "Tenant 2", with the heading above the screen (mem-dl.png); on the laptop the same link was perfect, map on the left and answer on the right (d-mem.png). "landing" in "Find a variable": nothing, no message (mem-search-landing.png).
3. **Terms.** word, erasable, bank, "E3 (switched)", variable, EQUALS, ERASE, "named, no code uses it by name", unassigned, the IN and TMP badges, "B(162)", "I(2)".
4. **Phone.** Squares are about 9 px across. I cannot aim at one with a thumb.
5. **What worked / where I left.** The picture itself: mostly blue, with one bank (E5 on the command module) nearly all green and yellow. On the phone I would have left after the first tap seemed to do nothing.

## 8. Ranking, most to least rewarding

1. **Bugs** — real stories in plain words; the code is optional.
2. **Easter eggs** — instantly fun; spoiled only by punchlines cut off on the phone.
3. **Landing replay / scheduler** — the famous moment, moving; the tour and "Jump to next event" carry it.
4. **Lineage** — one great sentence and one great strip, buried under controls.
5. **Memory map** — a good picture; frustrating to touch on a phone.
6. **Twin routines** — clear on a laptop; a wall of instructions and scores on a phone.
7. **Interpreter** — not written for me; I understood the coloured bar only.

## 9. Does each earn its place?

- **Bugs, eggs:** yes. Clicking through many is the point; a picture shows one.
- **Landing replay:** yes. It has to move.
- **Scheduler emulator:** yes, because of the tour. Without the tour, no.
- **Lineage:** the flight strip yes. For me a picture of the strip would have done; the side-by-side code adds nothing I can read.
- **Memory map:** on a laptop yes. On a phone a picture with three labelled squares would serve me better.
- **Twin routines:** for me, one laptop screenshot of matching bands would have done.
- **Interpreter:** a picture of one word taken apart would have done.

## 10. Top 10 fixes

1. **Memory, lineage, twin, landing replay, interpreter chips — must — behavior.** On a phone, after a tap that loads a result below the fold, scroll to the result (or show it in a sheet at the bottom). Today the tap looks dead.
2. **Twin, lineage — must — behavior.** A deep link from a post should land on the result, with "How to read this" collapsed. Today I land on a screen of instructions.
3. **Eggs — must — layout.** Wrap the lit line and its neighbours on the phone, or print the quoted words in full in the blurb, so the joke is never off-screen. Hide the raw `<a href=` and `<small>&mdash;` lines.
4. **Landing replay — must — wording.** At the first alarm, say next to the display: "The model shows 1201 where the flight showed 1202; same overload, different thing ran out." And do not say "Navigation is keeping up" in the same box as the alarm.
5. **Twin, lineage — should — layout.** On a phone, stack the two listings or show matched lines once; the current two narrow columns break every line into fragments. Do not use red for "identical".
6. **Landing replay, scheduler — should — layout.** Keep the plain row names on the phone ("Navigation", "Displays", "Orbit maths") instead of only PRIO30 / PRIO20 / PRIO7; fix the colliding time labels.
7. **Memory — should — layout.** Bigger squares on the phone (one bank per screen width with larger cells, or tap a bank to zoom).
8. **Interpreter, memory, twin — should — behavior.** A search that finds nothing must say so, and should accept plain words ("landing", "radar") or say "search uses the code's own names, try one of these".
9. **Eggs, memory deep link — should — behavior.** After Prev / Next / Surprise me, and on a phone deep link, scroll to the top of the new card, not its middle or its code.
10. **Landing replay, scheduler, twin, lineage — nice — wording.** Say "tap" as well as "hover" on touch screens; add one plain line saying what the routine does (for example "CALCTFF: works out the time of free fall").
