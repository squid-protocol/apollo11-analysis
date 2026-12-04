# Frequent Flyers: sentence review (2026-12-04)

Draft: `blog/07-frequent-flyers.md`. Reviewed under `blog/reviews/sentence-reviewer.md`. Prose only (no tables, code, comments, "Before publishing" or "Sources").

## Measurements

```
file                         sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/07-frequent-flyers.md    142  19.4   18   15%    6%   64    58   9.9   15   2.4   16     0  0.42    0
```

The longest-running post of the three: mean 19.4 (aim 14-18), 15% over 30 words (aim under 10%), and five sentences over 45 (L79 51, L111 55, L113 64, L115 50, L165 55). Grade 9.9 sits at the top of the band. Asides (0.42 per sentence) and abstract nouns (2.4 per 100) are the highest of the three posts. The 16 hedges are mostly "about" before a number, which is honest; the asides are the real cost. The trouble is concentrated: the opening and "The frequent flyers" read well; "Code that changed spacecraft" and "Can we trust the numbers?" carry most of the long sentences.

## Pass 1: vivid or murky

### Best five

1. L40 "It never knew which body it was falling toward, so it never needed changing." A short line after the 1969 comment that turns code into character.
2. L42 "A rocket stage is built for one flight and thrown away. Apollo 11's software was not." A physical comparison the reader already owns.
3. L44 "When Apollo 8 left for the Moon in December 1968, its command module program (Colossus 237) already held **91%** of the code lines that would fly in Apollo 11's command module seven months later." A moment on the clock, then the number.
4. L111 "Apollo 8's program already had a place waiting for them" and "The code that filled that place was already in the lunar module." The mystery told as a story, not a table.
5. L123 "Count a routine's trips the way an airline counts miles: every time a computer carrying all of the routine's code lines went to the Moon." Explains a metric with an everyday one.

### Murkiest ten

1. **L161** "Since his changes are a few percent of each program, any similarity that missed differences add can only be a few points."
   Rewrite: "His changes are a few percent of each program, so differences the typists missed can add only a few points of similarity."
   Reason: "any similarity that missed differences add" cannot be parsed on first reading.
2. **L49** "Each Apollo 11 file is paired with its counterpart in the other program, the two are lined up in order, and a line counts as present if it is found there (the same method as in Two Spacecraft, One Program)."
   Rewrite: "We pair each Apollo 11 file with its counterpart in the program being compared, line the two up in order, and count a line as present if it is found there (the same method as in Two Spacecraft, One Program)."
   Reason: in a series about two spacecraft, "the other program" reads as the other spacecraft; three passives hide "we".
3. **L113** "In April 1968 NASA's Bill Tindall wrote ... and the Colossus 2 guidance specification adds the CSI/CDH targeting under change request PCR 681 (its revised pages are dated 7 January 1969; one reads 4 October 1968) (R-577, section 5.4)."
   Rewrite: end the first sentence after the memo link. Then: "The Colossus 2 guidance specification adds the CSI/CDH targeting under change request PCR 681 (R-577, section 5.4). Its revised pages are dated 7 January 1969; one reads 4 October 1968."
   Reason: 64 words, two documents and two back-to-back parentheses in one sentence.
4. **L111** "Apollo 8's program already had a place waiting for them: its rendezvous file is headed "LOG SECTION - P32-P35, P72-P75" (...), it sets aside "RENDEZVOUS GUIDANCE STORAGE" for P32 to P35 (...), and its alarm list names an alarm for P32 (...)."
   Rewrite: "Apollo 8's program already had a place waiting for them. Its rendezvous file is headed "LOG SECTION - P32-P35, P72-P75" (...). It sets aside "RENDEZVOUS GUIDANCE STORAGE" for P32 to P35 (...). Its alarm list names an alarm for P32 (...)."
   Reason: three pieces of evidence, each with a link, deserve three short sentences; the repeated "It" builds the case.
