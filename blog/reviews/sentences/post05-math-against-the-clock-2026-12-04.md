# Math Against the Clock: sentence review (2026-12-04)

## Measurements

```
file                                sent  mean  med  >30  >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/16-math-against-the-clock.md    147  17.5   16  12%   2%   49    63   8.9   20   2.5   19     4  0.18    0
```

Inside the target for mean (17.5) and grade (8.9); 12% over 30 words is just above the 10% aim, and nothing passes 49 words. Passives (20) are the highest of the three posts, mostly harmless ("was reset", "is used"). Four "It is / There is" openers, two of them with a vague "It". Nine flagged sentences; most are 36 to 49 words carrying a code quote and a citation.

## Pass 1: vivid or murky

### Best five

1. Line 71: "Twenty tries would take more than four seconds of computing. The navigation it shared the machine with ran every two." The whole post's problem in two sentences, the second shorter than the first.
2. Line 104: "Tasks had to be short, because nothing else ran while one did." Rule and reason, no padding.
3. Line 106: "If a pass ever needed more than the two seconds it was given, the next pass would start anyway." Plants the alarm without naming it.
4. Line 162: "Five tries cost about 1.2 seconds instead of 4.3." A number with its comparison, nothing else.
5. Line 202: "On 20 July 1969, about seven minutes before touchdown, it had to." A moment on the clock closes the post.

Close behind: line 194, "Work without a checkpoint was lost," and line 176, "the same 0.28 seconds of computing per solve stretched to about a second of clock time, in about six pieces."

### Murkiest ten

1. **Line 82.** "Fitting the one inside the other took four things: a price for every long calculation, a way to run it in slices, a cap on its tries, and a plan for when the slices ran out."
   Rewrite: "Fitting a 4.3-second solve inside a two-second beat took four things: a price for every long calculation, a way to run it in slices, a cap on its tries, and a plan for when the slices ran out."
   Reason: "the one inside the other" makes the reader look back two sentences; the numbers are already on the page.

2. **Line 86.** "Each of the main routines in the part of the program that handles orbits, the conic subroutines, states its cost."
   Rewrite: "The conic subroutines, the part of the program that handles orbits, state the cost of each main routine."
   Reason: subject and verb sat 15 words apart.

3. **Line 100.** "How the numbers themselves were stored, with no decimal point in the hardware, is the subject of [Every Bit Had a Price](15-every-bit-had-a-price.md)."
   Rewrite: "[Every Bit Had a Price](15-every-bit-had-a-price.md) covers how the numbers themselves were stored, with no decimal point in the hardware."
   Reason: a "How X is the subject of" pseudo-cleft; put the actor first.

4. **Line 104.** "The program kept the list of them in memory, called the *Waitlist*, and set a hardware counter to raise an *interrupt* when the next one fell due: the hardware stopped whatever was running, ran the task, and went back."
   Rewrite: "The program kept the list of them in memory, a list called the *Waitlist*. It set a hardware counter to raise an *interrupt* when the next one fell due. The hardware then stopped whatever was running, ran the task, and went back."
   Reason: "called the Waitlist" attaches to "memory"; three steps were packed behind a colon.

5. **Line 106.** "Nothing in READACCS asks whether the last SERVICER has finished; we read the whole task, lines 78 to 147, and it stops only when the program lowers the flag that says navigation is wanted (lines 115-118)."
   Rewrite: "Nothing in READACCS asks whether the last SERVICER has finished. We read the whole task, lines 78 to 147. READACCS stops only when the program lowers the flag that says navigation is wanted (lines 115-118)."
   Reason: "it" could be the task, SERVICER or the reading.

6. **Line 131.** "It was written in a compact made-up language for vectors and matrices, and a program called the interpreter read it and carried it out (A Computer Inside the Computer explains why)."
   Rewrite: "The programmers wrote it in a compact made-up language for vectors and matrices. A program called the interpreter read that language and carried it out ([A Computer Inside the Computer](09-computer-inside.md) explains why)."
   Reason: hidden actor, and three "it"s with two referents.

7. **Line 140.** "The orbit display arranges its code so that the position (RN) and velocity (VN) are fetched with no check between them, so the two come from the same update; the comment says the arrangement "HOLDS OFF CCS NEWJOB BETWEEN RN AND" VN (R30.agc, lines 294-296)."
   Rewrite: "The orbit display fetches the position (RN) and velocity (VN) with no check between them, so the two come from the same update. Its comment says the arrangement "HOLDS OFF CCS NEWJOB BETWEEN RN AND" VN (link unchanged)."
   Reason: "arranges its code so that ... are fetched" is a nominal detour around a plain verb; two "so"s in one sentence.

8. **Line 164.** "What the comment does say is that the lines were a stopgap, placed here so that only one module of the rope memory had to be remade, and due to move "BACK TO INITVEL FOR LUMINARY 1B" (lines 866-870)."
   Rewrite: "The comment does say the lines were a stopgap, placed here so that only one module of the rope memory had to be remade, and due to move "BACK TO INITVEL FOR LUMINARY 1B" (lines 866-870)."
   Reason: pseudo-cleft; cutting two words fixes it.

9. **Line 168.** "It is a lock, one job at a time, and the solve inside it can still be paused."
   Rewrite: "INTSTALL works as a lock, letting in one job at a time, and the solve inside can still be paused."
   Reason: "It" and "it" point at INTSTALL and the stall area; the tool flags both.

