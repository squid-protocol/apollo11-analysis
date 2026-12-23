---
title: "Landing on the Moon during a Memory Flush"
subtitle: "Apollo 11's computer ran out of room five times on the way down. Why did it keep flying?"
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

> **Sources.** Event times come from the Apollo 11 Mission Report (Table 5-I) unless marked, crew words from the Apollo Lunar Surface Journal, and margins and causes from Don Eyles. Code links go to Luminary 099, the program that flew.

![Powered descent, Apollo 11, mission time 102:38:22, Sunday 20 July, 4:10 PM EDT, the first 1202. The command module computer (Comanche 055) is alone in orbit, out of the loop; the lunar module computer (Luminary 099) runs P63 braking, then P64 approach, then P66 rate of descent. A red banner reads PROGRAM ALARM 1202.](img/stills/phase-06-alarm.png)

"Program Alarm," Neil Armstrong said. Four seconds later: "It's a 1202." He asked Buzz Aldrin, "What is it?" Then, to Houston: "Give us a reading on the 1202 Program Alarm." Their lunar module, *Eagle*, was a little over seven minutes from the surface of the Moon, and this was not an alarm they had seen in simulations. The computer's own table of alarms says it in one line:

```
# 01202       * EXECUTIVE OVERFLOW - NO CORE SETS               EXEC
```

<small>[ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 976](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L976)</small>

The computer had run out of room. It kept each waiting job in a slot, twelve words of memory that held the job's place. It had eight slots (the code calls them *core sets*), all eight were taken, and another job was asking for one. So the computer flushed that memory. It threw out every waiting job, restarted the essential work and went on steering. Over four and a half minutes it ran out of room five times. *Eagle* landed at 4:17:40 PM, Eastern time, on 20 July 1969.

Every computer can run out of room, and somebody has to decide beforehand what the machine will do then. For Apollo 11, the programmers at the MIT Instrumentation Laboratory had decided. A team in Houston had studied the alarms and knew which ones to fly through. Aldrin, in the cockpit, was "very much in the dark".

Suppose it is the week before launch. You are told that in the busiest parts of the descent this computer will have only about 10% of its time to spare, and that there is a plan for when it runs out. Would you have signed off on the landing?

## The plan for running out of room

When a job asked for a slot and there was none, the program that flew did three things:

1. **Say so.** It stored an alarm code for the crew to read and lit a warning lamp.
2. **Flush.** It threw out every job in the queue, however far along it was.
3. **Restart what matters.** The essential programs left checkpoints as they ran, and they picked up again from the last one. Work with no checkpoint was gone.

The spacecraft's position and velocity, and the results the programs had saved, were kept elsewhere in memory and survived the flush. [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md) shows the code. A web server with a full request queue has to make the same choice today.

### It was built for the unknown

The restart was not designed with an overload in mind. About a year before Apollo 11, writes Don Eyles, one of the landing software's authors, the programmers were asked to write the landing so that "the computer could literally be turned off and back on without interrupting the landing". The worry was "primarily" about "hardware glitches". But the software could also ask for a restart when it did not know how to continue, and a full set of slots was one of those times.

MIT's simulator had a button that forced the computer to restart, and "we sometimes pushed the button randomly, almost hoping for a failure that might lead us to one more bug" (Eyles). Four decades later Netflix built [Chaos Monkey](https://github.com/Netflix/chaosmonkey) on the same idea and went a step further, shutting down its own live servers at random.

Jack Garman, one of NASA's computer specialists in Houston, said that as far as he knew nobody had ever tested an overload. The restart was there for "unknown problems", and "an overload is a perfect example of an unknown problem, and it turns out it did recover" ([Garman oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), 2001, p. 23).

### The people had a plan too

Houston's half of the plan came out of a rehearsal that went wrong. In a simulation before the flight, a computer alarm came up, and Steve Bales, the guidance officer, called off the landing when he should not have. Gene Kranz, the flight director, told Garman's group to write down every alarm the computer could raise and what to do about each one (Garman, pp. 21-22).[^sim] They wrote the list by hand and kept it "under the glass on the console". By launch it had been decided that alarms like the 1202 "would not prevent continuing the flight" (Mission Report §13.1, p. 13-1).

