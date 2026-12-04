---
title: "Program Alarm"
subtitle: "The Apollo 11 landing, second by second: what overloaded the computer, why it kept flying, and how close it came"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 04). Planning copy, kept in the repo.
Companion piece: 03-math-in-slices.md (how the scheduler works). Interactive: ../emulator/landing.html.
The timeline table is generated (MET -> Eastern) from the Mission Report, the ALSJ transcript and Eyles; see blog/README.md.
"EDITOR" notes are for us and come out before publishing.
-->

> **Draft.** Event times are from the Apollo 11 Mission Report (Table 5-I, "Lunar descent event times", p. 5-13) unless marked. Crew words are from the Apollo Lunar Surface Journal transcript, whose times can run several seconds off. Margins and the cause come from Don Eyles, one of the landing software's authors. Job priorities are checked against the 1969 code.

## The short version

On 20 July 1969, about seven minutes before touchdown, the lunar module's computer started raising program alarms: 1202, 1202, 1201, 1202, 1202. Each one meant the computer had more work queued than it had room to hold. Each time it dropped everything, restarted the essential work from a checkpoint within a fraction of a second, and kept flying. Mission Control said "Go" five times, and Eagle landed at 4:17:40 PM Eastern.

The cause was a radar switch in a reasonable position and a power-supply flaw nobody had fixed. The trigger was a display Buzz Aldrin called up to check the landing radar.

## At a glance

| | | Source |
|---|---|---|
| Program alarms during the descent | **5** in 4 min 36 s (102:38:22 to 102:42:58) | Mission Report, Table 5-I |
| Computer time lost to the radar's counters | about **13%**; at most **13.36%** in Grumman's later tests | Eyles |
| Counter pulses | up to **6,400 per second** for each of two angles | Mission Report §16.2.5; Eyles |
| Cost of each pulse | one memory cycle, **11.72 µs** | Mission Report §16.2.5 |
| Spare computer time | over 15% in braking; about 13% with radar data; 10% or less with Noun 68 up; under 10% in P64 | Eyles |
| Job slots | 8 core sets, 5 VAC areas | [code](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L386-L395) |
| Time in P66 before landing, with no alarms | 2 min 18 s (MR); Eyles says 2 min 20 s | Mission Report; Eyles |
| Landing | MET 102:45:40, **4:17:40 PM EDT**, 20 July 1969 | Mission Report |

**Factoids**

