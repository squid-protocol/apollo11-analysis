# Fact-check of the seven viewers (2026-12-07)

Checked: repo commit 5d292b6 and the live pages under https://gitgalaxy.io/apollo-11/. Source: Virtual AGC at b2608ca
(`live/apollo12/virtualagc`, confirmed to contain `Luminary099/`; `##` lines treated as modern annotations).
Scratch scripts and fetched documents: `/home/joe/.claude/jobs/423d14f4/tmp/fact-checker/`
(`qc.py`, `qc1.py`, `qc2.py`, `qc3.py`, `bugs-findings.md`, `emu-findings.md`, `bugs-docs/`, `emu-docs/`, `web/`, `links/`).
The bugs viewer and the landing replay were checked by two sub-agents; I re-read the source lines behind each of their
must-fix items before listing them here. Their full row-by-row tables (about 60 rows for bugs, 35 for the replay,
including every CORRECT row) are in `bugs-findings.md` and `emu-findings.md` in the scratch folder and are summarised
below, not copied in full.

## 1. Mechanical quote check (file and line hold the text shown; tabs and spacing normalised only)

| Viewer / data file | Checked | Exact | Off by N lines | Text differs | Not found |
|---|---|---|---|---|---|
| Easter eggs, `eggs/eggs.json` (code window of every egg, and the lit line inside it) | 54 | 54 | 0 | 0 | 0 |
| Bugs, `bugs/bugs.json` (every flown and fix snippet; every highlight range inside its snippet) | 49 | 49 | 0 | 0 | 0 |
| Emulator, `emulator/sources.json` (every snippet; every `hits` line inside it; every GitHub URL's program, file and line range) | 56 | 56 | 0 | 0 | 0 |
| Twin viewer, `viewer/data.json`, sample of 60 + 60 routines | 120 | 120 | 0 | 0 | 0 |
| Twin viewer, all routines (1,322 Comanche + 1,320 Luminary) | 2,642 | 2,642 | 0 | 0 | 0 |
| Lineage, `lineage/data.js`, sample of 6 routines in each of 15 programs | 90 | 90 | 0 | 0 | 0 |
| Lineage, all routines in all 15 programs (start line and code lines, blank lines skipped) | 22,248 | 22,248 | 0 | 0 | 0 |
| Interpreter, `data-Luminary099.js` + `data-Comanche055.js` (every row against the same line of the file: 84 + 79 files, 59,794 + 60,685 lines) | 163 files | 163 | 0 | 0 | 0 |
| Memory map, `memory/data.js` (each name's line in ERASABLE_ASSIGNMENTS.agc: name, operator, operand, comment) | 1,520 + 1,550 | 3,070 | 0 | 0 | 0 |
| Bugs, quotations from the 1969 documents (sub-agent; 19 PDFs fetched) | 81 fragments | 58 exact, 23 matched by eye through OCR noise | - | 1 (bug 13, a splice, see must-fix) | 0 |

No failures in the code quotes. Notes, not failures:

- `bugs/spec.json` carries no code (file names and highlight ranges only); nothing to check there.
- Twin viewer: 4 entries and lineage: 36 entries are unnamed spans the scanner labels `<FILE_NAME>` or
  `<FILE_NAME>:line` (the top of INTERRUPT_LEAD_INS, BURN_BABY_BURN, LUNAR_LANDING_GUIDANCE_EQUATIONS, SERVICE_ROUTINES).
  Their text and lines are exact; there is no label on the first line because the span has none.
- Eggs "also in" lines: every one exists. Two point at a line whose text differs from the lit line, by design:
  egg 24 (GOTOPOOH: Luminary `CAF OCT33`, Comanche `TC PHASCHNG`) and egg 60 (the blurb quotes both).
- `eggs/index.html` embeds a copy of `eggs.json`; the two are equal.
- Interpreter opcode table: `interpreter/opcodes.txt` (174 entries) equals yaYUL `Pass.c` `InterpreterOpcodesBlock2[]`
  entry for entry. The octal words on each line come from yaYUL listings that are not in the checkout, so I could not
  re-check them wholesale; the one the post links (KEPLOOP `DLOAD DSQ` = 63545) I recomputed by hand and it is right.

## 2. Claims

Verdicts: CORRECT / IMPRECISE / WRONG / UNSUPPORTED. "L099" and "C055" are folders of the Virtual AGC checkout.

### Twin routines (`viewer/`)

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Twin | "Pairs: 967 shared routine names plus 475 renamed pairs proposed by sfs." | Method details, Source | `viewer/data.json`: 1,437 pairs = 967 `source: name` + 470 `source: sfs`. The same page's intro says "470 renamed pairs"; post 11 line 354 says 470 | WRONG (stale; 967 + 475 is not 1,437) | "967 shared routine names plus 470 renamed pairs proposed by sfs." |
| Twin | "GitGalaxy per-program scans of chrislgarry/Apollo-11 (engine d8f2a8175d)" | Method details, Source | Every one of the 2,642 routine texts and line numbers matches Virtual AGC b2608ca. `twins/FINDING.md` line 4-5: "Data: Virtual AGC `b2608ca`, per-program GitGalaxy scans at engine `fbe02c1647` ... the run before it used an older copy of the source (not Virtual AGC), engine d8f2a8175d". Methods page 10 line 10 says b2608ca, fbe02c1647 | WRONG (describes the superseded run) | "GitGalaxy per-program scans of Virtual AGC b2608ca (engine fbe02c1647), sfs seed-and-extend matches." |
| Twin | "Nobody read these 1,437 pairs ... the 967 routine names the two programs share, plus 470 renamed pairs" | "How these pairs were made" | data.json counts as above; 967 names are shared | CORRECT | - |
| Twin | "the name-blind matcher agrees 86% of the time (694 of 809)" | same | post 11 line 352 "86% of the time (694 of 809 pairs)"; `numbers-rerun-2026-12-03.md` line 34 | CORRECT (consistent with the series; not recomputed) | - |
| Twin | "beats 99% of 20,000 random pairs and every other routine in the partner's file" | same, and Method details | `tools/twin_layers.py` line 14: "> 99th percentile of 20,000 random cross-program pairs AND beats every same-file decoy" | CORRECT | - |
| Twin | "Code text ... match at 0.60 or more"; pass marks shown per test | Method details, test tiles | `data.json` cutoffs T 0.6, B 0.798, C 0.15, L 0.0, D 0.173, W 0.333, P 0.5; twin_layers.py line 177 | CORRECT | - |
| Twin | Kind counts in the "Kind of pair" list | filter | recomputed: full twin 690, structural guess 382, annotated namesake 106, edited twin 70, rewired 56, renamed context only 47, namesake 45, disguised copy 41 (sum 1,437). Post 11 line 386: 690 and 45; line 354: 382; methods line 81: 41 | CORRECT | - |
| Twin | "Start here" chips: perfect twin STRTGYRO, edited twin BAILOUT, same comments new code TRNSPSPD, same name only PROG20, renamed twin R60CSM/R60LEM, wrong guess V97E40.6/TIG-5 | chips | data.json kinds: full twin, edited twin, annotated namesake, namesake (name only), disguised copy, structural guess | CORRECT | - |
| Twin | "Apollo 11 carried two programs: Comanche055 in the command module and Luminary099 in the lunar module." | lede | C055 and L099 `MAIN.agc` headers | CORRECT | - |
| Twin | The viewer holds 1,322 and 1,320 routines; the post counts 1,533 and 1,460 | not stated on the page | data.json has only routines that appear in a pair | no claim made; fine | optional: one line saying unpaired routines are not listed |

### Easter eggs (`eggs/`)

Counts: 54 eggs; Childish jokes 22, Thinking out loud 13, Snark 11, Grand quotes 8 (the page computes these; post 10
says "all 54" and four voices: consistent). Egg numbers run 1 to 71 with gaps, so the page shows "EGG 71" in a list of 54.

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Eggs | "The family also has POOHCHK and VNPOOH." | egg 24 | No POOHCHK in either program. Labels containing POOH: CHKPOOH, GOTOPOOH, LONGPOOH, VNPOOH, WAITPOOH (grep of L099 and C055). (P00HCHK, with zeros, is a different routine in INTEGRATION_INITIALIZATION.) | WRONG | "The family also has CHKPOOH and VNPOOH." |
| Eggs | "Its relatives are P00KLEAN and V37KLEAN" | egg 67 | L099 FRESH_START_AND_RESTART.agc:194 `POOKLEAN EXTEND` (letters O), :197 `V37KLEAN` | WRONG (spelling of a quoted label) | "POOKLEAN and V37KLEAN" |
| Eggs | "The jump into the landing program's guidance, annotated with The Wizard of Oz." | egg 5 | L099 THE_LUNAR_LANDING.agc:260-261 `TC POSTJUMP # OFF TO SEE THE WIZARD ...` / `CADR BURNBABY`: the jump is to the master ignition routine | IMPRECISE | "The landing program's jump to BURNBABY, the master ignition routine, annotated with The Wizard of Oz." |
| Eggs | "Two counters in P64 ... named ELVIRA and ZERLINA: probably the two women Don Giovanni pursues" | egg 69 | L099 LLGE:1150-1153: ELVIRA holds the hand-controller bits read from channel 31; ZERLINA is the countdown (`CAF TWO / TS ZERLINA`). The opera has three women (Donna Anna, Donna Elvira, Zerlina). ERASABLE_ASSIGNMENTS:702,705 mark both "P64" | IMPRECISE (one is a counter; "the two women") | "Two variables in P64 ... are named ELVIRA and ZERLINA: probably two of the women in Mozart's Don Giovanni." (post 10 line 29 has the same wording) |
| Eggs | "Clearing a value's sign before a square root" | egg 18 | C055 P61-P67.agc:1100-1102 `DSQ DCOMP # KEEP HONEST FOR SQRT.` / `DAD SQRT` / `HIDP1/4`: squares, negates, adds a quarter, takes the root | IMPRECISE | "Squaring and negating a value on its way into a square root, phrased as a matter of honesty." |
| Eggs | "labelled in mock Spanish: the mysterious number" | egg 65 | `# NUMERO MYSTERIOSO` (LLGE:676); neither Spanish (número misterioso) nor Italian (numero misterioso) spells it this way | IMPRECISE (minor) | "labelled in mock Spanish or Italian" |
| Eggs | "Comanche keeps it in one calibration file; Luminary split that file in two." | egg 26 | SLEEPIE is in C055 IMU_CALIBRATION_AND_ALIGNMENT:557 and L099 IMU_PERFORMANCE_TESTS_4:317. The split is the series' own file pairing (`viewer/data.json` tier "split (one CM file, two LM files)"); which program changed is not shown by either listing | IMPRECISE (direction of the change unsupported) | "Comanche keeps it in one calibration file; Luminary has that material in two." |
| Eggs | "'BURN, BABY, BURN': the slogan of the 1965 Watts riots, which began as Los Angeles DJ Magnificent Montague's on-air catchphrase." | egg 1 | L099 ASSEMBLY_AND_OPERATION_INFORMATION.agc:103 has the title. The Montague attribution is standard history and Eyles's own account; I did not fetch a source for it | CORRECT (line); attribution UNCONFIRMED here | - |
| Eggs | "'noli me tangere' ('do not touch me', John 20:17)" | egg 2 | Vulgate John 20:17; line 81 `NOLI SE TANGERE` | CORRECT | - |
| Eggs | "marked as a stopgap, twice" | egg 6 | LLGE:188-189, the comment is on both lines | CORRECT | - |
| Eggs | "Its alarms send you to a routine called POODOO." | egg 7 | PINBALL:2760 `TC POODOO`, :3181 `DSPABORT TC POODOO` | CORRECT | - |
| Eggs | "21 lines later" | egg 9 | lines 911 and 932 | CORRECT | - |
| Eggs | "noun 43, position" on the display of the landing site | egg 10 | THE_LUNAR_LANDING:320-323 stores RLS then `CAF V06N43*` | CORRECT | - |
| Eggs | "asks the crew to swing the landing radar antenna into position" | egg 11 | :247-252 "BRANCH IF ANTENNA ALREADY IN POSITION 1", `CAF CODE500` | CORRECT | - |
| Eggs | "another Luminary routine is credited 'courtesy Hugh Blair-Smith'" | egg 16 | L099 FINDCDUW_-_GUIDAP_INTERFACE.agc:667 "# VERSION COURTESY HUGH BLAIR-SMITH" | CORRECT | - |
| Eggs | "BAILOUT is where the 1201/1202 alarms go ... POODOO, 17 lines down" | egg 20 | ALARM_AND_ABORT:138 and :155; EXECUTIVE `TC BAILOUT1 / OCT 1202` | CORRECT | - |
| Eggs | "Cleans out all the mark displays." | egg 25 | DISPLAY_INTERFACE_ROUTINES:320 "KLEENEX CLEANS OUT ALL MARK DISPLAYS" | CORRECT | - |
| Eggs | "LEGAL? (in P70-P71)"; "HACKWLST next door" | eggs 31, 33 | L099 P70-P71.agc:381; C055 TVCSTROKETEST.agc:217 | CORRECT | - |
| Eggs | "In Luminary MOONTHIS EQUALS LMOONFLG; in Comanche it is CMOONFLG." | egg 34 | TAGS_FOR_RELATIVE_SETLOC: L099 :338, C055 :393 | CORRECT | - |
| Eggs | "The programmers cited Act 2, Scene 4; the speech is in Act 4, Scene 7." | egg 52 | PINBALL:232 "HENRY 6, ACT 2, SCENE 4"; 2 Henry VI IV.vii (also Virtual AGC's own `##` note at :234) | CORRECT | - |
| Eggs | "LET:S SEE YOU DO BETTER IN TIME OR NUMBERR [sic] OF LOCATIONS"; "Three identical additions" | egg 64 | RESTARTS_ROUTINE:301-303 | CORRECT | - |
| Eggs | "'COUNT 'EM, RESET RUPT, TERMINATE'"; "'HAS ZERLINA REACHED ZERO YET?'" | eggs 68, 69 | LLGE:1175, :1177 | CORRECT | - |
| Eggs | "The motto of the Order of the Garter ... just above NOLI SE TANGERE" | egg 70 | lines 75 and 81 | CORRECT | - |
| Eggs | "Peter Adler and Don Eyles wrote the landing's ignition code." | egg 71 | line 73 names Adler and Eyles; first names from Eyles's Tales | CORRECT | - |
| Eggs | "A routine in the landing guidance" (PITFALL) | egg 30 | LLGE:1132-1140: headed "REDESIGNATOR TRAP", an interrupt handler for the hand-controller clicks | CORRECT, could say more | optional: "The landing guidance's 'redesignator trap' ..." |
| Eggs | "Blair-Smith wrote the AGC's assembler" | egg 16 | general history (YUL); not fetched | UNCONFIRMED here | - |

All other blurbs (eggs 8, 12-15, 17, 19, 21-23, 27-29, 32, 35, 38, 53-63, 66) were read against the lit line and its
neighbours and say nothing the lines do not.

### Bugs that flew (`bugs/`) - summary of `bugs-findings.md`

Counts: 14 bugs; 2 "Happened on Apollo 11" (#2, #14), 11 "Flew, never triggered", 1 "Known, left in" (#5). Every
document id, author, date, memo and revision number, and every mission time (102:33:05, 102:38:22, 102:41:32,
102:43:13, 102:43:22, 102:45:40, the five alarm times) matches the cited document or Mission Report Table 5-I.

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Bugs | "Apollo 11's crew did align the platform on the surface. No document used here says which technique or targets they used" | bug 6, On Apollo 11 | Mission Report section 9.6: "The inertial measurement unit was aligned five times while on the lunar surface. All three alignment options were successfully utilized ... two different star sightings ... a single star sighting"; Table 9.6-I lists techniques 1, 2, 3, 3, 3, all on stars | WRONG (a document the viewer already uses does say) | "Not triggered. The crew aligned five times on the surface; techniques 2 and 3 were used, every sighting on a star, never the Sun, Earth or Moon (Mission Report, Table 9.6-I)." |
| Bugs | Status "Flew on Apollo 11, never triggered" | bug 7 | The entry itself: "Whenever P66 ran"; "Apollo 11 was in P66 from 102:43:22 to touchdown at 102:45:40". LNY-76: noun 60 is "put up automatically" | WRONG (label contradicts the entry) | New status such as "Ran on Apollo 11, not reported"; filter counts become 2 / 10 / 1 / 1 |
| Bugs | Quote: "Grossly bad initial conditions can cause the landing igntion algorithm to terminate abnormally. This phenomenon has frequently been observed on NASA and Grumman simulators." | bug 13, document card | LUM80_text: the two sentences are in different paragraphs with three sentences between them | IMPRECISE (silent splice in a quotation) | insert " ... " between the sentences |
| Bugs | "The fault began in the interface document between the radar electronics and the computer" | bug 14 | Eyles, Tales (revised): the ICD was "between the PGNS and ... the attitude and translation control assembly (ATCA)" | IMPRECISE | "... between the guidance system and Grumman's attitude-control electronics (the ATCA), whose power supply fed the radar's angle sensors" |
| Bugs | "Armstrong took manual attitude control at 102:43:13" | bug 5 | Table 5-I: attitude hold 102:41:53, automatic 102:42:03, attitude hold 102:43:13 | IMPRECISE (second time) | "tried attitude hold at 102:41:53, took it again at 102:43:13" |
| Bugs | "(Lines 551-553 of Apollo 12's code add a flag ...)" | bug 1 fix note | Luminary116 BURN_BABY_BURN: 551 is blank; 552-553 hold the flag | IMPRECISE | "Lines 552-553" |
| Bugs | 14 bugs here; post 17 counts 25 faults | lede | post 17 line 30; methods 13 | IMPRECISE (never says 14 of 25) | add "These are 14 of the 25 faults the post counts." |
| Bugs | "about 13% of the computer's time" | bug 14 | Tales (doneyles.com): "about 13%"; "13.36% for the maximum TLOSS" | CORRECT | - |
| Bugs | "PCR 848, dated 23 July 1969" | bug 14 | Eyles's reference list only (secondary) | CORRECT (secondary) | - |

### Landing replay and emulator (`emulator/`) - summary of `emu-findings.md`

Every Mission Report Table 5-I time on the timeline matches to the second (37:51, 38:22, 38:45, 38:50, 39:02, 39:31,
41:32, 41:53, 42:03, 42:18, 42:43, 42:58, 43:13, 43:22, 45:40); the five alarm codes (1202, 1202, 1201, 1202, 1202);
the Armstrong, Duke and Aldrin quotes and speakers (ALSJ); "touchdown was 102:45:40, 4:17 PM Eastern on 20 July 1969";
core sets 8 (LM) and 7 (CM), five VAC areas; SERVICER at 20, 1/GYRO at 21, radar jobs at 32, CHARIN at 30; the 2 s,
120 ms and 100 ms periods; Kepler and Lambert costs. A live run gave model alarms at 38:18, 38:58, 42:10, 42:40, 43:10,
as post 04 says.

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Replay, emulator | "restart counter advanced" in the alarm path; RESTARTS tooltip "The real computer kept this count in REDOCTR." | code list; tooltip | L099 FRESH_START_AND_RESTART.agc:212-215 "COMES HERE FROM LOCATION 4000, GOJAM" / `GOPROG INCR REDOCTR`. The alarm path is WHIMPER -> `CADR ENEMA` (ALARM_AND_ABORT:149-154) -> ENEMA -> GOPROG2A (:290-294), which never runs line 215. REDOCTR is incremented nowhere else | WRONG | drop the item; tooltip: "The real REDOCTR counted hardware restarts only; a 1201/1202 restart enters at ENEMA and does not advance it." (post 03 line 114 has the same error; post 16 line 454 lists it as open) |
| Replay | "The rendezvous radar switch is in AUTO"; "By checklist, the rendezvous radar switch was in AUTO" | 37:30 row; "The cause" | Mission Report 16.2.5: "in the AUTO or SLEW position"; Tales: "AUTO or SLEW"; ALSJ 102:35:38 "You're Slew? Okay." Post 04 line 60 says "AUTO or SLEW" | IMPRECISE (viewer disagrees with its post; sources support the post) | "in AUTO or SLEW (not LGC)" |
| Replay | "Jobs and priorities: Eyles's Table 1, checked against the code: ... MAKEPLAY at 20" | "Where the inputs come from" | L099 DISPLAY_INTERFACE_ROUTINES.agc:749 `MAKEPLAY CA PRIORITY # SAVE USERS PRIORITY`, :753 `CAF PRIO33`, :843 "MAKE DISPLAY ONE HIGHER THAN USER". `blog/methods/06-program-alarm.md` lines 40-42 say the earlier "priority 20 with a VAC area" was corrected | IMPRECISE (true of Eyles's table, not of the code) | "MAKEPLAY (Eyles lists 20 with a VAC area; the code gives it its caller's priority and PRIO33 after waking; the model follows Eyles)" |
| Replay, emulator | "The display monitor has no checkpoint, so it is dropped."; "Monitors keep running after a restart." | inputs; assumptions | FRESH_START_AND_RESTART.agc:559 `TS MONSAVE # KILL MONITOR`. Post 04 was corrected on this | IMPRECISE | "The restart switches monitor displays off on purpose (KILL MONITOR)." |
| Replay | "matches Eyles: ... P66 18%" | "What the replay assumes" | Tales gives no P66 figure | IMPRECISE | "P66's 18% is our guess; Eyles gives no figure." |
| Replay | Timeline rows tagged "Mission Report, Table 5-I" that add Noun 63, "keys 57", 770 feet, under 10%, the boulder field | timeline | Table 5-I gives only the times; the detail is Eyles's | IMPRECISE (source tag) | "Mission Report, Table 5-I; detail from Eyles" |
| Replay | Lane label "PRIO30" | strip chart | SERVICER.agc:690,718,1400 PRIO32; IMU_COMPENSATION_PACKAGE.agc:111 PRIO21 | IMPRECISE | "PRIO21-32" |
| Both | "RESTART lamp: lit during and just after a software restart." | tooltip | no source read supports it for the real DSKY | UNSUPPORTED | "in this model" |
| Replay | "About 13% of its time was gone (Grumman later measured at most 13.36%)." | "The cause" | Tales, revised text: "about 13%"; "They arrived at a figure of 13.36% for the maximum TLOSS" | CORRECT | - |

### Interpreter (`interpreter/`)

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Interpreter | "all 4,167 such words in Luminary 099 and all 5,004 in Comanche 055 agree" (twice) | made-by note; "How this is made" | `interpreter/summary.json` decode_check 4167/4167, 5004/5004, no mismatches; post 09 line 27 | CORRECT (consistent; listings not available to re-run) | - |
| Interpreter | Per-file "N native words, N interpretive, N data" | file summary | recomputed from the rows: L099 20,732 / 11,275 / 4,066; C055 18,027 / 13,622 / 4,307 = summary.json = post 09 line 22-24 (35.2% / 43.0%) | CORRECT | - |
| Interpreter | "Opcode numbers: the Block II table in Virtual AGC's yaYUL assembler." | "How this is made" | `yaYUL/Pass.c` InterpreterOpcodesBlock2[], 174 entries, identical to opcodes.txt | CORRECT | - |
| Interpreter | "One 15-bit word holds two interpretive opcodes. The assembler stored it complemented."; "Each opcode is 7 bits, stored plus one" | decode card | KEPLOOP `DLOAD DSQ`: (0o61 + 1) * 128 + (0o31 + 1) = 0o14232; complement = 0o63545, the word shown | CORRECT | - |
| Interpreter | Preset chip "P63LM" (THE_LUNAR_LANDING, "landing") | chips | not in Comanche 055 (no such file), so the chip does nothing with the command module selected | not a factual claim; note for the UX review | hide the chip for Comanche |

### Routine lineage (`lineage/`)

Recomputed from `flights.csv`: 2,993 rows (1,533 Comanche 055 + 1,460 Luminary 099); the Moon-trip histogram and the
code-line totals equal `flights.json`; 893 routines on all 16 trips (446 + 447; 10,640 lines); 1,170 of 1,460 LM
routines on all six landings (20,286 lines), as post 07 line 240 says.

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Lineage | "Fifteen Apollo Guidance Computer programs survive, from Apollo 8 (1968) to Skylab and Apollo-Soyuz (1973-75)" | lede | Virtual AGC at b2608ca (`git ls-tree`) also holds Comanche044, Comanche051, Manche45R2, Manche72R3, Artemis071, Luminary096/097/098/130/163/173, LUM69R2, LUM99R2, LMY99R0, LM131R1, Zerlina56, SundanceXXX, Aurora12, Sunburst120, Solarium055, Retread and others. Fifteen is the number this study uses, one per flight | WRONG as worded (post 07 line 39 has the same phrase) | "This viewer follows fifteen Apollo Guidance Computer programs, one for each flight from Apollo 8 (1968) to Skylab and Apollo-Soyuz (1973-75) whose program survives." |
| Lineage | Tile "Luminary 069 · Apollo 10 · original listing" | flight strip, panel | `Luminary069/MAIN.agc`: "The actual flown version was Luminary 69 revision 2, which included a newer lunar gravity model and only affected module 2." Virtual AGC has it as `LUM69R2` (checksum-matched reconstruction) | IMPRECISE (post 07 footnote lum69 admits it but says "Its source does not survive"; a reconstruction is in the pinned commit) | add to Sources: see below |
| Lineage | Tile "Comanche 045 · Apollo 10 · reconstruction (checksums match)" | flight strip | ibiblio.org/apollo/Colossus.html, entry 45/2: "This is the third and final revision of Comanche for Apollo 10, and is the one actually flown in the mission ... actually called 'MANCHE45'". Folder `Manche45R2` | IMPRECISE | see below |
| Lineage | Tile "Comanche 072 · Apollo 13 · reconstruction (checksums match)" | flight strip | Colossus.html: "Comanche 72 ... wasn't flown, however, with that honor instead going to revision 72/3". `Manche72R3/MAIN.agc`: "the final, flown release ... for Apollo 13" | IMPRECISE | see below |
| Lineage | Tile "Luminary 131 · Apollo 13 · original listing" | flight strip | ibiblio.org/apollo/Luminary.html, 131/1: "the revision eventually flown in the mission ... 'LM131 rev 1'". `LM131R1/MAIN.agc`: one rope module differs from Luminary 131 | IMPRECISE | add to Sources: "For Apollo 10 and Apollo 13 the programs shown are the mainline revisions (Comanche 045, Luminary 069, Comanche 072, Luminary 131). The ropes that flew were side-branch revisions (MANCHE45 rev 2, LUM69 rev 2, MANCHE72 rev 3, LM131 rev 1), which Virtual AGC has reconstructed; they differ in one or two memory modules." |
| Lineage | Start chip "added for the J missions" (Luminary210/STARTP66) | chips | The label `STARTP66` is in Luminary099 LLGE:152, Luminary116 :147, Luminary131 :151. As a separate routine it is in Luminary178 (Apollo 14, an H mission) :156 and Luminary210 :157; the two are 63 lines each and 92% alike. The live page's own log: "STARTP66 flew whole on 3 of 22 flights ... Found whole in 1 of 15 programs", closest in Luminary 099 "LUNLAND 66.6%" | WRONG (already there for Apollo 14; not "added") | "reworked after Apollo 13" (post 07 line 258 "reworked for the J missions" needs the same change) |
| Lineage | "22 flights carried these programs (13 command module, 9 lunar module; Apollo 15, 16 and 17 count three times, Skylark four). 16 Moon trips can be checked: Apollo 14's command module program, Comanche 108, is lost." | Method details | flights in data.js: CM 9 Apollo + 4 Skylark = 13; LM 9; Moon trips 8 + 8. Colossus.html: Comanche 108 "On our wish list ... we don't presently have" | CORRECT | - |
| Lineage | "Six of the 15 are reconstructions; Sundance's is not confirmed against the flown memory." | Sources | MAIN.agc headers: Comanche045, 067, 072, Luminary178, Sundance306ish ("an attempt to reconstruct"), Skylark048 ("disassembly of dumps of the core rope modules actually flown on Skylab-2") | CORRECT (counting Skylark's disassembly as a reconstruction) | - |
| Lineage | "The numbers here are the ones in blog post 07" | Sources | Frequent Flyers is file 07 but post 12 in the reading order (`blog/README.md`) | IMPRECISE | name the post: "in Frequent Flyers" |
| Lineage | "Routine boundaries are GitGalaxy's (engine d8f2a8175d)" | Method details | post 07 line 11 and methods 11 line 10: engine fbe02c1647; README line 62-63 says the two engines give identical scans | IMPRECISE (disagrees with the post) | "engine fbe02c1647" |
| Lineage | Which flight each program flew: Colossus 237 Apollo 8; Colossus 249 Apollo 9; Comanche 055 and Luminary 099 Apollo 11; Comanche 067 and Luminary 116 Apollo 12; Luminary 178 Apollo 14; Artemis 072 and Luminary 210 Apollo 15-17; Skylark 048 Skylab 2-4 and ASTP; Sundance 306 Apollo 9 | tiles | each folder's MAIN.agc header; Colossus.html and Luminary.html | CORRECT | - |
| Lineage | Landings: Apollo 11, 12, 14, 15, 16, 17 | "landed on the Moon N times" | standard | CORRECT | - |
| Lineage | Chips "16 Moon trips" (CALCTFF), "new for Apollo 11" (FLESHPOT), "borrowed from the LM" (CSINEXT3), "dropped by Apollo 15" (CONCAUL), "CM autopilot, never in the LM" (PRECOMP) | chips | live page: CALCTFF "21 of 22 flights, including 16 of the 16 Moon trips"; FLESHPOT only in Luminary 099 onward; CSINEXT3 closest in Sundance "CSI/B2 90.3%", absent from Colossus 237/249; CONCAUL in Colossus 237 to Comanche 072 only; PRECOMP at most 12.3% in any LM program | CORRECT ("borrowed from the LM" rests on Sundance306ish, a reconstruction partly made from Luminary 69) | - |
| Lineage | Verdict bands 100 / 60-99 / 30-59 / under 30; "three routines"; "more than 30 routines there don't vote" | Method details | `grade`, `candidates` in the page script | CORRECT | - |

### Memory map (`memory/`)

| Viewer | Claim (on screen) | Where | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|---|
| Memory | "2,048 words of read/write ('erasable') memory, in eight banks of 256" | lede | 8 x 256; data.js cells and tenants arrays are 2,048 long | CORRECT | - |
| Memory | "from blue (one) through green to red (five)" | lede, legend | recomputed tenants per word: maximum 5 (5 words LM, 17 CM) = summary.json = post 08 line 23 | CORRECT | - |
| Memory | Table view (words named, used, shared, mean tenants) | table | recomputed: LM 1,951 named, 1,737 used, 623 shared, mean 1.61; CM 1,961, 1,694, 722, 1.65 = summary.json = post 08 lines 21-23 | CORRECT | - |
| Memory | "checked against Virtual AGC's assembled listing (no mismatches)" | "How this is counted" | summary.json check: 1,464 and 1,475 compared, 0 mismatches (listing not available to re-run) | CORRECT (consistent) | - |
| Memory | "post 03 shows them at work" | "How this is counted" | File 03 (`03-math-in-slices.md`) is not in the series table; core sets and VAC areas at work are in Math Against the Clock (file 16, post 5). In the reading order post 3 is the memory post itself | WRONG reference | "Math Against the Clock shows them at work" |
| Memory | Each tenant's "line N: NAME OP operand" and comment | card | all 3,070 names checked against ERASABLE_ASSIGNMENTS.agc (section 1) | CORRECT | - |

## 3. Live versus repo

Fetched 2026-12-07 with `curl -sL`, compared by SHA-256 with the checkout at 5d292b6.

- Identical, byte for byte (16 data files): `viewer/data.json`, `eggs/eggs.json`, `bugs/bugs.json`, `bugs/spec.json`,
  `emulator/sources.json`, `interpreter/summary.json`, `interpreter/opcodes.txt`, `interpreter/data.js`,
  `interpreter/data-Luminary099.js`, `interpreter/data-Comanche055.js`, `lineage/flights.json`, `lineage/data.js`,
  `memory/summary.json`, `memory/data.js`.
- All 11 HTML pages (`viewer/index.html`, `eggs/index.html`, `eggs/template.html`, `bugs/index.html`,
  `bugs/template.html`, `emulator/landing.html`, `emulator/index.html`, `emulator/template.html`,
  `interpreter/index.html`, `lineage/index.html`, `memory/index.html`) differ from the repo by the same 9 diff lines
  and 893 bytes: the site build adds `data-theme="dark"`, a `noindex` tag, one colour-override style, the series bar
  and its script, and removes the two Google Fonts links. No content line differs. No viewer's live data is older or
  newer than the repo's.
- `lineage/flights.csv` is 404 on the live site. The lineage page names it as "the repo's" file and does not link it,
  so nothing is broken, but post 07 points readers to it.
- `eggs/template.html`, `bugs/template.html` and `emulator/template.html` are served live; they are build inputs with
  a `__DATA__` placeholder and probably should not be deployed.

## 4. Deep links from the posts

All targets exist and open on the item the post describes. Every hash link below was opened on the live site in
headless Chrome (steps and output in the scratch folder, `links/`) and the rendered title, verdict and source line
read back; the only page problem reported was the favicon 404. Live filter counts read back: eggs "All (54),
Childish jokes (22), Grand quotes (8), Thinking out loud (13), Snark (11)"; bugs "All (14), Happened on Apollo 11 (2),
Flew, never triggered (11), Known, left in (1)".

| Post | Link | Result |
|---|---|---|
| 11 | `viewer/index.html#cm=WCALC&lm=NOGIMLOC` | opens "WCALC ↔ NOGIMLOC", disguised copy (renamed) |
| 11 | `viewer/index.html#r=TRNSPSPD` | opens TRNSPSPD, annotated namesake |
| 11 | `viewer/index.html#cm=R60CSM&lm=R60LEM` | opens "R60CSM ↔ R60LEM", disguised copy |
| 07 | `lineage/index.html#Comanche055/CSINEXT3@Sundance306ish` | opens CSINEXT3 ↔ CSI/B2 (90.3%), as the post says |
| 07 | `lineage/index.html#Luminary099/CALCTFF@Colossus237` | opens CALCTFF, "all of it" |
| 07 | `lineage/index.html#Luminary099/FLESHPOT@Luminary069` | opens FLESHPOT ↔ ROUND, "no real counterpart" (12.0%). The post says "Apollo 10 did the same job in `CALCSMSC`"; the viewer does not show CALCSMSC among the three closest (ROUND, STORE, TRNSPSPD), so a reader cannot see that from the link. Mis-targeted in that sense |
| 07 | `lineage/index.html#Comanche055/CONCAUL@Artemis072` | opens CONCAUL ↔ S34/35.2, "no real counterpart", as the post says |
| 07 | `lineage/index.html#Luminary210/STARTP66@Luminary099` | opens STARTP66 ↔ LUNLAND, "most of it" (66.6%). The link works; the post's "reworked for the J missions" is the claim in the table above |
| 08 | `memory/index.html#Comanche055/E5,1610` | word exists: 8 names, 5 tenants (W; DVLOS/DELTAR/TINTSOI; IT; STARSAV1; UP1), as the post's notes say |
| 08 | `memory/index.html#Luminary099/E5,1400` | word exists: names W, TLAND, AZIMUTH, three tenants ("the three-name word") |
| 09 | `interpreter/index.html#Luminary099/CONIC_SUBROUTINES/711` | line 711 is `KEPLOOP DLOAD DSQ`, word 63545 |
| 10 | `eggs/index.html#egg-69`, `#egg-52`, `#egg-64` | all three eggs exist (ELVIRA and ZERLINA; Shakespeare; Let's see you do better) |
| 17 | `bugs/index.html#bug-1`, `#bug-14`, `#bug-2`, `#bug-3`, `#bug-5` | all five exist and are the bugs named (LNY-64, PCR 848, LNY-89, LNY-63, LNY-79) |
| 00, 03, 04, 16, README, methods 06 | plain links to each viewer's page | all return 200 |

No dead link. Two notes: post 17 line 182 says 'Filter by "Known, left in" for the faults MIT chose to fly with'
(plural); the viewer has one. Post 08 and 09 mention `memory/summary.json` and `interpreter/summary.json` in an HTML
comment only, not as links.

## 5. Must-fix

1. **Twin viewer, Method details "Source" line.** Says "chrislgarry/Apollo-11 (engine d8f2a8175d)" and "475 renamed
   pairs". The data is Virtual AGC b2608ca at engine fbe02c1647 with 470 renamed pairs (the page's own intro says 470).
2. **Lineage lede, "Fifteen Apollo Guidance Computer programs survive".** Many more survive, in the same Virtual AGC
   commit. Say the viewer follows fifteen, one per flight. (Post 07 line 39 has the same phrase.)
3. **Lineage, Apollo 10 and Apollo 13 tiles.** The four programs shown are not the revisions that flew (MANCHE45 rev 2,
   LUM69 rev 2, MANCHE72 rev 3, LM131 rev 1 did; all four are reconstructed in Virtual AGC). Add the sentence to
   Sources. Post 07's footnote "Its source does not survive" needs "its listing does not survive; a reconstruction does".
4. **Lineage chip "added for the J missions" (STARTP66).** Already a routine in Luminary 178 (Apollo 14), and the label
   is in Apollo 11's code. Post 07 line 258 repeats it.
5. **Eggs 24 and 67: label names that are not in the source.** POOHCHK should be CHKPOOH; P00KLEAN should be POOKLEAN.
   Fix in `tools/eggs_data.py` (and its copy `eggs/eggs_data.py`).
6. **Egg 5.** The "wizard" jump goes to BURNBABY, the ignition routine, not to the guidance.
7. **Emulator and replay: "restart counter advanced" and the REDOCTR tooltip.** A 1201/1202 restart does not advance
   REDOCTR.
8. **Replay: radar switch "in AUTO".** Sources and post 04 say "AUTO or SLEW".
9. **Replay: "MAKEPLAY at 20 ... checked against the code".** The code does not say 20; the methods page says this was
   corrected.
10. **Replay and emulator: monitor "has no checkpoint" / "Monitors keep running after a restart".** The restart kills
    monitors on purpose (line 559); post 04 was corrected, the viewer was not.
11. **Bug 6, "No document used here says which technique or targets".** The Mission Report does (section 9.6, Table 9.6-I).
12. **Bug 7 status "never triggered".** The fault ran throughout P66 by the entry's own account.
13. **Bug 13 quotation.** Two sentences from different paragraphs joined without an ellipsis.
14. **Memory map, "post 03 shows them at work".** Points at a post that is not in the series; should name Math Against
    the Clock. Same kind of fix for lineage's "blog post 07".

Should-fix: egg 69 ("two counters", "the two women"); egg 18; bug 14 (ATCA, not radar electronics); bug 5 (102:43:13
was the second switch); bug 1 (lines 552-553); bugs lede (14 of 25); replay source tags, P66 18%, lane label; lineage
engine id; `flights.csv` and the three `template.html` files on the live site.

## 6. Not confirmed

- The octal words in the interpreter viewer and the "no mismatches" address check in the memory map both rest on yaYUL
  listings that are not in the checkout. I checked the opcode table and one word by hand; the rest is taken from
  `summary.json`.
- "86% (694 of 809)" and the 99th-percentile cut-offs in the twin viewer were compared with the post and the script
  header, not recomputed.
- Egg 1's Magnificent Montague attribution and egg 16's "Blair-Smith wrote the AGC's assembler" are standard history;
  I did not fetch a source for either.
- Bugs: PCR 848's date comes from Eyles's reference list, not the PCR; TRW memo A-201 and "AG letter No. 347-69" were
  not read; the "No document used here reports ..." statements for bugs 3, 4, 8, 9, 10, 11, 13 were checked only
  against Mission Report Table 5-I and section 9.6.
- Replay: whether the RESTART lamp lit on a software restart; the "never sooner than 2 s" rule for variable SERVICER
  (Luminary Memo 139 not read); the model's own spare-time percentages; whether the radar switch was physically in SLEW
  (rests on ALSJ commentary). The live `emulator/index.html` was read from the repo template, not driven.
- Post 03 (`03-math-in-slices.md`) is not in the series table in `blog/README.md`; I did not check whether it is
  published on the live site.
