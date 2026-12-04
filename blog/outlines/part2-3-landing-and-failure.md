# Outlines, Part 2 "The landing" and Part 3 "Failure" (posts 5-9)

Repo read: `sym-blog10` (blog/03, 04, 05 + blog/src/05, math-against-the-clock.md, article.md "Leaving the Moon", tools/eggs_data.py, tools/alarm_ladder.py, */FINDING.md). Every AGC quote below was re-checked against Virtual AGC, commit b2608ca (`live/apollo12/virtualagc/<Prog>/*.agc`; github.com/virtualagc/virtualagc), including Colossus237, Colossus249 and Luminary178 for post 9; quotes are copied from that text, and `##` lines (transcriber notes) are left out. "L" = Luminary099, "C" = Comanche055. Line numbers are Virtual AGC's.

Three fact problems turned up in the drafts. Each is flagged where it occurs:
- **Post 5, REDOCTR.** Draft 03 §6 says the software restart "adds one to a restart counter, REDOCTR (line 206)" (draft 03's mirror line; Virtual AGC 215). It does not. `GOPROG INCR REDOCTR` (L FRESH_START_AND_RESTART.agc:215) sits on the hardware-restart path ("COMES HERE FROM LOCATION 4000, GOJAM.", L FRESH_START_AND_RESTART.agc:212). The software restart that 1201/1202 use enters at `ENEMA` (:290-292 → GOPROG2A → GOPROG3) and skips it.
- **Posts 5 and 7, checkpoint count. RESOLVED 2026-12-03:** 120 `TC PHASCHNG` + 10 `TC 2PHSCHNG` + 1 `TC PHSCHNGA` = 131 in 21 files (not 1 NEWPHASE). Draft 03's 120 counts PHASCHNG alone; draft 05's 131 counts all three. Comanche: 138 on the same rule.
- **Post 5, Kepler "sliced".** The Comanche warning (C CONIC_SUBROUTINES.agc:136-138) says the callers CSMCONIC/LEMCONIC "GUARANTEES NO INTERRUPTS". In practice this is a lock: the callers go through `INTSTALL` (C INTEGRATION_INITIALIZATION.agc:540-542), which waits if integration is busy. It is not an interrupt inhibit, so "slicing allowed, sharing not" still stands. Say "one job at a time", not "no interrupts", and verify what INTSTALL does before publishing (OPEN).

---

## Post 5. Math Against the Clock

**OWNER EDITS (review doc, 2026-12-03 evening; follow these over anything below):**
- DECIDED: title "Math Against the Clock".
- Owner: say it plainly up front: the computer loops every 2 seconds, but one calculation can need 4 seconds. How do you fit it? That is the post's question; the Lambert hook sets it up.

**Recut 2026-12-03 (proposal for the owner).** This post merges the old post 4's timing half (the conic price list, the Kepler search and its twenty-try cap; from `math-against-the-clock.md`) with the old post 5, "Math in Slices" (from draft 03 plus 02's scheduler section). They were one story told twice: post 4 showed the prices and handed over a one-paragraph "why the time mattered" bridge; post 5 opened by linking back to those prices to explain why they were written. Now one post carries the thread: price → the beat it had to fit → slices → what happened when the slices ran out. Post 4 keeps the bits (fixed point, recipes, Encke). The previous outlines are in git at a8d0942.

