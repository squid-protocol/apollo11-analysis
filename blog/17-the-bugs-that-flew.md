---
title: "The Bugs That Flew to the Moon"
subtitle: "Which faults flew to the Moon, and why were they allowed to?"
---

<!--
DRAFT for gitgalaxy.io: series post 10 (owner 2026-12-05: it opens "The record").
Evidence: research/fixes-after-apollo11/FINDINGS.md and catalogue-099-116.md (every LUMINARY memo item from
revision 100 to 116, matched to code). Anomaly reports LNY-63 and LNY-89 read from the page images, not OCR.
Interactive: bugs/index.html, built by tools/bugs_data.py from bugs/spec.json (every highlighted line checked).
Owns: the anomaly reports, the flown faults, the bug viewer. Program Alarm owns the 1201/1202 alarms; Frequent
Flyers owns what changed after Apollo 11 in general.
Credit rule: these are MIT's findings, recorded in 1969. We matched them to the code; we did not discover them.
-->

<p class="track">The record · 1 of 4</p>

> **Draft.** Every bug here was found and written down by MIT's Instrumentation Laboratory or its reviewers, most of them before launch. We matched each report to the exact lines in the program that flew. One of these faults lay behind the landing's 1202 alarms, and at least three were reported during or after the flight.

## Two names for one task

The programmer Don Eyles opened a memo to the rest of MIT's team with an admission. "Due to some stupid coding in the 'master ignition routine'", it began. The coding was one line, line 596 of the routine's file, in the program that landed Apollo 11. It gives one routine a second name: `ZOOM = P40ZOOMA`. It looks like bookkeeping. In the wrong second, it could leave the lunar module descending with its engine at low thrust and its landing guidance switched off.

Eyles sent the memo on 11 June 1969, five weeks before launch. The line flew to the Moon anyway. By our count from MIT's records, 24 other faults flew with it that Apollo 12's program had fixed. Most had been reported before launch. One turned up during the flight, and two more were written up after it, among them the radar fault behind the landing's alarms. The reports survive, typed on forms, signed and dated, and so does the code they describe. Nearly sixty years on, each report can be read next to its lines.

## How a bug was written down

When anyone found a fault in the lunar module's program, MIT logged it as a Software Anomaly Report, numbered LNY-1, LNY-2 and so on, on a NASA form. The form asked the questions a flight controller would ask: what goes wrong, what the crew would see, how to avoid it, how to recover, and whether to fix it now, work around it, or wait.

