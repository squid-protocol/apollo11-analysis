# Fact-check: post 6, Program Alarm (commit f675d22), 2026-12-22

`check_quotes.py`: 8 quotes/blocks verified, 0 failed.

Sources read: Apollo 11 Mission Report (MR), page images for pp. 5-13, 13-1, 16-12, 16-13, and OCR text for pp. 4-17, 12-1; Eyles, "Tales" (doneyles.com copy); ALSJ landing transcript; Garman oral history PDF (fetched today); Virtual AGC at b2608ca; NASA GSFC-STD-1000 Rev I.

## 1. Claims

| Claim | Line | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|
| "their computer was half a breath away from shouting ... so I am going to restart" | 284 | MR Table 5-I: five alarms. MR p. 16-13: "a program alarm is displayed and a software restart is initiated". It did shout, and did restart, five times. The post says so at line 47. | WRONG | "their computer was in effect shouting, ..." (the previous wording), or "five times their computer shouted" |
| "two things filled all the slots: the angle counters ... and a flaw in an interface document" | 45 | MR p. 16-13: "multiple scheduling of the same job produced the program alarms", caused by "primarily counter interrupts". The slots filled with unfinished navigation passes. The flaw set the counters running, so these are one chain, not two fillers. | WRONG as written | "During the lunar descent, unfinished work filled the slots. A radar with no part in the descent was stealing the computer's time, because of a flaw in an interface document." |
| "They knew the limits of their hardware, and they planned for the day it reached them." | 286 | For: the Executive calls BAILOUT with 1201/1202 when full (Eyles; EXECUTIVE.agc:151, 212); Eyles: "we had tried to make our programs fast enough to preserve some margin against TLOSS from an unknown source". Against: Eyles says restart protection was "primarily motivated by the possibility of hardware glitches" and "synergistically" shed load; Garman p. 23: "Overload was not a situation that had ever been tested, ever, that I know of". | IMPRECISE | "They knew their computer could run out of room, and they had written down what it should do if it did." Optional, and strong: add Garman's sentence. |
| "Garman's handwritten list was the human copy of decisions written into the program before launch." | 157 | Garman pp. 21-22: after a simulation wrongly aborted, Kranz told them to write down every alarm; they worked out "what were the manifestations if it did". It was flight control's own go/no-go study, not a copy of the program. | IMPRECISE | "Garman's list was the human side of decisions already written into the program." |
| "Neil Armstrong said, flatly" | 37 | ALSJ 102:38:26: "(With the slightest touch of urgency) Program Alarm." Eyles has the later "Give us a reading" said "with an edge". | WRONG against the cited source | delete "flatly" |
| "Today, a 10% safety margin on compute is considered bad." | 284 | NASA GSFC-STD-1000 Rev I (approved 19 Aug 2025), Rule 3.07, Table 3.07-1, p. 55: Average CPU Usage margin 50% / 50% / 40% / **30% at Ship/Flight**. Calibration: "These do not represent hard limits, but levels where the software development team should open a dialog". | CORRECT, but UNSUPPORTED in the draft | Add a footnote (text in section 3). |
| "It is the kind of number that parks a project" + two quoted phrases | 284 | The standard calls for a dialog, not a stop. The phrases have no source and read as real quotations. | UNSUPPORTED; opinion | Owner's call: "the kind of number that starts a hard conversation", or make plain the phrases are invented |
| "A 10% safety margin, during a landing!?" | 284 | MR p. 16-13: "The computer normally operates at approximately 90 percent of capacity during peak activity of powered descent." Eyles: "10% or less" with Noun 68, "less than 10%" in P64. | CORRECT as the margin before the drain | |
| "Suppose it is the week before launch, and you know how little time ..." | 51 | Hypothetical, and fair. Load was simulated (Eyles Fig. 8, undated "Simulation Data"); Garman p. 23: "all the testing had shown that it was maybe running at 85 percent duty cycle". No preflight document giving "10%" was found. The drain was unknown to those planning the landing. | CORRECT as a supposition | Keep; do not strengthen to "they knew it was 10%" |
| "programmed long before the flight to keep going through 1202 overloads" | 49 | Eyles: restart protection was requested "about a year before Apollo 11". Code 1202 is already in the Sundance listing (EXECUTIVE.agc:188). | CORRECT | |
| "left to the people in Houston" | 49 | Eyles: "It was up to Mission Control in Houston." MR p. 13-1: decided "before flight that bailout-type alarms such as these would not prevent continuing the flight". | CORRECT | |
| "Nobody in the cockpit knew what a 1202 was" | 37, 286 | ALSJ 102:38:42, Armstrong to Aldrin: "What is it?" Aldrin later: "I was not made aware of that ... I was very much in the dark when this came up." ALSJ: "not an alarm that they had seen during simulations". | CORRECT, uncited | Cite ALSJ |
| High gate "about 7,400 feet up" | 165 | Eyles: "At MET 102:41:32, as the spacecraft passed through 7400 feet ... high gate was achieved." | CORRECT | Cite Eyles |
| "pitched forward, and the crew could see the ground ahead" | 165 | Eyles: "The LM pitched forward so that the lunar surface was visible ahead." ALSJ: pitch fell "rapidly from about 55 degrees to 45 degrees". | CORRECT | |
| "in which they could move the landing site" | 165 | Eyles: "The crew could move a hand controller to shift the site." | CORRECT | |
| "While Armstrong and Aldrin rested ... Houston recommended two changes" | 246 | MR p. 13-1 (image): "During the crew rest period on the lunar surface, two checklist changes were recommended". Passive, in the flight-control section, so "Houston" is a fair reading. | CORRECT | |
| "The rendezvous radar would stay off during the firing" | 246 | MR p. 13-1: "(1) the rendezvous radar would remain off during the ascent firing". It was done, MR p. 4-17: "In accordance with ground instructions, the rendezvous radar was placed in the antenna SLEW position with the circuit breakers off for ascent". Eyles differs: "The rendezvous radar mode switch was placed in LGC for ascent." | CORRECT | Prefer MR over Eyles here |
| "the computer would not produce altitude data for telemetry" | 246 | MR p. 13-1: "(2) the mode-select switch would not be placed in the primary guidance position, thus preventing the computer from generating altitude and altitude rate for the telemetry display". The change was a switch setting; the missing data was its effect. | IMPRECISE | "and a second switch would be left out of its computer position, so the computer would not spend time producing altitude and altitude rate for the telemetry display" |
| Quote: "to prevent computer overload during ascent, as had occurred during descent" | 246 | MR p. 13-1, exact | CORRECT | |
| Eyles "three days after the landing"; PCR 848 title and 23 July 1969 | 248, 282 | Eyles ref. 24: "LUMINARY 1B PCR 848, July 23, 1969" | CORRECT | |
| "it flew four months later" | 248 | 23 July to Apollo 12's launch, 14 November 1969, is 3 months 22 days; landing 19 November. (Eyles's "December" for Apollo 12 is a slip.) | CORRECT, rounded | "just under four months later" if exactness is wanted |
| "a little over seven minutes from the surface" | 37 | 102:45:40 - 102:38:22 = 7:18 | CORRECT | |
| "four and a half minutes", five alarms, order | 47 | 102:42:58 - 102:38:22 = 4:36; order matches Table 5-I | CORRECT | |
| "Four seconds later" | 37 | ALSJ 102:38:26, 102:38:30 | CORRECT | |
| Every mission time in the three act tables | 143-185 | MR Table 5-I (image): 33:05, 37:51, 38:22, 39:02, 39:31, 41:32, 42:18, 42:43, 42:58, 43:13, 43:22, 44:28, 45:40 all match. ALSJ 38:53, 39:14, 42:25, 45:58 match. | CORRECT | |
| Every Eastern time | same | Launch 9:32:00 AM EDT plus elapsed time; all rows recomputed | CORRECT | |
| "31 seconds" to the Go | 155 | 38:53 - 38:22. Mixes an MR time with an ALSJ time; the draft note covers that. Eyles: "Half a minute". | CORRECT | |
| "26-year-old" Bales | 155 | Eyles: "26-year-old mission control guidance officer"; Armstrong in ALSJ: "he was 26" | CORRECT | |
| Bales's review; Larson's thumbs-up | 155 | Eyles, both as stated | CORRECT | |
| Garman quotes and pages | 155 | **Verified today against the PDF.** p. 22: "It's handwritten ... stuck it under the glass on the console". p. 24: "What is it?"; "As long as it doesn't reoccur, it's fine." p. 25: "Bales is looking at the rest of the data." | CORRECT | Remove the UNVERIFIED comment |
| Radar and interface paragraphs, five Eyles quotes | 60-64 | All five exact in Eyles; mechanism agrees with MR p. 16-13 | CORRECT | |
| Drain: 6,400/s x 2 x 11.72 us = 15%; 85,300 cycles | 80-88 | MR p. 16-13: "6.4 kpps", "12.8 kpps", "15 percent" | CORRECT | |
| "the most it actually lost was 13.36%" | 90 | Eyles: "13.36% for the maximum TLOSS that could occur", from ground tests | IMPRECISE | "the most it could lose was 13.36%" |
| Margins 15 / 13 / 10 / under 10%; "87%", "90% or more" | 98-100, 165 | Eyles, as stated | CORRECT | |
| "With a 10% margin and a 13% drain ..." quote | 100 | Eyles, exact | CORRECT | |
| One-pass table: 170,600; 17,100; 22,200; 5,100; 0.06 s | 125-130 | Recomputed: 170,648; 17,065; 22,184; 5,119; 0.060 s | CORRECT | |
| 770 feet, 27 ft/s; 650 feet; 430 feet | 173-182 | Eyles, all three | CORRECT | |
| "flushed the Executive queue but could not shed load"; "easing the computational burden"; "the problem fixed itself" | 159, 175, 187 | Eyles, exact | CORRECT | |
| 2 min 20 s in P66; 2 min 42 s from last alarm; heart rate 150 | 198-200 | 45:40-43:22 = 2:18; 45:40-42:58 = 2:42; MR sec. 12.1: "from 100 to 150 beats/min during descent"; Eyles 120 to 150 | CORRECT | |
| Model table; "within about 12 seconds" | 216-219 | Differences 4, 4, 8, 3, 12 s. Model times taken from the draft; emulator not rerun. | CORRECT arithmetic | |
| Eight core sets, five VAC areas | 223-227 | Eyles: "eight such core sets"; "five such ... VAC areas" | CORRECT | |
| "Houston said Go five times" myth | 240 | ALSJ 102:42:41: "Eagle, looking great. You're Go. (Long Pause) Roger. 1202. We copy it." The "You're Go" comes before the fourth alarm (102:42:43). Eyles says Houston called a go "in each case". | CORRECT, but omits a disagreement | Methods table should print the full 102:42:41 line |
| Code excerpts and line numbers, including Luminary 116:1278-1283 and 131:1286-1291 | various | Read at b2608ca | CORRECT | |

