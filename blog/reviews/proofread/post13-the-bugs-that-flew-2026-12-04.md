# The Bugs That Flew to the Moon: proofread (2026-12-04)

Files: `blog/17-the-bugs-that-flew.md` and `blog/methods/13-the-bugs-that-flew.md`, at commit 26d78e0. One pass, fresh reader. **No edits made**: this run was asked to list fixes, not apply them. 7 objective fixes, 10 judgment calls. The prose is clean; most items are logical punctuation and series consistency.

Checks (on the unedited files): `check_quotes.py` 6 quotes/blocks verified, 0 failed (methods page: no line citations). `sentence_stats.py` 137 sentences, mean 14.6, grade 7.1, nom% 2.6, th/it 0.09, tells 0. Links: all 15 relative targets in the post and all 8 in the methods page resolve to files in the repo; the viewer anchors `#bug-1`, `#bug-2`, `#bug-3`, `#bug-5` are handled by `bugs/index.html` (hash router, `#bug-<n>`), and the link texts match the viewer's titles for bugs 1, 2, 3 and 5. The filter name "Known, left in" matches the viewer's filter label.

## Corrections to make (objective)

### Punctuation (logical punctuation: the series has 88 `",` against 2 `,"`, both in spoken dialogue)
1. L70: `titled "Questionable Items in LUMINARY 97 Listing."` -> `titled "Questionable Items in LUMINARY 97 Listing".` A title has no period of its own.
2. L79: `The report's mission effect is "Possible loss of attitude control."` -> `... "Possible loss of attitude control".` The report continues with a comma ("Possible loss of attitude control, if trim gimbal is located too far from center-of-gravity", per `bugs/spec.json` and the catalogue), so the period is not the source's.
3. L105: `It "is considered highly improbable," the memo says, and "It also existed in Luminary 1A," the program Apollo 11 flew.` -> `It "is considered highly improbable", the memo says, and "It also existed in Luminary 1A", the program Apollo 11 flew.` Memo #108 (`research/fixes-after-apollo11/memos/LUM108.txt` l.36) has periods, not commas, after both. (Keep `"one two-second interval during Ascent,"` on the same line as is: the memo does have a comma there.)
4. L97: `The recommended disposition was "Fix for 1B," and` -> `"Fix for 1B", and`. Same rule; I could not find the form's text in the repo, but a disposition entry is unlikely to end in a comma. Owner to confirm against LNY-89's page image.

