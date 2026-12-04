# The People in the Code: proofread (2026-12-04)

File: `blog/10-the-people-in-the-code.md`. One pass over the prose around the viewer. 1 correction. Checks: `check_quotes.py` has nothing to check (no line citations), so I grepped every quoted comment in Luminary 099 and Comanche 055 at b2608ca by hand: all found, exactly as quoted (the Shakespeare passage spans PINBALL lines 228-229; "THESE PROBABLY CAN SHARE MID-COURSE VARIABLES." ends with its own period, so the period inside the quotation mark is correct). `sentence_stats.py` unchanged (45 sentences, mean 13.4); link targets the same as HEAD; no number removed.

## Corrections made

**Consistency (American usage)**
- Line 32: "never closes its bracket." -> "never closes its parenthesis." (The unclosed mark is "(", which American English calls a parenthesis; a bracket is "[".)

**Typos, grammar, punctuation:** none found. The quoted fragments in "Thinking out loud" and "Snark" are deliberate.

## Left alone, for the owner

- **Lines 50-52, possible slop cluster.** "None of this was needed to fly. It survived review and went to the Moon anyway. ... tired, unsure, proud and funny ... Open the listing and the people are still there." Within about 60 words: a staged short opener, a four-adjective list, and a closing moral. The EDITOR note already calls the last line a placeholder, so I did not rewrite it. The EDITOR's alternative (end on "TEMPORARY, I HOPE HOPE HOPE") would also remove the moral.
- Line 46 names "HUGH BLAIR-SMITH WARNS US" and "SORRY." for the first time in the closing list, with no context; a reader meets them cold. Either cut to the items already shown or rely on the viewer.
- Line 22 and line 50 both end on "the code that had to work". Reads as a deliberate echo; left.

## Reader test

1. What kinds of personal touches did the programmers leave? Yes: "Four voices".
2. Who wrote them? Barely: Adler and Eyles (line 20) and Hugh Blair-Smith (line 46, named only inside a quote). Most voices are anonymous "a programmer". The viewer may carry more.
3. How do I see them for myself? Yes: the viewer and "Open the viewer full screen".
4. How did jokes survive in flight code that was reviewed? Asserted ("It survived review ... anyway"), not explained.
5. Did these jokes appear in both spacecraft? Yes: "Shared along with the code".

## Content notes (flagged, not changed)

- Line 30: "The keyboard-and-display code opens with Shakespeare". In `PINBALL_GAME__BUTTONS_AND_LIGHTS.agc` the quotation sits at lines 226-231, after the file's opening material; "opens with" may overstate unless it means the first comment after the header.
- Line 34: "addressed to the astronaut over the display of the landing site": the comment is on `V06N43*` (THE_LUNAR_LANDING.agc:323); whether Noun 43 is "the landing site" display is worth a check against the noun list.
- Line 28, Don Giovanni and line 30, Eliot: already flagged as our readings in the checklist; wording ("probably", "as in") holds.
