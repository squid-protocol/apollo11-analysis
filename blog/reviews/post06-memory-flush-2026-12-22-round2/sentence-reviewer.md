# Landing on the Moon during a Memory Flush: sentence review (2026-12-22, round 2, f14d1dd)

## Measurements

242 sentences, mean 14.2 words, median 12, 5% over 30, 1% over 40, max 44, Flesch 73, grade 6.7. No stock patterns flagged by the script; I found one pseudo-cleft it missed (202). Every length target is met, and the risk now is choppiness. The worst patches are 45, 56-57, 192, 266 and 312.

**The one story:** it holds from the title through "Armstrong takes the load off". It stalls at 60-62, and at "Watch it happen", which sits between the climax and the aftermath. The flush is described four times (45, 56-57, 188, 312).

## Pass 1: vivid or murky

### Best five (protect)

1. L47 "Nobody had told the two men in the cockpit." Eight plain words, and the story has its tension.
2. L68 "we sometimes pushed the button randomly, almost hoping for a failure that might lead us to one more bug". A person, a button, a motive.
3. L192 "He later said he had been too scared to form words (Eyles)." Fear shown by a fact.
4. L198 "Each flush bought a few more seconds of steering." The whole approach phase in nine words.
5. L312 "Nobody in the cockpit had known what a 1202 was, but the program did." Answers the opening.

### Murkiest ten

1. **L89** "Picture two clocks ticking at the same speed but not together. With the switch in that position, the radar's angle sensors ran on a different power supply from the computer's, at the same rate but out of step."
   → "With the switch in that position, the radar's angle sensors ran on a different power supply from the computer's. The two were like clocks ticking at the same speed but out of step."
   The comparison is made twice, and the first time the reader does not know what it is for.
2. **L119** "The margin and the radar's drain were now about level."
   → "That left about 13% spare, and the radar was taking about 13%."
   "Margin" is undefined here. The two equal numbers do the work.
3. **L123** "The display ran ahead of navigation, so navigation could no longer finish one pass before the next began."
   → "The display had the higher priority, so it ran first, and navigation could no longer finish one pass before the next began."
   "Ran ahead of" sounds like a race. The fold (140) already gives the priorities.
4. **L121** "Then Aldrin keyed in Verb 16 Noun 68, his own check on the landing radar, a display that compared the radar's height with the computer's (the keyboard and display are described in [The Fourth Astronaut](06-the-fourth-astronaut.md)). Keeping it fresh was more work."
   → "Then Aldrin called up a display, Verb 16 Noun 68, to check the landing radar's height against the computer's ([The Fourth Astronaut](06-the-fourth-astronaut.md) describes the keyboard). Keeping it fresh was more work."
   Two appositives and an aside in one sentence, at the moment the trouble starts.
5. **L202** "What ended the alarms was the way Armstrong chose to fly. Switching the autopilot to attitude hold, Eyles writes, was "easing the computational burden", and in P66 the computer only held the descent rate Armstrong set with a switch."
   → "The way Armstrong chose to fly ended the alarms. He switched the autopilot to attitude hold, "easing the computational burden" (Eyles). Then he moved to P66, where the computer only held the descent rate he set with a switch."
   Pseudo-cleft; also P66 is undefined outside a fold.
6. **L266** "A second switch would be left out of its computer position, so that the computer would not spend time producing altitude figures for telemetry."
   → Cut it. Open with "Houston recommended changes to their checklist for the ascent, and one was to keep the rendezvous radar off during the engine firing."
   A new switch and a new cause arrive after the story has ended.
7. **L60** "The spacecraft's position, its velocity and every other stored number survived the flush."
   → Move into step 3 as "The spacecraft's stored position and velocity survived."
   It is stranded behind a link, and "every other stored number" fights "Work with no checkpoint was gone".
8. **L66** "...the programmers were asked to write the landing software so that..."
   → "About a year before Apollo 11, the programmers were asked to write the landing software so that "the computer could literally be turned off and back on without interrupting the landing", says Don Eyles, who was one of them."
   "Landing software" appears twice, and the attribution splits the sentence.
9. **L268** "The next crew's program, Apollo 12's, gained a check: if the radar switch was not in its computer setting, zero the radar's counters."
   → "Apollo 12's program gained a check. If the radar switch was not in its computer setting, the program zeroed the radar's counters."
   Double label, then a colon into a command with no subject.
10. **L312** "This is engineering that uses the hardware right up to its limits, and it is why the Apollo missions impress me so much."
    → "They used the hardware right up to its limits, and that is why the Apollo missions impress me so much."
    "This" has no clear referent. The opinion stays the owner's. Owner's call.

### Missed awe

1. **L70, nobody had tested it.** The fact is the second sentence, after a job title. Lead with it: "As far as Jack Garman knew, nobody had ever tested an overload. He was one of NASA's computer specialists in Houston."
2. **L89, the fault was already known.** The LM-3 finding closes the densest paragraph in the post. Give it its own: "The problem had been found before. Launch-site testing of an earlier lunar module, LM-3, turned it up, and it was written up, "but it was never corrected" (Eyles)."
3. **L192, thirty-one seconds.** Strong opening, then a review and its criteria come before the back room. Go straight to "He asked the back room, "What is it?"" and put the review after Larson, beside the Go.

