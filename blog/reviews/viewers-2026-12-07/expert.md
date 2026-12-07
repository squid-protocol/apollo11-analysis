# Domain-expert review of the seven viewers (2026-12-07)

Reviewer persona: AGC historian and flight-software engineer. Live pages driven with headless Chrome; code checked against Virtual AGC at b2608ca; Eyles's "Tales from the Lunar Module Guidance Computer" fetched and read. The Mission Report and the ALSJ could not be fetched (nasa.gov blocked), so times from them are unverified.

## 1. Verdict

The code quoting is excellent: every listing line I checked, several thousand by script, is on the stated line of the stated file, and the eight-core-set, five-VAC, 1201/1202 facts are right where most popular accounts are wrong. The landing replay is the weak point: its model cannot raise a 1202 under any setting, its agreement with the flight depends on tuned loads and estimated keying times, and the bold sentence "It is never told when to alarm" claims more than that supports.

## 2. Errors

### Definite

1. **Lineage, intro.** "Fifteen Apollo Guidance Computer programs survive". False. Virtual AGC's own `Makefile` (lines 476-496) lists many more: Aurora12, Sunburst37/120, Retread44/50, Solarium055, Zerlina56, Luminary097/098/130/163, LUM69R2, LM131R1, Manche45R2, LMY99R0. Fifteen is the number in this checkout. Correction: "This page compares fifteen flown or flight-candidate programs".
2. **Lineage, selectors and flight strip.** "Luminary 069 · LM · Apollo 10" and "22 flights carried these programs". `Luminary069/MAIN.agc:7-9` says "The actual flown version was Luminary 69 revision 2", which differed in module 2. The Makefile also lists Manche45R2 and LM131R1, so the same doubt applies to Comanche 045 (Apollo 10) and Luminary 131 (Apollo 13); that those revisions are what flew is from memory, unverified. Correction: say which tiles are the flown revision and which are a near sibling.
3. **Emulator and landing replay, the model.** The model gives every MAKEPLAY job a VAC area (`vac: true` in `template.html`). In P63 the display call is `REGODSPR` with V06N63, not flashing (`LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:860-862`), and a non-flashing display job is entered with NOVAC (`DISPLAY_INTERFACE_ROUTINES.agc:847-854`: "NO, MAKE DSPLAY JOB A NOVAC"). This biases the model toward 1201, the very miss the page admits.
4. **Landing replay, "Where the inputs come from".** "MAKEPLAY at 20 ... checked against the code". The cited lines say the opposite of a fixed 20: `DISPLAY_INTERFACE_ROUTINES.agc:749-754` saves the user's priority and then raises the job to PRIO33 ("RAISE PRIORITY FOR FAST JOBS AFTER WAKE"). Correction: "entered at the caller's priority (20), then raised to 33".
5. **Twin viewer, internal contradiction.** Intro: "470 renamed pairs"; Method details: "475 renamed pairs proposed by sfs". `viewer/data.json` holds 470.
6. **Memory map, tag parser.** TINTSOI shows an "IN" tag. The source comment is "I(2) INTERCEPT TIME FOR SOI MANEUVER" (`Comanche055/ERASABLE_ASSIGNMENTS.agc:2487`); "IN" is the start of INTERCEPT, not an input tag. The IN counts in `summary.json` (12 CM, 4 LM) are suspect.
7. **Eggs, #22 CURTAINS.** "the end-of-the-line alarm routine". The code raises alarm 217 through ALARM2 and returns to the caller (`Luminary099/ALARM_AND_ABORT.agc:187-192`, "RETURN TO USER"). It ends nothing.

### Imprecise

8. **Emulator, "Plain words" and "What the code fixes".** "The interpreter checks before every instruction." The quoted code shows the check is skipped when a second opcode of the pair is pending (`INTERPRETER.agc:88-93`). Correction: "once per opcode pair".
9. **Landing replay.** "SERVICER's work in each phase is set so the spare time ... matches Eyles: braking 17%, ... P64 about 8%, P66 18%". Eyles gives "over 15%", "perhaps 13%", "10% or less", "less than 10%" and no P66 figure. The numbers are the author's picks inside Eyles's bounds, and one (14.7%) contradicts him, as the page admits.
10. **Landing replay.** "the rendezvous radar switch was in AUTO". Eyles: "in AUTO (while the LM was in a position to track the CM) or in SLEW (at other times)". The Luminary 116 fix says only "NOT IN LGC" (`T4RUPT_PROGRAM.agc:1278`). Say "AUTO or SLEW, not LGC".
11. **Emulator, lede.** "had to steer the landing and work out orbits at the same time". The replay page itself says no orbit job ran in the descent. The default "Powered descent" preset shows a combination that did not fly on the landing.
12. **Emulator vs replay.** Emulator: "Monitors keep running after a restart." Replay and Eyles: the monitor is not restart-protected and is dropped. Two pages from one template disagree about the real machine.
13. **Eggs, #20.** "BAILOUT is where the 1201/1202 alarms go". They go to BAILOUT1 (`EXECUTIVE.agc:151, 212`; `ALARM_AND_ABORT.agc:194`).
14. **Replay, lane label.** The "PRIO30" lane and legend carry priority 32 and 21 jobs in the replay.
15. **Memory map.** "IT 1 word" beside its own comment "(6)" (`ERASABLE_ASSIGNMENTS.agc:2507`).
16. **Lineage.** "Sundance 306" drops the "ish"; the reconstruction is unconfirmed, as Method details says.
17. **Bugs, #14 summary.** "the defense came three days after the landing". The page's own fix note says the change request (PCR 848) was written on 23 July and implemented in revisions 108-113 (Memo #103, 6 August). The request came three days after; the defence came later.
18. **Eggs, bugs, twins, interpreter, memory** show a "DRAFT" badge on the live, published page (lineage not checked for it).

