# Two Spacecraft, One Program: sentence review (2026-12-04)

Draft: `blog/11-two-spacecraft-one-program.md`. Reviewed under `blog/reviews/sentence-reviewer.md`. Prose only (no tables, code, comments, "Before publishing" or "Sources").

## Measurements

```
file                                    sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/11-two-spacecraft-one-program.md    154  16.8   14   10%    5%   46    60   9.1   13   1.9    5     1  0.31    0
```

Inside the series benchmark (mean 16-20, grade 8-10) and just over the aim (14-18 mean, under 10% over 30). Nothing goes over 46 words. Of the 11 flagged lines, two are not prose to fix: line 60 is the bullet list read as one sentence, and line 68 is mostly the R-700 quotation. The long sentences that matter sit in "How we counted" (83, 85) and the four kinds of difference (103, 140, 146, 201). Passives (13) and asides (0.31 per sentence) cluster in the same places.

## Pass 1: vivid or murky

### Best five

1. L66 "It was out of date in both." A five-word line after a long one, and the reader sees a stale comment that flew twice.
2. L66 "The same comment is already in Sundance, the Apollo 9 lunar module program, so it came down to both from their common past, and nobody updated it." Ends on people (or their absence), not on a number.
3. L146 "The two programs reach them through different doors." A concrete picture for an abstract idea (different entry points).
4. L172 "So someone went through the command module's code between those two flights and folded pairs of instructions into one. We found no record of why." A person at work, a window in time, and an honest gap.
5. L142 "The lunar module could turn five times faster than the command module's fastest choice, and the command module had a very slow setting the lunar module did not offer." Two numbers turned into a comparison anyone can feel.

### Murkiest ten

1. **L48** "The main figures were also checked by a separate recount written without it."
   Rewrite: "A separate recount, written without GitGalaxy, checked the main figures."
   Reason: passive, and "it" could mean GitGalaxy or the "How we counted" section.
2. **L48** "How it counts, and how much the answers move when the rules change, is in "How we counted" below."
   Rewrite: ""How we counted" below explains the rules, and how much the answers move when they change."
   Reason: a two-part subject waits a whole sentence for its verb.
3. **L83** "The 81% counts only links between the 967 routines both programs have under the same name: 1,861 links are in both, 209 only in the command module and 227 only in the lunar module, so 1,861 of 2,297."
   Rewrite: "The 81% counts only links between the 967 routines both programs have under the same name. Of those 2,297 links, 1,861 are in both, 209 only in the command module and 227 only in the lunar module."
   Reason: the total arrives last, after the reader has had to add it up.
4. **L83** "It leaves out every routine only one program has, every renamed routine, and what the instructions say."
   Rewrite: "The count leaves out every routine only one program has, every renamed routine, and what the instructions say."
   Reason: "It" follows a sentence about three different counts.
5. **L81** "Whichever rule you take, the half of each program that flies one particular vehicle (autopilots, re-entry, landing) has almost nothing in common with the other craft, and that holds the share near half."
   Rewrite: "Whichever rule you take, the share stays near half, because the half of each program that flies one particular vehicle (autopilots, re-entry, landing) has almost nothing in common with the other craft."
   Reason: the conclusion ("near half") is hidden behind "that", and "half" appears twice with two jobs.
6. **L95** "Matching by link shape helps produce that, so read the picture as an illustration of the shared wiring; the 81% above is the measurement."
   Rewrite: "Matching by link shape helps produce that result. Read the picture as an illustration of the shared wiring; the 81% above is the measurement."
   Reason: "that" points back across a semicolon-laden sentence; splitting gives the caveat its own beat.
7. **L197** "Which version came first, the source does not say: each line keeps its own from Apollo 8 and 9 on."
   Rewrite: "The source does not say which version came first: each program line keeps its own from Apollo 8 and 9 on."
   Reason: inverted order, and "line" here means a family of releases, while every other "line" in the post is a line of code.
8. **L203** "they keep five layers out of six measurable (shape, comments, data, calls and place in the file)."
   Rewrite: "they agree on five of the six layers we could measure (shape, comments, data, calls and place in the file)."
   Reason: "keep ... measurable" reads like a typo; "agree on" matches the twins paragraph.
9. **L68** "The report describes those early test programs, not Comanche and Luminary, so this is the shared layer's ancestry, not a description of the flown code."
   Rewrite: "The report describes those early test programs, not Comanche and Luminary, so the list shows the shared layer's ancestry."
   Reason: two "not" clauses in one sentence; the second repeats the first. "this" is also vague.
10. **L85** "That is 82% in the system files and 50% in the mission code."
    Rewrite: "The share is 82% in the system files and 50% in the mission code."
    Reason: "That" reads as the 690 pairs, not the percentage.

### Missed awe

