---
title: "Program Alarm"
subtitle: "Why did the computer raise five alarms, and why did it keep flying?"
---

<!--
DRAFT for gitgalaxy.io: series post 6 (Part 2, "The landing"), file 04. Planning copy, kept in the repo.
Revised 2026-12-04 after four reviews (blog/reviews/post06-program-alarm-2026-12-04.md) and the owner's outline
(blog/outlines/part2-3-landing-and-failure.md, "Post 6"). Split agreed with post 5: post 5 owns the mechanism
(READACCS, core sets and VAC areas, the restart, the seven-slots comment); this post owns the day.
Interactive: ../emulator/landing.html. Timeline times: Mission Report Table 5-I, ALSJ, Eyles; see blog/README.md.
"EDITOR" notes are for us and come out before publishing.
METHODS PAGE (moved out of the body):
- Drain arithmetic: 2 angles x 6,400 pulses/s x 11.72 us = 15.0% (Mission Report 16.2.5); Grumman's measured maximum
  13.36% (Eyles); Eyles's team assumed 13%. Eyles's margins (spare duty cycle before the drain): over 15% in braking
  before landing-radar lock; perhaps 13% after; 10% or less with V16N68; under 10% in P64.
- Descent jobs and priorities (octal): SERVICER PRIO20 via FINDVAC (SERVICER.agc:106-109); 1/GYRO PRIO21 (IMU_COMPENSATION
  _PACKAGE.agc:111); CHARIN and MONDO at CHRPRIO = OCT 30000 (PINBALL :3428, :2398-2399; MONDEL 144 = 1 s, :2409);
  LRHJOB, LRVJOB PRIO32 (SERVICER.agc:690, 1400; sleeps "ABOUT 95MS" :1546, "ABOUT 500 MS" :1493); HIGATJOB PRIO32
  FINDVAC (:718-721); MAKEPLAY runs one above its caller's priority, a VAC job only for flashing displays, and raises
  itself to PRIO33 after waking (DISPLAY_INTERFACE_ROUTINES.agc:749-755, 842-855).
- Model: spare time 14.7% after radar data (13.2% alarms constantly with no display); runs and assumptions on the
  "How we measured" page. Alarm-code miss 0/5.
- Restart: ENEMA -> STARTSB1/STARTSB2 frees core sets and VAC areas, kills monitor (FRESH_START_AND_RESTART.agc:516-559),
  restarts every restart group with a phase recorded; Eyles: "terminated functions that had not been restart protected
  because they were not deemed critical - including the DELTAH monitor Verb 16 Noun 68."
- Go calls (ALSJ, per expert review 2026-12-04): 102:38:53 "We're Go on that alarm."; 102:39:17 "Roger. Copy." and
  (102:39:20) "We'll monitor your Delta-H"; 102:42:25 "We're Go. Same type. We're Go."; 102:42:41 "Roger. 1202. We copy it."
-->

<p class="track">The flight · 1 of 4</p>

> **Draft.** Event times are from the Apollo 11 Mission Report (Table 5-I, p. 5-13) unless marked, given as mission elapsed time (hours:minutes:seconds since launch) and US Eastern time. Crew words are from the Apollo Lunar Surface Journal transcript, whose times can run a few seconds off. Margins and the cause come from Don Eyles, one of the landing software's authors. Code links go to Luminary 099, the program that flew (Virtual AGC transcription, commit b2608ca).

![Powered descent, Apollo 11, mission time 102:38:22, Sunday 20 July, 4:10 PM EDT, the first 1202. The command module computer (Comanche 055) is alone in orbit, out of the loop; the lunar module computer (Luminary 099) runs P63 braking, then P64 approach, then P66 rate of descent. A red banner reads PROGRAM ALARM 1202 · "GO".](img/stills/phase-06-alarm.png)

"Program Alarm," Neil Armstrong said, flatly. Four seconds later: "It's a 1202." Then, to Houston: "Give us a reading on the 1202 Program Alarm." *Eagle* was a little over seven minutes from the surface of the Moon. Nobody in the cockpit knew what a 1202 was. The computer's own table of alarms says it in one line:

```
# 01202       * EXECUTIVE OVERFLOW - NO CORE SETS               EXEC
```

<small>[ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 976](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L976)</small>

The computer had more work waiting than it had places to keep it. [Math Against the Clock](16-math-against-the-clock.md) explains how that can happen to this computer in general. On the day, two things filled the places: the angle counters of a radar with no part in the descent, and a flaw in an interface document.

Over the next four and a half minutes the computer raised five alarms: 1202, 1202, 1201, 1202, 1202. Each time it cleared its queue of jobs, restarted the work that had been marked as essential, and went on steering. *Eagle* landed at 4:17:40 PM.

The computer had been told long before the flight to keep going through an overload like this one. Whether to let it was a call for people, and it fell to a guidance officer in Houston.

