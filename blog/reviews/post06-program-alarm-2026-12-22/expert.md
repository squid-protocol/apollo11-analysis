# Expert review: post 6, "Landing on the Moon during a Memory Flush" (2026-12-22, f675d22)

Hats: AGC historian; present-day flight-software engineer. MR = Apollo 11 Mission Report. Quotations from it were read on rendered pages (5-4, 5-13, 13-1, 16-13) or, where marked OCR, in mr.txt.

## 1. Verdict

The timeline, code quotations and Eyles quotations hold up very well, and the ending's central judgment (10% is thin) is right by today's rules. The rewritten passages introduce one causal slip ("two things filled all the slots") and one contradiction with the post's own story ("half a breath away from shouting"), and the ending never says that the 10% was the planned margin and the 13% drain was unknown.

## 2. Errors

### Definite

1. **"their computer was half a breath away from shouting ... so I am going to restart."** It did shout, five times, and did restart, five times. That is the post's subject. The old "was in effect shouting" was right. Fix: "their computer was in effect shouting".
2. **"With the stubs and the display gone, the load fell below the drain."** (Act one; older text.) Wrong comparison: the load was about 87% of the time and the drain 13%. What recovered was the *margin*, to about the size of the drain. Fix: "With the stubs and the display gone, the work fit again, barely."
3. **"two things filled all the slots: the angle counters ... and a flaw in an interface document."** These are one cause at two depths: the document flaw is why the counters ran wild. Neither filled a slot. The counters took *time*; unfinished navigation passes, plus small jobs, filled the slots. The sentence also omits the thin margin and Noun 68, which the post later says tipped the first two alarms. MR p. 16-13 calls the counters "primarily" the cause. Fix: "During the descent, a radar with no part in the landing was stealing about 13% of the computer's time, because of a flaw in an interface document. Unfinished work piled up until the slots were full."

### Imprecise

4. **"A 10% safety margin, during a landing!?"** The number is defensible: Eyles gives "10% or less" with Noun 68 up and "less than 10%" in P64; MR p. 16-13 says the computer "normally operates at approximately 90 percent of capacity during peak activity of powered descent". Two problems remain.
   - It was the planned margin at the busiest moments, before the drain. In flight it was below zero. The paragraph puts 10% beside the alarms as if 10% were what caused them.
   - The opening sets the test at "the week before launch". That reader knows the 10% and does not know the 13%. The LM-3 phase problem had been documented, but not as a landing risk. Say so in one sentence: "The 10% was the plan. The 13% was in nobody's plan." The old draft had this, and it is the hinge of the argument.
5. **"Today, a 10% safety margin on compute is considered bad."** Fair for average CPU use. NASA's Software Engineering Handbook (swehb.nasa.gov/x/oIAXBQ) lists CPU margin at launch as 30% (Goddard), 25% (Marshall) and 20% (JPL, Ames). Goddard's current rule (GSFC-STD-1000 Rev I, 3.07) keeps the 30%. Three cautions:
   - The same Goddard table accepts **10%** at launch for *deadlines*. A critic can call the two-second pass a deadline. So name the measure: "spare computer time".
   - Goddard says the figures "do not represent hard limits": missing one opens a discussion. "Parks a project" is opinion, and the quoted statements are invented; they should not look like real report text.
   - The usual term is "margin", not "safety margin".
   
   Suggested: "NASA's centers now ask for 20% to 30% of a computer's time to be spare at launch."
6. **Title and subtitle.** "Flush" has a source: Eyles writes that the restart "flushed the Executive queue". What was flushed was the job queue. The navigation state in memory was deliberately *kept*, which is why the landing worked, so "Memory Flush" names the thing that did not happen. "Memory overflow" is looser still: core sets and VAC areas are memory, but the shortage was of time, and programmers will read a buffer or stack overflow. The alarm table's word is "EXECUTIVE OVERFLOW". A joking title can survive this; a precise HN commenter will open with it. Closest accurate versions: "Landing on the Moon during a Computer Overload"; subtitle "Don't let small things, like a full job queue, stop your lunar visit". If the owner keeps the title, add to the opening: "It flushed its job list and kept its place."
7. **"about 7,400 feet up".** This is Eyles's figure. MR p. 5-4 says P64 came "at 7129 feet at a descent rate of 125 ft/sec"; the planned value was 7,700 (OCR). The post states that event data come from the MR unless marked, so the figure is wrongly sourced as it stands. Use "a little over 7,000 feet", or credit Eyles. The rest of the high-gate passage is correct.
8. **"Whether one should call off the landing was left to the people in Houston."** Partly. MR p. 13-1: "it has been decided before flight that bailout-type alarms such as these would not prevent continuing the flight". Houston was applying a decision already made, checking that alarms were not continuous and navigation was sound. Armstrong could also abort on his own authority. Fix: "Whether to call off the landing was a decision for people: the crew, and the controllers in Houston."
9. **"They knew the limits of their hardware, and they planned for the day it reached them."** Half supported. For: Eyles, "we had tried to make our programs fast enough to preserve some margin against TLOSS from an unknown source"; and BAILOUT on a full Executive was deliberate. Against: Eyles says restart protection was "primarily motivated by the possibility of hardware glitches" and shed load "synergistically"; in P64 it "could not shed load". Also, "it" and "them" have no clear referents. Suggested: "They knew their hardware had limits, and they wrote down what the computer should do when it hit one."
10. **"The lasting fix was in the software".** Eyles says the problem "was dealt with several times over": the descent checklist was also changed for later missions. "One lasting fix" is safe.

