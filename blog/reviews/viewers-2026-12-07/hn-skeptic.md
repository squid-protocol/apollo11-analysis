# Viewer review: the Hacker News AI-skeptic

Reviewed 2026-12-07 against the live pages under https://gitgalaxy.io/apollo-11/ (source commit 5d292b6), driven with headless Chrome at 1280x800 and at phone width. Screenshots and step files are in `/home/joe/.claude/jobs/423d14f4/tmp/hn-skeptic/`. Everything below is something I saw; what I could not test is listed at the end.

## 1. The top comment I would write

Seven "interactive explorers" on a dark dashboard, built by Claude, and I came in ready to close the tab. Three of them are better than that: the bugs page pins each 1969 anomaly memo to the exact lines at a fixed Virtual AGC commit, the interpreter page decodes every interpretive word and checks it against the listing (4,167 of 4,167), and the memory map shows which names overlay one erasable word, which you cannot get by reading ERASABLE_ASSIGNMENTS on GitHub. The landing "replay" is a hand-tuned scheduler model that fires the wrong alarm code (1201 where the flight had 1202); it says so, but 2,000 words down the page under a title that says "replayed". Every page still says DRAFT in the header and carries `noindex`, and the Back button does not work inside any of them.

## 2. Per viewer

**Twin routines (viewer/)**
- Real: the aligned two-column listing, and the unusually blunt disclosure: "Nobody read these 1,437 pairs individually... Many of the 470 renamed pairs agree on shape alone and are probably wrong."
- Decoration: the per-routine table of PageRank, "Archetype", fan-in/out and percentile ranks. Opened cold at `#r=TRNSPSPD` (shot `v-deeplink.png`), a matrix-transpose routine is labelled Archetype "I/O & Config Routines" on one side and "Interface Declarations" on the other. That is a classifier trained on something else, shown as fact.
- AI-UI tell: seven stat tiles. The tile text wraps as "no match / score 0.00 · pass / mark above 0.60", so the word "pass" sits next to a failing score. Plainer: "0.00 (needs 0.60)".
- The page lists pairs it does not believe: the dropdown includes "SERVICER ↔ SELCTSUB · structural guess (no layer agrees)". If no test agrees, why is it one of the 1,437?
- Layout: the listing starts about 1,500 px down at desktop; a "How to read this" box takes 300 px before any control. For TRNSPSPD (26 of 27 lines unmatched) the two sides are staggered, left code beside hatching and then hatching beside right code, so "side by side" shows nothing side by side.
- Jargon in "Method details": "follow the doom-dna function-identity method (E22)" and "sfs structure fingerprint", neither linked nor defined.
- Poking: `#r=NOSUCH` cold silently loads STRTGYRO and rewrites the hash to `#r=STRTGYRO`. Search for `<img src=x onerror=alert(1)>.*(` gives a clean "0 pairs match" (shot `v-weirdsearch.png`), no injection, no regex crash.

**Easter eggs (eggs/)**
- Real: 54 quoted lines with file and line, each checked by script against commit b2608ca.
- Missing: no link to the line on GitHub. The bugs page has "lines 573-596 on GitHub"; this page gives the file name as plain text.
- AI-UI tells: a glowing fake-DSKY "EGG 52" counter; a "Surprise me" button; category pills with counts.
- AI-prose tell, lede: "written by people, and they left themselves in it: childish jokes, grand quotes, thoughts typed half-finished, and snark, often in the most critical code there was." Colon setup, a list, and inflated stakes. Plainer: "54 jokes, quotations and asides from the Apollo 11 source, each shown on its line."
- "Pick a voice": the four voices are the agent's own sorting (the page admits "the agent's reading and may be wrong"), so the counts in the pills (22/8/13/11) are opinions with numbers on them.
- Poking: `#egg-9999` cold falls back to egg 1 and rewrites the hash, no message. `#egg-52` cold lands correctly (`e-52.png`). Arrow keys step; Tab reaches the pills with a visible outline.

**Bugs that flew (bugs/)**
- The best page. Each entry has the memo quote with author, date and memo number linked to the ibiblio PDF, the flown lines linked to GitHub at the pinned commit, and an "On Apollo 11" box that says "Not triggered" when that is the truth.
- Tells: the same glowing "BUG 01" counter; four labelled cards in a grid (WHAT COULD GO WRONG / WHEN / HOW LIKELY / ON APOLLO 11). The content justifies the boxes here.
- Prose: "Apollo 11's computer was not perfect, and its programmers knew it." A throat-clear. Start at "Each bug here was written down by MIT or its reviewers in 1969".
- Poking: `#bug-99` falls back to bug 1 silently. Phone layout swaps the sidebar for a select and does not overflow (`b-phone.png`).

