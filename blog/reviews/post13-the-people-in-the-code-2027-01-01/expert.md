# Domain-expert review: The People in the Code (2027-01-01)

Reviewer: AGC historian and flight-software engineer. Checked against Virtual AGC at b2608ca: the local checkout, plus Aurora12, Sunburst37/120, Zerlina56, LUM69R2 and LM131R1 fetched from GitHub at the same commit. L = Luminary099, C = Comanche055.

## 1. Verdict

The quotes and the mission assignments hold up, but the table's three "Apollo 8" firsts are wrong: those jokes are in older transcribed listings that the local checkout leaves out. Five viewer notes misstate what the code does or says, and the HACK note misses the best joke in its file.

## 2. Errors

### Definite, by severity

1. **"the nine surviving programs that were typed from original printouts", and the three "Apollo 8" cells.** More than nine survive. The same commit holds Sunburst120, which flew on Apollo 5 and was transcribed from Don Eyles's copy, and Aurora12 (10 Nov 1966).
   - Shakespeare: `Aurora12/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:44`; `Sunburst120/` same file `:161`.
   - "NO ROOM IN THE INN": `Aurora12/WAITLIST.agc:221`; `Sunburst120/WAITLIST.agc:296`.
   - "THIS MAY LOOK BAD": `Sunburst120/RESTART_TABLES_AND_RESTARTS_ROUTINE.agc:702` (printed "LET;S").
   - Smallest fix: "through nine of the surviving programs, Apollo 8 to 17". Better: change the three cells to Apollo 5, lunar module (Sunburst 120).
2. **Egg 14, "Called using BANKCALL. Sorry."** The title reverses the sentence, which starts a line earlier: "CD*TR*GS CANNOT BE / CALLED USING BANKCALL.  SORRY." (L `POWERED_FLIGHT_SUBROUTINES.agc:69-70`). It apologises for a restriction: the routine overwrites BUF2. Title: "Cannot be called using BANKCALL. Sorry."
3. **Egg 38, Guildenstern.** "each time he takes or gives back the throttle or attitude control ... it switches". True for the throttle only. Giving back attitude control switches nothing, and taking it selects P66 only once the rate-of-descent switch is clicked; otherwise "CONTINUE WITH AUTOMATIC LANDING" (L `LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:204-217`). Fix: "watches the commander's throttle and attitude switches and changes the landing program to match".
4. **Eggs 8 and 9, "The automatic burn entry, P40AUTO".** It is a subroutine that checks that the primary guidance has control in automatic mode. If not, it asks the crew to fix it (checklist 203). See L `BURN,_BABY,_BURN...:911-932`; P70-P71 calls it too. Fix: "P40AUTO, which checks that the computer is in automatic control, ...".
5. **Egg 15, Schmidt.** "famous enough ... to need no further explanation". The same file names him: "BY-  GEORGE SCHMIDT IL 7-146 EXT. 126" (C `IMU_CALIBRATION_AND_ALIGNMENT.agc:432`), office and phone extension included. Use that.
6. **Egg 35, MOONGON.** "Moon gone? Moon go? Readers disagree." No readers are cited, and the code points to an answer. Its twin nine lines down is EARTHGON, and both sit between V82GON1 and V82GON2 (L `R30.agc:292-322`). Most likely "go on, Moon case" and "go on, Earth case". Cut "Readers disagree".

### Imprecise

