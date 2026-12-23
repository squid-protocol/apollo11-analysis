# HN skeptic: post 6, "Landing on the Moon during a Memory Flush" (f14d1dd, round 2)

Line numbers are for `blog/04-program-alarm.md`. "Checked" means I read the passage in the downloaded source.

## 1. The top comment I'd write

> The code links, the Luminary 116 fix and the admission that their own simulation gets the alarm code wrong are better than the usual 1202 post. But the headline claim is that MIT "had a plan for a computer that ran out of room", and their own main source says otherwise. Eyles says restart protection was "primarily motivated by the possibility of hardware glitches" and "synergistically provided a means to shed computational load". That's a recovery mechanism that happened to cover overload. Also, no memory was flushed.

It adds something to the retelling: the alarm table, the restart killing the display on purpose, the fix, the Go-call count. The new frame is the weakest-supported part.

## 2. Is the thesis shown or asserted?

**Half shown.** The code does have a deliberate response to "no core sets": alarm, then software restart. That is a plan in the narrow sense. The post stretches it in five places.

1. **L47, "the programmers ... had decided"; L312, "had a plan for a computer that ran out of room".** L66 and L70 concede that the worry was mainly hardware and that nobody Garman knew of had tested an overload. The post never reconciles these. It also omits Eyles's "synergistically" sentence (checked), which is the most relevant one he wrote. Quote it in "It was built for the unknown". The true version is a better story: the plan was made for a power dip, and it turned out to cover a full queue.
2. **The ending credits the plan with the landing.** L198 says the restart "could not shed load" in P64, and L202 says Armstrong's flying ended the alarms. Then L312 says "So *Eagle* kept flying, and landed." The plan cured the overload in braking, until the display came back. In approach it bought seconds. The ending needs Armstrong in it.
3. **"As long as it doesn't reoccur, it's fine" (L192).** It reoccurred four times. Every commenter will ask, and the post doesn't answer. Garman does, on the same page (checked): "if it doesn't reoccur too often, we're fine", and the vehicle was stable. One clause fixes it.
4. **"Nobody had told the two men in the cockpit" (L47).** The source is Aldrin alone, "as best I can recall", about which alarms were Go. It says nothing of Armstrong, or of the restart design. L78 hedges properly; L47, L37 and L312 do not. Suggest: "Aldrin said later that nobody had told him."
5. **The slots explanation gives the wrong alarm.** L123 says unfinished navigation passes took every slot. Each pass also holds one of five VAC areas, so passes alone would run out of those first and give a 1201. The post's own fold (L256-258) says a 1202 needs at least three small jobs. Add to L123: "Small jobs waiting their turn took the rest."

## 3. Method and numbers

- **The 10% claim is cherry-picked (L304, L308).** The cited Goddard table (checked) has two relevant rows. Average CPU is 30% at launch, as quoted. **Deadlines is 10% at launch.** Eyles's margin is the spare part of a two-second cycle, so someone will say Apollo met the modern guideline. Give both rows, and soften "is considered bad". The owner's opinion survives; the footnote as it stands doesn't.
- **"Even on a good day ... half a breath away" (L308)** is unsupported. Eyles says that when jobs finish as fast as they are scheduled, average slot use stays roughly "steady". Ten percent spare is thin, but it does not overflow.
- **The emulator is disclosed honestly, with three gaps.** The body admits the hand-set workload, the tuned number and the wrong codes, which is more than most would.
  - It is a scheduler model. HN hears "emulator" and expects yaAGC running Luminary. Say in the body that it does not run the flight code.
  - "None comes after P66" (L250) is offered as a match, but P66's 18% spare is a guess that exceeds the 13% drain. The result is built in. Say so.
  - The body's "matches the timing of the alarms well" needs the fold's qualifier beside it: the key presses are supplied.
- **Methods page error.** It says "All five codes wrong". The third flight alarm was a 1201 and the model gives 1201, so four are wrong. The draft's hidden note, "Alarm-code miss 0/5", needs the same check.

## 4. The modern comparisons

