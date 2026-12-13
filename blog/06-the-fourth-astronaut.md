---
title: "The Fourth Astronaut"
subtitle: "What was this computer, and how did the crew talk to it?"
---

<!--
DRAFT for gitgalaxy.io: series post 01 (Part 1, "The machine"). Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md (trial branch series-frame-trial); this post poses the trust thread.
Outline: blog/outlines/part1-the-machine.md, "Post 1. The Fourth Astronaut" (owner edits of 2026-12-03 applied:
emoji opening, which memory is which, mission animation as MP4).
This post owns: memory sizes and comparisons, where the four computers sat, core rope and its weavers, the DSKY,
Pinball and the verb/noun grammar, the mission animation and phase table, the moved "weight of it" eggs.
Everything else is one line and a link.
Conventions: AGC quotes copied exactly from Virtual AGC b2608ca and linked to their lines; anything not from the code
names its source; "EDITOR" and "OWNER" notes are for us and come out before publishing.
Generated pieces: img/06-mission.mp4 (+ .gif, not used on the page) from tools/mission_gif.py;
img/06-verbnoun.js from tools/verbnoun_data.py.
EDITOR: links to other posts point at the current drafts (file names are the old draft numbers); retarget them when
the series is published. Post 4 links to 15-every-bit-had-a-price.md, post 5 to 16-math-against-the-clock.md,
posts 7 to 9 to 05-when-to-give-up.md.
-->

<p class="track">The machine · 1 of 5</p>

> **Draft.** Program numbers, verb and noun meanings and code quotes come from the two programs that flew on Apollo 11: Comanche 055 in the command module and Luminary 099 in the lunar module (Virtual AGC transcription, commit b2608ca). Hardware figures and mission times name their sources.

Each of Apollo 11's two guidance computers held its programs in 72 KB of memory, woven into wire before launch and impossible to change in flight. That is less than a picture of this rocket emoji takes up on your screen: <img class="emoji-inline" src="img/06-rocket-emoji-noto-3d-512.png" alt="rocket emoji"> Would you go to space armed with less than one emoji's worth of data?[^emoji]

