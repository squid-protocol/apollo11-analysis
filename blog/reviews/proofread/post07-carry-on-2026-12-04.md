# Carry On: proofread (2026-12-04)

File: `blog/12-carry-on.md`. One pass by a fresh reader. 8 corrections. Checks after editing: `check_quotes.py` 19 verified, 0 failed; `sentence_stats.py` unchanged (174 sentences, mean 15.4, max 54); no number or link target lost (compared with `git show HEAD:`).

## Corrections made

**Typos and spelling**
- L134: "when its next turn comes round" -> "comes around" (American usage).

**Grammar**
- L61: "Read through, the answers come down to five." -> "Read through, the code gives five answers." (dangling modifier: it is the code that is read through, not the answers).
- L118: "So when anything overflowed in a pass, the program skips" -> "overflows" (tense slip inside a present-tense description of the code).

**Punctuation**
- L51: added the closing period after the citation "([ASSEMBLY_AND_OPERATION_INFORMATION.agc:990-991](...))" so the sentence ends like the post's other quote-then-citation sentences (L136, L148, L152).

**Consistency**
- L59: "155 code lines long" -> "with 155 lines of code". *Code lines* is defined as a counting term only at L197; the plain phrase avoids using the defined term before its definition.
- L114: "the method page" -> "the methods page" (the post's own Sources and the series call it the methods / "How we measured" page).

**Clarity**
- L146: "gives up in one place and restarts in another ([...:840-842], [:859])" -> "restarts in one place and gives up in another". The citations stay where they were; the prose order now matches them (840-842 is MODABORT, which restarts; 859 gives up, per the header comment and the methods list).
- L175: "The monitor's own header" -> "The jet monitor's own header". The section had not yet introduced any monitor; "jet monitor" is the name the post uses at L197.

**Slop clusters**
- None found. The staged openers ("Eight tries.", "The comments don't give a reason. We read it this way.") are single author moves, not clusters.

**Before publishing**
- Added the proofread line at the top of the list.

## Left alone, for the owner

- L140-142: SERVICER is named ("asks whether SERVICER is running") one sentence before it is explained at L142. Fixing it means reordering two paragraphs; the gap is one sentence.
- L140: "ten through POODOO, two after lighting the lamp, and 22 traps" mixes a spelled number with a numeral in one list, and the post uses both serial-comma styles (L91, L126, L140 with; L148, L197 without). Both are defensible; a series-wide house rule would settle it.
- L191: "provided the crew worked the switches faster than every half-second" reads a little loosely ("more often than once every half-second" is exact) but the meaning is clear.
- L175: "Its author, J. S. Miller in the header," is slightly awkward ("named in the header as J. S. Miller") but clear.
- L239: title call stays with the owner (already on the checklist).

## Reader test

1. *What could the computer do when something went wrong?* Yes: the five answers, L61-67, and the ladder table, L100-110.
2. *Why would the same failure get different answers?* Yes: 1406 before and after ignition, L39-53; 1210 and the timed-task list, L146.
3. *What is an alarm, and what were the famous 1201 and 1202?* Alarm defined at L59. 1201/1202 are placed as restarts (L132) and handed to Program Alarm; a reader of this post alone does not learn what they meant beyond "restart". Acceptable by design (post 6 owns it), but noted.
4. *Did any automatic failure answer shut off the engine?* Yes: L136, L144, L156-171, L220, including the one delayed exception.
5. *How much of the program was written for failure?* Yes: L197 and the fold-out table.

## Content notes (flagged, not changed)

- L51 and L136: the link labels and the anchors differ (":990-991" links to L987-L991; ":437-438" links to L437-L439). Probably deliberate (the anchor gives context), but the series elsewhere tends to match label and anchor.
- L193: "it flew on every lunar module after Apollo 11's and was aboard for five more landings" holds if Luminary 116, 131, 178 and 210 are the programs for Apollos 12, 13, 14 and 15-17; the post says so only implicitly. Worth confirming the mapping on the methods page.
- L197 "about one line in fifteen, roughly 7%" against the fold-out's 6.6-7.4%: consistent.
