# Fact-checker, post 6 round 2 (f14d1dd)

`check_quotes.py`: 8 verified, 0 failed. G = Garman oral history (PDF page footers checked page by page); E = Eyles, "Tales"; ALSJ = landing transcript. Effort went to the new and reworded text.

## 1. Claims

| Claim | Line | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|
| "every other stored number survived the flush" | 60 | FRESH_START_AND_RESTART.agc:484-580 overwrites the Waitlist, slot and VAC markers, display table, verb and noun registers, MONSAVE, FLAGWRD4 and more | **WRONG** as a universal | "The spacecraft's position and velocity, and the results the programs had saved, survived the flush." |
| "Nobody had told the two men in the cockpit." | 47 | Aldrin, ALSJ: "as best I can recall ... I was not made aware of that". He speaks for himself. ALSJ commentary says only that the crew had not seen the alarm in simulations. No statement from Armstrong found on being told | **UNSUPPORTED** as a flat fact about both | "By Buzz Aldrin's account, nobody had told the crew." |
| "the list never reached the crew", by Aldrin's account | 78 | ALSJ: "whatever the flight director people had known about this alarm potential coming up and which were Go and which were not ... I was not made aware of that. And it seems as though that was a flaw in communications. I was very much in the dark when this came up." He never mentions a list, and hedges twice | **IMPRECISE**; the quoted words are exact | "Buzz Aldrin did not know which alarms were Go. As best he could recall, he said later, he 'was not made aware of that', and it seemed to him 'a flaw in communications'." |
| Four numbered steps, with "Say so" last | 55-58 | See section 1a. All four things happen, but the code stores the alarm code and lights the lamp BEFORE the flush | **IMPRECISE** (order) | Move "Say so" to step 2 |
| Step 1, a search that finds no slot raises an alarm | | EXECUTIVE.agc:160-213 (1202), 138-152 (1201) | CORRECT | |
| Step 2, every job thrown out | | FRESH_START_AND_RESTART.agc:516-538 frees all 8 core sets and 5 VAC areas | CORRECT | |
| Step 3, checkpointed work resumes, the rest is gone | | Same file :332-347; E: "These would simply disappear if there were a restart" | CORRECT | |
| "twelve words", "eight slots" | | COREINC DEC 12, "12 REGISTERS PER CORE SET" (EXECUTIVE.agc:323); 8 PRIORITY words freed (:517-524); MPAC 7 + MODE, LOC, BANKSET, PUSHLOC, PRIORITY = 12. The "SEVEN SETS OF ELEVEN" comment (:162) is stale | CORRECT | "waiting job": a running job holds one too; optional |
| "About a year before Apollo 11 ... 'the computer could literally be turned off and back on without interrupting the landing'" | 66 | E: "a time about a year before Apollo 11, when we software engineers ... were requested to write the lunar landing software in such a way that the computer could literally be turned off and back on without interrupting the landing or any other vital maneuver!" | CORRECT; the cut tail does not change the meaning | |
| Worry was mainly hardware; software could restart itself | | E: "primarily motivated by the possibility of hardware glitches"; "if it reached a point where it did not know how to continue" | CORRECT | |
| Simulator restart button, in Cambridge | 68 | E: "On the control panel of our real-time 'hybrid' simulator in Cambridge was a pushbutton that caused the AGC to restart. During simulations we sometimes pushed the button randomly, almost hoping for a failure that might lead us to one more bug." | CORRECT, quote exact | |
| Chaos Monkey, link, "Four decades later" | 68 | Link returns 200. README: "randomly terminates virtual machine instances and containers that run inside of your production environment". Built about 2011, open-sourced 2012 (Wikipedia, secondary): 42-43 years | CORRECT | "shuts down Netflix's own servers" removes a doubtful "its" |
| "As far as he knew, nobody had ever tested an overload"; "unknown problems" quote | 70 | G p. 23: "Overload was not a situation that had ever been tested, ever, that I know of ... an overload is a perfect example of an unknown problem, and it turns out it did recover." | CORRECT, page right | |
| Garman "one of NASA's computer specialists in Houston" | | G: NASA back-room support, "never a 'flight controller'"; E: "Jack Garman of NASA" | CORRECT | |
| Rehearsal, pp. 21-22; "under the glass on the console" | 74 | Bales's abort and Kranz's order p. 21; handwritten list, "stuck it under the glass on the console" p. 22 | CORRECT | |
| "What is it?"; "As long as it doesn't reoccur, it's fine", p. 24 | | Both on p. 24. Bales checking the rest of the data is on p. 25 | CORRECT | Optional: "pp. 24-25" after "said Go" |
| Bales, 26; recent review; Larson | | E, matching on each | CORRECT | |
| "Thirty-one seconds" | 192 | 102:38:22 (Table 5-I) to 102:38:53 (ALSJ). E: "Half a minute" | CORRECT | |
| "Three alarms came in 40 seconds" | 198 | 42:18, 42:43, 42:58. E: "three 1201 and 1202 alarms within 40 seconds" | CORRECT | |
| "could not shed load"; "Everything still running was essential" | 198 | E: "the essential software by itself left a duty-cycle margin of less than 10%" | CORRECT | |
| Attitude hold and P66 ended the alarms | | E: "forestalling the next alarm ... easing the computational burden ... P66, where the burden was still lighter" | CORRECT | |
| Timeline fold after trimming | from 168 | All Table 5-I and ALSJ times match; every Eastern time is mission time + 9:32:00 AM; order is right; text still agrees with the rows left | CORRECT | |
| "Nobody there had planned for the radar" | 312 | True of the radar. But E: "we had tried to make our programs fast enough to preserve some margin against TLOSS from an unknown source" | CORRECT, incomplete | Optional: add that they had tried to keep some time spare for a loss they could not name |
| Rest of the ending | | "never asked why" matches BAILOUT1, which records a code and restarts; five alarms, 13% match E | CORRECT; opinion left alone | |

