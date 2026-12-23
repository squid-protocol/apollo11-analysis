# Expert review, round 2: "Landing on the Moon during a Memory Flush"

Draft at f14d1dd. Two hats: AGC historian; flight-software reliability engineer. Line numbers are the draft's. Code is Luminary 099 at b2608ca. MR = Apollo 11 Mission Report, pages read as images.

## 1. Verdict

The one story now reads clearly, and its core is true: a full job table led by deliberate code to a software restart, and Houston had ruled on it before flight. It overstates in two places, what survived the flush and what the crew had been told, and it leaves out the two source sentences that best define how far the plan really went.

## 2. Errors

### Definite

1. **L60, "every other stored number survived the flush."** False. The same routine zeroes or resets many stored values: the waitlist, display table, current verb and noun, monitor, extended-verb flag, FLAGWRD4 and radar mode bits (FRESH_START_AND_RESTART.agc:441-586). Working values in the abandoned core sets and VAC areas are lost too.
   Fix: "The spacecraft's position, its velocity and its landing targets were kept elsewhere in memory, and survived the flush." Post 5 (16-math, L390) has the same claim.
2. **L55-58, order of the four steps.** The code goes notice, **say so**, flush, restart. BAILOUT1 stores the code in FAILREG and sets the PROG lamp bit (ALARM_AND_ABORT.agc:71-92, 194-201) before WHIMPER jumps to ENEMA (:149-154). The order matters: the restart then deliberately leaves the lamp and code alone. Step 1 also says "raised an alarm", so the alarm appears twice.
   Fix: make "Say so" step 2, and end step 1 "If the search found none, the plan began."
3. **L78, "By Buzz Aldrin's account, the list never reached the crew."** Aldrin does not mention the list and speaks only for himself, "as best I can recall": "I was not made aware of that". **L47, "Nobody had told the two men in the cockpit,"** states this as fact for Armstrong too.
   Fix L78: "Aldrin said later that nobody had told him." Fix L47: "The two men in the cockpit had never seen it happen." The Apollo Lunar Surface Journal (ALSJ) supports that for both men: "not an alarm that they had seen during simulations". The restructure dropped that sentence. Restore it.
4. **L202, "in P66 the computer only held the descent rate."** It also navigated, ran the autopilot that followed his stick, and recomputed the throttle every second (RODTASK, `1SEC`, LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:951-958). Eyles says only that the burden was "still lighter".
   Fix: "in P66 the computer no longer steered for a landing spot; it held the descent rate Armstrong set with a switch."
5. **L209, the switch.** "Looks for a first click, and jumps to P66 if it finds one" omits the gate just above the listing. `STABL?` (:203-207) skips the test unless the autopilot is in attitude hold, and GUILDRET then zeroes the click count (:233-234).
   Fix: "Each click changed the descent rate by one foot per second. Once the autopilot is in attitude hold, the landing program looks for a click, and jumps to P66 if it finds one."

### Imprecise

6. **L304/308, the 10% margin.** The cited Goddard table also has a **Deadlines** row: 10% at launch. Eyles's figure is time left in a two-second cycle at the busiest moment, so a critic can say Apollo met it. The 30% row is an *average*. Name both in the footnote. The owner's unease can stand.
7. **L89, "The computer's counters read the mismatch as a nonsense angle."** The coupling data units, the interface electronics, misread it. The counters only counted their pulses (Eyles; MR p. 16-13).
8. **L198, "Each flush bought a few more seconds of steering."** The gaps were 25 and 15 seconds. "A few" undersells it, and "bought steering" implies steering would otherwise have stopped, which no source says. Fix: "The first flush bought 25 seconds before the next alarm, the second 15."
9. **L198, "Everything still running was essential."** Close to Eyles ("the essential software by itself left a duty-cycle margin of less than 10%"), but absolute. Fix: "The essential work alone was now too much."
10. **L62, thread pool / out-of-memory.** The full request queue is the right comparison, and post 5 already uses the 503. Out of memory is the weak one: core sets were a fixed table and no memory was being allocated. The underlying shortage was time. Fix: "Today the slots might be a pool of threads or a request queue, and the failure a server turning work away."
11. **L68, Chaos Monkey, "the same habit."** MIT pushed the button in a simulator. Chaos Monkey kills instances in *production*. "Four decades" is fine. Fix: "Netflix took the habit further, with a program that shuts down its own live servers at random." The button also tested a hardware-style restart, not an overload. The Garman paragraph covers that if it follows at once.
12. **L229, "Houston said Go five times."** Eyles, the post's main source, says Houston "called a 'go' in each case". At 102:42:41 the ALSJ has "You're Go. (Long Pause) Roger. 1202. We copy it." Say that Eyles differs. The methods table omits that "You're Go".
13. **L37.** ALSJ marks "It's a 1202" as said to Houston, so "Then, to Houston" is misplaced. "The computer's own table" is a comment in the program listing.

