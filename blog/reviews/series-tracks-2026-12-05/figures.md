# Figures review, series-tracks round, 2026-12-05

Reviewer: figures (picture editor; data-graphics honesty and accessibility). Commit 29539f3, branch integrate-2026-12-03.

Method: I opened every image in `figure-list.tsv`. I rendered the SVGs in headless Chrome at 1000 px. I screenshotted post 01 at 1000 px and at 390 px, and posts 06, 12 and 11 at 390 px. I pulled four frames from `06-mission.mp4`. All renders are in the job's tmp folder; I wrote nothing in the repo except this file. Post numbers are the reading order (proof numbers). File names are given where they differ.

Overall: the charts are honest in intent. Most bounds are drawn as bounds, the axes are labeled, the sources are named, and there are no copied third-party figures. Three problems run through the whole set. (1) Almost nothing can be read on a phone. (2) A few figures disagree with their own post: a chart plots points the text says it left out, a subtitle gives a different link count than the table, and two cartoon stills show things that had not happened yet. (3) Colour and symbol meanings change from post to post.

---

## Post by post

### 01 The Fourth Astronaut (06-the-fourth-astronaut.md)

**Rocket emoji (06-rocket-emoji-noto-3d-512.png).** The image is clean. The licence note and the Apache-2.0 credit are present and correct, and the file is 210,440 bytes, as the caption says. It earns its place as the hook (an owner decision). No change.

**Kilobyte squares (inline SVG 1).** There are 4 orange squares and 72 blue ones (two rows of 36), which I counted, and the caption explains how bytes are counted. It is a good, honest unit chart. *Colour:* working memory is **orange** here, and in the chart directly below it is **blue**. Fix: keep one colour for working memory in both charts (should).

**Log-scale byte bars (inline SVG 2).** The bars match the `<desc>` (4 B, 4,096, 73,728, 210,440, 454,215). Bars on a log axis that start at "1 B" make small values look bigger than they are, but the post says "log scale" twice, so this is acceptable. Two problems. "Hover a bar for the exact byte count" does not work on a phone; put the exact numbers in the labels (they fit). The orange bar means "emoji picture" here, while the post's other figures use orange for the lunar module (could).

**Four computers (inline SVG 3).** This is a clear schematic, marked "not to scale". The leader lines land on the right parts. The figure has its own inner caption and then the figcaption "Where the four computers sat." Merge the two (could).

**AGC loop (inline SVG 4).** A good diagram. The box sub-labels are about 9 px at desktop width.

**Core rope (inline SVG 5).** I checked the wiring against the labels. Ring A reads 1 0 1 0 and ring B reads 1 1 0 0, and the wires agree. This is a model explanatory figure.

**Mobile, all five inline SVGs (must).** At 390 px every one scales to about 40%. The square chart's labels, the bar labels, the schematic's call-outs and the loop's box text come out at roughly 3–5 px, which cannot be read (the screenshots show smudges). The SVGs use `width:100%` with a 900-unit viewBox and no narrow variant. Fix, in order of effort: (a) wrap each in a container with `min-width: 640px; overflow-x: auto` so phones scroll sideways instead of shrinking the text; or (b) for the loop and the schematic, ship a portrait version (inputs, AGC and outputs stacked vertically) chosen with a `<picture>`/CSS media query; (c) for the two bar charts, raise the label font to 22–24 units, which then renders at about 9–10 px.

**Mission video (06-mission.mp4, 58 s, 444 KB).** The frames I pulled (launch, undocking, coasting home) agree with the 12-stage list under it: same times, same programs. Three problems:
- *Controls cover the content (should).* With the video paused, the native control bar sits on the panel's last line. In the desktop screenshot "Lunar module computer (Luminary 099) off: folded inside the rocket, behind the CSM" is half hidden. Fix: add about 48 px of empty band at the bottom of the frame in `tools/mission_gif.py`, or put the program panel at the top.
- *Unreadable on a phone (must, part of the mobile item).* At 390 px the panel text, which is what the video exists to show, is about 4 px. Fix: render a portrait 720×1280 version for narrow screens, or larger panel text (the Earth and Moon art can shrink).
- *Small drawing faults (could).* The dashed trajectory is drawn over the Earth's disc (visible in the launch frame and the coasting-home frame, and in the Apollo 8 still). Draw the path behind the planets. Saying in the figcaption "the numbered list below is the video's script" would also give screen-reader users a transcript.

