# The People in the Code: sentence review (2027-01-01)

Draft at cf58b3d. Lines marked D are in `blog/10-the-people-in-the-code.md`; lines marked V are in `viewer-text.txt`.

## Measurements

| Text | Sentences | Mean words | Over 30 | Max | Grade | Abstract nouns /100 |
|---|---|---|---|---|---|---|
| Draft | 7 | 15.1 | 14% (one) | 37 | 7.8 | 2.8 |
| Viewer intro + method | 4 | 13.8 | 0% | 17 | 8.7 | **9.1** |
| 54 blurbs | 94 | 13.7 | 4% | 35 | 7.7 | 3.0 |

The method note has three times the abstract nouns of the rest.

## Pass 1: vivid or murky

### Best five (protect)

1. V5: "The software that landed on the Moon was written by people, and they left themselves in it." The point comes last.
2. V199, egg 63: "...and tell the crew how to fix it: flip the switch back and forth. Slowly." One word lands the joke.
3. V22, egg 9: "Twenty-one lines later it sees the caller out like a shopkeeper." A distance and a picture.
4. V195, egg 62: "A variable that moved house, and a note left behind so the next person knows where it used to live." No jargon.
5. V177, egg 58: "The question gets two question marks." Short and dry.

### Murkiest eight

1. **V8, method:** "Claude organized the comments into the four groups, then searched the code for unique name assignments." Every label is unique, and it reads as if all the comments were sorted, when 34 were chosen.
   → "Claude picked 34 comments, searched the code for odd names and found 20, and sorted all 54 into four groups."
2. **V8, method:** "A script then validated the placement of each extraction against the source."
   → "A script then checked each one's file and line against the source."
3. **V91, egg 34:** "AVETOMID, the routine that hands over from a burn to coasting, branches on it (BON MOONTHIS). In Luminary MOONTHIS EQUALS LMOONFLG; in Comanche it is CMOONFLG." Six code names and no joke.
   → End at "...from a burn to coasting, checks it." Cut the rest.
4. **V34, egg 20:** "In Comanche the 1201 and 1202 alarms come here. In Luminary they go to its twin, BAILOUT1, lower in the same file."
   → "In the command module's program the 1201 and 1202 alarms come here; in the lunar module's they go to its twin, BAILOUT1."
5. **V59, egg 26:** "Comanche keeps it in one calibration file; Luminary has that material in two." Filing detail. → Cut it.
6. **V64, egg 27:** "An entry into WAITLIST, the timed-task scheduler: a quick 'do this in a moment'." The quote marks look like 1969 text and are not.
   → "A shortcut into WAITLIST, the timed-task scheduler. It saves one word of memory." (The file's header says "SAVING A WORD".)
7. **V87, egg 33:** "The command module's engine-gimbal stroke test is entered at HACK, with HACKWLST next door." "Stroke test" is unexplained.
   → "HACK shakes the command module's engine on its gimbals, to test how the spacecraft bends. HACKWLST is next door." (The header says the waveform is "DESIGNED TO EXCITE BENDING"; expert to confirm.)
8. **V203, egg 10:** "Comments addressed straight to the astronaut. This one sits on the display of the landing site: noun 43, position." Plural for one comment, then an unexplained number.
   → "A comment addressed straight to the astronaut, on the line that displays where the lander came down."

### Missed awe

1. **Egg 11 (V207) leaves out its best line.** The excerpt runs on to line 255: "PROCEED	SEE IF HE'S LYING". Replace the blurb's second sentence with "If the astronaut says it's done, the code checks: 'SEE IF HE'S LYING'."
2. **Egg 30, PITFALL (V79).** "Which you would rather not fall into on the way down" guesses at a joke the source makes itself: the banner nine lines above the label reads "REDESIGNATOR TRAP". → "This code catches the commander's clicks to move the landing point. The heading above it reads 'REDESIGNATOR TRAP'."
3. **Egg 35, MOONGON (V95).** Its twin, EARTHGON, is nine lines below. → "A label in the orbit-parameter display, R30. Its twin, nine lines down, is EARTHGON."

### Score: 4 of 5

Most blurbs give one fact and stop. The weak ones say where code is filed.

## Pass 2: clarity and structure

### Long sentences

Only D48 was flagged, because the script adds the link title to it. Keep. No blurb is over 35 words.

### Stumbles

- **D29: "No comment went into the rope".** With the essay gone, "rope" is undefined on this page, and so is "listings". Smallest fix: "No comment went into the computer's rope memory, but the comments stayed in the printed listings, release after release, so each one has a flight record."
- **D31-43, table.** Four rows are not among the 54 eggs: "NO ROOM IN THE INN", "KLUMPP SAYS...", "MANIC RR CDUS" and "DOES ANYONE SEE ANY NEED...". "MANIC RR CDUS" can't be understood without help; cut that row, or gloss it in three words.
- **D34:** the quotation stops at "LET:S SEE YOU DO", mid-sentence. Finish it with "BETTER", which is on the next line of the listing, or add an ellipsis.
- **Luminary and Comanche** appear in eggs 16, 20, 26, 34 and 60 as if known. Use "the lunar module's program" and "the command module's program" inside blurbs.

### Rhythm and tells

- Eggs 8 and 9 (V18, V22) tell the same joke twice in a row. Cut egg 8's second sentence and let egg 9 deliver the goodbye. No tells worth a change.

### Contradictions and unsupported claims (flag only)

- V5 says "landed on the Moon", but the viewer covers both programs, and eggs 15, 18 and 33 come only from the command module's, which stayed in orbit. "Flew to the Moon" fixes it in one word.
- D27, "How long a joke flew", sits above "No comment went into the rope". Use "lasted".
- V83, egg 32: "like a tennis rally" is a guess stated as fact.
- V95, egg 35: "Readers disagree" has no source.
- V54, egg 25: the blurb says "mark displays"; the highlighted comment says "CLEAN OUT EXTENDED VERBS". For the expert.
- V59, egg 26: the excerpt shows no wait loop. For the expert.

### Score: 4 of 5

A newcomer would stop only at the method note and the "rope" sentence.

## Top five changes, in order

1. **Method note (V8):** replace "unique name assignments" and "validated the placement of each extraction" with the plain rewrites above, and say 34 comments were picked.
2. **Egg 11 (V207):** bring in "SEE IF HE'S LYING".
3. **D27-29:** gloss "rope" and "listings" in three added words, and change "flew" to "lasted" in the heading.
4. **Eggs 30 and 35 (V79, V95):** replace the guesses with "REDESIGNATOR TRAP" and EARTHGON.
5. **Eggs 34, 20 and 26 (V91, V34, V59):** cut the filing detail, and name the spacecraft instead of Luminary and Comanche.