[^sim]: Garman puts the simulation in May or June 1969. The Apollo Lunar Surface Journal, citing Kranz's book *Failure Is Not an Option*, makes it the final simulation before the mission, and the alarm a 1201. That is one of the two overload alarms. We found nothing that says whether the trainers overloaded the computer or only set off its alarm.

That never reached Aldrin. Whatever the flight controllers knew about which alarms were Go, he said, "as best I can recall", "I was not made aware of that". He called it "a flaw in communications" ([Apollo Lunar Surface Journal](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html)).

<figure>
<img src="img/04-dsky-nasa.jpg" width="60%" alt="An Apollo display and keyboard unit: warning lamps at upper left, unlit number displays at upper right, a keypad of 19 keys below.">
<figcaption>The display and keyboard where the alarm codes appeared, with the PROG alarm lamp among those at upper left. This unit flew in a NASA F-8 test aircraft. Photo: NASA/Dennis Taylor, public domain (<a href="https://commons.wikimedia.org/wiki/File:Apollo_display_and_keyboard_unit_(DSKY)_used_on_F-8_DFBW_DVIDS683588.jpg">source</a>).</figcaption>
</figure>

## What filled the slots

On 20 July the plan was needed because of a radar that had no part in the landing. The rendezvous radar, for finding the command module again afterward, was on so that it would be warm if the crew had to abort. With its mode switch away from the computer's setting, its angle sensors ran on a separate power supply, at the same rate as the computer's but out of step, like two clocks that tick at the same speed but not together. The computer's counters read the mismatch as a nonsense angle and counted without end.

Each count stole a sliver of the computer's time, about 13% in all, and the software had no way to see it. The fault had been found in launch-site testing of an earlier lunar module, LM-3, and written up, "but it was never corrected" (Eyles).

<details class="curious">
<summary>For the curious: how the counters stole the time</summary>

Follow one second of the radar's counters.

**1. Where did the counts land?** In two words of memory wired to count by themselves ([ERASABLE_ASSIGNMENTS.agc, lines 132-133](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L132-L133)):

```
CDUT            EQUALS  35              # REND RADAR TRUNNION CDU
CDUS            EQUALS  36              # REND RADAR SHAFT CDU
```

When the radar's angle sensor sends a pulse, the hardware adds or subtracts one in the word. No instruction does it: the hardware slips the count in between two of the program's own instructions, and the program is that much later.

**2. How fast did they count?** Up to 6,400 counts a second for each of the two angles (Mission Report §16.2.5): 12,800 a second.

**3. What did that cost?** Each count takes one memory cycle, 11.72 microseconds:

| | |
|---|---|
| memory cycles in a second | 1,000,000 µs ÷ 11.72 µs ≈ 85,300 |
| cycles taken by the counters | 12,800 |
| time taken | 12,800 × 11.72 µs = 0.150 s, which is 15% |

Later tests by Grumman, which built the lunar module, found the most it could lose was 13.36% (Eyles): the "about 13%" above.

</details>

Stolen time turned into full slots. Every two seconds the computer made one navigation pass, working out where it was and steering. Once the landing radar locked on to the ground, that work left about 13% of each two seconds spare, by Eyles's estimate, and the rendezvous radar was taking about 13%.

Then Aldrin keyed in Verb 16 Noun 68, a display that let him check the landing radar's height against the computer's ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes the keyboard). Keeping it fresh was more work, and it had a higher priority than navigation. Now navigation could not finish one pass before the next began, and each unfinished pass kept its slot. Small jobs waiting their turn took the rest. Within a few beats every slot was full.

<details class="curious">
<summary>For the curious: one two-second pass, step by step</summary>

Follow one navigation pass with the display up.

**1. What starts a pass?** A short task called `READACCS` reads the accelerometers, books the navigation job `SERVICER`, and books itself again two seconds ahead ([SERVICER.agc, lines 81-83](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L81-L83)):

```
GOREADAX        TC      GNUTFAZ5
                CA      2SECS           # WAIT TWO SECONDS FOR READACCS
                TC      VARDELAY
```