## 3. Claims I could not verify

- Every Mission Report Table 5-I time (37:51, 38:22, 38:45, 38:50, 39:02, 39:31, 41:32, 41:53, 42:03, 42:18, 42:43, 42:58, 43:13, 43:22, 45:40) and the ALSJ crew quotes. They agree with my memory and with Eyles's 102:42:17, "24 seconds later", "16 seconds later". Unverified.
- Eyles's Table 1 (job list and priorities): it is an image. The priorities were checked against code instead.
- All fourteen anomaly documents on the bugs page (LNY reports, LUMINARY memos): not fetched. The code beside them was checked.
- Eggs: Magnificent Montague and the Watts slogan; "Hugh Blair-Smith wrote the AGC's assembler" (true from memory, unverified).

## 4. Spot-check results

| # | Viewer | On-screen quote | Source | Result |
|---|---|---|---|---|
| 1 | Emulator | NO.CORES DEC 7, "SEVEN SETS OF ELEVEN" | L099 EXECUTIVE 162, 167 | pass |
| 2 | Emulator | OCT 1201 "NO VAC AREAS" / OCT 1202 | EXECUTIVE 152, 213 | pass |
| 3 | Emulator | CCS NEWJOB at DANZIG | INTERPRETER 92-93 | pass (caption imprecise, item 8) |
| 4 | Emulator | .061 / .065 / .083 s | CONIC_SUBROUTINES 95-96 | pass |
| 5 | Replay | PRIO21 NOVAC 1/GYRO | IMU_COMPENSATION_PACKAGE 111-114 | pass |
| 6 | Replay | PRIO32 NOVAC LRHJOB, "ABOUT 95MS" | SERVICER 690-693, 1546 | pass |
| 7 | Replay | MAKEPLAY "at 20" | DISPLAY_INTERFACE_ROUTINES 749-754 | fail (item 4) |
| 8 | Eggs | TEMPORARY, I HOPE HOPE HOPE, twice | LLGE 188-189 | pass |
| 9 | Eggs | "HENRY 6, ACT 2, SCENE 4" | PINBALL 226-232 | pass |
| 10 | Eggs | all 54 highlighted lines, by script; none is a `##` line | as listed | pass |
| 11 | Bugs | ZOOM = P40ZOOMA; 3.3SPOT | BURN_BABY_BURN 596; RESTART_TABLES 172-174 | pass |
| 12 | Bugs | NORRGMON EQUALS DAPT4S; fix in 116 | T4RUPT 1363; L116 1278-1283 | pass |
| 13 | Bugs | all 1,179 code lines, by script | Luminary099, Luminary116 | pass |
| 14 | Twins | R60CSM line 50, R60LEM line 113 | R60,R62 | pass |
| 15 | Twins | 2,638 of 2,642 routine texts, by script (4 are synthetic spans) | both programs | pass |
| 16 | Interpreter | line 711 KEPLOOP DLOAD DSQ, word 63545 = DLOAD (031) + DSQ (060) | CONIC 711; opcodes.txt | pass |
| 17 | Lineage | CALCTFF at 393 (L099) and 381 (Colossus237) | TIME_OF_FREE_FALL | pass |
| 18 | Memory | E5,1610: lines 2467, 2485-2487, 2502, 2507, 2774, 2666 | C055 ERASABLE_ASSIGNMENTS | pass (tag bug, item 6) |

Other passes: eight core sets in the LM and seven in the CM; EJSCAN tie-break; V57 = permit landing radar updates (`EXTENDED_VERBS.agc:81`); 13.36% is Grumman's figure (Eyles); 22 flights, 16 Moon trips and 6 landings add up; E3 to E7 switched.

