# Series framing, round 2: the general reader (2026-12-05)

Persona: same nurse as round 1, in my 40s, never programmed, phone reader. Read `blog/proof/00` to `15`, then `16`, at 54d45a3 (branch integrate-2026-12-03). Skipped 01s, methods, editor notes and "Before publishing" lists.

## 1. Post by post

| # | Opens with | What it's about (my words) | Last line before the footer | Answered? | Now | Round 1 |
|---|---|---|---|---|---|---|
| 00 | "This series started as a teardown." | What can Apollo's code teach about working when the machine says no? | (ends on the contents list) | n/a, it's the map | Map | new |
| 01 | "Each of Apollo 11's two guidance computers held its programs in 72 KB of memory…" | How much of the flying was it trusted with? | "Part 3 comes back to how much of the flying it was trusted with…" | No, it puts it off | Mixed | Mixed |
| 02 | "DELTIME is a short routine in the lunar module's flight program." | How do you do vector math on a machine that can't? | "That is why DELTIME changes language four times in 31 lines." | Yes | Mixed | List |
| 03 | "Here is a travel hack for the truly broke." | How did all that changing data fit in 2,048 words? | "…that ledger is how everything that changed in flight fit in 2,048 words." | Yes | Mixed | Mixed |
| 04 | "Type the distance to the Moon into a laptop…" | How do you fly with no movable decimal point? | "Scaling by hand is a lost art." | Yes | Mixed | List |
| 05 | "The routine that aims the lunar module's burns… carries a stopwatch in its header." | How does a four-second sum fit a two-second beat? | "They also decided, years in advance, which work a restart would drop." | Yes | Mixed | Mixed |
| 06 | "'Program Alarm,' Neil Armstrong said, flatly." | Why five alarms, and why keep flying? | "It kept flying." | Yes | Story | Story |
| 07 | "Eight tries." | What was the computer told to do when things broke? | "Whether that engine kept burning, the computer left to the crew." | Yes | Mixed | Mixed |
| 08 | "On 18 July 1969… Safire wrote a statement…" | If the one engine failed, what then? | "Safire's statement stayed in the files." | Yes | Story | Story |
| 09 | "Margaret Hamilton led the software work…" (Lauren at the simulator) | Should code stop a person's mistake? | "…would you have spent the memory on the check in 1968?" | Turns it back to me (I liked it) | Story | Story |
| 10 | "Both of Apollo 11's computers carried the same mistake." | How much of the two programs was really one? | "…where both programs have the same routine, 81% of the links are the same." | Yes, in numbers | Mixed | List |
| 11 | "Apollo 8's command module program kept a room for code it did not have." | How much was new for Apollo 11? | "Even the code that filled Apollo 8's empty room had been written for the lunar module first." | Yes, nice echo | Mixed | List |
| 13 | "The programmer Don Eyles opened a memo… with an admission." | Which known bugs flew, and why were they allowed? | "The two exceptions are above: the radar… and the uplink in LNY-89." | Yes, but flat | Mixed | Mixed |
| 14 | "An engineer is handed 1,411 flags…" | Would today's checks have caught them? | "The other 21 were found in 1969 by tests, simulators and outside reviewers." | Yes | List | List |
| 15 | "In July 1997… Mars Pathfinder lander began resetting its computer…" | Which of their methods are still ours? | "The decimal points placed by hand… went with the hardware that demanded them." | Yes, and the series question too | Mixed | Mixed |
| 16 | "The program's table of contents lists the code that lights the lunar module's engine as 'BURN, BABY, BURN'." | What did the programmers leave of themselves? | "…hoped three times that a call in the landing code was temporary, and it flew." | Yes, echo | List | List (was 12) |

## 2. Did the fixes work?

- **Time-stamp openings: fixed in the text, moved into the pictures.** No post opens on "At 4:10 PM" any more. But the "you are here" captions for 05 and 06 are word for word the same ("Powered descent… mission time 102:33:05, Sunday 20 July, 4:05 PM EDT"), and 05's real example is a rendezvous burn, not the landing. 08 and 13 still restate the landing clock in the body ("Eagle touched down at 4:17 PM Eastern…", "about 4:05 PM Eastern on 20 July").
- **The 1202 explained three times: better.** 06 now owns the alarms. But 05 still explains the pile-up in full and calls the alarms "the computer's 503, and the two alarms of the Apollo 11 landing", so by 06 I already know the answer. The radar story and "PCR 848… three days after the landing" are told in 06, again in 13 ("The one that struck") and again in 15.
- **ZOOM retold: fixed.** 13 tells it; 14 says "(The Bugs That Flew to the Moon tells the story)"; 15 gives it one clause. Small leftovers: Hamilton's death is still in both 01 and 09, and "EIGHT SETS OF 12 REGISTERS EACH" is quoted in 05, 06, 10 and 15.
- **"Next post is X" endings: fixed.** Each post now ends on its own answer, and the footer is a question ("Next: The Only Way Home. If the one engine off the Moon failed, what could the computer do?"). That pulls me on far better than a title. 01 is the exception: its last line hands its own question to Part 3.
- **List posts: better.** The new openings for 02 (DELTIME), 10 (the shared mistake), 11 (the empty room) and 14 (1,411 flags) give me something to wonder about, and the endings come back to them. The middles haven't changed, and 16 is still four lists.
- **Programmer comparisons: better, not fixed.** 05 now has a doorbell, a meeting chair and a restaurant, which help. But the same post still uses websites, "503 Service Unavailable", JavaScript, video-game frames and "a mutex". 02 still ends on Java, Python bytecode and profilers. 15 has ARINC 653, F Prime and rate-monotonic scheduling.
- **Where I'd stop: later than before.** Section 5 has the details.