The lunar module's program was called Luminary. Apollo 11 flew revision 99 of it, Luminary 099, and Apollo 12 flew revision 116. MIT's memos list every change in between. By our count, those changes fixed 25 faults that flew on Apollo 11. <!-- EDITOR: "most reported before launch": 19 of the 25 are repairs in revisions 100-107, whose memos (#91, #92, #94) are dated 7-14 July 1969. The six in revisions 109-112 are LNY-89 (flight of Apollo 11), PCR 847 and PCR 848 (after the flight), LNY-90 (report date not checked), LNY-81 and LNY-91 (1 July). --> The [full catalogue](../research/fixes-after-apollo11/catalogue-099-116.md) gives every item, its memo and its lines, and the [bug viewer](../bugs/index.html) shows 14 of them line by line. The sections below cover the ones with the best stories.

<details class="method">
<summary>How we counted: how we got 25</summary>

**1. Which changes count as repairs?** We count a change as a repair when its memo or anomaly report says it fixes an anomaly or error, or prevents a failure ([methods](methods/13-the-bugs-that-flew.md)). By our reading, 37 of the changes between revisions 99 and 116 are repairs.

**2. Which of those touch code that flew?** Twenty-three of the 37 repair code that flew on Apollo 11.

**3. Why 25 and not 23?** Two of those 23 changes fixed two faults each. So Apollo 11 flew with 25 faults that Apollo 12's program had fixed.

</details>

## The throttle that would not come up

The landing burn began with the engine at low thrust. Twenty-six seconds after ignition, a scheduled task throttled it up to full and connected the landing guidance to the navigation loop that ran every two seconds. The computer protected that task against a software restart ([Math Against the Clock](16-math-against-the-clock.md) explains restarts): if one came, a restart table would book the task again. In the flown program the task's code is this, in [`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 573-596](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L573-L596):

```
P63ZOOM         EXTEND
                DCA     LUNLANAD
                DXCH    AVEGEXIT

                TC      IBNKCALL
                CADR    FLATOUT
...
P40ZOOMA        TC      PHASCHNG
                OCT     3
                TCF     TASKOVER
...
ZOOM            =       P40ZOOMA
```

The first three instructions connect the landing guidance. The next two throttle up (`FLATOUT`). The last three, labeled `P40ZOOMA`, mark the step finished for the restart table and end the task.

If a restart came inside the 26 seconds, the restart table booked a task called `ZOOM` for the planned throttle-up time. The final line makes `ZOOM` another name for `P40ZOOMA`. So the rebooked task would run only the last three instructions and stop. The engine would stay at low thrust and the guidance would stay disconnected.

TRW, a contractor hired to check MIT's work, found it first. Its engineers read the printed listing of revision 97 and sent MIT a memo of questionable items on 23 April 1969. MIT logged this one as LNY-64 on 28 April and gave the cause as "Programmer Error". The report's recommendation was to "Fix program or be prepared to use recovery procedure depending on the likelihood of a restart in this time interval".

In June, Eyles wrote the recovery out for the crew, in three steps. First, throttle up by hand, on time, since no more than 3 seconds late was safe. Next, connect the guidance by keying in an address, which "requires the following 16 keystrokes: V21 N 1 E 1252 E 2462 E". He added, "The slightest mistake makes havoc." Last, hand the throttle back to the computer. Forget that step, he warned, and "about 40 seconds later the guidance equations will command the LM to thrust downwards."

<details class="curious">
<summary>For the curious: what the 16 keystrokes typed</summary>

Eyles's keystrokes did by hand what the skipped instructions would have done. Follow them through the assembled program.

**1. What did the skipped instructions do?** The first three lines of `P63ZOOM` copy a two-word address, `LUNLANAD`, into `AVEGEXIT`, the word that says where the navigation job goes when each pass ends. That is how the landing guidance gets connected.

**2. Where is `AVEGEXIT`?** At erasable address 1252 (octal). The memory-assignment file puts it one word after `DVTHRUSH` ([ERASABLE_ASSIGNMENTS.agc, line 672](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L672)), and the Virtual AGC assembler, run on the flown source, places it at 1252.

**3. What should go in it?** The address of `LUNLAND`, the start of the landing guidance ([LUNAR_LANDING_GUIDANCE_EQUATIONS.agc, line 127](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L127)). The assembler places `LUNLAND` at address 2462 in fixed-memory bank 31, and assembles `LUNLANAD` into the two words 02462 and 62067: the address, then the bank.

**4. What do the keystrokes say?** Verb 21 is "LOAD COMPONENT 1 INTO R1" and Noun 01 is "SPECIFY ADDRESS" in the program's verb and noun lists ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 195](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L195) and [line 497](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L497)). So the sequence reads as: load one word; at address 1252; the value 2462.

| Keys | Count | Meaning |
|---|---|---|
| V 2 1 N 1 E | 6 | load one word into memory |
| 1 2 5 2 E | 5 | at address 1252, `AVEGEXIT` |
| 2 4 6 2 E | 5 | the value 2462, the address of `LUNLAND` |

That is the 16 keystrokes. The procedure loads only the first of the two words, the address; the bank word is left as it was.

</details>

Apollo 11 flew with the recovery procedure. The fix went into revision 100, listed in a memo of 7 July 1969 as "Anomalies LNY-63 and LNY-64 were repaired", nine days before launch. A program had to be delivered months before a mission so its rope could be made and tested (Tomayko; [The Fourth Astronaut](06-the-fourth-astronaut.md) shows how ropes were made), and Apollo 11's rope held revision 99. In Apollo 12's program, `ZOOM` is a real entry point that checks which program is running and goes to the matching throttle-up code ([Luminary 116, lines 548-550](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L548-L550)):

```
ZOOM            TC              CHECKMM                         # P40 OR P63?
                DEC             63
                TCF             P40ZOOM
```

On the day, the window passed quietly. Ignition came at 102:33:05 mission time, about 4:05 PM Eastern on 20 July. The first restart came with the first 1202 alarm at 102:38:22, about 4:10 PM, five minutes after the window had closed.

The same line hid a second bug, which TRW's memo also caught and MIT logged the same day as LNY-63. When an engine failed, the code meant to cancel the pending throttle-up cancelled the wrong name, so a relit engine could throttle up "within a few seconds of ignition instead of at the nominal time". Revision 100 fixed both bugs.

<details class="curious">
<summary>For the curious: the cancel that missed</summary>

Follow a burn under P40, the program for engine burns other than the landing, in which the engine fails.

**1. What got booked?** At ignition, the code books the throttle-up task on the waitlist, the computer's list of timed tasks, under the name `P40ZOOM` ([lines 485-488](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L485-L488)):

```
                CA      ZOOMTIME
                TC      WAITLIST
                EBANK=  DVCNTR
                2CADR   P40ZOOM
```

**2. What does `P40ZOOM` do?** Five words that throttle up, then the three that close the step ([lines 581-590](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L581-L590)):

```
P40ZOOM         CAF     BIT13
                TS      THRUST
                CAF     BIT4

                EXTEND
                WOR     CHAN14

P40ZOOMA        TC      PHASCHNG
                OCT     3
                TCF     TASKOVER
```

`THRUST` is a counter at address 55 ([ERASABLE_ASSIGNMENTS.agc, line 149](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L149)). In [lines 581-586](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L581-L586), `CAF BIT13` / `TS THRUST` puts octal 10000 in it. Bit 4 of output channel 14 is "THRUST DRIVE ACTIVITY FOR DESCENT ENGINE" ([INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc, line 120](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INPUT_OUTPUT_CHANNEL_BIT_DESCRIPTIONS.agc#L120)), so `WOR CHAN14` sends the counter's pulses to the throttle.

**3. Where do the two names sit?** The assembler places each word at an address in fixed-memory bank 17:

| Address | Word (octal) | Source |
|---|---|---|
| 2015 | 34737 | P40ZOOM   CAF BIT13 |
| 2016 | 54055 | TS THRUST |
| 2017 | 34750 | CAF BIT4 |
| 2020 | 00006 | EXTEND |
| 2021 | 05014 | WOR CHAN14 |
| 2022 | 05353 | P40ZOOMA   TC PHASCHNG |

`ZOOM = P40ZOOMA` makes `ZOOM` mean 2022, five words past the task that was booked at 2015.

**4. What did the cancel ask for?** When the engine failed, the recovery code was meant to cancel that task. It asks to cancel `ZOOM` instead, under a comment that states the intent ([lines 639-640](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L639-L640)):

```
                TC      KILLTASK        # KILL ZOOM, IN CASE IT'S STILL TO COME
                CADR    ZOOM
```

The assembler turns `CADR ZOOM` into the word 36022: bank 17 times octal 2000 is 36000, plus 22 for the place in the bank.

**5. Why did it miss?** `KILLTASK` rebuilds the address from that word and compares it with each booked task ([lines 1026-1040](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L1026-L1040)):

```
                TS      ITEMP3          # CADR IS IN A
                MASK    LOW10
                AD      BIT11
                TS      ITEMP4          # GENADR OF TASK

                CS      LOW10
                MASK    ITEMP3
                TS      ITEMP3          # FBANK OF TASK

                ZL
ADRSCAN         INDEX   L
                CS      LST2
                AD      ITEMP4          # COMPARE GENADRS
                EXTEND
                BZF     TSTFBANK        # IF THEY MATCH, COMPARE FBANKS
```

Worked through, in octal: 36022 masked with `LOW10` (01777) is 00022; plus `BIT11` (02000) is 02022. The waitlist holds 02015. The difference is 5, not zero, so the `BZF` does not branch, and the search moves on, to a label called `LETITLIV`. The kill routine's own header says what happens next: "IF THE TASK IS NOT SCHEDULED, KILLTASK TAKES NO ACTION AND RETURNS WITH NO ALARM" ([line 982](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L982)). If the crew relit the engine, the leftover task could throttle it up early.

**6. What was the crew told?** The report gives the risk as a "Possible loss of attitude control" and the avoidance as waiting at least 12 seconds before pressing PRO, the proceed key.

</details>

## The one that struck

One fault on the list did strike, during the landing itself. The rendezvous radar, switched on but not in use, stole the computer's time through the counters that reported its antenna angles, and that lost time is behind the landing's 1201 and 1202 alarms ([Program Alarm](04-program-alarm.md) tells the story). The flown program had no defense. With the radar's mode switch away from its computer setting, revision 99 left the counters running. A change request after the flight, PCR 848, added one: Apollo 12's program zeroes the counters whenever the switch is out of the computer setting.

## The one that showed up

One anomaly report is dated three days after the landing. On 23 July 1969, with Apollo 11 on its way home, B. McCoy of MIT filed LNY-89. Under "Description of run" the form says, "Flight of Apollo 11".

The lunar module's computer kept a state vector, its best estimate of where the spacecraft was and how fast it was moving, stamped with a time. While idle in P00, it kept that estimate current by pushing it forward in time. During the flight, the stored vector's time had been loaded on the pad as the largest number the computer could hold, a time far in the future. Mission Control sent up a fresh vector with P27, the uplink program, and the computer set out to bring the old one to the present. From a time stamp in the future, that meant running the estimate backwards.

A guard against exactly that was in the code. It asked one question, whether the computer was in P00 (`MODREG` is the number of the program running), as in [`INTEGRATION_INITIALIZATION.agc`, lines 762-766](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L762-L766):

```
                SLOAD   BHIZ
                        MODREG
                        +3
                GOTO
                        TIMESTEP
```

During an uplink the program number reads 27, so the guard stood aside. MIT's support team at Mission Control in Houston recognized what was happening. Under mission effect, the report gives one word, "Time", and the steps that cost it: stop the integration with Verb 96, select P00, and send the uplink again.[^lny89] Apollo 12's program carries a flag set only in P00, with the comment `# NO BACKWARDS INTEGRATION` / `# WHEN IN POO` ([Luminary 116, lines 749-753](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/INTEGRATION_INITIALIZATION.agc#L749-L753)).

[^lny89]: The report's avoidance procedure reads, "Do not select POO or V96 prior to uplink in power up sequence." Its recommended disposition was "Fix for 1B", the next release.

## Known, and left in

Some faults were judged and kept. TRW reported (LNY-79) that the lunar module could rock side to side in roll in the last minute of the approach phase. A late change of landing site could set it off, or a spike of noise in the landing radar. MIT ran its own tests on the flight program (Eyles wrote up the results in a memo dated 16 July 1969, the day Apollo 11 launched). Its answer at the flight software readiness review was "No change in the deadband for the landing; and no change in the guidance equations was recommended for the program that would fly Apollo 11." Apollo 12's program narrowed that deadband for the phase: the deadband is how far the craft may drift from its aimed attitude before the autopilot fires a jet to push it back. On Apollo 11, Armstrong took over in P66, where he steered and the computer held the descent rate he set with a switch.

<details class="curious">
<summary>For the curious: a fault Apollo 12 kept</summary>

**1. What was it?** A memo of 22 August 1969 describes a possible overflow in the ascent control system's estimator during "one two-second interval during Ascent", which could cause "indeterminate control (?)". The question mark is in the memo.

**2. Why is it not among the 25?** It came to light after the flight, and Apollo 12's program still had it. "It also existed in Luminary 1A", the memo says, the program Apollo 11 flew.

**3. How likely was it?** It "is considered highly improbable", in the memo's words.

**4. What happened on the day?** Apollo 11's ascent from the Moon went normally.

</details>

## Try it: the bugs in the flown code

The [bug viewer](../bugs/index.html) lays out each bug as above. It shows the flown lines lit in amber, Apollo 12's fix in green, and the 1969 document that recorded it. Each bug also says what could go wrong, when, how likely the documents thought it was, and what happened on the day.

- [The throttle that would not come up](../bugs/index.html#bug-1) (LNY-64)
- [The radar that stole the computer's time](../bugs/index.html#bug-14) (PCR 848), the one that struck
- [Navigation run backwards in time](../bugs/index.html#bug-2) (LNY-89), the one that showed up
- [A throttle-up that could come too soon](../bugs/index.html#bug-3) (LNY-63)
- [The side-to-side rock MIT chose to leave](../bugs/index.html#bug-5) (LNY-79)
- Filter by "Known, left in" for the faults MIT chose to fly with.

[![The bug viewer, open at bug 1, the throttle that would not come up: Eyles's 11 June 1969 memo, then the flown Apollo 11 lines 565 to 596, with the lines a restart skipped, the lines where it landed, and the ZOOM line lit in amber](img/17-bug-viewer.png)](../bugs/index.html#bug-1)

## Who found them, and why they flew

The reports name the finders, and they were many. TRW engineers read the listings line by line and reported what they doubted. MIT's own tests logged what broke. NASA and Grumman simulators often showed one fault, a landing program that stalled when given grossly wrong starting conditions. MIT's support team in Mission Control caught one in flight.

Each fault was fenced in. A program note, an avoidance procedure or a crew workaround covered it until a fix could be built, tested and released. Most of these faults needed a restart in a particular window, a failed engine or radar, or a rare sequence of keys. No document says the flight produced those conditions, except for the radar in the descent and the uplink in LNY-89. The fence around `ZOOM` was the 16 keystrokes in Eyles's memo, written out for a crew that never had to type them.

---

**Next:** [Two Spacecraft, One Program](11-two-spacecraft-one-program.md)\
Pinball, the keyboard code Aldrin leaned on during the landing, also ran in *Columbia*, almost line for line.

## Before publishing

- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: "known" dropped from the subtitle and the 25 defined from MIT's records (most reported before launch, LNY-89 during the flight, the radar fault fixed after it struck; EDITOR note gives the revision dates); the track sentence and "a good place to start" cut; repair rule stated in one clause with a methods link; restart cut to one clause + link to Math Against the Clock, placed before the listing; ZOOM fix dated nine days before launch, with Tomayko's rope lead time (via The Fourth Astronaut); radar section cut to one clause + Program Alarm link (13%, "never corrected" and the second pointer removed); the 22 August overflow moved to "The one that showed up" and marked as not among the 25 (Memo #108: it is in Luminary 1B too); LNY-79 readiness-review sentence split, P66 sentence no longer implies cause; line 596 named; footer de-jargoned; rejected: none; viewer caption left to the figures fixer (already updated).
- [x] 2026-12-05 three-track pass: opening (Eyles's memo, a document) now introduces the record track in one sentence; closing ends on the 16 keystrokes no one had to type, not on a recap of the exceptions; teaser to Two Spacecraft written (Pinball, 96.5%); top comment renumbered to post 10.
- [x] 2026-12-05: Eyles's "never corrected" added to the radar paragraph (revised Tales, doneyles.com). His 2004 conference copy (klabs.org) says the phasing problem was found in LM-1 launch-site testing; the revised text says LM-3. The post keeps "an earlier lunar module".

- [x] 2026-12-05 text-dump pass: the 37/23/25 count and the LNY-63 walk-through moved into folds, the LNY-89 avoidance and disposition into a footnote, the 22 August overflow into a fold under "Known, and left in" (reordered, deadband explained), radar counters glossed.

- [ ] Owner: placement in the series (drafted as post 13, closing "The code as a record").
- [x] Owner 2026-12-04: follow the publisher; the subtitle states the finding (the earlier "MIT knew about them" was untrue for four faults found during or after the flight).
- [x] Owner 2026-12-04: three-checks study moved to its own post, 18-would-modern-tooling-have-helped.md (post 14).
- [x] 2026-12-04 team review (seven reviewers, blog/reviews/post13-the-bugs-that-flew-2026-12-04/) applied: PCR 848 added as the fault that struck (the old "none touched the landing" was wrong); LNY-64 credited to TRW's 23 April memo (report image checked); "too late for Apollo 11" replaced by the report's own disposition; restart explanation corrected; Apollo 12 excerpt cut to the LNY-64 fix (548-550); counts reconciled (37 repairs, 23 touching flown code, 25 faults); checks section rescoped to three simple checks with Amendment 2 counts (1,411 flags, 166 questions, weighted sample, LNY-81 missed); "some minutes", simulator "crews" and quote punctuation fixed.
- [x] 2026-12-04: viewer entry 14 (PCR 848) added from Memo #103 and Program Alarm. Viewer entries 2-13 written from the anomaly reports' page images (Memo #97, #91, #94, #103, #107 quotes from text copies); each day field claims only what a document says.
- [x] 2026-12-04: still of the viewer made (img/17-bug-viewer.png).
- [x] 2026-12-05 series frame (blog/outlines/series-frame-2026-12-05.md): subtitle is now the post's question; opens on Eyles's "stupid coding" memo (wording checked against research/fixes-after-apollo11/memos/LUM88.txt), with the BURN, BABY, BURN file name left to the code section and the memo date moved out of the first paragraph; the three-checks paragraph cut (post 14 is its home; the Next footer links it); viewer list moved above "Who found them, and why they flew", which ends on "Each fault was fenced in". New opening not yet reviewed.
- [x] 2026-12-05 technical folds: 'how we got 25' relabelled How we counted; new fold decodes Eyles's 16 keystrokes (AVEGEXIT = 1252, LUNLAND = bank 31 address 2462, LUNLANAD assembles to 02462 62067; V21/N01 from the verb and noun lists); cancel fold shows the booking (485-488), the P40ZOOM body (581-590) with assembled addresses 2015-2022, CADR ZOOM = 36022 and KILLTASK's compare (1026-1040) worked in octal (02022 vs 02015, to LETITLIV). Addresses from yaYUL on b2608ca. Listings tab-expanded.
- [ ] Confirm the 37-repair and 23-in-flown-code counts against the catalogue after its YES rows are spot-checked.

## Sources

- How we measured: [methods for this post](methods/13-the-bugs-that-flew.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md). The evidence tables: [FINDINGS.md](../research/fixes-after-apollo11/FINDINGS.md) and [catalogue-099-116.md](../research/fixes-after-apollo11/catalogue-099-116.md).
- Virtual AGC, source code of Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- D. Eyles, LUMINARY Memo #88, "LUMINARY Anomaly #64", 11 June 1969: <https://www.ibiblio.org/apollo/Documents/LUM88_text.pdf>.
- James Tomayko, [*Computers in Spaceflight: The NASA Experience*](https://ntrs.nasa.gov/citations/19880069935), NASA CR-182505 (1988), chapter 2, p. 38 (software delivered months before a mission so the rope could be made and tested).
- C. Schulenberg, LUMINARY Memo #103, "LUMINARY Revisions 108 - 113", 6 August 1969 (PCR 848): <https://www.ibiblio.org/apollo/Documents/LUM103_text.pdf>.
- C. Schulenberg, LUMINARY Memo #91, "LUMINARY Revisions 100-105", 7 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM91_text.pdf>.
- D. Eyles, LUMINARY Memo #97, "Anomaly 79 Test Data", 16 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM97_text.pdf>.
- B. McCoy, LUMINARY Memo #108, "LUMINARY 1B is Revision 116", 22 August 1969: <https://www.ibiblio.org/apollo/Documents/LUM108_text.pdf>.
- MIT/IL Software Anomaly Reports LNY-63 and LNY-64 (C. Schulenberg, 28 April 1969, both citing TRW memo A-201 of 23 April 1969), LNY-79, LNY-81 and LNY-89 (B. McCoy, 23 July 1969): <https://www.ibiblio.org/apollo/Documents/LNY-63.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-64.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-79.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-81.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-89.pdf>.
- Mission times: Apollo 11 Mission Report, Table 5-I, as used in [Program Alarm](04-program-alarm.md).