**Landing replay (emulator/landing.html) and scheduler (emulator/index.html)**
- Real: every job, priority and slot count links to the Luminary lines; the flight record is cited row by row (Mission Report Table 5-I, Eyles, ALSJ); model alarms are listed in red beside flight alarms.
- What I saw running it with "Jump to next event" to MET 102:42:26 (`em-end.png`): Flight "1202 at 38:22 · 1202 at 39:02 · 1201 at 42:18"; Model "1201 at 38:18 · 1201 at 38:58 · 1201 at 42:10". Timing within 8 s, code wrong on the first two. The page admits it: "The timing comes out of the model. The code does not."
- Category error: the timing "comes out of the model" only after the load was fitted. From "What the replay assumes": "SERVICER's work in each phase is set so the spare time with no drain matches Eyles" and "Eyles gives 'perhaps 13%' for radar data in, but at 13.2% the model alarms with no display up, which did not happen in flight" so they used 14.7%, adding "One point of spare time is the difference between no alarms and constant alarms." A model that sensitive, tuned until the alarms land, is a calibrated illustration. The sentence "It is never told when to alarm" is true and leaves that out. Four of the job costs are labelled "guesses".
- Title "the Apollo 11 landing, replayed" claims more than the lede ("through a model of the computer's scheduler").
- The explainer heading "The display was the last straw" sits beside a model that cannot reproduce which resource ran out.
- It autoplays on load. The scheduler page also opens a tour popup uninvited: "Welcome aboard the lunar module" (`emi.png`). Onboarding copy; delete the greeting, keep the button.
- Features that are there because they were easy: "Boxcar" and "Variable SERVICER" scheduler designs, "Modern float64" arithmetic, 7 core sets. Counterfactual toggles with no sourced claim attached.
- No deep links: I cannot send someone to 102:38:22.

**Interpreter (interpreter/)**
- Real and new: pick an interpretive line, see the 15-bit word complemented, split into two 7-bit opcodes, each linked to its routine in INTERPRETER.agc. The check is stated with counts for both programs.
- Poking: `#Luminary099/CONIC_SUBROUTINES/999999` and `#Luminary099/NOSUCHFILE/99999` leave the stale hash in place, show the file from line 1 and an empty grey box on the right, no message (`i-badlabel.png`). Typing `zzzz<b>` into "Jump to label" and pressing Enter does nothing and says nothing.
- Keyboard: 15 focusable elements on the page; the listing rows are not among them. The core action, "pick an orange line", is mouse-only.
- No link out to the source file on GitHub. Phone: operand column is cut off ("DELT", "TIME", `i-phone.png`).

**Lineage (lineage/)**
- Real: any routine against any of 15 programs, with "Comanche 108: lost" shown as a hole and "Six of the 15 are reconstructions; Sundance's is not confirmed against the flown memory."
- Unit problem: "CALCTFF flew whole on 21 of 22 flights, including 16 of the 16 Moon trips we can check". There were nine crewed flights to the Moon. The figure counts each spacecraft's program per mission, and Apollo 15-17 three times; that is explained only inside the collapsed "Method details". Say "16 of 16 spacecraft-flights to the Moon".
- Weight: one render-blocking 8.3 MB script (2.54 MB gzipped). DOMContentLoaded at 1.7 s on a fast wired box, 51 MB heap.
- The method text cites `lineage/flights.csv`; that file is 404 on the live site.
- Poking: `#Luminary099/NOSUCH@Colossus237` and `#Bogus123/CALCTFF@Nope` both fall back to the default silently. Bad search text gives "no routine by that name in Luminary 099" (`l-search2.png`), the only viewer that answers a bad query properly.

