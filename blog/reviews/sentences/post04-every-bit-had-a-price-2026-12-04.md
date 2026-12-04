# Every Bit Had a Price: sentence review (2026-12-04)

## Measurements

```
file                                sent  mean  med  >30  >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/15-every-bit-had-a-price.md     120  19.8   18  22%   5%   67    60   9.8   16   3.7   27     2  0.30    0
```

The longest-running post of the three. Mean 19.8 sits at the top of the series band and well above the 14 to 18 target; 22% over 30 words is at the band's ceiling (target under 10%). Two sentences break the 45-word line (lines 86 and 119, 57 and 67 words), and line 119 holds two of the five longest in one paragraph. Abstract nouns (3.7 per 100) and asides (0.30 per sentence) are the highest of the three posts. No stock tells. The weight sits in three paragraphs: 119, 195 and 197.

## Pass 1: vivid or murky

### Best five

1. Line 70: "Nothing in the hardware recorded that they were distances, or that each had to be multiplied by 2 to the power 24 (16,777,216) to become metres. The comment after the `#` is the only place that says so." The pair lands the post's idea: the meaning of a number lived in a comment.
2. Line 84: "At a scale of 2<sup>24</sup> metres, one word would move in steps of 1,024 metres, far too coarse to land with." A number with a consequence a reader can picture.
3. Line 88: "Where nobody tested, the answer was simply wrong." Short line after a long one; it lands.
4. Line 163: "The true answer is 0.5, and the AGC's comes out two steps of its last bit high." Plain, exact, and the reader can check it against the table.
5. Line 180: "The angles it starts from are the gimbal readings, each a single word, so a longer sine could not have recovered digits the input never had." A whole argument in one breath, with a concrete subject.

### Murkiest ten

1. **Line 62.** "Turning a fraction into metres was the job of the programmers at MIT's Instrumentation Laboratory, done in advance and by hand, and recorded in one place, a comment beside the code:"
   Rewrite: "The programmers at MIT's Instrumentation Laboratory turned each fraction into metres in advance, by hand, and recorded the choice in one place, a comment beside the code:"
   Reason: the actors were buried behind a gerund subject and a passive.

2. **Line 86.** "The programmers wrote scales in other ways too, and in places they tracked the power of two line by line, one figure for an Earth orbit and one for a lunar orbit, as in `E:(-29+NR) M:(-27+NR)` (TIME_OF_FREE_FALL.agc, line 189), so the real number of scale notes is well above 194."
   Rewrite: "The programmers wrote scales in other ways too. In places they tracked the power of two line by line, one figure for an Earth orbit and one for a lunar orbit, as in `E:(-29+NR) M:(-27+NR)` (TIME_OF_FREE_FALL.agc, line 189). So the real number of scale notes is well above 194."
   Reason: 57 words, three ideas; the conclusion was hidden behind a code fragment and a citation.

3. **Line 88.** "Multiply a quantity scaled at 2<sup>3</sup> by another scaled at 2<sup>3</sup> and the product is scaled at 2<sup>6</sup>; the programmer tracked that by hand and shifted the result back to where the next line expected it."
   Rewrite: break at the semicolon: "...is scaled at 2<sup>6</sup>. The programmer tracked that by hand and shifted the result back to where the next line expected it."
   Reason: the worked rule and the human labour are two beats; give each its own sentence.

4. **Line 119.** "The conic routines, which work out the simple curved path a spacecraft follows under one body's pull, say that a single program serves both: "ONLY ONE SET OF CODING IS USED, ...""
   Rewrite: "The conic routines work out the simple curved path a spacecraft follows under one body's pull. Their header says one program serves both the Earth and the Moon: "ONLY ONE SET OF CODING IS USED, ..." (link unchanged)."
   Reason: 67 words; the definition and the quote compete, and "both" has no clear pair (the previous sentence names "the Earth scale" and "the Moon").

5. **Line 119.** "The same header says the scales "WERE CHOSEN SO THAT ALL FEASIBLE TRAJEC- / TORIES COULD BE HANDLED" (lines 59-61), and the Kepler routine, which predicts where a spacecraft will be after a given time, is the one that warns of a meaningless answer outside them."
   Rewrite: "The same header says the scales "WERE CHOSEN SO THAT ALL FEASIBLE TRAJEC- / TORIES COULD BE HANDLED" (lines 59-61). Outside them, the Kepler routine, which predicts where a spacecraft will be after a given time, warns that its answer is meaningless."
   Reason: "is the one that warns of" is a pseudo-cleft; "them" sat 40 words from "scales".

