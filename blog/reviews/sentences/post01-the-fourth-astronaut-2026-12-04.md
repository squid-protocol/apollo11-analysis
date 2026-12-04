# The Fourth Astronaut: sentence review (2026-12-04)

Source: `blog/06-the-fourth-astronaut.md`. Brief: `blog/reviews/sentence-reviewer.md`. Line numbers are .md lines. Tables, SVG text, code blocks, comments and the tail are not reviewed.

## Measurements

| sent | mean | med | >30 | >40 | max | ease | grade | pass | nom% | hedg | th/it | par/s | tell |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 198 | 17.1 | 15 | 13% | 2% | 47 | 68 | 8.0 | 23 | 1.7 | 30 | 3 | 0.42 | 0 |

What stands out: length and grade are inside the series benchmark, but 13% over 30 words is above the 10% target, and two sentences reach 47 (L33, L486). The real drag is asides: 0.42 per sentence, the highest of the three posts reviewed today. Inline citations, parentheses and footnote-style source notes (L22, L261, L434) interrupt the story most in sections 6 and 7. Thirty hedges is high for a post this concrete; several are "about" before a number, which is fine, but L26 hedges the opening punchline.

## Pass 1: vivid or murky

### Best five

1. L26 "That one picture of a rocket is almost three times the size of the programs that flew Apollo 11's spacecraft to the Moon and back." A number with a comparison anyone can hold.
2. L231 "Each bit was decided by a wire: thread a sense wire *through* a small magnetic ring and that bit reads 1; route it *around* the ring and it reads 0." The reader can see the bit being made.
3. L130 "We can read their work because people typed it back in." Short, human, and it lands after a long paragraph.
4. L507 "POOH is the idle program. The rest of the way down belongs to the parachutes." A concrete handover at the end of the flight.
5. L455 "Standing by all along is P37, the command module's way home from anywhere on the trip" A program as a lifeboat, with no adjective doing the work.

### Murkiest ten

1. **L24** "When that is the code your life depends on, does programming become an act of engineering, or an act of faith?"
   Rewrite: "If your life depended on that code, would its programming be engineering, or faith?"
   Reason: "that is the code" and "an act of" twice make the reader work before the question arrives.
2. **L26** "The crew of Apollo 11 did, depending on which emoji you mean."
   Rewrite: "The crew of Apollo 11 did, if you count the emoji's picture."
   Reason: the hedge drains the answer to the opening question; the footnote already carries the caveat.
3. **L118** "They were among the first computers built from integrated circuits, chosen while such chips were still new."
   Rewrite: "They were among the first computers built from integrated circuits, at a time when such chips were still new."
   Reason: "chosen" dangles; it could attach to the computers or the chips.
4. **L261** "(The date is written on the printed listing; Virtual AGC records it in a note at the top of each file.) That is the date of the printout, not of the rope, which had to be woven long before."
   Rewrite: move the parenthesis to a footnote; then "The rope itself had been woven long before."
   Reason: the aside breaks the moment of the 14 July stamp, and "not of the rope" repeats L257.
5. **L438** "While they coasted with the Saturn's third stage still attached, the crew could have steered the rocket by hand, through the command module computer."
   Rewrite: "While the spacecraft coasted with the Saturn's third stage still attached, the crew could have steered the rocket by hand through the command module computer."
   Reason: "they" has no clear owner (the crew, the Saturn and the AGC are all in play).
6. **L457** "Its answer was handed to the big engine's program, P40, or the thrusters' program, P41."
   Rewrite: "P37 handed its answer to the big engine's program, P40, or the thrusters' program, P41."
   Reason: "Its" points back to a header in a code span; the passive hides P37.
7. **L463** "On the way down the landing radar measured the real height above the surface, and the computer blended its readings into its own estimate."
   Rewrite: "On the way down the landing radar measured the real height above the surface, and the computer blended the radar's readings into its own estimate."
   Reason: two "its" in five words point at two different machines.
