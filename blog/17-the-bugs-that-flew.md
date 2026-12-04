---
title: "The Bugs That Flew to the Moon"
subtitle: "MIT wrote them down, most before launch, and gave the crew workarounds. Here is the 1969 code, line by line."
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

> **Draft.** Every bug here was found and written down by MIT's Instrumentation Laboratory or its reviewers, most of them before launch. We matched each report to the exact lines in the program that flew. One of these faults lay behind the landing's 1202 alarms, and one more showed up during the flight.

## Two names for one task

Near line 600 of a file called `BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, in the program that landed Apollo 11, sits a single line that gives one routine a second name: `ZOOM = P40ZOOMA`. It looks like bookkeeping. On 11 June 1969, five weeks before launch, the programmer Don Eyles sent a memo about it to the rest of the team. It began, "Due to some stupid coding in the 'master ignition routine'". The line could, in the wrong second, leave the lunar module descending with its engine at low thrust and its landing guidance switched off.

It flew to the Moon anyway, along with about two dozen other faults. Every software team ships with a list of known bugs. The Apollo team's list survives, typed on forms, signed and dated, and so does the code it describes. So, nearly sixty years on, each bug report can be read next to the lines it describes.

## How a bug was written down

When anyone found a fault in the lunar module's program, MIT logged it as a Software Anomaly Report, numbered LNY-1, LNY-2 and so on, on a NASA form. The form asked the questions a flight controller would ask: what goes wrong, what the crew would see, how to avoid it, how to recover, and whether to fix it now, work around it, or wait.

The lunar module's program was called Luminary. Apollo 11 flew revision 99 of it, Luminary 099, and Apollo 12 flew revision 116. MIT's memos list every change in between, and by our reading 37 of those changes are repairs. Twenty-three of the repairs change code that Apollo 11 carried, and two of them each fixed a pair of faults, so the flown program held 25 faults that Apollo 12's had fixed. The [full catalogue](../research/fixes-after-apollo11/catalogue-099-116.md) gives every item, its memo and its lines, and the [bug viewer](../bugs/index.html) shows 14 of them line by line. The rest of this post covers the ones with the best stories.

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

The first three instructions connect the landing guidance. The next two throttle up (`FLATOUT`). The last three, labeled `P40ZOOMA`, close out the step's restart record and end the task.

The computer was built to survive restarts. A restart emptied its queue of work, then started again the jobs and tasks that had been marked for protection, from their last recorded step. The throttle-up was protected. If a restart came inside the 26 seconds, the restart table booked a task called `ZOOM` for the planned throttle-up time. The final line makes `ZOOM` another name for `P40ZOOMA`. So the rebooked task would run only the last three instructions and stop. The engine would stay at low thrust and the guidance would stay disconnected.

TRW, a contractor hired to check MIT's work, found it first. Its engineers read the printed listing of revision 97 and sent MIT a memo of questionable items on 23 April 1969. MIT logged this one as LNY-64 on 28 April and gave the cause as "Programmer Error". The report's recommendation was to "Fix program or be prepared to use recovery procedure depending on the likelihood of a restart in this time interval".

In June, Eyles wrote the recovery out for the crew, in three steps. First, throttle up by hand, on time, since no more than 3 seconds late was safe. Next, connect the guidance by keying in an address, which "requires the following 16 keystrokes: V21 N 1 E 1252 E 2462 E". He added, "The slightest mistake makes havoc." Last, hand the throttle back to the computer. Forget that step, he warned, and "about 40 seconds later the guidance equations will command the LM to thrust downwards."

Apollo 11 flew with the recovery procedure. The fix went into revision 100, listed in a memo of 7 July 1969 as "Anomalies LNY-63 and LNY-64 were repaired", and Apollo 11 flew revision 99. In Apollo 12's program, `ZOOM` is a real entry point that checks which program is running and goes to the matching throttle-up code ([Luminary 116, lines 548-550](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L548-L550)):

```
ZOOM            TC              CHECKMM                         # P40 OR P63?
                DEC             63
                TCF             P40ZOOM