5. **L115** "The Virtual AGC volunteers started their copy of this command module file from a later lunar module file, Luminary 131 (their note at the top of it says so), and the file does match Apollo 11's lunar module a little better (91%) than Apollo 10's (87%), as a shortcut might."
   Rewrite: "The Virtual AGC volunteers started their copy of this command module file from a later lunar module file, Luminary 131; their note at the top of it says so. As a shortcut might, the file matches Apollo 11's lunar module a little better (91%) than Apollo 10's (87%)."
   Reason: 50 words, an aside inside, and the point ("as a shortcut might") arrives last.
6. **L79** "In the command module: the CSI/CDH rendezvous programs P32 and P33 (832 of their 851 lines are missing from Apollo 9's program, and the Apollo 8 and 9 programs have no such file), and about half of the thrust-vector-control autopilot, the one that steers the main engine during a burn."
   Rewrite: "In the command module: the CSI/CDH rendezvous programs P32 and P33, and about half of the thrust-vector-control autopilot, the one that steers the main engine during a burn. Of P32-P33's 851 lines, 832 are missing from Apollo 9's program, and the Apollo 8 and 9 programs have no such file."
   Reason: a 20-word parenthesis splits the list in two.
7. **L97** "Two things were removed outright, both already gone from Luminary 116, which flew Apollo 12 four months after Apollo 11: the Lambert aimpoint program P31 and the stable-orbit rendezvous programs."
   Rewrite: "Two things were removed outright: the Lambert aimpoint program P31 and the stable-orbit rendezvous programs. Both were already gone from Luminary 116, which flew Apollo 12 four months after Apollo 11."
   Reason: the reader waits through two clauses to learn what the two things are.
8. **L105** "Few of their routines have no Apollo 11 counterpart at all: 24 in the Apollo 15-17 lunar module (213 lines) and 56 in its command module (669 lines), and these are lower bounds."
   Rewrite: "Only 24 routines in the Apollo 15-17 lunar module (213 lines) and 56 in its command module (669 lines) have no Apollo 11 counterpart at all, and these are lower bounds."
   Reason: "Few ... no ... at all" is a double negative; the numbers say "few" on their own.
9. **L109** "Why that half sits beside a much higher figure for the links between routines is in Two Spacecraft, One Program."
   Rewrite: "Two Spacecraft, One Program explains why the links between routines match far more often than that."
   Reason: an eleven-word noun clause as subject; "sits beside" is vague.
10. **L163** "Five match the flown memory's bank checksums, a strong though not perfect sign that their code is right, even though their comments were copied."
    Rewrite: "Five match the flown memory's bank checksums. That is a strong sign their code is right, though not a perfect one; their comments were copied."
    Reason: "though" and "even though" stack two qualifiers on one claim.

### Missed awe

- **L55.** "the lab coded about **143,000** new words, yet each release held at most about 40,000" is the most striking fact in the post: MIT wrote more than three times what the computer could hold, then threw most of it away. It sits mid-sentence behind a release name and a date. Try: "From ECLIPSE (December 1963) through Sundance for Apollo 9, the lab coded about **143,000** new words for programs that each held at most about 40,000. Most of that code was replaced before Apollo 9."
- **L55.** "then only 110 for Apollo 11" is buried at the end of a list of four numbers. The command module changed 110 words for the landing flight. Give it its own sentence: "The command module line added 2,035 words for Apollo 10. For Apollo 11 it added 110; for Apollo 12, 215; for Apollo 13, 34."
- **L161.** A 1972 thesis and a 2026 count agree to within 0.97 to 1.37 times. That check is introduced by a colon setup and then lost in the garbled next sentence (murky 1). Fix the next sentence and let "They are the same size" stand as the landing line.

### Score

**4 of 5.** The opening (`CALCTFF`), the airline-miles rule and the "place waiting" story make the reader see code travel; the two method sections fall back to abstract counting.

## Pass 2: clarity and sentence quality

### Long sentences

