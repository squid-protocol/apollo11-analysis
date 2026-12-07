# Publisher review of the seven viewers, 2026-12-07

Reviewed live at gitgalaxy.io/apollo-11 (commit 5d292b6) in headless Chrome at 1280x800 and at phone width, standalone and inside each post. I read the head of every live page and the posts' embed markup. I did not test a screen reader or a real phone.

## 1. Decision per viewer

| Viewer | Decision | Why |
|---|---|---|
| Landing replay (emulator/landing.html) | Run with changes | The best piece in the set. It plays on load, the caption narrates in plain words, and the flight record sits beside the model. It needs a share card and a dek that says the model disagrees with the flight on the alarm number. |
| Easter eggs | Run with changes | Anyone can use it in five seconds. It opens on egg 01 with the left list scrolled to the middle, and the post's embed ignores the egg the post's own still promises. |
| Bugs that flew | Run with changes | Clear cards, real documents, the flown code beside the fix. It opens on a bug that never triggered when bug 14 caused the alarms. |
| Memory map | Run with changes | A picture a cold reader understands at once. The 2,048 squares cannot be reached by keyboard and the page has no footer credit. |
| Interpreter | Run with changes | Delivers the post's promise in one click. The standalone default lands on line 876, an `EXIT` with an empty second opcode, the dullest word in the file. |
| Routine lineage | Run with changes | Strong idea, and the default (CALCTFF, 16 Moon trips) is good. The first screen is all instructions and form fields; the payoff is below the fold. |
| Twin routines | Send back | A cold reader meets a title of two part numbers, a four-step manual, six chips, three filters and a dropdown before any content. It reads as the maker's workbench. |
| Scheduler emulator (emulator/index.html) | Send back, or fold into its post | A tour dialog opens over the page on load, there are 20-odd controls, and its only live entry is one link in post 16. Its tab title is "AGC Scheduler Emulator" and its H1 is "Math in slices", a post name that returns 404 live. |

## 2. Titles and deks

| Viewer | Tab title / H1 / post's name for it | Verdict |
|---|---|---|
| Twins | "Apollo Twin Routines" / "Comanche055 ↔ Luminary099: twin routines side by side" / "twin viewer", index "Twin routines" | Change. "Two spacecraft, one program: the twin routines". Move the program names to the dek. |
| Eggs | "Apollo 11 Easter Eggs" / "The people in the Apollo 11 code" / "easter-egg viewer", index "Easter eggs" | Keep the H1. Make the tab title match it. |
| Bugs | Title and H1 agree: "The bugs that flew to the Moon" / "bug viewer" | Keep. The only viewer where all the names agree. |
| Landing | "Program Alarm: the Apollo 11 Landing, Replayed" / same in sentence case / "landing replay", "replay of the descent", "light emulator" | Keep. Pick one case, and drop "emulator" from the post. |
| Scheduler | "AGC Scheduler Emulator" / "Math in slices: the Apollo 11 scheduler" / "the emulator" | Change to "Math against the clock: the Apollo 11 scheduler", matching post 16. |
| Interpreter | Agree apart from case / "interpreter viewer" | Keep. Dek is too long; cut to two sentences. |
| Lineage | "Apollo Routine Lineage: any routine, any mission, side by side" / "Any routine, any mission: Apollo code side by side" / "lineage viewer", index "Routine lineage" | Change the H1 to "Frequent flyers: any routine, any mission". "Lineage" never appears on the page a reader sees. |
| Memory | Agree / "memory map" | Keep. Shorten to "Many tenants: the Apollo 11 memory map" so it fits one line. |

## 3. The first screen