`2SECS` is the number 200: the computer's clock counted in hundredths of a second ([FIXED-FIXED_CONSTANT_POOL.agc, line 121](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FIXED-FIXED_CONSTANT_POOL.agc#L121)).

**2. Who goes first?** The display Aldrin called up ran at priority 30, above navigation's 20, so each time it was due, navigation waited.

**3. What is left at the end of the two seconds?** Count the pass in memory cycles of 11.72 microseconds:

| | memory cycles |
|---|---|
| two seconds | 2 s ÷ 11.72 µs ≈ 170,600 |
| spare with the display up, 10% | about 17,100 |
| taken by the rendezvous radar, 13% | about 22,200 |
| short at the end of the pass | about 5,100, which is 0.06 s |

The pass is not finished when `READACCS` books the next one. It becomes a stub, still holding its core set and its VAC area, a larger scratch space for heavy math.

</details>

## The plan meets the landing

<figure class="scroll-x">
<img src="img/04-spare-time.svg" width="100%" alt="Chart of the Apollo 11 landing from ignition at 4:05 PM Eastern to touchdown at 4:17:40 PM. One line shows the computer's work plus the rendezvous radar's drain as a share of every two seconds. It runs under 98% through most of braking, reaches about 100% when landing-radar data arrives, and steps up to 103% or more at about 4:10 PM, when Aldrin calls up his radar display. It stays above the 100% line through P64. The five alarms (1202, 1202, 1201, 1202, 1202) all fall in that stretch. In P66, with Armstrong flying, the load eased and no alarm followed.">
<figcaption>The computer's own work plus the 13% the radar was taking, as a share of every two seconds. Above 100% there is more work than time. The levels are Eyles's estimates, and the line leaves out the lulls after the first two alarms.</figcaption>
</figure>

<details>
<summary>The landing, minute by minute</summary>

| Mission time (h:m:s since launch) | Eastern | What happened |
|---|---|---|
| 102:33:05 | 4:05:05 PM | Descent engine ignition; braking program, P63. The radar is already draining about 13%. |
| 102:37:51 | 4:09:51 PM | Landing radar data good; spare time falls to about 13%. |
| ~102:38:05 | ~4:10:05 PM | Aldrin keys Verb 16 Noun 68 (time approximate, Eyles). |
| 102:38:22 | 4:10:22 PM | **First 1202.** The restart drops his display. |
| ~102:38:47 | ~4:10:47 PM | Aldrin calls the display up again (time approximate, Eyles). |
| 102:38:53 | 4:10:53 PM | Charlie Duke, in Houston: "We're Go on that alarm." |
| 102:39:02 | 4:11:02 PM | **Second 1202.** |
| 102:39:14 | 4:11:14 PM | Aldrin: "Same alarm, and it appears to come up when we have a 16/68 up." |
| 102:41:32 | 4:13:32 PM | Approach program, P64. |
| 102:42:18 | 4:14:18 PM | **1201** (Eyles gives 102:42:17). |
| 102:42:25 | 4:14:25 PM | Duke: "Roger. 1201 alarm. We're Go. Same type. We're Go." |
| 102:42:43 | 4:14:43 PM | **1202.** |
| 102:42:58 | 4:14:58 PM | **1202**, the last, at about 770 feet, sinking 27 feet a second (Eyles). |
| 102:43:13 | 4:15:13 PM | Attitude hold: Armstrong takes manual control of the lunar module's attitude to fly past a boulder field (Eyles: 102:43:08, at 650 feet). |
| 102:43:22 | 4:15:22 PM | Rate-of-descent program, P66 (Eyles: 102:43:20, 430 feet). No more alarms. |
| 102:45:40 | 4:17:40 PM | **Landing.** Aldrin: "Contact Light." |

</details>

### Braking: the plan works

At 4:10:22 PM came the first 1202. The restart cleared the unfinished passes and dropped Aldrin's display, on purpose.[^monsave] The work just fit into its two seconds again. Eyles: "the problem fixed itself." Then Aldrin called the display up again, and the overload came back with it. The second 1202 came 40 seconds after the first, and he told Houston that the alarm "appears to come up when we have a 16/68 up." Half a minute after that second alarm, the engine throttled down on schedule. The guidance had come through two flushes.