- **L32** (41): "It went to the Moon sixteen times, with every one of its code lines on board. It flew in the command module on Apollo 8, 10, 11, 12, 13 and 15 to 17, and in the lunar module on Apollo 10 to 17."
- **L49** (40): see murky 2. **L49** (38): "Where we work routine by routine (which routines kept every line, the Moon trips, the Rankin check), we count only the code lines inside routines. Those cover about 85% of each program, and we say so each time."
- **L71** (35): "Sundance (Apollo 9) holds 77%, but its source is an unconfirmed reconstruction that borrowed from later versions (the hollow dot). Read that 77% as an upper bound."
- **L78** (27, flagged for nouns): a fragment with no verb. "`FLESHPOT` (108 lines) "COMPUTES THE BODY-STABLE MEMBER TRANSFORMATION MATRIX (COMMONLY CALLED XNB)", the rotation between the spacecraft's body and the guidance platform (POWERED_FLIGHT_SUBROUTINES.agc, line 315)." The quoted verb now does the work.
- **L79** (51), **L111** (55 and 38), **L113** (64), **L115** (50): see murky 6, 4, 3, 5. For L111's 38-word sentence: keep; it is a list of three dated percentages and reads as one breath.
- **L103** (40): "For the J missions (Apollo 15-17, with longer stays on the Moon and the rover), Artemis reworked rendezvous, engine burns (P40-P47), star alignment (P51-P53) and sextant marking. It dropped the search for the most fuel-efficient final rendezvous approach (`TPI_SEARCH`)."
- **L140** (45): "...the viewer finds the closest routine there and lines the two listings up row by row. Each run of matching lines gets its own colour on both sides."
- **L161** (43, two sentences read as one): see murky 1.
- **L165** (55): "The nearest work is Rankin's own per-release counts. Derek Jones re-plotted them in 2025 on his blog *The Shape of Code*, and wrote in the comments that he had wondered how much code was shared. AGC-Bench (Raj, 2026) checks whether its test routines appear word for word in the Apollo 11 programs."

### Stumbles

- **CSI/CDH** (L79, L111, L113) is never spelled out or glossed. One clause on first use ("the rendezvous burns that set up the final approach", if the methods page or a source supports it) would carry a lay reader through three paragraphs.
- **L163** "And assembly code repeats short instructions everywhere, so we paired each file with the wrong partner on purpose" skips a step. Add the bridge: "Assembly code repeats short instructions everywhere, so some matches could be chance. To measure that, we paired each file with the wrong partner on purpose: only about 1.5% of lines matched."
- **L103** "dropped lunar programs and keeps 68%": tense shifts mid-sentence; "dropped ... and kept 68%" or "drops ... and keeps".
- **L127** "They are mostly the same routines in both craft. These flew on every trip, in both spacecraft, from Apollo 8 to Apollo 17." The second sentence repeats "both"; cut "in both spacecraft".

### Rhythm

- L44-L47: two bullets and a follow-up all built "When/Program held N%". Fine once; the next section (L71-L72) repeats the shape. Vary one.
- L159-L163: five sentences in a row open with a subject and a number. The rhetorical question at L165 breaks it; good.

### Tells

- **L53** "MIT's Instrumentation Laboratory did not write a program per mission. It kept two growing programs" is a "not X; Y" pair. It carries real information, so soften rather than cut: "MIT's Instrumentation Laboratory kept two growing programs, one per spacecraft, and released a new revision for each flight."
- **L161** "So we checked against MIT's own records." and "They are the same size:" are fine, but "so we expect the same size, not the same number" plus "They are the same size:" is a setup and reveal. Drop the colon: "They are the same size; ours is 0.97 to 1.37 times his".
- No pseudo-clefts, no "In other words", no "It's worth noting".

### Score

**3 of 5.** A lay reader follows the story, but must re-read L49, L161 and the three P32-P33 paragraphs, and CSI/CDH is never explained.

## Top five changes, in order

1. L161: rewrite the garbled "any similarity that missed differences add" sentence.
2. L111 and L113: split the two longest sentences (55 and 64 words) into one piece of evidence per sentence.
3. L49: "We pair each Apollo 11 file with its counterpart in the program being compared" (active, and no "other program" confusion).
4. L55: lift the 143,000 versus 40,000 contrast and the 110-word Apollo 11 change into their own sentences.
5. Gloss CSI/CDH once at L79, and add the missing bridge at L163 before the wrong-partner test.