## 2. Must fix

1. Line 284: "half a breath away from shouting" is false. It alarmed and restarted five times.
2. Line 45: the counters and the flaw did not fill the slots; unfinished navigation passes did.
3. Line 246: the second change was a switch setting, and it stopped altitude **and altitude rate**.
4. Line 37: delete "flatly"; the cited transcript hears "the slightest touch of urgency".
5. Line 286: soften "planned for the day it reached them". Garman: overload was never tested, as far as he knew.
6. Line 157: Garman's list was flight control's own study, not a copy of the program.
7. Line 284: cite the 10% claim (Goddard Rule 3.07, 30% at flight). The two quoted phrases have no source.

Should fix: line 90, "could lose" for "actually lost"; remove the UNVERIFIED comment.

## 3. Sources, ready to paste

Replace the Garman and Mission Report entries, and add the Goddard one:

- *Apollo 11 Mission Report*, MSC-00171, NASA, 1969: [Table 5-I, lunar descent event times, p. 5-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=62); [§16.2.5, computer alarms during descent, pp. 16-12 to 16-13](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=291); [§13.1, checklist changes, p. 13-1](https://www.nasa.gov/wp-content/uploads/static/apollo50th/pdf/A11_MissionReport.pdf#page=269); rendezvous radar setting for ascent, p. 4-17; §12.1, crew heart rates, pp. 12-1 to 12-2.
- Jack Garman, [NASA Johnson Space Center oral history](https://web.archive.org/web/2020id_/https://historycollection.jsc.nasa.gov/JSCHistoryPortal/history/oral_histories/GarmanJR/GarmanJR_3-27-01.pdf), interviewed by Kevin M. Rusnak, 27 March 2001, pp. 21-25.
- NASA Goddard Space Flight Center, [*Rules for the Design, Development, and Operation of Flight Systems*, GSFC-STD-1000 Rev. I](https://standards.nasa.gov/system/files/tmp/GSFC-STD-1000RevI_Approved_0.pdf), 2025, Rule 3.07 and Table 3.07-1, pp. 54-55.

Footnote for the 10% claim: "NASA Goddard's rules for flight software recommend that 30% of the processor's time still be unused at launch, and 50% early in the design (GSFC-STD-1000 Rev. I, Table 3.07-1). They are guidelines, not hard limits."

## 4. Not confirmed

- A preflight document stating the 10% margin. One web search found none.
- Luminary 131 as "the first release for Apollo 13": its listing is dated 19 December 1969, which supports the date; "first release" was not checked.
- MR pp. 4-17 and 12-1 were read as OCR text, not page images.
- Larson's thumbs-up rests on Eyles alone.
- The DSKY photo's credit and the replay's output were not rechecked.

Caution on the Goddard citation: the same table accepts a 10% margin at Ship/Flight for *deadlines* (interrupt timing). The row that matches Eyles's duty-cycle margin is Average CPU Usage, 30%.