[^monsave]: The line that does it reads `TS MONSAVE # KILL MONITOR` ([FRESH_START_AND_RESTART.agc, line 559](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L559)).

In Houston, the call fell to Bales, who was 26. "What is it?" he asked his support team in the back room. Garman checked the list: "As long as it doesn't reoccur, it's fine" (Garman, p. 24). Beside him, Russ Larson of MIT gave a thumbs-up, too scared, he said later, to form words (Eyles). Thirty-one seconds after the alarm, Charlie Duke radioed the answer to the crew: "We're Go on that alarm." It did reoccur, four times. Garman's fuller version of the rule was "if it doesn't reoccur too often, we're fine".

### Approach: the plan buys time

A little over 7,000 feet up, at the point called *high gate*, braking ended and the approach began. *Eagle* pitched forward so the crew could see the ground ahead, and a new program, P64, let them shift the spot the computer was steering for. That left less than 10% spare even with no display on the screen (Eyles).

Three alarms came in 40 seconds. The first was a 1201, the same overload in a different kind of space, the five scratch areas that navigation and other heavy math needed.[^vac] This time there was no display to drop. "Each time, the software restart flushed the Executive queue but could not shed load", Eyles writes. Each flush bought some more seconds of steering, 25 the first time and 15 the next.

[^vac]: The alarm table calls it "EXECUTIVE OVERFLOW - NO VAC AREAS" ([line 975](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L975)).

### Armstrong takes the load off

Armstrong could see that *Eagle* was headed for a rocky crater. At 650 feet he switched the autopilot to attitude hold, so that he could tilt the lunar module himself and fly past it, "easing the computational burden" as he did (Eyles). In P66, the last landing program, the computer held the descent rate he set with a switch and left the rest to him. He flew that way for about 2 minutes 20 seconds, his heart rate as high as 150 beats a minute.[^p66] No more alarms came.

[^p66]: The Mission Report's times give 2 minutes 18 seconds in P66; Eyles has 2 minutes 20 seconds. The Mission Report gives Armstrong's heart rate as ranging "from 100 to 150 beats/min during descent" (§12.1); Eyles, reading the report's chart, puts it at 120 to 150 during this stretch.

<details class="curious">
<summary>For the curious: the four lines that hand over to Armstrong</summary>

ROD is the rate-of-descent switch. Each click changed how fast *Eagle* came down. Once the autopilot is in attitude hold, the landing program looks for a click, and jumps to P66 if it finds one:

```
                CA      RODCOUNT        # NO. HAS THE ROD SWITCH BEEN "CLICKED"?
                EXTEND
                BZF     GUILDRET        # NO. CONTINUE WITH AUTOMATIC LANDING.
                TCF     STARTP66        # YES. SWITCH INTO THE ROD MODE.
```

<small>[LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, lines 214-217](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L214-L217)</small>

</details>

## Afterward

*Eagle* still had to get off the Moon with the same computer and the same radar. While Armstrong and Aldrin rested on the surface, Houston recommended two changes to their checklist for the ascent. One kept the rendezvous radar off during the engine firing. Both were meant "to prevent computer overload during ascent, as had occurred during descent" (Mission Report §13.1, p. 13-1).

The software fix came too late for Apollo 11. The next crew's program, Apollo 12's, gained a check: if the radar switch was not in its computer setting, zero the radar's counters. Eyles wrote the change request three days after the landing, and it flew four months later.[^pcr848]

<details class="curious">
<summary>For the curious: how six instructions zero the counters</summary>

Apollo 12's program checks the switch on every pass of its timer routine:

```
NORRGMON        CA              RADMODES      # IF SELECT SWITCH IS NOT IN LGC, SEND RR
                MASK            AUTOMBIT      #  CDU ZERO BIT TO PREVENT MEMORY CYCLE
                CCS             A             #  SNATCHING BY MANIC RR CDUS.  BIT2 OF
                NOOP                          #  RADMODES AGREES WITH BIT2 OF CHANNEL
                EXTEND                        #  33.  FOR THIS CODING, WHICH ASSUMES
                WOR             CHAN12        #  AUTOMBIT = BIT2, THANKS TO HUGH B-S.
```