- **Twins.** Title, dek, a disclosure, a ten-line "How to read this" box, chips, filters. The comparison starts at about 830 px. Collapse the instructions by default and open on TRNSPSPD ("same comments, new code") in place of STRTGYRO, whose seven green "match" tiles and identical listings teach nothing.
- **Eggs.** Good. Open on egg 52 (Shakespeare) or "Hello there", and scroll the left list to the top; it now opens mid-list at egg 35.
- **Bugs.** Good. Open on bug 14, "The radar that stole the computer's time", tagged "Happened on Apollo 11". The current default is tagged "never triggered".
- **Landing replay.** The chart is already moving, with "Navigation is keeping up; 1 of 8 job slots in use". The first alarm is about a minute of mission time away. Start at 102:38:10, or make "Jump to next event" the green button.
- **Scheduler.** The tour dialog covers the readouts. Do not open it unasked.
- **Interpreter.** Default to line 711 (KEPLOOP, `DLOAD DSQ`), the word the post takes apart.
- **Lineage.** Same disease as twins. Collapse "How to read this" so the flight strip is on the first screen; the strip is the picture people will share.
- **Memory map.** Works. Default to the post's opening word (Comanche E5,1610, five tenants, the one red square) and not E5,1400.

## 4. The family

What is shared and good: the top bar (GitGalaxy, Apollo 11 series, a "Back to the post" link that appears when you arrive from a post), the dark palette, the green accent, the "EGG 01" / "BUG 01" counter.

What is not:

- Footers. Eggs, bugs and both emulator pages have a source line. Twins and lineage end on "Method details"; interpreter and memory end on a method paragraph. None names a license or an author.
- Instructions. Twins and lineage have a "How to read this" box, emulator has a tour, the rest rely on the dek.
- Disclosure wording differs on every page: "How these pairs were made: by algorithm, not read one by one", "How these were found", "How this page was made, and how far to trust its labels", "Method details".
- Color meaning. Green is "match" in twins, the active chip in eggs and bugs, PRIO20 in the emulator, "3 tenants" in memory and data in the interpreter. Orange is "no match", interpretive code, interrupts and "4 tenants".
- Spelling. "colour" appears on twins, lineage, memory and eggs; "maths" on the interpreter. House style is American.
- Program names. "Comanche055" (twins), "Comanche 055" (memory, interpreter, bugs).
- Post numbers. Memory says "post 03 shows them at work"; the public index shows no numbers and 03 does not exist live.
- The stills in posts 04, 10 and 17 show a light theme. The live pages are dark.

House standard: one H1 pattern ("Post title: the thing"), a dek of two sentences ending in one instruction, instructions collapsed, one disclosure label ("How this was made"), one footer (source, license, author, "Read the post"), a "Start here" chip row on every page, American spelling, and green reserved for "selected".

## 5. Embeds in the posts

On a 1280 px laptop every iframe is 664 px wide. The pages are built for about 1,200 px and are 2,100 to 3,500 px tall inside frames of 1,100 to 1,300 px, so the reader scrolls a page inside a page. The top bar is hidden inside the frame, which is right.

The phone link is broken everywhere. The bundler writes the "Open the … →" paragraph inside the `<iframe>` element, where browsers never render it. I confirmed there is no `.open-viewer` element in the DOM at either width.

- **11 (twins).** The frame's first 600 px is the instruction box. On a phone the reader gets only a text link, "Open the viewer in its own tab", and no picture. No caption.
- **10 (eggs).** Best fallback: a still with a caption. The still shows egg 52 but the iframe loads egg 01. "Open the viewer full screen" appears twice in a row on a phone. The dead fallback text reads "Open the The people".
- **09 (interpreter).** Good. Still, caption, deep link to line 711 at both widths.
- **07 (lineage).** As 11. No still, no caption.
- **08 (memory).** The post says "The map below" and on a phone there is no map below. The link is in the next paragraph, and there is no still.
- **04 (landing).** A linked still, which is the right call for this page. The caption says "Tap the picture" on a laptop. The link sits under "Model versus flight", late in the post; the index sells it as the series' first stop.
- **17 (bugs).** A linked still with no caption and no figure, opening bug 1.
- **16 (scheduler).** One text link with instructions ("press Coasting, then Powered descent"). No picture.

Recommendation: at every width, replace the iframes with a captioned still that opens the full page. Only eggs survives 664 px.

## 6. Sharing, credits, rights and accessibility