<figure>
<img src="img/04-dsky-nasa.jpg" width="60%" alt="An Apollo display and keyboard unit: warning lamps at upper left, unlit number displays at upper right, a keypad of 19 keys below.">
<figcaption>The display and keyboard (DSKY) where the alarm codes appeared; the PROG lamp is among the warning lamps at upper left. This unit flew in NASA's F-8 fly-by-wire test aircraft, not on Apollo 11. Photo: NASA/Dennis Taylor, public domain (<a href="https://commons.wikimedia.org/wiki/File:Apollo_display_and_keyboard_unit_(DSKY)_used_on_F-8_DFBW_DVIDS683588.jpg">source</a>).</figcaption>
</figure>

## A radar with nothing to do

The lunar module carried two radars. The landing radar measured height and speed over the ground. The rendezvous radar was for finding the command module again after the landing, and it had no part in the descent. It was switched on so that it would be warm if the crew had to abort back to orbit. Its mode switch sat away from the computer-controlled setting, in AUTO or SLEW, in Eyles's words "simply to keep the antenna from moving uselessly".

Picture two clocks ticking at the same speed but not together. The radar's angle sensors and the computer were like that. With the switch away from its computer setting, the sensors ran on a second power supply, in another box, at the same rate as the computer's own supply but out of step. The document that defined how the two boxes connected required the two supplies to be "frequency locked", and did not say "phase synchronized" (Eyles).

The sensors reported to the computer through counters, and the counters read that mismatch as a nonsense angle. They counted without end, and each count stole a sliver of the computer's time: about 13% in all. The software had no way to see the stolen time. The problem had been found in launch-site testing of an earlier lunar module, LM-3, and written up, "but it was never corrected" (Eyles).

<details class="curious">
<summary>For the curious: how the counters stole the time</summary>

Follow one second of the radar's counters.

**1. Why were the two supplies out of step?** With the switch in its computer setting, the sensors ran on the computer's own 800-cycle power supply. In the other settings they ran on the second supply. The two ran at the same rate, but how far out of step they were depended on the moment each was switched on.

**2. Where did the counts land?** In two words of memory wired to count by themselves. The memory-assignment file names them ([ERASABLE_ASSIGNMENTS.agc, lines 132-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L132-L133)):

```
CDUT            EQUALS  35              # REND RADAR TRUNNION CDU
CDUS            EQUALS  36              # REND RADAR SHAFT CDU
```

Addresses 35 and 36 (octal) sit in a row of such counters: the computer's timers at 24 to 31, the guidance platform's three angles at 32 to 34. When the radar's angle sensor sends a pulse, the hardware adds or subtracts one in the word. No instruction does it. The hardware slips the count in between two of the program's own instructions, and the program is that much later.

**3. How fast did they count?** Up to 6,400 counts a second for each of the two angles (Mission Report §16.2.5): 12,800 a second.

**4. What did each count cost?** One memory cycle, 11.72 microseconds, the time of the computer's simplest instruction. In one second:

| | |
|---|---|
| memory cycles in a second | 1,000,000 µs ÷ 11.72 µs ≈ 85,300 |
| cycles taken by the counters | 12,800 |
| time taken | 12,800 × 11.72 µs = 0.150 s, which is 15% |

**5. Then why "about 13%"?** Grumman's later tests found the most it actually lost was 13.36% (Eyles). That is 0.1336 s ÷ 11.72 µs ≈ 11,400 counts a second, a little under the full rate.

</details>

Eyles, who had once called it a checklist error himself, wrote in 2004 that the switch settings "should not have caused any problem". The fault was in the interface document.

## How small the margin was

Verb 16 Noun 68 was Buzz Aldrin's own check on the landing radar: a display he keyed in himself to compare the radar's height with the computer's (the crew's keyboard-and-display unit is described in [The Fourth Astronaut](06-the-fourth-astronaut.md)).

After the landing radar locked on, the computer had about 13% of its time to spare, and about 10% with the display up, against the rendezvous radar's drain of about 13%. In Eyles's words, "With a 10% margin and a 13% drain, the LGC simply did not have enough CPU time to perform all the functions that were required."

The display job ran ahead of navigation, so navigation could no longer finish each two-second pass before the next one began.

Each unfinished pass kept its place while the next one started, and Eyles calls those leftovers "stubs". Within a few beats every place was taken.

<details class="curious">
<summary>For the curious: one two-second pass, step by step</summary>

Follow one navigation pass with the display up.

**1. What starts a pass?** A short task called `READACCS` that reads the accelerometers. Each time it runs it books itself again two seconds ahead ([SERVICER.agc, lines 81-83](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L81-L83)):

```
GOREADAX        TC      GNUTFAZ5
                CA      2SECS           # WAIT TWO SECONDS FOR READACCS
                TC      VARDELAY
```