## 3. Post 00 as a front door

It works as a map, and the part questions make me want Part 3. The best line is the 26-year-old in Houston who had to say go or abort. But it opens on "This series started as a teardown" and three abstract paragraphs before any person shows up. I'd keep going because my friend sent it, not because of the first screen.

It also promises that "each post asks one question in its subtitle". The subtitles of 03 ("travel-maxxers"), 04 ("The lost art of computing with fixed decimal points…") and 05 ("priority scheduling, interrupts and overflows on a limited compute budget") aren't questions. 05's is pure jargon, and it doesn't match 00's own blurb for 05, which I understood.

Is the series question answered? Mostly. 15's last paragraph answers it nearly word for word ("When the hardware says no, engineers today still answer the way Apollo's programmers did…"), but as a list of techniques. What the machine left to people, the thread 00 said "runs through the middle", is missing. 15 calls its question "the question this series ends on", and then comes 16. The epilogue is charming but never touches the series question.

## 4. New problems

- **Each question is said four times.** It appears in the previous post's footer, the subtitle, the body ("So how do you fit a four-second calculation…", "How do you fly to the Moon on a computer that cannot move a decimal point?") and the last paragraph. Read in a row, it feels like being told the quiz answer before the quiz.
- **The endings sound alike.** "That is how they flew to the Moon on a computer that could not move a decimal point." "…that ledger is how everything… fit in 2,048 words." "A four-second calculation fit… because…" "So when something failed, the computer had already been told what to do." That's the question turned into a statement, over and over. The endings that stay with me don't do that: "It kept flying." "Safire's statement stayed in the files." 09's question back to me.
- **15's AI readers come out of nowhere.** "Two Claude agents and one Gemini agent" sorted the bugs. I wanted one sentence on why to trust that.

## 5. Where I'd still stop

- 01: the verb/noun tables (they're folded now, so I skip them and go on to the cartoon walk).
- 02: "Taking one word apart" (octal 63545).
- 03: "Who lives where". I'd come back for "Five tenants".
- 04: the sine-of-30-degrees table.
- 05: "Five tries when the clock is running" (SSP BOFF). That's later than round 1.
- 10: "2. Same entry, a vehicle-specific body", at the code listings. "How we counted" for good.
- 11: "Recycling was the plan" (Rankin's word counts). I'd skip ahead to "The frequent flyers".
- 14: "Can we trust the numbers?" I now read the opening and the table, which I didn't in round 1.
- 15: "Scheduling" (RTOS, ARINC). I'd skip to "Where the bottleneck went".

I read 06, 07, 08, 09, 13 and 16 to the end.

## 6. Top 5 remaining fixes

1. **Say each question twice, not four times.** Keep it in the subtitle and the ending. Cut the copy in the body (03, 04, 05), or swap it for a scene. Make the subtitles of 03, 04 and 05 real questions matching 00's blurbs. 05's should be "How do you fit a four-second calculation into a two-second beat?"
2. **Vary the endings.** Don't end on the question turned into a statement. End on an image or a fact that answers it, like 06, 08 and 11 do. 02 could end "…so DELTIME changes language four times in 31 lines". 04 could end on "Scaling by hand is a lost art." 05 could end on the restart dropping the orbit display.
3. **Finish the de-duplication.** Cut 05's alarm pay-off ("the two alarms of the Apollo 11 landing", the pile-up) down to a pointer to 06. Cut 13's "The one that struck" and 15's PCR 848 paragraph to one line each. Keep Hamilton's death in 09 only. Give 05 its own cartoon frame (rendezvous), so it doesn't share 06's caption.
4. **Close the series question with the people.** Add one sentence to 15's last paragraph about what the code left to people (the crew's go, the engine). Give 16 a closing line that ties the margins back to "when the hardware says no". Don't call 15 the end. Open 00 on the Houston go/abort moment or on Lauren, not "teardown".
5. **Fold the counting and the programmer talk.** Put "How we counted" and "Can we trust the numbers?" (10, 11, 14) behind "For the curious" folds, like 01's. In 05, keep the doorbell, meeting chair and restaurant, and drop the 503, JavaScript and mutex. Move 02's and 15's Java, ARINC and F Prime lists into a fold.