## 3. Could not verify

- Whether any onboard document listed 1202. This is another reason to soften "nobody had told".
- Larson's thumbs-up, beyond Eyles.
- That Armstrong's change of mode *ended* the alarms. It is Eyles's inference ("forestalling the next alarm"). It is sound; attribute it.

## 4. Spot checks

| Check | Result |
|---|---|
| Eight core sets of 12 words (ERASABLE_ASSIGNMENTS "EIGHT SETS OF 12 REGISTERS EACH"; count 7 to 0) | Pass |
| Every new job searches for a slot; 1201 and 1202 both go to BAILOUT1 (EXECUTIVE.agc:138-213) | Pass |
| Flush frees all core sets and VAC areas (:516-538) | Pass; it also clears timed tasks |
| Restart from last checkpoint, for groups with a phase recorded (:332-343) | Pass |
| `KILL MONITOR`, line 559 | Pass |
| Eyles "turned off and back on", "pushed the button randomly", "could not shed load" | Pass |
| Garman p. 23, overload / unknown problem | Pass |
| Five alarm times, P64, attitude hold, P66, landing (MR Table 5-I) | Pass |
| Two ascent checklist changes (MR p. 13-1) | Pass |
| "Within a few beats every slot was taken" | Pass. A new SERVICER takes a later VAC area, whose address raises its priority word, so it preempts the old copy (EXECUTIVE.agc:154-158, 197-204). A small shortfall therefore leaves a stub every beat. |
| `NORRGMON` listing | Pass |

The last-but-one row contradicts post 5, L353: "neither outranks the other". Check that post.

## 5. Omissions

- **The best evidence for the thesis.** MR p. 13-1: "it has been decided before flight that bailout-type alarms such as these would not prevent continuing the flight". That is Houston's half of the plan in one official sentence.
- **The best limit on it.** Eyles: restart protection "primarily motivated by the possibility of hardware glitches synergistically provided a means to shed computational load".
- **The margin was itself part of the plan.** Eyles: "we had tried to make our programs fast enough to preserve some margin against TLOSS from an unknown source" (TLOSS is stolen time). This bears directly on the sign-off question and on "Nobody there had planned for the radar".
- **The throttle-down at 102:39:31**, cut in the restructure. Eyles calls it "the best possible confidence builder". It is the visible proof that guidance survived two flushes. One sentence in "Braking: the plan works".
- "Stub" and "VAC area" (L151) are now used before either is explained.

The low-fuel light and Tranquility Base rows are no loss.

## 6. Strongest counterarguments

1. **"There was no overload plan, just a hardware-restart plan that happened to help."** Concede half. The jump from a full table to BAILOUT is deliberate, and Houston had ruled on it. The load shedding was a by-product, never tested as far as Garman knew. The section says most of this; the Eyles quotation would finish it.
2. **"The plan failed in P64; Armstrong saved it."** Concede. The restart shed nothing there. The ending says it "dropped what could be dropped" and moves to "So *Eagle* kept flying". Give Armstrong a clause.
3. **"It ran out of time, not room."** Concede in a sentence. L119-123 shows it, but the opening never says that a shortage of time became a shortage of slots.

"The plan never asked why the slots were full" is **correct** and the best line in the ending: BAILOUT1 receives only a code. It also explains why the alarms came back.

## 7. Top five fixes

1. Replace "every other stored number survived".
2. Put "Say so" second.
3. Narrow the crew claims at L47 and L78, and restore the ALSJ simulation sentence.
4. Add the MR p. 13-1 sentence and Eyles's "synergistically" and "margin against TLOSS" lines.
5. Correct P66 (L202, L209), and give Armstrong his share of the ending.
