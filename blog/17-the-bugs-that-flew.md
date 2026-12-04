---
title: "The Bugs That Flew to the Moon"
subtitle: "MIT knew about them, wrote them down, and gave the crew workarounds. Here is the 1969 code, line by line."
---

<!--
DRAFT for gitgalaxy.io: series post 13 (placement is the owner's call; it closes "The code as a record").
Evidence: research/fixes-after-apollo11/FINDINGS.md and catalogue-099-116.md (every LUMINARY memo item from
revision 100 to 116, matched to code). Anomaly reports LNY-63 and LNY-89 read from the page images, not OCR.
Interactive: bugs/index.html, built by tools/bugs_data.py from bugs/spec.json (every highlighted line checked).
Owns: the anomaly reports, the flown faults, the bug viewer. Program Alarm owns the 1201/1202 alarms; Frequent
Flyers owns what changed after Apollo 11 in general.
Credit rule: these are MIT's findings, recorded in 1969. We matched them to the code; we did not discover them.
-->

> **Draft.** Every bug here was found and written down by MIT's Instrumentation Laboratory or its reviewers in 1969. What this post adds is the match: each report tied to the exact lines in the program that flew. None of these bugs touched the landing.

## Two names for one task

Near line 600 of a file called `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, in the program that landed Apollo 11, sits a single line that gives one routine a second name: `ZOOM = P40ZOOMA`. It looks like bookkeeping. On 11 June 1969, five weeks before launch, the programmer Don Eyles sent a memo about it to the rest of the team. It began, "Due to some stupid coding in the 'master ignition routine'". The line could, in the wrong second, leave the lunar module descending with its engine at low thrust and its landing guidance switched off.

It flew to the Moon anyway, along with about two dozen other known faults. Every software team ships with a list of known bugs. The Apollo team's list survives, typed on forms, signed and dated, and the code it describes survives too. That lets us do something rare for software this old: read each bug report next to the lines it describes.

## How a bug was written down

When anyone found a fault in the lunar module's program, MIT logged it as a Software Anomaly Report, numbered LNY-1, LNY-2 and so on, on a NASA form. The form asked the questions a flight controller would ask: what goes wrong, what the crew would see, how to avoid it, how to recover, and whether to fix it now, work around it, or wait.

Apollo 11 flew revision 99 of the lunar module program, called Luminary. Fixes went into later revisions, and Apollo 12 flew revision 116. Between the two, MIT's memos list 37 repairs. By our count, for 23 of them the code being repaired is in the program Apollo 11 carried. The [full catalogue](../research/fixes-after-apollo11/catalogue-099-116.md) gives every item, its memo and its lines. The rest of this post covers the ones with the best stories.

## The throttle that would not come up

The landing burn began with the engine at low thrust. Twenty-six seconds after ignition, a scheduled task throttled it up to full and connected the landing guidance to the navigation loop that ran every two seconds. In the flown program the task's code is this, in [`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 573-596](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L573-L596):

```
P63ZOOM		EXTEND
		DCA	LUNLANAD
		DXCH	AVEGEXIT

		TC	IBNKCALL
		CADR	FLATOUT
...
P40ZOOMA	TC	PHASCHNG
		OCT	3
		TCF	TASKOVER
...
ZOOM		=	P40ZOOMA
```

The first three instructions connect the landing guidance. The next two throttle up (`FLATOUT`). The last three, labeled `P40ZOOMA`, note that the step is done and end the task.

The computer was built to survive restarts. If it hit trouble, it dropped what it was doing and resumed each job from its last recorded phase. For this phase, the restart table resumed a task called `ZOOM`. The final line makes `ZOOM` another name for `P40ZOOMA`. So a restart inside the 26 seconds would resume at the last three instructions, record the phase, and stop. The engine would stay at low thrust and the guidance would stay disconnected.

Eyles's memo gave the crew a way out in three steps. First, throttle up by hand, on time to the second. Next, connect the guidance by keying in an address, which "requires the following 16 keystrokes: V21 N 1 E 1252 E 2462 E". He added, "The slightest mistake makes havoc." Last, hand the throttle back to the computer. Forget that step, he warned, and "about 40 seconds later the guidance equations will command the LM to thrust downwards."

The fix went into revision 100, listed in a memo of 7 July 1969 as "Anomalies LNY-63 and LNY-64 were repaired." Apollo 11 launched nine days later with revision 99. In Apollo 12's program, `ZOOM` is a real entry point. It checks which program is running and, in the landing, sets a flag ([Luminary 116, lines 548-557](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L548-L557)):

```
ZOOM            TC              CHECKMM                         # P40 OR P63?
                DEC             63
                TCF             P40ZOOM

P63ZOOM         TC              UPFLAG                          # INDICATE THAT THROTTLE-UP HAS COME
                ADRES           ZOOMFLAG
```

