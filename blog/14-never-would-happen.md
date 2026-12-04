---
title: "Never Would Happen"
subtitle: "Where Apollo's programmers drew the line between guarding against a mistake in code and training people not to make it, and what happened when they guessed wrong."
---

<!--
DRAFT SHELL for gitgalaxy.io: series post 9 of 12 (Part 3, "Failure"), file 14. Planning copy, kept in the repo.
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
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
-->

> **Draft.** The code here is quoted from the Virtual AGC transcription of the Apollo flight programs (commit b2608ca) and linked to its lines. Before-and-after comparisons use only listings typed from original printouts, unless the text says a program is a reconstruction. The people's words come from transcripts and interviews, cited where they appear.

## A four-year-old at the keyboard

Margaret Hamilton, who ran the command module's software team at MIT's Instrumentation Laboratory, often brought her daughter Lauren to the lab on nights and weekends. Lauren was four. One day, playing astronaut at the command module simulator and pressing keys, she crashed it. Her mother traced the crash to a single choice: Lauren had called up P01, a program meant for the launch pad, "in the middle of the mission," as Hamilton put it to MIT Technology Review in 2019 ([Giaimo, 2019](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/); also [MIT News, 2026](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)).

Programs on the Apollo computer had numbers. You asked for one by typing Verb 37, a program number and Enter on the keyboard (post 1, [The Fourth Astronaut](06-the-fourth-astronaut.md), explains verbs and nouns). P01 was the first step of getting the spacecraft's guidance platform ready before launch. The platform is a set of gyroscopes on gimbals that holds still in space while the spacecraft turns around it, so the computer can always tell which way the ship is pointing. On the pad, P01 set the platform up for gyrocompassing, letting it find its bearings against the spinning Earth. In flight, with the platform already lined up on the stars, starting P01 throws that alignment away.

Hamilton wanted the program to refuse. At the first conference of MIT's Apollo Guidance Computer History Project, on 27 July 2001, she told the room what happened next ([transcript](http://web.archive.org/web/2005/http://hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm)):

> "And one of the things I remember trying very hard to do was to get permission to be able to put more error detection and recovery into the software. So that if the astronaut made a mistake, the software would come back and say "You can't do that." But we were forbidden to put that software in because it was more software to debug, to work with. So one of the things that we were really worried about is what if the astronaut made a mistake -- We were also told that the astronauts would never make any mistakes, because they were trained never to make mistakes. (Laughter) So we were very worried that what if the astronaut, during mid-course, would select pre-launch, for example? Never would happen, they said. Never would happen. (Laughter) It happened."

What went in instead was a sentence in the documentation. In the same talk she quoted it from memory: "Do not select PO1 mid course." <!-- DECIDED (owner 2026-12-03): "mid course", her spelling "PO1". In the same talk she also gives it as "do not select PO1 during flight." Wired (2015) prints "Do not select P01 during flight." -->