## 5. Where a model or simplification could mislead

- **Replay: it cannot produce a 1202.** I ran four overload settings on the emulator (8 and 7 core sets, up to four monitors, 30% stolen): 51 alarms, all 1201. The replay gave 1201 five times where the flight had four 1202s. The page says so, at the bottom. Disclosure, at the top: "This model always runs out of VAC areas first, so it shows 1201 where the flight mostly showed 1202; it reproduces the pile-up, not the alarm code."
- **Replay: "It is never told when to alarm."** True of the code, but one load was moved off Eyles's figure because the model alarmed when the flight did not, and the two P63 alarms follow two keying times that are the author's estimates (38:02~, 38:47~). Disclosure: "The phase loads were tuned, and two input times estimated, so that alarms fall near the record; the timing match is a calibration, not a prediction."
- **Replay and emulator: SERVICER is one all-interpretive block.** The series' own census puts SERVICER.agc at 26% interpretive. Disclosure: "Real SERVICER is mostly basic code and yields less often than shown."
- **Emulator: "Interrupt (Waitlist task)".** The autopilot (T5RUPT) and T4RUPT are not Waitlist tasks. Disclosure: "This lane merges timer interrupts and Waitlist tasks."
- **Twins and lineage: "routine".** A routine is GitGalaxy's span from one label to the next it recognises, so TRNSPSPD carries the gimbal-lock constants and CALCTFF runs 224 lines. Matching is textual: `CAF BIT6` and `CAF 3AXISBIT` are marked different though 3AXISBIT = BIT6 (`FLAGWORD_ASSIGNMENTS.agc:663`). Disclosure: "Lines are compared as text; two names for one constant count as a difference."
- **Twins and lineage: `## Page NNN` lines** (2,451 in the twin data) sit in the listings styled as 1969 code. Disclosure, or better, dim them: "Lines starting ## are Virtual AGC's page markers."
- **Memory: "tenant".** Defined honestly on the page. Add: "Five tenants does not mean five were ever live at once."

## 6. Omissions an expert would miss

- **Emulator and replay:** a 1202 path; the DSKY as the crew saw it (V06N63, the PROG light, V05N09); a switch for the radar in LGC, the cheapest counterfactual; BAILOUT against POODOO; the phase tables.
- **Bugs:** all fourteen are Luminary, none Comanche; the P66 throttle oscillation Eyles describes in Tales is absent; no link to the erasable map for the two overlay bugs (6 and 11).
- **Eggs:** no filter by program; the well-known ones are present and not embellished.
- **Twins:** no diff that treats aliases as equal; no filter for interpretive against basic.
- **Lineage:** the flown revisions that Virtual AGC has (LUM69R2, Manche45R2, LM131R1); Zerlina and the unflown branches; a diff between successive revisions of one line, the natural question.
- **Interpreter:** store codes (STORE, STODL, STOVL, STCALL) explained as a class; the push-down list and MPAC shown as a job runs; the address word decoded (indexing, the push-up case).
- **Memory:** fixed memory (36,864 words) for scale; the restart-protected erasables; which tenants belong to which program numbers.

## 7. Three strongest objections

1. **"The replay is a tuned cartoon that gets the alarm code wrong."** Concede. Keep it as an illustration of the pile-up, move the 1201/1202 miss and the tuning to the top, and drop or soften the bold sentence.
2. **"Fifteen programs is the checkout, not the record, and three tiles are not the flown revision."** Concede and reword; the 16-Moon-trips arithmetic still stands.
3. **"A 'routine' and a 'twin' are artefacts of a segmenter and a text matcher."** Partly concede. The twin page already says the pairs were made by algorithm and that 382 are probably wrong; it should add the alias and data-table caveats.

## 8. Top 10 fixes

1. Replay, **must**: state at the top that the model yields 1201 only, and why.
2. Replay, **must**: replace "It is never told when to alarm" with the calibration sentence.
3. Lineage, **must**: fix "Fifteen ... survive".
4. Lineage, **must**: mark Luminary 069 (and check Comanche 045, Luminary 131) as not the flown revision.
5. Replay, **must**: make MAKEPLAY a NOVAC job in P63 and correct "MAKEPLAY at 20"; then see whether 1202 appears.
6. Twins, **should**: 470 or 475, one number.
7. Twins and lineage, **should**: dim or label `##` lines.
8. Emulator, **should**: "once per opcode pair"; reconcile the monitor-after-restart behaviour with the replay; fix the lede.
9. Memory, **should**: fix the IN tag parser and re-count; fix IT's size.
10. Eggs and all viewers, **nice**: CURTAINS and BAILOUT1 blurbs; remove the DRAFT badge; rename the replay's "PRIO30" lane.
