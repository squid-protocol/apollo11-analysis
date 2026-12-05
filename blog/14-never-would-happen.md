---
title: "Never Would Happen"
subtitle: "Should code protect astronauts from their own mistakes?"
---

<!--
DRAFT SHELL for gitgalaxy.io: series post 09 (Part 3, "Failure"), file 14. Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md. Old subtitle (2026-12-04): "Margaret Hamilton was told Apollo's
astronauts would never call up the launch-pad program in flight. On Apollo 8, one did. The command module's code
before and after shows what changed." Still: img/stills/apollo8-p01.png (Apollo 8, coasting home, re-captioned; tools/mission_gif.py --stills).
Outline: blog/outlines/part2-3-landing-and-failure.md, 'Post 9. "Never Would Happen"', with the owner's edits of
2026-12-03 evening (no interactive; the GTSCPSS guard quoted inline as a short code block).
Source material: blog/05-when-to-give-up.md "What it says about hope" (the Hamilton paragraph and the Apollo 14
paragraph move here; draft 05 keeps a one-line pointer). Fact check: blog/outlines/fact-check-2026-12-03.md rows 94-99.
Owns (one home per fact): Hamilton, Lauren and P01; "Never would happen"; Lovell's Apollo 8 entry; the NODOP01 guard
(Comanche 055) and its absence (Colossus 237/249); the Apollo 14 solder and Eyles's 61 keystrokes.
Code: every AGC quote is from Virtual AGC at commit b2608ca, checked with tools/check_quotes.py; "##" transcriber
lines are left out of quotes and code blocks. Provenance: Colossus 237 and 249, Comanche 055, Artemis 072 and
Luminary 131 are original listings; Comanche 045 (Apollo 10) and Luminary 178 (Apollo 14) are reconstructions
whose checksums match NASA's drawings, so we cite their instructions and never quote their comments
(earlier_missions/FINDING.md, later_missions/FINDING.md).
Memory overlap (W-matrix vs P01 storage) checked by assembling Colossus 237 with the Virtual AGC assembler (yaYUL from
the same checkout, 0 fatal errors): W = E5,1400-1641; P01/system-test storage starts at E5,1400 (AZIMUTH), LENGTHOT
E5,1412, GENPL E5,1444.
Revised 2026-12-04 after four reviews (blog/reviews/post09-never-would-happen-2026-12-04.md).
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
-->

<p class="track">The flight · 4 of 4</p>

> **Draft.** The code is quoted from the Virtual AGC transcription of the Apollo flight programs (commit b2608ca) and linked to its lines. Before-and-after comparisons use listings typed from original printouts unless the text says a program is a reconstruction. People's words come from transcripts and interviews, cited where they appear.

![Apollo 8, coasting home: P01 by mistake. Mission time 106:27:28, Wednesday 25 December 1968, 6:18 PM EST. Command module computer (Colossus 237): Lovell keys a star number where a program number belongs, P01 (prelaunch) starts, platform alignment lost; the crew realigns on the stars. No lunar module on Apollo 8.](img/stills/apollo8-p01.png)