- **Thread pool, full request queue (L62): apt.** A fixed pool filled up because work arrived faster than it finished.
- **Out-of-memory error (L62): poor.** The shortage was processor time; the full slots were the symptom. Cut it. Embedded readers would think first of a watchdog reset.
- **Chaos Monkey (L68): content marketing.** "The same habit" is wrong. MIT pushed the button in a simulator, while Chaos Monkey is known for killing servers in production. It also sits just before the admission that overload was never tested, which it blurs. Cut the sentence and its source entry. The button anecdote is stronger alone.

## 5. The title

**"Flush" holds up; "memory" does not.** Eyles writes "flushed the Executive queue" and Garman says "Flush everything, clean it out" (both checked). But L45 says the computer flushed its queue of jobs, and L60 says every other stored number survived. The body contradicts the title without noticing. The title is the owner's, so repair it in the body, at L45: "The flush emptied the job slots and their scratch space. The rest of memory was left alone." Quoting Garman's "Flush everything" would give the title a 1969 witness.

## 6. AI tells

Openers of the 28 visible prose paragraphs, my classification: 11 narrative, person or source; 5 short topic claims; 3 "today/every computer" generalizations; 2 signposts; 2 imperatives; 1 pseudo-cleft; 4 other. The flight sections read human. The tells cluster in the new framing.

| Line | Phrase | Tell | Plainer |
|---|---|---|---|
| 47 | "Every computer can run out of room. Somebody has to decide beforehand..." | grand generalization | Start at "The programmers at the MIT Instrumentation Laboratory had decided beforehand what the computer would do when it ran out of room." |
| 47 | "Nobody had told the two men in the cockpit." | dramatic kicker | see 2.4 |
| 49 | "Keep one question in mind as you read." | instructing the reader | Cut; begin at "Suppose". |
| 62 | "The questions haven't changed. How will..., what can..., and what has to...?" | TED line plus a question triplet | Cut both sentences. |
| 74 | "Houston's half of the plan came out of a rehearsal that went wrong." | summary topic sentence | "A few months before the flight, a computer alarm came up in a simulation, and..." |
| 119 | "The descent could not spare 13%." | short topic claim | Cut; the paragraph shows it. |
| 186-200 | "the plan works" / "the plan buys time" / "takes the load off" | tidy three-act headings | "Braking: two alarms", "Approach: three alarms in 40 seconds", "Armstrong takes over" |
| 202 | "What ended the alarms was the way Armstrong chose to fly." | pseudo-cleft, banned by house rules | "The alarms ended when Armstrong changed how he was flying." |
| 312 | "This is engineering that uses the hardware right up to its limits, and it is why..." | closing moral | Keep only "The Apollo missions impress me", if the owner wants it. |
| 312 | "Nobody in the cockpit had known what a 1202 was, but the program did." | mirrored callback | Cut. |

"That is intense" and "on the fence" sound like a person. Leave them.

## 7. What earns respect

- Line-linked code, and the later program's fix with "MANIC RR CDUS".
- "The model did not predict the alarms."
- The myths fold, especially the two explicit Go calls.
- Disagreements between the Mission Report and Eyles left visible.
- An author willing to say "I am on the fence".

## 8. What to cut

1. Chaos Monkey, and L62 after its first sentence.
2. The six-instruction `NORRGMON` fold: good material, wrong post. The bug post could own it.
3. Most of "Afterward" paragraph 1; the second switch is a side road.
4. The heart-rate clause and half its footnote.

## 9. Top five fixes, ranked

1. State the thesis as the evidence has it: a plan built mainly for hardware trouble that also covered overload. Quote Eyles's "synergistically".
2. Give the Goddard Deadlines row (10%) beside the 30%, and soften L308.
3. Make the ending agree with the approach section: the restarts bought time, and Armstrong's switch ended the alarms.
4. Answer "as long as it doesn't reoccur", and limit "nobody told them" to what Aldrin said.
5. Cut Chaos Monkey and the "questions haven't changed" lines, and add the sentence that squares "memory flush" with memory surviving.
