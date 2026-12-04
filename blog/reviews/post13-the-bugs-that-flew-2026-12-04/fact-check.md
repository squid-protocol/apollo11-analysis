# Fact-check: post 13 "The Bugs That Flew to the Moon" + methods page (2026-12-04)

Repo commit 26d78e0. `python3 -I tools/check_quotes.py ../apollo12/virtualagc blog/17-the-bugs-that-flew.md`: 6 quotes/blocks verified, 0 failed (code line ranges 573-596, 488, 639-640, 762-766, L116 548-557 and 749-753 also re-read by hand: correct).
Anomaly reports LNY-63, -64, -79, -89 read from page images (pdftoppm, scratch /home/joe/.claude/jobs/24d324ee/tmp/rev-fact/); LNY-81, -87, -90, -91 headers read from images for dates. Memos from research/fixes-after-apollo11/memos/LUM88, 91, 97, 108.

## Table

| Claim (quoted) | Source checked | Verdict | Fix |
|---|---|---|---|
| "On 11 June 1969 ... Don Eyles sent a memo" | LUM88.txt: From D. Eyles, June 11, 1969, "LUMINARY Anomaly #64" | OK | |
| "five weeks before launch" | 11 June -> 16 July = 35 days | OK | |
| "Due to some stupid coding in the 'master ignition routine'" | LUM88 line 1 | OK | |
| "The line could, in the wrong second, leave ..." | LUM88: restart anywhere "between P63 commanded ignition and throttle-up (26 seconds ...)" | IMPRECISE | "a restart in the wrong 26 seconds could leave ..." |
| "along with about two dozen other known faults" | catalogue rows 1-25; report dates: LNY-89 23 Jul, LNY-91 31 Jul, PCR 848 23 Jul (post 04), Memo #108 overflow "discovered recently" (22 Aug) | IMPRECISE | At least 4 of the 25 were found during or after the flight, so not "known" at launch. Say "about two dozen other faults, most already known" (same for subtitle "MIT knew about them ... gave the crew workarounds"). |
| LNY numbering, form asks what goes wrong/crew sees/avoid/recover/disposition | MSC Form 1409 fields 1.5-2.7 (LNY-63/64/89 images) | OK | |
| "Apollo 11 flew revision 99"; "Apollo 12 flew revision 116" | LNY-89 "LNY 99 Rev 1"; LUM108 "LUMINARY 1B is Revision 116" | OK | |
| "MIT's memos list 37 repairs" | catalogue line 103: FIX 29 + FIX-PCR 8 = 37 (our classification) | IMPRECISE | "By our classification, MIT's memos list 37 repairs" (37 is a catalogue kind count, not a number MIT gives). |
| "for 23 of them the code being repaired is in the program Apollo 11 carried" | catalogue line 103: YES 23 items (25 rows) | OK | Post later says "4 of the 25 flown faults": add a clause that 23 items = 25 faults (two items repair two anomalies each), as the methods page does. |
| "Twenty-six seconds after ignition, a scheduled task throttled it up" | LUM88 "(26 seconds, or ZOOMTIME, later)" | OK | |
| "navigation loop that ran every two seconds" | SERVICER 2-s cycle; LUM88 "SERVICER loop"; LNY-90 "once per two seconds" | OK | |
| Code excerpt, "first three ... connect the landing guidance. The next two throttle up ... The last three, labeled P40ZOOMA" | L99 BURN 573-596 | OK | (elision hides `TCF P40ZOOMA` and P40ZOOM; acceptable) |
| "the restart table resumed a task called ZOOM" | L99 RESTART_TABLES 172-174 `3.3SPOT -GENADR ZOOMTIME / -2CADR ZOOM` | OK | |
| "requires the following 16 keystrokes: V21 N 1 E 1252 E 2462 E" | LUM88 | OK | |
| "First, throttle up by hand, on time to the second." | LUM88: "closely on time, better slightly early than late ... no more than a 3 second delay is safe" | IMPRECISE | "within about three seconds" |
| "The slightest mistake makes havoc." | LUM88 | OK | |
| "about 40 seconds later the guidance equations will command the LM to thrust downwards." | LUM88 step 3 | OK | |
| "listed in a memo of 7 July 1969 as 'Anomalies LNY-63 and LNY-64 were repaired.'" | LUM91 (Schulenberg, 7 July 1969), Rev 100 item 9 | OK | |
| "Apollo 11 launched nine days later with revision 99" | 7 -> 16 July = 9 days | OK | |
| L116 ZOOM: "checks which program is running and, in the landing, sets a flag" | L116 BURN 548-557 (`CHECKMM / DEC 63`, `UPFLAG ZOOMFLAG`) | OK | |
| "Ignition came at 102:33:05 mission time, about 4:05 PM Eastern on 20 July" | blog/04 table (Mission Report Table 5-I): 102:33:05 = 4:05:05 PM; launch 9:32:00 AM EDT 16 July + 102:33:05 = 4:05:05 PM EDT 20 July | OK | |
| "The first restart came with the first 1202 alarm at 102:38:22, five minutes after the window had closed" | blog/04 table: 102:38:22 First 1202; window closes 102:33:31 -> 4 min 51 s | OK | |
| "The same line caused a second fault, LNY-63, found by someone outside MIT." | LNY-64 image: C. Schulenberg 4/28/69, rev 97, "Anomaly pointed out in TRW memo, entitled Questional Items in LUMINARY 97 Listing (A-201, 4/23/69)", cause "Programmer Error." | IMPRECISE (misleading) | LNY-64 came from the same TRW memo and same date as LNY-63. As written, readers infer Eyles/MIT found LNY-64. Say both were pointed out by TRW on 23 April; Eyles's June memo was the crew workaround. |
| TRW "a contractor hired to check MIT's work" | LNY-79: "TRW (MPAD A-200)", "TRW ... runs for Landing Analysis Branch (FM-2) under TRW Task A-200"; LNY-63 "(A-201, ...)" | OK (hired by NASA) | Optionally "hired by NASA". |
| Memo title "Questionable Items in LUMINARY 97 Listing." | LNY-63 1.6 (image) | OK | |
| "read the printed listing of revision 97" | inferred from title; LNY-63 revision 97 | OK | |
| "MIT's report on it, dated 28 April 1969 ... 'Programmer Error.'" | LNY-63 1.3 "4/28/69", 2.1 | OK | |
| "books a throttle-up task under the name P40ZOOM (line 488)" | L99 BURN 486-488 `TC WAITLIST / EBANK= / 2CADR P40ZOOM` | OK | |
| KILLTASK ZOOM lines 639-640 | L99 BURN 639-640 | OK | |
| "within a few seconds of ignition instead of at the nominal time." | LNY-63 1.5 | OK | |
| "Possible loss of attitude control." | LNY-63 2.3: "Possible loss of attitude control, if trim gimbal is located too far from center-of-gravity." | IMPRECISE | Quote is cut mid-sentence with a full stop; add "if the trim gimbal is too far from the centre of gravity" or use "...". |
| "wait at least 12 seconds before keying PROCEED" | LNY-63 2.4 "Wait at least a total of 12 seconds between the time the flashing V97N40 first appears and the time a PROCEED is keyed" | OK | |
| "Revision 100 fixed both bugs." | LUM91; LNY-63/64 closing "FIXED memo 91" | OK | |
| "On 23 July 1969 ... B. McCoy of MIT filed LNY-89"; "three days after the landing"; "on its way home" | LNY-89 image 1.1, 1.3 "23 July '69"; landing 20 July, splashdown 24 July | OK | |
| "Under 'Description of run' the form says, 'Flight of Apollo 11'" | LNY-89 1.6 | OK | |
| "loaded on the pad as the largest number"; P27 uplink; "bring the old one to the present time" | LNY-89 1.6 "pad-loaded as pos-max ... to bring the old vector to present time" | OK | |
| Guard asks only whether in P00 (MODREG), lines 762-766 | LNY-89 2.1 "checks only for MODREG = 0"; L99 INTEGRATION_INITIALIZATION 762-766 | OK | |
| "MIT's support team at Mission Control in Houston recognized" | LNY-89 2.2 | OK | |
| "stop the integration with Verb 96, select P00, and send the uplink again" | LNY-89 2.3 "Time: V96E needed to stop integration, select POO and uplink again." | OK | |
| "Do not select POO or V96 prior to uplink in power up sequence." | LNY-89 2.4 | OK | |
| "Fix for 1B" | LNY-89 2.7 | OK | |
| L116 flag set only in P00, comment lines 749-753 | L116 INTEGRATION_INITIALIZATION 749-753; POOHFLAG set at 293 (P00 integration), cleared FRESH_START 860 | OK | |
| "the only bug on our list that an MIT report says happened during the flight" | catalogue rows; no other report says so | OK (narrowly) | See PCR 848 below. |
| "It cost some minutes and an extra uplink." | LNY-89 says only "Time" | UNSUPPORTED (minutes) | "It cost time and an extra uplink." |
| LNY-79: TRW reported late redesignation or LR noise spike, last minute of approach phase, roll rock | LNY-79 image (K. W. Krause, TRW, 6-20-69); LUM97 "(P64 TGO > -70) ... attitude oscillations in roll" | OK | |
| "Eyles's memo ... dated 16 July 1969, the day Apollo 11 launched" | LUM97 | OK | |
| "No change in the deadband for the landing; and no change in the guidance equations was recommended for the program that would fly Apollo 11." / "delivered ... at the flight software readiness review" | LUM97 ("delivered by George at the FSRR") | OK | |
| "The change came in the next program" | LUM97 "3° deadband in P64 only, this change is being made for Luminary IB" (0.3°) | OK | |
| "Armstrong switched to P66" | ALSJ / blog/04 | OK | |
| Memo of 22 August 1969: "one two-second interval during Ascent", "indeterminate control (?)", "is considered highly improbable", "It also existed in Luminary 1A" | LUM108 (McCoy, 22 Aug 1969) | OK | (memo says "DAP state estimator"; post's "ascent control system's estimator" acceptable) |
| "Crews in NASA and Grumman simulators often saw one fault" | catalogue row 14, Memo #80: "frequently been observed on NASA and Grumman simulators" | IMPRECISE | Memo says simulators, not crews: "NASA and Grumman simulators often showed ...". |
| "None of these bugs touched the landing" (draft box); "The flight never produced those conditions, apart from the uplink in LNY-89"; "Each fault was fenced in ... covered it until a fix" | catalogue row 24 = PCR 848 "Prevent RR ECDUs from Stealing LGC Memory Cycles" (dated 23 July 1969, blog/04 l.151, the fix for the landing's 1202 cause); row 15 LNY-76 Noun 60 in P66 ("Apollo 11 flew P66"); LNY-91 (31 July) and Memo #108 overflow found after flight, no pre-flight workaround | WRONG | PCR 848 is one of the 25 flown faults and its condition (RR switch not in LGC) did occur during the landing: that is the 1202 story of post 04. Drop "None of these bugs touched the landing"; say the one that touched the landing is told in Program Alarm, and qualify "fenced in" to the faults known before launch. |
| "Two of the flown faults were clashes like this" | catalogue rows 1 (LNY-66), 5 (LNY-74); row 22 LNY-81 is shared cells under one name (sample-sort l.127) | OK | |
| Table: C1 2 / 57 | RESULTS.md, score.json | OK | |
| Table: C2 "the same 2" / 27 | RESULTS: C2a 6 + C2b 21 = 27; registered score C2a 1/2 (LNY-63), C2b 0/2; AMENDMENT-1 reads C2b -2CADR ZOOM as LNY-64 | OK (by reading) | Footnote "one by the registered rule, the second on reading (methods)". |
| Table: C3 "2 (the radar-test and alignment clashes)" / 1,332 | RESULTS C3 designed-for 2/2 (LNY-66 radar-test storage, LNY-74 P57 alignment) | OK | |
| "All three: 4 of 25 / 1,416" | 57+6+21+1332 = 1,416; designed-for rows 1,5,6,7 | OK | |
| "in Apollo 12's program those flags are gone" | RESULTS control table: many LNY-66/74 C3 flags "stays" (ATP/LMVEL, LMPOS/PRATE, VSUN pairs ...); AMENDMENT-1 "the defining pairs ... are gone" | IMPRECISE | "the flags that pinpoint them are gone". |
| "the other 21 known faults ... none of the three checks found any of them" | RESULTS registered held-out: C1 2/23, C3 7/23; AMENDMENT-1 reads all as coincidences -> 0 of 21 | OK (by reading) | Say "on reading, none" (methods explains). |
| "They were mistakes of logic and timing" | REGISTRATION: rows 18 and 19 are "not coding faults" (design choice, missing mode setting); LNY-81 is a shared-cell clash | IMPRECISE | "Most were mistakes of logic and timing; two were design choices". |
| "We read a random 65 of them" | sample-sort: 20+5+20+20 = 65, drawn from the 1,348 flags outside the key, up to 20 per check | OK | Optional: "65 of the flags outside the key". |
| "One was a real hazard ... Fifty-eight ... six" | sample-sort tallies: 1 / 58 (20+5+19+14) / 6 | OK | |
| "2,048 words of erasable memory" | erasable 0-3777 octal (tools/erasable_map.py docstring) | OK | |
| "on purpose, hundreds of times" | memory/summary.json Luminary099: 623 multi-tenant cells, 191 disjoint overlays, 1,029 cells with >1 name | OK | |
| "four of the 25 flown faults" / "The other 21" | as above | OK | |
| Sources: Memo #88/#91/#97/#108 authors, titles, dates; LNY-63 Schulenberg 28 Apr; LNY-89 McCoy 23 Jul | memo texts; report images | OK | |
| Methods: "LUMINARY memos #87-#108" | catalogue also uses Memo #80 (row 14, ACB L2) | IMPRECISE | "#80 and #87-#108". |
| Methods: "LNY-58 to LNY-92" | catalogue: reports 58-91 + 79; 92 is list end (not used) | OK | |
| Methods: "37 items are repairs; for 23 of them (25 rows, since two items each repair two anomalies)" | catalogue line 103 | OK | |
| Methods: "REGISTRATION.md, committed (7a253dc) before any checker was written" | git: 7a253dc 15:00:50 adds only REGISTRATION.md; tools/modern_checks.py first added b2aca91 15:13:28 | OK | |
| Methods: "matches yaYUL's listing for all 1,464 symbols compared" | memory/summary.json compared 1464, mismatches 0 | OK | |
| Methods: "C1 57, C2a 6, C2b 21, C3 1,332; 1,416 ... Luminary 116: 57, 5, 21, 1,313" | RESULTS.md | OK | |
| Methods: "LNY-64's restart-table cause was flagged by C2b but falls outside the key's line range" | AMENDMENT-1; RESULTS_TABLES 174 | OK | |
| Methods: "65 flags ... random.Random(1969) ... 1 real hazard, 58 harmless, 6 undecided" | sample-sort.md | OK | |
| Methods: "Two interpretive store operands were unresolved" | RESULTS: "interp SSP unresolved 2" | OK | |
| Methods: "and four rely on a guess about the push-down list" | RESULTS write-form tables (099 and 116) and flags-Luminary099.json info: no "pushdown-guess" rows at all; the 4 starred forms (STODL* 3, STOVL* 1) are indexed stores, not guesses | WRONG | Delete "and four rely on a guess about the push-down list" (or replace with "no operand needed the push-down guess"). |

## Must fix

1. "None of these bugs touched the landing" (draft box) and "The flight never produced those conditions, apart from the uplink in LNY-89": WRONG. Row 24, PCR 848 (RR CDUs stealing memory cycles), is one of the 25 flown faults and is the cause of the landing's 1202 alarms (post 04). Also LNY-76 (Noun 60 in P66) was in code Apollo 11 ran. Reword; point to Program Alarm.
2. LNY-63/LNY-64 attribution: both were pointed out by the same TRW memo (A-201, 23 April 1969) and both reports are Schulenberg, 28 April 1969. "a second fault, LNY-63, found by someone outside MIT" implies LNY-64 was MIT's own find.
3. Methods: "four rely on a guess about the push-down list" is not in the data (0 push-down-guess lines). Delete.
4. "about two dozen other known faults" / subtitle "MIT knew about them": LNY-89, LNY-91, PCR 848 and the Memo #108 overflow were found during or after the flight. Qualify.
5. "It cost some minutes": report says only "Time".

Should fix: "on time to the second" (memo: within 3 s); "Possible loss of attitude control." cut mid-sentence; "those flags are gone" (only the pinpointing ones); "mistakes of logic and timing" (two of 21 are design choices); "37 repairs" is our classification; 23 items vs 25 faults explained in the post; "Crews in ... simulators"; methods memo range omits #80.