**Memory map (memory/)**
- Real: `#Comanche055/E5,1610` shows five tenants and eight names on one word, each with its declaring line and the routines that use it. The definition of "tenant" is stated and called "an estimate", with both failure directions named.
- Lede says the colour shows "how many separate jobs took turns living in it". The data measures groups of names used in the same file. "Jobs" has a specific meaning in this computer (the Executive's); this is a category error in the first paragraph.
- Poking: the deep link lands, then the hash is rewritten to `E5%2C1610`. `#Comanche055/E9,9999` silently becomes `#Comanche055/W`. Searching `'; DROP TABLE--` gives no feedback.
- Keyboard: 11 focusable elements; none of the 2,048 squares.
- "Source: Virtual AGC transcriptions" with no commit and no link, unlike the other pages.

## 3. Method and numbers

One click away on five pages (a `details` or a footer); good. Figures that carry their own check: interpreter 4,167/4,167 and 5,004/5,004; twin 694 of 809; memory "no mismatches". Figures with no visible basis: egg category counts; twin PageRank, archetype and percentiles; the emulator's 80 ms, 30 ms, 20 ms and 4 ms job costs (labelled guesses, to their credit). The emulator states simulated versus recorded plainly, but at the bottom. Category errors: "replayed", "jobs" for name groups, "Moon trips".

## 4. Engineering

Measured with curl, gzip on the wire:

| Viewer | HTML | Data (wire / raw) |
|---|---|---|
| viewer | 12 KB | data.json 894 KB / 3.6 MB |
| eggs | 25 KB | inline |
| bugs | 28 KB | inline |
| emulator (each page) | 37 KB | inline |
| interpreter | 7 KB | 603 KB / 2.4 MB per program, loaded on demand |
| lineage | 11 KB | 2.54 MB / 8.3 MB, blocking |
| memory | 6 KB | 123 KB / 491 KB |

- No frameworks, no third-party requests on the live pages, no console errors or exceptions in any run; only the favicon 404. Emulator held 60 fps (121 frames in 2 s).
- `Cache-Control: no-cache` on the data files: every visit revalidates.
- Back button: every viewer uses `history.replaceState` only. On memory I clicked two chips, `history.length` stayed 2, and Back left the site. Same on viewer and lineage.
- Bad hash: six of six hashed viewers fail silently; four rewrite the URL to a default, interpreter leaves it stale with an empty panel.
- Mobile: no horizontal overflow on any page at 390 px. Twin viewer puts about 1,650 px of instructions and chips above the pair (`v-phone.png`).
- Header says "DRAFT" on every page and the HTML carries `<meta name="robots" content="noindex">`.

## 5. What earns respect

Pinned commit b2608ca. Line-level GitHub links on bugs and emulator. Scripted quote checks. "Probably wrong", "guesses", "may be wrong", "lost", "not confirmed" in the pages' own words. AI authorship disclosed by model name. Vanilla JS, view-source-able data, deep links on six of seven.

## 6. What to cut

The twin viewer's PageRank, archetype and percentile rows. The glowing EGG and BUG counters. "Surprise me". The auto-opening tour. The counterfactual scheduler toggles unless a post uses them. The "How to read this" box open by default. Pairs where "no layer agrees".

## 7. Top 10 fixes

1. **emulator, must.** Move "what is fitted, what is guessed, where it misses" above the fold; retitle away from "replayed"; say the load was tuned to the record.
2. **all, must.** Remove DRAFT and `noindex`, or stop calling the series published.
3. **all, must.** A bad hash shows "no such item" and keeps the URL; never a silent default.
4. **all, should.** `pushState` on user navigation so Back works.
5. **interpreter, memory, must.** Make rows and squares focusable with arrow-key movement; today the main action is mouse-only.
6. **lineage, should.** Split the 8.3 MB script per program and load on demand, as interpreter does; publish `flights.csv` or drop the reference.
7. **viewer, should.** Drop archetype, PageRank and percentiles; fix the "pass" wrap; filter out or clearly separate "no layer agrees" pairs; define or remove "doom-dna (E22)" and "sfs".
8. **eggs, interpreter, memory, should.** Link every cited line to GitHub at the pinned commit; give memory a commit.
9. **lineage, memory, should.** Fix the units: "spacecraft-flights", and "groups of names" in place of "jobs".
10. **eggs, bugs, emulator, nice.** Rewrite the ledes to say what the page contains; add a time deep link to the replay.

## Not tested

Screen readers; touch gestures (phone runs were viewport emulation only); throttled or slow-device load; Firefox and Safari; the tooltips' content; the last two model alarms of the replay (I stopped at 102:42:26); the scheduler page's tour beyond step 1; whether the 1,437, 54 and 14 item counts match the generators' output.