`2SECS` is the number 200: the computer's clock counted in hundredths of a second ([FIXED-FIXED_CONSTANT_POOL.agc, line 121](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L121)).

**2. What does it hand on?** The navigation itself is too long for a task, so `READACCS` books it as a job, `SERVICER`, at priority 20 ([SERVICER.agc, lines 106-109](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106-L109)):

```
                CA      PRIO20
                TC      FINDVAC
                EBANK=  DVCNTR
                2CADR   SERVICER        # SET UP SERVICER JOB
```

`FINDVAC` asks the computer's job scheduler for two things at once: a core set and a VAC area, the two kinds of place a job can hold ([Math Against the Clock](16-math-against-the-clock.md) explains both). A pass that has not finished when the next is booked keeps both.

**3. Who goes first?** A priority is a plain number in the top bits of a word, and the larger number runs first ([FIXED-FIXED_CONSTANT_POOL.agc, lines 257-259](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L257-L259)):

```
PRIO20          =       BIT14
HALF            =       BIT14
PRIO30          =       CHRPRIO
```

`BIT14` is octal 20000, so priority 20 is 20000. `CHRPRIO`, the priority of the keyboard's own job, is octal 30000 ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, line 3428](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3428)). The display Aldrin called up ran at that priority, 30, so each time it was due, navigation waited. (Priority 20 is also `HALF`: the same bits read as a fraction are 0.5.)

**4. What did the display add?** Eyles: "When a monitor display such as Verb 16 Noun 68 was added, the margin shrank again, to 10% or less." The display showed DELTAH, the difference between the landing radar's altitude and the altitude the computer had worked out, and a job refreshed it each second.

**5. What is left at the end of the two seconds?** Count the pass in memory cycles of 11.72 microseconds:

| | memory cycles |
|---|---|
| two seconds | 2 s ÷ 11.72 µs ≈ 170,600 |
| spare with the display up, 10% | about 17,100 |
| taken by the rendezvous radar, 13% | about 22,200 |
| short at the end of the pass | about 5,100, which is 0.06 s |

The pass is not finished when `READACCS` books the next one. It becomes a stub, still holding its core set and its VAC area.

</details>

## Act one: braking

<figure class="scroll-x">
<img src="img/04-spare-time.svg" width="100%" alt="Timeline of the Apollo 11 landing from ignition at 102:33 to touchdown at 102:45:40. The computer's spare time starts above 15%, falls to about 13% when landing-radar data arrives, and to 10% or less once Aldrin keys Verb 16 Noun 68, staying under 10% in P64. A dashed line at 13% marks the rendezvous radar's drain; from 102:38 the spare time sits below it, and the five alarms (1202, 1202, 1201, 1202, 1202) fall inside that stretch. In P66 the load eased and no alarm followed.">
<figcaption>Spare time is Eyles's estimate for each stage and is given as a bound (over 15%, 10% or less), not a measurement; the arrows show which way each bound points. Alarm and phase times are from the Mission Report; the two Noun 68 keyings are approximate (Eyles). In P66 Eyles says the load eased but gives no figure. Drawn by <code>tools/fig_spare_time.py</code> from the numbers in this post.</figcaption>
</figure>

| Mission time | Eastern | What happened |
|---|---|---|
| 102:33:05 | 4:05:05 PM | Descent engine ignition; braking program, P63. The rendezvous radar is already draining about 13%. |
| 102:37:51 | 4:09:51 PM | Landing radar data good; spare time falls to about 13%. |
| ~102:38:05 | ~4:10:05 PM | Aldrin keys Verb 16 Noun 68 (time approximate: "about five minutes into the burn", Eyles). |
| 102:38:22 | 4:10:22 PM | **First 1202.** The display jumps back to Noun 63. |
| ~102:38:47 | ~4:10:47 PM | Aldrin calls up Noun 68 again (time approximate, Eyles). |
| 102:38:53 | 4:10:53 PM | Charlie Duke, in Houston: "We're Go on that alarm." |
| 102:39:02 | 4:11:02 PM | **Second 1202.** |
| 102:39:14 | 4:11:14 PM | Aldrin: "Same alarm, and it appears to come up when we have a 16/68 up." |
| 102:39:31 | 4:11:31 PM | The engine throttles down on schedule: guidance is working. |

Each alarm led into a software restart ([Math Against the Clock](16-math-against-the-clock.md) explains what one keeps and what it drops). Displays the crew had asked the computer to keep refreshing were not brought back. The restart switches them off on purpose ([FRESH_START_AND_RESTART.agc, line 559](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L559)),[^monsave] which is why the crew saw Noun 68 vanish and the display fall back to Noun 63. With the stubs and the display gone, the load fell below the drain. Eyles: "the problem fixed itself." Then Aldrin called the display up again, and with it the overload returned: the second 1202 came at 102:39:02.

