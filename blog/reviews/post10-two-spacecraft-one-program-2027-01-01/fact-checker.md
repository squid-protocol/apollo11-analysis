# Fact-check: "Two Spacecraft, One Program" (commit 5ad3f0a), 2027-01-01

Line numbers are the draft file's own. `V/` = Virtual AGC checkout at b2608ca. "Recomputed" = my own script (scratch `fact/links.py`), reading the scan databases and the AGC source directly, not `core_parts.json`'s numbers (only its file-to-part lists were reused).
`tools/check_quotes.py`: 20 quotes/blocks verified, 0 failed.

## 1. Claims

### Wrong or needing a change

| Claim | Line | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|
| "Restarts and alarms ... 69 \| 86%" | 75 | Recomputed: 53 of 62 links = 85.48%. `core_parts.json` stores 0.855, and the tool rounds that again to 86 (double rounding). | WRONG | 85%. Fix the rounding in `tools/fig_sameness.py` (`links_inside_same`) too |
| "Each `STCALL` also leaves a return point, which our scanner counts as a routine. That is why the command module's orbit-math file has 19 routines to the lunar module's 13." | 288 | The six extra routines are STORBNDS, DXCOMP, BRNCHCTR, CMNTOVFL, LAMBLOOP, COMMONLM. Every one is the *destination* of an `STCALL` (`V/Comanche055/CONIC_SUBROUTINES.agc` 685-686, 786-787, 801-804, 1530-1531, 1558-1559), not the line after one. All six are labels in Luminary's file too, reached there by `GOTO` or a branch. | WRONG (mechanism; 19 and 13 are right) | "The scanner counts a label that is called as a routine. `STCALL` calls its destination, so six labels count as routines in the command module's file. The lunar module has the same six labels but reaches them with `GOTO`, so they are not counted there. That is why the file has 19 routines to the lunar module's 13." |
| "The `STCALL` version first appears in Comanche 045" | 284 | `V/Comanche044/CONIC_SUBROUTINES.agc` has the same 12 `STCALL`s. Its header: "reconstructed source code for the original release ... for Apollo 10". Virtual AGC's Colossus page says 44 was "obsoleted in favor of Comanche 45". | WRONG | "first appears in Comanche 044, the original release for Apollo 10 (replaced by Comanche 045)", with the link moved to Comanche044; or "is in place by Comanche 045" |
| "Colossus 249 uses `STCALL` 206 times and Comanche 045 244 times (Comanche 055: 245; Luminary 099: 200)" | 286 | Recount of non-comment lines: 207, 245, 246, 200. The old count misses `+2  STCALL ROLLC`, which has an offset in the label column. | WRONG by one in the three command module programs | 207, 245, 246, 200 |
| "Someone went through the command module's code between Apollo 9 and Apollo 10 and folded pairs of instructions into one", with the whole-program totals as support | 279, 286 | Of the 38 added `STCALL`s, 26 are in `P32-P33,_P72-P73`, a file Colossus 249 does not have (the repo's `shared_code/FINDING.md` says it came from the lunar module). Orbit math accounts for 11. A few other files show single folds (`MEASUREMENT_INCORPORATION`, `IMU_CALIBRATION_AND_ALIGNMENT`). | IMPRECISE: the totals do not show a program-wide rewrite | L279: "Someone went through the command module's orbit math between the Apollo 9 and Apollo 10 programs and folded pairs of instructions into one." L286, add: "Most of the rise, 26 of 38, is a rendezvous file that was new to the command module; the orbit math accounts for 11." |
| "The command module's autopilots share at most about a fifth"; "the autopilots, jet selection and automatic maneuvers share 0-21%" | 148, 152 | `lines_Comanche055_to_Luminary099.json`: `RCS-CSM_DAP_EXECUTIVE_PROGRAMS` 9 of 38 = 23.7%; next is `TVCEXECUTIVE` 20.8% | WRONG | "at most about a quarter"; "0-24%" |
| "In the command module's program ... the rendezvous targeting programs P32-P35, 87-93%" | 112-118 | Command module direction: P32-P33 87.0%, P34-P35 91.1%. The 93 is the other direction (lunar module P34-P35, 92.9%). | WRONG for the direction stated | "87-91%" |
| "the 566 routines only Columbia has and the 493 only Eagle has" (also L331, L335 and the text inside Figure 2's SVG) | 89, 331, 335 | The counts are right as *routine names in the scan*. But 63 of the 566 are labels in Luminary's source and 30 of the 493 are labels in Comanche's, not counted there as routines (some may be a variable of the same name). Three are `CDU*SMNB`, `TRG*SMNB`, `CDU*NBSM`: counted as "only Eagle", while L230 and L249 say the command module "has the same doors". | IMPRECISE, and contradicts group 3 | Add once, in "The rules" fold: "'Only' means the scan counts the name as a routine in one program. A label nothing calls is not counted, so up to 63 of Columbia's 566 and 30 of Eagle's 493 also exist as labels in the other program." |
| "The two programs reach those helpers through different doors ... the command module uses different ones"; "So the two spacecraft differ in when they recompute the sines" | 223, 251 | The first half is right: ten lunar module calls to `CDU*SMNB`/`TRG*SMNB`/`CDU*NBSM`, none in the command module. But the lunar module also uses the command module's doors: `*SMNB*` (`V/Luminary099/P20-P25.agc` 2189, 2572; `SERVICER.agc` 1713, 1720; `S-BAND_ANTENNA_FOR_LM.agc` 118), `*NBSM*` and `TRG*NBSM`. And the command module calls `CDUTRIG` just before `*SMNB*` (`V/Comanche055/P20-P25.agc` 1638-1642), so it can recompute at the same moment. | IMPRECISE; the L251 conclusion is UNSUPPORTED | L223: "The lunar module uses one set of entry points, in ten places, that the command module never touches. Both use the others." L251: "So the lunar module's extra doors bundle the sine step with the rotation; the command module calls the sine step separately. The rotation is the same." |
| "Most of the files near the top belong to the operating system. There, 19 files share 90% or more" | 103 | Recomputed: 19 of 48 is right, but the 19 include seven orbit-math, alignment or mission files: Time of Free Fall, Stable Orbit, P21, P76, Latitude Longitude, Planetary Inertial Orientation, Inflight Alignment. | IMPRECISE: "There" assigns all 19 to the operating system | "Of the 48 files, 19 share 90% or more of their routine names, and most of those belong to the operating system: the Executive ... A few small orbit and mission files, such as Stable Orbit (P38-P39), share as much." |
| "Nine files have different names in the two programs but still pair up" | 162 | `file_pairs.json`: nine *pairs*, from eight command module files (`IMU_CALIBRATION_AND_ALIGNMENT` is split in two) | IMPRECISE | "Nine pairs of files have different names but match, by their code or by their job." |
| "The comment is wrong twice." | 403 | "Eleven" is wrong in both programs; "seven" is wrong only in the lunar module. `NO.CORES` is `DEC 6` in Comanche (seven sets), `DEC 7` in Luminary (eight). | IMPRECISE | "The comment is wrong in both programs, and wrong twice in the lunar module's." |
| "a mistake made before the split is carried by both" | 396, 405 | True for "eleven", but Sundance does not show it: Sundance is after the split. `V/Retread44/EXECUTIVE.agc` line 130 does. It has the same comment, with `COREINC DEC 12` at line 262. | CORRECT, evidence weak | "The same comment is already in Retread 44, the program where MIT turned from command module to lunar module work, and nobody updated it." |
| Rankin "counted how many words changed in each release" | 64 | Jones: the thesis "gives the number of 16-bit words ... contained in each binary release, along with the number of new instructions". Repo table: words added or changed. | CORRECT, slightly narrow | "counted the new words in each release" |
| Methods L26: "the two spacecraft share 967 names, about half" | methods 26 | 967 is 63% and 66% of each program's routines, 48% of all distinct names. The post says "two-thirds". | IMPRECISE | "about two-thirds of each program's" |

### Correct

| Claim | Line | Check |
|---|---|---|
| Size table: 83 / 89 files; 39,787 / 40,039 lines; 1,533 / 1,460 routines; 3,869 / 3,960 links | 42-47 | Routines and links recomputed. Lines and files match the line study and the independent recount |
| 967 / 566 / 493; "about two of every three" | 53-57 | Recomputed (63%, 66%) |
| 51.4% and 52.3% | 58 | 20,452 of 39,787; 20,955 of 40,039 |
| 1,861 / 209 / 227 / 2,297; 81% | 59, 89, 93 | Recomputed: 81.02% |
| Luminary 099 vs 116: 97%; "about 3 in 100", "19 in 100" | 59 | Recomputed from the scans: 3,785 of 3,918 = 96.6%. All five methods-page rows and the 2,020 of 2,040 (99.0%) line also hold |
| Parts table, other rows | 72-81 | 77 / 91.7; 118 / 93.6; 325 / 95.6; 101 / 80.8; 100 / 86.0; 126 / 71.4; 51 / 84.6. Routines sum to 967 |
| 90/10 and 89/11 | 89 | 89.9/10.1 and 89.1/10.9 |
| "most of them run between the parts" | 93 | 134 of 209 (64%) and 152 of 227 (67%) |
| 1,194 of 1,344 (89%); 667 of 953 (70%) | 93 | Recomputed |
| 48/52 and 47/53; 1,799 of 2,008 and 1,872 of 2,099 | 335, 339 and SVG | Recomputed: 48.1%, 47.0%; 89.6%, 89.2% |
| Figure 1, 2 and 4 text inside the SVGs | | Matches the recomputed numbers |
| Figure 3: 48 files, 19 at 90% or more | 99, 103 | Recomputed; bars match |
| Pinball 243 / 242 routines; 2,460 lines; 96.5% | 105 | Recomputed. 2,374 of 2,460 (lunar module) and of 2,461 (command module) |
| Other per-file shares | 114-117, 153-155 | 99.6, 99.4, 98.3, 97.7, 95.1, 98.4, 96.9, 94.8; re-entry 1.0-8.1; P40-P47 17.6; sextant 17.6, P20-P25 9.9 |
| R-700 quotation, "common to all", §10.1, p. 148, 1964-67 | 122, 129 | Read from the page image (PDF page 152, printed 148). Released ropes run 28 Nov 1964 to 13 Mar 1967; "to support the prelaunch checkout". List matches word for word |
| Retread: "from writing CM code to writing LM code" | 131 | ibiblio Luminary page: "...but also from writing CM code to writing LM code, and Retread marks that transition point!" |
| Rule 16-7 | 83 | Page image: "IN ADDITION, THE LUNAR STAY PHASE WILL BE TERMINATED FOR LOSS OF LM RESCUE CAPABILITY." Page 16-2, 4/16/69 |
| "About two hours before the landing, Houston read Collins the burn times for a rescue" | 83 | AFJ 100:49:29, Duke: "We have a CSM rescue PAD if you're ready to copy", then phasing and TPI times. Landing 102:45:40, so 1 h 56 min |
| Jones re-plotted Rankin, and wondered in the comments | 64 | 9 Feb 2025 post; comment 27 Mar 2025: "I wondered about how much code was shared between the two computers." |
| 21 and 26 files with no counterpart; 85 vs 146 routines, 2% | 141, 143 | `file_pairs.json`; recomputed |
| LOCSKIRT listings, menus, 22.5 scale, 45 s and 9 s | 175-215 | Source and arithmetic |
| STCALL 12 vs 1 in the file | 277 | Recounted, comments excluded |
| Colossus 249 has `STORE`/`GOTO`, and flew Apollo 9 | 284 | Lines 844-849; Virtual AGC Colossus page |
| TRNSPSPD: nine pairs; each family keeps its own from Apollo 8 and 9 on | 302, 313 | Listing; Colossus 237 and Sundance306ish checked |
| R60CSM/R60LEM five of six layers; 41 renamed pairs | 168 | `twin_layers.csv` |
| 1,164 / 1,162; 694 of 809; 382 of 470; 0.35; 1,000 placements | 346-352 | sfs and link-length files, `tools/link_length.py` |
| 45%, about 64%, 1.1-1.5%, 79-85%, 690 (71%), 45 | 373-382 | `FINDING.md`, `recount/`, twins summary |
| Seven vs eight core sets, 12 registers | 401-403 | `ERASABLE_ASSIGNMENTS` lines 1646 and 395 say seven and eight; `NO.CORES` is 6 and 7 (one less than the number of sets) |
| "What a shared base buys": 96.5, 98, 99.6, 99; 21 / 26; wiring changed most in platform and rendezvous; joins changed more than parts | 390-396 | 80.8% and 71.4% are the two lowest parts; 70% vs 89% |
| Undocking 100:12:00, Sunday 20 July, 1:44 PM EDT | 411 | AFJ "Undocking 100:12:03 GET"; launch 9:32 AM EDT + 100:12 |
| "more than three times as much code as either computer could hold" | 418 | Post 7: 143,000 words against about 38,000 |

## 2. Must fix

1. L75: Restarts and alarms is 85%, not 86% (53 of 62; double rounding in the tool).
2. L288: wrong mechanism. The six extra routines are the `STCALL` destinations, not return points.
3. L284: the `STCALL` version is already in Comanche 044.
4. L286: counts are 207 / 245 / 246 / 200.
5. L279 and L286: limit the rewrite to the orbit math; 26 of the 38 added `STCALL`s are a new rendezvous file.
6. L148 and L152: "0-24%", "about a quarter".
7. L118: "87-91%".
8. L223 and L251: the lunar module uses the command module's doors too; drop the "when they recompute the sines" conclusion.
9. "Only Columbia / only Eagle has": say it means names the scan counts as routines (63 and 30 also exist as labels in the other program).
10. L103: the 19 files are not all operating system.

Smaller: L162 nine pairs; L403 "wrong twice" only in the lunar module; L405 cite Retread 44; methods L26 "about half".

## 3. Sources list, ready to paste

- How we measured: [methods for this post](methods/10-two-spacecraft-one-program.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Apollo 11 flight programs Comanche 055 (command module) and Luminary 099 (lunar module), and the earlier programs Retread 44, Colossus 249, Comanche 044 and 045 and Sundance 306 (the last three are reconstructions), Virtual AGC: [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca; [Luminary page](https://www.ibiblio.org/apollo/Luminary.html) (Retread note) and [Colossus page](https://www.ibiblio.org/apollo/Colossus.html) (Apollo 9 and 10 programs).
- James A. Hand, ed., *MIT's Role in Project Apollo*, Final Report R-700, Vol. I, MIT Charles Stark Draper Laboratory, October 1971, §10.1, p. 148: [PDF](https://web.mit.edu/digitalapollo/Documents/Chapter5/mitroleapollovi.pdf).
- NASA Manned Spacecraft Center, Flight Control Division, *Flight Mission Rules, Apollo 11 (AS-506/107/LM-5)*, April 16, 1969 edition, rule 16-7, p. 16-2: [PDF](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/A11MissionRules.pdf).
- W. David Woods, Kenneth D. MacTaggart and Frank O'Brien, eds., Apollo Flight Journal, Apollo 11 day 5 (undocking, 100:12:03; the "CSM rescue PAD", 100:49:29): <https://apollojournals.org/afj/ap11fj/17day5-undock-doi.html>.
- Apollo Lunar Surface Journal, Apollo 11 landing (contact light, 102:45:40): <https://apollojournals.org/alsj/a11/a11.landing.html>.
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972: [DSpace](https://dspace.mit.edu/handle/1721.1/14107).
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025, and his comment of 27 March 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Our studies in this repo: `shared_code/` (code lines, parts), `twins/` (twin layers), `recount/` (independent recount), `file_pairs.json` (renamed files), `link_length_vs_random.json` and `figures/` (call-graph pictures), `viewer/` (twin viewer).

Changed: ALSJ post-landing dropped (only an EDITOR comment uses it) and the landing page added, since "two hours before the landing" needs it.

## 4. Not confirmed

- Rankin's thesis itself was not opened; his description rests on Jones and the repo's transcribed table.
- "Virtual AGC notes the overlap but publishes no comparison": a negative; I read only the Luminary and Colossus pages. Consider "we found no comparison there".
- L64, binary diffing and product comparison: widely known, but the post cites nothing for them.
- L411 caption, "runs P20/P22 tracking" in the command module at undocking: nothing in the Flight Journal page for this stretch names P20 or P22 for *Columbia*. The label comes from our own `tools/mission_gif.py`. P52 and DOI for *Eagle* are on the page; the program number P40 is not.
- L279, "We found no record of why": not testable here.
- The mission rules quoted are the April 16 edition; I did not look for a later revision of rule 16-7.