Margaret Hamilton led the software work for the command module at MIT's Instrumentation Laboratory, and she often brought her daughter Lauren to the lab on nights and weekends. As Hamilton told it, Lauren, then four, was playing astronaut at a simulator one day and crashed it. She had called up P01, a program meant only for the launch pad, "in the middle of the mission", in Hamilton's words ([MIT Technology Review, 2019](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/); [MIT News, 2026](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). Hamilton wanted the flight software to refuse. On Christmas Day 1968, on the way home from the Moon, an astronaut made the same keystroke. The listings for Apollo 8 and Apollo 11 show what the program did before that day, and what it did after.

<!-- EDITOR: the Lauren story is second-hand in every version we have (TR 2019 quoting her; MIT News 2026; the FT obituary). TR says "the team's simulators", MIT News "the command module simulator". Check Lauren's age against the dates: if she was born in 1959, "four" would put the incident before the Apollo flight-software work. -->

Programs on the Apollo computer had numbers. A crewman asked for one by typing Verb 37, the program number and ENTER on the [keyboard](06-the-fourth-astronaut.md). P01 was the first step of readying the spacecraft's guidance platform before launch. The platform is a set of gyroscopes on gimbals that holds still in space while the spacecraft turns around it, so the computer can always tell which way the ship is pointing. On the pad, P01 let the platform find its bearings against the spinning Earth. In flight, with the platform already lined up on the stars, starting P01 throws that alignment away.

In 2001, at the first conference of MIT's Apollo Guidance Computer History Project, Hamilton described the argument this way ([transcript](http://web.archive.org/web/2005/http://hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm)):

> "And one of the things I remember trying very hard to do was to get permission to be able to put more error detection and recovery into the software. So that if the astronaut made a mistake, the software would come back and say 'You can't do that.' But we were forbidden to put that software in because it was more software to debug, to work with. So one of the things that we were really worried about is what if the astronaut made a mistake -- We were also told that the astronauts would never make any mistakes, because they were trained never to make mistakes. (Laughter) So we were very worried that what if the astronaut, during mid-course, would select pre-launch, for example? Never would happen, they said. Never would happen. (Laughter) It happened."

A sentence in the documentation went in instead. In the same talk she quoted it from memory: "Do not select PO1 mid course." Of that note, after Apollo 8, she said: "I was so happy that that [sic] it was in there." <!-- DECIDED (owner 2026-12-03): "mid course", her spelling "PO1". In the same talk she also gives it as "do not select PO1 during flight." Wired (2015) prints "Do not select P01 during flight." -->

## Christmas Day, 1968

Apollo 8 was the first crewed flight to the Moon. Four days after launch it had left lunar orbit and was coasting home, and Jim Lovell, the command module pilot, was taking star sightings for navigation. In Houston it was Christmas Day ("How was Christmas at your house today?" Bill Anders asked the ground at 102:08:16). At 106 hours 27 minutes into the flight, Lovell called down ([Apollo 8 Flight Journal, day 5](https://apollojournals.org/afj/ap08fj/24day5_green.html)):

> 106:27:28 Lovell: Roger. For some reason, we suddenly got a Program 01 and a 'No Attitude' light on our computer.

The "No Attitude" light meant the computer no longer knew which way the ship was pointing. Michael Collins was the capsule communicator that day; seven months later he would fly to the Moon on Apollo 11. At 106:30:04 he asked whether the crew had keyed "Verb 37 Enter. 01 Enter". Half an hour later Lovell had worked it out:

> 107:01:02 Lovell: It was my goof; I must have put in 3701 instead of 3723 and star 01.

He meant to call up P23, the star-sighting program, and then name star 01. The 01 was the next thing he would type anyway; it went in one step early, as the program number.

The recovery took the rest of the hour. On Houston's instructions the crew realigned the platform on two stars, about 21 minutes after the error, and by about 107:00 Lovell had fine-tuned it to a reference orientation radioed up from the ground.[^recovery] The spacecraft's estimate of its own position and velocity was untouched: "your state vector is just fine; it's still tickety-poo", Collins said. Popular accounts, including the 2019 magazine article and the 2026 obituary, say Apollo 8's navigation data vanished, but the transcript shows it did not.

[^recovery]: Frank Borman reported the two-star realignment done at 106:48:29; Lovell finished fine-tuning at about 107:00:38; Collins's "tickety-poo" came at 107:05:51 ([Apollo 8 Flight Journal, day 5](https://apollojournals.org/afj/ap08fj/24day5_green.html)).

One thing had been damaged. Collins at 107:38:44: "Your W-matrix shared some memory locations with P01; therefore, the W-matrix that you have right now is not a good one". The W-matrix is the computer's running estimate of how far to trust its own navigation, the weighting that decides how much each new star sighting moves the answer. Houston read up a short procedure to reset it to the values loaded earlier in the flight. At 108:09:56 Collins confirmed the W-matrix was "the only thing in the computer memory that is changed".

"Shared some memory locations" is a claim about the code, and we checked it. The command module had 2,048 words of memory it could write to. Programs that never ran at the same time were laid on top of each other in it ([Travel tips!](08-many-tenants.md) tells that story). In Colossus 237, the program Apollo 8 flew, the W-matrix and P01's working numbers are assigned to the same block ([ERASABLE_ASSIGNMENTS.agc, lines 2627-2632](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2627-L2632) and [lines 2819-2821](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2819-L2821)). We assembled the program with Virtual AGC's assembler to be sure. Both start at the same address. The memory plan made the same bet as the missing check, that P01 would never run once the ship had left the pad.

<details class="curious">
<summary>For the curious: how much of the W-matrix P01 sat on</summary>

**1. Where is the W-matrix in Apollo 8's program?** At erasable address 2400, the first word of bank E5, 162 words long ([Colossus 237, ERASABLE_ASSIGNMENTS.agc, lines 2627-2632](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2627-L2632)):

```
#          W-MATRIX STORAGE.                                              (162D)

W               EQUALS  2400            # B(162)

EMATRIX         =       W        +120D  # B(42E    USED TO CONVERT W TO 6X6
END-W           EQUALS  W        +162D  # **NEXT AVAILABLE LOC AFTER W MATRIX**
```

**2. Where is P01's storage?** In the system-test block, laid over the same bank as overlay 0 ([lines 2819-2847](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2819-L2847), shortened):

```
#          *-*-*-*-  OVERLAY 0 IN EBANK 5 -*-*-*-*

#          SYSTEM TEST STORAGE.                                           (174)

AZIMUTH         ERASE   +1
LATITUDE        ERASE   +1
...
TAZEL1          ERASE   +5
TEMPTIME        ERASE   +1
TMARK           ERASE   +1
GENPL           ERASE   +134D
```

**3. What addresses does the assembler give them?** Virtual AGC's assembler, run on Colossus 237, places them like this (octal addresses in bank E5):

| Name | First word | Last word | Words |
|---|---|---|---|
| `W` | 1400 | 1641 | 162 |
| `AZIMUTH`, the start of the test block | 1400 | | |
| `GENPL`, the last item, 135 words | 1444 | 1652 | 135 |

**4. How much overlaps?** The test block's `ERASE` lines reserve 1400 to 1652, and `W` runs from 1400 to 1641. Every one of the matrix's 162 words has a test-program name on it. "Shared some memory locations", in Collins's words, was all of them.

</details>

## Apollo 8's program, and Apollo 11's

Here is where Verb 37 sent the computer when the program number was 01, in Colossus 237:

```
GTSCPSS         CAF     ONE             # CALLED BY V37.
                TS      GEOCOMP1        # THIS IS THE LEAD IN FOR COMPASS.
```

<small>[Colossus237, IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 856-857](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/IMU_CALIBRATION_AND_ALIGNMENT.agc#L856-L857)</small>

It sets the gyrocompass going. Nothing asks whether the spacecraft is still on the pad. We searched the whole path from the keyboard to these lines for a check somewhere else, and there is none. The program for the next flight, finished two months before Christmas 1968, opens P01 the same way ([line 882](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus249/IMU_CALIBRATION_AND_ALIGNMENT.agc#L882)).

Comanche 055, the program in Apollo 11's command module, starts P01 differently:

```
GTSCPSS         CA      FLAGWRD1        # CALLED BY V37
                MASK    NOP01BIT
                EXTEND
                BZF     GTSCPSSA
                TC      POODOO
                OCT     1521            # NODO ALARM FOR P01 - P11 ALREADY DONE
```

<small>[Comanche055, IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 870-876](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/IMU_CALIBRATION_AND_ALIGNMENT.agc#L870-L876) (one transcriber's page mark inside the range is left out)</small>

It looks at one bit in a word of flags. If the bit is clear, it carries on into the old gyrocompass code. If it is set, it raises alarm 1521 and gives up the request through POODOO, the computer's "abandon this program" routine ([Carry On](12-carry-on.md) describes it). The bit is called NODOP01, "P01 NOT ALLOWED" ([ERASABLE_ASSIGNMENTS.agc, lines 512-513](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L512-L513)). P11, the program that starts at liftoff, sets it ([P11.agc, lines 233-234](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L233-L234)). From the moment the rocket leaves the pad, P01 is locked out, and nothing in the program unlocks it.

In Apollo 8's program, a fresh start, which the crew could order themselves ([Carry On](12-carry-on.md) describes it), put every flag back to its starting value. In Apollo 11's, the lock survives it: `MASK	NOP01BIT	# LEAVE NODOP01 FLAG UNTOUCHED` ([FRESH_START_AND_RESTART.agc, lines 238-241](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L238-L241)). The alarm list names the mistake outright: "P01 ILLEGALLY SELECTED" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 982](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L982)).

<details class="curious">
<summary>For the curious: Lovell's keystroke in both programs</summary>

Follow "Verb 37, 01, Enter" through Colossus 237 (Apollo 8) and Comanche 055 (Apollo 11).

**1. Does Verb 37 accept 01?** Yes, in both. P01 is in the table of programs Verb 37 accepts (Colossus 237, [FRESH_START_AND_RESTART.agc, line 1205](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L1205); Comanche 055, [line 1347](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L1347)). The table sends it through a one-line lead-in ([SYSTEM_TEST_STANDARD_LEAD_INS.agc, line 131](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/SYSTEM_TEST_STANDARD_LEAD_INS.agc#L131)) to P01's entry, `GTSCPSS`.

**2. Does any guard look at which program was asked for?** Not in Apollo 8's program. Verb 37 in Colossus 237 did refuse new programs at awkward moments, with alarm 1520 ("V37 REQUEST NOT PERMITTED AT THIS TIME"). If the engine was burning, it switched to the idle program ([FRESH_START_AND_RESTART.agc, lines 784-832](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L784-L832); [alarm list, line 912](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L912)). None of these looks at which program was asked for. NODOP01 and alarm 1521 appear nowhere in Colossus 237, or in Colossus 249, the next command module program, flown on Apollo 9 and released to the rope manufacturer in October 1968 (MIT R-700, Vol. III, Table 4-II).

**3. What does P01's entry do?** In Apollo 8's program it starts the gyrocompass at once. In Apollo 11's it first checks the NODOP01 bit, which P11 set at liftoff, and so raises alarm 1521 and abandons the request (the two code blocks above).

**4. Which bit is it, exactly?** Flags are numbered, and the definition gives both forms ([Comanche 055, ERASABLE_ASSIGNMENTS.agc, lines 511-513](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L511-L513)):

```
# BIT 12 FLAG 1
NODOP01         =       018D            # P01 NOT ALLOWED       P01 ALLOWED
NOP01BIT        =       BIT12
```

Flag word 1 holds flags 15 to 29, flag 15 in its top bit, bit 15. Flag 18 is three further down: bit 15 − 3 = bit 12. `BIT12` is octal 04000, the number 2,048 ([FIXED-FIXED_CONSTANT_POOL.agc, line 52](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FIXED-FIXED_CONSTANT_POOL.agc#L52)).

**5. Follow Lovell's keystroke through the check.** At liftoff P11 sets the flag (`TC UPFLAG`, `ADRES NODOP01`, [P11.agc, lines 233-234](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L233-L234)), so bit 12 of `FLAGWRD1` is 1. On the way home:

| Instruction | A afterwards (octal) | |
|---|---|---|
| `CA FLAGWRD1` | the flag word, bit 12 set | load it |
| `MASK NOP01BIT` | 04000 | keep only bit 12 |
| `EXTEND`, `BZF GTSCPSSA` | 04000 | not zero: no branch to the gyrocompass |
| `TC POODOO`, `OCT 1521` | | alarm 1521; the request is abandoned |

On the pad, before liftoff, the same `MASK` leaves 00000, `BZF` branches, and P01 runs as before.

**6. How does the fresh start keep the lock?** In Apollo 8's program a fresh start copied a whole set of starting values over the flag words, two at a time ([Colossus 237, FRESH_START_AND_RESTART.agc, lines 206-208](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L206-L208)):

```
                EXTEND                  # INITIALIZE SWITCHES ONLY ON FRESH START.
                DCA     SWINIT
                DXCH    STATE
```

Apollo 11's handles flag word 1 on its own ([Comanche 055, lines 238-241](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L238-L241)):

```
                CA      FLAGWRD1
                MASK    NOP01BIT        # LEAVE NODOP01 FLAG UNTOUCHED
                AD      SWINIT +1
                TS      FLAGWRD1
```

`MASK NOP01BIT` clears every bit of the old flag word except bit 12, then `AD SWINIT +1` adds the starting values for the other flags. A lock that was set stays set.

**7. Does a fresh start clear the lock?** Apollo 8's fresh start resets all the flag words ([FRESH_START_AND_RESTART.agc, lines 206-224](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L206-L224)); there was no lock to clear. Apollo 11's leaves NODOP01 untouched ([lines 238-241](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L238-L241)).

**8. Is there a back door?** P07, a ground test of the platform, is started with Verb 92. In Colossus 237, Verb 92 checked only that the computer was idle ([EXTENDED_VERBS.agc, line 462](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/EXTENDED_VERBS.agc#L462)). Comanche 055 adds "IS NODOP01 FLAGBIT ON? (SET BY P11)" ([EXTENDED_VERBS.agc, lines 492-498](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXTENDED_VERBS.agc#L492-L498)), so the same lock covers P07.

The whole change touched six files: the P01 entry, the flag definition, P11, the fresh start, Verb 92 and the alarm list.

Later programs kept it. Artemis 072, the command module program for Apollo 15 to 17, opens P01 with the same check under a new alarm number, 21521 ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 702-707](https://github.com/virtualagc/virtualagc/blob/b2608ca/Artemis072/IMU_CALIBRATION_AND_ALIGNMENT.agc#L702-L707)), listed as "P01 OR P07 ILLEGALLY SELECTED" ([line 996](https://github.com/virtualagc/virtualagc/blob/b2608ca/Artemis072/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L996)); the new number belongs to a renumbering of the whole list.

</details>

When did the lock arrive? It was certainly there on Apollo 11, and probably on Apollo 10. Apollo 10's program survives only as a modern rebuild, so we cannot be sure.

<details class="method">
<summary>How we checked: dating the lock</summary>

**1. What came between Apollo 8's program and Apollo 11's?** MIT's records list Comanche 44 (February 1969) and Comanche 45 Rev. 2 (April 1969, flown on Apollo 10) as the next command module releases after Colossus 249 (R-700, Table 4-II). That table lists releases to the manufacturer, not every internal revision.

**2. Can we read them?** Not in the original. Neither listing has survived. Virtual AGC rebuilt Comanche 44, and then 45, starting from Comanche 055.

**3. Does the rebuilt Apollo 10 program have the lock?** Yes. Its P01 entry has the same instructions ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 847-853](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche045/IMU_CALIBRATION_AND_ALIGNMENT.agc#L847-L853)).

**4. How far can we trust the rebuild?** The rebuilt 045 matches NASA's recorded checksums. But the rebuild started partly from the very program we are comparing it with, so on its own it is weak evidence. Hence "probably".

</details>

The code cannot tell us why. MIT's obituary of Hamilton says that after Apollo 8 "her proposed changes were integrated into the program" ([MIT News, 2026](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). The listings agree on timing: no lock in the two programs finished before the flight, a lock in the ones we can read from after it. But the same obituary repeats the vanished-navigation story the transcript contradicts. And we have not found the change request that ordered the lock, or Hamilton describing it in her own words. <!-- UNVERIFIED: that the guard was added because of Apollo 8. MIT News asserts it; the code shows only before and after. -->

The objection Hamilton reported, more software to debug, had weight. Every check in a flight program cost words of a memory that could not be changed once it was woven into [rope](06-the-fourth-astronaut.md), time on a busy processor, and the testing Hamilton names. Astronauts trained for months on these keyboards, so leaving P01 unguarded was not a foolish bet.

In the lunar module the question never came up: Luminary 099, Apollo 11's lunar module program, has no program 01 in its Verb 37 table at all ([FRESH_START_AND_RESTART.agc, lines 1125-1155](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L1125-L1155)), so the same keystrokes there would only have lit the operator error lamp.

## The other way around: Apollo 14

On Apollo 14, two years after Apollo 8, the fault was in the hardware and the protection had to come from people. About three and a half hours before the descent began, with Alan Shepard and Edgar Mitchell in the lunar module *Antares*, Houston saw the computer reading the ABORT button as pressed. Nobody had pressed it. When the crew tapped the panel next to the button, the signal went away, then came back. That "suggested that the abort switch problem was caused by a stray piece of solder floating around in the switch" ([Apollo Lunar Surface Journal, Apollo 14 landing](https://apollojournals.org/alsj/a14/a14.landing.html)).

During the descent, the abort monitor ([The Only Way Home](13-the-only-way-home.md) describes it) would have taken a single false press as a real one, and the landing would have been over. The monitor, though, skips the button if the program already running is P71, the abort program, since there is no point starting an abort during an abort. So MIT worked out a procedure that told the computer an abort was already running. Don Eyles, who had written the monitor, put it this way: "The workaround simply changed a few registers, first to fool the abort monitor into thinking that an abort was already in progress, and then to clean up afterward so that the landing could continue unaffected. The procedure radioed up and flawlessly executed by the astronauts involved 61 DSKY keystrokes." ([Eyles, "Tales from the Lunar Module Guidance Computer", 2004](https://www.doneyles.com/LM/Tales.html)).

<details>
<summary>The check the trick relied on</summary>

```
10,11           CA      FLAGWRD9        # IS THE LETABORT FLAG SET ?
                MASK    LETABBIT
                EXTEND
                BZF     LANDISP         # NO. PROCEED TO R10.

P71NOW?         CS      MODREG          # YES.  ARE WE IN P71 NOW?
                AD      1DEC71
                EXTEND
                BZF     LANDISP         # YES.  PROCEED TO R10.
```

<small>[Luminary131, P70-P71.agc, lines 62-70](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary131/P70-P71.agc#L62-L70): the Apollo 13 program, the last lunar module listing typed from a printout before Apollo 14. MODREG holds the number of the running program. Apollo 14's own program, Luminary 178, survives only as a reconstruction, with the same check ([lines 68-74](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary178/P70-P71.agc#L68-L74)).</small>

</details>

About four minutes before ignition, Shepard read out the first entry and Mitchell keyed it: "NOUN 62 is VERB 21, NOUN 01 ENTER, 10 10, ENTER; 107, ENTER" (107:58:11). The 107 is P71's number, written in the octal digits the keyboard used for raw memory. The descent engine lit at 108:02:29.

Mitchell keyed the rest of the entries with the engine burning, ending by putting the real landing program's number back, and told Shepard "you can reduce your Throttle to Minimum" (108:03:32). At 108:03:57: "Okay, Houston. The procedure is complete." <!-- EDITOR: the expert review (2026-12-04) reads the ALSJ commentary (Fjeld at 107:28:19; 108:02:54 citing Mission Report Table 8-V) as: the MODREG trick stopped the automatic throttle-up, and Shepard advanced the throttle by hand at about 27 s. Confirm in the ALSJ before stating the manual throttle-up outright. ALSJ times: first entry 107:58:11-107:58:26, ignition 108:02:29, remaining entries 108:02:58-108:03:57. -->

The rope could not change. The memory that could change, 2,048 words here as in Apollo 8's command module, was the only way in. The protection came from people at a keyboard, typing into it with the engine running. By Apollo 17 Eyles was testing "erasable memory programs", snippets of code that could be loaded into spare working memory "to handle certain malfunctions — an idea that was a legacy of the Apollo 14 incident" (Eyles, "Tales"). <!-- EDITOR: the dash in this quote is the HTML entity &#151; in Eyles's page (an em dash). -->

## What nobody foresaw

Shepard and Mitchell kept the lunar module's program from acting on a switch it had no way to doubt. Hamilton had wanted her refusal before Apollo 8 flew. She was allowed a sentence in the documentation, and more than thirty years later she said she was glad it had been there.

<!-- EDITOR: the 2001 talk, per the expert review, also says controllers went back to "read the program notes" after Apollo 8; the full block could not be re-fetched. Proof the whole 2001 quote and this sentence against the transcript by hand. -->

Knowing only what Lauren had done, would you have spent the memory on the check in 1968?

---

**Next:** [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md)\
One of MIT's fault reports from July 1969 describes its run as the flight of Apollo 11 itself, and sums up the cost to the mission in one word.

## Before publishing

- [x] 2026-12-05 text-dump pass: lock dating now conclusion first with the release-list/rebuild steps in a fold; before/after fold rebuilt to follow Lovell's keystroke (Comanche 055 V37 table line 1347 added); recovery timestamps to a footnote; P07 and Colossus 249's release date moved into the fold; Luminary 099 no-P01 line its own paragraph.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: nested quote in Hamilton's block now single quotes ('You can't do that.'); "the night before the landing" -> "about three and a half hours before the descent began" (ALSJ: Houston asks to look at a bit 104:29:57, abort bit "looks set" 104:31:02, ignition 108:02:29; the earlier "[x] Date dropped" item below was not applied until now); "the same 2,048 words" -> "2,048 words here as in Apollo 8's command module" (different computers); "full reset" -> "fresh start" (the code's term, as in Carry On, linked); paragraph 5 ("programs this series reads show it") cut; "show why" -> "explain the timing"; last section cut to the Apollo 14 image, Hamilton and the question (recap removed); footer no longer uses "The series turns" or post 10's 16-keystroke closing image, now hooks on LNY-89 from post 10's middle. Rejected: none.
- [x] 2026-12-05 three-track pass: opening (Hamilton and Lauren) kept, "This post follows one of those warnings" rephrased; closing paragraph now lands the flight track's question (the line between the program's decisions and the crew's, fixed in the rope and moved by Apollo 8 and Apollo 14); closing reader question kept as the track's only question ending; teaser written for The Bugs That Flew (the ZOOM line and the 16-keystroke recovery).
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): subtitle is the post's question (old subtitle kept in the header comment); "Part 9 of 12" dropped; closing question kept; "Part 4 reads the code as a record..." replaced by the Next footer; rope gets a link to post 01. No still (Apollo 8 re-caption owed).
- [x] 2026-12-05 technical folds: Lovell's-keystroke fold works NODOP01 = flag 18 = bit 12 = octal 04000 through CA/MASK/BZF, and shows both fresh starts (Colossus 237 206-208 vs Comanche 055 238-241); new fold maps W (E5,1400-1641) against the Colossus 237 system-test block (E5,1400-1652, assembled with yaYUL): all 162 words overlaid. Dating fold relabelled How we checked. Listings tab-expanded.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post09-never-would-happen-2026-12-04.md): 5 corrections; a "he" with no antecedent (now Eyles), a tense slip after her death, one comma moved outside a quotation, "operator error lamp" as in post 8, one British "round".
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post09-never-would-happen-2026-12-04.md): removed three pseudo-clefts and two colon setups, split the NODOP01, Comanche-dating, solder and W-matrix sentences, named the W-matrix and P11 as subjects, cut "the lesson stuck".
- [x] 2026-12-04 review fixes: Lauren hedged as Hamilton's telling and split from the 2001 talk; "extra sightings" cut (Collins 107:38:44 resets the W-matrix to the post-TEI values); Comanche 44/45 provenance corrected (both rebuilt from 055; MAIN.agc header "Created from Comanche 44"); "Comanche 45 Rev. 2, April 1969" per R-700; vanished-navigation story flagged against the AFJ; "lied" and "went to full throttle" removed; Apollo 14 fix credited to MIT; RCS aside and the summary section cut.
- [ ] Lauren's age vs the dates (see EDITOR note under the opening).
- [ ] Proof the full 2001 block quote by hand (the expert could check fragments only).
- [ ] Apollo 14 manual throttle-up: confirm in the ALSJ before stating it (EDITOR note).
- [ ] Owner call: keep the one-line closing question (publisher) or cut it (HN).

- [x] Hamilton's 2001 words copied from the conference transcript (archived hrst.mit.edu page, 27 July 2001); spelling "PO1" and "mid course" kept (owner decision 2026-12-03). The talk does not mention Lauren.
- [x] Lauren: Hamilton's own words "in the middle of the mission" are from MIT Technology Review (Cara Giaimo, 16 August 2019); MIT News 2026 tells the same story. Both are articles quoting her; we found no account in her own writing (her IEEE Software 2018 article does not tell it).
- [x] Apollo 8 times and words from the Apollo 8 Flight Journal, day 5 (Green Team): 106:27:28, 106:30:04, 106:48:29, 106:55:08, 107:00:38, 107:01:02, 107:05:51, 107:38:44, 108:09:56; Christmas from 102:08:16.
- [x] W-matrix overlap: Colossus 237 ERASABLE_ASSIGNMENTS.agc 2623-2632 and 2817-2831; assembled with yaYUL from the b2608ca checkout (0 fatal errors): W at E5,1400 (162 words), system-test storage from E5,1400.
- [x] Guard absent: Colossus 237 IMU_CALIBRATION_AND_ALIGNMENT.agc:856, Colossus 249 :882; no NODOP01 or OCT 1521 anywhere in either (grep). V37 path checked (FRESH_START_AND_RESTART.agc 775-850, table 1153/1205, lead-in SYSTEM_TEST_STANDARD_LEAD_INS.agc:131).
- [x] Guard present: Comanche 055 IMU_CALIBRATION_AND_ALIGNMENT.agc 870-876, ERASABLE_ASSIGNMENTS.agc 512-513, P11.agc 233-234, FRESH_START_AND_RESTART.agc 238-241, EXTENDED_VERBS.agc 492-498, ASSEMBLY_AND_OPERATION_INFORMATION.agc 982. Comanche 045 (reconstruction) 847-853; Artemis 072 (original) 702-707 and 996; Comanche 067/072 and Skylark 048 (reconstructed or disassembled) also have it.
- [x] Release dates: R-700 Vol. III (Hall, August 1972), Table 4-II, printed p. 153: Colossus 249 to manufacturer Oct. 1968; Comanche 44 Feb. 1969, Comanche 45 Mar. 1969. EDITOR: eyeball the page number on the ibiblio scan (we read the Computer History Museum copy).
- [ ] OPEN: was the guard added because of Apollo 8? MIT News (2026) says so; the code agrees on timing only. Look for the Colossus 2 / Comanche program change request (PCR) list, Hamilton's oral histories, or *Sunburst and Luminary*. Until then the text says "the code cannot tell us why".
- [ ] OPEN: "Comanche 44 was the first CM release after Apollo 8" reads Table 4-II, which lists releases to the manufacturer, not every internal revision.
- [x] Apollo 14: solder hedged ("suggested", ALSJ); 61 keystrokes and "I had written the code" in Eyles's own text (Tales, 2004); times from the ALSJ transcript; MODREG check in Luminary 131 P70-P71.agc 62-70 (original), Luminary 178 68-74 (reconstruction), Luminary 099 78-87.
- [x] Date dropped ("the night before the landing"): the abort bit was seen at 104:29:57, late 4 Feb Houston time (expert).
- [ ] ALSJ attributes the MODREG plan to MIT through Paul Fjeld's commentary; the "backside pass" wording is the Journal's. Eyles's own longer account (*Sunburst and Luminary*, 2018) is not read.
- [ ] Link targets: posts 7 and 8 (`12-carry-on.md`, `13-the-only-way-home.md`) are being drafted in parallel; check the LETABORT and POODOO ladder wording matches them.
- [ ] Reader test: can someone who has not read posts 1, 3, 7 and 8 follow it?
- [ ] Retarget links to other posts when the series is published.

## Sources

- Terms used across the series: [glossary](methods/glossary.md); how the series measures and quotes: [methods](methods/index.md).
- Margaret Hamilton, remarks, Apollo Guidance Computer History Project, first conference, MIT, 27 July 2001: [archived transcript](http://web.archive.org/web/2005/http://hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm) (also at [archive-it](https://wayback.archive-it.org/9060/20230418124557/https://authors.library.caltech.edu/5456/1/hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm)).
- Cara Giaimo, ["Margaret Hamilton"](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/), *MIT Technology Review*, 16 August 2019 (Lauren and P01, in Hamilton's words).
- ["Margaret Hamilton, computing pioneer who led software development for the Apollo program, dies at 90"](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007), MIT News, 7 October 2026.
- Robert McMillan, ["Her Code Got Humans on the Moon—And Invented Software Itself"](https://www.wired.com/2015/10/margaret-hamilton-nasa-apollo/), *Wired*, 13 October 2015 (the note's "during flight" wording).
- Apollo Flight Journal, [Apollo 8, day 5: the Green Team](https://apollojournals.org/afj/ap08fj/24day5_green.html).
- Apollo Lunar Surface Journal, [Apollo 14: landing at Fra Mauro](https://apollojournals.org/alsj/a14/a14.landing.html).
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, 6 February 2004.
- Eldon C. Hall, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), MIT Charles Stark Draper Laboratory, August 1972, Table 4-II, p. 153.
- Virtual AGC, source code of Colossus 237 and 249, Comanche 045 and 055, Artemis 072, Luminary 099, 131 and 178, commit b2608ca: <https://github.com/virtualagc/virtualagc>; provenance from the [Colossus](https://www.ibiblio.org/apollo/Colossus.html) and [Luminary](https://www.ibiblio.org/apollo/Luminary.html) pages and this repo's `earlier_missions/FINDING.md` and `later_missions/FINDING.md`.
