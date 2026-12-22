---
title: "The Only Way Home"
subtitle: "If the one engine off the Moon failed, what could the computer do?"
---

<!--
DRAFT for gitgalaxy.io: series post 08 (Part 3, "Failure"). Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md. Old subtitle (2026-12-04): "Once Eagle landed, Apollo 11's abort programs
were switched off and one engine had to lift two men off the Moon. The computer had 31 instructions for the moment it
failed, and most of them handed the decision to the crew."
Outline: blog/outlines/part2-3-landing-and-failure.md, "Post 8. The Only Way Home". Sources moved in: article.md
"Leaving the Moon" (post 10 keeps a one-line pointer) and draft 05, cases 4 and 5 (Safire paragraph, 435 s).
Revised 2026-12-04 after four reviews (blog/reviews/post08-the-only-way-home-2026-12-04.md).
This post owns: LETABORT (set at descent ignition, cleared by P68), P70/P71 and the abort controls, the AGS as a
guidance backup, the ascent engine, the 435 s ascent, DVMON, COMFAIL (44 code lines, 31 instructions) and Verb 97,
COMFAIL's priority 25 and restart point, the Safire memo. Everything else is one line and a link.
Tone (owner): somber. No jokes, no personality eggs; the "BURN, BABY, BURN" name stays with post 12.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca and linked to their lines; "##" transcriber lines
never quoted; mission times from the Mission Report (MR), Table 3-I, in US Eastern (EDT = GMT-4; range zero
13:32:00 GMT, 16 July 1969); "EDITOR" notes come out before publishing.
EDITOR: links to other posts point at the current drafts: post 2 = 09-computer-inside.md, post 5 = 16-math-against-the-clock.md,
post 6 = 04-program-alarm.md, post 7 = 12-carry-on.md, post 9 = 14-never-would-happen.md, post 1 =
06-the-fourth-astronaut.md. Retarget when the series is published.
METHODS PAGE (moved out of the body 2026-12-04):
- LETABORT grep: name or bit at BURN, BABY, BURN 458-460 (only setter), THE_LUNAR_LANDING 305 (clear, P68),
  P70-P71 78-79 and 386-387 (tests), P70-P71 345-346 (clear, P71RET), ASCENT_GUIDANCE 568-569 (clear, TERMASC),
  plus two definitions; a fresh start zeroes the flag word (FRESH_START_AND_RESTART 177-178, SWINIT +9D at 621).
- Liftoff-mass seed: CONTROLLED_CONSTANTS 71-75, "PREDICATED ON A LIFTOFF MASS OF ... 4869.9 KG (SNA-8-D-027 7/11/68)",
  loaded by P12INIT (P12.agc:186-188, "USED FOR P12 AND P71") as the first 1/DV values, which ASCENT_GUIDANCE 63-73
  then replaces with measured ones each pass. MR Table A-I: 10,776.6 lb (about 4,888 kg) at lunar liftoff.
- Radar for ascent: "In accordance with ground instructions, the rendezvous radar was placed in the antenna SLEW
  position with the circuit breakers off for ascent to avoid recurrence of the alarms experienced during descent"
  (MR p. 4-17).
- Size comparison dropped from the body: P70-P71.agc is 319 code lines (whole file, includes R10/R11); COMFAIL 44;
  ASCENT_GUIDANCE's engine-failure test 2. Not like for like (file vs routine; COMFAIL serves every burn).
-->

<p class="track">The flight · 3 of 4</p>

> **Draft.** Code quotes are copied from Luminary 099, the program that flew in Apollo 11's lunar module (Virtual AGC transcription, commit b2608ca), and link to their lines. Mission times come from the Apollo 11 Mission Report and are given in US Eastern time. Everything else names its source.