[^emoji]: The crew of Apollo 11 did, if you count the emoji's picture. Typed as text, an emoji is tiny: 4 bytes. The picture a screen draws for it can be far bigger. Google's free Noto Emoji set has a 3D-style rocket; at 512 by 512 pixels, saved as a PNG file, it is 210,440 bytes. All the program memory in each guidance computer was 73,728 bytes. That one picture of a rocket is almost three times the size of the programs that flew Apollo 11's spacecraft to the Moon and back. How big the picture is depends on the emoji set and the size. The 73,728 counts every bit of the AGC's program memory, including a check bit in each word (see the note on the check bit, in section 3). Measurement: we measured the file `3D/png/512/emoji_u1f680.png` (U+1F680, ROCKET) in Google's [noto-emoji repository](https://github.com/googlefonts/noto-emoji/blob/99701e07d3d1fe1bdbcdb14964547f0fd592966f/3D/png/512/emoji_u1f680.png) at commit 99701e0 (26 October 2026): 210,440 bytes, and 210,440 ÷ 73,728 = 2.85. Other versions of the same rocket are smaller. The flat (2D) picture at the same size is 36,067 bytes, about half the program memory. The small rocket built into the Noto Color Emoji font (version 2.047, as installed on Ubuntu 24.04) is 3,273 bytes. (Rocket and smiley pictures: Google's [Noto Emoji](https://github.com/googlefonts/noto-emoji), Apache License 2.0.)

Here is that memory beside a few things you know, drawn to scale. The computers' bars are the two blue slivers at the top.

```{=html}
<figure class="scroll-x">
<svg viewBox="0 0 900 366" role="img" aria-labelledby="m-t m-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="m-t">AGC memory compared with everyday data, drawn to scale</title>
<desc id="m-d">Bars drawn to scale (linear): AGC working memory 4,096 bytes; a short email about 7,900 bytes; AGC program memory 73,728 bytes; one rocket emoji picture 210,440 bytes; this page's mission video 1,147,193 bytes; a typical web page 2,311 KB; a full-size NASA photo from Apollo 11 3,183,792 bytes; a 10-second phone video about 12 to 18 MB.</desc>
<g font-size="13">
<line x1="250.0" y1="20" x2="250.0" y2="322" stroke="#eee"/>
<text x="250.0" y="340" text-anchor="middle" fill="#888" font-size="11">0 MB</text>
<line x1="405.6" y1="20" x2="405.6" y2="322" stroke="#eee"/>
<text x="405.6" y="340" text-anchor="middle" fill="#888" font-size="11">5 MB</text>
<line x1="561.1" y1="20" x2="561.1" y2="322" stroke="#eee"/>
<text x="561.1" y="340" text-anchor="middle" fill="#888" font-size="11">10 MB</text>
<line x1="716.7" y1="20" x2="716.7" y2="322" stroke="#eee"/>
<text x="716.7" y="340" text-anchor="middle" fill="#888" font-size="11">15 MB</text>
<g><title>AGC working memory: 4,096 bytes</title><rect x="0" y="22" width="900" height="34" fill="transparent"/><text x="240" y="43" text-anchor="end" fill="#222">AGC working memory</text><rect x="250" y="28" width="1.5" height="20" rx="2" fill="#2a6db0"/><text x="259.5" y="43" fill="#222" font-weight="bold">4 KB</text></g>
<g><title>A short email, headers and all: 7,914 bytes (median)</title><rect x="0" y="60" width="900" height="34" fill="transparent"/><text x="240" y="81" text-anchor="end" fill="#222">A short email*</text><rect x="250" y="66" width="1.5" height="20" rx="2" fill="#a9b4c4"/><text x="259.5" y="81" fill="#222">8 KB</text></g>
<g><title>AGC program memory: 73,728 bytes</title><rect x="0" y="98" width="900" height="34" fill="transparent"/><text x="240" y="119" text-anchor="end" fill="#222">AGC program memory</text><rect x="250" y="104" width="2.2" height="20" rx="2" fill="#2a6db0"/><text x="260.2" y="119" fill="#222" font-weight="bold">72 KB</text></g>
<g><title>One emoji, as a picture: 210,440 bytes</title><rect x="0" y="136" width="900" height="34" fill="transparent"/><text x="240" y="157" text-anchor="end" fill="#222">One emoji, as a picture*</text><rect x="250" y="142" width="6.2" height="20" rx="2" fill="#e08a3c"/><text x="264.2" y="157" fill="#222">206 KB</text></g>
<g><title>The mission video on this page: 1,147,193 bytes</title><rect x="0" y="174" width="900" height="34" fill="transparent"/><text x="240" y="195" text-anchor="end" fill="#222">The mission video on this page</text><rect x="250" y="180" width="34.0" height="20" rx="2" fill="#a9b4c4"/><text x="292.0" y="195" fill="#222">1.1 MB</text></g>
<g><title>A typical web page: 2,311 KB (median, mobile)</title><rect x="0" y="212" width="900" height="34" fill="transparent"/><text x="240" y="233" text-anchor="end" fill="#222">A typical web page*</text><rect x="250" y="218" width="70.2" height="20" rx="2" fill="#a9b4c4"/><text x="328.2" y="233" fill="#222">2.3 MB</text></g>
<g><title>NASA photo AS11-40-5903, full size: 3,183,792 bytes</title><rect x="0" y="250" width="900" height="34" fill="transparent"/><text x="240" y="271" text-anchor="end" fill="#222">A NASA photo from the Moon*</text><rect x="250" y="256" width="94.5" height="20" rx="2" fill="#a9b4c4"/><text x="352.5" y="271" fill="#222">3.0 MB</text></g>
<g><title>A 10-second iPhone video at 1080p: about 12 to 18 MB</title><rect x="0" y="288" width="900" height="34" fill="transparent"/><text x="240" y="309" text-anchor="end" fill="#222">A 10-second phone video*</text><rect x="250" y="294" width="356.0" height="20" rx="4" fill="#a9b4c4"/><rect x="606.0" y="294" width="178.0" height="20" rx="4" fill="#a9b4c4" opacity="0.45"/><text x="792.1" y="309" fill="#222">12–18 MB</text></g>
</g>
</svg>
<figcaption>Drawn to scale: each gridline is 5 MB. The two blue bars are the AGC; at this scale they are slivers. The orange bar is the emoji picture, not the lunar module. *A short email: the median of 24 recent messages written by people on GCC's public mailing list, measured with every header included (<a href="https://inbox.sourceware.org/gcc/">inbox.sourceware.org/gcc</a>, 10 December 2026; range 4.6 to 12 KB). *The emoji picture is the Noto Emoji 3D rocket, 512 by 512 pixels, PNG (see the note above). *A typical web page: the median mobile page in the <a href="https://almanac.httparchive.org/en/2024/page-weight">HTTP Archive Web Almanac 2024</a>, 2,311 KB. *The NASA photo is Buzz Aldrin on the Moon, AS11-40-5903, the full-size JPEG at <a href="https://images.nasa.gov/details/as11-40-5903">images.nasa.gov</a> (5,189 by 5,067 pixels, 3,183,792 bytes). *A 10-second phone video: Apple gives 70 to 105 MB for one minute at an iPhone's default 1080p setting (<a href="https://support.apple.com/en-us/127765">Apple Support</a>), so 12 to 18 MB for ten seconds; the pale end of the bar is that range.</figcaption>
</figure>
```

Despite its size, this computer was central to the flight, so much so that a BBC radio series later called the Apollo Guidance Computer (AGC) [the fourth astronaut](https://www.bbc.co.uk/programmes/w3csz4dn). Like any crewmate, it had limits. The first stretch of this series is about those limits, and the engineering it took to get past them.

```{=html}
<div class="podcast">
<p class="kicker">Listen</p>
<p class="title">13 Minutes to the Moon, episode 5: "The fourth astronaut"</p>
<p>BBC World Service, first broadcast 12 June 2019, about 48 minutes. The episode about this computer, with Margaret Hamilton among the people interviewed.</p>
<audio controls preload="none" src="https://open.live.bbc.co.uk/mediaselector/6/redir/version/2.0/mediaset/audio-nondrm-download-rss/proto/https/vpid/p07ckchh.mp3">Your browser cannot play this audio. <a href="https://www.bbc.co.uk/programmes/w3csz4dn">Listen on the BBC</a>.</audio>
<p class="listen"><a href="https://www.bbc.co.uk/programmes/w3csz4dn">Listen on BBC Sounds</a> · <a href="https://podcasts.files.bbci.co.uk/w13xttx2.rss">podcast feed</a></p>
</div>
```

### At a glance

| | Apollo Guidance Computer (Block II, as flown on Apollo 11) |
|---|---|
| Programs | Comanche 055 in the command module *Columbia*, Luminary 099 in the lunar module *Eagle* |
| Speed | about 40,000 additions a second (one every 23.4 microseconds), roughly 0.00004 GFLOPS[^flops] |
| Made of | about 2,800 chips, each holding two simple logic gates |
| Size and power | about 32 kg (70 lb), about 55 W[^power] |
| Crew interface | the DSKY ("display and keyboard"): 19 keys, three five-digit number rows, warning lights |

The hardware figures are from MIT's own account, R-700 Vol. III, Table 2-I (p. 27); the 19 keys are from Tomayko (p. 53).

[^power]: R-700 gives 55 W. Tomayko (p. 34) gives 70 W at 28 volts. We use R-700, MIT's own figure.

[^flops]: FLOPS counts floating-point operations a second. Strictly, the AGC scores zero: it had no floating-point hardware, and its programmers placed the binary point in every number by hand ([Every Bit Had a Price](15-every-bit-had-a-price.md)). Counting each 23.4-microsecond addition as one operation gives about 43,000 a second, or 0.000043 billion (GFLOPS). Its vector and matrix maths, run through the interpreter, went far slower than that ([A Computer Inside the Computer](09-computer-inside.md)).

## 1. What it did all day

The AGC sat in the middle of a loop. It read the sensors, did the math, commanded the engines and thrusters, showed the crew what it was doing, and did it all again, on a fixed beat. In powered flight that beat was two seconds long, and [Math Against the Clock](16-math-against-the-clock.md) shows how much work had to fit inside it.

```{=html}
<figure class="scroll-x">
<svg viewBox="0 0 900 430" role="img" aria-labelledby="h-t h-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="h-t">How the AGC worked</title>
<desc id="h-d">Inputs on the left (inertial platform, radars, hand controllers, DSKY keys, radio uplink) feed the AGC in the middle, which holds rope memory, core memory, a scheduler and an interpreter. Outputs on the right: engine commands, thruster firings, DSKY displays, telemetry.</desc>
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>

<g font-size="13" fill="#222">
<text x="20" y="28" font-weight="bold" font-size="15">What it sensed</text>
<g fill="#eef3fa" stroke="#7d9cc4">
<rect x="20" y="42" width="210" height="52" rx="6"/><rect x="20" y="104" width="210" height="52" rx="6"/><rect x="20" y="166" width="210" height="52" rx="6"/><rect x="20" y="228" width="210" height="52" rx="6"/><rect x="20" y="290" width="210" height="52" rx="6"/>
</g>
<text x="30" y="60">Inertial platform (IMU)</text><text x="30" y="75" font-size="11" fill="#555">which way am I pointing? how</text><text x="30" y="88" font-size="11" fill="#555">am I moving?</text>
<text x="30" y="122">Radars, sextant, telescope</text><text x="30" y="137" font-size="11" fill="#555">how high? how fast? where are</text><text x="30" y="150" font-size="11" fill="#555">the stars?</text>
<text x="30" y="184">Hand controllers, switches</text><text x="30" y="199" font-size="11" fill="#555">what the pilot wants</text>
<text x="30" y="246">DSKY keys</text><text x="30" y="261" font-size="11" fill="#555">VERB, NOUN, digits, ENTR, PRO</text>
<text x="30" y="308">Radio uplink</text><text x="30" y="323" font-size="11" fill="#555">Houston's updates to position</text><text x="30" y="336" font-size="11" fill="#555">and time</text>
<rect x="290" y="42" width="320" height="300" rx="10" fill="#fff8e6" stroke="#b07a10" stroke-width="2"/>
<text x="450" y="66" text-anchor="middle" font-weight="bold" font-size="16">The AGC</text>
<g fill="#fff" stroke="#c9a24a"><rect x="302" y="80" width="152" height="67" rx="5"/><rect x="456" y="80" width="152" height="67" rx="5"/><rect x="302" y="162" width="152" height="67" rx="5"/><rect x="456" y="162" width="152" height="67" rx="5"/><rect x="302" y="244" width="306" height="67" rx="5"/></g>
<text x="312" y="98" font-weight="bold">Rope memory</text><text x="312" y="113" font-size="11">72 KB, the programs;</text><text x="312" y="126" font-size="11">woven, can't change</text>
<text x="466" y="98" font-weight="bold">Core memory</text><text x="466" y="113" font-size="11">4 KB, working</text><text x="466" y="126" font-size="11">numbers; survives</text><text x="466" y="139" font-size="11">power loss</text>
<text x="312" y="180" font-weight="bold">Executive</text><text x="312" y="195" font-size="11">runs jobs by priority;</text><text x="312" y="208" font-size="11">8 job slots in the LM</text>
<text x="466" y="180" font-weight="bold">Waitlist</text><text x="466" y="195" font-size="11">short tasks due at a</text><text x="466" y="208" font-size="11">set time (an alarm</text><text x="466" y="221" font-size="11">clock)</text>
<text x="312" y="262" font-weight="bold">Interpreter</text><text x="312" y="277" font-size="11">a slower "virtual machine" for vector and</text><text x="312" y="290" font-size="11">matrix math, so navigation code fits in less</text><text x="312" y="303" font-size="11">rope</text>
<text x="670" y="28" font-weight="bold" font-size="15">What it did</text>
<g fill="#eef7f0" stroke="#7db08c">
<rect x="670" y="42" width="210" height="52" rx="6"/><rect x="670" y="104" width="210" height="52" rx="6"/><rect x="670" y="166" width="210" height="52" rx="6"/><rect x="670" y="228" width="210" height="52" rx="6"/><rect x="670" y="290" width="210" height="52" rx="6"/>
</g>
<text x="680" y="60">Main engine</text><text x="680" y="75" font-size="11" fill="#555">on, off, throttle, steering</text>
<text x="680" y="122">Thrusters (RCS)</text><text x="680" y="137" font-size="11" fill="#555">small jets that turn the craft</text>
<text x="680" y="184">DSKY display</text><text x="680" y="199" font-size="11" fill="#555">numbers, warning lights</text>
<text x="680" y="246">Needles and gauges</text><text x="680" y="261" font-size="11" fill="#555">attitude errors, altitude, speed</text>
<text x="680" y="308">Telemetry downlink</text><text x="680" y="323" font-size="11" fill="#555">Houston sees what it sees</text>
</g>
<g stroke="#555" stroke-width="1.5" marker-end="url(#ar)"><line x1="232" y1="68" x2="288" y2="120"/><line x1="232" y1="130" x2="288" y2="150"/><line x1="232" y1="192" x2="288" y2="180"/><line x1="232" y1="254" x2="288" y2="210"/><line x1="232" y1="316" x2="288" y2="240"/><line x1="612" y1="120" x2="668" y2="68"/><line x1="612" y1="150" x2="668" y2="130"/><line x1="612" y1="180" x2="668" y2="192"/><line x1="612" y1="210" x2="668" y2="254"/><line x1="612" y1="240" x2="668" y2="316"/></g>
<text x="450" y="388" text-anchor="middle" font-size="13" fill="#444">Interrupts break in when something can't wait: a timer, a key press, a radar reading, a downlink word.</text>
<text x="450" y="410" text-anchor="middle" font-size="13" fill="#444">After a restart, protected jobs picked up again from their last saved restart point.</text>
</svg>
<figcaption>The AGC's loop. <a href="16-math-against-the-clock.md">Math Against the Clock</a> shows the Executive and Waitlist at work in a live emulator.</figcaption>
</figure>
```

## 2. What the AGC did across different flight stages

The cartoon below is the whole flight. It is not to scale. I challenged myself to make it smaller than the Apollo 11 memory footprint; I failed. This lame video is about fifteen times the size of the Moon landing software.

```{=html}
<figure class="scroll-x">
<video src="img/06-mission.mp4" controls muted loop playsinline preload="metadata" width="960" height="600" style="width:100%;height:auto" aria-label="Cartoon of the Apollo 11 mission: launch, Earth orbit, coast to the Moon, lunar orbit, undocking, powered descent with program alarms, landing, liftoff, rendezvous, the trip home and splashdown. A panel under each scene shows the mission time and what the command module and lunar module computers were running."></video>
<figcaption>Apollo 11, launch to splashdown, with the program each computer was running (about one minute, no sound). The command module computer is blue, the lunar module computer orange. Not to scale.</figcaption>
</figure>
```

Times are mission elapsed time (MET), counted from launch, and US Eastern time, all from NASA's [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=18).[^times]

[^times]: Mission times are from the Mission Report's Table 3-I, counted from range zero, 13:32:00 GMT on 16 July 1969. Eastern time (EDT in July 1969) is that clock minus four hours. Burn sizes are from its Table 7-III and section 7.4.9.

**1. Launch: MET 000:00:00, Wednesday 16 July, 9:32 AM.** The command module computer runs P11, which watches the climb to Earth orbit. The Saturn V's own computer flies the rocket. The lunar module is switched off, folded inside its adapter.

**2. The push toward the Moon: MET 002:44:16, 12:16 PM.** The Saturn fires the burn; the AGC monitors. While the spacecraft coasted with the Saturn's third stage still attached, the command module computer's code let the crew steer the rocket by hand, half a degree a second; we found no record that the Apollo 11 crew used it.

<details class="curious">
<summary>For the curious: steering a Saturn by hand</summary>

**1. How would the crew ask?** With an extended verb. In the command module, verb 46 is "ESTABLISH G+C CONTROL" (Comanche 055's verb list, [ASSEMBLY_AND_OPERATION_INFORMATION.agc:202](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L202)). With the right settings it could hand the Saturn rocket's steering to the crew.

**2. What does the code say?** This is the comment in Comanche 055's P11 file.

```
#	DURING THE COASTING PHASE OF SIVB ATTACHED, THE
#	ASTRONAUT MAY REQUEST SATURN TAKEOVER THROUGH
#	EXTENDED VERB 46 (BITS 13,14 OF DAPDATR1 SET ).
#	THE CMC REGARDS RHC COMMANDS AS BODY-AXES RATE
#	COMMANDS AND IT TRANSMITS THESE TO SATURN AS DC
#	VOLTAGES.  THE VALUE OF THE CONSTANT RATE COMMAND
#	IS 0.5 DEG/SEC.  AN ABSENCE OF RHC ACTIVITY RE-
#	SULTS IN A ZERO RATE COMMAND.
```

<small>[P11.agc:795-803](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L795-L803) (Comanche 055; a transcriber's page mark is left out)</small>

**3. What does the code do when the crew keys V46?** It sets one output bit and starts a clock. It turns on bit 9 of output channel 12 (the comment, split over three lines, reads SIVB TAKEOVER ENABLE), and sets timer 5 to call `SATSTICK` in 100 ms:

```
                CAF     BIT9            # SIVB
                EXTEND                  # TAKEOVER
                WOR     CHAN12          # ENABLE
                EXTEND                  # SET UP T5 CYCLE
                DCA     2SATSTCK
                DXCH    T5LOC
                CAF     100MST5         # IN 100 MSECS
                TS      TIME5
                TCF     RESUME          # END OF SATURN STICK INITIALIZATION
```

<small>[P11.agc:890-898](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L890-L898) (Comanche 055)</small>

**4. What runs every 100 ms?** `SATSTICK` re-arms its own timer, reads the hand controller's six direction bits from input channel 31 (`STIKBITS`, octal 77, masks them), and turns each axis into an index: 0 no rotation, 1 plus, 2 minus. Each index picks one word from `SATRATE`, a small table loaded before flight (the erasable list marks it "PL", which "MEANS THAT THE CONTENTS ARE PAD LOADED"). `NEEDLER` then sends the three rates out to the Saturn and to the crew's attitude needles.

```
                INDEX   RMANNDX         # SET SATURN RATES
                CA      SATRATE
                TS      AK              #       ROLL
                INDEX   PMANNDX
                CA      SATRATE
                TS      AK1             #       PITCH
                INDEX   YMANNDX
                CA      SATRATE
                TS      AK2             #       YAW
                
                TC      IBNKCALL        # FOR SATURN INTERFACE AND FDAI DISPLAY
                CADR    NEEDLER 
                TCF     RESUME          # END OF SATURN STICK CONTROL
```

<small>[P11.agc:917-929](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L917-L929); the index values are documented in the autopilot, [RCS-CSM_DIGITAL_AUTOPILOT.agc:764-766](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/RCS-CSM_DIGITAL_AUTOPILOT.agc#L764-L766); "PL" in [ERASABLE_ASSIGNMENTS.agc:95](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L95)</small>

**5. Why is 100 ms written as 16374?** Timer 5 counts up and calls its routine when it overflows past 16,383. Loading `100MST5`, decimal 16374 ([P11.agc:932](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P11.agc#L932)), leaves 16,384 − 16,374 = 10 counts. The autopilot loads the same value, octal 37766 = 16,374, with the comment "IN 100 MS VIA T5RUPT" ([RCS-CSM_DIGITAL_AUTOPILOT.agc:88-89](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/RCS-CSM_DIGITAL_AUTOPILOT.agc#L88-L89)), so one count is 10 ms: the stick was read ten times a second.

**6. What does that mean in plain words?** While the third stage coasts, the pilot's hand controller steers it at half a degree a second, and letting go of the controller stops the turn.

</details>

**3. Coasting out: days 1 to 3.** The command module computer takes star sightings, realigns its platform and steers one course correction with the service engine, 20.9 ft/s at MET 026:44:58. The other planned corrections were not needed. The lunar module stays off. Standing by all along is P37, the command module's way home from anywhere on the trip; its header reads `P37, RETURN TO EARTH` ([P37,P70.agc:50](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P37,P70.agc#L50)).[^p37] No abort was needed.

[^p37]: The program numbers: star sightings are P23, platform alignment P52, and the service engine burn P40. P37 handed its answer to the big engine's program, P40, or the thrusters' program, P41. Houston called P37 "a Return-to-Earth program in the computer for use in an abort situation" and kept sending it fresh numbers. On day 2 Collins briefly called it up ([Apollo Flight Journal, day 1](https://apollojournals.org/afj/ap11fj/04nav-housekeep.html); [day 2](https://apollojournals.org/afj/ap11fj/06day2-tv.html)).

**4. Into lunar orbit: MET 075:49:50, Saturday 19 July, 1:21 PM.** Behind the Moon, out of radio contact with Earth, the command module computer runs P40 for the service engine burn.

**5. Undocking: MET 100:12:00, Sunday 20 July, 1:44 PM.** The command module tracks (P20, P22). The lunar module wakes up and P52 aligns its platform. At MET 101:36:14, about an hour and a half later, its P40 fires the descent engine for the burn that lowers its orbit toward the landing site.

**6. Powered descent: MET 102:33:05, 4:05 PM.** The lunar module runs P63 (braking), P64 (approach) and P66 (rate of descent), with program alarms 1202 and 1201 on the way down. The story of those alarms is [Program Alarm](04-program-alarm.md). The landing radar measures the real height above the surface, and the computer blends the radar's readings into its own estimate.

**7. Landing: MET 102:45:40, 4:17 PM.** Collins, alone in orbit, is on radio relay. On the next pass, his computer starts searching for *Eagle* through the sextant (P22). In the lunar module, a whole program exists for this one event: `P68: LANDING CONFIRMATION` ([THE_LUNAR_LANDING.agc:283](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L283)).

P68 flashes V06 N43 (a verb and a noun: the code is explained under *Talking to it*, below), showing latitude, longitude and altitude, with the comment `ASTRONAUT: NOW LOOK WHERE YOU ENDED UP` ([THE_LUNAR_LANDING.agc:323](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L323)). Comments like this were written for the colleague at the next desk.

<details class="curious">
<summary>For the curious: what the computer did at touchdown</summary>

**1. What does P68 record?** P68 sets a flag that says "we are on the surface" (SURFFLAG) and clears another, LETABORT, whose story is [The Only Way Home](13-the-only-way-home.md) ([THE_LUNAR_LANDING.agc:303-305](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L303-L305)).

**2. What does it keep for the trip home?** It works out where they landed and stores that position for the trip home.[^rls]

**3. Who reads the flag afterwards?** From then on, other parts of the program check SURFFLAG. The navigation routine, for one, checks it before working out how much fuel the engine has burned. Are we on the surface? If so, skip the fuel sums.

```
MASSMON		CS	FLAGWRD8	# ARE WE ON THE SURFACE?
		MASK	SURFFBIT
		EXTEND
		BZF	MOONSPOT	# YES:  BYPASS MASS MESS
```

<small>[SERVICER.agc:208-211](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L208-L211) (Luminary 099)</small>

On the Moon no engine is burning and there is nothing to count, so the routine skips what its authors called the "MASS MESS".

</details>

[^rls]: The line is `SETPD VLOAD # COMPUTE RLS AND STORE IT AWAY` ([THE_LUNAR_LANDING.agc:314](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L314)); RLS is the landing site's position.

<!-- EDITOR: the "best part of reading the source" line was added in the 2026-12-03 review pass for a first-person voice; owner to keep, change or cut. -->

**8. Liftoff from the Moon: MET 124:22:00, Monday 21 July, 1:54 PM,** after 21 hours 36 minutes on the surface. The lunar module runs P12, powered ascent, on its one ascent engine. The command module tracks it. *Columbia*'s computer worked out *Eagle*'s burns so Collins could check them, and it carried programs to go and fetch *Eagle* had it not reached a proper orbit.[^rendezvous]

[^rendezvous]: The command module tracks with P20. Its rendezvous programs came in two versions. P32 to P35 are for when it is the active vehicle, chasing the other craft; these were how *Columbia* could go and fetch *Eagle*. P72 to P75 are for when it is the passive one, working out *Eagle*'s burns ([P34-P35,_P74-P75.agc:127-131](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P34-P35,_P74-P75.agc#L127-L131)).

**9. Rendezvous and docking: MET 128:03:00, 5:35 PM.** The lunar module's radar (P20) and its rendezvous burns (P32 to P35) bring it back to *Columbia*, which tracks it (P20).

**10. Heading home: MET 135:23:42, Tuesday 22 July, 12:55 AM.** The command module's P40 runs the service engine burn behind the Moon. The lunar module's ascent stage is left behind in lunar orbit.

**11. Coasting home: days 6 to 8.** Star sightings (P23), platform alignment (P52) and one small course correction, made with the thrusters (P41): 4.8 ft/s at MET 150:29:57, the only one needed on the way home.

**12. Entry and splashdown: MET 195:03:06 to 195:18:35, Thursday 24 July, 12:35 to 12:50 PM.** The command module runs entry guidance, P61 to P67.[^entry] The last of them, P67, stops steering when the spacecraft has slowed to 1,000 feet per second, then hands back to the idle program.

[^entry]: The command module's P63 and P64 are entry programs; in the lunar module the same numbers are the landing's braking and approach phases. Until it stops steering, P67 keeps track of the range left to the splash point ([P61-P67.agc:63](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P61-P67.agc#L63)) and picks how to fly the entry from the spacecraft's speed ([lines 358-362](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/P61-P67.agc#L358-L362)).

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

For eight days the computer had timed and steered the spacecraft's own engine burns, flown most of the descent and steered the re-entry.

## 3. A program 28% the size of this <img class="emoji-inline" src="img/06-smiley-emoji-noto-3d-512.png" alt="grinning smiley emoji">

In July 1969 three people rode to the Moon with two copies of the same small computer, one in each spacecraft.

By today's standards, its program is tiny.[^smiley] Memory is counted in bytes: one byte holds one typed letter, digit or punctuation mark (A to Z, 0 to 9, a comma). A kilobyte (KB) is 1,024 bytes, about half a page of text. So the computer's whole program memory held about as much as 36 pages of typing, and its working memory about two.

[^smiley]: The smiley is Noto Emoji's 3D grinning face (U+1F600), file `3D/png/512/emoji_u1f600.png` in Google's [noto-emoji repository](https://github.com/googlefonts/noto-emoji/blob/99701e07d3d1fe1bdbcdb14964547f0fd592966f/3D/png/512/emoji_u1f600.png) at commit 99701e0, 512 by 512 pixels: 262,795 bytes, and 73,728 ÷ 262,795 = 0.28. The rocket picture at the top of this post is about three times the AGC's program memory. Typed as text, though, an emoji is 4 bytes, and the program memory had room for about 18,000 of them.

Each copy had two kinds of memory:

- **Program memory: about 72 KB.** 36,864 words of *core rope*, woven by hand and read-only. The programs, with their tables and constants, were built into the wire, and nothing in flight could change them.
- **Working memory: about 4 KB.** 2,048 words of rewritable *magnetic core*, for the numbers the computer was working on: where the spacecraft was, how fast it was going, when the next engine burn was due.

Each square below is one kilobyte: the four orange squares are the working memory, the 72 blue squares the program memory.

```{=html}
<figure class="scroll-x">
<svg viewBox="0 0 900 190" role="img" aria-labelledby="k-t k-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="k-t">The AGC's memory in kilobytes</title>
<desc id="k-d">Four squares for 4 KB of erasable working memory, and seventy-two squares for 72 KB of fixed rope memory.</desc>
<g><rect x="20" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="44" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="68" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="92" y="32" width="20" height="20" rx="3" fill="#e08a3c"/><rect x="20" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="44" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="68" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="92" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="116" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="140" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="164" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="188" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="212" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="236" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="260" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="284" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="308" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="332" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="356" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="380" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="404" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="428" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="452" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="476" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="500" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="524" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="548" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="572" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="596" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="620" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="644" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="668" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="692" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="716" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="740" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="764" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="788" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="812" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="836" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="860" y="102" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="20" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="44" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="68" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="92" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="116" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="140" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="164" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="188" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="212" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="236" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="260" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="284" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="308" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="332" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="356" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="380" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="404" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="428" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="452" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="476" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="500" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="524" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="548" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="572" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="596" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="620" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="644" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="668" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="692" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="716" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="740" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="764" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="788" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="812" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="836" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/><rect x="860" y="126" width="20" height="20" rx="3" fill="#4a8fd4"/></g>
<text x="20" y="22" font-size="14" font-weight="bold" fill="#b5651d">Working memory (erasable core): 2,048 words, about 4 KB</text>
<text x="20" y="92" font-size="14" font-weight="bold" fill="#2a6db0">Program memory (fixed rope): 36,864 words, about 72 KB</text>
</svg>
<figcaption>One square = 1 KB (1,024 bytes, counting each 16-bit word as two bytes, parity included). Here orange and blue mark the two kinds of memory, not the two spacecraft.</figcaption>
</figure>
```

Computers do not really store letters, though; they store *bits*, each a 0 or a 1. Eight bits make a byte. The AGC worked in *words* of 16 bits, two bytes each. One bit in every word was a check bit, so programmers speak of a 15-bit word.[^parity] The drawing below shows the three side by side.

```{=html}
<figure class="scroll-x">
<svg viewBox="0 0 900 300" role="img" aria-labelledby="b-t b-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
<title id="b-t">A bit, a byte and an AGC word</title>
<desc id="b-d">One bit is a single 0 or 1. A byte is eight bits; the letter A is 01000001. An AGC word is sixteen bits: fifteen data bits, the first of which is the sign, and one parity check bit. The example word is octal 37766, decimal 16,374.</desc>
<g font-size="14" fill="#222">
<text x="20" y="24" font-weight="bold">A bit</text>
<rect x="20" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="35.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text>
<text x="70" y="56" fill="#555">one 0 or 1</text>
<text x="220" y="24" font-weight="bold">A byte = 8 bits</text>
<rect x="220" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="235.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="254" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="269.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="288" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="303.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="322" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="337.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="356" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="371.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="390" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="405.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="424" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="439.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="458" y="34" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="473.0" y="57" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text>
<text x="500" y="56" fill="#555">the letter A, as a computer today stores it</text>
<text x="20" y="116" font-weight="bold">An AGC word = 16 bits: 15 data bits + 1 check bit</text>
<rect x="20" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#b5651d" stroke-width="2.5"/><text x="35.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text>
<rect x="54" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="69.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="88" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="103.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="122" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="137.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="156" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="171.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="190" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="205.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="224" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="239.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="258" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="273.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="292" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="307.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="326" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="341.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="360" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="375.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="394" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="409.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text><rect x="428" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="443.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="462" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="477.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">1</text><rect x="496" y="128" width="30" height="34" rx="3" fill="#eef3fa" stroke="#556"/><text x="511.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">0</text>
<rect x="544" y="128" width="30" height="34" rx="3" fill="#f3e3b4" stroke="#556"/><text x="559.0" y="151" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="16" fill="#222">P</text>
<text x="35" y="184" text-anchor="middle" font-size="12" fill="#b5651d">sign</text>
<text x="292" y="184" text-anchor="middle" font-size="12" fill="#2a6db0">14 bits of number</text>
<text x="559" y="184" text-anchor="middle" font-size="12" fill="#7a5a10">parity</text>
<path d="M22,196 v6 h96 v-6" fill="none" stroke="#888"/><text x="70" y="220" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="15" fill="#444">3</text>
<path d="M124,196 v6 h96 v-6" fill="none" stroke="#888"/><text x="172" y="220" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="15" fill="#444">7</text>
<path d="M226,196 v6 h96 v-6" fill="none" stroke="#888"/><text x="274" y="220" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="15" fill="#444">7</text>
<path d="M328,196 v6 h96 v-6" fill="none" stroke="#888"/><text x="376" y="220" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="15" fill="#444">6</text>
<path d="M430,196 v6 h96 v-6" fill="none" stroke="#888"/><text x="478" y="220" text-anchor="middle" font-family="DejaVu Sans Mono,Menlo,monospace" font-size="15" fill="#444">6</text>
<text x="20" y="252" fill="#444">Read in threes, the 15 data bits are the octal number 37766, which is 16,374 in decimal: the value the</text>
<text x="20" y="272" fill="#444">Saturn-steering code above loads into its 100 ms timer. The check bit is not part of the number.</text>
</g>
</svg>
<figcaption>A bit, a byte and an AGC word. Programmers wrote AGC words in octal (base 8), because each octal digit stands for exactly three bits. The parity bit is shown as P: the hardware set it from the other fifteen, to catch a bit flipped by mistake.</figcaption>
</figure>
```

[^parity]: The check bit is a parity bit, which catches a bit flipped by mistake. The 72 KB and the 4 KB here count all 16 bits. The data bits alone come to 69,120 bytes of program memory (36,864 × 15 ÷ 8).

Fitting a Moon landing into that little took real engineering. Four tricks did most of the work, and the next four posts take one each: a compact made-up language for vector math ([A Computer Inside the Computer](09-computer-inside.md)), jobs taking turns in the same words of working memory ([Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md)), fractions with the binary point placed by hand ([Every Bit Had a Price](15-every-bit-had-a-price.md)), and a clock on every step ([Math Against the Clock](16-math-against-the-clock.md)).

## 4. Talking to it: Pinball, verbs and nouns

The crew talked to the AGC through the DSKY, and the program behind the DSKY was called, in the source itself, "PINBALL GAME BUTTONS AND LIGHTS" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:46](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L46)). The name was a programmers' joke about a box of buttons and blinking lights. Pinball and its noun table make up about one line in every thirteen of the whole program.[^pinball]

[^pinball]: The Pinball file is the second-largest of Luminary 099's 89 source files. It has 2,460 lines of code, not counting blank lines and comments, plus a noun table of 589 more.

Every command was a two-word sentence: a **verb** (what to do) and a **noun** (what to do it to). Each is a two-digit number. To watch the slant range to the landing site, the crew keyed:

<p class="keys"><kbd>VERB</kbd> <kbd>1</kbd> <kbd>6</kbd> <kbd>NOUN</kbd> <kbd>6</kbd> <kbd>8</kbd> <kbd>ENTR</kbd></p>

Verb 16 is "monitor decimal", which updates the display about once a second. Noun 68 is "slant range to landing site", shown with time to go in the braking phase and the difference between the radar's altitude and the computer's. [Program Alarm](04-program-alarm.md) tells what that display meant on the way down.

The computer used the same grammar to talk back. When it needed the crew, it **flashed** a verb and noun: verb 50, "PLEASE PERFORM", or verb 99, "PLEASE ENABLE ENGINE" (Luminary 099's verb list, [ASSEMBLY_AND_OPERATION_INFORMATION.agc, lines 228](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L228) and [278](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L278)).

A real exchange comes just before an engine burn. Five seconds before ignition, the computer flashes V99. Its comment says so: `DISPLAY; IT IS INITIATED AT TIG-5 SEC.` ([BURN, BABY, BURN:782-783](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L782-L783)). If the crew presses PRO (proceed), the code records that the astronaut has agreed and goes on to ignite the engine ([lines 823-826](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L823-L826)). Keying V34, "terminate", would have ended the program instead.

The programmers knew how this sounded. Above Pinball's code they left a line of Shakespeare about men who "USUALLY TALK OF A NOUN AND A VERB" ([PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:226-232](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L226-L232)), and [The People in the Code](10-the-people-in-the-code.md) prints it whole.

<details class="curious">
<summary>For the curious: reading V16 N68, and a DSKY to try</summary>

Take the landing display the crew keyed, VERB 1 6 NOUN 6 8 ENTR, and read it one digit at a time. The landing code gets that display ready itself: `STOVL DELTAH # INITIALIZE DELTAH FOR V16N68 DISPLAY` ([THE_LUNAR_LANDING.agc:111](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L111)).

**1. What does the 1 in V16 say?** The first digit picks the verb's family. Verbs 01 to 06 display a value once. Verbs 11 to 16 do the same thing but keep the display refreshed, about once a second, so a 1 in front means "monitor". The 20s load new values, the 30s control the computer, and 40 to 99 start whole routines.

**2. What does the 6 say?** The second digit often says how many of the noun's components (numbers) to show. A 1, 2 or 3 shows that one component, in octal; a 6 shows all of them, in decimal. So V16 means "monitor every component, in decimal".

**3. Why does noun 68 show three different things?** Nouns 40 to 99 are "mixed" nouns: up to three different quantities shown together. Noun 68's three rows are the slant range, the time to go in the braking phase, and the difference between the radar's altitude and the computer's. Pinball finds each row's address, scale and display format in four small tables in its noun-table file, so adding a display meant adding table words, not code.

**4. How does a stored number become digits?** For the slant range, the noun list says one count is 2<sup>-4</sup> m, a sixteenth of a metre ([ASSEMBLY_AND_OPERATION_INFORMATION.agc:858-861](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L858-L861)). Ten nautical miles is 18,520 m, so the computer holds 18,520 × 16 = 296,320 counts across two 14-bit words. Pinball scales that back to nautical miles and lights R1 with +00100; the DSKY has no decimal point, and the format XXXX.X tells the crew to read it as 10.0.

**5. Try your own pair.** The lists below are the 78 verbs and 84 nouns in use, read straight from Luminary 099's verb and noun list; the table after the DSKY lists the verb families. Ask for a pair Pinball refuses, such as V05 N68 (an octal display of a decimal-only noun), and it lights OPR ERR.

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
<div id="vn-out" style="margin-top:12px;padding:10px 12px;border-left:4px solid #b07a10;background:rgba(176,122,16,.12);color:inherit;font-size:15px"></div>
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
    else { msg='Load: the verb and noun numbers flash and the crew types '+(n.octal_only?'octal digits':'+ or − then decimal digits')+' into '+idx.map(function(i){return 'R'+(i+1)+' (<b>'+c[i]+'</b>)'}).join(', ')+', each followed by ENTR.'; idx.forEach(function(i){regs[i]=n.octal_only?' _____':'+_____'}); }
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
}
$('vn-vsel').onchange=show; $('vn-nsel').onchange=show;
Array.prototype.forEach.call(document.querySelectorAll('#vn button[data-p]'),function(b){b.onclick=function(){var p=b.dataset.p.split(',');$('vn-vsel').value=p[0];if(+p[1])$('vn-nsel').value=p[1];show()}});
$('vn-vsel').value=16; $('vn-nsel').value=68; show();
})();
</script>
```

Reference: the verb families.

| Verbs | Family | What it does with the noun |
|---|---|---|
| 01 to 05 | display octal | show 1, 2 or 3 of the noun's components, once, in octal |
| 06 | display decimal | show all of the noun's components, once, in decimal |
| 11 to 16 | monitor | the same, refreshed about once a second |
| 21 to 25 | load | the crew types new values into the noun's components |
| 30 to 37 | control | no noun: test lights (35), fresh start (36), change program (37) |
| 40 to 99 | extended | start a routine (align, radar, update, engine fail, "please perform"); the routine puts up its own display |

</details>

## 5. Four computers on one rocket

Apollo 11 actually flew four digital computers.[^where]

```{=html}
<figure class="scroll-x">
<svg viewBox="0 0 950 430" role="img" aria-labelledby="w-t w-d" style="width:100%;height:auto;font-family:Georgia,serif;background:#fff">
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
<text x="338" y="58">computer in the lower equipment bay; two DSKYs (main panel and lower bay);</text>
<text x="338" y="74">sextant and telescope for star sightings; inertial platform (IMU)</text>
<line x1="252" y1="100" x2="330" y2="110" stroke="#777"/>
<text x="338" y="114" fill="#555">Service module: the big engine (SPS), fuel, oxygen, power. No computer.</text>
<line x1="236" y1="178" x2="330" y2="170" stroke="#b07a10"/>
<text x="338" y="160" font-weight="bold" fill="#b07a10">Lunar module Eagle (folded inside its adapter): AGC no. 2 (Luminary 099)</text>
<text x="338" y="178">one computer; one DSKY between the two crewmen; inertial platform;</text>
<text x="338" y="194">landing radar and rendezvous radar</text>
<text x="338" y="214" font-weight="bold" fill="#7a4a9a">+ Abort Guidance System (AGS), built by TRW:</text>
<text x="338" y="230" font-weight="bold" fill="#7a4a9a">a separate, smaller backup computer</text>
<text x="338" y="246">with its own sensors, able to fly Eagle back to orbit if the main computer failed</text>
<line x1="266" y1="225" x2="330" y2="286" stroke="#2f7d4a"/>
<text x="338" y="288" font-weight="bold" fill="#2f7d4a">Instrument unit: the Saturn V's own computer (LVDC, built by IBM)</text>
<text x="338" y="306">flew the rocket from launch to the push toward the Moon; the AGC watched</text>
</g>
<text x="20" y="420" font-size="12" fill="#777">Schematic, not to scale. In flight the lunar module was pulled out and docked nose to nose with the command module.</text>
</svg>
<figcaption>Where the four computers sat.</figcaption>
</figure>
```

[^where]: In the command module, the AGC sat in the lower equipment bay, near the navigator's station; one DSKY was on the main control panel and a second in the lower bay (Tomayko, pp. 34 and 53). The Saturn V's computer sat in the ring on top of the rocket stages. In the lunar module, the crew could check the backup computer against the main one.

The two AGCs were the same machine with different programs. How alike those two programs are is a story of its own ([Two Spacecraft, One Program](11-two-spacecraft-one-program.md)).

The AGC was the brain of a larger system, the primary guidance, navigation and control system. Houston also tracked the spacecraft by radio and sent fresh positions up to the AGC, so the computer was never the only judge of where the spacecraft was.

## 6. Programs you could hold: core rope

The programs lived in **core rope memory**. Each bit was decided by a wire: thread a sense wire *through* a small magnetic ring and that bit reads 1; route it *around* the ring and it reads 0. Many wires passed each ring, so one ring held bits of many different words.

```{=html}
<figure class="scroll-x">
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

Ropes were woven by hand at Raytheon, mostly by women. Hugh Blair-Smith, who was there, remembered "white-haired ladies with gentle voices and an infinitely patient dexterity". Many had come from the local textile industry and the Waltham Watch Company (Ken Shirriff's history). A machine showed each weaver which ring to thread next.

Software "had to be delivered months before a scheduled mission so that the rope could be properly manufactured and tested" (Tomayko, p. 38). Nothing in flight, not even a power cut, could corrupt the programs. The printout of the lunar module program that we read today is stamped with the day it was assembled, 14 July 1969, two days before launch.[^stamp] The rope itself had been woven long before.

[^stamp]: The date is written on the printed listing; Virtual AGC records it in a note at the top of each file.

Working memory was ordinary magnetic core, rings that could be flipped either way and that kept their state with the power off.

## 7. Who built it

The computers were designed at the MIT Instrumentation Laboratory and built by Raytheon (Tomayko, p. 39). They were among the first computers built from integrated circuits, at a time when such chips were still new.[^chips]

[^chips]: The logic used one kind of chip over and over, about 2,800 of them. Each was a sliver of silicon holding two three-input NOR gates, sealed in a flat package with ten leads (R-700 Vol. III, pp. 12-13 and Table 2-I).

The programs were written at MIT. Margaret Hamilton led the lab's onboard flight software, later as director of its Software Engineering Division. In her words, she "began to use the term 'software engineering' to distinguish it from hardware and other kinds of engineering" ([MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007)). She died on 30 September 2026, at 90 ([MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007); [AP](https://www.ksat.com/tech/2026/10/08/margaret-hamilton-who-led-a-software-team-for-nasas-apollo-program-dies-at-90/)).

<!-- METHODS PAGE (moved out of the text, per the outline): the phrase "software engineering" was also in use
elsewhere by 1966 (Oettinger, president's letter, CACM vol. 9 no. 8, Aug 1966; ACM DL id 3291288) and named NATO's
1968 conference; Hamilton herself wrote that the work "would become known years later as 'software engineering'"
(IEEE Software, 2018: https://wehackthemoon.com/sites/default/files/2019-07/what-the-errors-tell-us-3%20%281%29.pdf p. 1).
Restore it here as a footnote if the owner wants it in the post. -->

---

**Next:** [A Computer Inside the Computer](09-computer-inside.md)\
Just after touchdown, the landing program switches into a language twenty times slower, and a comment says why that is fine.

## Listen


- **Science Friday, "The Women Who Brought Us Apollo 11"** (22 July 2016, about 12 minutes). Ira Flatow talks with Nathalia Holt, author of *Rise of the Rocket Girls*, about the women behind Apollo, including Hamilton and the 1201/1202 alarms. <https://www.sciencefriday.com/segments/the-women-who-brought-us-apollo-11/>

<!-- METHODS PAGE: glossary moved out of the post, per the outline. Text kept here until that page exists:
- AGC: Apollo Guidance Computer. Two flew on Apollo 11; the one in the command module is often called the CMC, the one in the lunar module the LGC.
- DSKY: display and keyboard, the crew's window into the AGC.
- Pinball: the program that ran the DSKY: keys, verbs, nouns, displays.
- Verb / noun: two-digit codes for an action and the data it acts on.
- P-number: a program (major mode), such as P63 for the landing's braking phase. V37 changes it.
- Rope memory: woven, read-only program memory. Core memory: rewritable working memory.
- MET: mission elapsed time, counted from launch.
- IMU: inertial measurement unit, the gyro-stabilised platform that knew which way was which.
- AGS: Abort Guidance System, the lunar module's separate backup computer.
- TLI, LOI, TEI: trans-lunar injection (leave Earth orbit), lunar orbit insertion, trans-Earth injection (leave the Moon).
Also for that page: the flight phase table, moved out of the post in the 2026-12-03 review pass:

The whole flight in one table:

| Phase | Mission time (MET) | Eastern time (EDT, 1969) | Command module computer | Lunar module computer |
|---|---|---|---|---|
| Launch | 000:00:00 | Wed 16 Jul, 9:32 AM | P11, Earth orbit insertion monitor (the Saturn V's own computer flies the rocket) | off |
| Push toward the Moon (TLI) | 002:44:16 | Wed 16 Jul, 12:16 PM | monitoring; the Saturn's computer fires the burn | off |
| Coasting out | days 1 to 3 | | P23 star sightings, P52 platform alignment, one P40 course correction (MCC, 20.9 ft/s); P37 on standby | off |
| Braking into lunar orbit (LOI) | 075:49:50 | Sat 19 Jul, 1:21 PM | P40, service engine burn behind the Moon | off |
| Undocking | 100:12:00 | Sun 20 Jul, 1:44 PM | P20/P22 tracking | P52 alignment, then P40 for the descent orbit burn |
| Powered descent | 102:33:05 | Sun 20 Jul, 4:05 PM | Collins alone in orbit | P63 braking, P64 approach, P66 rate of descent; alarms 1202 and 1201 |
| Landing | 102:45:40 | Sun 20 Jul, 4:17 PM | Collins in orbit; P22 searches for *Eagle* begin on the next pass | P68 landing confirmation, P57 alignment on the surface |
| Liftoff from the Moon | 124:22:00 | Mon 21 Jul, 1:54 PM | P20 tracking; P72 to P75 work out Eagle's burns as a check | P12, powered ascent |
| Rendezvous and docking | 128:03:00 | Mon 21 Jul, 5:35 PM | P20 tracking | P20 radar, P32 to P35 rendezvous burns |
| Heading home (TEI) | 135:23:42 | Tue 22 Jul, 12:55 AM | P40, service engine burn behind the Moon | left behind in lunar orbit |
| Coasting home | days 6 to 8 | | P23, P52, one small P41 (thruster) correction, 4.8 ft/s | |
| Entry and splashdown | 195:03:06 to 195:18:35 | Thu 24 Jul, 12:35 to 12:50 PM | P61 to P67, entry guidance | |

Mission times are from the [Mission Report](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=18), Table 3-I, counted from range zero, 13:32:00 GMT on 16 July 1969. Eastern times are that clock minus four hours.

And: the verb/noun picker method and disclaimer; the 55 W vs 70 W note; the MET-to-Eastern rule. -->

## Before publishing

- [x] 2026-12-06 tightening pass (owner: "delete the repeats and add in more folds"): cut the Virtual AGC and "her team planned" lines in section 2, the "drawing leaves out" paragraph and the sensor list in section 3, the repeated rope and core lines in section 5, and the duplicate BBC bullet in Listen; the four-tricks list is now one sentence; the log-scale chart and P68's flag, landing-site and MASSMON reading moved into new folds, the STOVL DELTAH quote into the V16 N68 fold, and the P37 and P67 detail into footnotes.
- [x] 2026-12-04 proofread (blog/reviews/proofread/post01-the-fourth-astronaut-2026-12-04.md): 8 corrections; unexpanded TLI/LOI/TEI labels cut, number style and stage name made consistent, one tense slip and a repeated phrase fixed, stray blank line removed.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post01-the-fourth-astronaut-2026-12-04.md): long sentences split, pronouns fixed, "In plain words" frames and colon setups cut, printout-date aside moved to a footnote.
- [x] Hardware figures checked: MIT R-700 Vol. III, Table 2-I (p. 27): 15 bits + parity, 36,864 fixed / 2,048 erasable words, 11.7 µs cycle, 23.4 µs addition, 70 lb, 55 W; 19 keys in Tomayko p. 53 (also R-700 p. 111). Tomayko p. 34 gives 70 W; we use R-700 and say so in a footnote.
- [x] Raytheon built it (Tomayko p. 39); women weavers (Blair-Smith's first-hand annotations; he met "3 or 4", so "mostly by women" rests on Shirriff); textile and Waltham Watch origin is secondary (Shirriff); "months before a scheduled mission" (Tomayko p. 38). Mindell not checked (not online).
- [x] Hamilton: "began to use the term" (MIT News, 2026); Division title from her IEEE Software 2018 bio. The "in use by 1966 / NATO 1968" nuance moved to the methods page (comment above).
- [x] Hamilton's death: MIT News, 7 October 2026, and AP (via KSAT, 8 October 2026), both confirmed in the fact check of 3 December 2026.
- [x] Mission times: every MET and Eastern time checked against the Mission Report, Table 3-I, pp. 3-4 to 3-5; liftoff "after staying on the surface for 21 hours 36.35 minutes" (MR §7.4.7, p. 7-4).
- [x] Landing row: Collins was on relay at touchdown (ALSJ 102:58:12); the first P22 update came at 103:06:11. Table, walk and animation say so.
- [x] Where things sat: CM computer in the lower equipment bay and two CM DSKYs (Tomayko pp. 34, 53); AGS by TRW (Tomayko ch. 2); LVDC in the Instrument Unit (Virtual AGC LVDC page).
- [x] Pinball size re-counted on Virtual AGC b2608ca, definition A (not blank, not only a comment): 2,460 code lines (second of 89 files; P20-P25 is first with 3,377), noun table 589; together 3,049 of 40,039, about 1 in 13. The outline's 3,798 / 906 were raw line counts on the mirror.
- [x] Emoji picture measured: Noto Emoji 3D rocket, 512 px PNG, 210,440 bytes at googlefonts/noto-emoji commit 99701e0 (size also given by the GitHub API); 2.85 times 73,728. 2D version 36,067 bytes; font bitmap 3,273 bytes (fonts-noto-color-emoji 2.047).
- [x] Mission video: `img/06-mission.mp4`, 1,147,193 bytes, 1920 by 1200, 67 s (H.264, with dissolves between phases), made by `tools/mission_gif.py`; 15.6 times 73,728. The GIF (about 2.1 MB) is still generated but no longer used on the page.
- [x] P37 on Apollo 11: standing abort program, data uplinked, called up once on day 2, no abort burn (AFJ). TEI was P40.
- [x] Saturn takeover: in the code (Comanche 055 P11.agc:795-803); no use found in the Mission Report or AFJ, so the text says "could".
- [x] Radiolab item dropped (wrong episode).
- [x] Section 1 smiley (owner, 2026-12-05): Noto Emoji 3D grinning face U+1F600, 512 px PNG, 262,795 bytes at commit 99701e0 (GitHub API size matches the download); program memory = 0.28 of it. The owner asked for "10%"; no free emoji set measured gives that (Noto 3D smileys 246,894-275,870 bytes = 27-30%; Microsoft Fluent 3D smileys about 39,000-43,000 bytes, smaller than the AGC), so the text says "about a quarter" (owner's wording, 2026-12-05). The rocket "three times" and the 18,000-emoji sentences moved into its footnote. Licence note `img/06-smiley-emoji-noto-3d-512.LICENSE.txt`.
- [x] Emoji opening: the named Noto 3D rocket is shown on the page with an Apache-2.0 credit (owner, 2026-12-03); licence note in `img/06-rocket-emoji-noto-3d-512.LICENSE.txt`.
- [x] Phone comparisons dropped (review pass, 2026-12-03): the photo and phone-RAM bars had no source and read as the old phone-vs-Apollo trope.
- [x] Review pass 2026-12-03 (`reviews/post01-the-fourth-astronaut-2026-12-03.md`) applied: P72-P75 are the passive-vehicle versions (P34-P35,_P74-P75.agc:127-131), rescue = P32-P35; one outbound correction on the SPS (MR Table 7-III, 26:44:58, 20.9 ft/s) and one homebound on the RCS = P41 (MR §7.4.9, 150:29:57, 4.8 ft/s); binary point; DOI 101:36:14 (MR Table 3-I); "in", not "under the floor of", the lower equipment bay; restart wording; 25,000 ft radar line dropped; ICs from R-700 Vol. III pp. 12-13 and Table 2-I (5,600 gates, 2,800 packages); V99/PRO/V34 from BURN, BABY, BURN 782-787 and 823-826; DSKY widget no longer blinks COMP ACTY and says the verb/noun numbers flash; phase table moved to the methods-page comment; verb/noun reference in a fold-out box.
- [x] 2026-12-05 series-frame trial (blog/outlines/series-frame-2026-12-05.md): subtitle is now the post's question; a short paragraph after the opening poses the trust question ("how much of the flying was it trusted with?"); "posts 7 to 9" pointer now names Part 3 (and loses a pseudo-cleft); the old hand-off to post 02 replaced by one line that Part 3 returns to the trust question and the standard **Next** footer; "Listen" now sits after the footer as back matter; "1 of 12" dropped from the draft note. No fact, number, quote or citation changed; rope facts (36,864 words, 72 KB, woven at Raytheon, months before launch, unchangeable in flight) stay told in full here as their home post.
- [ ] Owner calls kept from the review (middle path): emoji opening kept with the caveat in the text; "engineering or faith" cut by the owner (2026-12-05), "the void" removed; closing "let go" line kept. Change any of these if you prefer the reviewers' version.
- [x] 2026-12-05 three-track pass: the "This post is a field guide" paragraph and its re-asked trust question replaced by two sentences that introduce the machine track (owner's emoji opening, BBC card and Next footer kept); "Part 3 of this series" now "Later posts"; closing reordered (the parachutes line first, then the owner's "let go" line, which ends the post on purpose), the crew/trust sentence dropped (The flight track carries it); "This post takes its title" in Listen reworded.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: subtitle now asks only the machine questions ("What was this computer, and how did the crew talk to it?"); 15-bit word explained in the main text (footnote keeps the parity detail); "not a lone box" and the two pseudo-clefts (Program Alarm, The Only Way Home pointers) rewritten; colon setups cut (loop, working memory, printout stamp; the 24-hour stamp time dropped, the date kept); Shakespeare block cut to one clause + link to The People in the Code (the wrong-act note went with it); section 4 gains one sentence pointing to Math Against the Clock; first video-size mention cut; weavers sentence split, "Machines pointed them" clarified, the line repeating Tomayko cut; "every failure they could imagine" softened; "no text" now "no screen"; stale three-track note corrected (ending on "let go" is deliberate); Next teaser no longer quotes 02's opening (now its touchdown switch to interpretive code). Rejected: swapping the closing order (orchestrator: "let go" stays last); folding five flight phases and moving the Pinball counts to methods (counts have no other home yet; phases are the owner's animation walk). Not done: the reviewer's "This post is the tour" clause (would add a second series sentence).
- [x] 2026-12-05 text-dump pass: Saturn takeover cut to one sentence plus a fold (with the verb 46 aside); program numbers, MET rules, Pinball counts, chip detail and code quotes moved to footnotes; verb/noun fold rebuilt as a five-step walk through V16 N68 with the tables after; section 3 trimmed to what the drawing cannot show; rope paragraph split; emoji note's measurement moved to its end.
- [ ] The verb/noun picker: spot-check ten verdicts against the Virtual AGC simulator (yaAGC + DSKY).
- [ ] The animation: owner check for cheesiness level. NEW idea from the outline, not built: a clickable phase strip that shows each phase's line of code.
- [ ] Retarget links to other posts when the series is published (see the note at the top).
- [x] 2026-12-05 technical folds: V16 N68 fold now shows Pinball's four noun-table rows for noun 68 with the bit fields decoded (64124, 60026, 10452; IDADDTAB entries 84-86), GETCOMP/LODNNTAB masks, and a worked POSITION7 decode (10 NM = 296,320 counts = 22/2600 octal; 2^24 m = 9,058.97 NM, the noun list's MAX 9058.9), DELTAH at 2(24) m and M/SOUT's 59B59 limit; Saturn-takeover fold shows the V46 code (P11.agc 890-898, SATSTICK 917-929) and works the 100 ms timer (16,384 - 16,374 = 10 counts of 10 ms). Two Spacecraft link repointed from ../article.md to post 11. Inline SVG layout: AGS label wrapped, stack viewBox 950 wide; AGC-loop boxes resized and subtitles wrapped with 15% slack for sans fonts (text unchanged).

## Sources

- How we measured: [methods for this post](methods/01-the-fourth-astronaut.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- MIT Charles Stark Draper Laboratory, [R-700, *MIT's Role in Project Apollo*, Vol. III: Computer Subsystem](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf) (August 1972), Table 2-I "Computer Characteristics", p. 27.
- James Tomayko, [*Computers in Spaceflight: The NASA Experience*](https://ntrs.nasa.gov/citations/19880069935), NASA CR-182505 (1988), chapter 2. (It gives the cycle time as "11.7 milliseconds": a typo for microseconds.)
- Hugh Blair-Smith, [annotations to Eldon Hall's *Journey to the Moon*](https://www.ibiblio.org/apollo/hrst/HughBlairSmithsAnnotations.html); Ken Shirriff, ["Software woven into wire"](https://www.righto.com/2019/07/software-woven-into-wire-core-rope-and.html) (2019).
- [MIT News](https://news.mit.edu/2026/margaret-hamilton-computing-pioneer-dies-1007), 7 October 2026; [AP via KSAT](https://www.ksat.com/tech/2026/10/08/margaret-hamilton-who-led-a-software-team-for-nasas-apollo-program-dies-at-90/), 8 October 2026.
- *Apollo 11 Mission Report*, MSC-00171, November 1969 ([PDF](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf)): mission times.
- Apollo Flight Journal, Apollo 11, [day 1](https://apollojournals.org/afj/ap11fj/04nav-housekeep.html) and [day 2](https://apollojournals.org/afj/ap11fj/06day2-tv.html) (P37); Apollo Lunar Surface Journal, [post-landing](https://apollojournals.org/alsj/a11/a11.postland.html) (Collins on relay).
- Luminary099 and Comanche055 source (Virtual AGC transcription), [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit b2608ca (file names and line links are that commit's), and the [Virtual AGC project](https://www.ibiblio.org/apollo/).
- Google, [Noto Emoji](https://github.com/googlefonts/noto-emoji) at commit 99701e0 (the rocket picture measured in the opening and the smiley in section 1).
- Generated here: `tools/mission_gif.py` (the animation), `tools/verbnoun_data.py` (the verb and noun tables for the picker).