8. **L465** "Collins, alone in orbit, is on radio relay; his computer's searches for *Eagle* through the sextant (P22) begin on the next pass."
   Rewrite: "Collins, alone in orbit, is on radio relay. On the next pass, his computer starts searching for *Eagle* through the sextant (P22)."
   Reason: a possessive noun phrase ("his computer's searches") does the verb's job; the semicolon joins two scenes.
9. **L471** "From then on, other parts of the program ask that flag."
   Rewrite: "From then on, other parts of the program check SURFFLAG."
   Reason: two flags were named four lines up; "that flag" could be either.
10. **L482** "Sitting on the Moon, there is no engine burning and nothing to count, so it skips what its authors called the "MASS MESS"."
    Rewrite: "On the Moon no engine is burning and there is nothing to count, so the routine skips what its authors called the "MASS MESS"."
    Reason: dangling modifier (nothing in the sentence is "sitting"), and "it" is vague.

### Missed awe

- **L486, last sentence.** "Had *Eagle* not reached a proper orbit, the active versions were how *Columbia* could go and fetch it." This is the most human fact in section 7 and it sits behind 47 words of program numbers. Lead the paragraph's second half with it, then give P32 to P35 and P72 to P75 as the how.
- **L257.** The weavers came "from the local textile industry and the Waltham Watch Company", and the program had to be done "months before a scheduled mission". Both are buried after a quotation and a citation. Give the textile and watch workers their own sentence, and let "Machines pointed them to the next ring." follow it.
- **L257, last sentence.** "nothing in flight, not even a power cut, could corrupt the programs" hides behind "which also meant that". Make it its own sentence: "Nothing in flight, not even a power cut, could corrupt the programs."

### Score

**4 / 5.** The emoji opening, the rope weave and the flight's last handover put real objects in front of the reader; section 7 slips into program-number lists that tell more than they show.

## Pass 2: clarity and sentence quality

### Long sentences (over 35 words)

- **L33** (47, footnote). Split: "Other versions of the same rocket are smaller. The flat (2D) picture at the same size is 36,067 bytes, about half the program memory. The small rocket built into the Noto Color Emoji font (version 2.047, as installed on Ubuntu 24.04) is 3,273 bytes."
- **L118** (42). "The logic used one kind of chip over and over, about 2,800 of them. Each was a sliver of silicon holding two three-input NOR gates, sealed in a flat package with ten leads (R-700 Vol. III, pp. 12-13 and Table 2-I)."
- **L176** (36). "In the command module, the AGC sat in the lower equipment bay, near the navigator's station. One DSKY was on the main control panel and a second in the lower bay (Tomayko, pp. 34 and 53)."
- **L180** (39). "It was the brain of the primary guidance, navigation and control system. The rest of that system was the inertial platform that kept track of which way was which, the sextant and telescope or the radars, and the electronics that tied them to the computer."
- **L265** (37). "Pinball is the second-largest of Luminary 099's 89 source files, each one section of the printed listing. It has 2,460 lines of code, not counting blank lines and comments, plus a noun table of 589 more." Fixes the "It" that could mean the joke or the program.
- **L271** (38). "Verb 16 is "monitor decimal", which updates the display about once a second. Noun 68 is "slant range to landing site", shown with time to go in the braking phase and the difference between the radar's altitude and the computer's."
- **L307** (40). "In the command module, verb 46 is "ESTABLISH G+C CONTROL" (Comanche 055's verb list, ASSEMBLY_AND_OPERATION_INFORMATION.agc:202). With the right settings it could even hand the Saturn rocket's steering to the crew (see the flight, below)."
- **L323** (38). Keep. The three-part list reads as one breath and the colon leads straight into the table.
- **L457** (36). "Houston called P37 "a Return-to-Earth program in the computer for use in an abort situation" and kept sending it fresh numbers. On day 2 Collins briefly called it up (Apollo Flight Journal, day 1; day 2)."
- **L486** (47). "Its computer carried the rendezvous programs in two versions. P32 to P35 are for when it is the active vehicle, chasing the other craft. P72 to P75 are for when it is the passive one, working out *Eagle*'s burns so Collins could check them (P34-P35,_P74-P75.agc:127-131)." Also: "Its computer" follows "The command module tracks it (P20)", where "it" is the lunar module; say "The command module's computer".

