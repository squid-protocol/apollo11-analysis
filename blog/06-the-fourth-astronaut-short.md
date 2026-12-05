---
title: "The Fourth Astronaut"
subtitle: "What was this computer, and how did the crew talk to it? The short version"
---

<!--
SHORT VERSION, made 2026-12-04 from 06-the-fourth-astronaut.md at commit 26330f3. Every fact, number, name, date and
quote here comes from that long version, copied exactly. Edit facts in the long version first, then re-sync this one.
Re-synced 2026-12-05 with the series-frame trial (blog/outlines/series-frame-2026-12-05.md).
-->

> **Draft.** Post 01, the short version. The full field guide, with the memory charts, the verb and noun tables, a DSKY to try and every phase of the flight, is [The Fourth Astronaut](06-the-fourth-astronaut.md). Code quotes come from Comanche 055 in the command module and Luminary 099 in the lunar module (Virtual AGC transcription, commit b2608ca).

Each of Apollo 11's two guidance computers held its programs in 72 KB of memory, woven into wire before launch and impossible to change in flight. Would you go to space armed with less than one emoji's worth of data?[^emoji]

<figure>
<img src="img/06-rocket-emoji-noto-3d-512.png" width="160" alt="A cartoon rocket emoji, blue and silver with orange flames">
<figcaption>This picture of a rocket: 210,440 bytes. The programs that flew each of Apollo 11's spacecraft: 73,728. Rocket emoji from Google's <a href="https://github.com/googlefonts/noto-emoji">Noto Emoji</a>, Apache License 2.0.</figcaption>
</figure>

[^emoji]: The crew of Apollo 11 did, if you count the emoji's picture. Typed as text, an emoji is tiny: 4 bytes. The picture a screen draws for it can be far bigger. Google's free Noto Emoji set has a 3D-style rocket; at 512 by 512 pixels, saved as a PNG file, it is 210,440 bytes. All the program memory in each guidance computer was 73,728 bytes. That one picture of a rocket is almost three times the size of the programs that flew Apollo 11's spacecraft to the Moon and back. How big the picture is depends on the emoji set and the size. The 73,728 counts every bit of the AGC's program memory, including a check bit in each word (see the next note). Measurement: we measured the file `3D/png/512/emoji_u1f680.png` (U+1F680, ROCKET) in Google's [noto-emoji repository](https://github.com/googlefonts/noto-emoji/blob/99701e07d3d1fe1bdbcdb14964547f0fd592966f/3D/png/512/emoji_u1f680.png) at commit 99701e0 (26 October 2026): 210,440 bytes, and 210,440 ÷ 73,728 = 2.85. Other versions of the same rocket are smaller. The flat (2D) picture at the same size is 36,067 bytes, about half the program memory. The small rocket built into the Noto Color Emoji font (version 2.047, as installed on Ubuntu 24.04) is 3,273 bytes.

