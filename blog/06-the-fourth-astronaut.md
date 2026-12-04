---
title: "The Fourth Astronaut"
subtitle: "A field guide to the Apollo Guidance Computer: where it sat, how it worked, what \"Pinball\" was, and how little memory it had"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 06). Planning copy, kept in the repo.
Owner brief (2026-12-02): diagrams and simple guides for the general reader: what was where, how the
computers worked, what Pinball was, how much memory, and a cheesy GIF of the stages and phases with what the
computer was doing at each one (around the Moon; distance and size not to scale).
This is the primer the other drafts lean on. Link to them for depth; don't repeat them.
Conventions: AGC quotes copied exactly from the Virtual AGC transcription and linked to their lines;
anything not from the code names its source; "EDITOR" notes are for us and come out before publishing.
Generated pieces: img/06-mission.gif (+ .mp4) from tools/mission_gif.py; img/06-verbnoun.js from tools/verbnoun_data.py.
-->

> **Draft.** Program numbers, verb and noun meanings and code quotes come from the two programs that flew on Apollo 11: Comanche 055 in the command module and Luminary 099 in the lunar module (Virtual AGC transcription). Hardware figures and mission times name their sources and are listed under "Before publishing" until checked.

## The grandmother of embedded systems

In July 1969 three people rode to the Moon with two copies of the same small computer, one in each spacecraft. Each had about 72 KB of permanent memory for its programs and about 4 KB of working memory. Everything the spacecraft knew about where it was, where it was pointing and when to fire an engine passed through those few kilobytes.