### 03 Travel tips! (08-many-tenants.md) — 08-tenants.svg

This shows the share of used erasable words with 1–5 tenants, LM above CM. I checked the numbers against the post: LM 64% single-tenant, so 36% shared ("623 of the 1,737 … (36%)"); CM 57%, so 43% ("722 of 1,694 (43%)"). The averages 1.61 and 1.65 also match. Honest and simple.
- The title says "read/write memory", the alt and the post say "erasable memory", and post 01 says "working memory". Use the post's own term, "erasable (working) memory" (should).
- The 4- and 5-tenant slivers carry no numbers, so the visible labels add up to 95% and 95%. Add one end label, "4–5: 5%" (could).
- The alt text is only the title. Give the finding: "In the lunar module 36% of the words the code names were shared by two or more jobs (623 of 1,737); in the command module 43% (722 of 1,694)." (should; this applies to every data chart below).

### 05 Math Against the Clock (16-math-against-the-clock.md) — stills/phase-09.png

I checked the arithmetic: 128:03:00 after 9:32 AM EDT on 16 July is 5:35 PM on 21 July, and docking was at 128:03:00. The program lists match item 9 of post 01. *Drawing:* at the docking moment the ascent stage (grey square) is drawn far from Columbia. Draw them joined, or retitle the still "Rendezvous" and use a time before docking (could). The post also owes two figures by its own EDITOR notes (the priority ladder, and the emulator still at line 204). `pub_gate` will block on them. The priority ladder (32, 30, 21, 20, 10, 7, with Waitlist above) would do more for a lay reader than the rendezvous still does.

### 06 Program Alarm (04-program-alarm.md)

