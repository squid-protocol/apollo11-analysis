# Would We Build It Differently Today?: sentence review (2026-12-04)

Draft: `blog/19-would-we-build-it-differently.md` at commit f7cdb0f. Reviewed under `blog/reviews/sentence-reviewer.md`. Prose only (no table, comments, "Before publishing" or "Sources").

## Measurements

```
file                                          sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/19-would-we-build-it-differently.md       115  15.1   14    5%    0%   37    61   8.6    6   2.2    9     1  0.10    0
```

Length is not the problem. Mean 15.1 and 5% over 30 words are inside the aim, nothing passes 40, and only two sentences pass 35 (L24, L58). Passives (6) and abstract nouns (2.2 per 100) are low. Grade 8.6 is mid-band. The tool finds no stock tells, but it can't see this post's main habit. **Nearly every section opens or closes on a verdict sentence** ("The idea held.", "This design holds up well.", "The hard problems moved.", "Hardware removed that whole class of work."). Each one states the thesis instead of letting the 1969 line and the modern rule beside it make the case. "Mostly" appears four times in the reader's text (subtitle, L26, L83, L85). The hedge is honest, but four of them blur the claim.

## Pass 1: vivid or murky

### Best five

1. **L36** "MIT had the scheduler and lacked the theory, so it measured." Eleven words that carry the whole section. Protect it.
2. **L42** "Every word of the 2,048 had owners decided before flight, and jobs that never ran together took turns in the same words." The reader sees a crowded building with shifts.
3. **L34** "The orbit routine Kepler kept its working numbers in fixed places, and its header warns that "AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS..."" The 1969 programmers' own warning makes the case for forced preemption. The paragraph's last clause, "locks instead of with care", lands it.
4. **L52** "Apollo's lunar module did that in 1969, during the landing, five times." A date, a moment and a count. It is the best proof in the post that the design "holds up", and it is shown. (The count is still owed a check, per "Before publishing".)
5. **L38** "In 1997, on Mars, the Pathfinder lander kept resetting because a low-priority task held a lock that a high-priority task needed, while a medium-priority task kept the low one from finishing." A place, a year and three actors the reader can follow. It shows the "new bottleneck" that the post elsewhere only asserts.

Also protect L44's clause "memory decided at build time can be checked, and memory handed out in flight cannot" and L58's "Displays the crew had asked to keep refreshing did not."

### Murkiest ten

1. **L32** "The idea held. Two things changed."
   Rewrite: cut both. Start L34 "Preemption is now forced." and L36 "A modern team can also prove a schedule meets its deadlines before it flies."
   Reason: two announcing sentences in a row. The first states the thesis, and the second is a table of contents.
2. **L38** "The design was modern, and the bottleneck was a new one that the modern design had created."
   Rewrite: cut. The paragraph ends on "switched on priority inheritance in the operating system."
   Reason: a closing moral that restates L38's first sentence. The Pathfinder story has already shown it.
3. **L71** "The two layers that survived hardware's arrival tell the same story from the other side."
   Rewrite: "Two other choices outlived the hardware."
   Reason: "layers", "hardware's arrival" and "the same story from the other side" are all abstract. The reader has to work out which story is meant.
4. **L46** "What is gone is the overlay bookkeeping. ... Hardware removed that whole class of work."
   Rewrite: "The overlay bookkeeping is gone. With memory to spare, nobody lays one program's data over another's. Our [tooling study](...) found two flown faults that were clashes in shared memory, and 1,332 flags from a simple check of where such clashes could be."
   Reason: a pseudo-cleft opens the paragraph and a verdict closes it. Two faults and 1,332 flags already show what the bookkeeping cost.
5. **L44** "Memory is no longer scarce. The rule survives because memory decided at build time can be checked, and memory handed out in flight cannot."
   Rewrite: "Memory decided at build time can be checked, and memory handed out in flight cannot, so the rule outlived the scarcity."
   Reason: this is "not because X, but because Y" split across two sentences. The second clause is the point, so lead with it.