- **L26.** "Of its 2,460 lines of code, 96.5% are the same in both, in the same order" is the payoff of the opening, but the definition of a routine and the 243/242 count sit between it and "almost the same code". Move the routine definition and its count after the 96.5% sentence (or to "The two programs"), so "almost the same code" is followed at once by the number that proves it.
- **L66.** The striking fact is that a wrong comment about the computer's memory flew to the Moon in both spacecraft. The four links in the middle sentence bury it. Put the links after each quote's sentence ends, and let "It was out of date in both." and "nobody updated it" frame the paragraph.
- **L203.** `R60CSM` and `R60LEM`, one routine renamed for each spacecraft, is the most human example in the renames section and comes after a sentence about a matcher. Lead with the pair: "`R60CSM` and `R60LEM` are the same attitude-maneuver routine, renamed for each vehicle." Then the matcher's 41.

### Score

**4 of 5.** The four kinds of difference and the stale comment let the reader see the code; the measurement sections (L43-48, L83-95) are accurate but abstract.

## Pass 2: clarity and sentence quality

### Long sentences

- **L60** (46, list): keep. It is a bulleted list, which the tool reads as one sentence.
- **L66** (41): split at "and the lunar module had eight sets": "Each set had 12 registers in both programs ("12 REGISTERS PER CORE SET.", lunar module, command module). The lunar module had eight sets, not seven: its memory map says "EIGHT SETS OF 12 REGISTERS EACH" (Luminary099 `ERASABLE_ASSIGNMENTS.agc`, line 395)."
- **L68** (46): keep. Almost all of it is the 1971 quotation.
- **L83** (41): split; see murky 3.
- **L85** (41): "A shared name does not mean shared code. So we compared each of the 967 name pairs layer by layer: the instructions, the shape of the code, the comments, the data it touches, its calls and its place in the file."
- **L103** (39): "On the other: landing, ascent, the throttle and the lunar module's autopilots. Their files have names like `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc` and `THE_LUNAR_LANDING.agc` (the people behind those names are in The People in the Code)."
- **L107** (42, list): keep. Four parallel bullets.
- **L140** (37): "The command module's version also turns the rates into its own control axes, with a "ROTATION MATRIX FROM S/C AXES TO CONTROL" (Comanche055, line 83). It adds an "ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT" (line 65)."
- **L146** (42): "The lunar module calls the short entries `CDU*SMNB`, `TRG*SMNB` and `CDU*NBSM` in ten places in its landing, alignment, rendezvous and burn code. One is in rendezvous navigation: "ROTATE LOS AT MARKTIME FROM SM TO NB." (Luminary099 `P20-P25.agc`, line 3426)."
- **L201** (45): "The other four were largely rewritten to do the same job for a different vehicle, so they pair by role more than by code. They are sextant and telescope marking (`SXTMARK` and `AOTMARK`), the two geometry files, the two `SERVICER` files and the two S-band antenna files."

### Stumbles

- **L112** "The lunar module's landing programs are the mirror image." Mirror image of what: few shared names, or one side much bigger? The reader cannot tell. Say which, from the data.
- **L201** "Nine files" then a walk-through the reader will try to count (two rendezvous, two attitude, star tables, a split file, four rewritten). Make sure the count adds up on the page, or drop the number.
- **L91 to L95.** "name-blind" appears only in the Figure 3 caption; the prose says "without reading their names". Fine, but the caption's term should not be the first a reader meets.
- **L103** "This is the biggest." "This" after a heading; "This group is the biggest." reads at once.
- **L146.** "SM" and "NB" in the quoted comment are never glossed. The previous sentence explains the idea; add "(SM is the platform, NB the spacecraft's axes)" only if a source confirms it.
- **L172**, last sentence: the parenthesis about return points changes topic from history to scanner mechanics. It belongs on the methods page.

### Rhythm

- L83-L85: six sentences in a row built as "number, number, so number". Break with the one plain sentence already there ("Which labels count as routines matters too.") moved first.
- L142: "The command module offers ... The lunar module offers ..." is a deliberate parallel; keep.
- Section 1-4 openers ("This is the biggest.", "The last kind is the smallest.") frame the list well; keep.

### Tells

- **L68**: double "not" contrast; see murky 9.
- **L222** "Applying them to Apollo is what we have not seen before." Pseudo-cleft. Rewrite: "We have not seen them applied to Apollo."
- **L91** "That says little: the layout software puts the same structure somewhere different every time it runs." A mild colon setup; "That says little, because the layout software ..." keeps the point without the reveal.
- No "In other words", no "It's worth noting", no stacked one-line openers.

### Score

**3 of 5.** The definitions arrive before they are needed and the examples are clear, but the counting paragraphs make a lay reader re-read, and three pronouns (L48, L83, L85) point the wrong way.

## Top five changes, in order

1. L83: split the 81% sentence and give the 2,297 total first; change "It leaves out" to "The count leaves out".
2. L48: "A separate recount, written without GitGalaxy, checked the main figures."
3. L26: move the routine definition so the 96.5% follows "almost the same code" directly.
4. L112: say what the "mirror image" is, or cut the sentence.
5. L222 and L68: remove the pseudo-cleft and the double "not" contrast.
