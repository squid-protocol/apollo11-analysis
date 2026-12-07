# Proofread and click-through: the seven Apollo 11 viewers

Date: 2026-12-07. Reviewer: proofreader (fresh reader, one pass). Repo commit 5d292b6; live site https://gitgalaxy.io/apollo-11/.
Method: every word in the page HTML, the script strings and the JSON notes was read in the repo files; the live pages were driven in headless Chrome at 1280x800 and at a 390x844 phone viewport. Screenshots are in `/home/joe/.claude/jobs/423d14f4/tmp/proofreader/shots/`.

Live differs from the repo files in four ways, all added by the site bundler (checked with `diff`): a top bar (GitGalaxy / Apollo 11 series / Back to the post / draft), a forced dark theme, a `noindex` tag, and the Google Fonts link removed. `viewer/data.json`, `interpreter/data.js` and `memory/data.js` are byte-identical live.

Already known to the coordinator and not repeated in the fix lists: British spellings on all pages (colour, maths, neighbouring, behaviour, centre, recognises); the phone "Open the viewer" link emitted inside the iframe tag. Two British forms not in that list are given below (grey, cancelled, backwards, "bracket" for parenthesis).

Quoted 1969 source and memo text was left alone throughout.

---

## 1. Twin routines (`viewer/index.html`, `viewer/data.json`)

### Objective text fixes

| Where | Before | After |
|---|---|---|
| index.html:148 (Method details, Source) | `plus 475 renamed pairs proposed by sfs` | The page says 470 everywhere else (line 104, twice) and the Kind dropdown adds to 470 (41 + 47 + 382). One of the two numbers is wrong; the data says 470. Owner to confirm, then make line 148 agree. |
| index.html:104 | `Found a bad pair? <a>open an issue</a>.` | `Found a bad pair? <a>Open an issue</a>.` (new sentence after the question mark) |
| index.html:182 (WHY, full twin) | `the code or its shape match` | `the code or its shape matches` (verb agrees with the nearer subject) |
| index.html:187 (WHY, disguised copy) | `the code or its shape match` | `the code or its shape matches` |
| index.html:269 | `All kinds (1437)` | `All kinds (1,437)` (the count line under it prints `1,437 of 1,437`; use `toLocaleString()` here too) |
| index.html:189 and the Kind dropdown | `structural guess (no layer agrees)` | `structural guess (no test agrees)`. The page calls them "tests" everywhere a reader sees; "layer" appears only here. |
| index.html:116 | `Uncoloured lines` | `Uncolored lines` (in the known British-spelling set; listed because it is a different word from "colour") |
| index.html:6 `<title>` | `Apollo Twin Routines` | Does not match the heading (`Comanche055 ↔ Luminary099: twin routines side by side`), and says "Apollo" where the page is Apollo 11 only. Suggest `Twin routines: Comanche 055 and Luminary 099 side by side`. |
| index.html:145 | `adapted to AGC assembly` | AGC is never spelled out on this page. `adapted to Apollo Guidance Computer (AGC) assembly`. |
| index.html:148, 172-176 | `GitGalaxy` | Used five times and never said to be the author's code scanner. Add four words at first use (`GitGalaxy, the author's code scanner`). |
| index.html:104 | `the post's main figures` | Which post is never named or linked on the page. `the figures in "Two Spacecraft, One Program"` with a link. |

### Notes
- "Start here" chip labels do not use the page's own kind names: `perfect twin` (kind: full twin), `renamed twin` (kind: disguised copy (renamed)), `wrong guess` (kind: structural guess), `same name only` (kind: namesake (name only)), `same comments, new code` (kind: annotated namesake). A reader who clicks "perfect twin" lands on a card labelled "full twin". See Judgment calls.

## 2. Easter eggs (`eggs/index.html`, `eggs/eggs.json`, `eggs/template.html`)

All 54 notes read. The embedded data in `index.html` equals `eggs.json`.

### Objective text fixes

| Where | Before | After |
|---|---|---|
| eggs.json n=52 blurb | `who "usually talk of a noun and a verb" (Henry VI, Part 2)` | Every other note uses single quotation marks; this one uses double. Make the viewer one or the other (American style, and the posts, use double). |
| eggs.json n=54, n=56, n=71 | `The bracket is never closed.` / `admits in a bracket` / `a warning in Latin brackets` | In American English ( ) are parentheses: `The parenthesis is never closed.` / `admits in a parenthesis`. n=71: `Latin brackets` reads as if the brackets were Latin; `adds a warning in Latin, in parentheses`. |
| eggs.json n=68 blurb | `The comment that jumps to it reads` | A comment does not jump. `The comment on the jump to it reads`. |
| eggs.json n=7 blurb | `The keyboard and display code the astronauts used (the DSKY) is officially called the pinball game.` | The parenthesis attaches "the DSKY" to the code; the DSKY is the keyboard and display. `The code for the astronauts' keyboard and display (the DSKY) is officially called the pinball game.` |
| eggs.json n=8, n=9 | `greets whoever enters it...` / `...and 21 lines later` | Three periods here; the twin viewer uses the ellipsis character (`Loading routine data…`). Pick one. |
| template.html `aria-label` | `All easter eggs` | `All Easter eggs` (capital E, as in the `<title>`) |
| template.html `<title>` | `Apollo 11 Easter Eggs` | Heading is `The people in the Apollo 11 code`; the series index calls it `Easter eggs`. See the naming table. |
| eggs.json n=16; footer | `Blair-Smith wrote the AGC's assembler`; `Virtual AGC` | AGC is never spelled out on this page. Spell it out once in the lede or footer. |
| eggs.json n=9 | `like a shop door` | British; American is `like a store door` or `like a shopkeeper`. (Low priority.) |

