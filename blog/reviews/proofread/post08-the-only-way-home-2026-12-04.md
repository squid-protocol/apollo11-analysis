# The Only Way Home: proofread (2026-12-04)

File: `blog/13-the-only-way-home.md`. One pass by a fresh reader. 4 corrections; the somber tone was kept and no sentence was recast for rhythm. Checks after editing: `check_quotes.py` 19 verified, 0 failed; `sentence_stats.py` unchanged (133 sentences, mean 15.4, max 43); no number or link target lost (compared with `git show HEAD:`). Eastern times checked against range zero (13:32:00 GMT, 16 July): landing 4:17 PM, "Stay for T2" 4:23 PM, liftoff 1:54 PM, docking 5:35 PM and the 21 h 36 min surface stay all agree with the METs given.

## Corrections made

**Typos and spelling**
- None.

**Grammar**
- L82: "works out how much speed the spacecraft gained since the last pass" -> "has gained" (tense: the rest of the sentence is present).
- L182: "stops the guidance writing its own numbers" -> "stops the guidance from writing" (American construction).

**Punctuation**
- L105: "so if the computer restarts in the middle of this it comes back to COMFAIL" -> "in the middle of this, it comes back" (comma closing the conditional clause).

**Consistency**
- L43: "climbed back toward *Columbia*" -> "toward the command module, *Columbia*". First mention of the name in the body; nothing before L76 tells a new reader that *Columbia* is the command module.

**Clarity / slop clusters**
- None. The short declaratives ("The guidance had a backup. The engine did not.", "Safire's statement stayed in the files.") are the post's deliberate somber cadence, not template punchlines; left alone.

**Before publishing**
- Added the proofread line at the top of the list.

## Left alone, for the owner

- L53/L68: Charlie Duke is named twice without a role. A reader outside the field won't know he was the capsule communicator, the one voice talking to the crew from Houston. Adding the role would be new detail, so it is left for the owner.
- L53: *Eagle* is never identified in the body as the lunar module; the subtitle ("Once Eagle landed") and context carry it. Fine for most readers.
- L186: "the ascent's guidance" vs "the ascent guidance" (L182). Same thing, slightly different wording; left as merely different.
- L192: "The computer offers one more try at lighting the engine, and asks permission for it." The comma before a second verb is optional; left.
- L202, L238: the link text uses curly quotes (“Never Would Happen”) while the body uses straight quotes. Pandoc's smart quotes make them render the same; harmless.

## Reader test

1. *What did the computer do if the ascent engine failed?* Yes: COMFAIL, L82-L192, with the listing.
2. *Why couldn't the crew just abort after landing?* Yes: L55-L66 (P68 clears LETABORT; P70/P71 were for a descent in progress).
3. *Who decided, the computer or the crew?* Yes: L184, L190, L192.
4. *Was there any backup if the main computer failed?* Yes: AGS (L49, L68) and the open-loop plan (L194).
5. *What happened on the real liftoff?* Yes: L198. One partial gap: the post never says whether the crew had a manual way to light the ascent engine without either computer. L194 implies one ("the crew's own controls") but doesn't say what it was. Left as is; not on the checklist.

## Content notes (flagged, not changed)

- L76 "the command module had no way down to the surface" is still marked UNVERIFIED in the HTML comment and on the checklist; unchanged.
- L105 points to Carry On for "explains restarts", whereas Carry On itself sends readers to Math Against the Clock for how restarts work. Both posts cover restarts, so this is not wrong, but the pointer might better go to post 5.
- L188 "starts the ignition countdown again, five seconds before ignition": the code schedules the TIG-5 step; the sentence is right, but "five seconds before ignition" could be read as "it acts five seconds before". Owner may prefer "from five seconds before ignition".