### 1a. Order of events in the code
1. EXECUTIVE.agc:212-213, `TC BAILOUT1`, `OCT 1202`.
2. ALARM_AND_ABORT.agc:194-201, then CHKFAIL1 (:71-74) stores the code in FAILREG; PROGLARM (:90-92) sets the lamp bit in DSPTAB +11D.
3. WHIMPER (:149-154) jumps to ENEMA.
4. FRESH_START_AND_RESTART.agc:290-291 and :408-588 flush. The display clear (:540-546) covers DSPTAB +0 to +10 only, so the lamp stays on.
5. Same file :299-347 restarts the checkpointed groups.

### 1b. Post 5: "made years before the landing"
Line 409 of 16-math-against-the-clock.md. **Post 5 is wrong for the landing software; post 6 is right.** Eyles dates the request to about a year before Apollo 11. The technique is older: Sunburst 120, the unmanned LM flight program (listing dated 7 December 1967, 19 months before the landing), already has checkpoint calls. There, 1201 and 1202 went to ABORT, which put the restartability flag down to force a "FAKESTRT", so recovering from an overload by restart is newer than that listing. Suggested for post 5: "Each one is a decision, made before the flight, about what to keep."
Post 5 also says the restart keeps "every other stored number". Same error, same fix.

## 2. Must fix
1. "every other stored number survived the flush": false.
2. "Nobody had told the two men in the cockpit": attribute to Aldrin.
3. The "list never reached the crew" sentence: Aldrin never mentions a list; keep his "as best I can recall".
4. Four steps: "Say so" comes before "Flush".
5. Post 5: "made years before the landing" (and "every other stored number").

## 3. Sources
The draft's list is correct as it stands; no replacement lines needed. The Garman range, pp. 21-25, covers every citation.

## 4. Not confirmed
- Whether Armstrong had been told about the list.
- Chaos Monkey's 2011 start date, from Wikipedia only.
- Not rechecked this round: the Goddard table's column headings, the PCR 848 date, the DSKY photo credit, the replay's output, and the page images of the Mission Report (Table 5-I times were compared with its OCR text).