6. **Line 123.** "The interpreter, the program inside the computer that ran most of the navigation maths, kept an overflow indicator, OVFIND, set whenever one of its results overflowed and left set until something tested it (INTERPRETER.agc, line 784)."
   Rewrite: "The interpreter, the program inside the computer that ran most of the navigation maths, kept an overflow indicator called OVFIND. Any overflow in its results set it, and it stayed set until something tested it (link unchanged)."
   Reason: two participles ("set ... and left set") read as verbs on a first pass.

7. **Line 125.** "The Sun and Moon routine, though, needs the time from midnight on the 1 July before launch, and a launch late in the year would put that months away."
   Rewrite: "The Sun and Moon routine, though, counts time from midnight on the 1 July before launch, and for a launch late in the year that midnight lay months back."
   Reason: "that" could mean the time, the midnight or the launch.

8. **Line 129.** "In the lunar module, the autopilot turned the angles of the gimbals (the rings that hold the guidance platform) into sines and cosines, in a routine whose header says it runs "4 TIMES A SECOND" (T4RUPT_PROGRAM.agc, line 1307)."
   Rewrite: "In the lunar module, the autopilot turned the angles of the gimbals, the rings that hold the guidance platform, into sines and cosines. Its routine's header says it runs "4 TIMES A SECOND" (link unchanged)."
   Reason: the striking rate came last, after a bracket and a relative clause.

9. **Line 191.** "In lunar orbit the small extra tug comes mostly from the Moon not being a perfect sphere; between the Earth and the Moon the integration also adds the pull of the other body and the Sun."
   Rewrite: "In lunar orbit the small extra tug comes mostly from the Moon not being a perfect sphere. Between the Earth and the Moon, the integration also adds the Sun's pull and that of whichever body is not at the centre."
   Reason: "the other body" makes a lay reader stop and work out which one.

10. **Line 197.** "A routine called LSPOS works out the directions to both from short formulas, "THE SIMPLIFIED POSITION VECTOR OF THE MOON" in its header's words (...), with constants it calls "FUDGE FACTORS TO MINIMIZE THE DEVIATION" (lines 59-61) and a reminder that "ALL CONSTANTS ARE UPDATED BY YEAR." (line 82)."
    Rewrite: "A routine called LSPOS works out the directions to both from short formulas, "THE SIMPLIFIED POSITION VECTOR OF THE MOON" in its header's words (link). Its constants are "FUDGE FACTORS TO MINIMIZE THE DEVIATION" (lines 59-61), and its header reminds the reader that "ALL CONSTANTS ARE UPDATED BY YEAR." (line 82)."
    Reason: 55 words, three quotes in one chain; each 1969 phrase deserves its own landing.

### Missed awe

1. **Line 125**, "a range of about 1,400 years", arrives after a quote and a citation as an afterthought. End the paragraph on it as its own sentence: "Three words cover about 1,400 years." The contrast with 31 days for two words then does the work.
2. **Line 197**: the Moon's position was recomputed from formulas tuned each year, and the key fact ("ALL CONSTANTS ARE UPDATED BY YEAR.") is the last of three quotes in one sentence. With the split above it closes the section.
3. **Line 176**: "above about 88.6 degrees the doubled answer would no longer fit in the word" sits mid-sentence after "near 88 degrees". Split it out: "Above about 88.6 degrees the doubled answer would no longer fit in the word." The next sentence ("The routine expects that overflow") then reads as the payoff.

### Score

**4/5.** Almost every paragraph gives the reader a number with a scale (1,024 m steps, 6 cm, 18 km of drift, 1,400 years); the murk is concentrated in three overloaded citation paragraphs (119, 195, 197).

## Pass 2: clarity and sentence quality

### Long sentences