[^monsave]: The line reads `TS MONSAVE # KILL MONITOR` ([FRESH_START_AND_RESTART.agc, line 559](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L559)).

## Act two: approach

At high gate, 102:41:32, the landing program changed to P64, the approach phase, in which the crew could move the landing site. P64's new logic left less than 10% spare even with no display on the screen (Eyles).

| Mission time | Eastern | What happened |
|---|---|---|
| 102:41:32 | 4:13:32 PM | High gate: approach program, P64. |
| 102:42:18 | 4:14:18 PM | **1201** (Eyles gives 102:42:17). |
| 102:42:25 | 4:14:25 PM | Duke: "Roger. 1201 alarm. We're Go. Same type. We're Go." |
| 102:42:43 | 4:14:43 PM | **1202.** |
| 102:42:58 | 4:14:58 PM | **1202**, the last, at about 770 feet, sinking 27 feet a second (Eyles). |

The 1201 is the 1202's sibling: "EXECUTIVE OVERFLOW - NO VAC AREAS" ([line 975](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L975)), the same overload, but a different kind of space ran out first. This time removing the display could not help, because there was none. In Eyles's words, "Each time, the software restart flushed the Executive queue but could not shed load."

## Act three: Armstrong flies

| Mission time | Eastern | What happened |
|---|---|---|
| 102:43:13 | 4:15:13 PM | Attitude hold: Armstrong takes manual control of the lunar module's attitude to fly past a boulder field (Eyles: 102:43:08, at 650 feet). |
| 102:43:22 | 4:15:22 PM | Rate-of-descent program, P66 (Eyles: 102:43:20, 430 feet). No more alarms. |
| 102:44:28 | 4:16:28 PM | Low-fuel light. |
| 102:45:40 | 4:17:40 PM | **Landing.** Aldrin: "Contact Light." |
| 102:45:58 | 4:17:58 PM | Armstrong: "Houston, Tranquility Base here. The Eagle has landed." |

The load came off because of how Armstrong chose to fly. Switching the autopilot to attitude hold, Eyles writes, was "easing the computational burden", and in P66 the computer only held the descent rate Armstrong set with a switch. The code that hands over to him is four lines:

```
                CA      RODCOUNT        # NO. HAS THE ROD SWITCH BEEN "CLICKED"?
                EXTEND
                BZF     GUILDRET        # NO. CONTINUE WITH AUTOMATIC LANDING.
                TCF     STARTP66        # YES. SWITCH INTO THE ROD MODE.
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, lines 214-217](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L214-L217)</small>

He flew about the last 2 minutes 20 seconds in P66. The last alarm had come 2 minutes 42 seconds before touchdown. His heart rate rose as high as 150 beats a minute.[^p66]

[^p66]: The Mission Report's times give 2 minutes 18 seconds in P66; Eyles has 2 minutes 20 seconds. The Mission Report gives Armstrong's heart rate as ranging "from 100 to 150 beats/min during descent" (§12.1); Eyles, reading the report's chart, puts it at 120 to 150 during this stretch.

## The people on the ground

In Mission Control, the call fell to Steve Bales, the 26-year-old guidance officer. He had taken part in a recent review that judged a 1202 acceptable unless it came too often or the trajectory went wrong (Eyles). Behind him, in a back room, sat Jack Garman of NASA and Russ Larson of MIT. In Garman's own account, they kept a handwritten list of every alarm "under the glass on the console". Bales asked, "What is it?" Garman checked the list and told him, "As long as it doesn't reoccur, it's fine". Bales, looking at the rest of the data, made the call ([Garman oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), 2001, pp. 21-25). According to Eyles, Larson gave a thumbs-up and later said he had been too scared to form words.

The list under the glass was the human copy of decisions written into the program before launch. Every alarm code already had its answer, from carrying on to giving up.

## Model versus flight

<figure class="scroll-x">
<a href="../emulator/landing.html"><img src="img/04-landing-replay-still.png" width="100%" alt="The landing replay at 102:38:26, four seconds after the flight's first 1202. The model's strip chart shows navigation (green) filling almost every moment, hardware stealing 13% of the time, and the model's own first alarm, a 1201, at 38:18. The panel shows alarm 1201, one restart, and 1 of 8 job slots in use."></a>
<figcaption>The replay at 102:38:26. The model's first alarm was a 1201 at 38:18, four seconds before the flight's first alarm, a 1202; the table below lists all five. Tap the picture to open the replay full screen.</figcaption>
</figure>

We built a [replay of the descent](../emulator/landing.html) on the scheduler model from [Math Against the Clock](16-math-against-the-clock.md). We give it the jobs, the crew's keystrokes and the radar's drain on the mission clock, and we do not tell it when to alarm. It does contain one number we tuned to the flight. At Eyles's "perhaps 13%" of spare time, the model raised alarms even with no display on the screen, which the flight did not, so the replay uses 14.7%. Every setting is on [the methods page](methods/06-program-alarm.md).

| | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Flight | 1202 at 38:22 | 1202 at 39:02 | 1201 at 42:18 | 1202 at 42:43 | 1202 at 42:58 |
| Model | 1201 at 38:18 | 1201 at 38:58 | 1201 at 42:10 | 1201 at 42:40 | 1201 at 43:10 |

All five model alarms fall within about 12 seconds of the record, and none comes after P66. Every one is the wrong code, because the model runs out of the other kind of space first. The model's timing follows from its tuned margin, so the match shows that the explanation hangs together. The model did not predict the alarms.

<details class="curious">
<summary>For the curious: 1201 or 1202, and why the model gets the code wrong</summary>

Take the model's first alarm, a 1201 at 38:18, against the flight's 1202 at 38:22.

**1. Where do the two codes come from?** From two searches in the job scheduler, the Executive. A job that asks for a VAC area is checked against the five VAC areas first; then every job looks for a core set ([EXECUTIVE.agc, lines 138-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L138-L213)):

```
FINDVAC2        TS      EXECTEM1        # (SAVE CALLER'S BANK FIRST.)
                CCS     VAC1USE
                TCF     VACFOUND