6. **L83** "Memory grew by factors of millions, processors became thousands of times faster, and the architecture built around those limits mostly stayed."
   Rewrite: "Memory grew by factors of millions, processors became thousands of times faster, and the scheduler, the fixed slots and the restarts mostly stayed."
   Reason: "the architecture built around those limits" contradicts L26 and L64, where the parts built around the limits are exactly what went. Naming the survivors fixes the logic and is concrete. (It also repeats L24's "millions of times more"; one of the two could go.)
7. **L54** "The stale part is how the restart tables were kept."
   Rewrite: fold it into the next sentence: "Programmers wrote the checkpoint calls and the tables of where to resume by hand, and that part has gone stale. A mistake in them was easy to make and hard to see."
   Reason: a pseudo-cleft, and a verdict before the evidence.
8. **L79** "So the evidence from this one program points one way."
   Rewrite: cut. The next sentence says which way.
   Reason: an announcing sentence that opens with "So".
9. **L64** "Several of Apollo's practices did go stale, and hardware retired each of them."
   Rewrite: "Four of Apollo's practices went stale, each retired by hardware."
   Reason: this is the thesis stated as a heading-sentence. A count is at least concrete, and the list below proves it. Cutting it outright also works.
10. **L77** "Of the 25 faults in the flown program that Apollo 12's fixed, four belonged to the classes that simple automatic checks target, two names for one routine and clashes in shared memory."
    Rewrite: "Apollo 12's program fixed 25 faults in the one that flew. Four belonged to the two classes that simple automatic checks target (one routine with two names, and clashes in shared memory)."
    Reason: "Apollo 12's" dangles with no noun after it, and the appositive "two names for one routine" reads at first as a count of two faults.

### Missed awe

- **L36** "The standard method, rate-monotonic analysis, was published by Liu and Layland in 1973, four years after the landing." The striking fact is that the theory came *after* the Moon. Bring it forward: "Liu and Layland published the standard method, rate-monotonic analysis, in 1973. By then men had already landed on the Moon four times on a schedule checked by hand." Check "four times" with the fact reviewer before using it. If it doesn't hold, use "That was four years after the landing." as its own sentence.
- **L42** "The Executive kept each active job in a *core set*, and the lunar module had eight". The reader should feel the ceiling. "The lunar module's computer could hold eight jobs at once, no more: "EIGHT SETS OF 12 REGISTERS EACH"." That ceiling is what the 1202 alarm hit at L58. Saying so here sets up the payoff.
- **L38** "Engineers on Earth found the cause and uploaded a change". The fix crossed to another planet. "Engineers on Earth found the cause and sent the fix to Mars, switching on priority inheritance in the operating system." This keeps every fact, and the distance is the vivid part.

### Score

**3 of 5.** The 1969 half is vivid (Kepler's warning, the shared words, the five restarts), but the modern half is mostly rules and verdicts with no person, place or moment, except Pathfinder.

## Pass 2: clarity and sentence quality

### Long sentences

- **L24** (37 words) "Apollo 11's lunar module flew a computer with 2,048 words of memory it could write to and about 36,000 words of program fixed in woven rope ([The Fourth Astronaut] calls it a 72 KB computer)."
  Split: "Apollo 11's lunar module flew a computer with 2,048 words of memory it could write to. About 36,000 more words held the program, fixed in woven rope ([The Fourth Astronaut](06-the-fourth-astronaut.md) calls it a 72 KB computer)." The rope gets its own sentence, which is where the awe is.
- **L58** (36 words) "When the Executive had no core set or no VAC area left to give, it raised alarm 1202 or 1201 and restarted, and the restart kept only the work marked as worth bringing back (Program Alarm)."
  Split after "restarted": "...it raised alarm 1202 or 1201 and restarted. The restart kept only the work marked as worth bringing back ([Program Alarm](04-program-alarm.md))."

### Stumbles

- **L30** "the Executive compared priorities to see whether a flag "SHOULD BE SET TO SIGNAL A SWITCH"". A lay reader can't tell what switch is meant or what the flag does. Add the plain meaning before the quote, e.g. "...to see whether the new job should take over, in which case a flag "SHOULD BE SET..."", if EXECUTIVE.agc lines 197-203 say that. Also, "each given a priority number by a part of the program called the Executive" makes the Executive sound like it assigns priorities. Ask the fact reviewer whether the caller set them.
- **L38** "cooperative design". The word "cooperative" is new here. L34 described the behavior but never named it. Either name it at L34 ("Apollo's jobs cooperated: a job gave way only...") or say "Apollo's give-way-when-ready design" here.
- **L52** "Pathfinder's resets in 1997 were this mechanism working as designed." "This mechanism" could be the watchdog or the restart into a known state. Make it "were a watchdog restart working as designed". It also contradicts L38 on first read, where the resets were the *problem*. One clause would bridge it ("Even Pathfinder's resets...").
- **L67** The heading says "Hand-placed decimal points" and the text and table say "binary point". Pick one ("binary points", with "decimal" only if the post explains the analogy).
- **L68** "to reach more than the address field could name". "Address field" is undefined. Try: "The computer's addresses were too short to name all of its memory, so programs switched between banks."
- **L71** "And the command module and lunar module shared one operating system..." The paragraph jumps from rope to code sharing with only "And" as a bridge, under the vague L71 opener (Murky 3). Fixing the opener to "Two other choices outlived the hardware" lets the second choice stand without "And".
- **L79** "and those are still how flight software is checked". "Those" points back to three things in a list. "and flight software is still checked the same three ways" reads in one pass.

### Rhythm

- **Verdict-first openers.** L26 "The software architecture would look familiar.", L52 "This design holds up well.", L54 "The stale part is...", L58 "The alarms of the landing were a plan.", L64 "Several of Apollo's practices did go stale...", L83 "Hardware ended that fight.", L85 "The hard problems moved." Seven of nine sections open on a short claim and then support it. One or two would work. Seven turn into a drumbeat, and each one tells the reader the conclusion before the evidence. Keep L58 ("were a plan" is a surprise the paragraph pays off). Cut or rework the rest, starting with the 1969 line or the modern rule.
- **L85** "Scheduling still has to... Recovery still has to... Somebody still has to..." Three parallel "still has to" sentences are deliberate and fine. The two sentences after them break the pattern without a turn.
- **L22** three short imperatives in a row ("Give... Steer... Keep... Then ask...") read well as a brief. Keep.

### Tells

- Announcing sentences: L32 "The idea held. Two things changed." (cut), L79 "So the evidence from this one program points one way." (cut), L64 (count or cut), L85 "The hard problems moved." It echoes the subtitle. It could stay as the one deliberate turn in the conclusion if L83 "Hardware ended that fight." goes, since two short announcing lines in a row are the tell.
- Pseudo-clefts: L46 "What is gone is the overlay bookkeeping."; L54 "The stale part is how...".
- Split "not X but Y": L44 "Memory is no longer scarce. The rule survives because..." Also, faintly, L24/L26 "The hardware would be unrecognizable." / "The software architecture would look familiar." This contrast is the post's thesis and earns one use. Don't echo it again at L83.
- Closing morals: L38 "The design was modern, and the bottleneck was a new one...", L46 "Hardware removed that whole class of work.", L85 last sentence (see below).
- **Thesis asserted, not shown** (the caller's question):
  - L26 "Section by section, the answers below come out much as MIT's did." This is acceptable as a roadmap, but it pre-empts every section. "Below, section by section, is what such a team would build" leaves the verdict to the evidence.
  - L60 "No algorithm has made that decision automatic, because it depends on the mission." No source and no example. Either cite a modern load-shedding design where people set the priorities, or soften it to what the post can show.
  - L71 "Flight-software teams today build missions on shared frameworks in much the same way." No framework is named and no source given. Name one with a citation (fact review) or cut.
  - L85 "Verification now costs more than computing, because there is so much more software to check." This is the strongest claim in the conclusion and the only one with no evidence anywhere in the post. It is also where the subtitle says "the hard problems moved". It needs a source, or a rewrite that rests on what L79 shows (testing and independent review are still how flight software is checked).
  - L85 "The faults that flew on Apollo 11 were mostly the kind that survive any language". This overstates L77, which says a language closes four of 25 and the 21 are logic and timing faults that "a language that compiles cleanly still lets" through. Match L77's wording: "Most of the faults that flew on Apollo 11 were mistakes of logic and timing, which a cleaner language would still let through." Even then, it is a closing summary, so consider ending the post on the four "still has to" lines.
- No colon setups, "In other words" or "It's worth noting" found.

### Score

**4 of 5.** The sentences are short and parse on one reading. The clarity cost comes from a handful of undefined terms (cooperative, address field, decimal/binary), two dangling references (Apollo 12's, this mechanism) and the habit of stating each verdict before the evidence.

## Top five changes, in order

1. **Unsupported conclusion (L85).** Source "Verification now costs more than computing" or replace it with what L79 shows. Bring "survive any language" in line with L77's four-of-25. The thesis's "where the bottleneck went" currently rests on its least-supported sentence.
2. **Cut the announcing and moral sentences.** L32 "The idea held. Two things changed.", L38 "The design was modern...", L46 "Hardware removed that whole class of work.", L79 "So the evidence... points one way." Each paragraph then ends on its evidence.
3. **Fix the pseudo-clefts and the split contrast.** L46 "What is gone is...", L54 "The stale part is...", L44 "Memory is no longer scarce. The rule survives because..." (rewrites above).
4. **Repair L83's logic** so it names what stayed (scheduler, fixed slots, restarts). "The architecture built around those limits mostly stayed" currently contradicts L26 and L64. Rewrite L71's opener to "Two other choices outlived the hardware."
5. **Back or cut the two bare modern claims** (L60 "No algorithm has made that decision automatic", L71 "shared frameworks"). Then fix the reading stumbles: Apollo 12's (L77), "this mechanism" (L52), "cooperative" (L38), "address field" (L68), decimal vs binary (L67).
