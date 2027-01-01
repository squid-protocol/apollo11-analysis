# Two Spacecraft, One Program: sentence review (2027-01-01)

Draft: `blog/11-two-spacecraft-one-program.md` at 5ad3f0a. Line numbers are that file's.

## Measurements

260 sentences; mean 14.9 words, median 13; 6% over 30 words, 2% over 40; longest 55 (line 339). Flesch ease 65, grade 7.9; 21 passives; 1.3 abstract nouns per 100 words; 17 hedges; no stock patterns found by the script. The averages meet the targets. The trouble is local: dense number paragraphs, and one idea said several times.

## Pass 1: vivid or murky

### Five best sentences (protect)

1. Line 413: "Only *Columbia*'s came home." Four plain words after a long list, and a fact.
2. Line 36: "*Eagle*, the lunar module, had to land two of them, lift them off again and find *Columbia*." Three verbs, a whole mission.
3. Line 83: "About two hours before the landing, Houston read Collins the burn times for a rescue." A person, a clock, a stake.
4. Line 392: "The Executive that ran out of room during *Eagle*'s landing ([...]) was, almost line for line, the Executive in *Columbia*." Turns 98% into an event.
5. Line 59: "Between two releases, about 3 links in 100 differ; between the two spacecraft, 19 in 100." The number brings its own ruler.

### Ten murkiest sentences

1. **Line 93:** "(The 81% above is lower because it counts both programs' unique links together: 1,861 of 2,297.)" The paragraph gives nine in ten, 81%, 89% and 70%, each on a different base, and this aside interrupts the picture. Move it to the "Links" rule at line 378, which already has 1,861 of 2,297. If it must stay in the body, put it last in the paragraph.
2. **Line 93:** "The red lines are where the two programs part, and most of them run between the parts, not inside them." "Part" is a verb, then a noun. -> "The red lines show where the two programs differ, and most of them run from one part to another."
3. **Line 394:** "Inside the shared core, the wiring changed most in the guidance platform and in the rendezvous and burns, the parts that touch each vehicle's own hardware and flight plan, and the joins between parts changed more than the parts." Three ideas; "joins" is new. -> "Inside the shared core, the wiring changed most in two parts: the guidance platform, and the rendezvous and burns. Those parts touch each vehicle's own hardware and flight plan. The links between parts changed more than the links inside them."
4. **Line 339:** "The middle is what made each spacecraft itself, and it brings most of the unique wiring with it: of the links only one program has, about nine in ten start or end at a routine in the middle (1,799 of 2,008 in *Columbia*'s program, 1,872 of 2,099 in *Eagle*'s)." Pseudo-cleft, colon setup, 55 words. -> "The middle holds each spacecraft's own routines, and most of the unique wiring runs to them. About nine in ten of the links only one program has start or end there (1,799 of 2,008 in *Columbia*'s program, 1,872 of 2,099 in *Eagle*'s)."
5. **Line 70:** "The shared core is a list of what any Apollo spacecraft had to be able to do, whatever its mission." Repeats the owner's line 38 almost word for word. -> Cut; open on "We sorted the 967 shared routines into parts by the file each one sits in."
6. **Line 178:** "The command module's version also does extra steps that the lunar module's lacks." Says nothing a reader can see; the fold at line 215 has the substance. -> "The command module's version also adds a correction to keep the spacecraft from overshooting its turn, which the lunar module's lacks."
7. **Line 103:** "There, 19 files share 90% or more of their routine names: the Executive (...), ... and the self-check." "There" could mean the top of the chart or the operating system, so it is unclear whether Stable Orbit is one of the 19. -> "Nineteen files share 90% or more of their routine names. Most belong to the operating system: the Executive (...) ..." (Author to confirm what the 19 cover.)
8. **Line 122:** "Most of that list is the shared layer we measure. The report describes those early test programs, not Comanche and Luminary, so the list shows the shared layer's ancestors." Abstract, and "shared layer" is a second name for the shared core. -> "Most of that list is in our shared core. The report is describing the early test programs, so these are the shared core's ancestors."
9. **Line 223:** "The lunar module uses one set of entry points, in ten places, that the command module never touches; the command module uses different ones." The clause is split by "in ten places". -> "In ten places the lunar module uses entry points that the command module never touches. The command module goes in by others."
10. **Line 388:** "The record says the common routines came first, and the comparison shows what the arrangement gave the project." Abstract subjects, and it announces the section. -> Keep "The code cannot say why MIT built the two programs this way." and "The record says the common routines came first."; cut the rest.

### Missed awe

1. **The rescue (line 83).** It sits at the end of a paragraph that starts with operating systems. Start a new paragraph at "And each had to be able to do the rendezvous", so the mission rule and Houston's call to Collins have their own space.
2. **The turn (lines 176 and 213).** "a 90° turn takes 45 s at 2°/s and 9 s at 10°/s" is inside a fold. Put it after the two menus: "At its fastest setting, the command module takes 45 seconds to turn 90 degrees. The lunar module takes 9." It replaces the abstract "five times faster" sentence.
3. **The comment nobody updated (lines 401-405).** An error copied from the Apollo 9 program into both Apollo 11 programs is the post's best physical evidence of copying, and the body gives it only "a mistake made before the split is carried by both". One sentence there would do: "Both programs carry the same out-of-date comment about the Executive's job space." The folding was deliberate, so this is an owner call.

**Score: 3.5 of 5.** The opening, the rescue, Pinball and the ending make the reader see something. The stretch from line 93 to 103 and the four groups mostly report.

