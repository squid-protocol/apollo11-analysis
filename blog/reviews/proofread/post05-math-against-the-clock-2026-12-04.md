# Math Against the Clock: proofread (2026-12-04)

One pass, by a reader who did not draft or edit the post. Line numbers are the edited file's. Checks: `check_quotes.py` 21 verified, 0 failed; numbers and link targets unchanged (only the new checklist line adds numbers); `sentence_stats.py` identical before and after.

## Corrections made

Typos: none.

Grammar
- 198: "every piece of work gets a fixed slot in a fixed cycle, and runs in order" -> "... in a fixed cycle and runs in order" (no comma between the two verbs of one subject).

Punctuation
- 146: "In the lunar module's program a search for every call of LAMBERT" -> "In the lunar module's program, a search ..." (without the comma, "program a search" misreads at first).
- 166: "and if not it sets a switch" -> "and if not, it sets a switch".

Consistency
- 198: "who designed the AGC's Executive at MIT" -> "who designed the Apollo Guidance Computer's Executive at MIT". This is the post's only prose use of "AGC" and it was never expanded (the code quote at 76 also uses it, which the reader now has the key for).

Clarity: none needed.

Slop clusters: none found. 200 says "mixed the two" and then "mixing the two" two sentences apart; a single repetition, left.

## Left alone, for the owner

- Table at 92: "How long to travel this far round the orbit?" Americans write "around". It sits in a table, which the brief puts off limits; one-word change if the owner wants it.
- Decimal style: the code's prices are written ".205 seconds", ".061 s" (71, 82, table), while emulator output is "0.28 seconds" (176). The leading-dot form echoes the comments; the mix may look inconsistent to a reader. Owner's choice.
- Numerals vs words for seconds: "two-second beat", "4-second cycle", "about 8 seconds in". Left as the series has it.
- 108: the paragraph moves from past ("gave each one a priority") to present ("When a new job arrives, the Executive compares"). The present describes what the code does; readable as is.

## Reader test

1. What do alarms 1201 and 1202 mean? Answered, 180-182 (no VAC area; no core set; more work waiting than room).
2. How can a calculation that needs 4.3 seconds fit a two-second beat? Answered, 82, 129-142 and 162-164 (slices, caps, five tries with the beat on).
3. How did the computer decide what to run first? Answered, 104-125 (tasks vs jobs, priorities, the cooperative NEWJOB check).
4. What did a restart keep and what did it lose? Answered, 188-194.
5. Why did the overload happen on Apollo 11 in particular? Not here, by design: linked to Program Alarm (184). A reader who reads only this post leaves knowing the mechanism, not the cause.

Smaller gaps a lay reader may trip on: "one module of the rope memory had to be remade" (164) uses "rope memory" with no gloss in this post; "Luminary 1B" (164, in a quote and the sentence around it) is not explained; "MIT" is not expanded (standard).

## Content notes

- Arithmetic checks: .105 + 20 x .205 + .069 = 4.274 s ("about 4.3"); with five tries 1.199 s ("about 1.2"); Kepler .061 + 20 x .083 + .065 = 1.786 s ("about 1.8"). Consistent.
- 80: the Lambert caption says "lines 192-193" but the link targets L191-L193; the Kepler sentence at 86 says "lines 95-96" and links L94-L96. Probably deliberate (the link shows one line of context), but readers who click will see an extra line. Not changed (links).
- 71 says Twenty tries "would take more than four seconds of computing" and 82 says "about 4.3": consistent, since setup and finish are added at 82.