A BBC radio series later called this computer [the fourth astronaut](https://www.bbc.co.uk/programmes/w3csz4dn). Like any crewmate, it had limits. The first stretch of this series is about those limits, and about what the programmers built to get around each one.

## 1. Smaller than an emoji

In July 1969 three people rode to the Moon with two copies of the same small computer, the Apollo Guidance Computer (AGC), one in each spacecraft. Memory is counted in bytes: one byte holds one typed letter, digit or punctuation mark (A to Z, 0 to 9, a comma), and a kilobyte (KB) is 1,024 bytes, about half a page of text. The AGC stored everything in *words* of 16 bits, which is two bytes. One bit in each was a check bit, so programmers speak of a 15-bit word.[^parity] Each copy had two kinds of memory:

- **Program memory: about 72 KB.** 36,864 words of *core rope*, woven by hand and read-only. The programs, with their tables and constants, were built into the wire, and nothing in flight could change them.
- **Working memory: about 4 KB.** 2,048 words of rewritable *magnetic core*, for the numbers the computer was working on: where the spacecraft was, how fast it was going, when the next engine burn was due.

[^parity]: The check bit is a parity bit, which catches a bit flipped by mistake. The 72 KB and the 4 KB here count all 16 bits. The data bits alone come to 69,120 bytes of program memory (36,864 × 15 ÷ 8).

The 72 KB held every program that flew the lunar module. That meant navigation, landing guidance, the autopilot, rendezvous, the self-tests, the alarm handling and the program that ran the crew's keyboard.

Now take the smiley face, drawn as a picture on your screen:

<figure>
<img src="img/06-smiley-emoji-noto-3d-512.png" width="160" alt="A yellow grinning smiley face emoji">
<figcaption>This picture of a smiley: 262,795 bytes. Smiley emoji from Google's <a href="https://github.com/googlefonts/noto-emoji">Noto Emoji</a>, Apache License 2.0.</figcaption>
</figure>

All the programs that flew one of Apollo 11's spacecraft came to about a quarter of the size of this one emoji.[^smiley]

[^smiley]: The smiley is Noto Emoji's 3D grinning face (U+1F600), file `3D/png/512/emoji_u1f600.png` in Google's [noto-emoji repository](https://github.com/googlefonts/noto-emoji/blob/99701e07d3d1fe1bdbcdb14964547f0fd592966f/3D/png/512/emoji_u1f600.png) at commit 99701e0, 512 by 512 pixels: 262,795 bytes, and 73,728 ÷ 262,795 = 0.28. The rocket picture at the top of this post is about three times the AGC's program memory. Typed as text, though, an emoji is 4 bytes, and the program memory had room for about 18,000 of them.

Four tricks made a Moon landing fit:

- No operating system of the kind you know: no files, no disk and no screen, just a small scheduler that ran jobs by priority (section 4).
- About a third of the code (35% of the lunar module's instructions, 43% of the command module's) was written in a compact made-up language for vector math ([A Computer Inside the Computer](09-computer-inside.md)).
- Jobs took turns in the same words of the 4 KB of working memory ([Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md)).
- Numbers were fractions with the binary point placed by hand ([Every Bit Had a Price](15-every-bit-had-a-price.md)), and every step was timed ([Math Against the Clock](16-math-against-the-clock.md)).

The machine did about 40,000 additions a second, one every 23.4 microseconds. It weighed about 32 kg (70 lb) and drew about 55 W. Those figures are from MIT's own account, R-700 Vol. III, Table 2-I (p. 27).

## 2. Who built it

The computers were designed at the MIT Instrumentation Laboratory and built by Raytheon (Tomayko, p. 39). They were among the first computers built from integrated circuits, at a time when such chips were still new.[^chips]

[^chips]: The logic used one kind of chip over and over, about 2,800 of them. Each was a sliver of silicon holding two three-input NOR gates, sealed in a flat package with ten leads (R-700 Vol. III, pp. 12-13 and Table 2-I).

The programs were written at MIT. Margaret Hamilton led the lab's onboard flight software, later as director of its Software Engineering Division. In her words, she "began to use the term 'software engineering' to distinguish it from hardware and other kinds of engineering" ([MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). She died on 30 September 2026, at 90.

Her team planned for the failures they could imagine and tested against them. Later posts read that plan in the code ([Carry On](12-carry-on.md), [The Only Way Home](13-the-only-way-home.md), ["Never Would Happen"](14-never-would-happen.md)).

We can read their work because people typed it back in. The Virtual AGC project transcribed the MIT printouts by hand, page by page, so the full source of both programs can now be read, assembled and run.

## 3. Four computers on one rocket

Apollo 11 actually flew four digital computers.

In the command module, the AGC sat in the lower equipment bay, near the navigator's station. One DSKY was on the main control panel and a second in the lower bay (Tomayko, pp. 34 and 53). The lunar module had one AGC and one DSKY between the two crewmen. It also had a separate, smaller backup computer built by TRW, the Abort Guidance System, which the crew could check against the main one. The Saturn V had its own computer, built by IBM, in the ring on top of the rocket stages. It flew the rocket from launch to the push toward the Moon, and the AGC watched.

The two AGCs were the same machine with different programs. How alike those two programs are is a story of its own ([Two Spacecraft, One Program](11-two-spacecraft-one-program.md)).

The AGC was the brain of a larger system, the primary guidance, navigation and control system. The rest of that system was the inertial platform that kept track of which way was which, the sextant and telescope or the radars, and the electronics that tied them to the computer. Houston also tracked the spacecraft by radio and sent fresh positions up to the AGC, so the computer was never the only judge of where the spacecraft was.

## 4. What it did all day

The AGC sat in the middle of a loop. It read the sensors, did the math, commanded the engines and thrusters, showed the crew what it was doing, and did it all again, on a fixed beat. In powered flight that beat was two seconds long, and [Math Against the Clock](16-math-against-the-clock.md) shows how much work had to fit inside it.

The programs ran as jobs, picked by priority. Short tasks due at a set time went on a waitlist, like an alarm clock. After a restart, protected jobs picked up again from their last saved restart point.

## 5. Programs you could hold: core rope

The programs lived in **core rope memory**. Each bit was decided by a wire: thread a sense wire *through* a small magnetic ring and that bit reads 1; route it *around* the ring and it reads 0. Many wires passed each ring, so one ring held bits of many different words. The weave is the program.

Ropes were woven by hand at Raytheon, mostly by women. Hugh Blair-Smith, who was there, remembered "white-haired ladies with gentle voices and an infinitely patient dexterity". Many had come from the local textile industry and the Waltham Watch Company (Ken Shirriff's history). A machine showed each weaver which ring to thread next.

Software "had to be delivered months before a scheduled mission so that the rope could be properly manufactured and tested" (Tomayko, p. 38). A rope cannot be changed in flight. Nothing in flight, not even a power cut, could corrupt the programs. The printout of the lunar module program that we read today is stamped with the day it was assembled, 14 July 1969, two days before launch.[^stamp] The rope itself had been woven long before.

[^stamp]: The date is written on the printed listing; Virtual AGC records it in a note at the top of each file.

Working memory was different. Its 4 KB were ordinary magnetic core, rings that could be flipped either way and that kept their state with the power off.

## 6. Talking to it: Pinball, verbs and nouns

The crew talked to the AGC through the DSKY ("display and keyboard"), with 19 keys, three five-digit number rows and warning lights. The program behind it was called, in the source itself, "PINBALL GAME BUTTONS AND LIGHTS" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:46](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L46)). The name was a programmers' joke about a box of buttons and blinking lights. Pinball and its noun table come to about one line in every thirteen of the whole program.

Every command was a two-word sentence: a **verb** (what to do) and a **noun** (what to do it to). Each is a two-digit number. To watch the slant range to the landing site, the crew keyed:

> VERB 1 6 NOUN 6 8 ENTR

Verb 16 is "monitor decimal", which updates the display about once a second. Noun 68 is "slant range to landing site". It shows time to go in the braking phase and the difference between the radar's altitude and the computer's. The landing code gets that display ready itself: `STOVL DELTAH # INITIALIZE DELTAH FOR V16N68 DISPLAY` ([THE_LUNAR_LANDING.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L111)). [Program Alarm](04-program-alarm.md) tells what that display meant on the way down.

The computer used the same grammar to talk back. When it needed the crew, it **flashed** a verb and noun: verb 50, "PLEASE PERFORM", or verb 99, "PLEASE ENABLE ENGINE" (Luminary 099's verb list, [ASSEMBLY_AND_OPERATION_INFORMATION.agc, lines 228](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L228) and [278](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L278)).

A real exchange comes just before an engine burn. Five seconds before ignition, the computer flashes V99. Its comment says so: `DISPLAY; IT IS INITIATED AT TIG-5 SEC.` ([BURN, BABY, BURN:782-783](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L782-L783)). If the crew presses PRO (proceed), the code records that the astronaut has agreed and goes on to ignite the engine ([lines 823-826](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L823-L826)). Keying V34, "terminate", would have ended the program instead.

The programmers knew how this sounded. Above Pinball's code they left a line of Shakespeare about men who "USUALLY TALK OF A NOUN AND A VERB" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:226-232](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L226-L232)), and [The People in the Code](10-the-people-in-the-code.md) prints it whole.

Every verb family, the pairs Pinball refuses and a DSKY you can try are in [the full version](06-the-fourth-astronaut.md).

## 7. The flight in brief

The cartoon below is the whole flight. It is not to scale. I challenged myself to make it smaller than the Apollo 11 memory footprint; I failed. This lame video is fourteen times the size of the Moon landing software.

```{=html}
<figure>
<video src="img/06-mission.mp4" controls muted loop playsinline preload="metadata" width="960" height="600" style="width:100%;height:auto" aria-label="Cartoon of the Apollo 11 mission: launch, Earth orbit, coast to the Moon, lunar orbit, undocking, powered descent with program alarms, landing, liftoff, rendezvous, the trip home and splashdown. A panel under each scene shows the mission time and what the command module and lunar module computers were running."></video>
<figcaption>Apollo 11, launch to splashdown, with the program each computer was running (about one minute, no sound). The command module computer is blue, the lunar module computer orange. Not to scale.</figcaption>
</figure>
```

Times are US Eastern (EDT in July 1969), from the [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=18), Table 3-I.

**Launch: Wednesday 16 July, 9:32 AM.** The command module computer runs P11, which watches the climb to Earth orbit. The Saturn V's own computer flies the rocket. The lunar module is switched off, folded inside its adapter.

**Coasting out: days 1 to 3.** The command module computer takes star sightings, realigns its platform and steers one course correction with the service engine, 20.9 ft/s at MET 026:44:58. The other planned corrections were not needed. Standing by all along is P37, the command module's way home from anywhere on the trip. Its header reads `P37, RETURN TO EARTH` ([P37,P70.agc:50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P37,P70.agc#L50)). Houston called P37 "a Return-to-Earth program in the computer for use in an abort situation" and kept sending it fresh numbers. On day 2 Collins briefly called it up ([Apollo Flight Journal, day 1](https://apollojournals.org/afj/ap11fj/04nav-housekeep.html); [day 2](https://apollojournals.org/afj/ap11fj/06day2-tv.html)). No abort was needed.

**Powered descent: Sunday 20 July, 4:05 PM.** The lunar module runs P63 (braking), P64 (approach) and P66 (rate of descent), with program alarms 1202 and 1201 on the way down. The story of those alarms is [Program Alarm](04-program-alarm.md).

**Landing: 4:17 PM.** Collins, alone in orbit, is on radio relay. In the lunar module, a whole program exists for this one event: `P68: LANDING CONFIRMATION` ([THE_LUNAR_LANDING.agc:283](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L283)). P68 sets a flag that says "we are on the surface" (SURFFLAG). Then it flashes V06 N43, latitude, longitude and altitude, with the comment `ASTRONAUT: NOW LOOK WHERE YOU ENDED UP` ([THE_LUNAR_LANDING.agc:323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L323)).

From then on, other parts of the program check SURFFLAG. The navigation routine, for one, checks it before working out how much fuel the engine has burned. Are we on the surface? If so, skip the fuel sums.

```
MASSMON		CS	FLAGWRD8	# ARE WE ON THE SURFACE?
		MASK	SURFFBIT
		EXTEND
		BZF	MOONSPOT	# YES:  BYPASS MASS MESS
```

<small>[SERVICER.agc:208-211](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L208-L211) (Luminary 099)</small>

On the Moon no engine is burning and there is nothing to count, so the routine skips what its authors called the "MASS MESS". Comments like this were written for the colleague at the next desk.

**Liftoff from the Moon: Monday 21 July, 1:54 PM,** after 21 hours 36 minutes on the surface. The lunar module runs P12, powered ascent, on its one ascent engine. Its radar (P20) and its rendezvous burns (P32 to P35) bring it back to *Columbia*, docking at 5:35 PM.

**Heading home: Tuesday 22 July, 12:55 AM.** The command module's P40 runs the service engine burn behind the Moon. The lunar module's ascent stage is left behind in lunar orbit.

**Entry and splashdown: Thursday 24 July, 12:35 to 12:50 PM.** The command module runs entry guidance, P61 to P67. The last of them, P67, stops steering when the spacecraft has slowed to 1,000 feet per second, then hands back to the idle program.

```
# PROGRAM-	P67
# MOD NO.-	0	MAR. 16, 1967
# MOD BY-	R. HIRSCHKOP
# FUNCTION-	TO TERMINATE STEERING WHEN THE CM VELOCITY WRT EARTH = 1000 FT/SEC
# CALLING SEQUENCE-
# EXIT-		TO POOH
```

<small>[P61-P67.agc:458-463](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P61-P67.agc#L458-L463) (Comanche 055)</small>

POOH is the idle program. The rest of the way down belongs to the parachutes.

For eight days the computer had timed and steered the spacecraft's own engine burns, flown most of the descent and steered the re-entry. Its last act was to let go.

---

**Next:** [A Computer Inside the Computer](09-computer-inside.md)\
Just after touchdown, the landing program switches into a language twenty times slower, and a comment says why that is fine.

## Before publishing

- [x] 2026-12-05 series-frame trial: re-synced with the long version (question subtitle, trust-question paragraph after the opening, Part 3 pointer, one Part 3 line after "let go", standard **Next** footer; "Part 1 of 12" dropped).
- [x] 2026-12-05 text-dump pass: re-synced with the long version (machine-only subtitle, BBC limits paragraph instead of the trust question, four tricks as bullets, smiley figure and footnotes, "Later posts", "no screen", no "lone box", printout date without the time, one-clause Shakespeare, long closing and Next footer); stray emoji line cut; section 4 trimmed to jobs, waitlist and restarts.
- [ ] Re-sync with the long version after any fact change there.
- [x] 2026-12-05: Two Spacecraft link repointed from ../article.md to post 11.

## Sources

- How we measured: [methods for this post](methods/01-the-fourth-astronaut.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- MIT Charles Stark Draper Laboratory, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf) (August 1972), Table 2-I "Computer Characteristics", p. 27.
- James Tomayko, [*Computers in Spaceflight: The NASA Experience*](https://ntrs.nasa.gov/citations/19880069935), NASA CR-182505 (1988), chapter 2.
- Hugh Blair-Smith, [annotations to Eldon Hall's *Journey to the Moon*](https://www.ibiblio.org/apollo/hrst/HughBlairSmithsAnnotations.html); Ken Shirriff, ["Software woven into wire"](https://www.righto.com/2019/07/software-woven-into-wire-core-rope-and.html) (2019).
- [MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007), 7 October 2026; [AP via KSAT](https://www.ksat.com/tech/2026/10/08/margaret-hamilton-who-led-a-software-team-for-nasas-apollo-program-dies-at-90/), 8 October 2026.
- *Apollo 11 Mission Report*, MSC-00171, November 1969 ([PDF](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf)): mission times.
- Apollo Flight Journal, Apollo 11, [day 1](https://apollojournals.org/afj/ap11fj/04nav-housekeep.html) and [day 2](https://apollojournals.org/afj/ap11fj/06day2-tv.html) (P37).
- Luminary099 and Comanche055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), and the [Virtual AGC project](https://www.ibiblio.org/apollo/).
- Google, [Noto Emoji](https://github.com/googlefonts/noto-emoji) at commit 99701e0 (the rocket picture measured in the opening).
- Generated here: `tools/mission_gif.py` (the animation).