```

On the day, the window passed quietly. Ignition came at 102:33:05 mission time, about 4:05 PM Eastern on 20 July. The first restart came with the first 1202 alarm at 102:38:22, about 4:10 PM, five minutes after the window had closed.

The same line hid a second bug, which TRW's memo also caught and MIT logged the same day as LNY-63. P40 is the program for engine burns other than the landing. For a P40 burn, the ignition code books the throttle-up task under the name `P40ZOOM` ([line 488](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L488)). If the engine failed, the recovery code was meant to cancel that task. It asks to cancel `ZOOM` instead, under a comment that states the intent ([lines 639-640](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L639-L640)):

```
		TC	KILLTASK	# KILL ZOOM, IN CASE IT'S STILL TO COME
		CADR	ZOOM
```

Since `ZOOM` meant `P40ZOOMA`, the cancel missed, and the real task stayed booked. If the crew relit the engine, it could throttle up "within a few seconds of ignition instead of at the nominal time". The report gives the risk as a "Possible loss of attitude control" and the avoidance as waiting at least 12 seconds before pressing PRO, the proceed key. Revision 100 fixed both bugs.

## The one that struck

One fault on the list did strike, during the landing itself. The rendezvous radar, switched on but not in use, reported its antenna angles to the computer through counters. Their power ran out of step with the computer's, so the counters ticked constantly and stole memory cycles, about 13% of the computer's time. That lost time is behind the landing's 1201 and 1202 alarms, and [Program Alarm](04-program-alarm.md) tells that story.

The fault began outside the software, in the document that defined how the radar's electronics connected to the computer. It had been seen in ground tests of an earlier lunar module and written up. The flown program had no defense. With the radar's mode switch away from its computer setting, revision 99 left the counters running. On 23 July 1969, three days after the landing, Eyles wrote the change request, PCR 848, "Prevent RR ECDUs from Stealing LGC Memory Cycles". Apollo 12's program zeroes the counters whenever the switch is out of the computer setting.

## The one that showed up

One anomaly report is dated three days after the landing. On 23 July 1969, with Apollo 11 on its way home, B. McCoy of MIT filed LNY-89. Under "Description of run" the form says, "Flight of Apollo 11".

The lunar module's computer kept a state vector, its best estimate of where the spacecraft was and how fast it was moving, stamped with a time. While idle in P00, it kept that estimate current by pushing it forward in time. During the flight, the stored vector's time had been loaded on the pad as the largest number the computer could hold, a time far in the future. Mission Control sent up a fresh vector with P27, the uplink program, and the computer set out to bring the old one to the present. From a time stamp in the future, that meant running the estimate backwards.

A guard against exactly that was in the code. It asked one question, whether the computer was in P00 (`MODREG` is the number of the program running), as in [`INTEGRATION_INITIALIZATION.agc`, lines 762-766](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/INTEGRATION_INITIALIZATION.agc#L762-L766):

```
		SLOAD	BHIZ
			MODREG
			+3
		GOTO
			TIMESTEP
```

During an uplink the program number reads 27, so the guard stood aside. MIT's support team at Mission Control in Houston recognized what was happening. Under mission effect, the report gives one word, "Time", and the steps that cost it: stop the integration with Verb 96, select P00, and send the uplink again. Its avoidance procedure reads, "Do not select POO or V96 prior to uplink in power up sequence." The recommended disposition was "Fix for 1B", the next release, and Apollo 12's program carries a flag set only in P00, with the comment `# NO BACKWARDS INTEGRATION` / `# WHEN IN POO` ([Luminary 116, lines 749-753](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/INTEGRATION_INITIALIZATION.agc#L749-L753)).

## Known, and left in

Some faults were judged and kept. TRW reported (LNY-79) that the lunar module could rock side to side in roll in the last minute of the approach phase. A late change of landing site could set it off, or a spike of noise in the landing radar. MIT ran its own tests on the flight program and gave its answer at the flight software readiness review: "No change in the deadband for the landing; and no change in the guidance equations was recommended for the program that would fly Apollo 11." Eyles wrote up the test results in a memo dated 16 July 1969. That was the day Apollo 11 launched. The change came in the next program. On the day, Armstrong switched to P66, where he steered and the computer held the descent rate he set with a switch.