...
                CCS     VAC5USE
                TCF     VACFOUND
                LXCH    EXECTEM1
                CA      Q
                TC      BAILOUT1
                OCT     1201            # NO VAC AREAS.
...
NOVAC2          CAF     ZERO            # NOVAC ENTERS HERE.  FIND A CORE SET.
                TS      LOCCTR
                CAF     NO.CORES        # SEVEN SETS OF ELEVEN REGISTERS EACH.
...
                LXCH    EXECTEM1
                CA      Q
                TC      BAILOUT1        # NO CORE SETS AVAILABLE.
                OCT     1202
```

`CCS` tests a word and skips ahead by how it compares with zero; a VAC area in use reads zero, so the search falls through it to the next. If all five are in use, the code gives up with 1201. If every core set is in use, it gives up with 1202.

**2. How many core sets?** Eight, although the comment says seven. The search loads `NO.CORES`, the number 7, and counts down with `CCS`, which runs the loop once more on each of 7, 6, 5, 4, 3, 2, 1 and 0. That is eight passes, one per core set.

**3. Who needs what?** A navigation pass, booked with `FINDVAC`, holds one of each. A small job, such as a display, is booked with `NOVAC` and holds only a core set.

**4. What does a 1202 say about that moment?** All eight core sets were in use, and at most five of their jobs could hold a VAC area. So at least three were small jobs holding only a core set. A 1201 says the five VAC areas filled while some core set was free: fewer small jobs were holding on.

**5. Why can't the model get that right?** Which runs out first depends on how long the small jobs hold their core sets at that instant, and nothing in the code sets those durations. The model's small jobs let go sooner than the flight's did.

</details>

<details>
<summary>Myths, checked</summary>

- **"A telemetry display was left running."** No. Noun 68 was a crew display, keyed in by Aldrin to check the landing radar. The drain came from the rendezvous radar's counters.
- **"The computer crashed."** No. Each alarm led to a planned restart, and guidance kept running.
- **"It was a checklist error."** The switch setting was intended; the fault was an interface document that required matching frequency but not phase (Eyles).
- **"The computer had seven job slots."** The lunar module's program for Apollo 11 had eight; a stale comment in the code still says seven ([Two Spacecraft, One Program](11-two-spacecraft-one-program.md)).
- **"Houston said Go five times."** The transcript has Duke's explicit Go after the first alarm and after the 1201 ("We're Go. Same type."); the others were acknowledged.

</details>

## Afterward

Two checklist changes protected the ascent from the Moon. The rendezvous radar stayed off during the firing, and the computer stopped producing altitude data for telemetry, "to prevent computer overload during ascent, as had occurred during descent" (Mission Report §13.1, p. 13-1).

The software gained a check: if the radar switch was not in its computer setting, zero the radar's counters. Eyles wrote the change request three days after the landing, and it flew four months later.[^pcr848] Apollo 12's program checks the switch on every pass of its timer routine:

```
NORRGMON        CA              RADMODES                        # IF SELECT SWITCH IS NOT IN LGC, SEND RR
                MASK            AUTOMBIT                        #  CDU ZERO BIT TO PREVENT MEMORY CYCLE
                CCS             A                               #  SNATCHING BY MANIC RR CDUS.  BIT2 OF
                NOOP                                            #  RADMODES AGREES WITH BIT2 OF CHANNEL
                EXTEND                                          #  33.  FOR THIS CODING, WHICH ASSUMES
                WOR             CHAN12                          #  AUTOMBIT = BIT2, THANKS TO HUGH B-S.