Hamilton died on 30 September 2026, at 90 ([MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). This post is about one argument she lost and what the code shows afterwards.

The objection she reports is worth taking seriously. Every check in a flight program costs words of a memory that could not be changed once it was woven into rope, plus time on a busy processor, plus the testing that Hamilton names. [Carry On](12-carry-on.md) shows how much of the program was already spent on failures. Leaving a path unguarded is a bet that the crew will not walk down it. Astronauts trained for months on these keyboards, so the bet was not foolish.

## Christmas Day, 1968

Apollo 8 was the first crewed flight to the Moon. Four days after launch it had left lunar orbit and was coasting home, and Jim Lovell, the command module pilot, was taking star sightings to show that a crew could navigate without help from the ground. In Houston it was Christmas Day ("How was Christmas at your house today?" Bill Anders asked the capsule communicator at 102:08:16). At 106 hours 27 minutes into the flight, Lovell called down ([Apollo 8 Flight Journal, day 5](https://apollojournals.org/afj/ap08fj/24day5_green.html)):

> 106:27:28 Lovell: Roger. For some reason, we suddenly got a Program 01 and a 'No Attitude' light on our computer.

The "No Attitude" light meant the computer no longer knew which way the ship was pointing. Mike Collins, the capsule communicator, asked a few minutes later whether the crew had keyed "Verb 37 Enter. 01 Enter" (106:30:04). Lovell wasn't sure. Half an hour after that he had worked it out:

> 107:01:02 Lovell: It was my goof; I must have put in 3701 instead of 3723 and star 01.

He meant to call up P23, the star-sighting program, and use star number 01. The 01 went in as the program number.

The recovery took the rest of the hour. On Houston's instructions the crew went back to the idle program, P00, and realigned the platform on two stars with P51; Frank Borman reported it done at 106:48:29, about 21 minutes after the error. The ground then radioed up a fresh reference orientation and Lovell fine-tuned the platform to it with P52, finishing at about 107:00:38. The position-and-velocity estimate, the state vector, was untouched ("your state vector is just fine; it's still tickety-poo," Collins said at 107:05:51).

One more thing had been lost. Collins at 107:38:44: "Your W-matrix shared some memory locations with P01; therefore, the W-matrix that you have right now is not a good one". The W-matrix is the computer's running estimate of how much to trust its own navigation, the weighting that decides how far each new star sighting moves the answer. The crew had to reset it and take extra sightings to rebuild it. At 108:09:56 Collins confirmed that "the only thing in the computer memory that is changed by that P02 [means P01] is the W-matrix" (the bracket is the Flight Journal's).

"Shared some memory locations" is a statement about the code, and we can check it. The command module had 2,048 words of memory it could write to, and programs that never ran at the same time were laid on top of each other in it ([Many Tenants](08-many-tenants.md) tells that story). Colossus 237, the program Apollo 8 flew, puts the W-matrix at the start of one of those shared blocks: `W		EQUALS	2400		# B(162)`, 162 words ([ERASABLE_ASSIGNMENTS.agc, lines 2627-2632](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2627-L2632)). A few pages later the same block is assigned again, as "OVERLAY 0 IN EBANK 5", for "SYSTEM TEST STORAGE" ([lines 2819-2821](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L2819-L2821)), and that is where P01 keeps its working numbers. We assembled Colossus 237 with Virtual AGC's assembler to be sure: the W-matrix and P01's first working words both start at the same address. Running P01 in flight wrote its gyrocompass bookkeeping over the navigation statistics. The memory plan assumed P01 and star sightings would never run on the same day, the same guess the missing check made.

## What Apollo 8's program did with "01"

Here is where Verb 37 sent the computer when the program number was 01, in Colossus 237 ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 856-857](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/IMU_CALIBRATION_AND_ALIGNMENT.agc#L856-L857)):

```
GTSCPSS		CAF	ONE		# CALLED BY V37.
		TS	GEOCOMP1	# THIS IS THE LEAD IN FOR COMPASS.
```

In plain words: put a 1 in the gyrocompass's first switch and get started. Nothing asks whether the spacecraft is still on the pad.

We checked the rest of the path for a hidden check. Verb 37 does have guards. It refuses any new program while the "no Verb 37" flag is set, showing alarm 1520 ("V37 REQUEST NOT PERMITTED AT THIS TIME"), and it switches to the idle program if the engine is burning ([FRESH_START_AND_RESTART.agc, lines 784-832](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L784-L832); alarm list, [ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 912](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L912)). None of them looks at which program was asked for. Program 01 is in the table of programs Verb 37 accepts, `OCT	41201		# MM 01  EBANK 5  PRIO 20` ([line 1205](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L1205)), and the table sends it through a one-line stepping stone, `GTSCPSS1	TC	GTSCPSS		# MUST BE AT 33,2001` ([SYSTEM_TEST_STANDARD_LEAD_INS.agc, line 131](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/SYSTEM_TEST_STANDARD_LEAD_INS.agc#L131)), straight to the lines above. The words "NODOP01" and the alarm number 1521 appear nowhere in Colossus 237. Colossus 249, the next command module program (Apollo 9, flown in March 1969), opens P01 the same way ([line 882](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus249/IMU_CALIBRATION_AND_ALIGNMENT.agc#L882)) and has no such check either.

That second fact has a simple explanation in MIT's own records. Colossus 249 was released to the rope manufacturer in October 1968, two months before Apollo 8 flew (MIT R-700, Vol. III, Table 4-II, p. 153). Its program was finished before anyone had made the mistake for real.

## By Apollo 11, a refusal

Comanche 055, the program in Apollo 11's command module, starts P01 differently ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 870-876](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/IMU_CALIBRATION_AND_ALIGNMENT.agc#L870-L876)):

```
GTSCPSS		CA	FLAGWRD1	# CALLED BY V37
		MASK	NOP01BIT
		EXTEND
		BZF	GTSCPSSA
		TC	POODOO
		OCT	1521		# NODO ALARM FOR P01 - P11 ALREADY DONE
```

In plain words: look at one bit in a word of flags; if it is clear, carry on into the old gyrocompass code (now labelled GTSCPSSA); if it is set, give up the request and show alarm 1521. POODOO is the computer's "abandon this program" routine, one rung of the ladder of failure responses in [Carry On](12-carry-on.md). The page break the transcribers marked inside these lines is left out.

The bit has a name and a meaning, written as a two-column comment that gives the meaning when set and when clear: `NODOP01		=	018D		# P01 NOT ALLOWED	P01 ALLOWED` ([ERASABLE_ASSIGNMENTS.agc, lines 512-513](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L512-L513)). It is set by P11, the program that watches the climb to Earth orbit and starts at liftoff, with `TC	UPFLAG` and `ADRES   NODOP01` ([P11.agc, lines 233-234](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L233-L234)). From the moment the rocket leaves the pad, P01 is locked out. Nothing else in Comanche 055 sets it, and nothing in the program clears it.

The programmers also made sure the lock would survive the crew's own reset. A fresh start (Verb 36) puts the computer's switches back to their starting values, and Apollo 8's program reset all of them. Comanche 055 makes one exception: `MASK	NOP01BIT	# LEAVE NODOP01 FLAG UNTOUCHED` ([FRESH_START_AND_RESTART.agc, lines 238-241](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L238-L241); Colossus 237's version is [lines 206-224](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/FRESH_START_AND_RESTART.agc#L206-L224)).

The same lock covers P07, a ground test of the platform reached through Verb 92. In Colossus 237, Verb 92 checked only that the computer was idle ([EXTENDED_VERBS.agc, line 462](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/EXTENDED_VERBS.agc#L462)). Comanche 055 adds "IS NODOP01 FLAGBIT ON? (SET BY P11)" and, if it is, "IT'S ON. SEND NODO ALARM FOR P07" ([EXTENDED_VERBS.agc, lines 492-498](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/EXTENDED_VERBS.agc#L492-L498)). The alarm list names the mistake outright: "P01 ILLEGALLY SELECTED" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 982](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L982)).

Counting the alarm list, the change touches six files. It is small, and it is deliberate: someone defined a flag, chose the moment to raise it, protected it from resets and put it in front of both programs that would disturb the platform.

When did it arrive? The first command module programs MIT released after Apollo 8 were Comanche 44 (February 1969) and Comanche 45 (March 1969), which flew on Apollo 10 (R-700, Vol. III, Table 4-II, p. 153). Comanche 044's source has not survived. Virtual AGC rebuilt Comanche 045 from it and from 055, and the rebuilt program's checksums match NASA's drawing; its P01 entry carries the same instructions ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 847-853](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche045/IMU_CALIBRATION_AND_ALIGNMENT.agc#L847-L853)). Because it is a reconstruction, we trust its instructions and not its comments. So the guard was probably on Apollo 10 and certainly on Apollo 11, and it stayed. Artemis 072, the command module program for Apollo 15 to 17, opens P01 with the same check under a new alarm number, 21521 ([IMU_CALIBRATION_AND_ALIGNMENT.agc, lines 702-707](https://github.com/virtualagc/virtualagc/blob/b2608ca/Artemis072/IMU_CALIBRATION_AND_ALIGNMENT.agc#L702-L707)), listed as "P01 OR P07 ILLEGALLY SELECTED" ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 996](https://github.com/virtualagc/virtualagc/blob/b2608ca/Artemis072/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L996)). The new number belongs to a wider renumbering, not to P01: ten of the "abandon" alarms in that list start with a 2.

What the code cannot tell us is why. MIT's obituary of Hamilton says that after Apollo 8 "her proposed changes were integrated into the program" ([MIT News, 2026](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). The listings agree on timing: no guard in the two programs finished before the flight, a guard in the first ones we can read from after it. We have not found Hamilton saying so in her own words, or the change request that ordered it. <!-- UNVERIFIED: that the guard was added because of Apollo 8. MIT News asserts it; the code shows only before and after. --> In the 2001 talk she said only, "I was so happy that that it was in there. That was Apollo 8, Jim Lovell's mission," speaking of the note.

## Where the line sat

Every team draws a line between "protect against it in code" and "train people not to". That line is a guess about people under stress, and the Apollo listings record where it sat, case by case.

Some mistakes were guarded from the start. Verb 37 refused new programs at awkward moments with alarm 1520 in both Apollo 8's and Apollo 11's programs, and lit the OPERATOR ERROR light for a program number that did not exist: `V37NONO		TC	FALTON			# COME HERE IF MM REQUESTED DOESNT EXIST` ([Comanche 055, FRESH_START_AND_RESTART.agc, line 1059](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/FRESH_START_AND_RESTART.agc#L1059)). That last check guarded the lunar module more completely than any flag could. Luminary 099, Apollo 11's lunar module program, has no program 01 in its Verb 37 table at all ([FRESH_START_AND_RESTART.agc, lines 1125-1155](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/FRESH_START_AND_RESTART.agc#L1125-L1155)), so the same keystrokes there would only have lit a warning light.

Other mistakes were left to people, in writing. The lunar module's thruster-failure monitor describes a case its authors did not close: a restart at just the wrong instant while a crewman flips a valve switch back and forth. They judged it "QUITE REMOTE, BUT NOT IMPOSSIBLE" and wrote the cure for the crew into the comment: reverse the switch and restore it "(SLOWLY)" ([Luminary 099, RCS_FAILURE_MONITOR.agc, lines 54-56](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/RCS_FAILURE_MONITOR.agc#L54-L56); [Carry On](12-carry-on.md) has the whole case). P01 on Apollo 8 sat on that side of the line too, with its cure in a program note.

Reading the guards this way turns the listing into a record of which mistakes the programmers expected people to make. The P01 lock is the one entry we can watch move from one side of the line to the other.

## The other way round: Apollo 14

Two years later the line was crossed from the other side. This time the fault was in the hardware, and the cure was people.

On 5 February 1971, with Alan Shepard and Edgar Mitchell in the lunar module *Antares* and the descent to the Moon a few hours off, Houston saw the computer reading the ABORT button as pressed. Nobody had pressed it. When the crew tapped the panel next to the button, the signal went away, then came back. The Lunar Surface Journal records that this "suggested that the abort switch problem was caused by a stray piece of solder floating around in the switch" ([Apollo Lunar Surface Journal, Apollo 14 landing](https://apollojournals.org/alsj/a14/a14.landing.html)).

The danger was the abort monitor, the code that watched that button during the descent ([The Only Way Home](13-the-only-way-home.md) describes it and its LETABORT flag). Once the engine lit, a single false press would have started an abort, and the landing would have been over. Don Eyles, at MIT, had written that code. In his own account: "I had written the code that monitored this discrete. The workaround simply changed a few registers, first to fool the abort monitor into thinking that an abort was already in progress, and then to clean up afterward so that the landing could continue unaffected. The procedure radioed up and flawlessly executed by the astronauts involved 61 DSKY keystrokes." ([Eyles, "Tales from the Lunar Module Guidance Computer", 2004](https://www.doneyles.com/LM/Tales.html)).

The trick worked because of a check in the monitor itself. Here it is in Luminary 131, the Apollo 13 program and the last lunar module listing typed from a printout before Apollo 14 ([P70-P71.agc, lines 62-70](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary131/P70-P71.agc#L62-L70)):

```
10,11		CA	FLAGWRD9	# IS THE LETABORT FLAG SET ?
		MASK	LETABBIT
		EXTEND
		BZF	LANDISP		# NO. PROCEED TO R10.

P71NOW?		CS	MODREG		# YES.  ARE WE IN P71 NOW?
		AD	1DEC71
		EXTEND
		BZF	LANDISP		# YES.  PROCEED TO R10.
```

In plain words: if aborts are not allowed yet, skip the button; if they are, but the program running is already P71, the abort program, also skip the button, since there is no point starting an abort during an abort. Only after both checks does the monitor read the switch. MODREG is the memory word that holds the number of the running program, the number shown in the PROG window. Apollo 14's own program, Luminary 178, survives only as a reconstruction, but it has the same check ([P70-P71.agc, lines 68-74](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary178/P70-P71.agc#L68-L74)).

So the crew lied to the computer about which program was running. About four minutes before ignition, Shepard read out the first entry and Mitchell keyed it: "NOUN 62 is VERB 21, NOUN 01 ENTER, 10 10, ENTER; 107, ENTER" (107:58:11). That wrote 107, which is 71 in the octal numbers the keyboard used for raw memory, into the program register. The descent engine lit at 108:02:29. Twenty-six seconds in, the engine went to full throttle, and Mitchell worked through the rest with it burning: allow guidance to take over, lock out aborts, then write 77 (63, the real braking program) back into the register so the landing radar logic would behave. At 108:03:57: "Okay, Houston. The procedure is complete." (ALSJ; the Journal's commentary credits the full procedure to MIT during the backside pass.) <!-- EDITOR: ALSJ times: first entry 107:58:11-107:58:26, ignition 108:02:29, remaining entries 108:02:58-108:03:57 (Mitchell's "Command is Down" at 108:02:58; Verb 25 Noun 7 at 108:03:23; 77 at 108:03:32). Paul Fjeld's account of the MODREG plan is quoted in the ALSJ at 107:28:19. -->

The rope could not change. The memory that could change, the same 2,048 words that had cost Apollo 8 its W-matrix, was the only way in. For Apollo 14 the line between code and people ran the opposite way from Apollo 8. The code was doing exactly what it was designed to do, believing the switch, and the protection had to come from people at a keyboard, typing into the program's working memory with the engine running.

Eyles notes that the lesson stuck. By Apollo 17 his group was testing "erasable memory programs", snippets of code that could be loaded into spare working memory "to handle certain malfunctions — an idea that was a legacy of the Apollo 14 incident" (Eyles, "Tales"). <!-- EDITOR: the dash in this quote is the HTML entity &#151; in Eyles's page (an em dash). -->

## And the plan for what nobody foresaw was people

The flight programs could only guard against what someone had imagined. A four-year-old at a simulator showed one mistake the trained crews might make, and after a real crew made it the program refused it. A stray piece of solder showed a fault no one had planned for, and the fix ran through the crew's fingers and through the ground's knowledge of the code.

Read side by side, Colossus 237 and Comanche 055 show one of those guesses being revised between two flights, six instructions at a time. [Frequent Flyers](07-frequent-flyers.md) follows the rest of the program from mission to mission, and [Two Spacecraft, One Program](11-two-spacecraft-one-program.md) compares the two programs Apollo 11 flew.

## Your turn

You lead the team, and every check costs memory and testing. Where do you draw the line between "protect against it in code" and "train people not to"? How would you have decided about P01 in 1968, before Apollo 8, knowing only what Lauren had done?

## Next

Part 4 reads the code as a record: [Two Spacecraft, One Program](11-two-spacecraft-one-program.md).

## Before publishing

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
- [ ] Date "5 February 1971" for the descent is from general knowledge (Apollo 14 landed 5 Feb 1971 UTC); add a citation (Mission Report or ALSJ) or drop the date.
- [ ] ALSJ attributes the MODREG plan to MIT through Paul Fjeld's commentary; the "backside pass" wording is the Journal's. Eyles's own longer account (*Sunburst and Luminary*, 2018) is not read.
- [ ] Link targets: posts 7 and 8 (`12-carry-on.md`, `13-the-only-way-home.md`) are being drafted in parallel; check the LETABORT and POODOO ladder wording matches them.
- [ ] Reader test: can someone who has not read posts 1, 3, 7 and 8 follow it?
- [ ] Retarget links to other posts when the series is published.

## Sources

- Margaret Hamilton, remarks, Apollo Guidance Computer History Project, first conference, MIT, 27 July 2001: [archived transcript](http://web.archive.org/web/2005/http://hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm) (also at [archive-it](https://wayback.archive-it.org/9060/20230418124557/https://authors.library.caltech.edu/5456/1/hrst.mit.edu/hrs/apollo/public/conference1/hamilton-intro.htm)).
- Cara Giaimo, ["Margaret Hamilton"](https://www.technologyreview.com/2019/08/16/579/margaret-hamilton/), *MIT Technology Review*, 16 August 2019 (Lauren and P01, in Hamilton's words).
- ["Margaret Hamilton, computing pioneer who led software development for the Apollo program, dies at 90"](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007), MIT News, 7 October 2026.
- Robert McMillan, ["Her Code Got Humans on the Moon—And Invented Software Itself"](https://www.wired.com/2015/10/margaret-hamilton-nasa-apollo/), *Wired*, 13 October 2015 (the note's "during flight" wording).
- Apollo Flight Journal, [Apollo 8, day 5: the Green Team](https://apollojournals.org/afj/ap08fj/24day5_green.html).
- Apollo Lunar Surface Journal, [Apollo 14: landing at Fra Mauro](https://apollojournals.org/alsj/a14/a14.landing.html).
- Don Eyles, ["Tales from the Lunar Module Guidance Computer"](https://www.doneyles.com/LM/Tales.html), AAS 04-064, 6 February 2004.
- Eldon C. Hall, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), MIT Charles Stark Draper Laboratory, August 1972, Table 4-II, p. 153.
- Virtual AGC, source code of Colossus 237 and 249, Comanche 045 and 055, Artemis 072, Luminary 099, 131 and 178, commit b2608ca: <https://github.com/virtualagc/virtualagc>; provenance from the [Colossus](https://www.ibiblio.org/apollo/Colossus.html) and [Luminary](https://www.ibiblio.org/apollo/Luminary.html) pages and this repo's `earlier_missions/FINDING.md` and `later_missions/FINDING.md`.