Another was found after the flight. A memo of 22 August 1969 describes a possible overflow in the ascent control system's estimator during "one two-second interval during Ascent", which could cause "indeterminate control (?)". The question mark is in the memo. It "is considered highly improbable", the memo says, and "It also existed in Luminary 1A", the program Apollo 11 flew. Apollo 11's ascent from the Moon went normally.

## Who found them

The reports name the finders, and they were many. TRW engineers read the listings line by line and reported what they doubted. MIT's own tests logged what broke. NASA and Grumman simulators often showed one fault, a landing program that stalled when given grossly wrong starting conditions. MIT's support team in Mission Control caught one in flight.

Each fault was fenced in. A program note, an avoidance procedure or a crew workaround covered it until a fix could be built, tested and released. Most of these faults needed a restart in a particular window, a failed engine or radar, or a rare sequence of keys, and no document says the flight produced those conditions. The two exceptions are above: the radar that stole time in the descent, and the uplink in LNY-89.

## Would three simple checks have caught them?

Modern teams run automatic checks over their code every time they build it. The checks run on the developers' machines, so they add nothing to the flight computer's load, and they would suit Apollo 11's hardware as well as any. We wrote down three such checks before running them on the program that flew:

- **Two names for one routine**, the pattern behind `ZOOM = P40ZOOMA`.
- **A cancel or a restart aimed at no scheduled task**, where `ZOOM` led.
- **Shared memory with two writers**, meaning two names for the same memory, each written by a different part of the program.

These are simple checks. Modern tools also include model checkers and timing analysis, which we did not try.

| Check | Flown faults it found | Flags raised |
|---|---|---|
| Two names for one routine | LNY-63 and LNY-64 | 57 |
| Cancel or restart aimed at no scheduled task | LNY-63, and LNY-64's restart entry | 22 |
| Shared memory with two writers | LNY-66 and LNY-74, two memory clashes | 1,332 |
| **All three** | **4 of 25** | **1,411** |

Each check found the faults it was built for, and the flags that pinpoint them are gone in Apollo 12's program. That is the easy half, since we designed the checks knowing those four bugs. The fair test is the other 21 faults in the flown code, and the checks found none of them. Most were mistakes of logic and timing, such as a display that overwrote another, a step left out, or a guard that asked the wrong question. Two were design choices. A text pattern cannot show any of those. Even one memory clash slipped through, Jack Garman's LNY-81, because it involved one name, `TANG`, written both by a radar routine and by the crew's keyboard.

The checks also create work. They raised 1,411 flags, and each needs a person to decide it. The memory flags are pairs of names, and they fall into 87 groups, so an engineer would face about 166 separate questions: 57 aliases, 22 task references and 87 memory groups. We read a random sample of 65 flags. One was a real hazard, the known `ZOOM` restart entry. Of 20 memory flags, 14 were harmless by design and 6 we could not settle from the code. Weighted across the checks, about seven flags in ten were harmless.

Most of that work comes from the memory check. With 2,048 words of erasable memory, MIT laid whole sections of memory over one another on purpose, because their owners never ran together ([Many Tenants](08-many-tenants.md) maps them). Whether two programs can run at the same time is written in mission plans and crew procedures, and the code does not say. Every rule we tried for thinning the flags automatically also threw out a real fault. Requiring two fully separate writers, for instance, dropped the clash behind LNY-74, because one file writes both of its names. A modern team would settle each group by hand and then write the answer into the code, overlay by overlay.

On these three checks, the trade comes out like this. Four of the 25 flown faults would probably have been stopped before a listing was printed, at the price of about 166 questions for engineers who knew which programs could run together. The other 21 were found in 1969 by tests, simulators and outside reviewers. The [methods page](methods/13-the-bugs-that-flew.md) gives the rules, both amendments, the counts, and links to every flag.

## Try it: the bugs in the flown code

The [bug viewer](../bugs/index.html) lays out each bug as above. It shows the flown lines lit in amber, Apollo 12's fix in green, and the 1969 document that recorded it. Each bug also says what could go wrong, when, how likely the documents thought it was, and what happened on the day.

