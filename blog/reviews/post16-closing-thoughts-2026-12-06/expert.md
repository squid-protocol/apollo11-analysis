# Expert review: "My Closing Thoughts, in the Margins" (20-closing-thoughts.md, c3b0cdc)

Reviewer: domain expert (AGC historian + flight-software engineer). Source: Virtual AGC b2608ca, `Luminary099/`. 2026-12-06.

## 1. Verdict

All six code quotes are real, correctly cited and already quoted in earlier posts, but the post breaks its own "no new facts" rule in about eight places where the compressed restatement says more than the home post or the source does. The thesis (race car, sheer will) is the weakest part historically: the evidence the post itself cites is evidence of a documented, reviewed process, and the post should concede that in a sentence.

## 2. Errors

### Definite (the restatement contradicts the home post or the source)

1. **"the working memory was booked two and three times over"** and, worse, **"the memory booked three times over"** (What changed). Post 08, line 149: two or more tenants shared 36% of the lunar module's named words (43% in the command module); "about one used word in five or six had three or more"; the header gives 1.61 tenants per used word on average. About two-thirds of the named words had one owner. Fix: "more than a third of the working memory was shared by two or more jobs, and some words by five".

2. **"the only record of its scale was a comment"**. Post 15, line 81 makes a narrower claim: nothing in the hardware recorded the scale, and the comment is the only place in the code that says so. The post's own next bullet refutes the broad version: `CONIC_SUBROUTINES.agc:91` reads "SCALING LIMITS AS SPECIFIED IN THE GSOP". The scales were recorded in the GSOP. Fix: "the machine kept no record of its scale; in the program, a comment did".

3. **"The hardware could not multiply two vectors, so the programmers built a second computer inside the first one to do it."** Post 09, line 45 gives a different reason: "It was there to save memory." The hardware had "no instruction for multiplying two vectors" (line 43); it could do the arithmetic with native subroutines, at several times the words. The closing swaps the cause from memory to capability. It is also the only bullet with no link to its home post.

4. **"A watchdog forces a restart, the restart comes back to a known place, and a list written in advance says what to drop"**, placed after "When the alarms came during the descent, the program restarted". A reader will join them. Post 19, line 112 keeps them apart: the hardware watchdog (Night Watchman) is one path; the five landing restarts were software restarts, done on purpose after a 1201 or 1202. No watchdog fired on Apollo 11's landing. Also, Apollo's tables listed what to resume; everything else was dropped by omission, and in P64 the restart "could not shed load" (Eyles, quoted in post 19, line 144).

5. **"One programmer found a hole in his own code"**. The file header (`RCS_FAILURE_MONITOR.agc:3-5`) names two people: author J S Miller, modified by P S Weissman. The comment is unsigned. Post 05, line 312 says "The authors ... They"; post 04, line 291 says "A programmer". "His own code" is new. Fix: "The monitor's authors found a hole".

### Imprecise

6. **"most of them were known before launch"**. Post 17 says "reported before launch", and its own editor note shows this is inferred from fix-memo dates (19 of 25 repaired in revisions 100-107, memos of 7-14 July 1969), with LNY-90's date unchecked. Use "reported"; add "by our count". Post 17, line 93 also supplies the reason they flew: the rope was made months ahead. The closing presents the same fact as daring.

7. **"One line caps the landing guidance at eight tries"**. Line 1362 caps one Newton root-finder, ROOTPSRS, which solves for time-to-go (`:526`, `:1265`). Post 12, line 43 says so. The guidance as a whole is not capped at eight tries.

8. **"Before it tried again to light the one engine off the Moon, it asked"**. Verb 99 comes up at TIG-5 before every ignition: `DISPCHNG` is entry (11) of the P12, P40, P42 and P63 tables (`BURN,_BABY,_BURN:83-143, 389`), and the relight path reaches it because `COMFAIL2` re-enters `TIG-5` (`:635-654`). So the answer is both. Post 13, line 258 tells only the relight case, so the closing matches it, but the past tense reads as an event. No ascent relight happened on Apollo 11; the crew saw Verb 99 at the descent and ascent ignitions. Fix: "Before every ignition, a relight included, it asked".

9. **"filled 99% of the memory they had"**. Post 09: "program memory" (the rope). Restore the word; the writable memory is the next clause.

10. **"about 13% of its time to spare ... taking about that much"**. Matches post 04, line 98, for the period after landing-radar lock, and the estimate is attributed. But the alarms came when the margin was below the drain (10% or less with Verb 16 Noun 68, under 10% in P64). "Level" undersells the home post's own point.

