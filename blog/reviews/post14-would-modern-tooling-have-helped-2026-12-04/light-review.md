# Light review: post 14 title, opening and "Can we trust the numbers?" (2026-12-04, f7cdb0f)

Sources: research/modern-checks/, post 17.

## Accuracy and scope

1. Subtitle "catch 4 of its 25 known faults" -> "catch the 4 known faults they were built around, none of the other 21, and raise 1,411 flags to settle". Reason: all 4 catches are designed-for (REGISTRATION "Bias"); held-out is 0 of 21 on reading (AMENDMENT-1). "4 of 25" reads as a 16% hit rate.

2. Title vs study. "Modern tooling" is broad; the study is three text-pattern checks. The subtitle helps, but the opening never narrows it. "How many would today's automatic checks have caught" -> "How many would three simple checks of the kind modern teams run have caught".

3. "A modern linter would flag a line like that on the first build." -> "A check of the kind modern linters run, one that lists every routine given a second name, flags that line, along with 56 others." Reason: no real linter was run; C1 raised 57 flags, all 20 sampled non-key ones harmless (AMENDMENT-2). "On the first build" is unsupported, and the alias alone is not the bug (the restart entry `-2CADR ZOOM` plus the alias is).

4. "Don Eyles wrote out a 16-keystroke recovery" -> "Don Eyles, an MIT programmer, wrote out a three-step recovery for the crew, one step of it 16 keystrokes long". Reason: post 17 gives three steps; also introduces Eyles.

5. "25 faults that MIT's memos record and Apollo 12's program fixed" -> "25 faults, by our count from MIT's memos, that Apollo 12's program fixed". Reason: post 17 says "by our reading"; two of the 25 are not coding faults (REGISTRATION rows 18, 19).

6. "Two corrections" bullet: add "Amendment 2 also found a memory clash the check missed (LNY-81), and the restart check's credit for LNY-64 comes from reading; the registered rule scores it 0." Reason: AMENDMENT-2 section 5 promises "The write-up says so"; the results table credits it without the note.

7. "up to about 17% of memory flags are real" -> "up to about 17% of memory flags, about 210 of 1,269, are real hazards". Reason: "real" is vague; the count shows the cost. Consider giving the 48-85% interval behind "seven in ten harmless" here too.

## General reader

8. "Linter" is undefined, and first appears in a heading. Add "(a program that reads code for suspicious patterns before it runs)" at its first use in the body.

9. "A restart in the first 26 seconds of the landing burn" assumes readers know the computer restarted itself and recovered. -> "If the computer restarted, which it was built to survive, in the first 26 seconds of the landing burn, it would have followed...". Post 14 must stand alone.

10. "MIT knew. The contractor TRW had flagged it from a printed listing" -> "TRW, a contractor hired to check MIT's work, had found it in a printed listing, and MIT logged it as anomaly LNY-64." Reason: introduces TRW and the LNY labels that "Can we trust the numbers?" relies on, puts the finder first as post 17 does, and drops the "MIT knew." drumbeat fragment.

## House style

No colon setups, "not X but Y", pseudo-clefts or closing morals in these parts. Spelling American; quote punctuation logical.

## Checked and correct

26 seconds (LUM88), TRW and the printed listing, 21 held-out, 1,416 registered vs 1,411, FIXDELAY removing 5 flags, 65 flags and 20 memory flags read, 6 undecided, one unblinded reader, index/subroutine/keyboard writes unseen, scaling and overflow unchecked, methods anchor exists.