- **Lines 86, 88, 119 (two), 123, 129, 191, 197**: split as in Murky 2, 3, 4, 5, 6, 8, 9, 10. The 1969 quote inside line 119 stays whole.
- **Line 180 (41).** Split after the first quote: "Its routine QUICTRIG is "INTENDED FOR GUIDANCE CYCLE USE WHERE TIME IS CRITICAL". It calls the three-term routine, then halves each answer and stores it as a two-word number, "SCALE DOWN TO MATCH INTERPRETER OUTPUTS" (link)."
- **Line 185 (39).** Inside the "Other recipes" fold. Split at the semicolon: "...placed right after the call (lines 1007-1039). The double-precision sine uses it, and A Computer Inside the Computer opens on another of its callers."
- **Line 195 (54).** Rewrite: "Before each step the integration checks the difference. It starts over from a fresh ellipse if the position or velocity difference is three-quarters of the way to overflowing its scale, or if the position difference reaches one per cent of the distance to the centre of the Earth or Moon (link)." This also fixes "checks it", where "it" could be the step.

### Stumbles

- **"Kepler" means two things.** Line 123 "Kepler tests it" and line 191 "Kepler can work that out directly" use the routine's name bare; a lay reader hears the astronomer. Write "the Kepler routine" at line 123 and line 191 (the post already does at line 119).
- **Line 180, "The slower routine it replaced"**: no slower routine has been named. The reader has to guess whether it is the interpreter's double-precision sine from line 178. Name it in the sentence (the author knows which routine; this review does not assert one).
- **Line 70 to 119 bridge**: line 70 quotes "another routine's header" for MEANINGLESS; line 119 reveals that routine is Kepler without pointing back. Adding "the warning quoted at the top" at line 119 would close the loop.
- **Line 76**: one's complement and its two zeros never return in the post. It is a fact the reader must hold for nothing. Not a sentence fix; flag for the owner.
- **Line 150**: "That is a polynomial" follows a long verbal recipe; the formula then uses C1, C3, C5 while the code shows C1/2, C3/2, C5/2. The next sentence explains the halving, so it resolves, but only after a beat of confusion. Moving "so the programmers stored half of every constant" one sentence earlier is an option.
- **Line 176, "In exact arithmetic its three terms beat four textbook ones."** "its" points at Hastings's book (the nearest noun). Write "the AGC's three terms".

### Rhythm

- **Lines 119, 123:** five sentences in a row of 30 to 67 words with the same shape (subject, aside, quote, citation). The short "Mu is the strength of the central body's gravity." is the only rest. The splits above fix this.
- **Lines 191 to 197:** each paragraph opens with a framing sentence of the "X shows/only works" kind ("Following an orbit over hours shows another trick." 191; "On a fixed-point machine a small number can live at a small scale." 193; "That only works while the difference stays small." 195). Fine individually; line 125 "Time shows where 28 bits ran out." makes three of the same shape. Change one, e.g. 191: "A spacecraft coasting around the Moon follows almost exactly..." and cut the opener.
- Paragraph openings vary well elsewhere.

### Tells

- **Line 203**: "Precision is not a property of the mathematics. It is a budget you spend..." is a "not X, it's Y" closer and a lesson at the end of the post. The Before-publishing list marks it as the owner's key sentence, so it stays unless the owner chooses otherwise; noted here only so the choice is a conscious one.
- **Line 152**: "Here is the sine of 30 degrees, one step at a time, with every number cut to the 14 bits a word could hold." A mild "Here is" setup into a table. Acceptable; could read "The table works out the sine of 30 degrees..."
- **Line 119**: "is the one that warns" (pseudo-cleft), fixed in Murky 5.
- No colon setups of the "Here's the thing:" kind, no "In other words", no "It's worth noting".

### Score

**3/5.** The ideas are laid out in a sound order and most terms are defined on first use, but the mean of 19.8 words, 22% over 30 and three 54-to-67-word citation chains make a lay reader re-read the scale and orbit sections.

## Top five changes, in order

1. Split the two line-119 sentences (67 and 45 words) into four; name "the Earth and the Moon" for "both".
2. Split line 197 (LSPOS) into three sentences and end the section on "ALL CONSTANTS ARE UPDATED BY YEAR."
3. Split line 195 and replace "checks it" with "checks the difference".
4. Say "the Kepler routine" at lines 123 and 191, and name the "slower routine" at line 180.
5. Split line 86 into three sentences and line 125's "1,400 years" into its own closing sentence.
