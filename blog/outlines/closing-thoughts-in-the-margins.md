# Outline: My Closing Thoughts, in the Margins

Owner's title, 2026-12-06. A concluding post for the series, to follow "Does the Apollo 11 Architecture Stand Up to
Modern-Day Standards?". Outline only; nothing here is drafted prose except the candidate last lines.

## Rules for this post

- **Length:** about 1,000 words. No folds, no figures, no tables.
- **Voice:** the owner's, first person ("I"), start to finish. The other posts say "we measured"; this one says what
  one reader took away.
- **No new facts.** Every code line is one an earlier post already quotes, copied with that post's link, so the quote
  checker covers it. No post-by-post recap: the introduction is the map.
- **Each lesson is pinned to one line of code.** If a lesson has no line, it does not go in.
- **The owner's reactions are the owner's to write.** The outline marks where one goes and which earlier post it
  comes from; it does not invent a feeling.

## Subtitle (pick one)

- "What fifteen posts of reading old code left me with."
- "The comments never flew. They are the part I will remember."

## 0. Opening: the margin (about 120 words)

- Open on one comment: `TEMPORARY, I HOPE HOPE HOPE`, on a call in the landing code. It flew to the Moon
  (The People in the Code).
- The turn: it did not really fly. The assembler dropped every comment before the rope was woven, so the most human
  part of the program stayed behind on paper (same post: "none of it went into the rope").
- What this post is: my own note in the margin of the series.

## 1. They wrote it down beside the code (about 200 words)

- **Lines:** `STORE R SCALED AT 2(+24) M.` (Every Bit Had a Price); `MAY NOT SHARE WITH SERVICER` (Travel tips!);
  the timings written into comments, ".573 milliseconds" for a two-word multiply (A Computer Inside the Computer).
- **What I saw:** the hardware knew nothing about units, about who owned a word of memory, or about what a routine
  cost. The comments held all three. They were the design record.
- **Lesson:** what keeps a program safe has to be written somewhere. Today a type, a test or a linter holds some of
  it. The question to leave with the reader: what in your own code is still "in memos and in minds, not in the code"
  (Would Modern Tooling Have Helped)?
- **Owner's reaction goes here:** the floating-point line from Every Bit Had a Price ("I never appreciated
  floating-point computation until this article").

## 2. The computer gave the hard calls back to people (about 200 words)

- **Lines:** the two answers two lines apart, `1406POO` and `1406ALM` (Carry On); `PLEASE ENABLE ENGINE`
  (The Only Way Home); Hamilton's "never would happen" (Never Would Happen).
- **What I saw:** the programmers decided ahead of time what the machine was allowed to decide. It could throw away
  its own work. It could not give up on the engine. When the one engine off the Moon faltered, it asked.
- **Lesson:** choosing what a program may decide alone is a design decision, made before the bad day.
- **Owner's call:** whether to draw the line forward to today's automation. The owner cut an AI parallel from Every
  Bit Had a Price on 2026-12-03, so the default is to leave it out.

## 3. Known, and flown (about 150 words)

- **Lines:** `QUITE REMOTE, BUT NOT IMPOSSIBLE` (Carry On); `ZOOM = P40ZOOMA` and the 16 keystrokes written for a
  crew that never had to type them (The Bugs That Flew to the Moon).
- **What I saw:** 25 faults flew. Most were known, and each was fenced by a note, a procedure or a workaround.
- **Lesson:** they shipped on judgment, with the judgment written down and signed.
- **Owner's reaction goes here:** "I am not sure I would have signed off on Apollo 11" (Program Alarm). Has that
  changed after the whole series? This is the one place the post should say something the earlier posts did not.

## 4. What lasted (about 150 words)

- **Line:** `THE TFF ROUTINES NEVER KNOW WHICH ORIGIN APPLIES` (Frequent Flyers), the routine that flew 16 times
  because it never knew which body it was falling toward.
- **What I saw:** the scorecard in Modern-Day Standards. Scheduling and recovery are done the same way now. Fixed
  point, overlays and the rope were retired by hardware.
- **Lesson and the home for the big sentence:** "humanity will always be battling time and the forces of
  corruption". It is a larger claim than the scorecard post can carry alone; here it sums up the series.

## 5. What the code could not tell me (about 150 words)

- **Line:** none of the code's own. The anchor is Carry On's admission: "The comments don't say why the line falls
  there, so again we inferred."
- **What I saw:** the code gave proof and detail. The stakes came from people and paper: the transcript, Eyles's
  memo, Safire's speech, Hamilton's account. The scanner drew the first map and five posts used it; the rest was
  reading.
- **Lesson:** code is evidence. It says what was decided, rarely why.
- **One sentence on how the series was made**, with the link to that page.

## 6. Close (about 80 words)

- Back to the margin. The comments never flew, and they are what lasted.
- **Candidate last lines (pick or rewrite):**
  - "The rope held what the computer needed. The margins held what the people knew."
  - "Every word in the rope had an owner and every bit had a price. The margins were free, and that is where they
    left themselves."
  - "It was temporary, they hoped. It flew to the Moon."

## When the post is built

- New file `blog/20-closing-thoughts.md`; add it to `tools/proof.sh` (as 16), `tools/pub_gate.py` and the site
  bundle.
- Modern-Day Standards: the footer "Back to the start" becomes "Next: My Closing Thoughts, in the Margins"; the new
  post carries the "Back to the start" footer.
- Introduction: add the post to the map, and "all fifteen posts" becomes sixteen.
- If section 4 takes the "time and corruption" sentence, decide whether Modern-Day Standards keeps its copy.