7. **Egg 33, HACK.** Correct but misses the joke. The stroke test's variables are CADDY, BUNKER, CARD and STROKER (C `TVCSTROKETEST.agc:69-88`). It is golf.
8. **Egg 30, PITFALL.** The section header is "REDESIGNATOR TRAP" (L `LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1132`), and the routine is reached by interrupt (`INTERRUPT_LEAD_INS.agc:88-91`). The name is a trap pun, not a hazard "on the way down".
9. **Egg 32, BACKHAND.** The tennis rally is invented. The address is stored as HANDADR and used as a return address in hand-controller code (`Q,R-AXES_RCS_AUTOPILOT.agc:390-395, 434`), so "back to hand" is at least as likely. Say nobody recorded why.
10. **Egg 27, TWIDDLE.** "a quick 'do this in a moment'". The delay works as in WAITLIST; what is saved is one word per call (L `WAITLIST.agc:83-92`).
11. **Egg 28, PURRS4.** "lost to history" is too strong. Its callers are GOPERF4 and GOPERF4R (L `DISPLAY_INTERFACE_ROUTINES.agc:829, 899`), which suggests "PERF" softened to "PURR". Inference; hedge it.
12. **Egg 26, SLEEPIE.** Not a wait loop. It ends one pass of the test, and the next is started by a timed call (C `IMU_CALIBRATION_AND_ALIGNMENT.agc:554-565, 609`).
13. **Egg 65.** "in the landing guidance's braking phase". The gain is indexed by phase, and the approach phase has its own, GAINAPPR (`ERASABLE_ASSIGNMENTS.agc:1366, 1375`). Say "braking and approach".
14. **Egg 63.** The source says "QUITE REMOTE, BUT NOT IMPOSSIBLE UNLESS THE CREW OPERATES THE SWITCHES AT HALF-SECOND INTERVALS OR LONGER". The omitted condition explains "(SLOWLY)".

### The table's missions

All seven assignments are right. Five listings are the flown program. Two are close siblings of it:

- **Luminary 069 (Apollo 10):** LUM69 revision 2 flew, with a newer gravity model (`Luminary069/MAIN.agc`).
- **Luminary 131 (Apollo 13):** the final release was LM131 revision 1; one rope module differs (`LM131R1/MAIN.agc`).

The column says "listing", so the cells survive. One clause covers it: "for Apollo 10 and 13 the listing is a close sibling of the program that flew". Post 11 already footnotes Luminary 069.

- **"both spacecraft"**: correct for all three rows; each comment is in Luminary 210 and Artemis 072.
- **"No comment went into the rope"**: correct.

## 3. Claims I couldn't verify

- Montague as a "Los Angeles DJ", and the Watts slogan. Virtual AGC's note credits Eyles for the link and places Montague in Chicago, New York and Los Angeles. The post's Sources list omits it.
- ELVIRA and ZERLINA as Mozart. Support exists: Eyles's later development program was called Zerlina (`Zerlina56/MAIN.agc`).
- Blair-Smith as author of the assembler: right from memory, not checked.

## 4. Spot-check results

| Egg or item | Result |
|---|---|
| Quote checker on the draft | 11 pass, 0 fail |
| All 11 table rows, within the nine listings | pass |
| 7 pinball, POODOO alarms (1501, 1206) | pass |
| 20 BAILOUT / BAILOUT1, 17 lines | pass |
| 22 CURTAINS returns to caller | pass |
| 25 KLEENEX clears mark displays | pass |
| 34 MOONTHIS aliases, AVETOMID | pass |
| 54, 55, 56, 59, 64 | pass |
| 62 AM, once in E5, now in E6 | pass |
| 69 ELVIRA, ZERLINA in P64 | pass |
| 8/9, 14, 15, 35, 38 | **fail** |
| 26, 27, 28, 30, 32, 63, 65 | imprecise |

## 5. Omissions

Only the golf vocabulary (33) and Schmidt's extension (15); both fit existing notes.

## 6. Strongest counterarguments

1. **"The firsts reflect which folders you checked out."** Concede and fix.
2. **"Many name jokes are your reading, not theirs."** Partly concede: BACKHAND, MOONGON and PURRS4.
3. **"The comments never flew."** Already conceded in the text.

## 7. Top 5 fixes

1. Correct "the nine surviving programs" and the three Apollo 8 cells.
2. Restore "Cannot be" to egg 14's title.
3. Correct Guildenstern (38) and P40AUTO (8, 9).
4. Correct Schmidt (15) and MOONGON (35).
5. Add golf to HACK (33); replace the tennis and "on the way down" guesses (32, 30).