<small>[Luminary 116, T4RUPT_PROGRAM.agc, lines 1278-1283](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/T4RUPT_PROGRAM.agc#L1278-L1283). The spaces before the comments are narrowed here so the lines fit the page; every word is the source's.</small>

"Manic RR CDUs" is the radar's angle counters, the same ones that stole the time on Apollo 11. The credit, "HUGH B-S", is most likely Hugh Blair-Smith, who appears in [The Fourth Astronaut](06-the-fourth-astronaut.md).

Follow `NORRGMON` once with the switch away from the computer setting, and once with it there.

**1. What does it read?** `RADMODES` is a word of radar flags, and bit 2 follows the mode switch. `MASK AUTOMBIT` keeps only that bit: octal 00002 if the switch is away from the computer setting, 00000 if it is there.

**2. What does `CCS A` do with it?** It branches on the number in A (the next instruction if positive, skip one if zero) and leaves A one smaller ([Carry On](12-carry-on.md) has the full four-way table).

**3. Switch away from the computer setting:** A = 00002, more than zero. `CCS` takes the next instruction, `NOOP`, and A becomes 00001. Then `EXTEND`, `WOR CHAN12`: OR 00001 into output channel 12.

**4. Switch in the computer setting:** A = 00000. `CCS` skips the `NOOP` and lands on `EXTEND`, `WOR CHAN12` with A = 0, which changes nothing.

**5. Why must `AUTOMBIT` be bit 2?** Because `CCS` subtracts one, bit 2 comes out as bit 1, and bit 1 of channel 12 is "ZERO RR CDU" in the channel list ([INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc, line 80](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc#L80)): the radar's angle counters held at zero. The test and the fix share one instruction: that is the trick the comment above credits to Hugh B-S.

</details>

[^pcr848]: PCR 848, "Prevent RR ECDUs from Stealing LGC Memory Cycles", dated 23 July 1969. Apollo 12's program is Luminary 116. The same lines are in Luminary 131, the first release for Apollo 13 (December 1969).

<details>
<summary>Myths, checked</summary>

- **"A telemetry display was left running."** No. Noun 68 was a crew display, keyed in by Aldrin to check the landing radar. The drain came from the rendezvous radar's counters.
- **"The computer crashed."** No. Each alarm led to a planned restart, and guidance kept running.
- **"It was a checklist error."** The switch setting was intended; the fault was an interface document that required matching frequency but not phase (Eyles). Eyles, who had once called it a checklist error himself, wrote in 2004 that the switch settings "should not have caused any problem".
- **"The computer had seven job slots."** The lunar module's program for Apollo 11 had eight; a stale comment in the code still says seven ([Two Spacecraft, One Program](11-two-spacecraft-one-program.md)).
- **"Houston said Go five times."** Eyles has a "go" from Houston every time. The transcript has Duke's Go on the alarm after the first 1202 and after the 1201 ("We're Go. Same type."). To Aldrin's report of the second 1202 he answers "Roger. Copy." For the last two it has one reply, "You're Go", then a long pause and "Roger. 1202. We copy it."

</details>

## Watch it happen

<figure class="scroll-x">
<a href="../emulator/landing.html"><img src="img/04-landing-replay-still.png" width="100%" alt="The landing replay at 102:38:26, four seconds after the flight's first 1202. The model's strip chart shows navigation (green) filling almost every moment, hardware stealing 13% of the time, and the model's own first alarm, a 1201, at 38:18. The panel shows alarm 1201, one restart, and 1 of 8 job slots in use."></a>
<figcaption>The replay just after its first alarm. Tap the picture to open it full screen.</figcaption>
</figure>

We built a light emulator, a [replay of the descent](../emulator/landing.html), so you can watch the slots fill and the restarts clear them. It models the computer's scheduler and does not run the flight code. We gave it Aldrin's key presses, set its workload by hand to Eyles's figures and tuned one number to the flight. The timing of the alarms comes out close, but it calls them all 1201, where the flight had four 1202s. Have fun exploring.

<details class="curious">
<summary>For the curious: how close the replay comes, and why it gets the code wrong</summary>

| | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Flight | 1202 at 38:22 | 1202 at 39:02 | 1201 at 42:18 | 1202 at 42:43 | 1202 at 42:58 |
| Model | 1201 at 38:18 | 1201 at 38:58 | 1201 at 42:10 | 1201 at 42:40 | 1201 at 43:10 |

All five model alarms fall within about 12 seconds of the record, and none comes after P66. We do not tell the model when to alarm, but we do tell it when Aldrin pressed his keys and how much work each phase holds. Most of those settings follow Eyles's figures; the 18% spare time in P66 is our guess. One is tuned to the flight. Its spare time after radar lock is 14.7%, not Eyles's "perhaps 13%", because at 13% it raised alarms with no display up, which the flight did not. So the match shows that the explanation hangs together. The model did not predict the alarms. Every setting is on [the methods page](methods/06-program-alarm.md).

Now the code. Take the model's first alarm, a 1201 at 38:18, against the flight's 1202 at 38:22.

**1. Where do the two codes come from?** From two searches in the job scheduler: five VAC areas, then eight core sets. Run out of the first and the code gives up with 1201; run out of the second, 1202 ([How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md) shows the code).

**2. Who needs what?** A navigation pass holds one of each. A small job, such as a display, holds only a core set.

**3. What does a 1202 say about that moment?** All eight core sets were in use, and at most five of their jobs could hold a VAC area. So at least three were small jobs holding only a core set. A 1201 says the five VAC areas filled first.

**4. Why can't the model get that right?** Which runs out first depends on how long the small jobs hold their core sets at that instant, and nothing in the code sets those durations. The model's small jobs let go sooner than the flight's did.

</details>

[^margin]: NASA Goddard's rules for flight software recommend that, on average, 30% of the processor's time still be unused at launch, and 50% early in the design (GSFC-STD-1000 Rev. I, Table 3.07-1). They are guidelines, not hard limits, and the same table accepts 10% at launch for meeting deadlines.

## Would I have signed off?

Today, a 10% safety margin on compute is considered bad.[^margin] It is the kind of number that parks a project, and I would expect to read that "the technology does not yet support the goals" or "the risk to human life is unacceptable". Even on a good day, a computer that full was half a breath away from shouting, "I have more work than I have time for, and nowhere left to write down what you want me to do, so I am going to restart." On 20 July the radar took about 13% on top, and the computer shouted it five times.

After reading this story and really taking it in, I am on the fence. A 10% safety margin, during a landing!? That is intense. I am not sure I would have signed off on Apollo 11.

But the MIT Instrumentation Laboratory had a plan for a computer that ran out of room, and the plan never asked why the slots were full. It dropped what could be dropped, brought back what was steering the ship, and bought Armstrong the time to fly the rest by hand. Nobody had planned for the radar, and it held anyway. This is engineering that uses the hardware right up to its limits, and it is why the Apollo missions impress me so much. Nobody in the cockpit had known what a 1202 was, but the program did. So *Eagle* kept flying, and landed.

---

**Next:** [Carry On](12-carry-on.md)\
A programmer who found a hole in the jet monitor, judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE", and wrote the cure into his comment.

## Before publishing

- [x] 2026-12-22 last light check of the lines written after round 2 (one timing error fixed: throttle-down is half a minute after the second alarm); out of draft on the owner's word.
- [x] 2026-12-22 second seven-reviewer pass applied (blog/reviews/post06-memory-flush-2026-12-22-round2/): plan steps put in code order (alarm and lamp before the flush) and cut to three; "every other stored number survived" corrected (FRESH_START_AND_RESTART.agc resets many); Aldrin's words limited to himself; overload said not to be what the restart was designed for (Eyles, "primarily"); Mission Report p. 13-1 pre-flight decision added; "doesn't reoccur" answered; boulder field and throttle-down back in the text; P66 and the ROD fold corrected; Goddard's 10% deadline row disclosed; Chaos Monkey cut, then restored on the owner's ask with the simulator/live-server difference stated; emulator moved after Afterward.
- [x] 2026-12-22 restructured on the owner's ask around one idea, the plan for running out of room: new section after a shorter opening (Eyles on restart protection and the random restart button; Garman p. 23 on overload never tested; the rehearsal and the list; Aldrin not told, ALSJ); radar and margin sections merged; the three acts merged into one timeline; P66 listing moved to a fold; new subtitle. The timeline is in a fold. Dropped: the throttle-down, low-fuel and Tranquility Base rows, the note that the crew had not seen the alarm in simulations.
- [x] 2026-12-22 owner's edits polished, the three [notes] answered, seven-reviewer pass applied (blog/reviews/post06-program-alarm-2026-12-22/): slots sentence corrected (the radar stole time, unfinished jobs filled the slots); "flatly" cut (ALSJ: "slightest touch of urgency"); "load fell below the drain" corrected; high gate "a little over 7,000 feet" (Mission Report p. 5-4: 7,129; Eyles: 7,400); Garman's list now has its origin (Garman pp. 21-22) and is no longer called a copy of the program; second ascent change described as a switch setting (Mission Report p. 13-1); model's hand-set workloads disclosed; 10% claim cited to GSFC-STD-1000; "half a breath away" kept for a normal day, with the five alarms after it; the radar drain named as unplanned in the ending.
- [x] 2026-12-06 owner: the NORRGMON listing was hard to read, so the gap before its comments is narrowed (words unchanged) and a note under it says so.
- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): spare-time caption cut to three sentences (the bounds' figures, the arrows note, the Mission Report credit, the P66 note and the script credit dropped); the repeated interface-document sentence cut and Eyles's "should not have caused any problem" moved into the myths fold; the NORRGMON listing and the Hugh B-S credit moved into the NORRGMON fold.
- [x] 2026-12-06 owner's notes on the print proof (edited copy of proof 06): banner and caption no longer say "GO" at the first 1202 (the Go came 31 s later); "How small the margin was" reopened with what spare time is (work per two-second pass, 87% then 90% or more, against a 13% drain); "the list under the glass" -> Garman's handwritten list; replay paragraph replaced by the owner's (light emulator, have fun exploring) with the alarm table and the tuned 14.7% moved into the fold; Klumpp's Memo #140 paragraph and fold deleted by the owner (now in no post); new first-person ending (would I have signed off on a 10% margin?), set up by one question at the end of the opening; spare-time figure redrawn larger.
- [x] 2026-12-05 text-dump pass: margin, radar-drain, model and Klumpp paragraphs now lead with the point and move their numbers into step-by-step folds; P66/heart-rate source differences, PCR 848/Luminary 116/131 and the MONSAVE line moved to footnotes.

- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: P66 quote now prints all four source lines (EXTEND restored, "four lines"); PCR-1013 corrected: marked for Luminary 1C and dated by Eyles to Apollo 13, but absent from Luminary 131 (no TOOFEW/CNTTHROT); first in Apollo 14 code and in Luminary 210 (EDITOR note gives the evidence); restart paragraph cut to a clause + link to Math Against the Clock, "It is not a reboot." removed; both in-body hand-offs (Carry On, The Only Way Home) cut; track signpost sentence ("where the series turns") cut; "outranked" line replaced by the two priorities (CHRPRIO 30, SERVICER 20); ascent checklist sentence split; "months before" -> "before launch". Rejected: none. Left (could): "Nobody in the cockpit knew" unsourced universal; myths fold kept; fig_spare_time credit kept in caption.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post06-program-alarm-2026-12-04.md): 4 corrections; alarm list colon, restart sentence reordered, two commas before quotations.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post06-program-alarm-2026-12-04.md): long sentences split (47, 59, 79, 119, 142), "it came back" now says the overload and second 1202 returned, 11.72 us given its 12,800-a-second rate, passives and colon setups cut.
- [x] 2026-12-04 review fixes, each checked: "Go five times" corrected (two explicit Go calls); the restart "could not shed load" in P64 (Eyles, quoted); restart kills monitor displays on purpose (FRESH_START_AND_RESTART.agc:559), not "no checkpoint"; "dropped everything" replaced by what the restart keeps; SERVICER and MAKEPLAY rows corrected and the job table moved to METHODS; "LM had eight, that is the command module" myth fixed (Sundance had seven); timeline order fixed; post 5 links retargeted; "power-supply flaw" -> interface document; 15% vs 13.36% reconciled; margin section added ("how small the margin was", Eyles's 15/13/10 against a 13% drain); model's tuned 14.7% stated beside "not told when to alarm"; "3% display" and "one point" lines cut; Klumpp's 8 to 8½% range given; PCR 848 dated 23 July 1969 (Eyles ref. 24); heart rate led by the Mission Report text; "descent checklist changed for later missions" cut (not sourced); three code eggs placed (:976, :975, LLGE:214-217); cold open on the voice loop; three acts; people as prose; closer and bridge to post 7.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md, trial branch series-frame-trial): subtitle is now the frame question; "Part 6 of 12" dropped; alarm still (phase-06-alarm.png) under the draft note; the 4:10 PM / 20 July clock cut from the first paragraph (the still carries it; "a little over seven minutes from the surface" kept); "Myths, checked" moved above Afterward; closing paragraph now answers both halves of the question and echoes the opening ("Nobody in the cockpit..."); the old Carry On hand-off replaced by the Next footer. Body prose 2,467 -> 2,466 words (code blocks, still and footer excluded).
- [x] 2026-12-05 three-track pass: opening gains two sentences that introduce the flight track (what the computer was trusted to decide, the call handed to Houston); closing summary sentence ("five alarms, five restarts and five decisions") cut, "It kept flying." kept; teaser now hooks on post 07's jet-monitor comment instead of paraphrasing its subtitle.
- [x] 2026-12-05 owner review notes: folds thinned to one line each.
- [x] 2026-12-05 technical folds: counters fold shows CDUT/CDUS (ERASABLE 132-133) and the 12,800 × 11.72 µs arithmetic; one-pass fold shows READACCS rebooking (SERVICER 81-83), the FINDVAC booking (106-109), PRIO20/PRIO30 as octal (FF pool 257-259) and the cycle budget (170,600 / 17,100 / 22,200 / 5,100); 1201-vs-1202 fold shows both Executive searches (138-213) and the 7-counts-down-to-8 core sets; new NORRGMON fold works CCS turning bit 2 into bit 1 (CHAN12 bit 1 = ZERO RR CDU); Klumpp fold gains Luminary 210's P66 omission code (LLGE 988-1012). Listings tab-expanded at 8. Addresses from yaYUL on b2608ca (0 fatal errors).
- [x] (superseded by the 2026-12-22 title and subtitle) Owner call: subtitle changed from "second by second ... how close it came" to "alarm by alarm ... how small the margin was" (HN and publisher: the old one over-promised).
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
- [x] Photos or figures: none of Eyles's figures copied; the spare-time figure is ours, drawn from his cited numbers. DSKY photo is NASA, public domain.

## Sources

- How we measured: [methods for this post](methods/06-program-alarm.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- *Apollo 11 Mission Report*, MSC-00171, NASA, 1969: [Table 5-I, lunar descent event times, p. 5-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=62); [§16.2.5, computer alarms during descent, pp. 16-12 to 16-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=291); [§13.1, checklist changes, p. 13-1](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=269); §12.1, crew heart rates, pp. 12-1 to 12-2.
- Jack Garman, [NASA Johnson Space Center oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), interviewed by Kevin M. Rusnak, 27 March 2001, pp. 21-25.
- NASA Goddard Space Flight Center, [*Rules for the Design, Development, and Operation of Flight Systems*, GSFC-STD-1000 Rev. I](https://standards.nasa.gov/system/files/tmp/GSFC-STD-1000RevI_Approved_0.pdf), 2025, Rule 3.07 and Table 3.07-1, pp. 54-55.
- Netflix, [Chaos Monkey](https://github.com/Netflix/chaosmonkey), project page.
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), 2004.
- Apollo Lunar Surface Journal, [Apollo 11 landing transcript and commentary](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.landing.html).
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md), [Carry On](12-carry-on.md), [The Only Way Home](13-the-only-way-home.md).
- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca; file names and line links are that commit's.