- The rendezvous radar, used to find the command module, had nothing to do during the landing. It was on so it would be warm if the crew had to abort back to orbit, and its switch was in AUTO (while the lunar module could track the command module) or SLEW (at other times), "simply to keep the antenna from moving uselessly" (Eyles).
- The interface document said the two 800 Hz power supplies must be "frequency locked". It did not say "phase synchronized". The phase between them depended on the instant the computer was switched on. The problem was found in launch-site testing of LM-3 and documented, but never fixed (Eyles).
- Eyles, who once called it a "checklist error" himself, wrote in 2004 that this is wrong: the switch settings "should not have caused any problem". The fault was in that interface document.
- The display that tipped it over was Verb 16 Noun 68, not a telemetry view. It showed range, time to the next phase, and DELTAH, the gap between radar altitude and computed altitude. Its refresh job ranked 30, above navigation's 20.
- Aldrin worked it out in real time: "Same alarm, and it appears to come up when we have a 16/68 up" (102:39:14).
- Steve Bales, the guidance officer who called "Go", was 26. He had taken part in a recent review that judged 1202 a "go" unless it occurred too often or the trajectory went wrong (Eyles). Jack Garman of NASA and Russ Larson of MIT backed him from the back room. Garman's own account: they had a handwritten list of every alarm "under the glass on the console"; Bales asked "What is it?", Garman checked the list and told him "As long as it doesn't reoccur, it's fine", and Bales, looking at the rest of the data, made the call ([Garman oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), 2001, pp. 21-25). Larson gave a thumbs-up; according to Eyles, he later said he was too scared to form words. <!-- EDITOR: Larson's part rests on Eyles alone (plus MIT Museum's Hack the Moon, which likely follows Eyles). --> <!-- OWNER (fact-check 2026-12-03): no first-hand Larson account found; keep it attributed to Eyles or find a primary source. -->
- Armstrong's heart rate rose from 120 to 150 during the alarms (Eyles, citing the Mission Report). The Mission Report's own text says it "ranged from 100 to 150 beats/min during descent" (§12.1, pp. 12-1 to 12-2). <!-- OWNER (fact-check 2026-12-03): which numbers to lead with. Eyles's 120 is presumably read off the Mission Report's Fig. 12-1 for the alarm period; the report's text gives 100 to 150 for the whole descent. -->

## Watch it

<iframe src="../emulator/landing.html" title="Apollo 11 landing replay" style="width:100%;height:1600px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the replay full screen](../emulator/landing.html). It runs the scheduler model from [Math in Slices](03-math-in-slices.md) through the last eight minutes of the descent, on the mission clock. It is given only what the crew and programs did. **It is never told when to alarm.**

## The sequence

| MET | Eastern (EDT) | What happened | Source |
|---|---|---|---|
| 102:20:53 | 3:52:53 PM | Landing radar switched on. | Mission Report |
| 102:32:58 | 4:04:58 PM | Propellant-settling firing starts. | Mission Report |
| 102:33:05 | 4:05:05 PM | **Descent engine ignition.** Program P63, braking phase. The rendezvous radar switch is not in LGC (AUTO or SLEW, per Eyles); its counters are draining about 13% of the computer. | Mission Report |
| 102:36:57 | 4:08:57 PM | Yaw to face up, windows toward space (Eyles: begun 102:36:55). | Mission Report |
| 102:37:51 | 4:09:51 PM | **Landing radar data good.** Radar processing cuts spare time to about 13%. | Mission Report |
| ~102:38:05 | ~4:10:05 PM | **Aldrin keys Verb 16 Noun 68** to watch DELTAH, the radar-versus-computer altitude gap (about −2,900 ft). Spare time drops to 10% or less. (Time approximate: "about five minutes into the burn".) | Eyles |
| 102:38:22 | 4:10:22 PM | **Alarm 1202** (first). Restart drops Noun 68; the display returns to Noun 63. Aldrin keys Verb 5 Noun 9 to read the code. | Mission Report |
| 102:38:26 | 4:10:26 PM | Armstrong: "Program Alarm." … 102:38:30: "It's a 1202." | ALSJ |
| 102:38:42 | 4:10:42 PM | Armstrong: "Give us a reading on the 1202 Program Alarm." | ALSJ |
| 102:38:45 | 4:10:45 PM | Radar updates enabled (Aldrin keys 57, after Houston approves DELTAH). | Mission Report |
| 102:38:50 | 4:10:50 PM | Below 30,000 ft and 2,000 ft/s: radar velocity updates begin. | Mission Report |
| 102:38:53 | 4:10:53 PM | Duke: "We're Go on that alarm." | ALSJ |
| ~102:38:47 | ~4:10:47 PM | Aldrin calls up Verb 16 Noun 68 again and watches DELTAH fall to 900 ft. (Time approximate.) | Eyles |
| 102:39:02 | 4:11:02 PM | **Alarm 1202** (second). Restart drops Noun 68 again. | Mission Report |
| 102:39:14 | 4:11:14 PM | Aldrin: "Same alarm, and it appears to come up when we have a 16/68 up." | ALSJ |
| 102:39:31 | 4:11:31 PM | Throttle recovery, on schedule: guidance is working. | Mission Report |
| 102:41:32 | 4:13:32 PM | **High gate: program P64.** Landing-site redesignation logic leaves less than 10% spare even with no display. | Mission Report |
| 102:41:37 | 4:13:37 PM | Landing radar antenna to position 2. | Mission Report |
| 102:41:53 | 4:13:53 PM | Attitude hold for a handling check; back to automatic at 102:42:03. | Mission Report |
| 102:42:18 | 4:14:18 PM | **Alarm 1201** (third): no VAC area. Eyles gives 102:42:17. | Mission Report |
| 102:42:25 | 4:14:25 PM | Duke: "Roger. 1201 alarm. We're Go. Same type. We're Go." | ALSJ |
| 102:42:43 | 4:14:43 PM | **Alarm 1202** (fourth). | Mission Report |
| 102:42:58 | 4:14:58 PM | **Alarm 1202** (fifth, last), at about 770 ft, sinking 27 ft/s (Eyles). | Mission Report |
| 102:43:09 | 4:15:09 PM | Landing point redesignation. | Mission Report |
| 102:43:13 | 4:15:13 PM | **Attitude hold:** Armstrong takes manual attitude control to fly past a boulder field (Eyles: 102:43:08, 650 ft). Less computing. | Mission Report |
| 102:43:22 | 4:15:22 PM | **Program P66**, rate of descent (Eyles: 102:43:20, 430 ft). Lighter still. No more alarms. | Mission Report |
| 102:44:28 | 4:16:28 PM | Low fuel-level sensor light ("Red-line low-level sensor light"). | Mission Report |
| 102:45:40 | 4:17:40 PM | **Landing.** Engine off. Aldrin: "Contact Light." | Mission Report |
| 102:45:58 | 4:17:58 PM | Armstrong: "Houston, Tranquility Base here. The Eagle has landed." | ALSJ |

## 1. The setup: a switch, and a flaw on paper

<!-- EDITOR: open on the rendezvous radar: an instrument for finding the mothership, switched on during a landing it had no part in. -->

The rendezvous radar's angle sensors report through coupling data units, which turn resolver signals into pulses the computer counts. With the mode switch in LGC, the computer's own 800 Hz supply powered the sensors. In AUTO or SLEW, another assembly's supply did, matched in frequency but not in phase. The data units then saw an angle that made no sense and "slewed" digitally, sending a nearly constant stream of count pulses, up to 6,400 a second per angle (Mission Report §16.2.5).

Each pulse stole one memory cycle from whatever the computer was doing. At full rate that is about 15% of the machine; Eyles's team assumed 13% at the time, and Grumman's later tests put the maximum at 13.36%. Nothing in the software could see this happening. Time simply vanished.

## 2. Inside the computer: the descent's jobs

These are the jobs that were running during the landing, as Eyles lists them, with priorities checked in the code:

| Job | Priority | Needs a VAC area | What it does | Code |
|---|---|---|---|---|
| SERVICER | 20 | yes | navigation, guidance, throttle and autopilot commands, display | [SERVICER.agc:184](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L182-L187) |
| MAKEPLAY | 20 | yes | display job | [DISPLAY_INTERFACE_ROUTINES.agc:749](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/DISPLAY_INTERFACE_ROUTINES.agc#L749-L754) |
| 1/GYRO | 21 | no | gyro drift compensation, "PRIO GREATER THAN SERVICER" | [IMU_COMPENSATION_PACKAGE.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/IMU_COMPENSATION_PACKAGE.agc#L111-L114) |
| LRHJOB | 32 | no | landing radar altitude read; sleeps "ABOUT 95MS" | [SERVICER.agc:690, 1546](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1544-L1547) |
| LRVJOB | 32 | no | landing radar velocity read; sleeps "ABOUT 500 MS" | [SERVICER.agc:1400, 1493](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L1482-L1494) |
| CHARIN | 30 | no | one job per keystroke | [KEYRUPT,_UPRUPT.agc:51](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/KEYRUPT,_UPRUPT.agc#L51-L54) |
| HIGATJOB | 32 | yes | swings the landing radar antenna at high gate, once | [SERVICER.agc:718-721](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L706-L721) |
| MONDO | 30 | no | refreshes a Verb 16 monitor display | [PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:2398](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L2392-L2409) |

SERVICER was by far the longest, and it ranked lowest, so it got whatever time was left.

## 3. Stubs: how a 3% display caused a pile-up

Every two seconds a timed task read the accelerometers and asked for a new SERVICER, on time, whether or not the last one had finished. With spare time below the radar's drain, SERVICER stopped finishing. Each unfinished copy kept its core set and VAC area while the next one started. Eyles calls the leftovers "stubs". After a few beats the slots were full, and the next request failed: alarm 1202 when no core set was left, 1201 when no VAC area was.

## 4. The restart that saved the landing

The alarm led straight into a software restart. The restart freed every slot, then rebuilt only the jobs that had registered a checkpoint, which meant the newest SERVICER. The stubs were gone. So was the Noun 68 display, which had no checkpoint, and that is why the crew saw the screen jump back to Noun 63. Eyles: "the problem fixed itself." A recovery scheme built for hardware glitches had turned into a way to shed load.

## 5. P64: the alarms come back

At high gate the landing program changed to P64. Its new logic for redesignating the landing site left less than 10% spare even with no display, below the 13% drain. Three alarms came in 40 seconds. What stopped them was Armstrong's own flying: at 102:43:08 he switched the autopilot to attitude hold to steer past a boulder field, and at 102:43:20 he entered P66, where he set the descent rate and the computer held it. Both needed less computing. He flew the last 2 minutes 20 seconds in P66, with no alarms; the last alarm had come 2 minutes 42 seconds before touchdown.

## 6. Model versus flight

The replay gets the order and timing; it does not get the alarm code.

| | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Flight | 1202 at 38:22 | 1202 at 39:02 | 1201 at 42:18 | 1202 at 42:43 | 1202 at 42:58 |
| Model | 1201 at 38:18 | 1201 at 38:58 | 1201 at 42:10 | 1201 at 42:40 | 1201 at 43:10 |

All five come within about 12 seconds of the record, and none come after P66. But the model runs out of VAC areas first (1201) where the flight mostly ran out of core sets (1202). Each unfinished navigation copy holds one of each, so which runs out first depends on how long the small jobs hold slots at that instant, and the code does not time that.

The model is also very sensitive to the spare-time numbers. Eyles gives "perhaps 13%" once radar data comes in. At 13.2% the model alarms constantly with no display up, which the flight did not, so the replay uses 14.7%. One point of spare time is the difference between a quiet computer and an alarm every ten seconds.

## 7. Afterward

- For the ascent from the Moon, two checklist changes kept the rendezvous radar off during the ascent firing and stopped the computer producing altitude data for telemetry, "to prevent computer overload during ascent, as had occurred during descent" (Mission Report §13.1, p. 13-1).
- The descent checklist was changed for later missions, and the software gained a check: if the radar switch was not in LGC, zero the radar counters (Eyles; PCR-848, "Prevent RR ECDUs from Stealing LGC Memory Cycles", Luminary 1B, July 1969).
- Allan Klumpp found a subtler danger ([Luminary Memo #140](https://www.ibiblio.org/apollo/Documents/LUM140_text.pdf), 4 March 1970). With the computer losing more than 8% of its time, a new SERVICER pass could start before the old one finished, "leaving the current job lurking in the background"; the leftover jobs could then "issue attitude commands which are valid at a time considerably prior to issuance", and in that range they could pile up through P64 without ever raising an alarm. His worst case: "the LM could suddenly pitch back to around 45°." The fix flown from Apollo 13 dropped an occasional whole SERVICER pass to catch up (Eyles); the Virtual AGC change list places it in P66: A. Klumpp, PCR-1013, "Multiple Servicers Avoidance in P66", 2 February 1970, effective Luminary 1C.

## Myths, checked

- **"A telemetry view was left open."** No. Noun 68 was a crew display, keyed by Aldrin to check the radar. The real drain was the rendezvous radar's counters.
- **"The computer crashed."** No. Each alarm triggered a planned restart that kept guidance running.
- **"It was a checklist error."** The switch setting was intended. The fault was an interface document that required matching frequency but not phase (Eyles).
- **"The AGC had seven job slots."** That is the command module. The lunar module had eight; even the Executive's comment says seven.
- **1201 and 1202 swapped.** 1201 is no VAC area, 1202 is no core set ([EXECUTIVE.agc:151-152, 212-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L206-L213)).

## Before publishing

- [x] Bales and Garman confirmed by Garman's NASA oral history (27 March 2001, pp. 21-25), now cited.
- [ ] Larson's thumbs-up and "too scared" rest on Eyles only (Hack the Moon likely follows him): find a primary source (Mindell, *Digital Apollo*; Kranz) or keep it attributed to Eyles.
- [x] 2 min 18 s (Mission Report: P66 at 102:43:22, landing 102:45:40) and Eyles's 2 min 20 s (his P66 time 102:43:20) both measure time in P66. Fixed the section 6 sentence that called it the alarm-free time: the last alarm (102:42:58) came 2 min 42 s before landing.
- [x] Mission Report pages: Table 5-I is p. 5-13 (PDF p. 62), "Lunar descent event times" (not an alarms table; it lists the alarms); §16.2.5 is pp. 16-12 to 16-13 (PDF pp. 291-292). Links added.
- [ ] Keying times for Noun 68 are estimates; say so on the page (done in the table) or find a better source.
- [x] Klumpp's finding read in the source (Luminary Memo #140, 4 March 1970) and cited; the "8½%" upper bound is confirmed on the scan (fact check 2026-12-03).
- [ ] Photos or figures: Eyles's figures are his; ask or link, don't copy.

## Sources

- *Apollo 11 Mission Report*, MSC-00171, NASA, 1969: [Table 5-I, lunar descent event times, p. 5-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=62); [§16.2.5, computer alarms during descent, pp. 16-12 to 16-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=291); [§13.1, checklist changes, p. 13-1](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=269); §12.1, crew heart rates, pp. 12-1 to 12-2.
- Jack Garman, [NASA Johnson Space Center oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), 27 March 2001. <!-- UNVERIFIED (fact-check 2026-12-03): not re-read (archive.org refuses automated fetching); spot-check by hand. -->
- Allan Klumpp, [LUMINARY Memo #140](https://www.ibiblio.org/apollo/Documents/LUM140_text.pdf), "A Collection of the Known Manifestations of Time Loss in Luminary Revision 131 and LM131 revision 001", 4 March 1970.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), 2004.
- Apollo Lunar Surface Journal, [Apollo 11 landing transcript and commentary](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html).
- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca; file names and line links are that commit's.