## Pass 2: clarity and structure

### Flagged sentences over 35 words

- **Line 105 (36):** split. "Take Pinball, the program that ran the keyboard and little display. Buzz Aldrin kept asking *Eagle*'s computer for numbers through it during the landing ([...] tells that story)."
- **Line 114 (46) and line 152 (42):** keep; these are bulleted lists.
- **Line 124 (37):** keep; the pairs are parallel. The link could be its own sentence.
- **Line 129 (47):** keep; quotation.
- **Line 339 (55):** split, see murky 4.
- **Line 369 (41):** split. "Each file is paired with one partner file in the other program (renamed and split files are paired by content). The two files' lines are lined up in order, and a line counts as shared if the partner has it too."
- **Line 380 (41):** split at the semicolon.
- **Line 394 (39):** split, see murky 3.

### Stumbles

- **One thing, several names:** "shared core" (55), "shared layer" (122), "common base" (124), "shared base" (386), "the base" (396). Use "shared core" for the 967 routines throughout, and "ancestor" for the 1964-67 code.
- **Line 162:** "Nine files have different names in the two programs but still pair up" means nine pairs. -> "Nine pairs of files do the same job under different names."
- **Line 176:** "five times faster than" is read two ways; 10 against 2 is "five times as fast as".
- **Line 232:** "funnelling" -> "funneling" (American).
- **Line 331:** *Columbia* and *Eagle* need italics, as elsewhere.
- **Line 382:** 690 of 967 match and 45 share only a name; the remaining 232 are never described.
- **Line 411:** "Sunday 20 July" -> "Sunday, July 20" (American date order).

### Rhythm and shape

- Lines 390-396 are four paragraphs in one mold, a bold verdict followed by its support, and the first two start "One thing to". Let one of them open on its example, such as the Executive during *Eagle*'s landing.
- Line 83, "Each had... Each had... And each had...", is earned: the third leads to the rescue. Keep.
- "96.5%" for Pinball appears at 105, 116 and 390. By 390, "almost the same code" is enough.

### House-style tells

- **Pseudo-clefts on one idea:** subtitle (line 3) "What they share is what an Apollo spacecraft could do"; line 38; line 70; line 339 "The middle is what made each spacecraft itself"; line 413 "That core is what an Apollo spacecraft could do." Line 137 adds "what made each spacecraft itself". Keep the owner's line 38 and one echo at most.
- **Line 38 (owner call, just rewritten):** "What both programs have in common is what any Apollo spacecraft needed to function. And what is unique between them suggests unique functionality." Both are pseudo-clefts, "unique between them" is contradictory, and "unique... unique functionality" circles. An option with the same meaning: "The code both programs have in common does what any Apollo spacecraft needed to function. The code unique to one suggests a job unique to that spacecraft."
- **Line 55:** "Three numbers say how alike the two programs are:" announces the list with a colon setup. -> Cut; the bullets stand alone.
- **Line 362:** "The rules are below, with how much the answers move when they change." repeats the fold title under it. Cut it.
- **Line 413:** "the two computers parted as twins with separate roles" repeats the heading. -> "the two computers parted."
- **Line 413, closing moral:** "That core is what an Apollo spacecraft could do." Cut it, and the list runs straight to "Around it, *Eagle*'s program carried landing and ascent..."

### Contradictions and unsupported claims (flagged, not fixed)

1. **Line 83 against line 143.** "*Columbia* carried the same rendezvous programs" against "The rendezvous file P20-P25 has 85 routines in one program and 146 in the other, and only 2% of their names are shared." The fold at line 118 suggests the answer: the targeting programs P32-P35 are 87-93% the same, and P20-P25 is navigation. The body never says so, and the rescue argument rests on it.
2. **Line 394 against line 143.** "Each craft's own work is in whole files the other does not have" conflicts with "Even files with the same name can hold different code."
3. **Line 403.** "The comment is wrong twice" holds for the lunar module only. The command module did have seven sets, so there it is wrong once.
4. **Line 174.** "Behind that name, each has its own code" sits awkwardly with the EDITOR note at 176, which says the shared code sits under a different entry label.
5. **Line 257.** "The last group is the smallest" has no count behind it.
6. **Lines 390 and 392.** That a crewman could work either computer, and that a fault understood in one was understood in the other, are inferences with no source cited. Line 388 presents them as what "the comparison shows".
7. **Line 279.** "Someone went through the command module's code" infers one person's sweep from a count that rose from 206 to 244.

**Score: 3.5 of 5.** Terms are defined early and sentences are short. The rendezvous conflict, the four percentages at line 93 and the changing names for the shared core cost it.

## Top five changes, in order

1. **Resolve the rendezvous conflict (lines 83 and 143).** At 83 name the targeting programs (P32-P35) as the shared ones; at 143 call P20-P25 rendezvous navigation. Fact-checker to confirm.
2. **Rebuild line 93.** Move the 81% aside to the counting rules and stop using "part" as both verb and noun, so the reader gets nine in ten, then 89% inside against 70% between.
3. **Say the thesis once.** Keep the owner's line 38; cut line 70's first sentence and line 413's "That core is what an Apollo spacecraft could do."; recast line 339. The subtitle and line 38's wording are owner calls.
4. **Bring two facts forward.** Give the rescue its own paragraph at line 83, and move the 45-second and 9-second turns out of the fold to line 176, replacing "five times faster".
5. **Split lines 339 and 394, and use one name, "shared core",** in place of "shared layer", "common base" and "the base".
