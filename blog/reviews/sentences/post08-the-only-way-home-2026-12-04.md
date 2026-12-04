# The Only Way Home: sentence review (2026-12-04)

Post 8 of 12, `blog/13-the-only-way-home.md`. Reader-visible prose only. The tone is deliberately somber (owner's choice); vividness is judged within it, and no rewrite below lightens it.

## Measurements

```
file                           sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/13-the-only-way-home.md    127  16.2   14   11%    2%   65    67   8.0    7   2.6   11     3  0.29    0
```

The best numbers of the three posts reviewed today: mean 16.2, grade 8.0, only 7 passives and no stock-pattern hits. Over-30 share (11%) is just above the 10% aim. Only five sentences are flagged. The 65-word maximum (line 194) is mostly Armstrong's quote; the lead-in around it is the problem. Abstract nouns (2.6 per 100) are the highest of the three, from code-mechanics sentences (priority, routing, suppression).

## Pass 1: vivid or murky

### Best five

1. Line 37: "It was never delivered." Five words after a statement written for two dead men. The restraint is the effect.
2. Line 39: "It gets out of the way and asks the two men in the cabin what to do." The whole post in one plain sentence, with people in it.
3. Line 72: "The guidance had a backup. The engine did not." Two short lines; the second carries the weight.
4. Line 82: "The computer had no sensor on the engine. It knew the engine was working only from the push." The reader feels the limit physically.
5. Line 200: "Safire's statement stayed in the files." Closes the frame without telling the reader how to feel.

Also protect line 184: "The decision belongs to the two men in the cabin, who can see the gauges and feel the push," and line 72: "There are no pumps to fail."

### Murkiest ten

1. **Line 39.** "It is a routine called COMFAIL, and it is 31 instructions long; an *instruction* is one step the computer carries out, like one line of a recipe."
   Rewrite: "It is a routine called COMFAIL, 31 instructions long. An *instruction* is one step the computer carries out, like one line of a recipe."
   Reason: the definition rides a semicolon behind the fact; give each its own sentence.

2. **Line 47.** "While the flag is up, a small routine that runs about four times a second checks the two abort controls on every pass, asking "IS AN ABORT STAGE COMMANDED?" and then "IS AN ABORT COMMANDED?" (...)."
   Rewrite: "While the flag is up, a small routine checks the two abort controls about four times a second, asking "IS AN ABORT STAGE COMMANDED?" and then "IS AN ABORT COMMANDED?" (link)."
   Reason: subject and verb sit nine words apart; "on every pass" repeats "four times a second".

3. **Line 49.** "The lunar module carried a smaller, separate computer, the Abort Guidance System, built by TRW, so that a failed main computer could still steer the spacecraft to orbit (...)."
   Rewrite: "The lunar module carried a smaller, separate computer built by TRW, the Abort Guidance System. If the main computer failed, it could still steer the spacecraft to orbit (link)."
   Reason: three appositives in a row before the purpose arrives.

4. **Line 66.** "If a crewman now tried to start either from the keyboard, the program's entry check asks "ARE THE ABORTS ENABLED?", finds they are not, and lights the operator error lamp (...)."
   Rewrite: "If a crewman now tries to start either from the keyboard, the entry check asks "ARE THE ABORTS ENABLED?", finds they are not, and lights the operator error lamp (link)."
   Reason: tense slips from "tried" to "asks"; "the program's" adds nothing.

5. **Line 68.** "The crew also lined up the backup computer against the main one on the surface; Aldrin asked Houston how they would like the "AGS to PGNS align" at 102:50:59."
   Rewrite: move the paragraph's last sentence ("PGNS was the main guidance system and AGS the backup.") to sit right before this one, and split at the semicolon: "The crew also lined up the backup computer against the main one on the surface. At 102:50:59 Aldrin asked Houston how they would like the "AGS to PGNS align"."
   Reason: PGNS and AGS are used three times before they are defined.

6. **Line 105.** "And COMFAIL is started at priority 25, above the navigation job's own priority of 20 (SERVICER.agc, line 106), so it is next in line ahead of the work that noticed the failure."
   Rewrite: "COMFAIL starts at priority 25, above the navigation job's 20 (link), so it runs next, ahead of the work that noticed the failure."
   Reason: passive plus three abstract nouns; active voice and a cut "own priority of" carry the same facts.

7. **Line 182.** "The opening entry raises one flag that makes the navigation job skip the thrust check, so the check cannot fire again while the crew decides, and a second flag "TO SUPPRESS CONFLICTING DISPLAY", so the guidance stops writing its own numbers over what comes next (lines 604-609)."
   Rewrite: "The opening entry raises one flag that makes the navigation job skip the thrust check, so the check cannot fire again while the crew decides. A second flag, "TO SUPPRESS CONFLICTING DISPLAY", stops the guidance writing its own numbers over what comes next (link)."
   Reason: two flags, two "so" clauses, 47 words; one flag per sentence.

8. **Line 188.** "It cancels a pending step that belongs to the descent engine, which throttles that engine up ("KILL ZOOM, IN CASE IT'S STILL TO COME"); the same routine serves the landing, so the step may be waiting."
   Rewrite: "It cancels a pending step that throttles the descent engine up: "KILL ZOOM, IN CASE IT'S STILL TO COME". COMFAIL serves the landing too, so that step may still be waiting."
   Reason: "which" can point at the step or the engine; "the same routine" makes the reader ask which routine.

9. **Line 194.** "Getting off the Moon then depended on the engine and on the crew's own controls, and Armstrong's account of a last-resort plan without either computer suggests how little was left: "We did have an open-loop program ... with that." (ALSJ, post-landing commentary)."
   Rewrite: "Getting off the Moon then depended on the engine and on the crew's own controls. Armstrong later described a last-resort plan without either computer: "We did have an open-loop program for going up into orbit without (either) PGNS or AGS, but we didn't have a lot of confidence in our ability to get into a safe orbit with that." (ALSJ, post-landing commentary)."
   Reason: "suggests how little was left" tells the reader what to feel; Armstrong's own understatement does it better and fits the somber tone. ("later" matches "Armstrong later explained" at line 68; drop it if the editor prefers.)

10. **Line 198.** "Once *Eagle* was in orbit, Houston asked the crew for "abort stage, reset", so the hardware abort controls still had a part in the climb (...)."
    Rewrite: "Once *Eagle* was in orbit, Houston asked the crew for "abort stage, reset" (link), a sign that the hardware abort controls still had a part in the climb."
    Reason: "so" implies cause where the sentence means evidence.

### Missed awe

- **Line 76.** "but the command module had no way down to the surface." The hardest fact in the post is the tail of a sentence about rendezvous programs. Give it its own line: "...could go after an *Eagle* that had reached orbit (link). The command module had no way down to the surface." (The editor note marks it unverified; settle that first.)
- **Line 198.** "after 21 hours 36 minutes on the surface" is buried between a clock time and a citation. Split: "*Eagle* lifted off at 1:54 PM Eastern on Monday 21 July 1969, mission elapsed time 124:22:00.8 (link). It had been on the surface 21 hours 36 minutes."
- **Line 188/192.** The relight is the last thing the software could do, and it arrives as "And it starts the ignition countdown again, five seconds before ignition". Line 192's "The computer offers one more try at lighting the engine, and asks permission for it" is the landing line; move it up to follow line 188 directly, before the Verb 99 detail.

### Score

**4 / 5.** The frame (Safire, the one engine, the cabin) is concrete and restrained, but the COMFAIL walkthrough (lines 182-188) reverts to flag-and-routine mechanics that the reader has to decode.

## Pass 2: clarity and sentence quality

### Long sentences

| Line | Words | Verdict |
|---|---|---|
| 105 | 32 | Tighten (murky #6). |
| 182 | 47 | Split (murky #7). |
| 186 | 37 | Keep the sentence, move the routing citation: end it at the PINBALL link and put "(the routing is at BURN, BABY, BURN, lines 752-759)" after "the last eleven instructions, COMFAIL2, run." That leaves the three answers as one clean breath. |
| 188 | 36 | Split (murky #8). |
| 194 | 65 | Split (murky #9); the quote is long, the lead-in needs to be short. |

### Stumbles

- **Line 68.** PGNS and AGS undefined until the paragraph's last sentence (murky #5).
- **Line 82.** "a threshold that P12 sets before liftoff" is clear; but the next paragraph's "this starts the failure job" (line 84) uses "this" for the exhausted passes. "When the two passes are used up, the check starts the failure job:" names the actor.
- **Line 105.** "Only one COMFAIL ever runs at a time." The reader has to map it to `CCS PHASE4 # COMFAIL JOB ACTIVE?` in the code above. Fine for a code reader; a one-clause hook ("The check on PHASE4 makes sure only one COMFAIL ever runs at a time") would help others, using only the code shown.
- **Line 178.** "The other 13 lines" depends on remembering "44 lines" from the fold's summary, which a reader may not have opened. "Of COMFAIL's 44 lines, we counted 31 instructions by hand: lines that tell the computer to do something, such as TC or CAF. The other 13 are words of data..."
- **Line 186.** "DATA IN, OR RESEQUENCE" is never mapped to "the engine really failed" except by order. "The third, "DATA IN, OR RESEQUENCE", means the engine really failed" would remove the guess.
- **Line 190.** "This is the one place in the failure code where the computer commands an engine off" follows six steps; "This" points at COMFAIL2 as a whole. "COMFAIL2 is the one place..." is safer.

### Rhythm

- Line 188: six sentences in a row open with "It" ("It cancels", "It commands", "It sets", "It switches", "It turns on", "And it starts"). As a sequence of steps this works, and the somber tone suits a flat list; leave it, but it is why murky #8 should not also start with "It" plus a long clause.
- Lines 182, 184, 186: the bold "First it gets out of the way." / "Then it asks." / "Then it acts on the answer." openers are three short punchy lines in a row. They are signposts, not flourishes, and the content under each is plain; keep.
- Line 72 runs six short sentences in a row (4 to 12 words). It is the post's best paragraph; the run earns itself.

### Tells

- **Line 194.** "suggests how little was left" tells the reader the feeling (cut in murky #9).
- **Line 39.** "Almost none of it tries to fix anything. It gets out of the way..." A soft "not X, Y" across two sentences. It is the thesis and it is true to the code; keep.
- No colon setups, pseudo-clefts, "In other words" or section-end lessons found. Line 202's closing bridge is a hand-off to the next post, not a moral.

### Score

**4 / 5.** Short, plain and well ordered for a lay reader; the only real re-reads are PGNS/AGS before definition and the two-flag sentence at line 182.

## Top five changes, in order

1. Line 194: cut "suggests how little was left" and let Armstrong's quote follow its own short lead-in.
2. Line 68: define PGNS and AGS before Aldrin's "AGS to PGNS align", and split at the semicolon.
3. Line 182: split the two-flag sentence, one flag per sentence.
4. Line 76: give "The command module had no way down to the surface" its own sentence once it is sourced.
5. Line 188: rewrite the ZOOM sentence so "which" and "the same routine" no longer point two ways, and move line 192's "one more try at lighting the engine" up beside it.