### Checked and sound

- **"programmed long before the flight to keep going through 1202 overloads"**: sound. Eyles dates the restart-protection request to "about a year before Apollo 11", and the Executive calls BAILOUT1 with 1201 and 1202. "Overloads like this one" would include the 1201.
- **Afterward, who and when**: MR p. 13-1 has the two changes recommended "during the crew rest period on the lunar surface"; p. 4-17 (OCR) confirms "ground instructions". The altitude data stopped because a mode switch was left out of the primary-guidance position; the post's summary is fair. "Rested" is generous: Armstrong did not sleep (MR 4.12.6).
- **PCR 848**: 23 July 1969, three days after landing (Eyles ref. 24). Apollo 12 launched 14 November, so "four months later" is right.

## 3. Claims I couldn't verify

- Garman's quotations (oral history PDF not among the local sources).
- "Nobody in the cockpit knew what a 1202 was." Aldrin's ALSJ comment ("very much in the dark") supports it for him; Armstrong's "What is it?" suggests it for him.

## 4. Spot-check results

| Check | Result |
|---|---|
| Alarm table :975-976; `KILL MONITOR` :559 | pass |
| P66 listing :214-217; READACCS listing :81-83 | pass |
| CDUT/CDUS :132-133; `2SECS` :121 | pass |
| NORRGMON, Luminary 116 :1278-1283; channel 12 bit 1 :80 | pass |
| Table 5-I times (all five alarms, P64, P66, light, landing), p. 5-13 | pass |
| Eastern conversions (launch 9:32 AM EDT) | pass |
| 12,800 × 11.72 µs = 15.0%; 5,100 cycles = 0.06 s | pass |
| Eyles: "10% margin and a 13% drain", "could not shed load", "never corrected" | pass |
| MR p. 13-1 "to prevent computer overload during ascent ..." | pass |
| Duke 102:38:53 and 102:42:25; Aldrin 102:39:14 | pass |
| High gate altitude against the MR | **fail** (7,129 ft) |
| "load fell below the drain" | **fail** |

## 5. Important omissions

- **The pre-launch simulation.** The ALSJ, citing Kranz's *Failure Is Not an Option*, says Mission Control aborted the final pre-mission landing simulation, unnecessarily, on a 1201 alarm. Aldrin adds that Kranz then had his people look into such alarms. This is why Bales and Garman had an answer, and it bears directly on "would you have signed off?" The post has only "a recent review". Two sentences would do.
- **The pre-flight decision**, MR p. 13-1 (item 8). It is the best official evidence for the ending.
- **George Silver.** Eyles: he recognized the radar problem from LM-3 testing and got word to Houston less than an hour before liftoff. One sentence would give the Afterward a person.

## 6. Three strongest counterarguments

1. **"The margin was not the fault; an interface defect was."** At a modern 20% to 30% margin, a 13% drain is absorbed without an alarm. That supports the owner's unease, but the text must separate planned margin from unknown drain. *Concede.*
2. **"They were lucky as well as prepared."** Load shedding was partly a by-product, P64 could not shed, and Armstrong's switch to attitude hold ended the overload. *Concede in a clause.*
3. **"Margin percentages are not comparable across eras."** A priority-scheduled computer that drops work safely can run fuller than one that cannot, and mixed-criticality designs today rely on the same idea: shed low-criticality work, protect the essential. *No need to concede;* it strengthens the last paragraph.

## 7. Top 5 fixes

1. Restore "was in effect shouting"; delete "half a breath away from".
2. Rewrite "two things filled all the slots" as one causal chain: flaw, counters, stolen time, unfinished work, full slots.
3. In the ending, state that 10% was the plan and 13% was unknown, and source today's figure (20% to 30% at launch).
4. Correct "the load fell below the drain", and the high-gate altitude or its credit.
5. Add the failed 1201 simulation and the pre-flight decision; retitle, or explain early that the job list was flushed and the navigation kept.