### Stumbles

- **L97** "no files, no disk and no text": "no text" is unclear (no text display? no text files?). Cut it or say which.
- **L98 and L100**: two bullets carry two parentheses and a link each. Move the percentages (35%, 43%) into the linked post and keep "About a third of the code was written in a compact made-up language for vector math".
- **L180** "Nor was the AGC a lone box." "Nor" needs a negative before it; L178 is positive. Use "The AGC was not a lone box." or drop to "It was the brain of...".
- **L259**: "ordinary magnetic core, rings that could be flipped either way, and that kept their state" changes grammar mid-list. "rings that could be flipped either way and that kept their state with the power off."
- **L425 to L434**: the reader goes from the video to a paragraph of table numbers, range zero and GMT arithmetic. Move L434 to a footnote and keep one line: "Times are mission elapsed time (MET), counted from launch, and US Eastern time."
- **L494** "(Its P63 and P64 are entry programs; in the lunar module the same numbers are the landing's braking and approach phases.)" Useful, but it lands between two steering facts. Put it after "P61 to P67." as its own sentence, without brackets.
- **L486** "The command module tracks it (P20). Its computer carried..." "it" and "Its" refer to different spacecraft in consecutive sentences.

### Rhythm

- Section 7, items 3 to 5 (L455, L459, L461) all open "The command module computer..." / "The command module..." after the bold header. Vary one: start item 4 with "Behind the Moon, out of radio contact with Earth, the command module computer runs P40".
- L24: three questions in a row (one statement, then two questions). Two questions are enough; the engineering-or-faith question can go if L128 also goes (see Tells).

### Tells

- **"In plain words:"** three times (L438, L471, L494). A cousin of "In other words". Cut the frame each time and let the plain sentence stand.
- **L128** "So, engineering or faith? Her team's answer was engineering:" colon setup and a callback the reader did not need. Rewrite: "Her team planned for every failure they could imagine, and tested until the plan held."
- **L482** "Comments like this are the best part of reading the source: written for the colleague at the next desk, not for history." Colon setup plus "not X". The EDITOR note already questions it. Cut, or: "Comments like this were written for the colleague at the next desk."
- **L261** "That is the date of the printout, not of the rope" ("not X" construction; see Murkiest 4).
- **L275** "A real exchange, just before an engine burn: five seconds before ignition, the computer flashes V99." Colon setup. "Five seconds before an engine burn, the computer flashes V99."
- **L494 and L510**: "At the end it lets go." then "the fourth astronaut's last act was to let go." The closer works once. Cut "At the end it lets go." so L510 lands fresh.
- **L512** "the trick that made it fit: a third of the code was written for a computer that didn't exist." Colon setup, but a strong teaser; acceptable as the one allowed.

### Score

**3 / 5.** Most sentences are short and plain, but pronouns that switch spacecraft, inline citations and three "In plain words" frames make sections 6 and 7 harder going than the rest.

## Top five changes, in order

1. Cut the three "In plain words:" frames (L438, L471, L494) and the duplicate "At the end it lets go." (L494).
2. Fix the pronoun stumbles: L457 "Its answer", L471 "that flag", L482 "Sitting on the Moon", L486 "it"/"Its" across two spacecraft, L265 "It".
3. Split the four longest sentences (L486, L33, L118, L307).
4. Remove the colon setups and "not X" lines at L128, L261, L275 and L482.
5. Bring the buried facts forward: *Columbia* could fetch *Eagle* (L486), the watch and textile workers (L257), "not even a power cut" (L257); drop the hedge in L26.