**stills/phase-06-alarm.png (must).** The still is stamped 102:38:22, "first 1202", but its red banner reads **"PROGRAM ALARM 1202 / 1201 · GO"**. The first 1201 came at 102:42:18, four minutes later (the post's own table). In a post that times every alarm to the second, the picture shows an alarm that has not happened yet. Fix: the banner at this moment reads "PROGRAM ALARM 1202", and the alt text changes to match.

**04-dsky-nasa.jpg.** The provenance is good: NASA/Dennis Taylor, public domain, and the caption says it is the F-8 unit, not Apollo 11's. Two fixes.
- The alt says "green number displays at upper right", but in the photo the displays are unlit and grey. Change it to "unlit number displays" (should).
- Link the source page in the caption (the Commons/DVIDS file named in `img/PHOTO-CANDIDATES.md`, DVIDS683588) so the public-domain claim can be checked (could). Also consider moving or repeating this photo in post 01's "Talking to it" section, which explains the DSKY with no picture of one.

**04-spare-time.svg.** This is the best chart in the series for honesty. Each spare-time level is drawn with a chevron showing which way the bound points, P66 is left blank with "no figure given", and the caption says these are Eyles's estimates, not measurements. The alarm ticks match the table (38:22, 39:02, 42:18, 42:43, 42:58).
- There are two hollow circles near 102:38 (the two Noun 68 keyings) but only one label, placed beside the second, so a reader sees one event and a stray circle. Label them "V16N68 (1st)" and "(2nd)" (could).
- The "~13%" step lasts about five seconds and shows as a stub. Either widen the bracket or drop the claim from the alt (could).
- "radar drain ~13%" on a *spare-time* axis is a demand-against-supply comparison. It works, but give the shaded band a one-word key: "shortfall" (could).

**04-landing-replay-still.png (should).** This is a screenshot of our own replay, so there is no licence issue. The figcaption says only "The model raised its own first alarm at 38:18". The picture shows **1201**, while the flight's first alarm was a **1202**, and the panel reads "1 of 8 job slots in use … Navigation is keeping up" next to a lit alarm. A reader who glances at it will think the model matched the flight. Fix the caption: "The model's first alarm was a 1201 at 38:18, four seconds before the flight's first 1202; the table below lists all five." At 1200 px wide the image is unreadable on a phone. Crop it to the strip chart plus the right-hand panel (about 1150×450).

### 07 Carry On (12-carry-on.md) — stills/phase-07.png (should)

The times are right: 102:45:40 is 4:17 PM EDT. But the still shows a **flag planted beside Eagle at touchdown**. The flag went up during the moonwalk, about seven hours later. The phase-08 still (liftoff) then shows the descent stage with **no flag**, so the two stills contradict each other. Fix: remove the flag from phase 7 and add it to phase 8, and update the phase-07 alt ("with a flag beside it"). Also, the panel line "Collins on relay; P22 searches for Eagle start next pass" is not English. Write "P22 will search for Eagle on the next pass".

### 08 The Only Way Home (13-the-only-way-home.md) — stills/phase-08.png

The times are right (124:22:00 is 1:54 PM EDT on 21 July). The panel matches the alt. Columbia is half hidden behind the panel's top edge, in this still and in phase 7. Move it up about 20 px (could). Add the flag here (see 07).

### 09 Never Would Happen (14-never-would-happen.md) — stills/apollo8-p01.png

The times are right: 106:27:28 after 7:51 AM EST on 21 December is 6:18 PM EST on the 25th. "Lunar module: none" is a nice honest touch. The dashed free-return path crosses the Earth's disc (see video). Fine otherwise.

### 10 The Bugs That Flew (17-the-bugs-that-flew.md) — 17-bug-viewer.png (should)

The screenshot is current: the TRW 23 April / Eyles memo #88 text matches `bugs/index.html`. But the alt says "the flown Apollo 11 lines lit in amber", and the crop stops at line 570, before the flown lines 573–596 that are lit. Either recapture with the amber lines in frame (crop the left list away; the right column alone is about 880 px wide), or change the alt. At 1300×1250 the image's text is about 4 px on a phone. The narrower crop also fixes that.

### 11 Two Spacecraft, One Program (11-two-spacecraft-one-program.md)

**stills/phase-05.png.** The times are right (100:12:00 is 1:44 PM EDT). This is the "you are here" device used in a record-track post; see the series section.

**Figure 1, 4_file_overlap.png (should).**
- *The title says more than the bars show.* "Shared system files match routine for routine; mission files do not." The grey half includes plenty of system code: Fresh Start and Restart 70%, Alarm and Abort 71%, Restart Tables 50%, Interrupt Lead Ins 50%, Extended Verbs 36%. Fix: "The operating-system files share almost all their routine names; mission files share few", and have the prose name the exceptions.
- *The measure is never defined.* "IMU Mode Switching 96% (44 / 44)" cannot be reproduced from what is printed. The share is shared names ÷ names in either program, so 43 of 45. Put "share = names in both ÷ names in either" in the footer.
- *Small counts get the same weight as large ones.* "P76 100% (2/2)" and "Restart Tables 50% (2/1)" carry the same visual weight as Pinball's 242/243. Either fade files with fewer than 5 routines or sort within each colour by size.
- *Phone:* this is a 1300×1780 PNG with 48 rows, and the labels are about 4 px on a phone. Ship the 19 blue rows plus the bottom 10 as a short version, or render it as SVG with a larger base font.

**Figure 2, 1_raw.png (must).** The subtitles give **3,826** and **3,926** call/jump links. The post's table (line 43) gives **3,869** and **3,960**. One of them is from an older scan. Regenerate the figure from the same scan as the table, or footnote the difference. The figcaption also explains the dots and not the lines (grey = link in both, orange = link in one program only); add the lines.

**Figure 3, 2_luminary_on_comanche_sfs.png (should).** The left panel is the same image as Figure 2's left panel, so half the figure repeats. The right panel, as drawn, does not let a reader see that "matched routines sit where their partners sit": it looks like another hairball. The figure also hides the caveat the text gives (86% right where checkable, 694 of 809; 382 of the 470 renamed pairs agree on shape alone). Fix: drop the repeated left panel and colour the right panel by verdict. Use three colours: pair confirmed by name, pair with different names (unverified), and unmatched. Put "86% of name-checkable pairs correct" in the subtitle. At 2400 px wide, with two panels, the dots vanish on a phone. One panel at full width helps.

**Path.** These three images are served from `../figures/`, outside `blog/`. That works only if the whole repo is deployed. Copy them into `blog/img/` (could, but check before deploy).

### 12 Frequent Flyers (07-frequent-flyers.md)

**stills/mission-strip.png.** All rows check against the alt and the post. *Symbol clash (should):* in this strip a **hollow dot means "did not reach the Moon"**, and three paragraphs later in the lineage chart a **hollow dot means "reconstructed source"**. The same post uses one mark for two meanings. Fix: use the asterisk alone for reconstruction in the lineage chart (keep it hollow-free), or use a ring-with-dot there. The legend line at the bottom is grey 11 px text on navy. It is low contrast and about 4 px on a phone. *Phone:* 1100×300 shrinks to 390×106, so every program name is illegible. A two-column vertical version (mission ↓, CM | LM) would read at any width.

**07-lineage.svg.** The values match the post's table exactly (Apollo 12 97.5/99.3 … Skylab 68.3; Colossus 237 91.3, Sundance 77.1 hollow). The y-axis starts at 60%, which is labeled and fine for a line of shares. The dashed CM segment from Apollo 13 to 15–17 stands for the lost Apollo 14 program, but nothing says so. Add "Apollo 14 CM program lost" on the dash (should). The x positions are evenly spaced across uneven dates (May 1969 to 1975); "Skylab, ASTP" butts against the right edge, and the "68.3%" label sits on its marker (could).

**07-rankin.svg (must).** This chart contradicts its own text in two ways.
1. The text says: "We leave out Comanche 045 … and the Sundance reconstruction (0.58 times)". The chart **plots both**, Comanche045 (A10) and Sundance 306 (A9), with the same markers as the included points. Grey them out with a label "left out: rebuilt from Apollo 11 / unconfirmed reconstruction", or remove them.
2. The subtitle says "Dashed line = perfect agreement". The text says the two are "different units, so we expect the same size, not the same number", and finds ours 0.97–1.37× his. A diagonal labeled "perfect agreement" tells readers the opposite of the method. Relabel it "equal counts (y = x)" and shade the 1×–1.4× band the text reports.

Also, the label "Luminary116 (A12)" is printed on top of its dot. The alt should state the result: "Our counts run 0.97 to 1.37 times Rankin's 1972 counts across eight programs."

**07-moontrips.svg.** The values match the bullets (16 trips 10,640 (13%), 8 trips 9,580 (12%), CM 5 trips about 8,230, LM 1 trip about 4,680). The colours are the series' CM blue and LM orange. The chart is honest and clear. It needs only a findings alt and phone sizing.

---

## Series

### Under-illustrated posts: the one figure each most needs

- **02 A Computer Inside the Computer.** Its own EDITOR note asks for the right figure: the word **63545** as 15 bits, then flipped (14232), split into two 7-bit fields, each minus one, labeled 031 `DLOAD` and 060 `DSQ`. That is the one idea in the post a non-programmer cannot picture from prose. Also, `img/09-languages.svg` **already exists and is unused**: native 57/50%, interpretive 31/38%, data 11/12% of assembled words. Its interpretive share of instructions (31/88 = 35%, 38/88 = 43%) matches post 01's "35% … 43%". Drop it into "Where each language lives" today, with orange recoloured (see consistency).
- **04 Every Bit Had a Price.** A "ruler of steps" on a log scale, from the post's own numbers. Landing position at 2^24 m: one word steps 1,024 m; double precision steps about 6 cm. Near the Moon, the whole position at 2^27 m steps 0.5 m and the drift at 2^18 m steps about 1 mm ("512 times finer"). Add a 15-bit word drawn as sign + 14 bits, with the binary point after the sign. It shows "precision is a budget" without a formula.
- **13 The People in the Code.** Its only picture is a 1,300-px iframe. The iframe has no fallback, so the proof copy, RSS readers and screen readers get nothing, and it is very tall on a phone. Add a still of the egg viewer, open on the Shakespeare egg (or `NOLI SE TANGERE` in context), as the iframe's poster/fallback image with alt text, linking to the full-screen viewer.
- **14 Would Modern Tooling Have Helped?** A two-part figure. Left, a funnel of the work: 1,411 flags → 166 questions (57 aliases, 22 task references, 87 memory groups) → 65 read → 1 real hazard. Right, a waffle of the 25 flown faults, 4 caught (LNY-63, -64, -66, -74) and 21 not. That is the post's trade in one picture.
- **15 Does the Apollo 11 Architecture Stand Up?** The same 25-square waffle, re-coloured by the "majority of three" table: modern language 4, analyzer/contracts 4, model checking 5, only someone who knows the intent 11, design choice 1. Reusing 14's waffle ties the closing pair together and makes "about half" visible.

### Consistency of style

There are three visual families with no shared rules:
- **The stills** (pixel-art, navy, monospace panel). They are internally consistent.
- **The blog charts** (white, Georgia/Liberation serif): 07 ×3, 08, 09-languages, and the inline SVGs in 01. Post 06's spare-time chart is in a sans face.
- **The `figures/` PNGs** (off-white, DejaVu sans, matplotlib look).

That much variety could be tolerated. The colour meanings are not. Blue = CM and orange = LM in the stills, the mission strip, lineage and moontrips. But orange also means "working memory" (01 squares), "emoji picture" (01 bars), "interpretive code" (09-languages) and "only in this program" (Figures 2–3). Pick one rule for the series and write it down: **blue = command module, orange = lunar module**, everywhere. Charts that are not about the two spacecraft use one neutral ramp (the 08-tenants blues are a good model) plus a single accent. Hollow marks must mean one thing series-wide (see 12). The chart titles also use three terms for the same memory: "erasable", "read/write" and "working".

### The "you are here" stills

The device works. The timeline marker, the MET and Eastern time, and the two coloured program lines tell a reader where in the eight days the post stands and what each computer was doing. It also reminds readers that the series has two computers. Four costs:
1. **The pictures look alike.** The Moon is centred and the Earth sits small in the corner in phases 5–9, so the post openings of 05, 06, 07, 08 and 11 look the same at a glance. The information lives in the bottom 200 px. On a phone that band's text is 4–5 px, so the still is close to decoration there. Fix: render the stills at 2× with the panel text at 22–24 px, or crop the stills used in posts to the craft plus the panel (drop the empty sky).
2. **The stills repeat the opening time stamp.** Earlier rounds cut time-stamp openings. A still stamped "MET 102:38:22, Sun 20 July, 4:10 PM" at the top of a post brings the pattern back visually, and the 300-character alt texts read the stamp aloud first. Shorten the alts to the event and the two programs. The time is in the image and the text.
3. **The device has drifted out of the flight track.** It is used in 05 (machine) and 11 (record). Either keep it to the flight track (06–09), where "where are we in the flight" is the question, or keep it in 11 only if the post's opening is the undocking moment. 05's rendezvous still is the weakest fit and could give way to the priority-ladder figure the post owes.
4. **The cartoon has to be as accurate as the prose:** the 1201 banner in phase 6 and the flag in phase 7. One pass over `tools/mission_gif.py` checking each still against post 01's 12-stage list would catch both kinds of error.

---

## Top 8 fixes, ranked

1. **Must: make figures readable on phones.** Every chart, diagram, still and screenshot renders its text at 3–5 px at 390 px width. That covers post 01's five SVGs and the video panel, the 07/08 charts, the mission strip, Figures 1–3, and the replay and bug-viewer screenshots. Scroll containers for the SVGs, portrait or cropped variants for the stills and screenshots, a larger base font in the chart tools. Add a 390-px screenshot check to the publish gate (it already has a `phone` field).
2. **Must: 12, `07-rankin.svg`.** It plots Comanche 045 and Sundance, which the text says are left out, and calls y = x "perfect agreement" for counts the text says are in different units. Grey out or drop those two points; relabel the line "equal counts" and shade the 0.97–1.37× band.
3. **Must: 11, Figure 2.** The link counts (3,826 / 3,926) disagree with the post's table (3,869 / 3,960). Regenerate from the same scan or explain the gap.
4. **Must: 06, phase-06-alarm still.** It shows "1202 / 1201" at the first 1202, four minutes before any 1201. **Should: 07/08.** The flag is planted at touchdown in phase 7 and missing in phase 8. Fix them in `mission_gif.py` and the alts.
5. **Should: 06, replay still caption.** Say that the model's first alarm was a 1201, four seconds early, against the flight's 1202. Crop the screenshot to the strip chart and panel.
6. **Should: 11, Figures 1 and 3.** Narrow Figure 1's title claim, define the share, and fade files with tiny counts. In Figure 3, drop the repeated left panel, colour pairs by verdict, and carry the 86% (694/809) caveat.
7. **Should: one colour and symbol rule across the series.** Blue = CM, orange = LM, nothing else orange. Hollow means one thing (it clashes inside post 12). Use one term for erasable memory in chart titles. Label the dashed lost-Apollo-14 segment.
8. **Should: alt text and orphans.** Rewrite the data-chart alts (08, the three 07 charts, Figure 1) to state the finding. Fix the two alts that describe what is not in the picture (the bug viewer's amber lines, the DSKY's "green" displays). Embed the finished but unused `09-languages.svg` in post 02. Clear the owed figures `pub_gate` will block on: 02's word diagram, 05's priority ladder and emulator still, and 12's family tree.

Could-level items (Noun 68 labels, the stubby 13% step, the trajectory over the Earth's disc, Columbia clipped by the panel, the DSKY source link, `../figures` deploy path, video transcript note) are listed under each post above.