On the day, the window passed quietly. Ignition came at 102:33:05 mission time, about 4:05 PM Eastern on 20 July. The first restart came with the first 1202 alarm at 102:38:22, five minutes after the window had closed.

## One line, two bugs

The same line caused a second fault, LNY-63, found by someone outside MIT. TRW, a contractor hired to check MIT's work, read the printed listing of revision 97 and sent a memo titled "Questionable Items in LUMINARY 97 Listing." MIT's report on it, dated 28 April 1969, gives the cause in two words: "Programmer Error."

The fault sat in the engine-failure path. For a burn in P40, the ignition code books a throttle-up task under the name `P40ZOOM` ([line 488](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L488)). If the engine failed, the recovery code was meant to cancel that task. It asks to cancel `ZOOM` instead, under a comment that states the intent ([lines 639-640](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L639-L640)):

```
		TC	KILLTASK	# KILL ZOOM, IN CASE IT'S STILL TO COME
		CADR	ZOOM
```

Since `ZOOM` meant `P40ZOOMA`, the cancel missed, and the real task stayed booked. If the crew relit the engine, it could throttle up "within a few seconds of ignition instead of at the nominal time." The report's mission effect is "Possible loss of attitude control." Its avoidance procedure was simple: wait at least 12 seconds before keying PROCEED. Revision 100 fixed both bugs.

## The one that showed up

One anomaly report is dated three days after the landing. On 23 July 1969, with Apollo 11 on its way home, B. McCoy of MIT filed LNY-89. Under "Description of run" the form says, "Flight of Apollo 11".

The lunar module's computer kept a state vector, its best estimate of where the spacecraft was and how fast it was moving, stamped with a time. While idle in P00, it kept that estimate current by pushing it forward in time. During the flight, the stored vector's time had been loaded on the pad as the largest number the computer could hold. Mission Control sent up a fresh vector with P27, the uplink program, and the computer set out to bring the old one to the present time. That meant integrating backwards.

A guard against exactly that was in the code. It asked one question, whether the computer was in P00 (`MODREG` is the number of the program running), as in [`INTEGRATION_INITIALIZATION.agc`, lines 762-766](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L762-L766):

```
		SLOAD	BHIZ
			MODREG
			+3
		GOTO
			TIMESTEP
```