10. **Line 200.** "Jobs took turns by rank, but navigation was tied to a timetable, READACCS every two seconds whether or not the last pass was done, and the alarms come from mixing them: the timed half kept handing over work, and the ranked half ran out of room to queue it."
    Rewrite: "Jobs took turns by rank, but navigation was tied to a timetable, READACCS every two seconds whether or not the last pass was done. The alarms come from mixing the two. The timed half kept handing over work, and the ranked half ran out of room to queue it."
    Reason: 49 words; the post's thesis deserves its own short sentence.

### Missed awe

1. **Line 180**: the lunar module had eight core sets, so at most eight jobs could wait at once, and five scratch pads for interpreted ones. The fact sits inside a definition and a quote. A short line after the quote would bring it forward: "Eight jobs, then, and no more." The 1202 then explains itself.
2. **Line 194**: "131, in 21 of its files" arrives after a colon and a method clause. Lead with it: "The lunar module's program has 131 checkpoint calls, in 21 of its files; we counted every call of the three checkpoint routines, comments excluded."
3. **Line 164**: "only one module of the rope memory had to be remade" is the post's best physical image (a software change meant remaking woven memory) and it is buried in a pseudo-cleft and a subordinate clause. Murky 8 frees it; consider ending the paragraph on the 1969 quote so the rope sentence stands alone.

### Score

**4/5.** The clock gives the reader something to watch on almost every page (two seconds, 4.3 seconds, five tries, six pieces); the definitions section at lines 104 to 108 is the stretch where nothing is seen.

## Pass 2: clarity and sentence quality

### Long sentences

- **Line 82 (36).** Keep the length; it reads as one list. Fix the referent (Murky 1).
- **Line 104 (39).** Split (Murky 4).
- **Line 106 (36).** Split (Murky 5).
- **Line 131 (31).** Split (Murky 6).
- **Line 140 (45).** Split (Murky 7).
- **Line 142 (45).** "Each pass of its loop turns a guess into a flight time, compares that with the time wanted, and moves one side of a bracket inward, in the comments' words "MOVE MAX BOUND IN" or "MOVE MIN BOUND IN" (links)." Split: "...and moves one side of a bracket inward. The comments say "MOVE MAX BOUND IN" or "MOVE MIN BOUND IN" (links unchanged)."
- **Line 164 (39).** Keep the length after the pseudo-cleft fix (Murky 8); it is one breath.
- **Line 168 (18).** Flagged for markers only; see Murky 9.
- **Line 200 (49).** Split (Murky 10).

### Stumbles

- **Line 142, "a bracket"**: the search's high and low bounds are never introduced; "moves one side of a bracket inward" asks the reader to infer them. "MAX BOUND" and "MIN BOUND" in the quote help, so moving the quote before the verb would let the code explain the term.
- **Line 108, tense shift**: "When a new job arrives, the Executive compares..." follows a paragraph in past tense ("could run", "gave"). The switch happens inside one paragraph; pick past for how the machine behaved and keep present only for what the code says.
- **Line 82, "processor's attention"**: an abstract phrase for a plain fact. "seconds of computing on an otherwise idle machine" matches line 71's wording.
- **Line 168, "the lunar module's two entrances to it"**: "it" is Kepler, two sentences back. Write "two entrances to Kepler".
- **Line 200, "runs all three"**: the reader has met two schemes (timetable, priority) and one fix (variable SERVICER) but has not been told they make three. "runs all three designs (timetable, priority and variable SERVICER)" would cost five words; or "runs the three on the same load".
- **Line 172 to 176**: the emulator section names "the job slots described below" before core sets are explained (line 180). A reader meets "slots" undefined; "the core sets and VAC areas described below" would match the later terms.

### Rhythm

- **Lines 140**: "The pause is cooperative. The code checks a flag; the hardware does not force the job off. Programmers relied on the rule." Three short declaratives in a row, then a 45-word sentence. The short run is fine; splitting the long one (Murky 7) evens the paragraph.
- **Lines 162 and 164**: "If the flag is off... If it is on..." parallel is good. The paragraph after opens "The callers show why." then "One caller runs with the beat on." Two short openers in a row; acceptable once.
- Section openings vary ("Lambert is not alone.", "Two kinds of work...", "A long solve never...", "A job that is waiting..."). No repeated paragraph shapes.

### Tells

- **Line 164**: "What the comment does say is that..." pseudo-cleft (Murky 8).
- **Line 100**: "How the numbers themselves were stored ... is the subject of" pseudo-cleft (Murky 3).
- **Line 184**: "Here is how the room runs out." A setup line before an explanation. Cut it; the next sentence ("In powered flight READACCS starts a new SERVICER every two seconds.") opens the paragraph well on its own.
- **Line 166**: "the 4.3 seconds is the budgeted worst case, not a measured one." A "not X" contrast, but it is a factual caveat a reader needs. Keep.
- **Line 188**: "It is not a reboot." Corrects a likely misreading and is followed by what the restart keeps. Keep.
- No "In other words", "It's worth noting" or end-of-section lessons.

### Score

**4/5.** A lay reader can follow the beat, the queue and the restart in order; the stumbles are local referents ("it", "the one inside the other", "all three") and one undefined "bracket".

## Top five changes, in order

1. Split line 200 so "The alarms come from mixing the two." stands alone.
2. Fix the vague "it"s at lines 106, 131, 168 (name READACCS, the programmers, INTSTALL).
3. Remove the two pseudo-clefts (lines 100 and 164) and the "Here is how" setup at line 184.
4. Split lines 104, 140 and 142, and let the "MAX/MIN BOUND" quote explain "bracket".
5. Bring the counts forward: eight core sets as a short line (180), 131 checkpoint calls first (194).