### 1. Title / subtitle
- Title: **Math Against the Clock** (the owner's original title for the math piece; it now names the whole thread). Alternatives: "Every Calculation Had a Price" (old post 4's title); "Math in Slices" (old post 5's; good as a section head for E).
- Subtitle (SUGGESTION): "Every calculation priced in seconds, cut into slices around a two-second beat, and thrown away on purpose when the slices ran out."

### 2. Message / takeaway
- **Message:** Long math was priced in seconds because it had to fit, in slices, around a navigation beat that never waited; when the slices ran out, the computer threw work away on purpose and kept only what had left a checkpoint.
- **Reader takeaway:** "The programmers wrote the cost of each calculation into the code, capped the number of tries, and let urgent work cut in between any two steps. The computer ran the most urgent job first and had a planned way to throw work away when it was overloaded. That's what 1201 and 1202 meant: no room left, so start over from the checkpoints."

### 3. Opening (hook)
- **Primary:** the Lambert comment pair, a mathematician's guarantee beside a stopwatch.
  - `# LY .105 SECONDS FOR INITIALIZATION, .069 SECONDS FOR FINAL COMPUTATIONS, PLUS .205 SECONDS FOR EACH ITERATION.` (L `CONIC_SUBROUTINES.agc:193`; the line before ends "THE AGC COMPUTATION TIME IS APPROXIMATE-")
  - `TWENTY ITERATIONS ARE SUFFICIENT TO SOLVE ALL PROBLEMS INCLUDING THOSE WITHOUT GUESS.` (line 226)
  - Arithmetic: .105 + 20 x .205 + .069 = 4.274 s, "at most about 4.3 seconds". Key sentence: "Twenty iterations is four seconds, on a computer that had to fly the spacecraft every two."
- **Then turn** to the clock that never waits: `CA 2SECS # WAIT TWO SECONDS FOR READACCS` (L SERVICER.agc:82). The post's question: one processor, a beat that never waits, a four-second calculation. How do you share?
- **Alternative** (draft EDITOR note): the DSKY's COMP ACTY light flickering during descent. Needs a source (crew debrief or ALSJ commentary), so it is OPEN.
- **Alternative B:** the interpreter's sentence `CCS NEWJOB # SEE IF A JOB OF HIGHER PRIORITY IS` / `PRESENT, AND IF SO, CHANGE JOBS.` (L INTERPRETER.agc:92-93), "the sentence the computer said to itself before every vector instruction". Calling it the most-executed line is an unchecked claim, so do not say that.

### 4. Paragraph outline

**A. The short version** (old 5 §A, extended)
- ¶1. One summary box: every long calculation had a price in seconds; one processor, many jobs, one rule: take turns by rank. Long math runs in the gaps, in slices. Every waiting job needs a slot. When the slots run out you get alarm 1202 (no core set) or 1201 (no VAC area), then a planned restart from checkpoints, in a fraction of a second. Drop "slower than a modern pocket calculator" unless sourced. Machine figures belong to post 1: link, don't restate.

**B. The price list** (old 4 §A)
- ¶2. Lambert's problem in plain English: what velocity gets me from here to there in a given time (the hook's routine).
- ¶3. Kepler, the routine that predicts where a spacecraft will be: `# GUESS, XKFPNEW.  THE AGC COMPUTATION TIME IS APPROXIMATELY .061 SECONDS FOR INITIALIZATION, .065 SECONDS FOR THE` / `# FINAL COMPUTATIONS, PLUS .083 SECONDS FOR EACH ITERATION.` (L lines 95-96; "XKFPNEW" [sic]: Virtual AGC reads XKFPNEW too, and so does Comanche's copy (`Comanche055/CONIC_SUBROUTINES.agc:100`); the variable is XKEPNEW (line 113); mark [sic]). **This post is the one home for this quote** (post 2 links here).
- ¶4. The whole conic price list. Every subroutine in the section is priced (L `CONIC_SUBROUTINES.agc`): Kepler (.061 + .083/iteration + .065; 95-96), Lambert (.105 + .205/iteration + .069; 192-193), Time-theta ".292 SECONDS" (311), Time-radius ".363 SECONDS" (420), Apsides ".103 SECONDS" (537). Section headers: `PROGRAM DESCRIPTION - TIME-THETA SUBROUTINE` (293), `TIME-RADIUS` (395), `APSIDES` (519). **Figure: a "receipt"** listing each routine and its price, with a bar against the two-second beat. The bar is the bridge to C.
- ¶5. Why a price list at all: "Designers needed to know how many seconds of computer time it would take, so they could tell whether the answer would be ready before a burn or before the crew needed a display" (from the math draft's "Why they timed it"). The rest of the post is the reason.

**C. A clock that never waits** (old 5 §C)
- ¶6. Waitlist tasks: tiny timed routines fired by a hardware clock. They jump ahead of every job and get out fast.
- ¶7. READACCS, every two seconds (the hook line). It reads the accelerometers, then hands the real work to a job: `CA PRIO20` / `TC FINDVAC` / `2CADR SERVICER # SET UP SERVICER JOB` (L SERVICER.agc:106-109).
- ¶8. How tight the timing was: READACCS nudges its own timer so the autopilot's interrupt falls "APPROXIMATELY 70 MILLISECONDS" later, "SO THAT THE PAXIS / RUPT WOULD NOT OCCUR SIMULTANEOUSLY / WITH ANY OF THE 8 SUBSEQUENT R10,R11 / INTERRUPTS" (L SERVICER.agc:88-97).
- ¶9. The seed sentence: READACCS ran on time whether or not the last SERVICER had finished. "That is the seed of every alarm in this story."

**D. Taking turns by rank** (old 5 §B)
- ¶10. Every job had a priority number. The Executive ran the highest-priority ready job. A newcomer took over only if it ranked **strictly higher**, and only when the running job checked in. Source: L EXECUTIVE.agc:197-200 ("THIS INDEX INSTRUCTION INSURES THAT THE / HIGHEST ACTIVE PRIORITY WILL BE COMPARED / WITH THE NEW PRIORITY TO SEE IF NEWJOB / SHOULD BE SET TO SIGNAL A SWITCH.").
- ¶11. The landing's job list by rank, as a small ladder graphic. SERVICER 20 (biggest, so lowest; it gets what is left). 1/GYRO 21 ("PRIO GREATER THAN SERVICER", L IMU_COMPENSATION_PACKAGE.agc:111). Keystrokes and displays 30 (`CHRPRIO OCT 30000 # EXEC PRIORITY OF CHARIN`, L PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:3428). Radar reads 32. The orbit display job at 7 (`CAF PRIO7 # LESS THAN LAMBERT`, L R30.agc:275): math ranked against other math. Do NOT give the full descent job table: post 6 owns it.
- ¶12. Plant the paradox, payoff in post 6: looking at a number on the display (30) outranked flying the spacecraft (20). One sentence, then a link.
- ¶13. One-sentence foreshadow: "The other way to share a processor is a timetable. Section H comes back to why MIT didn't."

**E. Long math in slices** (old 5 §E + old 4 §D: the search and its cap now sit beside the slicing that made the cap matter)
- ¶14. The yield point before every interpretive instruction: `CCS NEWJOB` (L INTERPRETER.agc:92-93). A Lambert or Kepler solve can pause between any two vector operations, mid-iteration, and resume intact. The pausing is cooperative: the code checks a flag; the hardware does not force it off.
- ¶15. Basic (machine) code gets no automatic yield points and must check NEWJOB itself; outside the Executive and interpreter Luminary does that in a handful of places, e.g. L R30.agc:281 (`CCS NEWJOB # WITHOLD V16 N44 UNTIL FIRST ORBIT CALC` [sic: WITHOLD]) and L P20-P25.agc:2720. The design rule: keep basic code short, put long math in the interpreter where it can be cut into pieces (post 2 explains the interpreter).
- ¶16. What a slice looks like inside Kepler. Kepler's equation has no closed form, so it is solved by search on a universal variable x (circles, ellipses, hyperbolas alike). Each pass of `KEPLOOP		DLOAD	DSQ` (line 711) turns x into a flight time with an 8th-degree series (`DELTIME`, line 876; link post 2, which opens on it; post 4 for POLY), compares with the time wanted, and pulls in one side of a bracket: `STORE	XMAX		# MOVE MAX BOUND IN` (line 744) or `STORE	XMIN		# MOVE MIN BOUND IN` (764). Stops when the time error is under EPSILONT. Every pass can be interrupted.
- ¶17. Budget rule 1: a good first guess is worth more than a faster algorithm; pass the last answer; a bad one is replaced "BY KEPLER TO A POOR BUT VALID GUESS." (`CONIC_SUBROUTINES.agc:118`).
- ¶18. Budget rule 2: a hard cap. Back to the hook: "TWENTY ITERATIONS ARE SUFFICIENT ..." = at most about 4.3 s. Now the reader can see why a cap matters: a search that might run forever on a machine that is paused every two seconds is a search whose answer may never be ready.
- ¶19. Slicing yes, sharing no. The Luminary section rule: "THE CONIC SUBROUTINES CANNOT BE ALLOWED / TO INTERRUPT EACH OTHER.  IT IS UP TO THE USER TO GUARANTEE THIS CONDITION." (L `CONIC_SUBROUTINES.agc:64-65`), and the Comanche warning in full: "KEPLER MUST NOT BE CALLED DIRECTLY SINCE AN INTERRUPTION OF IT WOULD DESTROY THE ERASABLES IT NEEDS TO COMPLETE / THE INTERRUPTED JOB.  THEREFORE THE USER MUST CALL CSMCONIC OR LEMCONIC WHICH GUARANTEES NO INTERRUPTS AND WHICH / ALSO CALLS KEPPREP TO COMPUTE A GUESS OF XKEPNEW." (C CONIC_SUBROUTINES.agc:136-138). Use one, probably Luminary's (Apollo 11 LM is the series' main program). Kepler kept its working values in fixed places, so only one job could be inside it at a time. Caveat: INTSTALL is a lock (see OPEN), so say "one job at a time", not "no interrupts".
- ¶20. **Interactive, first use: the emulator** (`emulator/index.html`), with the Kepler solve visible. Emulator data (keep the old table: Coasting / Powered descent / Overload; 0.28 s of math stretches to 1.0 s of clock time; under overload it never finishes, "9 thrown away by restarts"). Key sentence: "The same 0.28 seconds of math stretches to a full second of clock time during powered descent." Things to try 1-5. **"Beat the clock"** (the old post 4's planned interactive: Kepler in a two-second bar, guess toggle, bracket closing, 28-bit option, source line per step) becomes a panel of this emulator, not a second tool: the reader watches one solve's bracket close while the scheduler cuts it into slices. See interactives below.
- ¶21. Honesty box: during the real descent no orbit job was running (Eyles's job list has none). The emulator pairs the descent beat with R30's orbit job to show slicing. The landing replay (post 6) uses the real list.

**F. Two kinds of room** (old 5 §D)
- ¶22. A waiting job needs somewhere to keep its place: a **core set**. The LM had **8** of 12 registers each: "EIGHT SETS OF 12 REGISTERS EACH" (L ERASABLE_ASSIGNMENTS.agc:395) and `COREINC DEC 12 # 12 REGISTERS PER CORE SET.` (L EXECUTIVE.agc:323). The restart frees all eight, `PRIORITY` to `PRIORITY +84D` (L FRESH_START_AND_RESTART.agc:516-524).
- ¶23. Interpreter jobs also need a **VAC area**: 5 of them, 43 words each plus a busy word, 220 words in all (`# VAC AREAS. - BE CAREFUL OF PLACEMENT-	(220D)`, L ERASABLE_ASSIGNMENTS.agc:444-455). Link post 3 (bank E1 is almost all VAC areas).
- ¶24. The two alarms, defined once for the whole series. **1201** = `OCT 1201 # NO VAC AREAS.` (L EXECUTIVE.agc:151-152). **1202** = `TC BAILOUT1 # NO CORE SETS AVAILABLE.` / `OCT 1202` (L EXECUTIVE.agc:212-213). Plain words: "more work was waiting than the computer had room to hold."
- ¶25. Sidebar, "the comment that was out of date": `CAF NO.CORES # SEVEN SETS OF ELEVEN REGISTERS EACH.` (L EXECUTIVE.agc:162), but `NO.CORES DEC 7` (:167) is a loop count, so the search checks eight. Comanche has seven, with `NO.CORES DEC 6`: the LM got one more core set and the old comment came along. Home of the myth "the AGC had seven job slots" (post 6's myth list links here; post 10 uses the comment as proof of copying, link only).

**G. When the slices run out: the alarms and the restart** (old 5 §F; the post's climax)
- ¶26. Raise navigation's work past two seconds and the next READACCS starts a new SERVICER before the old one has finished. The old copy holds its core set and VAC area. Same priority, so neither can push the other aside, and the Executive runs whichever sits in the lowest-numbered slot (EJSCAN, L EXECUTIVE.agc:393-403, with its own `TC CCSHOLE` traps, a hook for post 7). Unfinished copies pile up one per beat until a request finds no room: `BAILOUT1` (L ALARM_AND_ABORT.agc:194).
- ¶27. Emulator overload numbers: first alarm 7.7 s in, then about one every 13 s (model output, labelled).
- ¶28. The restart: losing work on purpose. BAILOUT → WHIMPER → `CADR ENEMA` (the software restart; L ALARM_AND_ABORT.agc:138-154; show 2-3 lines, post 7 owns the ladder). The restart marks every core set free (L FRESH_START_AND_RESTART.agc:516-524: `CS ZERO # MAKE ALL EXECUTIVE REGISTER SETS` / `TS PRIORITY # AVAILABLE.`). It then rebuilds only jobs that registered a checkpoint. **Fix:** no REDOCTR sentence, or "a hardware restart also adds one to a counter, REDOCTR (:215); the software restart path (ENEMA, :290) does not".
- ¶29. The checkpoint: SERVICER's first instruction is `SERVICER TC PHASCHNG # RESTART REREADAC + SERVICER` (L SERVICER.agc:184). What survives: the newest navigation pass. What is thrown away: unfinished copies, the orbit solve (all those slices), any display the crew keyed in (no checkpoint; post 6 pays this off with Noun 68).
- ¶30. **The checkpoint count lives here (one home):** 131 checkpoint calls in 21 files. State the rule with the number: 120 `TC PHASCHNG` + 10 `TC 2PHSCHNG` + 1 `TC PHSCHNGA` (confirmed 2026-12-03 by the recount and the scripts re-run; the old tool counted `TCF NEWPHASE`, a landing-guidance jump, by mistake). Comanche on the same rule: 109 + 29 + 0 = 138 (147 with its 9 `TC NEWPHASE`, which in Comanche is a real phase-table entry); draft 03's "111" matches no rule. Luminary's 9 `TC FASTCHNG` calls in the landing guidance are a specialised form; with them, 140. Every author of a critical program had to write them in by hand. Post 7 links here.
- ¶31. Warning in the code itself: `# DO NOT USE GOPROG2 OR ENEMA WITHOUT CONSULTING POOH PEOPLE` (L FRESH_START_AND_RESTART.agc:362). Optional; check it doesn't collide with post 12.
- ¶32. Key line: "The restart scheme was designed to protect against hardware glitches. On Apollo 11 it also shed an overload no one had planned for." Point to post 6 for the flight.

**H. Priority or timetable: the design choice** (old 5 §G; the closing argument)
- ¶33. Laning chose priority over a timetable (Eyles "Tales"). The boxcar quotes: "the computations must be divided up explicitly between time slices"; "worst of all, a boxcar executive is a brittle system during operation. It breaks down completely as soon as any function takes longer than the time it is allocated."
- ¶34. Tie-back to B: in a boxcar, the price list would have been a contract (every routine must finish in its slot); under priority it was an estimate (the routine finishes when it finishes, in as many slices as it takes). That is why the comments say "APPROXIMATELY". NEW framing from the merge; check it against Eyles before using.
- ¶35. The price of priority, per Eyles: it "was not deterministic in the sense that what executed when could be determined a priori".
- ¶36. **The AGC was a mix** (key paragraph): jobs ran by priority, but navigation was tied to a fixed two-second beat. The alarms come from exactly that join. The timed part kept asking for work; the priority part had no room left to queue it.
- ¶37. The third way, actually built: Variable SERVICER, LUMINARY Memo #139 (Eyles, 3 March 1970): "The READACCS task has disappeared ... Because Servicer is only one long job, not a series of jobs, it can never overlap itself." It used `PGMIN`, two seconds. It ran in ZERLINA and never flew: no `PGMIN` in Luminary 099, 116, 131, 178 or 210.
- ¶38. **Interactive, second use:** emulator "Scheduler design" switch (try-it 6). Then the three-design table (Powered descent / Apollo 11 drain / Overload by As flown / Boxcar / Variable SERVICER). Mention the "Apollo 11 drain" row's inputs (13% stolen, 10% spare) only as "the drain measured on Apollo 11, explained in the next post".
- ¶39. What the runs show, four bullets: the boxcar falls off a cliff; as flown, it bends; variable SERVICER rides it out; the boxcar protects the orbit math.
- ¶40. How far to trust the runs (condensed): boxcar is our sketch; variable SERVICER is not free (slower steering updates); one deterministic run, so read the ranking. The full assumptions table moves to the methods page.
- ¶41. Verdict sentence: "A strict timetable would have stopped producing guidance outright. A stretchable beat would have landed without alarms. The design that flew sat in between: it alarmed, then recovered."

### 5. Interactive / figures
- **Price "receipt"** (§B, NEW, static SVG, easy): conic routines and their prices against a two-second bar.
- **Emulator** (`emulator/index.html`, exists): embed in E ¶20; its scheduler-design switch is reused in H ¶38. Open: iframe vs link.
- **"Beat the clock" as an emulator panel** (to build; was old post 4's centrepiece): Kepler's bracket closing pass by pass, 0.083 s per pass, guess toggle ("start from last answer" vs "poor but valid guess"), the twenty-pass cap, the AGC source line beside each step; the scheduler view shows where each pass was cut. Engine: the ~40-line Python port of KEPLOOP from the math draft's "What we could build", ported to JS (optional 28-bit fixed-point mode, which then links back to post 4's "Pick your scale"). Recommended over a separate tool: one interactive, two zoom levels (one solve; the whole processor). If building it inside the emulator is too much, ship the emulator alone and add the panel later.
- **Priority ladder** (§D, NEW, static SVG): 7, 20, 21, 30, 32, plus Waitlist tasks "above all jobs".
- Optional: "a job's life" strip (READACCS fires, SERVICER takes core set 3 and VAC 2, is paused by a keystroke job, resumes, ends), possibly an emulator still; or the four-layer diagram (interrupts / jobs / yield points / checkpoints), each band with its code line.

### 6. Closer
- Last beat: the AGC was built to bend, not break, and it bent by throwing work away. Closing sentence carried over from old post 4 (its "every second" half): "The programmers wrote down what every calculation cost in seconds, and they built a computer that could drop the calculation when the seconds ran out." Bridge: "On 20 July 1969, about seven minutes above the Moon, it had to." Link to post 6.

### 7. Owns / links out
- **Owns:** Kepler and Lambert timing comments (.061/.083/.065; .105/.205/.069; twenty iterations; at most ~4.3 s); the full conic price list; KEPLOOP's bracket search, POOR BUT VALID GUESS; the Executive and priority rule; Waitlist and READACCS; the interpreter yield point; the conic one-job-at-a-time rule; core sets (8 LM / 7 CM, the stale comment); VAC areas (5, 220 words); the meaning of 1201/1202; the restart (BAILOUT→ENEMA, frees core sets, checkpoint survivors); PHASCHNG and the **131 checkpoints in 21 files**; the boxcar / priority / variable SERVICER comparison; Memo 139; the emulator and "Beat the clock".
- **Links out:** post 4 (fixed point, POLY, the 28-bit scales behind Beat the clock's fixed-point mode); post 6 (the flight, Noun 68, the 13% drain, the full descent job table); post 7 (the alarm ladder, CCSHOLE); post 2 (the interpreter, DELTIME); post 3 (VAC areas in bank E1); post 1 (machine size).

### 8. Moves out
- The "At a glance" rows of draft 03 for Kepler .061/.083 and Lambert .205: now this post's own §B (no longer a link).
- The "Display outranks navigation" factoid: stays as the ¶12 setup; post 6 owns the payoff.
- Draft 03 §8 "What the emulator assumes" table, the priority-check simplification, and the 4.3 s arithmetic → methods page.
- Machine specs (word size, cycle time), if anyone adds them → post 1.
- math-against-the-clock.md: its timing half (price list, Kepler search, "Why they timed it" layers 1-4, the slot table) lands here; its fixed-point and approximation half goes to post 4. The repo-root file stays as the owner's earlier standalone article until the series replaces it (OWNER: retire it, or keep it as a "director's cut" link?).

### 9. Ideas and gaps
- **OPEN, fix:** the REDOCTR claim (see the top of the file).
- **RESOLVED 2026-12-03:** the 131st call is `TC PHSCHNGA`, not `NEWPHASE` (alarm_ladder fixed on vagc-tools). Comanche: 138 on the same rule.
- **OPEN:** INTSTALL semantics (lock, not interrupt inhibit). Read C INTEGRATION_INITIALIZATION.agc INTSTALL before writing ¶19.
- **OPEN:** source for the COMP ACTY hook, or drop it.
- **OPEN:** does any code or document show a Lambert solve actually hitting the twenty-pass cap in flight? If not, call it the budgeted worst case.
- **OPEN (draft):** a boxcar cut-off rule reviewer; re-run the data table if the emulator changes.
- **OPEN, length:** this is now the series' longest outline (41 beats, two interactive uses). If it reads long in draft, the cleanest cut is §H (the design comparison) as a short follow-on or a methods-page appendix, not a return to the old split: the old split broke the price list away from the reason for it.
- **NEW:** ¶34, price list as estimate (priority) vs contract (boxcar). Check against Eyles.
- **NEW:** the "POOH PEOPLE" warning (¶31); the EJSCAN `TC CCSHOLE` lines (hand-off to post 7).
- **NEW, idea:** a "slice counter" overlay in the emulator (data exists as "pieces per solve"); folds naturally into the Beat the clock panel.
- Editor's modern-parallel paragraph (fixed partitions vs rate-monotonic): keep out unless sourced. If sourced, it fits after ¶41.

---

## Post 6. Program Alarm

### 1. Title / subtitle
- **Program Alarm** (keep). Subtitle (keep): "The Apollo 11 landing, second by second: what overloaded the computer, why it kept flying, and how close it came."

### 2. Message / takeaway
- **Message:** During the landing, a radar switch and a power-supply flaw stole time from the computer until it overflowed, and it kept flying because it was built to drop work and restart.
- **Reader takeaway:** "The 1202 alarms weren't a crash or a crew mistake. A radar that wasn't even needed was stealing about 13% of the computer's time because of a power-phase flaw. The computer kept throwing away extra work and restarting, the ground said Go, and Armstrong's manual flying lightened the load enough for the alarms to stop."

### 3. Opening (hook)
- **Cold open on the voice loop** (ALSJ): Armstrong at 102:38:26, "Program Alarm."; 102:38:30, "It's a 1202."; 102:38:42, "Give us a reading on the 1202 Program Alarm." Then place the **egg "1202: the alarm heard on the way down"** right here: the table entry the crew's code pointed to, `# 01202	      *	EXECUTIVE OVERFLOW - NO CORE SETS		EXEC` (L ASSEMBLY_AND_OPERATION_INFORMATION.agc:976). One sentence: what the code meant is in post 5; what caused it is this post.
- Alternative (draft EDITOR): open on the rendezvous radar, "an instrument for finding the mothership, switched on during a landing it had no part in." Use it as the hook of section B instead.

### 4. Paragraph outline

**A. The short version**
- ¶1. Five alarms (1202, 1202, 1201, 1202, 1202) in 4 min 36 s (102:38:22 to 102:42:58, Mission Report Table 5-I, p. 5-13). Each time: drop everything, restart the essential work from a checkpoint (link to post 5), keep flying. Mission Control said Go. Landing at 102:45:40, **4:17:40 PM EDT**.
- ¶2. Cause in one sentence: a radar switch in a reasonable position plus a power-supply flaw nobody had fixed. Trigger: a display Aldrin called up to check the landing radar.

**B. The setup: a switch, and a flaw on paper** (draft §1 + factoids)
- ¶3. The rendezvous radar had no job during the landing. It was on so it would be warm for an abort back to orbit, with its switch in AUTO to keep the antenna from moving uselessly (Eyles).
- ¶4. The mechanism: angle sensors → coupling data units → count pulses. In LGC the computer's own 800 Hz supply powered them. In AUTO/SLEW another assembly's did: "frequency locked", not "phase synchronized" (Eyles, interface document). The phase depended on the instant of switch-on. Found in LM-3 launch-site testing, documented, never fixed (Eyles).
- ¶5. The drain: up to **6,400 pulses per second per angle**, each costing one memory cycle, **11.72 µs** (Mission Report §16.2.5). Full rate is about 15%. Eyles's team assumed 13%; Grumman later measured at most **13.36%** (Eyles). "Nothing in the software could see this happening. Time simply vanished."
- ¶6. Not a checklist error (Eyles, 2004): the switch settings "should not have caused any problem". The fault was in the interface document. (The myth list below links back here.)

**C. The jobs in the descent** (draft §2)
- ¶7. The descent job table (draft §2, keep, with code links): SERVICER 20, MAKEPLAY 20, 1/GYRO 21, CHARIN 30, MONDO 30, LRHJOB/LRVJOB 32 ("ABOUT 95MS" sleep, L SERVICER.agc:1546; "ABOUT 500 MS", L SERVICER.agc:1493), HIGATJOB 32. The Mission Report / Eyles spare-time ladder: over 15% in braking; about 13% with radar data; 10% or less with Noun 68 up; under 10% in P64 (Eyles).
- ¶8. Pay off post 5's paradox: MONDO, the job that refreshed Noun 68 every second (`MONDEL OCT 144 # FOR 1 SEC MONITOR INTERVALS`, L PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:2409; scheduled at `CAF CHRPRIO` / `TC NOVAC # ENTER EXEC REQUEST FOR MONDO`, :2398-2399), ranked 30, above navigation's 20. Watching the radar outranked flying.

**D. The sequence** (draft timetable; this post's spine)
- ¶9. Replay embed first (see interactive), then the timeline table, kept whole and split into three acts with short prose between them, so it reads as story, not a log:
  - **Act 1, braking (P63):** 102:20:53 landing radar on → 102:33:05 ignition (RR already in AUTO, draining ~13%) → 102:36:57 yaw → 102:37:51 landing radar data good → ~102:38:05 Aldrin keys V16 N68 (approximate; Eyles "about five minutes into the burn") → **102:38:22 first 1202**; the restart drops N68 and the display returns to N63 → crew calls → 102:38:53 Duke "We're Go on that alarm." → ~102:38:47 N68 again (approximate) → **102:39:02 second 1202** → 102:39:14 Aldrin: "Same alarm, and it appears to come up when we have a 16/68 up." → 102:39:31 throttle recovery on schedule: guidance is working.
  - **Act 2, approach (P64):** 102:41:32 high gate (redesignation logic leaves <10% spare even with no display) → **102:42:18 1201** (place the **egg "1201: its sibling"** here: `# 01201	      *	EXECUTIVE OVERFLOW - NO VAC AREAS		EXEC`, L ASSEMBLY_AND_OPERATION_INFORMATION.agc:975) → Duke 102:42:25 "Roger. 1201 alarm. We're Go. Same type. We're Go." → **102:42:43, 102:42:58 the last two 1202s** (at about 770 ft, sinking 27 ft/s, Eyles).
  - **Act 3, Armstrong flies (P66):** 102:43:09 redesignation → 102:43:13 attitude hold past a boulder field (Eyles 102:43:08, 650 ft) → 102:43:22 P66 (Eyles 102:43:20, 430 ft). Place the **egg "Computer or human lands it"**: `CA RODCOUNT # NO. HAS THE ROD SWITCH BEEN "CLICKED"?` / `BZF GUILDRET # NO. CONTINUE WITH AUTOMATIC LANDING.` / `TCF STARTP66 # YES. SWITCH INTO THE ROD MODE.` (L LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:214-217; egg line 216). Then 102:44:28 low-fuel light → **102:45:40 "Contact Light."** → 102:45:58 "Houston, Tranquility Base here. The Eagle has landed."
- ¶10. Times: MET plus EDT, per README rules. Mark the ALSJ times as "can run several seconds off".

**E. Why it piled up, and why it fixed itself** (draft §3-4, cut to the flight-specific part)
- ¶11. Stubs: Eyles's word for the unfinished SERVICER copies. One paragraph only. The mechanism (READACCS doesn't wait, copies hold slots) is post 5's; link there with "as in Math in Slices".
- ¶12. The restart on the day: it freed every slot and rebuilt the newest SERVICER. The Noun 68 job had no checkpoint, which is **why the crew saw the display jump back to Noun 63**: visible evidence of the restart. Eyles: "the problem fixed itself."
- ¶13. Why the alarms came back in P64 and stopped in P66: P64's redesignation logic is heavier; attitude hold and P66 are lighter. Armstrong's own flying took load off the computer. Precision: he flew 2 min 18 s in P66 (Mission Report; Eyles says 2 min 20 s); the last alarm came 2 min 42 s before touchdown.

**F. The people on the ground** (factoids → prose)
- ¶14. Steve Bales, 26, guidance officer. He had taken part in a review that judged 1202 a "go" unless it occurred too often or the trajectory went wrong (Eyles).
- ¶15. Jack Garman's own account (JSC oral history, 27 March 2001, pp. 21-25): a handwritten list of every alarm "under the glass on the console"; Bales asked "What is it?"; Garman: "As long as it doesn't reoccur, it's fine"; Bales, looking at the rest of the data, made the call.
- ¶16. Russ Larson's thumbs-up, "too scared to speak": attributed to Eyles only (OPEN). Armstrong's heart rate from 120 to 150 (Eyles, citing post-flight data).
- ¶17. NEW, connective sentence: the list under the glass is the human half of post 7's alarm table. Each code had been decided in advance; Garman's job was to read the decision. Link to post 7.

**G. Model versus flight** (draft §6)
- ¶18. The replay is never told when to alarm. All five model alarms fall within about 12 s of the record, and none after P66.
- ¶19. The table (flight 1202/1202/1201/1202/1202 vs model 1201×5, with times).
- ¶20. Honest miss: the model runs out of VAC areas first; the flight mostly ran out of core sets. Each stub holds one of each, so which runs out first depends on how long small jobs hold slots, and the code doesn't time that.
- ¶21. Sensitivity: Eyles's "perhaps 13%". At 13.2% the model alarms constantly with no display, which the flight did not, so the replay uses 14.7%. "One point of spare time is the difference between a quiet computer and an alarm every ten seconds." Parameters → methods page.

**H. Afterward** (draft §7)
- ¶22. The ascent: rendezvous radar to LGC, plus two checklist changes "to prevent computer overload during ascent, as had occurred during descent" (Mission Report). Link forward to post 8.
- ¶23. Later missions: checklist change, plus a software check that zeroes the radar counters if the switch isn't in LGC (Eyles). OPEN: find it in Luminary 116/131 code (a quick grep found no obvious new comment; needs a targeted read of T4RUPT RR code, L T4RUPT_PROGRAM.agc ~1111-1146, vs 116/131).
- ¶24. Klumpp's subtler danger (LUMINARY Memo #140, 4 March 1970): "leaving the current job lurking in the background"; stale jobs could "issue attitude commands which are valid at a time considerably prior to issuance"; they could pile up in P64 without any alarm; "the LM could suddenly pitch back to around 45°." Fix flown from Apollo 13: PCR-1013 "Multiple Servicer Avoidance in P66" (Eyles). Hand-off to post 5's variable SERVICER: Memo 139 was written two days before Memo 140.

**I. Myths, checked** (keep as a box near the end)
- Telemetry view left open: no. Crashed: no. Checklist error: no (link B ¶6). Seven slots: link to post 5's footnote. 1201/1202 swapped: one line with the code link (definitions live in post 5).

### 5. Interactive / figures
- **Landing replay** (`emulator/landing.html`, exists). Embed at the top of section D, before the table, with the "never told when to alarm" line.
- **Figure, NEW, needs building:** a spare-time strip along the mission clock: % spare (15 → 13 → ≤10 → <10 in P64 → more in P66) with the five alarms as ticks and N68 keying marked. It can be drawn from the replay's own data; static SVG.
- **Figure, NEW, optional:** the three-act timeline as a horizontal band (P63 / P64 / P66) with the eggs pinned at their moments (1202 at the start, 1201 in P64, "Computer or human" at P66).
- Eyles's figures: link, don't copy (draft checkbox).

### 6. Closer
- The landing beat: "Contact Light." / "The Eagle has landed." Then one sentence of turn: the alarm was the computer doing exactly what its programmers had decided, months earlier, it should do when overloaded: keep going. Bridge: "That decision, carry on, was one of hundreds like it" → post 7.

### 7. Owns / links out
- **Owns:** the landing sequence and timeline; the rendezvous radar, the 800 Hz phase flaw and the 13%/13.36%/6,400/11.72 µs numbers; Noun 68 and DELTAH; Bales, Garman, Larson; P64/P66 and Armstrong's attitude hold; model vs flight; Klumpp Memo 140 and PCR-1013; the myths list. Eggs: 1202 (:976), 1201 (:975), "Computer or human lands it" (LLGE:216).
- **Links out:** post 5 (what 1201/1202 mean, the restart, stubs mechanism, the seven-slots footnote, Memo 139); post 7 (alarm decisions made in advance); post 8 (the ascent checklist change); post 1 (the DSKY and verb/noun, for readers who need "V16 N68" explained).

### 8. Moves out
- "1201 and 1202 swapped" detail and the EXECUTIVE line links → post 5 (keep a one-line pointer).
- Job slots row in "At a glance" (8 core sets, 5 VAC) → post 5; keep only "the computer had 8 + 5 slots (post 5)".
- Model-sensitivity parameters (14.7%, 13.2%) → methods page, with one sentence left in G.
- Draft 05 case 1 ("The computer is drowning in work"): its flight narrative is already here. Its BAILOUT/WHIMPER code → post 5 (restart path) and post 7 (ladder rung).

### 9. Ideas and gaps
- **OPEN (draft):** Larson's thumbs-up rests on Eyles alone; look in Mindell, *Digital Apollo*, or Kranz.
- **OPEN (draft):** Noun 68 keying times are estimates; say so in the table (done) or find better.
- **OPEN (draft):** check the "8½%" in Memo 140 against the scan before quoting.
- **OPEN:** code evidence for the post-Apollo-11 RR counter fix (see H ¶23). If found, quote it. A code change after the flight is a strong beat for this post and for post 11.
- **NEW:** the restart's visible symptom (N68 → N63) deserves its own sentence; it is how the crew could *see* the design working.
- **NEW:** pair the egg 1201 with Comanche's copy, which names BAILOUT (egg "also-in" C ASSEMBLY_AND_OPERATION_INFORMATION.agc:964). Optional footnote; post 12 owns the egg page.
- Keep the "Afterward" Klumpp bullet: it is the one place the series shows a *silent* failure mode. Post 7 might want to quote it; choose one home (suggest here).

---

## Post 7. Carry On

### 1. Title / subtitle
- Title: **Carry On** (agreed). Draft title "When to Give Up" retired. SUGGESTED subtitle: "For every failure they could imagine, Apollo 11's programmers decided in advance what the computer would do. Almost always, it was: keep going."

### 2. Message / takeaway
- **Message:** For every failure, the programmers decided in advance what the computer would do, and they almost always chose carry on.
- **Reader takeaway:** "Of 116 places where Apollo 11's lunar module program could raise an alarm, 68 just light a lamp and keep going. It stops only in a few places it chose. Whether it stops depends on timing, not on how bad the failure is: the same problem means 'quit' before the engine lights and 'try again in two seconds' while it burns. And when they couldn't close a hole, they wrote it down."

### 3. Opening (hook)
- **Open on the alarm table** the program carries about itself: the two legend lines, `*	INDICATES AN ABORT CODE THAT RESULTS IN A SOFTWARE RESTART.` and `**	INDICATES A MORE SERIOUS ABORT CODE THAT RESULTS IN THE / PROGRAM GOING TO R00.` (L ASSEMBLY_AND_OPERATION_INFORMATION.agc:1023-1026). Most entries in that table have **no star at all**. Hook sentence: "Most of the alarms in Apollo 11's lunar module have no star. They mean: note it, and carry on."
- Alternative: open on the one-line verdict `# SOUND THE ALARM NON-ABORTIVELY.` (L LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:818), the post's motto in the programmers' own words.
- Do **not** open on Safire; that frame moves to post 8.

### 4. Paragraph outline

**Structure change:** the draft goes in mission order through nine cases. This post goes **up the ladder**, from the mildest answer to the most drastic, using the chosen cases as the rungs. The ladder table is the spine (shown early as an overview, revisited at the end with counts). Cases kept: 2, 3, 6, 7, 8, 9 (plus the sqrt tolerance). Case 1 → post 6 / post 5; case 4 → post 8 (owns LETABORT and the P70-P71 eggs); case 5 → post 8.

**A. Decided in advance**
- ¶1. Rope memory was woven months before launch; nothing in it could be changed in flight (draft "Before the landing" ¶2, minus Safire). So for every failure they could imagine, the programmers had to choose ahead of time: carry on, ask the crew, start over, give up the program, or wipe and start fresh.
- ¶2. The menu, once, as five plain options. Every alarm in the program goes through one of about a dozen small routines in ALARM_AND_ABORT.agc (L).
- ¶3. **The ladder overview** (table with counts, from tools/alarm_ladder.py, 116 calls from outside the alarm file; 119 counting the 3 calls inside it):
  - Lights the lamp and carries on (ALARM, ALARM1, ALARM2, VARALARM, CURTAINS): **68**
  - Asks the crew and waits (PRIOLARM): **7**
  - Drops every job and restarts from checkpoints (BAILOUT, BAILOUT1): **8**
  - Gives up the program, keeps navigating (POODOO, POODOO1): **9**
  - "Cannot happen": 1103, then gives up (CCSHOLE): **22**
  - Wipes mission state (inside the restart code): **1 check**
  - (the 116th is WHIMPER, the last step of the give-up path)
  - Key sentence: "Most answers are carry on."
  - Decide whether ¶3 shows the full table now or a simple bar (68 vs the rest) and saves the table for G. Suggestion: a bar figure here, the table in G.

**B. Rung 1: carry on** (cases 3 and 2, plus the sqrt)
- ¶4. **Case 3, overflow mid-burn.** Worst case as the crew would meet it: wrong numbers sent to the engine and steering (somber framing, per owner). Code: L LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:814-830 (EXVERT / EXOVFLOW / RATESTOP). Quote: `# IF OVERFLOW ANYWHERE IN GUIDANCE` / `#	DON'T CALL THROTTLE OR FINDCDUW` and `TC ALARM # SOUND THE ALARM NON-ABORTIVELY.` / `OCT 01410`.
- ¶5. What it does: skip the engine and steering commands, sound the alarm non-abortively, stop rotation (STOPRATE) unless the crew has attitude hold. Fly two seconds on the last good commands. Key line: "No command is better than a wrong one."
- ¶6. **Case 2, guidance with no answer: timing, not severity, decides.** The solver's limit: `MASK BIT4 # KLUMPP SAYS GIVE UP AFTER EIGHT PASSES` (L LUNAR_LANDING_GUIDANCE_EQUATIONS.agc:1362). The jump table by phase (`TCF 1406POO # IGNALG` / `WHATALM TCF 1406ALM # BRAKQUAD` / `TCF 1406ALM # APPRQUAD`, :101-103), and the two exits (`1406POO TC POODOO` / `1406ALM TC ALARM ... TCF RATESTOP`, :1422-1426; the label is spelled with letters O, `1406POO`).
- ¶7. The program's own note: `NOTE:	1406 IS A POODOO DURING THE IGNITION ALGORITHM` / `AND AN ALARM DURING THE ACTUAL GUIDANCE PHASE.` (L ASSEMBLY_AND_OPERATION_INFORMATION.agc:990-991). Before ignition: give up, because there is time for people to fix it. Burning: alarm, skip this pass, try again in two seconds. **Thesis sentence:** "The programmers gave the same failure two opposite answers, decided by one question: can anyone afford for the computer to stop right now?"
- ¶8. Even give-up gives way where it can: the square root treats a tiny negative (rounding) as zero, `# IN MAGNITUDE.  IF SO, CALL ANSWER ZERO.` / `ZEROANS CAF ZERO # FORCE ANSWER TO ZERO HERE.` (L INTERPRETER.agc:2536-2539; the threshold "CORRECTED ARGUMENT IS LESS THAN 10(-4)", :2536). A clearly negative argument → 1302, give up. A two-sentence aside.
- ¶9. Other carry-on examples, one line each, from the quiz answers: `LRPOSALM TC ALARM # LR NOT IN PROPER POS-ALARM-BYPASS UPDATE` / `OCT 511 # AND CONTINUE SERVICER` (L SERVICER.agc:786-787); 404 "THIS STAR CANT BE LOCATED IN AOT FIELD" (L P51-P53.agc:1456). Optional; if the quiz stays in the post, keep these as quiz answers only to avoid spoilers.

**C. Rung 2: ask the crew**
- ¶10. PRIOLARM: 7 places. It flashes the code and waits for one of three answers. Example: `POSALARM CA OCT523` / `CADR PRIOLARM # FLASH ALARM CODE` / `TCF GOTOPOOH # TERMINATE` / `TCF +3 # PROCEED - TRY AGAIN` (L SERVICER.agc:1647-1651), the landing radar antenna position check. The other six are rendezvous radar checks in P20-P25 (e.g. `526ALARM CAF ALRM526 # ERROR EXIT - RANGE > 400 N. MI.`, L P20-P25.agc:294-296).
- ¶11. Bridge: the most important "ask the crew" in the program is not on this ladder. It is Verb 97, "PERFORM ENGINE FAIL PROCEDURE", and it belongs to post 8. One sentence + link.

**D. Rung 3: start over** (restart; brief, linking)
- ¶12. 8 places drop every job and restart from checkpoints: 1201 and 1202 (link to post 5 for how and post 6 for the day). Others: `TC BAILOUT1 # NO ROOM IN THE INN` / `OCT 01203` (L WAITLIST.agc:348-349); 2000 (L P-AXIS_RCS_AUTOPILOT.agc:61-63); AOTMARK 1207/1211; 1104; 1210 at one of its two sites.
- ¶13. **The restart keeps the engine as it was** (moved here from draft case 1, since it is a decision about failure). After a hardware restart the code reads ENGONBIT and commands the engine on or off to match: `WOR DSALMOUT # TURN ENGINE ON` / `WOR DSALMOUT # TURN ENGINE OFF` (L FRESH_START_AND_RESTART.agc:274-288). The hardware could force a restart for eight conditions: parity, clock, voltage, a stuck loop, a missed watchdog... (MIT IL, LUMINARY Memo #225, Volante 1971). The checkpoint count is **not** restated: link to post 5.

**E. Rung 4: give up the program, keep navigating** (case 9)
- ¶14. POODOO (L ALARM_AND_ABORT.agc:155-182). Show 6-8 lines, not all 28: `POODOO INHINT` ... `CA FLAGWRD7 # IS SERVICER CURRENTLY IN OPERATION?` ... `CADR SERVIDLE # AND PROCEED TO GOTOPOOH.`
- ¶15. If SERVICER is running, it is put into its "ground" state, not killed: `TCF WHIMPER # PERFORM A SOFTWARE RESTART AND PROCEED` / `# TO GOTOPOOH WHILE SERVICER CONTINUES TO` / `# RUN, ALBEIT IN A GROUND STATE WHERE` / `# ONLY STATE-VECTOR DEPENDENT FUNCTIONS` / `# ARE MAINTAINED.` (L SERVICER.agc:435-439). Key line: "The computer stops what it was doing, but it does not stop knowing where the spacecraft is."
- ¶16. **The nine places a programmer chose to quit** (the draft table: 1406, 607, 430, 1302, 105, 1206, 1501, 1502, 1210, with the program's own words). Note 1210's split: one star in the table, a restart at one site and a give-up at the other (L IMU_MODE_SWITCHING_ROUTINES.agc:840-842 vs 855-861).

**F. Rung 5: "cannot happen", checked anyway** (case 8)
- ¶17. CCS branches four ways (positive, +0, negative, −0); every slot must be filled. In the jet logic: `TC CCSHOLE # CANNOT BE BECAUSE NEG EDOT COMPLEMENTED.` (L TJET_LAW.agc:364, block 361-365).
- ¶18. CCSHOLE → alarm 1103, "UNUSED CCS BRANCH EXECUTED" (two stars, L ASSEMBLY_AND_OPERATION_INFORMATION.agc:969), via `CCSHOLE INHINT / CA Q / TC ABORT2 / OCT1103 OCT 1103` (L ALARM_AND_ABORT.agc:183-186).
- ¶19. **22** of them: ten in the Executive (including the scheduler's own EJSCAN, L EXECUTIVE.agc:393-403, which post 5 showed), three in the interpreter, five in the display code. "They trusted their reasoning, and they checked it anyway."

**G. Rung 6: wipe and start fresh, but never touch the engine** (case 7; the deepest fall)
- ¶20. The worst case: corrupted checkpoints, so that resuming means acting on garbage. Every checkpoint is stored twice, as itself and as its complement: `GOPROG3 CAF NUMGRPS # VERIFY PHASE TABLE AGREEMENTS` ... `RXOR LCHAN # RESULT MUST BE -0 FOR AGREEMENT.` ... `TCF PTBAD # RESTART FAILURE.` (L FRESH_START_AND_RESTART.agc:299-308). Then `PTBAD TC ALARM # SET ALARM TO SHOW PHASE TABLE FAILURE.` / `OCT 1107` / `TCF DOFSTRT1` (:356-359). The table: "PHASE TABLE FAILURE.  ASSUME / ERASABLE MEMORY IS SUSPECT." (L ASSEMBLY_AND_OPERATION_INFORMATION.agc:973-974).
- ¶21. Same fall if a restart interrupts the memory self-test and memory can't be restored: `# DO FRESH START - E MEMORY MIGHT BE BAD` (L FRESH_START_AND_RESTART.agc:241, 248; block 232-248).
- ¶22. What the fresh start keeps: on-surface and near-Moon flags (draft). It does **not** turn off the engine. The crew's full fresh start (V36, L PINBALL_GAME__BUTTONS_AND_LIGHTS.agc:1036) begins `DOFSTART CAF BIT14 # INSURE ENGINE IS OFF.` (L FRESH_START_AND_RESTART.agc:74). The automatic paths enter just below it. The programmers wrote why: `TCF DOFSTRT1 # DO FRESH START BUT DON'T TOUCH ENGINE` (:392), with the MARK REJECT + ERROR RESET key check (:376-392).
- ¶23. **Thesis line, pairs with D ¶13:** "The computer may forget its programs, its checkpoints and its targets, but it will not decide on its own to shut down a burning engine. Only the crew can make it do that." This sets up post 8's decision-by-crew theme.

**H. Off the ladder: a hole left open, and written down** (case 6)
- ¶24. The worst case: a failed thruster that the computer keeps trying to use. Sixteen thrusters in four clusters of four (Engine History).
- ¶25. Quote the comment block in full (L RCS_FAILURE_MONITOR.agc:48-56), ending "THIS COMBINATION OF EVENTS SEEMS QUITE REMOTE, BUT NOT IMPOSSIBLE UNLESS THE CREW OPERATES THE SWITCHES AT HALF- / SECOND INTERVALS OR LONGER.  IN ANY EVENT, A DISAGREEMENT BETWEEN REALITY AND THE DAP MASKS WILL BE CURED IF / THE MISINTERPRETED SWITCH IS REVERSED AND THEN RESTORED TO ITS CORRECT POSITION (SLOWLY)." (Note "INCORP- / ORATED" hyphenation at :52-53; keep as is.)
- ¶26. What it shows: they found the hole, judged it remote, left it, and documented the cure. Key line: "Every team runs out of time before it runs out of failures. This one left its decision where the next reader would find it." Placing this last before the share section ends the walk on honesty, not on a mechanism.

**I. How much of the program is for failure?** (draft section, owned here)
- ¶27. Method in one sentence (code line = not blank, comment or directive; **38,675** in 90 files). Full rules → methods page.
- ¶28. The table: ALARM_AND_ABORT 137 (0.4%); FRESH_START_AND_RESTART 861 (2.2%, overstated: it also holds V37); restart tables 467 (1.2%); P70-P71 294 (0.8%); RCS_FAILURE_MONITOR 72 (0.2%); AGS_INITIALIZATION 133 (0.3%). Subtotal **1,964 (5.1%)**; with self-test 2,313 (6.0%). Plus scattered calls (131 checkpoints [link post 5] + 115 alarms, about 492 lines). Overall **6.4% to 7.3%**, "roughly one code line in 15". Undercount caveat: DVMON lives inside SERVICER.
- ¶29. Figure: a single stacked bar (93% main path, slices for the rest). NEW, needs building (tools/alarm_ladder.py has the numbers).
- ¶30. The note on P70-P71 "319 instructions" (article) vs "294 code lines" → methods page, as one sentence.

**J. Your turn: plan for the worst** (decision: **inside this post, as an interactive block**, see section 5)
- ¶31. Setup: you lead the team; 36,864 words of rope, 2,048 erasable (Virtual AGC; post 1 owns the sizes, so link and keep only the numbers needed for the game). Every hour on failure code is an hour not on guidance.
- ¶32. Part 1, decide: the 12 failures (draft list). Drop item 9 (ascent engine) or keep it with a "see post 8" reveal; suggest **replace** it with one that doesn't spoil post 8, e.g. "overflow during the braking burn" (answer: carry on, 1410). Item 1/2 overlap with B ¶6-7 is deliberate (a recall test). Since the quiz comes after the walk-through, consider moving it **before** section B as a pre-test, with reveals at the end. Owner's call; suggestion: the pre-test, because then the ladder reads as the answer key.
- ¶33. Part 2, divide 100 points; reveal the program's shares (93 / 3.4 / 0.7 / 0.9 / 0.2 / 0.8 / 0.3 / 0.9 / "testing: not in the code at all").
- ¶34. "Lines of code are not hours": the restart code is small, but every author had to understand it, and none of it could be trusted until it had been broken on purpose, in simulation.
- ¶35. Questions to sit with: keep four of the five. **Move the P01 question to post 9**: it is post 9's whole subject. Keep "who writes the failure code", "which failures go to the crew", "when do you stop adding protection (Klumpp's eight)", "which hole would you leave open".

**K. What it adds up to** (from draft "What it says about hope", first four bold points only)
- ¶36. Carrying on is the default (68 of 116). Stopping is decided by timing, not severity. The last thing to go is knowing where you are. Some holes were left open, and written down. Four sentences. The last two bullets of the draft section (Hamilton/P01 and Apollo 14) → post 9.

### 5. Interactive / figures
- **Quiz, decision: inside the post.** Build it as a small self-contained interactive (no emulator needed): 12 rows with five buttons each (carry on / ask / restart / give up / wipe), reveal per row with the code line; then 9 sliders summing to 100, revealed against the program's shares. It needs the share numbers that this post owns, which is why it should not stand alone. Exists: the draft's static table + `<details>` answers. Needs building: the JS widget. A standalone page could be offered later as a "playable" link from post 12 / the index.
- **Ladder figure** (NEW): a vertical ladder or stair of six rungs with counts (68, 7, 8, 9, 22, 1). Static SVG, from tools/alarm_ladder.py.
- **Failure-share bar** (NEW): one stacked bar, section I.
- Code blocks: generated by tools/fill_snippets.py from blog/src/05 (the template must be renamed/re-cut for the new post).

### 6. Closer
- Last beat: the line from G ¶23, "only the crew can make it do that", then the turn: there was one failure where carrying on was not an option, the computer could not help, and the only decision was the crew's. Bridge to post 8: "After the landing, there was no abort left."

### 7. Owns / links out
- **Owns:** the alarm ladder (116 calls, by routine and outcome); the alarm table and its star legend; 1406 timing-decides; 1410 overflow non-abortive; PRIOLARM; POODOO and the SERVICER ground state; the 9 give-up sites table; CCSHOLE/1103 and the 22 traps; phase-table check, 1107, DOFSTRT1 "DON'T TOUCH ENGINE"; engine state after hardware restart; RCS failure monitor's open hole; "how much of the program is for failure" (38,675 / 5.1% / 6.4-7.3%); the quiz.
- **Links out:** post 5 (restart mechanism, 131 checkpoints, EJSCAN); post 6 (1202 on the day, Garman's list); post 8 (Verb 97, the abort switches, COMFAIL); post 9 (the P01 question); post 1 (memory sizes); methods page.

### 8. Moves out
- Draft "Before the landing" (Safire) → post 8 opening.
- Case 1 → post 6 (narrative) and post 5 (restart path code). Its engine-on-after-restart block stays here (D ¶13).
- Case 4 (abort programs armed at ignition, R10/R11 switch reading, LETABORT cleared) → post 8.
- Case 5 (COMFAIL2) → post 8.
- "What it says about hope": the Hamilton/P01, Lovell, Apollo 14 and Eyles paragraphs → post 9. The ladder's AGS sentence ("a second computer ... TRW", *Computers in Spaceflight*) → post 8 (backup for guidance, not for the engine).
- Quiz item 9 → replaced (see J ¶32). Questions-to-sit-with P01 item → post 9.
- Measure rules, the 319-vs-294 note, and the `tools/alarm_ladder.py` invocation → methods page.

### 9. Ideas and gaps
- **NEW:** the opening on the alarm table's star legend. The unstarred majority is the post's message in the program's own typography.
- **NEW:** pair "restart keeps the engine as it was" (D ¶13) with "fresh start doesn't touch the engine" (G ¶22). Together they make one principle the draft spread over two cases.
- **NEW, optional:** COMFAIL's own restart point `TC PHASCHNG # 4.37SPOT FOR COMFAIL.` and priority `CAF PRIO25` (L SERVICER.agc:316-319). The engine-failure job outranks navigation (25 > 20). Better in post 8; mention there.
- **OPEN:** the "eight conditions" from Memo #225 are listed in the draft as five. Get the full list from the memo before writing "eight".
- **OPEN:** the share percentages in the quiz (3.4%, 0.7%, 0.9%...) should be re-derived from tools/alarm_ladder.py so they match section I exactly; the draft's numbers look hand-rounded (e.g. 3.4% = 2.2 + 1.2).
- **OPEN:** 1210's two sites (restart vs give-up) are correct in the draft, but re-check the counting rule in alarm_ladder.py so 1210 isn't double-counted across rungs.
- **OPEN, tone:** owner's note says somber. The ladder framing is more analytical; keep each rung's "worst case as the crew would meet it" sentence to hold the tone.

---

## Post 8. The Only Way Home

### 1. Title / subtitle
- **The Only Way Home** (agreed). SUGGESTED subtitle: "After Eagle landed there was no abort left, one engine to leave on, and 31 instructions for the moment it failed."

### 2. Message / takeaway
- **Message:** After landing there was no abort left and one engine home, and the code for that engine failing was 31 instructions.
- **Reader takeaway:** "On the way down, the lunar module could always abort back to orbit. Once it landed, the software switched that option off: there was nothing to abort to. The only way home was one ascent engine with no backup, and if it failed, the computer could only stop, ask the crew, and offer to try lighting it once more. The rest was the engine's simple design, and the two men."

### 3. Opening (hook)
- **Safire's memo** (U.S. National Archives): on 18 July 1969, two days before the landing, William Safire wrote a statement for Nixon to read if Armstrong and Aldrin could not leave the Moon. It begins: "Fate has ordained that the men who went to the moon to explore in peace will stay on the moon to rest in peace." It was never read. (Safire, "In Event of Moon Disaster", memo to H. R. Haldeman, 18 July 1969.)
- Then the turn (from draft 05): "The programmers at MIT were writing the same kind of document, in a different language." Here it narrows to this one failure.
- Tone: somber throughout (owner's note on 05). No jokes; no personality eggs.

### 4. Paragraph outline

**A. The way down had an exit**
- ¶1. During the descent, the crew could abort at any moment: fire the descent engine back toward orbit (ABORT, P70), or drop the descent stage and light the ascent engine (ABORT STAGE, P71). The abort programs: 439 lines, 319 of them instructions (article.md; methods page reconciles 294 code lines).
- ¶2. Armed at ignition: `CS FLAGWRD9 # SET FLAG FOR P70-P71` / `MASK LETABBIT` / `ADS FLAGWRD9` (L BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:458-460; block 451-460). **NEW, verified by grep:** this is the only place in Luminary099 that sets LETABORT. Every other mention clears or tests it (THE_LUNAR_LANDING.agc:305; ASCENT_GUIDANCE.agc:568-569 `DOWNFLAG # DISALLOW ABORTS AT THIS TIME.`; P70-P71.agc:345-346, :78-79, :387).
- ¶3. The switch watched on every pass of the landing display routine (R10/R11). Show the shortened block (L P70-P71.agc:78-106), with the **egg "Is an abort commanded?"** on `CA L # NO.  IS AN ABORT COMMANDED?` (:102) and its sibling `# NO. IS AN ABORT STAGE COMMANDED?` (:89).
- ¶4. Inside the abort, the first concern is an engine burning: the **egg "Abort: make sure an engine is burning"**, `CS PRIO30 # INSURE THAT THE ENGINE IS ON, IF ARMED.` (L P70-P71.agc:162). One sentence: even running away, the program's first act is to keep thrust.
- ¶5. Key line (from case 4): "The computer never decides to abort. The crew does, by turning a switch. The program's only job is to be ready from the first second of the burn, and to notice the switch whatever else it is doing." One clause on the backup: the guidance had a second computer, the Abort Guidance System (TRW, different hardware; NASA *Computers in Spaceflight*), so a dead primary computer could still fly an abort.

**B. Landing closes the exit**
- ¶6. P68, landing confirmation. The **egg "Time is not critical"**: `TC INTPRET # TO INTERPRETIVE AS TIME IS NOT CRITICAL` (L THE_LUNAR_LANDING.agc:302). Followed directly by `SET CLEAR` / `SURFFLAG` / `LETABORT` (:303-305). Show the LANDJUNK block (:292-305).
- ¶7. Interpretation (keep quiet and plain): for the first time since ignition, the code says time no longer matters. Two lines later it removes the exit. "From the surface there was nothing to abort to. Whatever happens next, the only way home is up."
- ¶8. Optional (check with post 12's owner): the egg "Remember where we landed", `COMPUTE RLS AND STORE IT AWAY` (L THE_LUNAR_LANDING.agc:314), and "Are we on the surface?" (L SERVICER.agc:208). Not assigned to this post; mention only if post 12 agrees.

**C. One engine**
- ¶9. The ascent engine had no second. Its backup was its design: pressure-fed, propellants that ignite on contact, no pumps (article.md). The guidance had a backup computer; the engine did not.
- ¶10. The weight it had to lift: the **egg "The weight leaving the Moon"**, `# 1) PREDICATED ON A LIFTOFF MASS OF` / `#    4869.9 KG (SNA-8-D-027 7/11/68)` (L CONTROLLED_CONSTANTS.agc:74-75). The ascent guidance's constant is built on that number, sourced to a document dated a year before the flight.
- ¶11. The burn: about seven minutes, **435 s** on Apollo 11 (Mission Report). And the radar lesson from the landing: for the ascent, the rendezvous radar was set to LGC, with two checklist changes "to prevent computer overload during ascent, as had occurred during descent" (Mission Report §13). One sentence; post 6 owns the story.
- ¶12. The worst case, as the crew would meet it (case 5's framing): two men on the Moon, one engine, no rescue. The command module cannot land, and no other spacecraft can reach them. If the engine stops, nothing in any program can bring it back.

**D. Counting the unhappy path**
- ¶13. Ascent guidance's own engine-failure handling: two lines, the **egg "If the ascent engine fails"**: `CA FLAGWRD8 # BYPASS DISPLAYS IF ENGINE FAILURE IS` / `MASK FLUNDBIT # INDICATED.` (L ASCENT_GUIDANCE.agc:371-372). The guidance doesn't try to fix anything; it stops talking.
- ¶14. The thrust check, DVMON, shared by every burn: about 41 instructions in SERVICER. P12 arms it: `CAF THRESH2 # INITIALIZE DVMON` (L P12.agc:62). Each pass compares speed gained with a threshold (`DVMON CS DVTHRUSH` / `AD ABDELV` / `BZMF LOTHRUST`, L SERVICER.agc:271-274). `DVCNTSET CAF ONE # ALLOW TWO PASSES MAXIMUM NOW THAT` / `THRUST HAS BEEN DETECTED.` (:280-282). After the weak passes run out, it starts COMFAIL.
- ¶15. **NEW, from the code:** how COMFAIL is started. `TC PHASCHNG # 4.37SPOT FOR COMFAIL.` / `CAF PRIO25` / `TC NOVAC` / `2CADR COMFAIL` (L SERVICER.agc:316-322). It is restart-protected and runs at priority 25, above navigation's 20 (post 5's ranks). Only one runs: `CCS PHASE4 # COMFAIL JOB ACTIVE?` / `TCF SERVOUT # YES  WON'T NEED ANOTHER.` (:313-314). While thrust is low, `# IF THRUST IS LOW, NO STEERING IS DONE` / `# AND THE DESIRED RATES ARE SET TO ZERO.` (:331-333).
- ¶16. COMFAIL itself: **31 instructions** (44 code lines: the other 13 are address and constant words), across five entry points, COMFAIL and COMFAIL1-4 (L BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc:604-654). Key number of the post. CORRECTED 2026-12-03: "44 instructions" counted lines; the independent recount and a hand check of the Virtual AGC text agree on 31 + 13. The first entry alone (COMFAIL to its `TCF ENDOFJOB`, :604-618) is 11 instructions + 4 parameter words: it sets two flags, resets DVMON, starts the clock task and puts up Verb 97; COMFAIL1-4 act on the crew's answer.

**E. Your 31 instructions** (the article's reader question, kept)
- ¶17. "Before you read it, a question for you. You have about 31 instructions. The engine is the only way off the Moon, and the computer has just seen it lose thrust. What would you write?" This could be an optional text box (no grading) or just a pause line before the code.
- ¶18. The full COMFAIL listing (article.md block, L :604-654). Annotate the margin, not the prose.
- ¶19. In plain words (article.md's three steps):
  1. Stop the thrust check from firing again and silence the guidance displays (`SET FLAG TO SUPPRESS CONFLICTING DISPLAY`).
  2. Flash Verb 97, `# 97	PERFORM ENGINE FAIL PROCEDURE` (L ASSEMBLY_AND_OPERATION_INFORMATION.agc:276). "The computer does not decide. It asks."
  3. The three answers: Terminate (end the burn program); Proceed (false alarm: reconnect the thrust check, give back the displays; COMFAIL3/4); Enter (COMFAIL2, it really failed).
- ¶20. COMFAIL2 line by line, the climax (from case 5): `TC PHASCHNG # KILL ZOOM RESTART PROTECTION` → `TC KILLTASK # KILL ZOOM, IN CASE IT'S STILL TO COME` → `CADR ENGINOF4` (`# COMMAND ENGINE OFF`) → `ADRES DRIFTDFL` (`# SET THE DRIFT BIT FOR THE DAP.`) → `TC INVFLAG # USE OTHER RCS SYSTEM` → `TC UPFLAG # TURN ON ULLAGE` → `TC TWIDDLE` / `ADRES TIG-5` → `TCF ENDOFJOB` (L :635-654). Plain: engine off, drift, switch thruster systems, settle the fuel, restart the countdown from five seconds before ignition. It tries once more.

**F. What software cannot do**
- ¶21. "That is the whole plan: notice quickly, get out of the way, ask the humans, and offer to try lighting it once more. Software cannot fix an engine." The rest of the plan was the hardware's simplicity and the crew.
- ¶22. Connect back to post 7 (one sentence): this is the one place where the computer's habit of carrying on had nothing to carry on with.

**G. Liftoff** (somber closing scene)
- ¶23. The engine worked. OPEN: the liftoff MET and EDT (Mission Report) and time on the surface. Neither is in the drafts; source both before use. Then a return to Safire: the statement was never read. End on fact, not triumph.

### 5. Interactive / figures
- **"Your 31 instructions"**: a text-entry pause before the code (no grading, optional reveal). NEW, small; or plain prose.
- **Figure, NEW:** "the unhappy path, counted". Three bars on one scale: ascent guidance's failure handling (2 lines), DVMON (~41 instructions), COMFAIL (31), next to P70-P71 (319 instructions) for the descent. It shows the asymmetry between the way down (an exit) and the way up (a plan to ask). Static SVG.
- **Figure, optional:** the Safire memo page image (National Archives, public domain; link to the exhibit page).
- The code listing should render with line numbers linked to the source.

### 6. Closer
- Last beat: COMFAIL's first entry ends with `TCF ENDOFJOB`: the program hands the decision to the crew. Then the bridge to post 9: "The whole design rested on one assumption: that the people at the keyboard would do the right thing under stress. Sometimes they did not, and the programmers had argued about how far to protect against that." → post 9.

### 7. Owns / links out
- **Owns:** LETABORT (set only at ignition, cleared on landing, disallowed after ascent); P70/P71 and the abort switches; the AGS as a guidance backup; the ascent engine (no backup, pressure-fed); 435 s ascent; DVMON; COMFAIL (31 instructions in 44 code lines) and Verb 97; COMFAIL's PRIO25/restart point; the Safire memo. Eggs: P70-P71.agc:102, :162; THE_LUNAR_LANDING.agc:302; CONTROLLED_CONSTANTS.agc:74; ASCENT_GUIDANCE.agc:371.
- **Links out:** post 5 (priority ranks, PHASCHNG); post 6 (the radar overload that drove the ascent checklist change); post 7 (the ladder; "only the crew can shut down the engine"); post 10 (article.md "Leaving the Moon" now lives here; post 10 keeps only a link); post 9.

### 8. Moves out
- From article.md: the whole "Leaving the Moon" section moves **into** this post. Post 10 keeps a one-line pointer.
- The 319-instructions vs 294-code-lines note → methods page.
- Draft 05 case 5's "435 seconds" and "seven minutes" stay here; delete from 05.
- Draft 05's "Before the landing" Safire paragraph moves here; its second paragraph ("The programmers at MIT were writing the same kind of document...") is shared: post 7 keeps the decided-in-advance idea without the Safire frame.

### 9. Ideas and gaps
- **NEW:** LETABORT is set in exactly one place (ignition) and never set again; after landing, the abort programs are off for the rest of the flight (verified by grep, Luminary099). Strong, simple fact for ¶2/¶7.
- **NEW:** COMFAIL starts at priority 25 with restart protection (¶15); the engine-failure job outranks navigation.
- **NEW:** TERMASC's `DISALLOW ABORTS AT THIS TIME.` (L ASCENT_GUIDANCE.agc:568-569), at the end of the ascent. Optional; check what TERMASC does before using it.
- **OPEN:** Safire memo, further lines (e.g. the instructions about the President calling the "widows-to-be" and the clergyman). Verify against the National Archives PDF before quoting anything beyond the first sentence.
- **OPEN:** liftoff MET/EDT and surface stay duration (Mission Report).
- **OPEN:** "pressure-fed, propellants that ignite on contact, no pumps". Needs a citation (it is in article.md without one).
- **OPEN:** the DVMON instruction count "about 41". Re-count with the same rule as COMFAIL's 31 (instructions only; parameter words separate) and state the rule on the methods page.
- **OPEN:** COMFAIL's "Terminate / Proceed / Enter" mapping to COMFAIL1/3/4/2 via `INDEX WHICH`. The article's reading is plausible, but trace `WHICH` before publishing.
- **OPEN, tone:** don't use the "Burn, baby, burn" egg here even though COMFAIL lives in that file (post 12 owns it; it would break the tone).

---

## Post 9. "Never Would Happen"

**OWNER EDITS (review doc, 2026-12-03 evening; follow these over anything below):**
- DELETED by owner: the interactives (side-by-side Apollo 8 vs Apollo 11 code viewer, "make the mistake on a DSKY"). The post has no interactive; quote the GTSCPSS guard inline as a short code block.

### 1. Title / subtitle
- **"Never Would Happen"** (agreed; Hamilton's words, 2001). SUGGESTED subtitle: "Where Apollo's programmers drew the line between guarding against a mistake in code and training people not to make it, and what happened when they guessed wrong."

### 2. Message / takeaway
- **Message:** The line between protecting against a mistake in code and training people not to make it was a guess about people under stress.
- **Reader takeaway:** "Margaret Hamilton wanted the computer to refuse a dangerous key sequence; she was told astronauts would never do it. On Apollo 8, one did. By Apollo 11 the command module's program refused it, and you can see the guard in the code. Later, on Apollo 14, the opposite happened: a fault in hardware, and the fix was people typing 61 keystrokes into a program that couldn't be changed."

### 3. Opening (hook)
- **Hamilton's daughter at the simulator** (MIT Technology Review, 2019; Hamilton, AGC History Project conference, 2001): four-year-old Lauren crashed a simulation by selecting the prelaunch program, P01, in mid-mission. Hamilton wanted protection. "Never would happen, they said." The note that went into the documentation instead: "Do not select PO1 mid course." (her spelling). Then: "It happened."

### 4. Paragraph outline

**A. The guess** (the Hamilton story)
- ¶1. Lauren and P01 (sources above). Plain explanation of P01: the prelaunch alignment program (in the CM, gyrocompassing on the pad; see ¶6 for the code).
- ¶2. The argument against protection, as reported: astronauts are trained; they would never do that. Frame the general question without a verdict: every guard costs memory, time and testing (link to post 7's quiz and share numbers), and every unguarded path is a bet on the crew.

**B. It happened: Apollo 8**
- ¶3. On the way home from the Moon, Jim Lovell keyed a star number where a program number belonged, and the computer went into P01 (Apollo 8 Flight Journal, 106:27:28). The command module lost its platform alignment, its record of which way it was pointing. The crew realigned on the stars over the next twenty minutes (AFJ).
- ¶4. OPEN: the exact keystrokes (V37E01E?) and the AFJ's wording. Quote the journal, not memory.

**C. The guard, in the code** (NEW; this section anchors the post)
- ¶5. **Apollo 8's program had no guard.** In Colossus 237 (Apollo 8 CM), P01 is on the program-change verb's list: `OCT 41201 # MM 01  EBANK 5  PRIO 20` (Colossus237 FRESH_START_AND_RESTART.agc:1205), and its entry point checks nothing: `GTSCPSS CAF ONE # CALLED BY V37.` (Colossus237 IMU_CALIBRATION_AND_ALIGNMENT.agc:856). No `NOP01BIT` and no alarm 1521 anywhere in the program (grep). Colossus 249 (Apollo 9; Virtual AGC copy) is the same.
- ¶6. **Apollo 11's program had one.** In Comanche 055 (Apollo 11 CM), P01 is still on the list (`OCT 41201 # MM 01 EBANK 5 PRIO 20`, C FRESH_START_AND_RESTART.agc:1347; `FCADR GTSCPSS1 # GYROCOMPASS STANDARD LEAD IN.`, :1292), but its first instructions now check a flag:
  ```
  GTSCPSS		CA	FLAGWRD1	# CALLED BY V37
  		MASK	NOP01BIT
  		EXTEND
  		BZF	GTSCPSSA
  		TC	POODOO
  		OCT	1521		# NODO ALARM FOR P01 - P11 ALREADY DONE
  ```
  (C IMU_CALIBRATION_AND_ALIGNMENT.agc:870-876; the transcribers' page note `## Page 443` between MASK and EXTEND left out). The flag is defined as `NODOP01 = 018D # P01 NOT ALLOWED	P01 ALLOWED` (C ERASABLE_ASSIGNMENTS.agc:512-513). It is raised by P11, the Earth-orbit-insertion monitor, at liftoff: `TC UPFLAG` / `ADRES NODOP01` (C P11.agc:233-234). The restart is told to keep it: `MASK NOP01BIT # LEAVE NODOP01 FLAG UNTOUCHED` (C FRESH_START_AND_RESTART.agc:239). The alarm table names the mistake outright: `# 01521	     *	P01 ILLEGALLY SELECTED				P01, P07 ... POODOO` (C ASSEMBLY_AND_OPERATION_INFORMATION.agc:982).
- ¶7. The same guard covers the self-test program P07 (`SYSTEST TC CHKPOOH` / `CA FLAGWRD1 # IS NODOP01 FLAGBIT ON? (SET BY P11)` / ... `TC POODOO # IT'S ON. SEND NODO ALARM FOR P07` / `OCT 1521`, C EXTENDED_VERBS.agc:492-498).
- ¶8. Plain reading: once the spacecraft has left the pad, the computer refuses the prelaunch program and gives up the request (POODOO, the "give up the program" rung of post 7's ladder) instead of wiping its alignment. The line moved from "train people" to "protect in code" between Apollo 8 and Apollo 11. Comanche 045 (Apollo 10) has it too, but that copy is a Virtual AGC **reconstruction**, so don't lean on it for dating.
- ¶9. What the code does *not* tell us: who decided, when, and whether Lovell's error was the reason. That is OPEN (below). Phrase it carefully: "By Apollo 11, the command module's program refused P01 after liftoff. Apollo 8's did not."
- ¶10. Other guards around program changes, for context (one paragraph): V37 refuses a new program while the "no V37" flag is set (`CS FLAGWRD2 # NO, IS NODO V37 FLAG SET` → `CANTROO TC ALARM` / `OCT 1520`, C FRESH_START_AND_RESTART.agc:871-876; alarm "V37 REQUEST NOT PERMITTED AT THIS TIME", C ASSEMBLY_AND_OPERATION_INFORMATION.agc:981). It forces P00 behaviour if the engine is on (`CAF BIT13 # IS ENGINE ON`, :828), and lights OPERATOR ERROR for a program that doesn't exist (`V37NONO TC FALTON # COME HERE IF MM REQUESTED DOESNT EXIST`, :1059). Apollo 8's program had the 1520 check too (Colossus237 FRESH_START_AND_RESTART.agc:827). So guards existed; P01 simply hadn't been judged to need one. NEW framing: the guard list is itself a record of which mistakes the team thought people would make.
- ¶11. The LM side (one sentence, or OPEN): Luminary099 has no NODOP01 (grep). The LM's prelaunch work was different. Check whether an LM equivalent exists before saying anything about it.

**D. The other direction: Apollo 14** (hardware fails, people fix it)
- ¶12. A stray piece of solder floating inside the ABORT switch kept sending the abort signal before the descent (ALSJ, Apollo 14 landing). After ignition, the computer would have aborted the landing: the switch watcher is post 8's code (P70-P71 R10/R11 check), the same design that gave the crew the exit.
- ¶13. The rope could not change; erasable memory could. Don Eyles, who wrote the code that watched that switch, worked out a procedure that made the program believe an abort was already in progress, so it would ignore the switch: **61 keystrokes** (Eyles, "Tales"). The crew keyed the first entry just before ignition and the rest in the first minute of the descent, with the engine burning (draft).
- ¶14. **Code anchor, OPEN, to verify:** the branch the workaround used. In the switch watcher, `P71NOW? CS MODREG # YES.  ARE WE IN P71 NOW?` → `BZF LANDISP # YES.  PROCEED TO R10.` (L P70-P71.agc:83-87). If the program thinks P71 (abort stage) is already running, it skips the switch reads. The same check is in Luminary 178, Apollo 14's program (Virtual AGC `Luminary178/P70-P71.agc:73`; note that 178 is a Virtual AGC reconstruction whose checksums match NASA's drawing, per later_missions/FINDING.md). **What needs research:** whether Eyles's procedure worked through MODREG (making the program think P71 was running) or through another flag (e.g. LETABORT, or a bit the Apollo 14 program added). Read Eyles "Tales", the ALSJ commentary and the Apollo 14 Mission Report, then match the keyed addresses to Luminary 178's ERASABLE_ASSIGNMENTS.
- ¶15. Reflection: the same design idea, a computer that does exactly what a switch tells it, protected the crew on the way down (post 8) and endangered them on Apollo 14. The fix was people, typing into the only memory that could change.

**E. Where would you draw the line?**
- ¶16. Bring back the question moved from post 7's quiz: "Where do you draw the line between 'protect against it in code' and 'train people not to'? How would you have decided about P01?" Add the real outcomes as a two-column contrast:
  - Guarded in code (examples: V37 1520, P01 after Apollo 8, sqrt tolerance, engine never shut down automatically).
  - Left to people (examples: P01 on Apollo 8, the RCS switch hole "SLOWLY" from post 7, Verb 97, the Apollo 14 keystrokes).
- ¶17. Thesis line (from draft): "Every team draws a line between 'protect against it in code' and 'train people not to'. That line is a guess about people under stress."
- ¶18. "And the plan for what nobody foresaw was people" (draft heading, keep as the post's last argument).

### 5. Interactive / figures
- **Figure, NEW, the post's key visual:** side-by-side code, Apollo 8 vs Apollo 11, of `GTSCPSS`: Colossus 237 (one line, `CAF ONE # CALLED BY V37.`) vs Comanche 055 (the six-line guard). Highlight the added lines. Can reuse the twin/lineage viewer styling (post 10/11 tools); otherwise a static two-column code figure.
- **Optional interactive, NEW:** "a DSKY you can make the mistake on". Type V37E01E: in "Apollo 8 mode" the platform alignment is lost; in "Apollo 11 mode" you get alarm 1521. Could be built on the verb/noun picker data (`tools/verbnoun_data.py`, post 1). Needs building; low priority.
- **Figure, optional:** a two-column "guarded in code / left to people" table (E ¶16).

### 6. Closer
- Last beat: the Apollo 14 crew keying the last of the 61 keystrokes with the engine burning, then a turn to the series: the code that flew is a record not only of what the programmers knew, but of what they guessed about people, and of how those guesses changed from flight to flight. Bridge to Part 4: post 10 ("Two Spacecraft, One Program") and post 11 ("Frequent Flyers") read the code as a record; the P01 guard is a first example of a change you can date by comparing programs.

### 7. Owns / links out
- **Owns:** Hamilton/Lauren/P01; "Never would happen"; Lovell's Apollo 8 P01 entry; the NODOP01 guard (Comanche 055) vs its absence (Colossus 237); V37's program-change guards (1520, OPERATOR ERROR); Apollo 14 solder and Eyles's 61 keystrokes.
- **Links out:** post 7 (the ladder: 1521 is a POODOO; the RCS "SLOWLY" hole; the quiz question); post 8 (the abort switch watcher and LETABORT); post 1 (DSKY, verbs and nouns, V37); post 11 (code that changed across missions); post 12 (people in the code).

### 8. Moves out
- Nothing large; this post receives material. Keep the Hamilton quote spellings exactly as in the 2001 source ("PO1").
- If the Colossus-vs-Comanche comparison gets a lineage number (when the guard first appears), that number belongs to post 11's lineage data; this post keeps the story.

### 9. Ideas and gaps (this post is thin in the drafts; most items are research)
- **NEW, found in code:** the P01 guard (alarm 1521, NODOP01 set by P11) is in Comanche 055 and absent from Colossus 237 and 249. It is the post's anchor. Before publishing, confirm with a second reader that no other path in Colossus 237 blocks P01 in flight (e.g. a check in V37 or in P01's own code further down).
- **OPEN:** Is the guard a response to Apollo 8? Sources to check: Hamilton's later interviews (she has said the protection was added after the Apollo 8 incident; verify the exact wording and source), Virtual AGC's Colossus/Comanche notes, MIT anomaly reports, and the program-change request lists (PCR/PCN) for Colossus 2/Comanche, if Virtual AGC has them. Also check Comanche 044/045 provenance on Virtual AGC.
- **OPEN:** the AFJ text for Lovell's keystrokes (was it V37E01E, or a noun load misread?) and the exact time span of the realignment. The draft says "over the next twenty minutes".
- **OPEN:** Hamilton's 2001 remarks. Quote exactly from the archived conference page, including "Never would happen, they said" and "It happened". The MIT Technology Review 2019 piece is a secondary source.
- **OPEN:** the Apollo 14 mechanism (D ¶14) and the "61 keystrokes" count (Eyles). Is the count in Eyles's own text, and did the crew key it all? ALSJ has the transcript.
- **OPEN:** whether Luminary (LM) had any P01-like guard. Luminary099 has no NODOP01 (grep). The LM's prelaunch program numbering differs; check before generalising.
- **NEW, idea:** a short "guard census" for the methods page: every V37-path refusal in Comanche 055 and Luminary 099 (1520 sites, OPERATOR ERROR sites, 1521). It would put numbers on "which mistakes they expected people to make". Not built.
- **NEW, idea:** Apollo 13 (no code change needed, but the crew used the LM computer in ways not planned). Out of scope unless a code anchor exists; noted only.

---

## Methods page ("How we measured"): items from posts 5-9
- Emulator assumptions table (draft 03 §8: job costs, interrupt periods, restart 8 ms, priority-check granularity) and the boxcar cut-off rule; how the data tables were produced (headless runs).
- Landing replay parameters: spare time 14.7% vs Eyles's 13%, the 13.2% sensitivity run, and how the model's alarm times were read.
- The checkpoint count rule: PHASCHNG + 2PHSCHNG + PHSCHNGA as TC call sites, comments excluded → 131 in 21 files (Luminary099). The Comanche recount on the same rule.
- The alarm-ladder counting rules (tools/alarm_ladder.py; which routines map to which rung; how 1210's two sites are counted; WHIMPER as the 115th).
- The "code line" definition (38,675) and the failure-share table's file grouping; FRESH_START's V37 overstatement; DVMON uncounted.
- Instruction counts: COMFAIL 31 instructions + 13 parameter words = 44 code lines (:604-654), DVMON ~41 (recount on the same rule), P70-P71 319 instructions vs 294 code lines, with one stated rule.
- The NEWJOB check-site count (raw grep, includes definitions) if post 5 uses "a handful".
- Post 5: the Lambert 4.3 s arithmetic (.105 + 20 x .205 + .069 = 4.274 s, the worst case at the cap); the price-list sources (CONIC_SUBROUTINES.agc line for each price).
- Program provenance for post 9's comparison: which listings are original scans (Colossus 237, Comanche 055, Luminary 099) and which are reconstructions (Comanche 045, Luminary 178, Colossus 249 status to confirm).
- Mission-time conventions (MET → EDT; range zero 13:32:00 GMT, 16 July 1969) and the ALSJ timing caveat.