![Phase 8, liftoff from the Moon to dock with Columbia, Monday 21 July 1969 at 1:54 PM EDT (mission elapsed time 124:22:00). The command module computer (Comanche 055) runs P20 tracking and P72-P75 to check Eagle's burns; the lunar module computer (Luminary 099) runs P12, powered ascent on one engine with no backup engine.](img/stills/phase-08.png)

On 18 July 1969, two days before the landing, the White House speechwriter William Safire wrote a statement for President Nixon to read if Neil Armstrong and Buzz Aldrin could not leave the Moon. Its first sentence is "Fate has ordained that the men who went to the moon to explore in peace will stay on the moon to rest in peace." It was never delivered (Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969; U.S. National Archives).

The lunar module's computer had its own answer for an engine that stopped pushing, woven into its [memory](06-the-fourth-astronaut.md) before launch. It is a routine called COMFAIL, 31 instructions long (an *instruction* is one step the computer carries out, like one line of a recipe). COMFAIL served every burn the lunar module's computer controlled, the landing included. On the way up from the Moon it was the only answer the software had. Almost none of it tries to fix anything. It gets out of the way and asks the two people in the cabin what to do.

## The way down had an exit

During the powered descent, the crew could give up on the landing at any moment by pressing ABORT or ABORT STAGE. ABORT started program P70, which flew the whole lunar module back toward orbit on the descent engine. ABORT STAGE started P71, which dropped the descent stage and lit the ascent engine instead. Either way the spacecraft climbed back toward the command module, *Columbia*.

The computer had to be ready for that from the first second of the burn. It used a *flag*, one bit in memory that one part of the program sets and another reads. When the descent engine is lit, the ignition code raises a flag called LETABORT, which says "an abort is possible now", with the comment "SET FLAG FOR P70-P71" ([BURN, BABY, BURN, lines 458-460](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L458-L460)). We searched the whole program for it, and that is the only place it is ever raised.

While the flag is up, a small routine checks the two abort controls about four times a second, asking "IS AN ABORT STAGE COMMANDED?" and then "IS AN ABORT COMMANDED?" ([P70-P71.agc, lines 78-106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L78-L106)). The computer never starts an abort itself; a crewman has to press the button.[^insure]

[^insure]: Once an abort starts, an early line in the shared abort code reads "INSURE THAT THE ENGINE IS ON, IF ARMED." ([P70-P71.agc, line 162](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L162)).

Behind the main computer stood a second one. The lunar module carried a smaller, separate computer built by TRW, the Abort Guidance System. If the main computer failed, it could still steer the spacecraft to orbit ([NASA, *Computers in Spaceflight*, ch. 2](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html)).

## The crew switches the exit off

*Eagle* touched down at 4:17 PM Eastern on Sunday 20 July 1969 (mission elapsed time 102:45:39.9; [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), Table 3-I). For the next few minutes the abort controls were still live.

Then the crew selected the landing confirmation program, P68. After some housekeeping, P68 reaches these lines:

```
                TC      INTPRET         # TO INTERPRETIVE AS TIME IS NOT CRITICAL
                SET     CLEAR
                        SURFFLAG
                        LETABORT
```

<small>[THE_LUNAR_LANDING.agc, lines 302-305](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L302-L305)</small>

The program notes it has time to spare, marks the spacecraft as on the surface, and takes the abort option away. P70 and P71 were written for a descent in progress, and the descent was over. If a crewman now tries to start either from the keyboard, the entry check asks "ARE THE ABORTS ENABLED?", finds they are not, and lights the operator error lamp ([P70-P71.agc, lines 381-399](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L381-L399)).

The crew got ready for the other direction at once. They loaded the ascent program, P12, and lined up the backup computer against the main one, in case Houston told them to leave early.

<details class="curious">
<summary>For the curious: the minutes after touchdown</summary>

**1. What did Houston decide first?** Whether to stay at all. At 102:47:09 Charlie Duke called "Eagle, you are Stay for T1" ([Apollo Lunar Surface Journal, landing](https://apollojournals.org/alsj/a11/a11.landing.html)).

**2. When did the computer stop watching the abort buttons?** When the crew selected P68. Choosing a new program stops the navigation job, and with it the routine that watched the abort buttons ([FRESH_START_AND_RESTART.agc, lines 798-804](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L798-L804); [P70-P71.agc, lines 41-44](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P70-P71.agc#L41-L44)).

**3. How did the crew get ready to leave?** Aldrin loaded the ascent program, P12, with the time of an early liftoff, in case Houston told them to leave. The crew also lined up the backup computer against the main one on the surface ([ALSJ, post-landing](https://apollojournals.org/alsj/a11/a11.postland.html)). At 102:50:59 Aldrin asked Houston how they would like the "AGS to PGNS align". PGNS was the main guidance system and AGS the backup.

**4. Why line up the backup?** Armstrong later explained: "We wanted to be able to get off (the Moon) on either PGNS or AGS without comm, if we had to." (ALSJ, post-landing commentary).

</details>

## One engine

The guidance had a backup. The engine did not. The ascent stage had one engine, and the descent stage and its engine would stay on the Moon. NASA made the engine as simple as it could. There are no pumps to fail. Helium pressure pushes the propellants into the chamber, and the two propellants ignite on contact with each other.[^engine]

[^engine]: A 1966 NASA description of the Apollo engines says "The engines are pressure-fed to eliminate complexities associated with pump fed engines." (NASA Manned Spacecraft Center, [*Apollo Spacecraft Liquid Primary Propulsion Systems*](https://ntrs.nasa.gov/api/citations/19700026405/downloads/19700026405.pdf), Working Paper No. 1195, 1966, pp. 2-3).

<!-- EDITOR: the working paper describes all three Apollo primary engines in 1966, before Apollo 11's hardware was final. Owner may want a flight-era LM document for "one ascent engine" (post 1 also says "its one ascent engine"). The doubled-moving-parts sentence was cut: the paper's exceptions are for the descent engine, and it says nothing specific to the ascent engine. -->

On Apollo 11 the ascent engine fired for 435 seconds, a little over seven minutes, "from lunar lift-off to orbital insertion" (Mission Report, §9.9, p. 9-27). If it stopped too early, *Eagle* would not reach orbit. *Columbia*'s rendezvous programs could go after an *Eagle* that had reached orbit ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes them), but the command module had no way down to the surface.

<!-- UNVERIFIED: "the command module had no way down to the surface" needs a cited CSM description (e.g. the press kit). -->

## Watching for a weak engine

The computer had no sensor on the engine. It knew the engine was working only from the push. Every two seconds during a burn, the navigation job (SERVICER; [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md) explains its beat) reads the accelerometers and works out how much speed the spacecraft has gained since the last pass. A short check inside it, which the code calls DVMON, compares that gain with a threshold that P12 sets before liftoff ([P12.agc, line 62](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P12.agc#L62)).

Once the engine has shown real thrust, the check allows two weak passes in a row and no more: "ALLOW TWO PASSES MAXIMUM NOW THAT ... THRUST HAS BEEN DETECTED." ([SERVICER.agc, lines 280-282](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L280-L282)). While thrust is low, the steering stops and the spacecraft is told to stop turning ([SERVICER.agc, lines 331-333](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L331-L333)). When the two passes are used up, the check starts the failure job.

It starts one failure job and no more, prioritizes it ahead of the navigation job that noticed the trouble, and saves a checkpoint so a restart won't lose it.

<details class="curious">
<summary>For the curious: how the check starts COMFAIL, instruction by instruction</summary>

The check's own lines:

```
LOTHRUST        TC      QUIKFAZ5
                CCS     DVCNTR
                TCF     DECCNTR

                CCS     PHASE4          # COMFAIL JOB ACTIVE?
                TCF     SERVOUT         # YES  WON'T NEED ANOTHER.

                TC      PHASCHNG        # 4.37SPOT FOR COMFAIL.
                OCT     00374

                CAF     PRIO25
                TC      NOVAC
                EBANK=  WHICH
                2CADR   COMFAIL
```

<small>[SERVICER.agc, lines 309-322](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L309-L322)</small>

**1. Why only one?** `CCS PHASE4` reads the restart phase of group 4, the group COMFAIL belongs to. `CCS` jumps by sign. A positive phase means group 4 already has work registered, so the check leaves: "YES WON'T NEED ANOTHER." A phase of zero means the group is idle, and `CCS` skips ahead to set it.

**2. What does `OCT 00374` say?** The word after `TC PHASCHNG` is data for it, laid out as `TL0 00P PPP PPP GGG`, one letter per bit ([PHASE_TABLE_MAINTENANCE.agc, line 105](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PHASE_TABLE_MAINTENANCE.agc#L105)). In bits, 00374 is 000 000 011 111 100: no time-base reset, phase 0 011 111 = 37 octal, group 100 = 4. That is "4.37", and the restart table's entry for 4.37 names `COMFAIL` ([RESTART_TABLES.agc, lines 252-254](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RESTART_TABLES.agc#L252-L254)). The checkpoint goes in before the job is requested, so if the request itself fails, the restart finds 4.37 and starts COMFAIL anyway.

**3. Why `NOVAC`?** The Executive, which runs the jobs, takes requests two ways, and each ends in its own alarm:

```
FINDVAC2        TS      EXECTEM1        # (SAVE CALLER'S BANK FIRST.)
                CCS     VAC1USE
                TCF     VACFOUND
...
                TC      BAILOUT1
                OCT     1201            # NO VAC AREAS.
...
NOVAC2          CAF     ZERO            # NOVAC ENTERS HERE.  FIND A CORE SET.
...
                TC      BAILOUT1        # NO CORE SETS AVAILABLE.
                OCT     1202
```

<small>[EXECUTIVE.agc, lines 138-213](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXECUTIVE.agc#L138-L213)</small>

`FINDVAC` first looks for one of five VAC areas, the scratch space interpretive code needs, and gives up with alarm 1201. `NOVAC` enters below that search and only looks for a core set, the registers every job needs. COMFAIL is ordinary machine code, so it asks with `NOVAC`: a shortage of VAC areas (1201) cannot stop it, and running out of core sets (1202) can, after which step 2's checkpoint brings it back. These are the two alarms of the landing ([Landing on the Moon during a Memory Flush](04-program-alarm.md)).

**4. Why priority 25?** `CAF PRIO25` loads the priority before the request. 25 is above the navigation job's 20 ([SERVICER.agc, line 106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L106)), so COMFAIL runs next, ahead of the work that noticed the failure.

</details>

## Your turn

The only engine has just faltered for two passes in a row. Two men are watching the display, and the computer cannot see what went wrong. What should it do?

<div class="exercise">
<p><b>Your plan.</b> Write it in plain words, one step per line. Nothing you type leaves this page.</p>
<textarea rows="6" cols="40" style="max-width:100%" aria-label="Your plan for the engine failure" placeholder="1. ...&#10;2. ...&#10;3. ..."></textarea>
</div>

<!-- EDITOR: interactive spec, kept deliberately small. A textarea, no script, nothing stored or sent; the listing sits in a <details> fold so the reader writes first. -->

<details>
<summary><b>Show what MIT wrote</b> (COMFAIL: 31 instructions and 13 words of data, 44 lines)</summary>

```
COMFAIL         TC      UPFLAG          # (15)
                ADRES   IDLEFLAG
                TC      UPFLAG          # SET FLAG TO SUPPRESS CONFLICTING DISPLAY
                ADRES   FLUNDISP
                CAF     FOUR            # RESET DVMON
                TS      DVCNTR
                CCS     PHASE6          # CLOCKTASK ACTIVE?
                TCF     +3              # YES
                TC      BANKCALL        # OTHERWISE, START IT UP
                CADR    STCLOK1
 +3             CS      VB97DEX
                TS      DISPDEX
                TC      PHASCHNG        # TURN OFF GROUP 4.
                OCT     00004
                TCF     ENDOFJOB

COMFAIL1        INDEX   WHICH
                TCF     2

COMFAIL3        CA      Z               # (15)  KILL CLOKTASK USING Z
                TCF     +2

COMFAIL4        CS      CNTDNDEX
                TS      DISPDEX

                TC      DOWNFLAG        # RECONNECT DV MONITOR
                ADRES   IDLEFLAG
                TC      DOWNFLAG        # PERMIT GUIDANCE LOOP DISPLAYS
                ADRES   FLUNDISP
                TCF     ENDOFJOB

COMFAIL2        TC      PHASCHNG        # KILL ZOOM RESTART PROTECTION
                OCT     00003

                INHINT
                TC      KILLTASK        # KILL ZOOM, IN CASE IT'S STILL TO COME
                CADR    ZOOM
                TC      IBNKCALL        # COMMAND ENGINE OFF
                CADR    ENGINOF4
                TC      UPFLAG          # SET THE DRIFT BIT FOR THE DAP.
                ADRES   DRIFTDFL
                TC      INVFLAG         # USE OTHER RCS SYSTEM
                ADRES   AORBTFLG
                TC      UPFLAG          # TURN ON ULLAGE
                ADRES   ULLAGFLG
                CAF     BIT1
                INHINT
                TC      TWIDDLE
                ADRES   TIG-5
                TCF     ENDOFJOB
```

<small>[BURN, BABY, BURN, lines 604-654](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L604-L654) (one transcriber's page mark inside the range is left out)</small>

Of COMFAIL's 44 lines, we counted 31 instructions by hand: lines that tell the computer to do something, such as TC or CAF. The other 13 are words of data that ride along with an instruction, such as the name of the flag an UPFLAG line should raise. The count covers COMFAIL alone; the thrust check that starts it and the display code it borrows are outside it.

</details>

## What MIT wrote, step by step

**First it gets out of the way.** The opening entry raises one flag that makes the navigation job skip the thrust check, so the check cannot fire again while the crew decides. A second flag, "TO SUPPRESS CONFLICTING DISPLAY", stops the guidance from writing its own numbers over what comes next ([lines 604-609](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L604-L609)). The ascent guidance honors that second flag. Its only lines about a failed engine are a test that skips its display "IF ENGINE FAILURE IS ... INDICATED." ([ASCENT_GUIDANCE.agc, lines 371-372](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASCENT_GUIDANCE.agc#L371-L372)). Nowhere else in the ascent program or its guidance is a failed engine handled.

**Then it asks.** COMFAIL puts up Verb 97 on the display, flashing. The program's verb list gives its meaning as "PERFORM ENGINE FAIL PROCEDURE" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 276](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L276)). Then COMFAIL ends its job, and nothing more happens until a crewman answers. The decision belongs to the two men in the cabin, who can see the gauges and feel the push.

**Then it acts on the answer.** A flashing display in this computer takes one of three answers from the keyboard: terminate, proceed, or "DATA IN, OR RESEQUENCE" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc, lines 3149-3151](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L3149-L3151)). Terminate ends the burn program and drops the computer to its idle program. Proceed means a false alarm: the ascent's guidance gets its displays back and the thrust check is switched on again. The third, "DATA IN, OR RESEQUENCE", means the engine really failed, and the last eleven instructions, COMFAIL2, run (the routing is at [BURN, BABY, BURN, lines 752-759](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L752-L759)).

COMFAIL2, read with its own comments, does six things ([lines 635-654](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L635-L654)):

1. It cancels a pending step that throttles the descent engine up, which may still be waiting because COMFAIL serves the landing too ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) tells ZOOM's story): "KILL ZOOM, IN CASE IT'S STILL TO COME" ([line 639](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L639)).
2. It commands the engine off.
3. It sets "THE DRIFT BIT FOR THE DAP" ([line 643](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L643)), so the autopilot lets the spacecraft drift instead of fighting to hold it.
4. It switches to the "OTHER RCS SYSTEM" ([line 646](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L646)) of small steering thrusters.
5. It turns on ullage, a gentle push from those thrusters that settles the propellants at the bottom of their tanks.
6. It starts the ignition countdown again, five seconds before ignition.

COMFAIL2 commands the engine off only after the crew has said it failed.[^offpaths]

[^offpaths]: [Carry On](12-carry-on.md) found only two other ways a failure turns an engine off: the crew's own fresh start, and a hardware restart that follows a fresh start in mid-burn.

The new countdown hands the decision back to the crew a second time. For the ascent, its display is Verb 99, "PLEASE ENABLE ENGINE" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 278](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L278); [BURN, BABY, BURN, lines 363-389](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L363-L389)). Five seconds later the ignition code checks "HAS ASTRONAUT RESPONDED ... TO OUR ENGINE ENABLE REQUEST?" before it does anything ([lines 417-418](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L417-L418)). The computer offers one more try at lighting the engine, and asks permission for it.

Nothing in COMFAIL tries to work out what went wrong with the engine. If the relight failed too, the software had nothing more to offer. Getting off the Moon then depended on the engine and on the crew's own controls. Armstrong described a last-resort plan without either computer, the main one (PGNS) or the backup (AGS): "We did have an open-loop program for going up into orbit without (either) PGNS or AGS, but we didn't have a lot of confidence in our ability to get into a safe orbit with that." (ALSJ, post-landing commentary).

## Liftoff

Aldrin counted down: "9, 8, 7, 6, 5, Abort Stage, Engine Arm, Ascent, Proceed." ([ALSJ, liftoff](https://apollojournals.org/alsj/a11/a11.launch.html), 124:21:54). Those were the last three steps before the engine lit, and Armstrong had just said who would take which: "At five seconds (before ignition) I'm gonna get Abort Stage and Engine Arm. You're going to get Proceed." (124:21:15). So the first button of the liftoff was ABORT STAGE, the same one that had been a way out during the descent. *Eagle* lifted off at 1:54 PM Eastern on Monday 21 July 1969, after 21 hours 36 minutes on the surface.[^liftoff] The Mission Report says "All aspects of system performance were nominal", and we found no sign in the record that Verb 97 came up. *Eagle* docked with *Columbia* at 128:03:00, 5:35 PM.

[^liftoff]: Liftoff was at mission elapsed time 124:22:00.8 (Mission Report, Table 3-I and §7.4.7, p. 7-4). The "nominal" quote is from the report's ascent engine section, §9.9, p. 9-27.

Safire's statement stayed in the files, and some branches of the code, thankfully, were never executed.

---

**Next:** [Never Would Happen](14-never-would-happen.md)\
Christmas Day 1968, on the way home from the Moon, Jim Lovell types 01 one step too early.

## Before publishing

- [x] 2026-12-06 owner: closing line now ends "and some branches of the code, thankfully, were never executed".
- [x] 2026-12-06 owner's proof notes: still caption says the liftoff is "to dock with Columbia"; "two people in the cabin"; "prioritizes it ahead of"; the ABORT STAGE sentence (owner: "is this true?") rewritten from the journal: Armstrong's plan at 124:21:15 gives him Abort Stage and Engine Arm and Aldrin Proceed, so the button was the first of three steps, not the one act that started the climb. The page does not say what the button did at liftoff, so the post does not either.
- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the separate ZOOM sentence (now a clause in COMFAIL2 step 1); folded "Stay for T1", the P68 abort-monitor stop, the P12 load, the AGS align and Armstrong's reason into a new "minutes after touchdown" fold; moved the LOTHRUST listing into the COMFAIL-start fold; moved the "INSURE THAT THE ENGINE IS ON" line and the 1966 pressure-fed quote to footnotes.
- [x] 2026-12-05 owner review notes: folds thinned to one line each.
- [x] 2026-12-05 technical folds: COMFAIL fold decodes CCS PHASE4, OCT 00374 bit by bit against PHASCHNG's TL0 00P PPP PPP GGG format (group 4, phase 37 = 4.37SPOT, RESTART_TABLES 252-254), the checkpoint-before-request order, and FINDVAC vs NOVAC (EXECUTIVE 138-213: NOVAC skips the VAC search ending in 1201, still needs a core set, 1202); code blocks re-expanded at 8-column tabs.
- [x] 2026-12-05 text-dump pass: COMFAIL start explained in one sentence with a three-step fold (one job, checkpoint, priority 25 over 20); liftoff leads with Aldrin's count and ABORT STAGE, 435 s repeat dropped, citations to a footnote; align time and quote to a footnote; COMFAIL2 as a numbered list, Carry On detail to a footnote; flag defined before LETABORT.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: "COMFAIL2 is the one place..." rescoped (Carry On's other two engine-off paths, the crew's fresh start and a hardware restart after a mid-burn fresh start, named); "abort stage, reset ... a sign" replaced by the checked liftoff record (ALSJ a11.launch: Armstrong 124:21:15 "I'm gonna get Abort Stage and Engine Arm"; Aldrin 124:21:54 "9, 8, 7, 6, 5, Abort Stage, Engine Arm, Ascent, Proceed."), AFJ day-6 source swapped for it; 31/13 counting rule moved inside the COMFAIL fold; T2/P12 sentence cut (ALSJ post-landing link kept on the AGS sentence); "Carry On found no automatic answer" duplicate of the engine-belongs-to-the-crew point cut (said once, "The decision belongs to the two men in the cabin"); "months before" -> "before launch". Rejected: none.
- [x] 2026-12-05 three-track pass: opening (Safire's memo) kept; the summary paragraph before the Safire line cut (its points are all in the body), so the liftoff and docking lead straight to "Safire's statement stayed in the files."; teaser now hooks on Lovell's Apollo 8 keystroke, not the Lauren scene that opens post 09.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): subtitle is the post's question (old subtitle kept in the header comment); phase-08 still under the draft note; "Part 8 of 12" dropped; one answer paragraph added before the Safire line (what the computer could do, what was left to the crew); old hand-off replaced by the Next footer; ZOOM gets a link to post 13, the rope a link to post 01, restarts now point at post 05.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post08-the-only-way-home-2026-12-04.md): 4 corrections; *Columbia* identified as the command module at first mention, one tense slip, one British "stops X doing", one comma; tone untouched.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post08-the-only-way-home-2026-12-04.md): split the two-flag, ZOOM and Armstrong sentences, defined PGNS/AGS before first use, cut "suggests how little was left", moved the routing citation to the third answer; tone and L76 left as they were.
- [x] COMFAIL counted by hand on Virtual AGC b2608ca: lines 604-654 hold 44 code lines (one `## Page 743` transcriber line and blank lines excluded), 31 instructions and 13 address and constant words; the first entry (604-618) is 11 instructions and 4 words; COMFAIL2 (635-654) is 11 and 7. Expert and HN reviewers recounted independently: 11+2+2+5+11 = 31, 4+0+0+2+7 = 13. Same code text in Luminary 069, 116, 131 and 178 (Luminary 210 has `TC 2` for `TCF 2` in COMFAIL1).
- [x] COMFAIL is shared: COMFAIL1's table entries for P12, P40, P42, P63 and the abort table (BURN, BABY, BURN 83-153). The text now says so up front.
- [x] Abort monitor after landing (2026-12-04 expert): R10/R11 exits with TASKOVER when SERVICER is off (P70-P71.agc:41-44); selecting P68 by Verb 37 drops AVEGFLAG and waits for SERVICER to stop (FRESH_START_AND_RESTART.agc:798-804). So the switches stop being read when the crew selects P68, before LETABORT is cleared. ALSJ: "Stay for T1" 102:47:09 (landing), P68 Noun 43 read about 102:48.
- [x] AGS as an ascent backup: Armstrong, ALSJ post-landing commentary ("get off ... on either PGNS or AGS without comm"); "AGS to PGNS align" 102:50:59. Open-loop third method quoted from the same commentary.
- [x] ABORT STAGE reset requested 124:31:44 (AFJ day 6 copy, line 130).
- [x] Verb 97 answers traced: CLOCPLAY at BURN, BABY, BURN 756, returns at 757-759; Pinball's return convention at 3149-3151; COMFAIL1's table entry is COMFAIL3 for P12, P63 and the abort table, COMFAIL4 for P40 and P42.
- [x] COMFAIL2's retry: TWIDDLE with BIT1 schedules TIG-5; TIG-5 puts up Verb 99 through P12's table entry; TIG-0 checks ASTNFLAG (417-418).
- [x] SERVICER's priority 20 at SERVICER.agc:106. "Jumps ahead" softened: the Executive does not pre-empt a running job.
- [ ] Mission Report page numbers for Table 3-I: the expert could not map them reliably (landing and liftoff may be on p. 3-5, docking on 3-6). Page numbers dropped from the text until checked in the PDF.
- [ ] Which keys the crew would press for each Verb 97 answer: Pinball gives terminate / proceed / data-in-or-resequence; a crew checklist would say which the crew was trained to use. Not in the text.
- [ ] Safire memo: re-read on the National Archives PDF; confirm date, addressee and the exact sentence.
- [ ] "The command module had no way down": cite a document or cut (marked UNVERIFIED).
- [ ] One ascent engine: Working Paper 1195 (1966) supports pressure feed and hypergolic propellants; a flight-era LM document would be stronger (post 1 says the same).
- [ ] The Abort Guidance System sentence relies on *Computers in Spaceflight* ch. 2; re-read the page.
- [ ] "We found no sign in the record that Verb 97 came up": based on the Mission Report's "nominal" and the AFJ ascent; no document says it directly.
- [ ] Sundance (Apollo 9) COMFAIL without the Verb 97 question: EDITOR note in the old draft, not in the text, until an original listing is checked.
- [ ] The exercise box: confirm pandoc keeps the textarea and the `<details>` fold.
- [ ] Owner call: title. The publisher suggests keeping "The Only Way Home" with Apollo in the subtitle (done), or "31 Instructions for the Worst Day".
- [ ] Confirm the AFJ day-6 and ALSJ landing URLs (the saved copies have no canonical link).
- [ ] Retarget links to other posts when the series is published.

## Sources

- How we measured: [methods for this post](methods/08-the-only-way-home.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Luminary099 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's); Luminary069, Luminary116, Luminary131, Luminary178 and Luminary210 from the same commit for the release comparison.
- William Safire, ["In Event of Moon Disaster"](https://www.archives.gov/files/presidential-libraries/events/centennials/nixon/images/exhibit/rn100-6-1-2.pdf), memo to H. R. Haldeman, 18 July 1969, U.S. National Archives ([exhibit page](https://www.archives.gov/presidential-libraries/events/centennials/nixon/exhibit/nixon-online-exhibit-disaster.html)).
- [*Apollo 11 Mission Report*](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf), MSC-00171, NASA, November 1969: Table 3-I, §7.4.7 (p. 7-4), §9.9 ascent propulsion (p. 9-27).
- NASA Manned Spacecraft Center, [*Apollo Spacecraft Liquid Primary Propulsion Systems*](https://ntrs.nasa.gov/api/citations/19700026405/downloads/19700026405.pdf), Working Paper No. 1195, 7 February 1966, pp. 2-3.
- NASA History Office, [*Computers in Spaceflight*, ch. 2](https://www.nasa.gov/wp-content/uploads/static/history/computers/Ch2-8.html): the Abort Guidance System and TRW.
- Apollo Lunar Surface Journal, Apollo 11 [landing](https://apollojournals.org/alsj/a11/a11.landing.html) ("Stay for T1") and [post-landing](https://apollojournals.org/alsj/a11/a11.postland.html) ("Stay for T2", the P12 load, the AGS align, and the crew's later commentary).
- Apollo Lunar Surface Journal, Apollo 11 [liftoff](https://apollojournals.org/alsj/a11/a11.launch.html) (Armstrong at 124:21:15, "I'm gonna get Abort Stage and Engine Arm"; Aldrin's count at 124:21:54).
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md), [Carry On](12-carry-on.md), [“Never Would Happen”](14-never-would-happen.md).