### Score: 4/5

People, buttons and clock times carry most of it. The radar and margin paragraphs (87-123) are where the picture fades.

## Pass 2: clarity and structure

### Sentences over 35 words

- **L66 (40):** rewrite above.
- **L74 (43 as counted):** the script joined two sentences across the footnote. Keep.
- **L240 (37):** split. "We set its workload by hand to Eyles's figures and tuned one number to the flight. It matches the timing of the alarms well, but it calls them all 1201, where the flight had four 1202s."
- **L298 (39):** in a fold; end the sentence at the link and start "That bit holds the radar's angle counters at zero."
- **L308 (44):** also joined across a footnote. Keep.
- **L308 (43, "Even on a good day..."):** keep. It is one breath, and the length is the joke.

### Joints that need a bridge

- **78 → 87.** The largest gap. The reader leaves Aldrin "in the dark", passes a photo, and meets "The cause was a radar". Cause of what? The section title also asks about slots, and unfinished navigation passes filled those; the radar stole time. Suggest: "On 20 July the plan was needed because of a radar that had no part in the landing."
- **60 → 62.** From the flush to thread pools with no link. L47 has already said every computer faces this.
- **184 → 188.** "Braking" is named only in folds and a caption. Suggest "*Eagle* was still braking when the first 1202 came, at 4:10:22 PM."
- **202 → 240 → 266.** The emulator interrupts the ending. Put "Afterward" straight after Armstrong, then "Watch it happen", then the verdict.

### Stumbles

- L68 "The simulator in Cambridge": a newcomer does not know MIT is meant. "MIT's simulator".
- L123 "Within a few beats": beats of what? "Within a few passes".
- L192 "He later said": Larson, but Garman is also in the previous sentence. "Larson later said".
- L192 "The call": first mention of a decision. "The decision to go on fell to Bales, who was 26."
- L196 "P64" is used before the reader has a reason to care. "a new program, P64," is enough.

### Rhythm

- **L56-58:** "It threw", "They picked", "Work with", "It lit". Join two: "The essential programs left checkpoints as they ran, and picked up again from the last one."
- **L192:** ten short sentences, four opening on "He" or "Bales". Join Larson's two: "Beside Garman, Russ Larson of MIT gave a thumbs-up; he later said he had been too scared to form words (Eyles)."
- **L312:** the openers run But / Nobody / It / This / Nobody / So. The radar admission also splits the plan from what it did. Reorder: plan, what it did, then "It had never been told about the radar" (or the present sentence), then the last two sentences.

### Sentences that can go

- L49 "Keep one question in mind as you read." Announces; "Suppose it is the week before launch" is a better start.
- L45: shorten to "So the computer flushed its queue, restarted the essential work and went on steering." The next section explains it.
- L62 "The questions haven't changed. How will the machine know it is full, what can it drop, and what has to come back?" Repeats the four steps as a lesson. Keep the first sentence of the paragraph.
- L89 "Picture two clocks ticking at the same speed but not together." (see above)
- L159 the caption's last sentence repeats 188.
- L266 the second-switch sentence.
- L94 "Follow one second of the radar's counters." and L128 "Follow one navigation pass with the display up." Both repeat their fold's title.

### Tells

- Pseudo-cleft: L202.
- Lesson at a section's end: L62.
- Announcing: L49, L94, L128.
- Colon setup: L298 "The test and the fix share one instruction: that is the trick...". Use a full stop.

### Contradictions to check (not fixed)

- **L312 "It dropped what could be dropped"** against L198, where the restart "could not shed load". True in braking, not in the approach.
- **L312 "had a plan for a computer that ran out of room"** against L70, where the restart was designed for "unknown problems" and nobody had tested an overload. The ending could say the plan was for trouble nobody had foreseen, which is the better story.
- **L47 "Nobody had told the two men"** is flat fact; L78 gives it as Aldrin's account, and only for himself.
- **L49 "only about 10%"** is the figure with Aldrin's display up. The text gives about 13% after radar lock and under 10% in P64.

### Score: 4/5

Easy sentence by sentence. The points lost are for the missing bridge at 87 and the stall at 60-62.

## Top five changes, in order

1. Bridge into "What filled the slots" (87) and say what the radar caused; it stole time, and unfinished passes filled the slots.
2. Rebuild 89, 119 and 123: one clock comparison, "about 13% spare, and the radar was taking about 13%", and "had the higher priority". Give the LM-3 finding its own paragraph.
3. Reorder the last paragraph (312) and square "dropped what could be dropped" with 198.
4. Cut the repeats: shorten the flush at 45, cut "Keep one question...", the end of 62, the caption's last sentence and the second switch in 266.
5. Fix the pseudo-cleft at 202, smooth the short-sentence run at 192, and move "Afterward" ahead of "Watch it happen".