11. **"Memory is owned before flight"** as today's practice. Post 19 limits it to "safety-critical code ... by rule" (Power of 10). Much current flight software allocates at start-up from pools. Add "in the strictest flight code".

12. **"We still deal with time the way they did"**. Post 19 lists the differences: the AGC's jobs gave way only at chosen points, with no priority inheritance and no schedulability proof (Liu and Layland, 1973), and today's systems add fixed timetables. "The same problems, and much of the same design" is what post 19 supports.

13. **"Eyles's memos"**. The margins and the alarm account come from his 2004 paper; only the June 1969 note is a memo. "Eyles's memo and his later account".

## 3. Could not verify

- "99%" of program memory: not recounted; taken from post 09.
- The count of 25 and "most reported before launch": the series' own count; I did not reread the LUMINARY memos.
- Klumpp personally "chose the number": the comment says he said so; R-695 link flagged unchecked in post 12.
- Which Hamilton account is meant, and whether it is the 1971 letter whose framing Eyles's account corrects.

## 4. Spot checks

| Check | Result |
|---|---|
| TEMPORARY, I HOPE HOPE HOPE, `LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:188` | Pass (lines 188-189, on the STOPRATE call). Post 10 cites 187-188: off by one there. |
| STORE R SCALED AT 2(+24) M., `SERVICER.agc:1065` | Pass |
| THE RESULTING SOLUTION WILL BE MEANINGLESS., `CONIC_SUBROUTINES.agc:91-92` | Pass (Kepler header; repeated at 189, 309, 415, 535). No home post linked beside it; it is post 15. |
| QUITE REMOTE, BUT NOT IMPOSSIBLE, `RCS_FAILURE_MONITOR.agc:54` | Pass. "Cure" is the source's word (line 55); the cure is a crew action. |
| KLUMPP SAYS GIVE UP AFTER EIGHT PASSES, `:1362` | Pass (`MASK BIT4` on the pass counter). Meaning narrowed, see 7. |
| PLEASE ENABLE ENGINE, `ASSEMBLY_AND_OPERATION_INFORMATION.agc:278` | Pass. Use, see 8. |
| "assembler dropped every comment" | Pass; matches post 10, line 85. |
| "restarted and kept flying" | Pass; post 04, line 47. |
| "give up on its own work and never on the engine" | Pass as a quote of post 12, line 346, where it is marked as inferred. The closing states it as fact. |
| "nearly sixty years" | Pass (57). |
| "booked two and three times over" | Fail |
| "only record of its scale" | Fail |
| "What stayed" as Apollo history | Fail on the watchdog chain |

## 5. Omissions (no new facts needed)

- "By our count" for the 25, and "estimates" once for Eyles's margins.
- Post 17's reason the faults flew (rope lead time), which the race-car reading needs.
- Post 19's "No" rows: hand-kept restart tables, assembly language. "What stayed" reads as all-yes.
- The restart did not always work: "could not shed load".

## 6. Counterarguments

1. **Race car / sheer will.** Every exhibit is a record of caution: anomaly reports typed, signed and dated; fixes made before launch for the next rope; a hole written up with its cure; a limit with a name on it. The margin was not red-lined by choice. A hardware fault found on LM-3 and "never corrected" took it (post 04, line 64). "The cautious NASA" is also the later agency. Concede: say the machine ran at its limit, and the process did not.
2. **"Shielded from the math."** Floating point hides scaling, not the mathematics; guidance engineers still do it. Post 19, line 241 says Ariane 5 and Mars Climate Orbiter were lost to the same two mistakes. Concede in a clause.
3. **"Time and recovery stayed."** Partly because flight software is conservative by rule, and the differences are real: proofs of schedulability, priority inheritance, generated restart tables, model checking that reaches 5 of the 25 faults (post 19). "No new language has made any of that easy" is fair; "the way they did" is not. Soften, do not drop.

## 7. Top 5 fixes

1. Correct both memory-sharing phrases (error 1).
2. Rewrite "What stayed" so the watchdog and the landing's software restarts are not joined, and scope "today" (errors 4, 11, 12).
3. Fix the interpreter bullet to post 09's reason, memory, and link it (error 3).
4. Narrow "only record of its scale", "his own code" and "known" (errors 2, 5, 6).
5. Add one sentence of concession after "red-lining": the limit was the machine's; the paperwork was careful. Reword Verb 99 to "before every ignition" (error 8).
