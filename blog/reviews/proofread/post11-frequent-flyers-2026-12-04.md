# Frequent Flyers: proofread (2026-12-04)

File: `blog/07-frequent-flyers.md`. One pass. 5 corrections. Checks: `check_quotes.py` 3 verified, 0 failed; `sentence_stats.py` unchanged (158 sentences, mean 17.4, >30 9%, passive 14); every link target the same as HEAD; no number removed (only "16" twice, replacing "sixteen", plus the checklist line's date).

## Corrections made

**Grammar**
- Line 165: "AGC-Bench (Raj, 2026), which checks whether its test routines appear word for word in the Apollo 11 programs." -> "AGC-Bench (Raj, 2026) checks whether its test routines appear word for word in the Apollo 11 programs." (Sentence fragment, probably left by the sentence pass's split.)
- Line 105: "Only 24 routines in the Apollo 15-17 lunar module (213 lines) and 56 in its command module (669 lines)" -> "... and 56 in the command module (669 lines)". ("its" pointed at the lunar module, which has no command module.)
- Line 127: "(13% of all the program's code lines)" -> "(13% of each program's code lines)". (The item is about both programs; "the program's" had no single referent.)

**Consistency**
- Line 32: "It went to the Moon sixteen times" -> "16 times"; line 173: "flew sixteen times too" -> "flew 16 times too". (The trips section writes "16 trips" and "That is 16 trips".)
- Line 173: link text "[the people in the code]" -> "[The People in the Code]", the post's title, as the other cross-links in the series give titles.

**Typos, punctuation, slop clusters:** none found.

## Left alone, for the owner

- **CSI/CDH is never expanded** (lines 79, 111, 113, 115). The brief counts this as an error. I tried "(coelliptic sequence initiation, constant delta height)" at line 79, but it pushed a sentence past 30 words (the stats got worse) and adds jargon a lay reader gains little from; Luminary 099 also uses both "CONSTANT DELTA HEIGHT" and "CONSTANT DELTA ALTITUDE". Reverted. Owner: expand once, or call them "two rendezvous programs" and keep the acronyms only in the quote.
- Line 115: "As a shortcut might, the file matches ..." is an elliptical comparison (might what?). Readable; "As a shortcut would predict" is not quite right either. Author's call.
- Line 113: "that part is our evidence" probably means "that part rests on our evidence".
- Line 123: "Apollo 10 through 17" vs "Apollo 10 to 17" elsewhere. Minor.
- Line 128: the "8 trips" item bolds the whole lead ("**8 trips: 12% of the code.**") while the other items bold only the label.
- Line 55: "Most of that code was replaced before Apollo 9" sits after a count that runs "through Sundance for Apollo 9". Probably means "before the Apollo 9 release"; flagged for a reread.

## Reader test

1. How much of Apollo 11's code had flown before? Yes: lines 44-45 and the "Before Apollo 11" section (91%, 93%).
2. How much flew again afterward? Yes: line 47 and the table at line 85.
3. What was new for Apollo 11? Yes: lines 76-79.
4. Did code move between the two spacecraft? Yes: "Code that changed spacecraft" (P32-P33, with the dates and the shortcut alternative).
5. Why was so much reused, and how did MIT manage the reuse day to day? Partly: "Recycling was the plan" gives Rankin's release counts and the quote, but nothing on how a change travelled between the two lines. Also, "CSI/CDH" and "J missions" are the only jargon a newcomer would stop on; J missions is defined at line 103.

## Content notes (flagged, not changed)

- Line 161: the Sundance reconstruction is said to be a hollow dot because of its 0.58 Rankin ratio ("which is why its 77% is a hollow dot"); line 72 says the hollow dot marks an unconfirmed reconstruction. Two different reasons for the same mark; worth making them agree.
- Line 165 still cites AGC-Bench with an unverified URL (already on the checklist).