- [The throttle that would not come up](../bugs/index.html#bug-1) (LNY-64)
- [The radar that stole the computer's time](../bugs/index.html#bug-14) (PCR 848), the one that struck
- [Navigation run backwards in time](../bugs/index.html#bug-2) (LNY-89), the one that showed up
- [A throttle-up that could come too soon](../bugs/index.html#bug-3) (LNY-63)
- [The side-to-side rock MIT chose to leave](../bugs/index.html#bug-5) (LNY-79)
- Filter by "Known, left in" for the faults MIT chose to fly with.

[![The bug viewer, open at bug 1: the flown Apollo 11 lines lit in amber, with Eyles's memo above them](img/17-bug-viewer.png)](../bugs/index.html#bug-1)

## Before publishing

- [ ] Owner: placement in the series (drafted as post 13, closing "The code as a record").
- [ ] Owner: title and subtitle. Subtitle corrected 2026-12-04 ("MIT knew about them" was untrue for four faults found during or after the flight); the publisher suggests stating the finding instead, e.g. "About two dozen known faults flew on Apollo 11. One caused the landing alarms."
- [ ] Owner: keep the three-checks study here or move it to its own post (publisher's suggestion: "Would a Linter Have Saved Apollo 11?").
- [x] 2026-12-04 team review (seven reviewers, blog/reviews/post13-the-bugs-that-flew-2026-12-04/) applied: PCR 848 added as the fault that struck (the old "none touched the landing" was wrong); LNY-64 credited to TRW's 23 April memo (report image checked); "too late for Apollo 11" replaced by the report's own disposition; restart explanation corrected; Apollo 12 excerpt cut to the LNY-64 fix (548-550); counts reconciled (37 repairs, 23 touching flown code, 25 faults); checks section rescoped to three simple checks with Amendment 2 counts (1,411 flags, 166 questions, weighted sample, LNY-81 missed); "some minutes", simulator "crews" and quote punctuation fixed.
- [x] 2026-12-04: viewer entry 14 (PCR 848) added from Memo #103 and Program Alarm. Viewer entries 2-13 written from the anomaly reports' page images (Memo #97, #91, #94, #103, #107 quotes from text copies); each day field claims only what a document says.
- [x] 2026-12-04: still of the viewer made (img/17-bug-viewer.png).
- [ ] Confirm the 37-repair and 23-in-flown-code counts against the catalogue after its YES rows are spot-checked.

## Sources

- How we measured: [methods for this post](methods/13-the-bugs-that-flew.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md). The evidence tables: [FINDINGS.md](../research/fixes-after-apollo11/FINDINGS.md) and [catalogue-099-116.md](../research/fixes-after-apollo11/catalogue-099-116.md).
- Virtual AGC, source code of Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12), commit b2608ca: <https://github.com/virtualagc/virtualagc>.
- D. Eyles, LUMINARY Memo #88, "LUMINARY Anomaly #64", 11 June 1969: <https://www.ibiblio.org/apollo/Documents/LUM88_text.pdf>.
- C. Schulenberg, LUMINARY Memo #103, "LUMINARY Revisions 108 - 113", 6 August 1969 (PCR 848): <https://www.ibiblio.org/apollo/Documents/LUM103_text.pdf>.
- C. Schulenberg, LUMINARY Memo #91, "LUMINARY Revisions 100-105", 7 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM91_text.pdf>.
- D. Eyles, LUMINARY Memo #97, "Anomaly 79 Test Data", 16 July 1969: <https://www.ibiblio.org/apollo/Documents/LUM97_text.pdf>.
- B. McCoy, LUMINARY Memo #108, "LUMINARY 1B is Revision 116", 22 August 1969: <https://www.ibiblio.org/apollo/Documents/LUM108_text.pdf>.
- MIT/IL Software Anomaly Reports LNY-63 and LNY-64 (C. Schulenberg, 28 April 1969, both citing TRW memo A-201 of 23 April 1969), LNY-79, LNY-81 and LNY-89 (B. McCoy, 23 July 1969): <https://www.ibiblio.org/apollo/Documents/LNY-63.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-64.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-79.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-81.pdf>, <https://www.ibiblio.org/apollo/Documents/LNY-89.pdf>.
- Mission times: Apollo 11 Mission Report, Table 5-I, as used in [Program Alarm](04-program-alarm.md).