### Consistency / defined term before definition
5. L55: the memo quote "Anomalies LNY-63 and LNY-64 were repaired." is the first time either number appears in the body. The bug the section is about is never named LNY-64 in the text (only in the link list at L140), and LNY-63 is introduced in the next section. Fix: name it where the memo is introduced, L53 `Eyles's memo gave the crew a way out in three steps.` -> `Eyles's memo, on what MIT logged as anomaly LNY-64, gave the crew a way out in three steps.` (The memo's own title, "LUMINARY Anomaly #64", is in Sources, so this adds no new fact.)
6. L117-119, the three bullets are not parallel: the first two are a bold phrase plus a comma tail; the third is a bold full sentence with its own period and a second sentence. Fix: `- **Two parts of the program writing the same memory under different names.** Two of the flown faults were clashes like this.` -> `- **Two parts of the program writing the same memory under different names**, the kind of clash behind two of the flown faults.`
7. Methods page, header: every other methods page opens with front matter (`title: "How we measured: <Post>"`, `subtitle: "Methods for post N: ..."`) and the line `> **Draft.** Methods for [<Post>](../NN-....md). Series-wide rules are on [How we measured](index.md).` This page uses `# Methods: The Bugs That Flew to the Moon` and a `Back to [the post] · [series methods] · [glossary]` line that no other methods page has. Fix: adopt the series header, e.g. title `How we measured: The Bugs That Flew to the Moon`, subtitle `Methods for post 13: the bug list, the catalogue and the modern-checks study`, and the standard Draft line (glossary link can stay at the end of it).

## Left alone, for the owner (judgment)

- L28 and throughout, "revision 99" vs "Luminary 099". The series says "Luminary 099" (56 times in other posts); this post says "revision 99/100/116" in prose but "Luminary 116" in link text (L55, L97) and "Luminary 099" in Sources. The revision wording suits the story (fixes go into revisions), so I would keep it, but tie the names once at L28: `Apollo 12 flew revision 116.` -> `Apollo 12 flew revision 116 (Luminary 116).` and/or `revision 99 of the lunar module program, called Luminary` -> `... called Luminary (so Luminary 099)`. Not done: it adds words.
- L66: the first 1202 is given only in mission time (102:38:22), while ignition two sentences earlier has both mission time and Eastern. Series rule is both. `at 102:38:22` -> `at 102:38:22 (4:10 PM)` (4:10:22 PM EDT per Program Alarm's table). Adds a figure, so left to the owner.
- L72 "For a burn in P40": P40 (the engine-burn program) is never glossed in this post, though P00, P27 and the landing are. Lay readers will trip. `For a burn in P40` -> `For a burn in P40, the engine-burn program,`.
- L115 "The checks run on a desktop machine, cost the flight computer nothing, and would work on Apollo 11's hardware unchanged." Read literally, the last clause contradicts the first (they run on a desktop, not on Apollo 11's hardware). The intent seems to be "need no change to the flight hardware or code". Suggest `... cost the flight computer nothing, and need no change to Apollo 11's hardware.`
- L118 "where `ZOOM` led" is cryptic on first reading (it means the cancel at L75-76 that pointed at `ZOOM`). Possible: `the mistake behind the cancel of `ZOOM``. Author's compression; left.
- L132 "overlay by overlay": "overlay" is not defined in this post (post 3 owns it). `as a declaration, overlay by overlay` -> `as a declaration for each shared block`, or keep and rely on post 3.
- L128-134, a light slop cluster at the section end: staged short lines ("That part works. It is also the easy part"), a not-X-but-Y ("would not have made the job smaller. It would have changed it."), and a closing moral ("The other 21 still needed what found them in 1969"). Three tells in about 120 words, at the edge of the threshold. The take-home is real, so I would keep it; if anything goes, cut "That part works." (the next sentence carries it).
- L97 tense: "During an uplink the program number reads 27, so the guard stood aside." Present then past; `reads` -> `read` would match the narrative. Minor; could also be the code-in-present convention.
- L85, L141 "backwards" (American usage prefers "backward"); the code comment says BACKWARDS and the viewer title uses it, so left.
- Serial comma: the series mostly omits it ("built, tested and released", L111; "tests, simulators and outside reviewers", L134), but L26 ("fix it now, work around it, or wait"), L51 ("record the phase, and stop") and L138 use it. L111 and L138 need it for clarity; L26 and L51 could drop it. Left as harmless.
- Methods L17 "KILLTASK" is a code name in prose without backticks (the post and the rest of the methods page backtick code and tool names: `random.Random(1969)`, `tools/...`). `KILLTASK` -> `` `KILLTASK` ``. Small enough to make directly if the owner agrees.
- Methods L8, L22 open bullets/sentences with numerals ("37 items are repairs", "65 flags outside the key"). Acceptable in a methods list; left.

## Reader test

1. What were the bugs, and how bad could they have been? Yes: "The throttle that would not come up", "One line, two bugs", "The one that showed up", with the mission effects quoted.
2. Did any of them actually happen on Apollo 11? Yes: L66 (the window passed), L99 (LNY-89 is the only one), L111.
3. Why did Apollo 11 fly with known bugs instead of the fixed revision? Partly. The dates show it (fix listed 7 July, launch nine days later with revision 99), and LNY-79 shows a deliberate "no change" ruling, but the post never says outright that a new revision could not be verified and woven in time. Reported, not added.
4. Who found them? Yes: "Who found them".
5. Would today's tools have caught them? Yes: the last section, with the table and the workload numbers.

## Content notes (flagged, not changed)

- **23 vs 25.** L28 says the flown code holds 23 of the 37 repairs; L126, L128 and L134 count "25" flown faults ("4 of 25", "the other 21"). The methods page explains it (25 rows, since two memo items each repair two anomalies), but the post never does, so a reader sees two different totals. One clause at L28 or L128 would close it; or have the methods link carry it.
- L134 "The methods page gives the rules, the counts and every flag." The methods page gives rules and counts and links `RESULTS.md` (generated from the flag files); it does not itself list every flag. Either reword ("and links every flag") or confirm RESULTS.md lists them all.
- L66 "five minutes after the window had closed": the window closes at 102:33:31 (ignition + 26 s); the first 1202 at 102:38:22 is 4 min 51 s later. "Five minutes" is a fair rounding.
- L79 "before keying PROCEED": the DSKY key is labeled PRO and the series writes it that way (post 1, "V99/PRO"); the spec's fuller text says the wait is between "the first flashing V97N40 and keying" something. Owner may want "PRO" for consistency if the report's word is not PROCEED.
- L128 "in Apollo 12's program those flags are gone": true of the fault flags; the methods page shows the totals barely move (C1 57 -> 57, C3 1,332 -> 1,313). Fine as written, noted so no reader-reviewer reads it as "the checks go quiet".
- The methods page is not listed in `blog/methods/index.md` (no entry for 13), and the glossary has no entry for yaYUL (methods L19), TRW or overlay. Outside this file's scope; noted.
- Not applied: the "Before publishing" line. When the fixes are made, add at the top of that list: `- [x] 2026-12-04 proofread (blog/reviews/proofread/post13-the-bugs-that-flew-2026-12-04.md): 7 corrections; logical punctuation in four quotes, LNY-64 named before the memo, bullet parallelism, methods header to series form.`