```

<small>[Luminary 116, T4RUPT_PROGRAM.agc, lines 1278-1283](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/T4RUPT_PROGRAM.agc#L1278-L1283)</small>

<details class="curious">
<summary>For the curious: how six instructions zero the counters</summary>

Follow `NORRGMON` once with the switch away from the computer setting, and once with it there.

**1. What does it read?** `RADMODES` is a word of radar flags, and bit 2 follows the mode switch. `MASK AUTOMBIT` keeps only that bit: octal 00002 if the switch is away from the computer setting, 00000 if it is there.

**2. What does `CCS A` do with it?** It branches four ways on the number in A, and leaves A one smaller:

| A before | goes to | A after |
|---|---|---|
| more than zero | the next instruction | A − 1 |
| zero (+0) | skips one | 0 |
| less than zero | skips two | \|A\| − 1 |
| minus zero | skips three | 0 |

The computer's numbers are ones' complement, so it has both a plus zero and a minus zero, and `CCS` tells them apart.

**3. Switch away from the computer setting:** A = 00002, more than zero. `CCS` takes the next instruction, `NOOP`, and A becomes 00001. Then `EXTEND`, `WOR CHAN12`: OR 00001 into output channel 12.

**4. Switch in the computer setting:** A = 00000. `CCS` skips the `NOOP` and lands on `EXTEND`, `WOR CHAN12` with A = 0, which changes nothing.

**5. Why must `AUTOMBIT` be bit 2?** Because `CCS` subtracts one, bit 2 comes out as bit 1, and bit 1 of channel 12 is "ZERO RR CDU" in the channel list ([INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc, line 80](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc#L80)): the radar's angle counters held at zero. The test and the fix share one instruction: that is the trick the comment above credits to Hugh B-S.

</details>

[^pcr848]: PCR 848, "Prevent RR ECDUs from Stealing LGC Memory Cycles", dated 23 July 1969. Apollo 12's program is Luminary 116. The same lines are in Luminary 131, the first release for Apollo 13 (December 1969).

"Manic RR CDUs" is the radar's angle counters, the same ones that stole the time on Apollo 11. The credit, "HUGH B-S", is most likely Hugh Blair-Smith, who appears in [The Fourth Astronaut](06-the-fourth-astronaut.md).

Allan Klumpp then found a quieter danger ([LUMINARY Memo #140](https://www.ibiblio.org/apollo/Documents/LUM140_text.pdf), 4 March 1970). With a little less time lost, "about 8% to 8½%", navigation passes could fall behind without ever filling every place, "leaving the current job lurking in the background". In that range they could pile up for the whole of P64 with no alarm at all. His worst case: "without any forewarning, the LM could suddenly pitch back to around 45°." His fix dropped an occasional whole navigation pass to catch up (Eyles). It was in the flight code by Apollo 14. <!-- EDITOR: checked 2026-12-05: TOOFEW/CNTTHROT absent from Luminary131 (Dec 1969, before PCR-1013 of 2 Feb 1970); present in Luminary178 (reconstruction) LLGE:167, 985 and Luminary210; Norton's TRW memo of 23 May 1970 finds TOOFEW "(see PCR 1013)" in Luminary 163 (fact-check 2026-12-03 row 139). Apollo 13 flew LM131 rev 001, which we have not seen; a rope-module revision is unlikely to carry new P66 logic. -->

<details class="curious">
<summary>For the curious: Klumpp's danger, when his fix flew, and what it does</summary>

Follow the danger from the memo to the flight code.

**1. What would the leftover jobs do?** They could "issue attitude commands which are valid at a time considerably prior to issuance": steering orders already out of date when they were given.

**2. What was asked for?** A change request, A. Klumpp's PCR-1013, "Multiple Servicers Avoidance in P66". It was marked for Luminary 1C, Apollo 13's program (Virtual AGC change list), and Eyles dates the fix to Apollo 13.

**3. Did Apollo 13's listing have it?** No. Luminary 131, the Apollo 13 listing, does not contain it.

**4. Where does it first appear?** Its counter, `TOOFEW`, first appears in the code for Apollo 14, and it is in Luminary 210, which flew on Apollo 15 to 17.

**5. What does the fix look like?** In Luminary 210, each P66 pass first asks whether it is already too late to be worth running ([Luminary 210, LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, lines 988-1012](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L988-L1012)):

```
P66             TC              PHASCHNG                # TERMINATE GROUP 3
                OCT             00003

                TC              INTPRET
                RTB             DSU                     # IS THERE TIME FOR P66?
                                LOADTIME
                                PIPTIME
                BDSU            BPL
                                2LATE466
                                P66HZ                   # Y: DOIT
                CLEAR           EXIT                    # N: OMIT
                                RODFLAG

                CS              TOOFEW                  # INITIALIZE CNTTHROT TO TOOFEW AND LOAD
                XCH             CNTTHROT                # ACCUMULATOR WITH ITS PREVIOUS CONTENTS
                EXTEND                                  # TOO FEW THROTTLINGS SINCE LAST OMISSION?
                BZMF            OMITWALM

                TCF             DISPEX66                # N: PERMIT OMISSION SANS ALARM