The computers were designed at the MIT Instrumentation Laboratory and built by Raytheon. The programs were written at MIT. Margaret Hamilton led the lab's onboard flight software, which was written and tested for both spacecraft, later as director of its Software Engineering Division. In her words, she "began to use the term 'software engineering' to distinguish it from hardware and other kinds of engineering" ([MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)); the phrase was also in use elsewhere by 1966 and named NATO's 1968 conference, and she has written that the work "would become known years later as 'software engineering'" ([IEEE Software, 2018](https://wehackthemoon.com/sites/default/files/2019-07/what-the-errors-tell-us-3%20%281%29.pdf)). Either way the point stood: the programs deserved the same discipline, and the same respect, as the hardware. When 72 KB of code is the only thing standing between three people and the void, is programming engineering or an act of faith? Her team's answer was engineering: plan for every failure you can imagine, and test until the plan holds. (Margaret Hamilton died on 30 September 2026, at 90: [MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007).)

The code survives because people typed it back in. The Virtual AGC project transcribed the MIT printouts by hand, page by page, so the full assembly source of both programs can now be read, assembled and run.

<!-- EDITOR: owner's original line "Would you go to space armed with less than one emoji's worth of data?" is backwards:
one emoji is 4 bytes as text, about 18,000 times LESS than the AGC's 72 KB of program memory. Section 6 offers true
comparisons (a phone photo is about 40 times the whole flight program; this page's GIF is about 30 times). Suggested
replacement: "Would you go to the Moon with less memory than one photo on your phone?" -->

### At a glance

| | Apollo Guidance Computer (Block II, as flown on Apollo 11) |
|---|---|
| How many | Two on Apollo 11: one in the command module *Columbia*, one in the lunar module *Eagle* |
| Programs | Comanche 055 (command module), Luminary 099 (lunar module) |
| Program memory (fixed, "rope") | 36,864 words = 36 banks of 1,024: about **72 KB** |
| Working memory (erasable, "core") | 2,048 words: about **4 KB** |
| Word size | 16 bits: 15 data bits and a parity bit |
| Speed | one memory cycle every 11.7 microseconds; a simple addition took two, so roughly 40,000 additions a second |
| Size and power | about 32 kg (70 lb), about 55 W |
| Crew interface | the DSKY ("display and keyboard"): 19 keys, three five-digit number rows, warning lights |

The bank count is from the code (fixed banks 00 to 43 octal in Luminary 099). The other hardware figures are from the Virtual AGC hardware pages and are on the checklist below.

## 1. The mission in one picture

Not to scale: the Moon is about 30 Earth-widths away, and the spacecraft would be invisible at any honest scale. What the picture does get right is the program numbers. Each one is a real program in the code that flew.

<figure>
<img src="img/06-mission.gif" alt="Cartoon of the Apollo 11 mission: launch, Earth orbit, coast to the Moon, lunar orbit, undocking, powered descent with program alarms, landing, liftoff, rendezvous, the trip home and splashdown. A panel under each scene shows the mission time and what the command module and lunar module computers were running." />
<figcaption>Apollo 11, launch to splashdown, with the program each computer was running. The command module computer is blue, the lunar module computer orange. Not to scale. (Also as video: <a href="img/06-mission.mp4">06-mission.mp4</a>.)</figcaption>
</figure>

| Phase | Mission time (MET) | Eastern time (EDT, 1969) | Command module computer | Lunar module computer |
|---|---|---|---|---|
| Launch | 000:00:00 | Wed 16 Jul, 9:32 AM | P11, Earth orbit insertion monitor (the Saturn V's own computer flies the rocket) | off |
| Push toward the Moon (TLI) | 002:44:16 | Wed 16 Jul, 12:16 PM | monitoring; the Saturn's computer fires the burn | off |
| Coasting out | days 1 to 3 | | P23 star sightings, P52 platform alignment, P40 course corrections | off |
| Braking into lunar orbit (LOI) | 075:49:50 | Sat 19 Jul, 1:21 PM | P40, service engine burn behind the Moon | off |
| Undocking | 100:12:00 | Sun 20 Jul, 1:44 PM | P20/P22 tracking | P52 alignment, then P40 for the descent orbit burn |
| Powered descent | 102:33:05 | Sun 20 Jul, 4:05 PM | Collins alone in orbit | P63 braking, P64 approach, P66 rate of descent; alarms 1202 and 1201 |
| Landing | 102:45:40 | Sun 20 Jul, 4:17 PM | Collins in orbit; P22 searches for *Eagle* begin on the next pass | P68 landing confirmation, P57 alignment on the surface |
| Liftoff from the Moon | 124:22:00 | Mon 21 Jul, 1:54 PM | P20 tracking; mirror programs P72 to P75 ready for a rescue | P12, powered ascent |
| Rendezvous and docking | 128:03:00 | Mon 21 Jul, 5:35 PM | P20 tracking | P20 radar, P32 to P35 rendezvous burns |
| Heading home (TEI) | 135:23:42 | Tue 22 Jul, 12:55 AM | P40, service engine burn behind the Moon | left behind in lunar orbit |
| Coasting home | days 6 to 8 | | P23, P52, one small P40 correction | |
| Entry and splashdown | 195:03:06 to 195:18:35 | Thu 24 Jul, 12:35 to 12:50 PM | P61 to P67, entry guidance | |

Two quirks hide in that table. **P63 and P64 mean different things in the two spacecraft**: in the lunar module P63 is the landing's braking phase; in the command module it is entry initialisation. And the command module carried **mirror-image rendezvous programs** (P72 to P75) so that if *Eagle* could not reach orbit properly, Collins could fly *Columbia* down to fetch it.

Times are mission elapsed time from range zero, 13:32:00 GMT on 16 July 1969 (Mission Report). Eastern times are that clock minus four hours.

## 2. Where the computers were

Apollo 11 actually flew four digital computers, not two.

```{=html}
<figure>
<svg viewBox="0 0 900 430" role="img" aria-labelledby="w-t w-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="w-t">Where the computers sat on Apollo 11</title>
<desc id="w-d">A Saturn V stack drawn from top to bottom: command module, service module, the lunar module folded inside its adapter, and the instrument unit on top of the rocket stages. Labels say which computer sat where.</desc>
<g transform="translate(160,20)">
<polygon points="40,0 70,0 92,46 18,46" fill="#d9dde6" stroke="#556" />
<rect x="18" y="46" width="74" height="70" fill="#eceef3" stroke="#556"/>
<polygon points="18,116 92,116 104,196 6,196" fill="#f3e3b4" stroke="#556"/>
<rect x="34" y="138" width="42" height="40" fill="#d6a83c" stroke="#7a5a10"/>
<rect x="6" y="196" width="98" height="18" fill="#c8ccd6" stroke="#556"/>
<rect x="6" y="214" width="98" height="170" fill="#f7f7f7" stroke="#556"/>
<line x1="6" y1="270" x2="104" y2="270" stroke="#556"/>
<line x1="6" y1="330" x2="104" y2="330" stroke="#556"/>
<text x="55" y="300" text-anchor="middle" font-size="12" fill="#555">rocket</text>
<text x="55" y="316" text-anchor="middle" font-size="12" fill="#555">stages</text>
</g>
<g font-size="14" fill="#222">
<line x1="245" y1="45" x2="330" y2="45" stroke="#2a6db0"/>
<text x="338" y="40" font-weight="bold" fill="#2a6db0">Command module Columbia: AGC no. 1 (Comanche 055)</text>
<text x="338" y="58">computer under the floor of the lower equipment bay; two DSKYs (main panel and lower bay);</text>
<text x="338" y="74">sextant and telescope for star sightings; inertial platform (IMU)</text>
<line x1="252" y1="100" x2="330" y2="110" stroke="#777"/>
<text x="338" y="114" fill="#555">Service module: the big engine (SPS), fuel, oxygen, power. No computer.</text>
<line x1="236" y1="178" x2="330" y2="170" stroke="#b07a10"/>
<text x="338" y="160" font-weight="bold" fill="#b07a10">Lunar module Eagle (folded inside its adapter): AGC no. 2 (Luminary 099)</text>
<text x="338" y="178">one computer; one DSKY between the two crewmen; inertial platform;</text>
<text x="338" y="194">landing radar and rendezvous radar</text>
<text x="338" y="214" font-weight="bold" fill="#7a4a9a">+ Abort Guidance System (AGS), built by TRW: a separate, smaller backup computer</text>
<text x="338" y="230">with its own sensors, able to fly Eagle back to orbit if the main computer failed</text>
<line x1="266" y1="225" x2="330" y2="270" stroke="#2f7d4a"/>
<text x="338" y="272" font-weight="bold" fill="#2f7d4a">Instrument unit: the Saturn V's own computer (LVDC, built by IBM)</text>
<text x="338" y="290">flew the rocket from launch to the push toward the Moon; the AGC watched</text>
</g>
<text x="20" y="420" font-size="12" fill="#777">Schematic, not to scale. In flight the lunar module was pulled out and docked nose to nose with the command module.</text>
</svg>
<figcaption>Four computers on one rocket. The two AGCs were the same machine with different programs.</figcaption>
</figure>
```

## 3. How it worked

The AGC sat in the middle of a loop: read the sensors, do the math, command the engines and thrusters, show the crew what it was doing, and do it again, on a beat. The lunar module's navigation cycle ran every two seconds; its autopilot ran ten times a second.

```{=html}
<figure>
<svg viewBox="0 0 900 360" role="img" aria-labelledby="h-t h-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="h-t">How the AGC worked</title>
<desc id="h-d">Inputs on the left (inertial platform, radars, hand controllers, DSKY keys, radio uplink) feed the AGC in the middle, which holds rope memory, core memory, a scheduler and an interpreter. Outputs on the right: engine commands, thruster firings, DSKY displays, telemetry.</desc>
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>
<g font-size="13" fill="#222">
<text x="20" y="28" font-weight="bold" font-size="15">What it sensed</text>
<g fill="#eef3fa" stroke="#7d9cc4">
<rect x="20" y="42" width="200" height="40" rx="6"/><rect x="20" y="92" width="200" height="40" rx="6"/><rect x="20" y="142" width="200" height="40" rx="6"/><rect x="20" y="192" width="200" height="40" rx="6"/><rect x="20" y="242" width="200" height="40" rx="6"/>
</g>
<text x="30" y="60">Inertial platform (IMU)</text><text x="30" y="75" font-size="11" fill="#555">which way am I pointing? how am I moving?</text>
<text x="30" y="110">Radars, sextant, telescope</text><text x="30" y="125" font-size="11" fill="#555">how high? how fast? where are the stars?</text>
<text x="30" y="160">Hand controllers, switches</text><text x="30" y="175" font-size="11" fill="#555">what the pilot wants</text>
<text x="30" y="210">DSKY keys</text><text x="30" y="225" font-size="11" fill="#555">VERB, NOUN, digits, ENTR, PRO</text>
<text x="30" y="260">Radio uplink</text><text x="30" y="275" font-size="11" fill="#555">Houston's updates to position and time</text>
<rect x="300" y="42" width="300" height="240" rx="10" fill="#fff8e6" stroke="#b07a10" stroke-width="2"/>
<text x="450" y="66" text-anchor="middle" font-weight="bold" font-size="16">The AGC</text>
<g fill="#fff" stroke="#c9a24a"><rect x="316" y="80" width="130" height="58" rx="5"/><rect x="454" y="80" width="130" height="58" rx="5"/><rect x="316" y="148" width="130" height="58" rx="5"/><rect x="454" y="148" width="130" height="58" rx="5"/><rect x="316" y="216" width="268" height="52" rx="5"/></g>
<text x="326" y="100" font-weight="bold">Rope memory</text><text x="326" y="116" font-size="11">72 KB, the programs;</text><text x="326" y="130" font-size="11">woven, can't change</text>
<text x="464" y="100" font-weight="bold">Core memory</text><text x="464" y="116" font-size="11">4 KB, working numbers;</text><text x="464" y="130" font-size="11">survives power loss</text>
<text x="326" y="168" font-weight="bold">Executive</text><text x="326" y="184" font-size="11">runs jobs by priority;</text><text x="326" y="198" font-size="11">8 job slots in the LM</text>
<text x="464" y="168" font-weight="bold">Waitlist</text><text x="464" y="184" font-size="11">short tasks due at a</text><text x="464" y="198" font-size="11">set time (an alarm clock)</text>
<text x="326" y="236" font-weight="bold">Interpreter</text><text x="326" y="252" font-size="11">a slower "virtual machine" for vector and matrix math,</text><text x="326" y="264" font-size="11">so navigation code fits in less rope</text>
<text x="680" y="28" font-weight="bold" font-size="15">What it did</text>
<g fill="#eef7f0" stroke="#7db08c">
<rect x="680" y="42" width="200" height="40" rx="6"/><rect x="680" y="92" width="200" height="40" rx="6"/><rect x="680" y="142" width="200" height="40" rx="6"/><rect x="680" y="192" width="200" height="40" rx="6"/><rect x="680" y="242" width="200" height="40" rx="6"/>
</g>
<text x="690" y="60">Main engine</text><text x="690" y="75" font-size="11" fill="#555">on, off, throttle, steering</text>
<text x="690" y="110">Thrusters (RCS)</text><text x="690" y="125" font-size="11" fill="#555">small jets that turn the craft</text>
<text x="690" y="160">DSKY display</text><text x="690" y="175" font-size="11" fill="#555">numbers, warning lights</text>
<text x="690" y="210">Needles and gauges</text><text x="690" y="225" font-size="11" fill="#555">attitude errors, altitude, speed</text>
<text x="690" y="260">Telemetry downlink</text><text x="690" y="275" font-size="11" fill="#555">Houston sees what it sees</text>
</g>
<g stroke="#555" stroke-width="1.5" marker-end="url(#ar)"><line x1="222" y1="62" x2="298" y2="120"/><line x1="222" y1="112" x2="298" y2="140"/><line x1="222" y1="162" x2="298" y2="162"/><line x1="222" y1="212" x2="298" y2="184"/><line x1="222" y1="262" x2="298" y2="206"/>
<line x1="602" y1="120" x2="678" y2="62"/><line x1="602" y1="140" x2="678" y2="112"/><line x1="602" y1="162" x2="678" y2="162"/><line x1="602" y1="184" x2="678" y2="212"/><line x1="602" y1="206" x2="678" y2="262"/></g>
<text x="450" y="318" text-anchor="middle" font-size="13" fill="#444">Interrupts break in when something can't wait: a timer, a key press, a radar reading, a downlink word.</text>
<text x="450" y="340" text-anchor="middle" font-size="13" fill="#444">Every job that couldn't finish in time could be restarted from a saved checkpoint.</text>
</svg>
<figcaption>The AGC's loop. "Math in Slices" (draft 03) shows the Executive and Waitlist at work in a live emulator.</figcaption>
</figure>
```

Three words you will meet in every Apollo computer story:

- **Job and task.** A job is long work (navigation, guidance) run by priority from one of a few job slots; a task is a short chore that must happen at an exact time. The Executive runs jobs; the Waitlist runs tasks.
- **Restart.** When the computer ran out of room for new jobs, it did not freeze. It threw away the work in progress, went back to the last saved checkpoint, and carried on. That is what alarms 1201 and 1202 meant on the way down ([Program Alarm](04-program-alarm.md)).
- **Interpreter.** Navigation math on 15-bit words is long-winded in machine code. MIT wrote a small language for vectors and matrices, stored compactly, and an interpreter that ran it. It traded speed for memory, the scarcest thing on board.

## 4. Memory you could hold: core rope

The programs lived in **core rope memory**. Each bit was decided by a wire: thread a sense wire *through* a small magnetic ring and that bit reads 1; route it *around* the ring and it reads 0. Many wires passed each ring, so one ring held bits of many different words.

```{=html}
<figure>
<svg viewBox="0 0 900 260" role="img" aria-labelledby="r-t r-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="r-t">How core rope stores bits</title>
<desc id="r-d">Two magnetic rings with four wires each. Wires that pass through a ring read as 1; wires routed around it read as 0.</desc>
<g font-size="13" fill="#222">
<path d="M250,74 A26,56 0 0 1 250,186" fill="none" stroke="#6e5420" stroke-width="14"/><path d="M600,74 A26,56 0 0 1 600,186" fill="none" stroke="#6e5420" stroke-width="14"/>
<g fill="none" stroke-width="2.5">
<path d="M80,105 L820,105" stroke="#2a6db0"/>
<path d="M80,125 L180,125 C200,125 205,48 250,48 C295,48 300,125 320,125 L530,125 L820,125" stroke="#c0392b"/>
<path d="M80,145 L530,145 C550,145 555,212 600,212 C645,212 650,145 670,145 L820,145" stroke="#2f7d4a"/>
<path d="M80,165 L180,165 C200,165 205,212 250,212 C295,212 300,165 320,165 L530,165 C550,165 555,48 600,48 C645,48 650,165 670,165 L820,165" stroke="#7a4a9a"/>
</g>
<path d="M250,186 A26,56 0 0 1 250,74" fill="none" stroke="#a8843a" stroke-width="14"/><path d="M600,186 A26,56 0 0 1 600,74" fill="none" stroke="#a8843a" stroke-width="14"/><text x="250" y="226" text-anchor="middle" font-weight="bold">ring A</text><text x="600" y="226" text-anchor="middle" font-weight="bold">ring B</text>
<text x="20" y="109" fill="#2a6db0">wire 1</text><text x="20" y="129" fill="#c0392b">wire 2</text><text x="20" y="149" fill="#2f7d4a">wire 3</text><text x="20" y="169" fill="#7a4a9a">wire 4</text>
<text x="250" y="28" text-anchor="middle">reading ring A: 1 0 1 0</text>
<text x="600" y="30" text-anchor="middle">reading ring B: 1 1 0 0</text>
<text x="450" y="252" text-anchor="middle" fill="#555">Pulse a ring and only the wires threaded through it feel the pulse. The weave is the program.</text>
</g>
</svg>
<figcaption>Core rope in miniature: through the ring = 1, around it = 0. Wires 1 to 4 here are four bits; the real modules threaded many more wires per ring.</figcaption>
</figure>
```

Ropes were woven by hand at Raytheon, mostly by women; Hugh Blair-Smith, who was there, remembered "white-haired ladies with gentle voices and an infinitely patient dexterity", and many had come from the local textile industry and the Waltham Watch Company (Ken Shirriff's history). Machines pointed them to the next ring. Software "had to be delivered months before a scheduled mission so that the rope could be properly manufactured and tested" (Tomayko), so the program had to be finished long before launch. A rope cannot be changed in flight, which is also what made it safe: no stray signal, power cut or radiation could rewrite the programs.

The 4 KB of working memory was ordinary **magnetic core memory**: rings that could be flipped either way and kept their state with the power off.

## 5. "Pinball": how the crew talked to the computer

The crew talked to the AGC through the DSKY, and the program behind the DSKY was called, in the source itself, **PINBALL GAME BUTTONS AND LIGHTS**. The name was a programmers' joke about a box of buttons and blinking lights. It is one of the largest routines on board: 2,460 lines of code in Luminary 099 (not counting blank lines and comments), plus a noun table of 589 more.

Every command was a two-word sentence: a **verb** (what to do) and a **noun** (what to do it to). Each is a two-digit number. To watch the slant range to the landing site, the crew keyed:

> VERB 1 6 NOUN 6 8 ENTR

Verb 16 is "monitor decimal" (update the display about once a second); noun 68 is "slant range to landing site", with time to go in the braking phase and the radar-versus-computer altitude difference. The computer used the same grammar to talk back. When it needed the crew, it **flashed** a verb and noun: V50 ("please perform"), V99 ("please enable engine").

The programmers knew how this sounded. Above Pinball's code they left a Shakespeare quotation, attributed to the wrong act and scene (a Virtual AGC note gives the correct citation: *Henry VI*, Part 2, Act IV, Scene VII):

```
# THE FOLLOWING QUOTATION IS PROVIDED THROUGH THE COURTESY OF THE AUTHORS.
#
# ::IT WILL BE PROVED TO THY FACE THAT THOU HAST MEN ABOUT THEE THAT
# USUALLY TALK OF A NOUN AND A VERB, AND SUCH ABOMINABLE WORDS AS NO
## Page 393
# CHRISTIAN EAR CAN ENDURE TO HEAR.::
#					HENRY 6, ACT 2, SCENE 4
```

<small>[PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:226-232](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L226-L232)</small>

### Verbs and nouns: the combinations

Verbs come in families. The second digit often says how many components (numbers) to show or load.

| Verbs | Family | What it does with the noun |
|---|---|---|
| 01 to 05 | display octal | show 1, 2 or 3 of the noun's components, once, in octal |
| 06 | display decimal | show all of the noun's components, once, in decimal |
| 11 to 16 | monitor | the same, refreshed about once a second |
| 21 to 25 | load | the crew types new values into the noun's components |
| 30 to 37 | control | no noun: test lights (35), fresh start (36), change program (37) |
| 40 to 99 | extended | start a routine (align, radar, update, engine fail, "please perform"); the routine puts up its own display |

Nouns 01 to 39 are "normal" nouns (one kind of number, repeated), such as machine addresses, alarm codes and clock times. Nouns 40 to 99 are "mixed" nouns: up to three different quantities shown together, which is how one landing display could show speed, altitude rate and altitude at once.

Some combinations the flight software put up itself:

| Combination | Meaning | Where in the code |
|---|---|---|
| V06 N63 | P63 braking display: speed, altitude rate, altitude | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1467](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1467) |
| V06 N64 | P64 approach: time left to redesignate, landing-point angle; altitude rate, altitude | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1468](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1468) |
| V06 N60 | P65 to P67: horizontal velocity, altitude rate, altitude | [LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1469](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1469) |
| V16 N68 | keyed by the crew in descent: slant range, time to go, radar check | [THE_LUNAR_LANDING.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L111) ("INITIALIZE DELTAH FOR V16N68 DISPLAY") |
| V05 N09 | the alarm codes, shown by the priority alarm routine | [ALARM_AND_ABORT.agc:106](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ALARM_AND_ABORT.agc#L106) |
| V06 N43 | after touchdown: latitude, longitude, altitude | [THE_LUNAR_LANDING.agc:323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L323) ("ASTRONAUT: NOW LOOK WHERE YOU ENDED UP") |
| V50 N25 | flashing "please perform" checklist item, e.g. R1 = 203 | [`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:926`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L926) |
| V06 N33 | time of ignition | [P30,P37.agc:94](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P30,P37.agc#L94) |
| V37 E 63 E | change program to P63 (start the landing) | verb list, [ASSEMBLY_AND_OPERATION_INFORMATION.agc:211](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L211) |

Not every pair is legal, and Pinball checks. Ask for an octal display of a decimal-only noun, a decimal display of an octal-only noun, or a component the noun doesn't have, and it lights **OPR ERR** (operator error) and waits for the crew to try again:

| Try | What happens | Rule in the code |
|---|---|---|
| V05 N68 | OPR ERR: noun 68 is decimal only | DCOMPTST "ALARMS IF DECIMAL ONLY BIT … = 1" ([PINBALL:1267](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1267)) |
| V06 N09 | OPR ERR: alarm codes are octal only | "ALARM IF DEC DISP WITH OCTAL ONLY NOUN" ([PINBALL:1385](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1385)) |
| V03 N04 | OPR ERR: noun 04 has only one component | "NOUN COMP L/ VERB COMP" ([PINBALL:1264](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1264)) |
| V25 N68 | not allowed: noun 68 is "no load" (a minutes:seconds value can't be typed in) | noun list notes ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:281-289](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L281-L289)) |
| V21 N36 | refused at ENTR: clock times must be loaded as all three of hours, minutes, seconds | load-verb alarm list, item 6 ([PINBALL:1747-1755](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L1747-L1755)) |

Try any pair yourself. The lists below are the 78 verbs and 84 nouns in use, read straight from Luminary 099's verb and noun list:

```{=html}
<div id="vn" style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start;margin:1.5em 0">
<div style="background:#3b3d40;border-radius:10px;padding:14px;color:#fff;font-family:'DejaVu Sans Mono',Menlo,monospace;width:300px;box-shadow:0 2px 6px rgba(0,0,0,.3)">
<div style="display:flex;gap:10px">
<div id="vn-lights" style="display:grid;grid-template-columns:1fr 1fr;gap:4px;width:118px;font-size:8.5px;text-align:center"></div>
<div style="background:#111;border-radius:6px;padding:8px;flex:1;color:#5df58a">
<div style="display:flex;justify-content:space-between;font-size:8px;color:#9a9"><span id="vn-comp" style="background:#5df58a;color:#111;padding:1px 3px;border-radius:2px;visibility:hidden">COMP<br>ACTY</span><span>PROG<br><b id="vn-prog" style="font-size:16px;color:#5df58a">63</b></span></div>
<div style="display:flex;justify-content:space-between;font-size:8px;color:#9a9;margin-top:4px"><span>VERB<br><b id="vn-v" style="font-size:16px;color:#5df58a">16</b></span><span>NOUN<br><b id="vn-n" style="font-size:16px;color:#5df58a">68</b></span></div>
<div id="vn-r" style="font-size:15px;line-height:1.35;margin-top:6px;text-align:right;letter-spacing:1px"></div>
</div></div>
<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin-top:10px;font-size:9px;text-align:center" aria-hidden="true">
<span class="vk">VERB</span><span class="vk">+</span><span class="vk">7</span><span class="vk">8</span><span class="vk">9</span><span class="vk">CLR</span><span class="vk">ENTR</span>
<span class="vk">NOUN</span><span class="vk">−</span><span class="vk">4</span><span class="vk">5</span><span class="vk">6</span><span class="vk">PRO</span><span class="vk">RSET</span>
<span></span><span class="vk">0</span><span class="vk">1</span><span class="vk">2</span><span class="vk">3</span><span class="vk">KEY REL</span><span></span>
</div>
</div>
<div style="flex:1;min-width:280px">
<label style="display:block;font-weight:bold">Verb <select id="vn-vsel" style="max-width:100%;font-size:14px"></select></label>
<label style="display:block;font-weight:bold;margin-top:8px">Noun <select id="vn-nsel" style="max-width:100%;font-size:14px"></select></label>
<div style="margin-top:10px;font-size:13px">Try: <button data-p="16,68">V16 N68</button> <button data-p="6,63">V06 N63</button> <button data-p="5,9">V05 N09</button> <button data-p="6,43">V06 N43</button> <button data-p="5,68">V05 N68</button> <button data-p="6,9">V06 N09</button> <button data-p="25,68">V25 N68</button> <button data-p="37,0">V37</button></div>
<div id="vn-out" style="margin-top:12px;padding:10px 12px;border-left:4px solid #b07a10;background:#fff8e6;font-size:15px"></div>
<div style="margin-top:6px;font-size:12px;color:#666">The verdicts apply the rules written in the code's comments (noun restrictions and Pinball's checks) to the verb and noun tables. They are not a run of Pinball itself.</div>
</div></div>
<style>#vn .vk{background:#202124;border-radius:4px;padding:6px 0;color:#eee}#vn .lt{background:#6b6d70;color:#222;border-radius:2px;padding:3px 0}#vn .lt.on{background:#f5c542}#vn button{font-size:12px;margin:2px 0;cursor:pointer}</style>
<script src="img/06-verbnoun.js"></script>
<script>
(function(){
var VN=window.VN; if(!VN) return;
var $=function(id){return document.getElementById(id)};
var pad=function(n){return (n<10?'0':'')+n};
var LIGHTS=['UPLINK ACTY','TEMP','NO ATT','GIMBAL LOCK','STBY','PROG','KEY REL','RESTART','OPR ERR','TRACKER','','ALT','','VEL'];
$('vn-lights').innerHTML=LIGHTS.map(function(l){return '<span class="lt"'+(l?' data-l="'+l+'"':' style="visibility:hidden"')+'>'+(l||'.')+'</span>'}).join('');
var verbs=VN.verbs.filter(function(v){return v.n>0}), nouns=VN.nouns.filter(function(n){return !n.spare});
var src='https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/';
var link=function(f,l,t){return '<a href="'+src+f+'#L'+l+'">'+(t||f.replace('.agc','')+':'+l)+'</a>'};
$('vn-vsel').innerHTML=verbs.map(function(v){return '<option value="'+v.n+'">V'+pad(v.n)+'  '+v.text+'</option>'}).join('');
$('vn-nsel').innerHTML=nouns.map(function(n){return '<option value="'+n.n+'">N'+pad(n.n)+'  '+n.name+'</option>'}).join('');
function comps(n){
  if(n.names.length>=n.comps) return n.names.slice(0,n.comps).map(function(x){return n.name+' '+x});
  if(n.names.length===n.comps-1) return [n.name].concat(n.names);
  var out=[]; for(var i=0;i<n.comps;i++) out.push(n.name+(n.comps>1?' (component '+(i+1)+')':'')); return out;
}
function scale(n,i){var s=n.scales.length>1?n.scales[i]:n.scales[0];return (s||'').replace(' FOR EACH','').replace(' FOR EA.','')}
function face(n,i){var s=scale(n,i); if(/OCTAL/.test(s)) return ' 00000'; var m=s.match(/^[+.0xXB]+\.?[xX]*/); if(!m) return '+00000'; var f=m[0].replace(/[xX]/g,'0').replace(/B/,' '); return ('+'+f.replace(/^\+/,'')).slice(0,7)}
function lit(on){Array.prototype.forEach.call(document.querySelectorAll('#vn .lt'),function(e){e.classList.toggle('on',e.dataset.l==='OPR ERR'&&on)})}
var timer=null;
function show(){
  var v=+$('vn-vsel').value, n=nouns.filter(function(x){return x.n===+$('vn-nsel').value})[0], V=verbs.filter(function(x){return x.n===v})[0];
  var c=comps(n), err=null, msg='', regs=['','',''], usesNoun=true;
  var fam=Math.floor(v/10), k=v%10;
  var need={1:1,2:2,3:3,4:2,5:3}[k];
  var which=function(){return (k<=3?[k-1]:(k===4?[0,1]:[0,1,2]))};
  if((v>=1&&v<=5)||(v>=11&&v<=15)){
    if(n.dec_only) err='Noun '+pad(n.n)+' is decimal only, and this is an octal verb. '+link('PINBALL_GAME__BUTTONS_AND_LIGHTS.agc',1267,'Pinball DCOMPTST');
    else if(n.comps<need) err='Noun '+pad(n.n)+' has '+n.comps+' component'+(n.comps>1?'s':'')+'; this verb asks for '+(k<=3?'component '+k:need)+'. '+link('PINBALL_GAME__BUTTONS_AND_LIGHTS.agc',1264,'Pinball: noun comp less than verb comp');
    else { var w=which(); msg=(fam===1?'Monitor':'Display')+' in octal'+(fam===1?', refreshed about once a second':'')+': '+w.map(function(i){return '<b>'+c[i]+'</b>'}).join('; ')+(k<=3&&k>1?' (shown in R1)':''); w.forEach(function(i,j){regs[k<=3?0:j]=' 00000'}); }
  } else if(v===6||v===16){
    if(n.octal_only) err='Noun '+pad(n.n)+' is octal only, and this is a decimal verb. '+link('PINBALL_GAME__BUTTONS_AND_LIGHTS.agc',1385,'Pinball: "ALARM IF DEC DISP WITH OCTAL ONLY NOUN"');
    else { msg=(v===16?'Monitor':'Display')+' in decimal'+(v===16?', refreshed about once a second':'')+': '+c.map(function(x,i){return 'R'+(i+1)+' = <b>'+x+'</b> <small>('+scale(n,i)+')</small>'}).join('; '); c.forEach(function(x,i){regs[i]=face(n,i)}); }
  } else if(v===7||v===17){ msg='Double-precision decimal; marked TEST ONLY in the verb list.'; }
  else if(v>=21&&v<=25){
    var idx=(k<=3?[k-1]:(k===4?[0,1]:[0,1,2]));
    if(n.comps<need) err='Noun '+pad(n.n)+' has '+n.comps+' component'+(n.comps>1?'s':'')+'; this load verb needs '+(k<=3?'component '+k:need)+'. '+link('PINBALL_GAME__BUTTONS_AND_LIGHTS.agc',1264,'Pinball');
    else if(n.no_load&&(v===24||v===25)) err='Noun '+pad(n.n)+' is NO LOAD (it holds a value that cannot be typed in), so verbs 24 and 25 are not allowed. '+link('ASSEMBLY_AND_OPERATION_INFORMATION.agc',281,'noun list note');
    else if(k<=3&&n.unloadable.indexOf(k-1)>=0) err='Component '+k+' of noun '+pad(n.n)+' is a minutes:seconds or radar-position value, which cannot be loaded. '+link('ASSEMBLY_AND_OPERATION_INFORMATION.agc',281,'noun list note');
    else if(n.must3&&v!==25) err='This is an hours, minutes, seconds noun: all three must be loaded (use V25). Pinball refuses it at the final ENTR. '+link('PINBALL_GAME__BUTTONS_AND_LIGHTS.agc',1747,'Pinball load-verb alarms, item 6');
    else { msg='Load: the VERB and NOUN lights flash and the crew types '+(n.octal_only?'octal digits':'+ or − then decimal digits')+' into '+idx.map(function(i){return 'R'+(i+1)+' (<b>'+c[i]+'</b>)'}).join(', ')+', each followed by ENTR.'; idx.forEach(function(i){regs[i]=n.octal_only?' _____':'+_____'}); }
  } else if(v===27){ usesNoun=false; msg='Display fixed memory: the crew keys a rope address (an FCADR) instead of using this noun.'; }
  else if(v===37){ usesNoun=false; msg='Change program. Key VERB 3 7 ENTR, then the program number in the noun digits: <b>V37 E 63 E</b> starts P63, the landing. '+link('ASSEMBLY_AND_OPERATION_INFORMATION.agc',211,'verb list'); }
  else if(v>=30&&v<=36){ usesNoun=false; msg='<b>'+V.text+'</b>. Keyed as VERB '+pad(v)+' ENTR; no noun.'+(v===35?' Every light and segment comes on so the crew can check the bulbs.':''); }
  else { usesNoun=false; msg='Extended verb: <b>'+V.text+'</b>. Keyed as VERB '+pad(v)+' ENTR; it starts a routine, which puts up its own verb and noun if it needs the crew. '+link('ASSEMBLY_AND_OPERATION_INFORMATION.agc',V.line,'verb list'); }
  $('vn-v').textContent=pad(v); $('vn-n').textContent=usesNoun?pad(n.n):'';
  lit(!!err);
  if(v===35){Array.prototype.forEach.call(document.querySelectorAll('#vn .lt'),function(e){e.classList.add('on')}); regs=['+88888','+88888','+88888'];}
  $('vn-r').innerHTML=regs.map(function(r){return (r||'&nbsp;')}).join('<br>');
  $('vn-nsel').disabled=!usesNoun;
  $('vn-out').innerHTML=err?'<b style="color:#b0281c">OPR ERR</b>: '+err:msg+(usesNoun?' <small>(noun '+pad(n.n)+': '+link('ASSEMBLY_AND_OPERATION_INFORMATION.agc',n.line,'noun list')+')</small>':'');
  $('vn-comp').style.visibility='hidden'; clearInterval(timer);
  if(!err&&(v>=11&&v<=16)) timer=setInterval(function(){var e=$('vn-comp');e.style.visibility=e.style.visibility==='hidden'?'visible':'hidden'},500);
}
$('vn-vsel').onchange=show; $('vn-nsel').onchange=show;
Array.prototype.forEach.call(document.querySelectorAll('#vn button[data-p]'),function(b){b.onclick=function(){var p=b.dataset.p.split(',');$('vn-vsel').value=p[0];if(+p[1])$('vn-nsel').value=p[1];show()}});
$('vn-vsel').value=16; $('vn-nsel').value=68; show();
})();
</script>
```

## 6. How much memory is that?

Each square below is one kilobyte. The working memory is the four orange squares. The 72 blue squares held every program that flew the lunar module: navigation, landing guidance, the autopilot, rendezvous, the self-tests, the alarm handling and Pinball.

```{=html}
<figure>
<svg viewBox="0 0 900 190" role="img" aria-labelledby="k-t k-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="k-t">The AGC's memory in kilobytes</title>
<desc id="k-d">Four squares for 4 KB of erasable working memory, and seventy-two squares for 72 KB of fixed rope memory.</desc>
<g><rect x="20" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="44" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="68" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="92" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="20" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="44" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="68" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="92" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="116" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="140" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="164" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="188" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="212" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="236" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="260" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="284" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="308" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="332" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="356" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="380" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="404" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="428" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="452" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="476" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="500" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="524" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="548" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="572" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="596" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="620" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="644" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="668" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="692" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="716" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="740" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="764" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="788" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="812" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="836" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="860" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="20" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="44" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="68" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="92" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="116" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="140" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="164" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="188" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="212" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="236" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="260" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="284" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="308" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="332" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="356" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="380" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="404" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="428" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="452" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="476" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="500" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="524" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="548" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="572" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="596" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="620" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="644" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="668" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="692" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="716" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="740" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="764" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="788" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="812" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="836" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="860" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/></g>
<text x="20" y="22" font-size="14" font-weight="bold" fill="#b5651d">Working memory (erasable core): 2,048 words, about 4 KB</text>
<text x="20" y="92" font-size="14" font-weight="bold" fill="#2a6db0">Program memory (fixed rope): 36,864 words, about 72 KB</text>
</svg>
<figcaption>One square = 1 KB (1,024 bytes, counting each 16-bit word as two bytes, parity included).</figcaption>
</figure>
```

Now against things you know. The bars use a log scale: each step to the right is ten times bigger.

```{=html}
<figure>
<svg viewBox="0 0 900 300" role="img" aria-labelledby="m-t m-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="m-t">AGC memory compared with everyday data, log scale</title>
<desc id="m-d">Bars on a log scale: one emoji 4 bytes; AGC working memory 4,096 bytes; AGC program memory 73,728 bytes; this page's mission GIF about 2 MB; a phone photo about 3 MB; a phone's 8 GB of working memory.</desc>
<g font-size="13"><line x1="250.0" y1="20" x2="250.0" y2="258" stroke="#eee"/><text x="250.0" y="276" text-anchor="middle" fill="#888" font-size="11">1 B</text><line x1="303.3" y1="20" x2="303.3" y2="258" stroke="#eee"/><line x1="356.7" y1="20" x2="356.7" y2="258" stroke="#eee"/><line x1="410.0" y1="20" x2="410.0" y2="258" stroke="#eee"/><text x="410.0" y="276" text-anchor="middle" fill="#888" font-size="11">1 KB</text><line x1="463.3" y1="20" x2="463.3" y2="258" stroke="#eee"/><line x1="516.7" y1="20" x2="516.7" y2="258" stroke="#eee"/><line x1="570.0" y1="20" x2="570.0" y2="258" stroke="#eee"/><text x="570.0" y="276" text-anchor="middle" fill="#888" font-size="11">1 MB</text><line x1="623.3" y1="20" x2="623.3" y2="258" stroke="#eee"/><line x1="676.7" y1="20" x2="676.7" y2="258" stroke="#eee"/><line x1="730.0" y1="20" x2="730.0" y2="258" stroke="#eee"/><text x="730.0" y="276" text-anchor="middle" fill="#888" font-size="11">1 GB</text><line x1="783.3" y1="20" x2="783.3" y2="258" stroke="#eee"/><g><title>One emoji, as text: 4 bytes</title><rect x="0" y="22" width="900" height="34" fill="transparent"/><text x="240" y="43" text-anchor="end" fill="#222">One emoji, as text</text><rect x="250" y="28" width="32.1" height="20" rx="4" fill="#a9b4c4"/><text x="290.1" y="43" fill="#222">4 bytes</text></g><g><title>AGC working memory: 4,096 bytes</title><rect x="0" y="60" width="900" height="34" fill="transparent"/><text x="240" y="81" text-anchor="end" fill="#222">AGC working memory</text><rect x="250" y="66" width="192.7" height="20" rx="4" fill="#2a6db0"/><text x="450.7" y="81" fill="#222">4 KB</text></g><g><title>AGC program memory: 73,728 bytes</title><rect x="0" y="98" width="900" height="34" fill="transparent"/><text x="240" y="119" text-anchor="end" fill="#222">AGC program memory</text><rect x="250" y="104" width="259.6" height="20" rx="4" fill="#2a6db0"/><text x="517.6" y="119" fill="#222">72 KB</text></g><g><title>The mission GIF on this page: 2,176,513 bytes</title><rect x="0" y="136" width="900" height="34" fill="transparent"/><text x="240" y="157" text-anchor="end" fill="#222">The mission GIF on this page</text><rect x="250" y="142" width="338.0" height="20" rx="4" fill="#a9b4c4"/><text x="596.0" y="157" fill="#222">2.2 MB</text></g><g><title>A phone photo (typical): 3,000,000 bytes</title><rect x="0" y="174" width="900" height="34" fill="transparent"/><text x="240" y="195" text-anchor="end" fill="#222">A phone photo (typical)</text><rect x="250" y="180" width="345.4" height="20" rx="4" fill="#a9b4c4"/><text x="603.4" y="195" fill="#222">about 3 MB</text></g><g><title>A phone’s working memory: 8,589,934,592 bytes</title><rect x="0" y="212" width="900" height="34" fill="transparent"/><text x="240" y="233" text-anchor="end" fill="#222">A phone’s working memory</text><rect x="250" y="218" width="529.8" height="20" rx="4" fill="#a9b4c4"/><text x="787.8" y="233" fill="#222">8 GB</text></g></g>
</svg>
<figcaption>Log scale. Hover a bar for the exact byte count. The emoji is the 4 bytes it takes as text (UTF-8); the phone photo is a typical 12-megapixel JPEG.</figcaption>
</figure>
```

Put plainly:

- The **animated GIF at the top of this page is about 30 times** the size of all the program memory that landed on the Moon.
- **One phone photo is about 40 times** the whole flight program.
- A phone's working memory is about **two million times** the AGC's 4 KB.
- A single emoji, as text, is 4 bytes: the AGC had room for about 18,000 of them. Its programs were small, not *that* small.

Part of how it fit: no operating system as we know it, no files, no text. Numbers were fixed-point fractions with the scale kept in the programmers' heads (see [Mathematics Against the Clock](../math-against-the-clock.md)). Vector math ran through the compact interpreter. And every routine was budgeted for words the way the spacecraft was budgeted for kilograms.

## 7. Listen

- **BBC World Service, *13 Minutes to the Moon*, season 1, episode 5: "The fourth astronaut"** (2019). The story of the Apollo Guidance Computer; Margaret Hamilton is among the people interviewed in the series. <https://www.bbc.com/audio/play/w3csz4dn>
- **Science Friday, "The Women Who Brought Us Apollo 11"** (22 July 2016, about 12 minutes). Ira Flatow talks with Nathalia Holt, author of *Rise of the Rocket Girls*, about the women behind Apollo, including Hamilton and the 1201/1202 alarms. <https://www.sciencefriday.com/segments/the-women-who-brought-us-apollo-11/>

<!-- EDITOR: link check 2026-12-02 (see "Before publishing"):
- BBC: episode 5 title confirmed via podcast listings; bbc.com blocks automated fetches, so the w3csz4dn link is unchecked. No listing confirms Jack Garman in the episode; dropped from the description until heard.
- Science Friday: Hamilton is NOT interviewed (guest is Nathalia Holt), and the page does not tell the daughter/P01 simulator story. Descriptions rewritten to match. For the Lauren/P01 story, cite Hamilton's own account (see 05-when-to-give-up.md sources).
- Radiolab "Mixtapes to the Moon" (24 May 2024) is about cassette tapes and the cassette documentary, not Apollo audio, and does not mention "400,000 people". Left out. If the owner meant another episode, find it. -->

## Glossary

- **AGC**: Apollo Guidance Computer. Two flew on Apollo 11; the one in the command module is often called the CMC, the one in the lunar module the LGC.
- **DSKY**: display and keyboard, the crew's window into the AGC.
- **Pinball**: the program that ran the DSKY: keys, verbs, nouns, displays.
- **Verb / noun**: two-digit codes for an action and the data it acts on.
- **P-number**: a program (major mode), such as P63 for the landing's braking phase. V37 changes it.
- **Rope memory**: woven, read-only program memory. **Core memory**: rewritable working memory.
- **MET**: mission elapsed time, counted from launch.
- **IMU**: inertial measurement unit, the gyro-stabilised platform that knew which way was which.
- **AGS**: Abort Guidance System, the lunar module's separate backup computer.
- **TLI, LOI, TEI**: trans-lunar injection (leave Earth orbit), lunar orbit insertion, trans-Earth injection (leave the Moon).

## Before publishing

- [x] Hardware figures checked: MIT R-700 Vol. III, Table 2-I (p. 27): 15 bits + parity, 36,864 fixed / 2,048 erasable words, 11.7 µs cycle, 70 lb, 55 W; 19 keys in Tomayko p. 53. Note: Tomayko p. 34 gives 70 W, R-700 gives 55 W; we use R-700 and cite it.
- [x] Raytheon built it (Tomayko p. 39); women weavers (Blair-Smith's first-hand annotations); textile and Waltham Watch origin is secondary (Shirriff, citing Fishman and the 1965 film *Computers for Apollo*); "months before a scheduled mission" (Tomayko p. 38). Text reworded to match. Mindell not checked (not online).
- [x] Hamilton: title from her IEEE Software 2018 bio and MIT News (no source dates the Division title to 1969, so the text says "later"); her "began to use the term" (MIT News) vs "would become known years later" (IEEE Software 2018) both quoted; earlier use: Oettinger, CACM Aug 1966; NATO 1968 conference.
- [x] Hamilton's death linked: MIT News, 7 October 2026.
- [x] Mission times in the phase table: every MET (and the Eastern times) checked against the Mission Report's Table 3-I, "Sequence of events", pp. 3-4 to 3-5; all match, undocking 100:12:00 included. Cite: [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=18).
- [x] Where things sat: CM computer in the lower equipment bay and two CM DSKYs (Tomayko pp. 34, 53); LVDC in the Instrument Unit and AGS by TRW (Virtual AGC LVDC and yaAGS pages). "LM computer behind the crew" found in no primary source, so removed from the diagram.
- [ ] LM "navigation every two seconds, autopilot ten times a second": already cited in draft 03; link there.
- [ ] Phone comparisons (12 MP JPEG about 3 MB; 8 GB phone RAM): state as typical figures or pick a named phone.
- [x] BBC w3csz4dn confirmed: *13 Minutes to the Moon* episode 5, "The fourth astronaut", first broadcast 12 June 2019; Garman is not in the episode's credits (archive audio at series level only), so he stays out of the description.
- [ ] Decide what replaces the Radiolab item, if anything.
- [ ] The verb/noun picker: spot-check ten verdicts against the Virtual AGC simulator (yaAGC + DSKY).
- [ ] The GIF: owner check for cheesiness level; the MP4 is a lighter alternative (about 0.4 MB vs 2 MB).

## Sources

- MIT Charles Stark Draper Laboratory, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf) (August 1972), Table 2-I "Computer Characteristics", p. 27.
- James Tomayko, [*Computers in Spaceflight: The NASA Experience*](https://ntrs.nasa.gov/citations/19880069935), NASA CR-182505 (1988), chapter 2. (It gives the cycle time as "11.7 milliseconds": a typo for microseconds.)
- Hugh Blair-Smith, [annotations to Eldon Hall's *Journey to the Moon*](https://www.ibiblio.org/apollo/hrst/HughBlairSmithsAnnotations.html); Ken Shirriff, ["Software woven into wire"](https://www.righto.com/2019/07/software-woven-into-wire-core-rope-and.html) (2019).

- Luminary099 and Comanche055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), and the [Virtual AGC project](https://www.ibiblio.org/apollo/).
- *Apollo 11 Mission Report*, MSC-00171, November 1969 (mission times).
- Companion drafts: [Two Spacecraft, One Program](../article.md), [Mathematics Against the Clock](../math-against-the-clock.md), [Math in Slices](03-math-in-slices.md), [Program Alarm](04-program-alarm.md), [When to Give Up](05-when-to-give-up.md).
- Generated here: `tools/mission_gif.py` (the animation), `tools/verbnoun_data.py` (the verb and noun tables for the picker).