During an uplink the program number reads 27, so the guard stood aside. MIT's support team at Mission Control in Houston recognized what was happening. The report records the cost as time: stop the integration with Verb 96, select P00, and send the uplink again. Its avoidance procedure reads, "Do not select POO or V96 prior to uplink in power up sequence." The recommended disposition was "Fix for 1B," and Apollo 12's program carries a flag set only in P00, with the comment `# NO BACKWARDS INTEGRATION` / `# WHEN IN POO` ([Luminary 116, lines 749-753](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/INTEGRATION_INITIALIZATION.agc#L749-L753)).

It is the only bug on our list that an MIT report says happened during the flight. It cost some minutes and an extra uplink.

## Known, and left in

Some faults were judged and kept. TRW reported that a late change of landing site, or a spike of noise in the landing radar, in the last minute of the approach phase could rock the lunar module side to side in roll (LNY-79). MIT ran its own tests on the flight program. Eyles's memo of the results is dated 16 July 1969, the day Apollo 11 launched. MIT's answer had already been delivered at the flight software readiness review: "No change in the deadband for the landing; and no change in the guidance equations was recommended for the program that would fly Apollo 11." The change came in the next program. On the day, Armstrong switched to P66 and flew the last part of the landing by hand.

Another was found after the flight. A memo of 22 August 1969 describes a possible overflow in the ascent control system's estimator during "one two-second interval during Ascent," which could cause "indeterminate control (?)". The question mark is in the memo. It "is considered highly improbable," the memo says, and "It also existed in Luminary 1A," the program Apollo 11 flew. Apollo 11's ascent from the Moon went normally.

## Who found them

The reports name the finders, and they were many. TRW engineers read the listings line by line and reported what they doubted. MIT's own tests logged what broke. Crews in NASA and Grumman simulators often saw one fault, a landing program that stalled when given grossly wrong starting conditions. MIT's support team in Mission Control caught one in flight.

Each fault was fenced in. A program note, an avoidance procedure or a crew workaround covered it until a fix could be built, tested and released. Most of these faults needed a restart in a particular window, a failed engine or radar, or a rare sequence of keys. The flight never produced those conditions, apart from the uplink in LNY-89.

## Would today's tools have caught them?

A modern team would run automatic checks over code like this every time it was built. The checks run on a desktop machine, cost the flight computer nothing, and would work on Apollo 11's hardware unchanged. So we tried three, written down before we ran them, on the program that flew:

- **Two names for one routine**, the mistake behind `ZOOM = P40ZOOMA`.
- **A cancel or a restart that points at no scheduled task**, where `ZOOM` led.
- **Two parts of the program writing the same memory under different names.** Two of the flown faults were clashes like this.

| Check | Known faults it found | Flags to read |
|---|---|---|
| Two names for one routine | 2 (the `ZOOM` pair) | 57 |
| Cancel or restart with no scheduled task | the same 2 | 27 |
| Shared memory, two writers | 2 (the radar-test and alignment clashes) | 1,332 |
| **All three** | **4 of 25** | **1,416** |

Each check found every fault it was built to find, and in Apollo 12's program those flags are gone. That part works. It is also the easy part, since we designed the checks knowing those four bugs. The fair test is the other 21 known faults in the flown code, and none of the three checks found any of them. They were mistakes of logic and timing: a display that overwrote another, a step left out, a guard that asked the wrong question. A pattern in the text cannot show them.

The bigger result is the workload. The checks raised 1,416 flags, and each would need an engineer to read it and decide. We read a random 65 of them ourselves. One was a real hazard, the known `ZOOM` restart entry. Fifty-eight were harmless by design. The other six we could not settle from the code alone.

Most of the noise comes from the memory check. With only 2,048 words of erasable memory, MIT gave the same words to programs that would never run at the same time, on purpose, hundreds of times. Whether two programs could ever run at the same time is written in mission plans and crew procedures, and the code does not say. A modern team would quiet each harmless flag by writing that knowledge into the code as a declaration, overlay by overlay. That would be useful work, and it would be different work from what MIT did, which was testing, simulating and reading listings.

So modern tooling would not have made the job smaller. It would have changed it. On this evidence, four of the 25 flown faults would probably have been stopped at the desk, at the price of a backlog of 1,416 flags. The other 21 still needed what found them in 1969: tests, simulators and outside reviewers. The [methods page](methods/13-the-bugs-that-flew.md) gives the rules, the counts and every flag.

## Try it: the bugs in the flown code

The [bug viewer](../bugs/index.html) lays out each bug as above. It shows the flown lines lit in amber, Apollo 12's fix in green, and the 1969 report that recorded it, with what could go wrong, when, how likely the documents thought it was, and what happened on the day.

- [The throttle that would not come up](../bugs/index.html#bug-1) (LNY-64)
- [Navigation run backwards in time](../bugs/index.html#bug-2) (LNY-89), the one that showed up
- [A throttle-up that could come too soon](../bugs/index.html#bug-3) (LNY-63)
- [The side-to-side rock MIT chose to leave](../bugs/index.html#bug-5) (LNY-79)
- Filter by "Known, left in" for the faults MIT chose to fly with.

[![The bug viewer, open at bug 1: the flown Apollo 11 lines lit in amber, with Eyles's memo above them](img/17-bug-viewer.png)](../bugs/index.html#bug-1)

## Before publishing

- [ ] Owner: placement in the series (drafted as post 13, closing "The code as a record").
- [ ] Owner: title and subtitle (chosen to avoid clickbait framing; see the session note of 2026-12-04).
- [x] 2026-12-04: viewer entries 2-13 written from the anomaly reports' page images (Memo #97, #91, #94, #103, #107 quotes from text copies); each day field claims only what a document says.
- [x] 2026-12-04: still of the viewer made (img/17-bug-viewer.png).
- [ ] Confirm the 37-repair and 23-in-flown-code counts against the catalogue after its YES rows are spot-checked.

## Sources

- How we measured: [methods for this post](methods/13-the-bugs-that-flew.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md). The evidence tables: [FINDINGS.md](../research/fixes-after-apollo11/FINDINGS.md) and [catalogue-099-116.md](../research/fixes-after-apollo11/catalogue-099-116.md).
- Virtual AGC, source code of Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- D. Eyles, LUMINARY Memo #88, "LUMINARY Anomaly #64", 11 June 1969: <https://www.ibiblio.org/apollo/Documents/LUM88_text.pdf>.
- C. Schulenberg, LUMINARY Memo #91, "LUMINARY Revisions 100-105", 7 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM91_text.pdf>.
- D. Eyles, LUMINARY Memo #97, "Anomaly 79 Test Data", 16 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM97_text.pdf>.
- B. McCoy, LUMINARY Memo #108, "LUMINARY 1B is Revision 116", 22 August 1969: <https://www.ibiblio.org/apollo/Documents/LUM108_text.pdf>.
- MIT/IL Software Anomaly Reports LNY-63 (C. Schulenberg, 28 April 1969) and LNY-89 (B. McCoy, 23 July 1969): <https://www.ibiblio.org/apollo/Documents/LNY-63.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-89.pdf>.
- Mission times: Apollo 11 Mission Report, Table 5-I, as used in [Program Alarm](04-program-alarm.md).