OMITWALM        INHINT
                TC              BANKCALL
                CADR            STOPRATE
                TC              ALARM                   # Y: PERMIT OMISSION WITH ALARM
                OCT             01466
```

`LOADTIME` minus `PIPTIME` is how long ago this pass's accelerometer reading was taken. If that age is more than `2LATE466`, a number loaded on the pad, the pass is dropped ("N: OMIT"). `CNTTHROT` counts the throttle commands since the last dropped pass. If that count is too low, the passes have been falling behind for a while, and the computer drops this one with alarm 1466 instead of quietly.

</details>

Nobody in the cockpit had known what a 1202 was, but the program did. The programmers had settled long before what it should do when it ran out of room. It kept flying.

---

**Next:** [Carry On](12-carry-on.md)\
A programmer who found a hole in the jet monitor, judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE", and wrote the cure into his comment.

## Before publishing

- [x] 2026-12-05 text-dump pass: margin, radar-drain, model and Klumpp paragraphs now lead with the point and move their numbers into step-by-step folds; P66/heart-rate source differences, PCR 848/Luminary 116/131 and the MONSAVE line moved to footnotes.

- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: P66 quote now prints all four source lines (EXTEND restored, "four lines"); PCR-1013 corrected: marked for Luminary 1C and dated by Eyles to Apollo 13, but absent from Luminary 131 (no TOOFEW/CNTTHROT); first in Apollo 14 code and in Luminary 210 (EDITOR note gives the evidence); restart paragraph cut to a clause + link to Math Against the Clock, "It is not a reboot." removed; both in-body hand-offs (Carry On, The Only Way Home) cut; track signpost sentence ("where the series turns") cut; "outranked" line replaced by the two priorities (CHRPRIO 30, SERVICER 20); ascent checklist sentence split; "months before" -> "before launch". Rejected: none. Left (could): "Nobody in the cockpit knew" unsourced universal; myths fold kept; fig_spare_time credit kept in caption.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post06-program-alarm-2026-12-04.md): 4 corrections; alarm list colon, restart sentence reordered, two commas before quotations.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post06-program-alarm-2026-12-04.md): long sentences split (47, 59, 79, 119, 142), "it came back" now says the overload and second 1202 returned, 11.72 us given its 12,800-a-second rate, passives and colon setups cut.
- [x] 2026-12-04 review fixes, each checked: "Go five times" corrected (two explicit Go calls); the restart "could not shed load" in P64 (Eyles, quoted); restart kills monitor displays on purpose (FRESH_START_AND_RESTART.agc:559), not "no checkpoint"; "dropped everything" replaced by what the restart keeps; SERVICER and MAKEPLAY rows corrected and the job table moved to METHODS; "LM had eight, that is the command module" myth fixed (Sundance had seven); timeline order fixed; post 5 links retargeted; "power-supply flaw" -> interface document; 15% vs 13.36% reconciled; margin section added ("how small the margin was", Eyles's 15/13/10 against a 13% drain); model's tuned 14.7% stated beside "not told when to alarm"; "3% display" and "one point" lines cut; Klumpp's 8 to 8½% range given; PCR 848 dated 23 July 1969 (Eyles ref. 24); heart rate led by the Mission Report text; "descent checklist changed for later missions" cut (not sourced); three code eggs placed (:976, :975, LLGE:214-217); cold open on the voice loop; three acts; people as prose; closer and bridge to post 7.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md, trial branch series-frame-trial): subtitle is now the frame question; "Part 6 of 12" dropped; alarm still (phase-06-alarm.png) under the draft note; the 4:10 PM / 20 July clock cut from the first paragraph (the still carries it; "a little over seven minutes from the surface" kept); "Myths, checked" moved above Afterward; closing paragraph now answers both halves of the question and echoes the opening ("Nobody in the cockpit..."); the old Carry On hand-off replaced by the Next footer. Body prose 2,467 -> 2,466 words (code blocks, still and footer excluded).
- [x] 2026-12-05 three-track pass: opening gains two sentences that introduce the flight track (what the computer was trusted to decide, the call handed to Houston); closing summary sentence ("five alarms, five restarts and five decisions") cut, "It kept flying." kept; teaser now hooks on post 07's jet-monitor comment instead of paraphrasing its subtitle.
- [x] 2026-12-05 technical folds: counters fold shows CDUT/CDUS (ERASABLE 132-133) and the 12,800 × 11.72 µs arithmetic; one-pass fold shows READACCS rebooking (SERVICER 81-83), the FINDVAC booking (106-109), PRIO20/PRIO30 as octal (FF pool 257-259) and the cycle budget (170,600 / 17,100 / 22,200 / 5,100); 1201-vs-1202 fold shows both Executive searches (138-213) and the 7-counts-down-to-8 core sets; new NORRGMON fold works CCS turning bit 2 into bit 1 (CHAN12 bit 1 = ZERO RR CDU); Klumpp fold gains Luminary 210's P66 omission code (LLGE 988-1012). Listings tab-expanded at 8. Addresses from yaYUL on b2608ca (0 fatal errors).
- [ ] Owner call: subtitle changed from "second by second ... how close it came" to "alarm by alarm ... how small the margin was" (HN and publisher: the old one over-promised).
- [x] 2026-12-04: ALSJ lines read from the landing page: 102:38:53 "We're Go on that alarm"; 102:39:17 "Roger. Copy."; 102:39:20 "We'll monitor your Delta-H"; 102:42:25 "We're Go. Same type. We're Go."; 102:42:41 "Eagle, looking great. You're Go. (Long Pause) Roger. 1202. We copy it." The myths line holds. ALSJ's commentary calls Noun 68's third line LM velocity; the 1969 noun table (ASSEMBLY_AND_OPERATION_INFORMATION.agc 432-434) says LR altitude minus computed altitude, as the post has it.
- [x] 2026-12-04: Garman oral history checked against the PDF (archive copy): "under the glass on the console", "What is it?", "As long as it doesn't reoccur, it's fine" and "Bales is looking at the rest of the data" all match, transcript pp. 22-25. Garman does not name Larson; Larson's seat in the back room rests on Eyles and Draper's Hack the Moon profile.
- [x] 2026-12-04: Verb 5 Noun 9 at the first two alarms removed from the landing replay too (emulator template, landing, index); the model's alarms are unchanged (5, at 38:18, 38:58, 42:10, 42:40, 43:10).
- [x] 2026-12-04: spare-time strip figure built (tools/fig_spare_time.py).
- [x] 2026-12-04: still of the replay at 102:38:26 (blog/img/04-landing-replay-still.png), linked to the full replay.
- [x] 2026-12-04: PCR 848 fix found: Luminary 116 T4RUPT_PROGRAM.agc 1278-1283 (NORRGMON), same in Luminary 131 1286-1291; quoted in Afterward. The HUGH B-S credit is read as Blair-Smith: owner to confirm or soften.

- [x] Bales and Garman confirmed by Garman's NASA oral history (27 March 2001, pp. 21-25), now cited.
- [x] 2026-12-04: Larson's thumbs-up and "too scared": no primary source found (ALSJ 1201/1202 pages, MIT News 2009, web search); Draper's Hack the Moon bio repeats the thumbs-up without a source. Kept attributed to Eyles, as the post already does. Mindell's *Digital Apollo* not checked (not online).
- [x] 2 min 18 s (Mission Report: P66 at 102:43:22, landing 102:45:40) and Eyles's 2 min 20 s (his P66 time 102:43:20) both measure time in P66. Fixed the section 6 sentence that called it the alarm-free time: the last alarm (102:42:58) came 2 min 42 s before landing.
- [x] Mission Report pages: Table 5-I is p. 5-13 (PDF p. 62), "Lunar descent event times" (not an alarms table; it lists the alarms); §16.2.5 is pp. 16-12 to 16-13 (PDF pp. 291-292). Links added.
- [x] Keying times for Noun 68 are estimates: said in the table and in the figure caption.
- [x] Klumpp's finding read in the source (Luminary Memo #140, 4 March 1970) and cited; "about 8% to 8½%" confirmed on the scan (fact check 2026-12-03).
- [x] Photos or figures: none of Eyles's figures copied; the spare-time figure is ours, drawn from his cited numbers. DSKY photo is NASA, public domain.

## Sources

- How we measured: [methods for this post](methods/06-program-alarm.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- *Apollo 11 Mission Report*, MSC-00171, NASA, 1969: [Table 5-I, lunar descent event times, p. 5-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=62); [§16.2.5, computer alarms during descent, pp. 16-12 to 16-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=291); [§13.1, checklist changes, p. 13-1](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=269); §12.1, crew heart rates, pp. 12-1 to 12-2.
- Jack Garman, [NASA Johnson Space Center oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), 27 March 2001. <!-- UNVERIFIED (fact-check 2026-12-03): not re-read (archive.org refuses automated fetching); spot-check by hand. -->
- Allan Klumpp, [LUMINARY Memo #140](https://www.ibiblio.org/apollo/Documents/LUM140_text.pdf), "A Collection of the Known Manifestations of Time Loss in Luminary Revision 131 and LM131 revision 001", 4 March 1970.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), 2004.
- Apollo Lunar Surface Journal, [Apollo 11 landing transcript and commentary](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html).
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [Math Against the Clock](16-math-against-the-clock.md), [Carry On](12-carry-on.md), [The Only Way Home](13-the-only-way-home.md).
- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca; file names and line links are that commit's.