### Notes
- The eggs are numbered 1 to 71 with gaps (no 3, 4, 36, 37, 39 to 51), so the last egg reads `EGG 71` under a button that says `All (54)`. Counts are right (22 + 8 + 13 + 11 = 54; 54 listed). See Judgment calls.

## 3. Bugs that flew (`bugs/index.html`, `bugs/bugs.json`, `bugs/template.html`)

All 14 entries read (summary, what, when, odds, day, fix note, citation, highlight tags). Embedded data equals `bugs.json`.

### Objective text fixes

| Where | Before | After |
|---|---|---|
| bugs.json n=3 summary | `cancelled the wrong task` | `canceled the wrong task` (American; not in the known list) |
| bugs.json n=2 title, summary, what, hl tag | `Navigation run backwards in time`, `integrated ... backwards in time`, `step backwards`, `even backwards` next to `a backward step`, `backward integration` | The note uses both forms. American is `backward` throughout (outside the quoted report text, which keeps `backwards integration`). |
| bugs.json n=11 what | `storage for the LM's position and velocity` | `storage for the lunar module's position and velocity`. "LM" is otherwise only inside quotations on this page and is never defined. |
| bugs.json n=8 odds | `costing about .09 ft/s or '.05 lbs of fuel'` | `costing about 0.09 ft/s or '.05 lbs of fuel'` (leading zero in the page's own words; the quoted figure stays as written) |
| bugs.json n=7 hl tag | `noun 60: the altitude line reads HCALC` | `Noun 60: ...` (the note's own text writes `Noun 60`, `Noun 63`; only the quoted report has lower case) |
| bugs.json n=14 odds, day | `(Program Alarm has the sources)`; `Program Alarm tells that story.` | A reader of this page cannot tell that Program Alarm is a post. `(the post Program Alarm has the sources)` and link it: `../blog/04-program-alarm.html`. |
| bugs.json n=1 odds; n=13 odds; n=14 fixnote | `Eyles's workaround`; `Eyles calls it`; `Eyles wrote the change request` | Eyles is never introduced. First use: `Don Eyles, who wrote the landing's ignition code,` (the eggs page already says this of him). |
| bugs.json n=1 fixnote; n=3 odds; n=5 | `TRW's listing review`; `TRW found it` | TRW is never said to be NASA's outside reviewer. Add a phrase at first use. |
| bugs.json n=9 odds | `reported by Bob Pearson` | Named without saying who he is. Add his role or drop the name to `reported from the simulator`. (Owner: needs the fact.) |
| bugs.json n=1, 4, 5, 7, 12, 13, 14 `day` | `102:33:05`, `102:38:22`, ... | The page never says these are hours:minutes:seconds since launch. The landing replay does (`MET, hours:minutes:seconds since launch`). Add the same gloss once, in the lede or under "On Apollo 11". |
| bugs.json, several `day` fields | `(Mission Report)` | Never identified or linked. First use: `(Apollo 11 Mission Report)`, linked as on the landing replay. |
| bugs.json n=9 fixnote | `PCR 839` | PCR is explained only in entry 14 (`the change request, PCR 848`). Gloss it here, the first use: `program change request (PCR) 839`. |
| template.html footer vs notes | `Luminary 099 rev. 1`; notes: `LUMINARY revision 99`, `Apollo 11 flew revision 99`, `Luminary 69` | One program, three spellings on one page: `Luminary 099`, `LUMINARY revision 99`, `Luminary 69`. Suggest `Luminary` in the page's own words, capitals only inside quoted memo text, and say once that revision 99 is Luminary 099. |
| template.html, `listing()` | `lines 573-596 on GitHub` | The twin, lineage and emulator pages print line ranges with an en dash (`lines 393–616`). Use the en dash here too. Same for `revisions 108-113` in n=14. |

### Notes
- Not changed, original typos in quoted documents: `igntion` (n=13 quote), `MODREG = O`, `POO` (n=2), `LNY89` (n=2 fix note).

## 4. Landing replay and scheduler emulator (`emulator/landing.html`, `emulator/index.html`)

The two pages share one script; captions, tooltips, glossary, tour text and both pages' notes were read.

### Objective text fixes

| Where | Before | After |
|---|---|---|
| both, lane tooltip (Interrupts) | `Grey is time the hardware took` | `Gray is time ...` (American; not in the known list) |
| index.html "What the code fixes" | `.061 s to set up, .083 s per iteration, .065 s to finish`; `.205 s per pass` | `0.061 s`, `0.083 s`, `0.065 s`, `0.205 s`. The same page's narration prints `0.12 s` and `0.18 s`. |
| index.html, notes | `“Boxcar” and “Variable SERVICER”` (curly) but `"Last answer, rescaled"` and `"LESS THAN LAMBERT"` (straight) | One quote style per page. The rest of both emulator pages uses curly. |
| both | apostrophes | Straight everywhere (`computer's`, `Kepler's`) except inside the crew quotations (`“It’s a 1202.”`, `“We’re Go ...”`). Mixed straight and curly on one page. |
| index.html controls | `8, Luminary (LM)`, `7, Comanche (CM)`, `Eight core sets in the LM`, `the CM's number`, cell text `not in CM` | LM and CM are never spelled out on this page. `8, Luminary (lunar module)`, `7, Comanche (command module)`; then LM/CM are fair. |
| both | `the AGC's built-in language`, `The AGC's Executive`, `The AGC had no floating point` | AGC is never spelled out on either page. Add `Apollo Guidance Computer (AGC)` at first use. |
| index.html `<title>` | `AGC Scheduler Emulator` | Heading is `Math in slices: the Apollo 11 scheduler`. Title should carry the same name; AGC is undefined. Suggest `Math in Slices: the Apollo 11 Scheduler`. |
| index.html, steal tooltip | `the Apollo 11 landing page uses 13.36%` | Not a link and not the page's name. `the landing replay (landing.html) uses 13.36%`, linked. |
| index.html tooltips and notes | `Eyles's later idea`, `as Eyles describes`, `from Eyles and the Mission Report` | Eyles is never introduced on this page (the landing page has `Don Eyles` once, in Sources). Give his first name and role at first use. |
| landing.html "The cause" | `(Grumman later measured at most 13.36%)` | Grumman is not said to be the lunar module's builder. Add three words. |
| landing.html event list | `Duke: “We’re Go on that alarm.”` | Duke is not introduced (Charlie Duke, the capsule communicator in Houston). Aldrin and Armstrong appear without first names or roles too; fine for those two, not for Duke. |
| landing.html NOW line | `MET 102:37:31 P63 braking. Flight record 37:30: P63 braking phase, 4½ minutes after the descent engine lit at 102:33:05.` | Three time formats in one line (`102:37:31`, `37:30`, `102:33:05`). The record list drops the `102:`; say so once (`times in the list are minutes:seconds after 102 hours`) or print the hours. |
| landing.html event at 38:45 | `Radar updates enabled (Aldrin keys 57).` | `(Aldrin keys Verb 57)`: the bare `57` is unexplained. |
| landing.html footer | `Part of squid-protocol/apollo11-analysis.` | Not a link. Link it. |
| both, "What the replay/emulator assumes" | `is our allocation`; `guesses` | "our" has no antecedent on a page built by one author; `is this page's allocation`. (Low priority.) |

## 5. Interpreter (`interpreter/index.html`)

### Objective text fixes

| Where | Before | After |
|---|---|---|
| lede and bottom note | `How this page was made, and how far to trust its labels` (details) and `How this is made.` (note under the listing) | Two sections with nearly the same name and overlapping text (both give the 4,167 and 5,004 checks). Rename the lower one (for example `How each line is labeled`), or merge the two. |
| line with `LABEL`, details, note | `Luminary 099`, `Comanche 055` | With a space here; `Luminary099`, `Comanche055` on the twin, eggs and emulator pages. See the consistency table. |
| card text | `stored plus one so that zero can mean "no opcode"`; `"Runs it" links` | Straight double quotes; the emulator pages use curly. Series-wide choice needed. |
| note | `"Runs it" links go to the label` | The link text on the card is lower case, `runs it`. Match one to the other. |
| preset chips | `title="landing"` on P63LM | The other four tooltips are phrases (`the Kepler loop`, `the dispatcher`); `landing` → `the landing program`. Tooltips do not show on phones at all (see Judgment calls). |
| details | `Virtual AGC's transcription` | AGC never spelled out on this page. |

## 6. Routine lineage (`lineage/index.html`)

### Objective text fixes

| Where | Before | After |
|---|---|---|
| Method details, Sources | `The numbers here are the ones in blog post 07` | The published posts are not numbered; "07" is a repo file prefix (`07-frequent-flyers`) and the post is eleventh in the series order. `the ones in the post Frequent Flyers`, linked. |
| lede | `(1973-75)` | En dash in a year range: `(1973–75)`. Same for `60-99%`, `30-59%`, `Apollo 15-17` if the series uses en dashes in ranges; the line-number ranges on this page already do (`lines 393–616`). |
| column head | `Skylab, ASTP` | ASTP is never spelled out; the lede says `Apollo-Soyuz`. `Skylab, Apollo-Soyuz`. |
| Method details, Flights | `Skylark four` | Skylark (the program) has not been introduced in the text; a reader sees `Skylab` everywhere else and will take it for a typo. `the Skylab and Apollo-Soyuz program, Skylark, four`. |
| start chips, tiles, dropdown | `borrowed from the LM`, `CM autopilot, never in the LM`, `no LM`, `· LM ·` | LM and CM are never spelled out on this page (the strip rows say `Command module`, `Lunar module`). Spell out in the lede: `for both spacecraft, the command module (CM) and the lunar module (LM)`. |
| start chip | `added for the J missions` | "J missions" is NASA jargon, unexplained. `added for Apollo 15-17`. |
| Method details | `"Flew whole" means` | Straight quotes; see the consistency table. |
| `<title>` | `Apollo Routine Lineage: any routine, any mission, side by side` | Heading is `Any routine, any mission: Apollo code side by side`. Same words, different order; make the title the heading. |
| tile text | `Sundance 306` | The program id is `Sundance306ish` and the Method details say it "is not confirmed"; the display name silently drops "ish". Not an error, but the reader never learns why the deep link says `306ish`. |

## 7. Memory map (`memory/index.html`)

### Objective text fixes

| Where | Before | After |
|---|---|---|
| bottom note | `post 03 shows them at work` | Same problem as lineage: "03" is a repo file prefix (`03-math-in-slices`), and https://gitgalaxy.io/apollo-11/blog/03-math-in-slices.html returns 404. The live post about the scheduler is Math Against the Clock (or Program Alarm). Name and link the live post. |
| table head | `Bank`, `words named`, `used by code`, `shared (2+ tenants)`, `mean tenants per used word` | First column capitalized, the rest not. Capitalize all five. |
| bank headings | `E3 (switched)` | "switched" is never explained. One clause in the note: `banks E3 to E7 are switched: only one is in view at a time`. (Owner to confirm wording.) |
| tenant cards | tags `IN`, `OUT`, `TMP`, `DSP`, `PL`, `PRM` | Shown as badges beside names with no key anywhere on the page. Add a one-line key to the legend. |
| bottom note | `from our own reading` | "our" on a one-author page; `from this project's own reading`. (Low priority.) |
| page | no "How this page was made" disclosure | The twin, eggs and interpreter pages each carry an AI-use disclosure under the lede; the memory, lineage, bugs and both emulator pages do not. See the consistency table. |

---

# Part B: functional findings

All runs on the live site, fresh Chrome profile, 1280x800 unless marked phone (390x844). The only console/network problem in any run was the favicon 404 (ignored as instructed). No JavaScript exception on any page.

## Deep links (each opened cold)

| Link | Landed on | Selected and in view? | Shot |
|---|---|---|---|
| viewer `#r=TRNSPSPD` | TRNSPSPD, annotated namesake | Yes; dropdown shows it | twin-dl-TRNSPSPD.png |
| viewer `#cm=R60CSM&lm=R60LEM` | R60CSM ↔ R60LEM, disguised copy (renamed) | Yes | twin-dl-R60.png |
| viewer `#cm=WCALC&lm=NOGIMLOC` | WCALC ↔ NOGIMLOC, disguised copy (renamed) | Yes, but the pair's panel starts below the fold at 800 px (guide and controls fill the first screen) | twin-dl-WCALC.png |
| eggs `#egg-52` | Egg 52, Shakespeare | Yes; rail item in view | eggs-dl-52.png |
| eggs `#egg-64` | Egg 64 | Card yes. The rail scrolls toward it but the current item sits below the bottom of the window | eggs-cold-64.png |
| eggs `#egg-69` | Egg 69, ELVIRA and ZERLINA | Card and rail yes; the lit line is below the fold at 800 px | eggs-cold-69.png |
| bugs `#bug-1`, `#bug-2`, `#bug-3`, `#bug-5` | The named bug | Yes | bugs-dl-1/2/3/5.png, bugs-cold-5.png |
| bugs `#bug-14` | Bug 14 | Card yes. **The left rail does not scroll: it shows bugs 01 to 06 and the selected bug 14 is out of sight** (the bugs page has no rail-scroll code; the eggs page does) | bugs-cold-14.png |
| interpreter `#Luminary099/CONIC_SUBROUTINES/711` | CONIC_SUBROUTINES line 711, KEPLOOP DLOAD DSQ, word 63545 | Yes, line outlined and decoded | interp-dl.png |
| lineage, all five (`CALCTFF@Colossus237`, `CONCAUL@Artemis072`, `CSINEXT3@Sundance306ish`, `FLESHPOT@Luminary069`, `STARTP66@Luminary099`) | The named routine and right-hand program | Yes (panel starts just below the fold) | lin-1.png to lin-5.png |
| memory `#Comanche055/E5,1610` | E5,1610, command module, 5 tenants, 8 names | Yes, square outlined, card beside it | mem-dl-cm.png |
| memory `#Luminary099/E5,1400` | E5,1400, lunar module, 3 tenants, 3 names | Yes | mem-dl-lm.png |

None landed on the default state. Reload on a deep link (bugs) kept the item. The memory page rewrites the address bar to `#Comanche055/E5%2C1610` on load (comma percent-encoded); the link still works, but a reader who copies the URL gets the uglier form.

## Bad hashes and empty states

| Step | What happened |
|---|---|
| eggs `#egg-9999` cold | Shows egg 01 and rewrites the hash to `#egg-1`. No message. (eggs-cold-bad.png) |
| eggs: on egg 69, change the hash to `#egg-9999` or `#egg-3` (a number in a gap) | Nothing changes: egg 69 stays on screen under a URL that says 9999. |
| bugs `#bug-9999` cold | Shows bug 01, hash rewritten to `#bug-1`. No message. |
| lineage `#Nope/XYZ@Nothing` cold | Falls back to CALCTFF vs Colossus 237, hash rewritten. No message. (lin-bad.png) |
| memory `#Bogus/E9,9999` cold | Falls back to the lunar module, TLAND. No message. |
| **interpreter `#Nope/NOFILE/99999` cold** | Lunar module, first file in the list (AGC_BLOCK_TWO_SELF-CHECK), no line selected, and **the decode card on the right is empty**. The hash stays as typed. The other viewers fall back to their default example; this one should too. |
| viewer: search `ZZZZQ` | "0 pairs match. Loosen the file, kind or search above." and "No pair selected." Good. (twin-nomatch.png) |
| lineage: search `ZZZZ` | "no routine by that name in Comanche 055". Good. (lin-nomatch.png) |
| interpreter: Jump to label `NOSUCHLABEL` | Nothing happens and nothing says so. |
| memory: Find a variable `NOSUCHVAR` | Nothing happens and nothing says so. (An address such as `E3,1400` and lower-case `tland` both work; the placeholder does not say addresses are accepted.) |

## Back button

On every viewer, choosing an item (list, Prev/Next, dropdown, tile, square, "runs it") replaces the current history entry. `history.back()` after selecting an item therefore leaves the viewer altogether (observed on eggs, bugs, interpreter and memory: the tab went back to the page before the viewer). Only the hash links ("Start here" chips on the twin and lineage pages) add a history entry; there Back returned to the previous pair (twin: back from V97E40.6 ↔ TIG-5 to WCALC ↔ NOGIMLOC). This is a design choice, but it is inconsistent between chips and every other control, and a reader who follows "runs it" on the interpreter (which jumps to another file) cannot get back to the line they came from.

## Links on the pages (curl, following redirects)

| Link | Result |
|---|---|
| Top bar: GitGalaxy → `/` | 200, "GitGalaxy: see any code repository as an interactive 3D galaxy" |
| Top bar: Apollo 11 series → `/apollo-11/` | 200, "Taking Apart the Software That Landed on the Moon" |
| Top bar: ← Back to the post | Appears only when the visitor arrived from a `/apollo-11/blog/` page (referrer check). Opened from the series index, from a search engine or from a shared link, **no viewer links to its post**, and no viewer's own text names its post. |
| "open an issue" (twin, eggs, interpreter) → github.com/squid-protocol/apollo11-analysis/issues | 200 |
| bugs: 14 document links (ibiblio.org/apollo/Documents/...) | all 200 |
| bugs: "lines N-M on GitHub" (all files used, commit b2608ca) | all 200 |
| emulator: every "open on GitHub" source URL in `sources.json` | all 200 (51 distinct URLs checked across bugs and emulator) |
| landing: Mission Report PDF (nasa.gov) | 200, PDF |
| landing: "Tales from the Lunar Module Guidance Computer" (doneyles.com) | 200 |
| landing: Apollo Lunar Surface Journal | 200; target's title is "The First Lunar Landing" (the journal's landing chapter, which is what the text cites) |
| lineage: the two "source" links under the listing heads | Built from the same commit; pattern checked, not every routine |
| Not links, but read like them | footer names `github.com/virtualagc/virtualagc` (eggs, bugs) and `squid-protocol/apollo11-analysis` (landing, scheduler) as plain text; "blog post 07" (lineage); "post 03" (memory); "Program Alarm" (bugs); "the Apollo 11 landing page" (scheduler) |
| No link to Virtual AGC's site or to the methods page on any viewer | Not present, so nothing to test |

## Controls

**Twin routines.** File and Kind dropdowns, search box, pair dropdown, Prev/Next, ← → keys, Hide/Show guide, six "Start here" chips, both disclosure sections, hover definitions: all do what they say. Search `r60` gave "2 of 1,437 pairs match" and two options. Tooltip shown on hover (twin-tip.png); it covers the scores under it.

**Easter eggs.** Five category buttons: counts on the buttons equal the items listed (54, 22, 8, 13, 11). Prev/Next wrap inside the category. "Surprise me" picks another egg in the current category. ← → keys work. "How these were found" opens.

**Bugs.** Four filter buttons: 14, 2, 11, 1, each equal to the items listed. "The fix" tab works on every bug (all 14 have a fix listing) and shows the fix note; moving to another bug returns to "The code that flew". Prev/Next and keys work. The header says "one more showed up during the flight" and the filter says "Happened on Apollo 11 (2)": consistent.

**Landing replay.** Play/Pause, Reset, speed (1×, 3×, 6×), lane buttons and "source" buttons (each opens the listing; every `data-src` key resolves), header anchor links, tooltips (appear after a short delay): work. Run to touchdown gives "Model alarms: 5 (flight: 5)": model 1201 at 38:18, 38:58, 42:10, 42:40, 43:10 against flight 1202 at 38:22, 1202 at 39:02, 1201 at 42:18, 1202 at 42:43, 1202 at 42:58 (land-end-full.png). That matches the page's own caveat (all five within about 12 s; the model calls every one 1201).
- "Step 10 ms": the only clock on the page shows whole seconds, so pressing it changes nothing visible.
- "Jump to next event": stops two seconds before each event. After the last event it stops at 102:45:38 and further presses do nothing; the button is not disabled and the replay does not finish until Play is pressed.
- While the model's alarm is up, the NOW line reads "Flight record 38:22: 1202 alarm" beside a PROG ALARM register showing **1201** (land-tip.png). Explained three screens down; at the point of reading it looks like an error.
- The load legend still lists "Kepler 0%" and the lane "PRIO7 / Not used in descent".
- Core-set and VAC cells clip their job names ("SERVIC…", "SERV…") at 1280.

**Scheduler emulator.** Presets (Coasting, Powered descent, Overload, Apollo 11 drain), three sliders, Scheduler design, Core sets, Kepler's first guess, Arithmetic, Speed, Play/Step/Reset, the nine-step tour (Back, Next, "Skip ahead to the alarm", Finish, Close): all work. Boxcar relabels RESTARTS as OVERRUNS; 7 core sets greys cell 8 ("not in CM").
- **The guided tour opens by itself on a first visit** and its box covers the right-hand controls (sched-tip.png). It is remembered as seen only after Close/Finish.
- The four preset buttons show no pressed state, so nothing says which load is running.
- Edge text: under overload the solve summary reads "0.00 s of computing spread over 4.05 s of clock in 0 slices; longest pause 0.00 s."
- The canvas strip chart has no text alternative (`<canvas id="cv">` with no label or fallback).

**Interpreter.** Computer and Source file dropdowns, five example chips, clicking a line, "runs it" (went to INTERPRETER line 72, DLOAD): work. 84 files listed for the lunar module. Switching computer while on a file the other program lacks drops to the first file, line 1, without saying so. "runs it" is an `<a>` with no `href`: it cannot be reached by keyboard. The example chips explain themselves only in hover titles.

**Routine lineage.** Both program dropdowns (15 programs each), both search boxes (arrow keys, Enter, Escape), the candidate links, flight-strip tiles, six chips, Prev/Next routine, Hide/Show guide, Method details: work. Counts: 15 programs listed; "of 22 flights", "16 Moon trips", "15 programs" in the sentence agree with the Method details. Tile tooltip for Sundance reads "Sundance  306" with two spaces (the `nice()` rename inserts a second one). Candidate links and tiles are click-only elements without `href`/button role. At 1280 the Program dropdowns clip their text ("Comanche 055 · CM · Apollo ʼ", lin-3.png).

**Memory map.** Computer dropdown, variable search (names, lower case, addresses), five chips, squares, table view: work. 2,048 squares drawn. Bank headings equal the table rows (lunar module: E0 165 used, 11 shared ... All 1,737 used, 623 shared).

## Phone (390x844)

No page scrolls sideways (`scrollWidth` 390 = `innerWidth` 390 on all eight pages); long code lines scroll inside their own boxes.

| Page | Finding | Shot |
|---|---|---|
| All | Top-bar links "GitGalaxy" and "Apollo 11 series" are 12 px tall | ph-*.png |
| Memory | **Each memory word is a 9x9 px square**; 2,048 of them. Not tappable with a finger. The selected word's card is below all eight banks, about five screens down from the map | phfull-memory.png |
| Interpreter | Listing rows are 18 px tall; example chips 23 px; "runs it" wraps to two lines. The operand column is cut at the right edge until the listing is scrolled sideways | phfull-interp.png |
| Lineage | Flight strip shows four and a half of nine mission columns and scrolls sideways inside the panel; tile names are cut ("Coloss…", "same n…"); "Next routine ›" wraps to three lines; candidate links 19 px tall | phfull-lineage.png |
| Twin | Chips 35 px tall, Hide 36 px; definitions are tap targets 20 px tall. Listing columns are about 150 px each, so most lines wrap | phfull-twin.png |
| Landing, scheduler | "source" buttons 22 to 25 px tall (over 30 of them); lamps 30 px | phfull-landing.png, phfull-sched.png |
| Eggs, bugs | Fine. The bug dropdown clips long titles ("…the computer's tim") | ph-eggs.png, ph-bugs.png |
| Twin, lineage | The ≠ sign renders touching the next word ("marked ≠have") in the fallback font, desktop too | twin-dl-WCALC.png |

## Embeds inside the posts (1280-wide window)

Five posts embed a viewer (twin, eggs, interpreter, lineage, memory); Program Alarm, Math Against the Clock and The Bugs That Flew link out instead. Each iframe loads lazily when scrolled to, loads the right deep link, and correctly hides the top bar. But:

| Post | Frame | Viewer content inside | Result |
|---|---|---|---|
| Two Spacecraft, One Program | 664 x 1100 | 3,556 px tall | Frame scrolls inside the scrolling post. The first frame-height is title, guide, chips and controls; the WCALC ↔ NOGIMLOC pair the post is pointing at starts below it (emb-twin.png) |
| The People in the Code | 664 x 1300 | 1,535 px | Small inner scroll. Opens on egg 01, not an egg the post discusses |
| A Computer Inside the Computer | 664 x 1250 | 2,141 px | Inner scroll |
| Frequent Flyers | 664 x 1200 | 2,868 px | Inner scroll; listing far below |
| Many Tenants | 664 x 1150 | 2,992 px | **The frame shows the map; the tenants of E5,1610, which the post sends the reader to see, are about 1,800 px further down inside the frame** (emb-memory.png) |

The cause is the same in all five: the post column makes the frame 664 px wide, which puts every viewer into its narrow, stacked layout, so the content is two to three times taller than the frame. All five therefore have a scrollbar inside a scrolling page. Also, in the People in the Code post the link under the embed reads "Open the The people in the Apollo 11 code: easter-egg viewer →" (doubled "the The", lower-case "easter").

## Counts

| Page | Shown | Actual |
|---|---|---|
| Eggs | All (54); 22, 8, 13, 11 | 54 in `eggs.json`; categories add to 54 |
| Bugs | All (14); 2, 11, 1 | 14 in `bugs.json`; statuses add to 14 |
| Twin | "1,437 of 1,437 pairs"; "967 ... plus 470"; kinds 690+70+106+56+45 = 967 and 41+47+382 = 470 | 1,437 pairs in `data.json`. Line 148 says 475 (see fixes) |
| Lineage | "Fifteen ... programs", "Loading 15 programs" | 15 in each dropdown; 15 program tiles plus "Comanche 108: lost" and two "no LM" |
| Memory | "2,048 words ... eight banks of 256" | 2,048 squares, 8 banks |
| Landing | "five alarms", "(flight: 5)" | 5 flagged events in the record |
| Scheduler tour | "Step 1 of 9" | 9 steps |

---

# Cross-viewer consistency

| Item | Twin | Eggs | Bugs | Landing / scheduler | Interpreter | Lineage | Memory |
|---|---|---|---|---|---|---|---|
| Program name | Comanche055, Luminary099 | Comanche055, Luminary099 | Luminary 099, Comanche 055; also LUMINARY revision 99, Luminary 69 | Luminary099, Comanche055 (footer, source panel); "Luminary (LM)" | Luminary 099, Comanche 055 | Luminary 099 (display), Luminary099 (links) | Luminary 099, Comanche 055 |
| Spacecraft | command module, lunar module | same | same; one "LM's" | lunar module; LM/CM on buttons, undefined | Lunar module, Command module | LM/CM on chips, tiles and dropdowns, undefined | Command module, Lunar module |
| AGC spelled out | no | no | no | no (both) | no | yes | yes |
| Quotation marks | none in own text | single, straight (one double) | single, straight | double, curly; two straight on the scheduler | double, straight | double, straight | double, straight |
| Number ranges | en dash (lines 12–40) | n/a | hyphen (lines 573-596) | en dash | n/a | en dash for lines, hyphen for 1973-75, 60-99% | n/a |
| Mission time | n/a | n/a | 102:33:05, unexplained | MET 102:45:40 explained, plus Eastern time; list uses mm:ss | n/a | n/a | n/a |
| Dates | n/a | n/a | 23 April 1969 | 20 July 1969 | n/a | n/a | n/a |
| "How it was made" / AI disclosure | yes | yes | no | no | yes (twice) | no | no ("How this is counted") |
| Names its post | "the post" (unnamed) | no | "Program Alarm" (unmarked) | no | no | "blog post 07" | "post 03" |
| Commit cited | engine d8f2a8175d | b2608ca | b2608ca | b2608ca | b2608ca | b2608ca | none |

The posts use day-month-year dates (20 July 1969) throughout, so the viewers agree with the series; it is not the usual American order, and that is the owner's call. The posts and the series index write "Comanche 055" and "Luminary 099" with a space; three viewers do not.

**What each viewer is called**

| Viewer | `<title>` | Heading on the page | Series index | Post (link or frame title) |
|---|---|---|---|---|
| Twin | Apollo Twin Routines | Comanche055 ↔ Luminary099: twin routines side by side | Twin routines | "Apollo 11 twin viewer", "the twin viewer" |
| Eggs | Apollo 11 Easter Eggs | The people in the Apollo 11 code | Easter eggs | "The people in the Apollo 11 code: easter-egg viewer" |
| Bugs | The bugs that flew to the Moon | same | Bugs that flew | "bug viewer" |
| Landing | Program Alarm: the Apollo 11 Landing, Replayed | Program alarm: the Apollo 11 landing, replayed | landing replay | "replay of the descent" |
| Scheduler | AGC Scheduler Emulator | Math in slices: the Apollo 11 scheduler | not listed | "the emulator", "emulator/index.html" |
| Interpreter | A Computer Inside the Computer: the Apollo 11 interpreter | same | interpreter | "Apollo 11 interpreter viewer" |
| Lineage | Apollo Routine Lineage: any routine, any mission, side by side | Any routine, any mission: Apollo code side by side | Routine lineage | "lineage viewer", "Apollo routine lineage viewer" |
| Memory | Two Thousand Words, Many Tenants: the Apollo 11 memory map | same | memory map | "Apollo 11 memory map" |

Three take the post's title as their heading (eggs, interpreter, landing), which makes the viewer and the post hard to tell apart in browser tabs; the scheduler's heading, "Math in slices", is the title of a post that is no longer on the site (its URL returns 404). Titles are in title case on four pages and sentence case on one (bugs).

HTML basics: every page has `lang="en"`, a `<title>` and UTF-8; no images, so no missing `alt`; no mojibake or broken entities seen.

---

# Judgment calls (for the owner)

1. **"Click" and "hover" on pages phones use.** Eggs lede: "Pick a voice and click through". Landing and scheduler ledes: "Hover over anything for a plain explanation; click it to see the flight code"; tour: "Hover over any block", "Hover over a slot", "Click anything". Lineage guide and strip caption: "Click a tile". The twin page already has the fix: "Hover over (or tap)". Interpreter chips and lineage tiles carry their explanation only in hover titles, which phones never show.
2. **Twin: chip labels vs kind names** (perfect twin / full twin, and so on). Either rename the chips or accept two vocabularies.
3. **Twin: Method details** are written for a specialist: "doom-dna function-identity method (E22)", "Jaccard", "TF-IDF cosine", "sfs seed-and-extend", "Exploratory, not registered". "E22" and "doom-dna" mean nothing outside the author's other work. It is behind a disclosure, so it may stand, but "E22" should go or be explained.
4. **Twin: kind names** "rewired/re-coded namesake" and "disguised copy (renamed)" are coinages a reader has to learn; the one-line explanations under them do the work.
5. **Eggs: numbering.** Numbers run to 71 with gaps and the list is ordered by category, so it opens 07, 08, 09, 13, 19 ... and egg 01 is the 23rd item. A reader will wonder what happened to eggs 3 and 4. Renumbering would break the post's `#egg-52`, `#egg-64`, `#egg-69` links; a line in "How these were found" ("numbers are kept from the first search; some candidates were dropped") would answer it.
6. **Eggs: British idiom** besides spelling: "shop door", "bracket".
7. **Bugs: undefined abbreviations inside quotations** (LGC, DAP, RR ECDUs, LR, LMS is glossed). They are quoted, so they stay, but the bug 14 citation "Prevent RR ECDUs from Stealing LGC Memory Cycles" is opaque; a bracketed gloss after the quote would help.
8. **Bugs: passive that hides who acted.** n=14: "it had been seen in ground tests of an earlier lunar module and written up, but not corrected" (by whom?). n=2: "the problem was recognized" is the report's own passive and is quoted.
9. **Landing: the 1201/1202 mismatch** is disclosed honestly but late. A short note beside the PROG ALARM register ("model; the flight showed 1202") would stop the reader concluding the page is wrong.
10. **Landing: clutter.** "Kepler 0%" and the PRIO7 lane on a page where the Kepler job never runs.
11. **Scheduler: jargon in the notes** ("BEE22 tolerance", "XPREV = 0, TC = 0", "KEPPREP", "√m", "cs"). Behind headings that say "assumes", so tolerable; "cs" (centiseconds) should be spelled out.
12. **Scheduler: the tour opening unasked** on first visit.
13. **Interpreter: two "how this was made" passages** with the same figures.
14. **Lineage: "we"** ("the 16 Moon trips we can check") and **memory/scheduler: "our"** on pages that otherwise have no narrator.
15. **Dates** in day-month-year order across the series (consistent; not American newspaper style).
16. **AI-writing tells:** no cluster found. The notes are plain and specific. Two isolated flourishes: eggs n=66 "The word 'somehow' does a lot of work"; eggs n=62 "A variable that moved house".

---

# Reader test

| Viewer | What am I looking at? | What can I do here? | Where did this come from? |
|---|---|---|---|
| Twin | Yes: lede, first two sentences | Yes: "How to read this", four steps, plus "Start here" chips | Partly: "How these pairs were made" and Method details give method and source; no link to the post, and "GitGalaxy" and "the post" are unexplained |
| Eggs | Yes: lede | Yes, one sentence ("Pick a voice and click through") | Yes: "How these were found" and the footer (Virtual AGC, commit). No link to the post |
| Bugs | Yes: lede | Mostly: lede says what each entry holds; the filter buttons and the two code tabs are self-explanatory | Partly: footer names Virtual AGC and the MIT memos; each bug links its document. No AI disclosure, though the other note-bearing pages have one; "Mission Report" and "Program Alarm" unidentified; no link to the post |
| Landing replay | Yes: lede and "The flight record beside the model" | Yes: lede last sentence; buttons are labelled | Yes: Sources paragraph with three links, "Where the inputs come from", "What the replay assumes", footer. Best of the seven. No link to the post |
| Scheduler | Yes: lede | Yes: lede, guided tour, "Load the computer" | Yes: "What the code fixes", "What the emulator assumes", footer |
| Interpreter | Yes: lede (it defines native and interpretive) | Yes: "Pick an orange line ..." | Yes: disclosure plus bottom note. No link to the post |
| Lineage | Yes: lede | Yes: "How to read this" | Partly: Method details name Virtual AGC and the commit, but closed by default, and the post is "blog post 07" |
| Memory | Yes: lede | Yes: "Pick a square ..." | Partly: "How this is counted" at the very bottom; no commit, no disclosure, post is "post 03" |

Common gap: a visitor who arrives at any viewer from outside the series gets a top bar reading "Apollo 11 series" and nothing that says "this page goes with the post X".

---

# Content notes (flagged, not changed)

1. **Twin, 470 vs 475 renamed pairs** (index.html lines 104 and 148). The data and the dropdown say 470.
2. **Twin, line 104:** "the name-blind matcher agrees 86% of the time (694 of 809)". 694/809 = 85.8%; fine. Noted only because 809 is not explained (967 shared names, 809 "where the names can be compared").
3. **Landing:** "The display was the last straw" says the display took spare time "from about 13% down to 10% or less", while "What the replay assumes" says the model uses 14.7% and 10.6% because Eyles's 13% makes the model alarm with no display. Both are on the page and the second explains the first, but the two paragraphs give different numbers for the same quantity.
4. **Landing:** lede says alarms began "About seven minutes before touchdown" (first alarm 102:38:22, touchdown 102:45:40: 7 min 18 s) and "the last eight minutes of the descent" for the replay (starts 102:37:20: 8 min 20 s). Consistent.
5. **Landing:** the model's fifth alarm (43:10) falls after the flight's last (42:58) and 3 s before "Armstrong takes over attitude" (43:13); the page says "within about 12 seconds", which is what was observed (4, 4, 8, 3 and 12 s).
6. **Bugs n=14 vs landing:** both say "about 13%" and "five" alarms between 102:38:22 and 102:42:58. Consistent.
7. **Bugs n=1:** "the first restart came with the first 1202 alarm at 102:38:22, more than five minutes later" than ignition at 102:33:05: 5 min 17 s. Consistent.
8. **Bugs footer:** "Luminary 099 rev. 1" while every note says "revision 99". Presumably both right (build name vs revision number); a reader will not know that.
9. **Eggs n=52:** "The programmers cited Act 2, Scene 4; the speech is in Act 4, Scene 7." Not checked against the play; flagged only because it corrects the source.
10. **Lineage:** Method details say "Six of the 15 are reconstructions"; the tile tooltips show Comanche 045, 067, 072, Luminary 178 as "reconstruction (checksums match)", Sundance as "reconstruction attempt (not checksum-confirmed)" and Skylark as "disassembled from flown ropes": six if Skylark is counted as a reconstruction, five if not.
11. **Memory:** the lede says the colors run "from blue (one) through green to red (five)"; the legend shows five swatches, the fourth being amber. Fine, noted for completeness.
12. **Scheduler:** the lede promises "the famous 1201 alarm"; on Apollo 11 four of the five were 1202 (the landing page says so). "Famous 1201" may be the author's choice because the model produces 1201.

---

# What was not tested

- Real touch input, a real phone, Safari or Firefox: everything was headless Chrome with a phone-sized viewport.
- Keyboard-only use and screen readers (only noted where an element plainly has no `href` or role).
- Light theme: the live pages force dark.
- The quoted source lines against Virtual AGC (the pages say a script checks them); the facts in the notes against the memos.
- Every one of the 1,437 twin pairs, the 84 + interpreter files and the lineage routines: spot checks only.
- The lazy iframes at window widths other than 1280, and the phone stills that replace them.
- Whether "← Back to the post" appears: it depends on the referrer, which the test browser did not send; the logic was read in the page source only.

---

# The ten most important fixes

| # | Viewer | Severity | Fix |
|---|---|---|---|
| 1 | Lineage, memory, bugs, scheduler | must | Replace "blog post 07", "post 03", bare "Program Alarm" and "the Apollo 11 landing page" with the post's or page's name, linked. "post 03" points at a post that is not on the site (404). |
| 2 | Twin | must | Line 148 says 475 renamed pairs; the rest of the page and the data say 470. |
| 3 | Memory, twin, lineage, interpreter (embeds) | must | In the posts the frames are 664 px wide and two to three times shorter than their content: the E5,1610 tenants and the WCALC ↔ NOGIMLOC listing the posts point to are out of sight inside a second scrollbar. Widen the frame, or deep-link to a view that shows the selected item first, or use a still plus a link as on the phone. |
| 4 | Bugs | must | Deep link `#bug-14` (used by the post) leaves the left rail showing bugs 01 to 06; scroll the rail to the current item as the eggs page does. |
| 5 | All seven | should | Give every viewer a fixed line naming and linking its post; "Back to the post" appears only for visitors who came from the post. |
| 6 | All | should | One spelling of the program names (the posts use "Comanche 055", "Luminary 099"); spell out AGC, LM and CM once on each page that uses them. |
| 7 | Bugs | should | Explain the mission clock (102:33:05) once, identify "Mission Report", and introduce Eyles, TRW and Bob Pearson at first mention. |
| 8 | Interpreter | should | A bad or stale link leaves an empty decode card on an unrelated file; fall back to the default example. Say something when a label (interpreter) or variable (memory) is not found. |
| 9 | Memory (phone) | should | 9 px squares cannot be tapped and the card is five screens below the map; on phones lead with the search box and chips, or enlarge the selected bank. |
| 10 | Eggs, emulator, interpreter, lineage, memory | nice | One quotation-mark style across the viewers (eggs and bugs use single straight, the emulator curly double, the rest straight double); en dashes in number ranges; leading zeros (.061 s, .09 ft/s); "All kinds (1,437)"; American forms not in the known list (grey, cancelled, backwards, bracket, shop). Also "Open the The people in the Apollo 11 code" under the eggs embed. |
