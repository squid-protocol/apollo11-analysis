# Two Spacecraft, One Program: proofread (2026-12-04)

File: `blog/11-two-spacecraft-one-program.md`. One pass. 4 corrections. Checks: `check_quotes.py` 18 verified, 0 failed; `sentence_stats.py` unchanged (162 sentences, mean 15.9, >30 7%, passive 13; grade 8.8); every link target the same as HEAD; no number removed (only "19" added, replacing "nineteen", plus the checklist line's date).

## Corrections made

**Grammar**
- Line 103: "After pairing renamed files, 21 command module files and 26 lunar module files have no counterpart at all." -> "Pairing renamed files leaves 21 command module files and 26 lunar module files with no counterpart at all." (Dangling modifier: the files did not pair themselves. A first try, "Once renamed files are paired", added a passive, so the active form was used.)

**Consistency**
- Line 150: "The last kind is the smallest." -> "The last group is the smallest." (The section introduces "four groups" and says "This group is the biggest"; one keyword throughout.)
- Line 213: "(kind 2 above)" -> "(group 2 above)". Same reason.
- Line 56: "nineteen files" -> "19 files". (The post writes 19, 21, 26 and 41 as numerals elsewhere, e.g. "19 routines" at line 172.)

**Typos, punctuation, slop clusters:** none found. No three-tell clusters; the prose is plain and specific throughout.

## Left alone, for the owner

- Line 66: the quoted comment "SEVEN SETS OF ELEVEN REGISTERS EACH." keeps its own period, then a parenthetical link and a sentence period, so the line reads `EACH." (...).` Correct under logical punctuation; just looks busy.
- Line 83: "every routine only one program has, every renamed routine, and what the instructions say" uses a serial comma where the series mostly does not. Kept: the third item is a different kind of thing, and the comma helps.
- Line 85: "690 pairs (71%) are full twins" opens a sentence with a numeral. House style elsewhere allows it.
- Line 142: "a very slow setting" (the only "very" in the post). Could be "a slower setting"; author's call.
- Lines 216-217: two blank lines before "Where this code came from"; harmless in Markdown.
- "Code lines" is the defined term (line 39, 72), but line 26 says "2,460 lines of code" before the definition. Reads naturally there; left.

## Reader test

1. How much of the two programs is shared? Yes: lines 43-46 (about half of code lines; 81% of links between same-named routines), explained in "How we counted".
2. Why are they so alike? Yes: line 68 (the shared layer from MIT's 1964-67 test programs; Colossus/Sundance ancestry).
3. Where and why do they differ? Yes: the four groups, lines 99-197.
4. How much should I trust the numbers? Mostly: "How we counted" gives the rule table, the chance control and the separate recount. The 81% has no baseline yet (noted in the checklist and EDITOR note), so a reader cannot tell whether 81% is high.
5. How did MIT keep the two programs in step (who carried a shared fix across)? Not answered. The post says "We found no record of why" for STCALL, and the checklist already marks this as unsourced.

## Content notes (flagged, not changed)

- Line 201: "Nine files that a name match misses pair up". The paragraph names two renamed pairs, the star tables, one split file and four rewritten pairs. Whether that is nine depends on counting the split as two; a reader adding up may get eight. Consider saying "nine pairings" or naming the count basis.
- Line 112: "The lunar module's landing programs are the mirror image." Unclear what is mirrored (few shared names in the other direction?); a reader may not follow.
- Line 95: 694 right + 470 different-name pairs = 1,164 matched, but 809 checkable by name implies 115 wrong among those; the 470 thus includes the 115. Consistent, but the sentence pair reads as if 809 and 470 were disjoint. Not changed.