- **Head.** All eight viewer pages have a title and a viewport tag and nothing else: no meta description, no og:title, og:description or og:image, no twitter card, no canonical, no favicon (/favicon.ico returns 404). The posts and index have a description but no og tags either. A shared link today is a bare URL. The index carries `noindex`, which must come off at launch.
- **Share images.** Bugs, eggs, memory and the landing chart make good 1200x630 cards as they stand. Twins and lineage would share as a wall of instructions.
- **Credits.** No viewer page names an author, a date or a license. The repo is PolyForm Noncommercial and the README says the Apollo source is public domain and that the project is not affiliated with NASA or MIT; none of that reaches a page. Twins has no Virtual AGC credit on the visible page at all. The landing replay links the Mission Report, Don Eyles and the ALSJ, which is good practice; add an "after Eyles" credit for Table 1 and the 13.36% figure.
- **Rights risk.** Low. The Noto emoji carry license files in blog/img, and no viewer uses an image. Confirm the credit line for 04-dsky-nasa.jpg in post 04.
- **Accessibility.** Focus styles exist on every page and no control is unnamed. The memory map's 2,048 squares and the interpreter's listing lines are click-only (no tabindex), so the core action of both pages is closed to keyboard users. Memory encodes tenant count by hue alone, and the twins verdicts lean on green against orange. Emulator text goes down to 10 to 11 px.
- **DRAFT.** Small and gray in the bar, fine for now. It is hard-coded in the bar, so it needs one switch.

## 7. Lead with, and drop

Lead with the **landing replay** and the **easter eggs**. One is the famous four minutes made visible, the other is the piece people forward. The memory map is the third.

Fold the **scheduler emulator** into post 16 as two short recordings ("Coasting" and "Overload"), or keep it unlisted. Send **twins** back; if it does not get a simpler front door, link it from post 11 as "the full data" and do not embed it.

## 8. Line edits

1. Twins H1, "Comanche055 ↔ Luminary099: twin routines side by side" → "Two spacecraft, one program: the twin routines".
2. Twins, "Read the verdict, not the number: each test has its own pass mark." → "Each test has its own pass mark, so read the verdict."
3. Twins, "How these pairs were made: by algorithm, not read one by one" → "How the pairs were made".
4. Twins and lineage, "its own colour … Uncoloured lines" → "its own color … Lines with no color".
5. Bugs, panel label "What could go wrong" on bug 14, which is tagged "Happened on Apollo 11" → "What went wrong".
6. Interpreter, "a compact language for vector and matrix maths" → "math".
7. Memory, "Its colour says how many separate jobs took turns living in it" → "Its color shows how many separate jobs took turns in it".
8. Memory, "post 03 shows them at work" → name and link the post.
9. Landing, "Hover over anything for a plain explanation; click it to see the 1969 flight code." → "Press Jump to next event to reach the first alarm. Click anything to see the 1969 code behind it."
10. Scheduler, "Welcome aboard the lunar module" → cut; start with "This is a model of how the landing computer shared its time."

Also in post 10's markup: "Open the The people in the Apollo 11 code".

## 9. Still open before the badge comes off

Share cards and a favicon; the phone link bug; a footer with credit and license on all eight pages; `noindex`; the dead "Math in slices" name and the "post 03" reference; light-theme stills; keyboard access on memory and interpreter; a decision on twins and the scheduler; American spelling.

## 10. Top 10 fixes

1. **All, must.** Add description, og:title, og:description, og:image, twitter card and a favicon to every page.
2. **Posts 11, 10, 09, 07, 08, must.** Move the phone link out of the `<iframe>` element; give 11, 07 and 08 a still with a caption.
3. **All, must.** One footer with source, author, license, "not affiliated with NASA or MIT" and a link to the post.
4. **Twins, must.** Collapse the instructions, retitle, open on TRNSPSPD, or stop embedding it.
5. **Scheduler, must.** Rename away from "Math in slices", fix the tab title, stop the tour opening on load, or fold it into post 16.
6. **Bugs, interpreter, eggs, memory, should.** Better defaults (bug 14, line 711, egg 52 at the top of the list, Comanche E5,1610).
7. **Memory, interpreter, should.** Make squares and lines focusable, with arrow keys and Enter.
8. **Posts, should.** Swap iframes for captioned stills that open the full page; retake the 04, 10 and 17 stills in the dark theme; fix "Tap the picture" and the doubled link in 10.
9. **All, should.** One title pattern, one disclosure label, American spelling, one way to write the program names, no post numbers.
10. **Landing, nice.** Start nearer the first alarm, and say in the dek that the model calls the alarms 1201 where the flight had 1202s.
