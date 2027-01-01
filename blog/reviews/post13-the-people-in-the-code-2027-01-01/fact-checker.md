# Fact-check: The People in the Code (cf58b3d, 2027-01-01)

Quote checker, run first: 11 quotes/blocks verified, 0 failed. Source: Virtual AGC b2608ca.
I also ran `tools/eggs_data.py` to scratch: output is byte-identical to `eggs/eggs.json`, and the copy embedded in `eggs/index.html` equals it.

The local checkout is sparse: it holds only the 15 series programs. I fetched the files it leaves out from GitHub at b2608ca.
Complete source: Sunburst 120 and 37, Aurora 12, Solarium 055, Retread 44 and 50, Sunrise 45 and 69, SuperJob, Zerlina 56.
The other excluded programs (reconstructions or variants): only the files these comments live in.

**Which nine?** Colossus 237, Colossus 249, Comanche 055, Artemis 072, Luminary 069, 099, 116, 131, 210
(methods/11-frequent-flyers.md; the headers of 069, 099, 116, 131, 210, Colossus 249 and Comanche 055 say transcribed; Artemis 072 and Colossus 237 point to page scans).
The six others in the checkout (Comanche 045, 067, 072, Luminary 178, Skylark 048, Sundance 306) call themselves reconstructions.
So nine is the right count for crewed missions, Apollo 8 to 17. It is not the count of surviving programs typed from printouts.

## 1. Claims

### The post

| Claim | Line | Source checked | Verdict | Suggested wording |
|---|---|---|---|---|
| "the nine surviving programs that were typed from original printouts" | 29 | Typed listings also survive for Apollo 5 (Sunburst 120: Virtual AGC's Luminary page, "Don Eyles provided the hardcopy"), Apollo 4 and 6 (Solarium 055: Colossus page, "Eldon C. Hall's copy of the AGC program listing"), and the unflown Aurora 12 and Zerlina 56 | WRONG | see must-fix 1 |
| Shakespeare: earliest = Apollo 8 | 33 | Solarium055 PINBALL:28-34 (Apollo 4 and 6, command module); Sunburst120 PINBALL:161-167 (Apollo 5, lunar module). Also in the unflown Retread 44 and 50 and Aurora 12. Those copies spell it "COUTESY" | WRONG as a general claim; right within the nine | must-fix 1 |
| "THIS MAY LOOK BAD...": earliest = Apollo 8 | 34 | Sunburst120 RESTART_TABLES_AND_RESTARTS_ROUTINE:702 (Apollo 5), typed `LET;S` | WRONG as a general claim; right within the nine | must-fix 1 |
| "NO ROOM IN THE INN": earliest = Apollo 8 | 35 | Sunburst120 WAITLIST:296 (Apollo 5); also Aurora12 WAITLIST:221 (hardcopy dated NOV 10, 1966) | WRONG as a general claim; right within the nine | must-fix 1 |
| Those three: latest = Apollo 15-17, both spacecraft | 33-35 | Shakespeare: Artemis072:181, Luminary210:182. LOOK BAD: Artemis072:283, Luminary210:293. INN: Artemis072:338, Luminary210:346 | CORRECT (each row links one craft only). Skylark 048 (Skylab, ASTP) has all three but is a reconstruction | - |
| HELLO THERE / GOODBYE: 10 to 15-17 | 36 | L069:881, 902; L099, L116, L131; L210:923, 949. None in Sunburst 120 | CORRECT | - |
| TRASHY: 10 to 15-17 | 37 | L069:1224, L099:1385, L116:1448, L131:1358, L210:1608 | CORRECT | - |
| KLUMPP SAYS: 10 to 15-17 | 38 | L069:1200, L099:1362, L116:1425, L131:1334, L210:1582 | CORRECT | - |
| NUMERO MYSTERIOSO: 11 to 15-17 | 39 | Not in L069; L099:676, L116:733, L131:691, L210:721 | CORRECT | - |
| HOPE HOPE HOPE: 10 to 13 | 40 | L069:173, L099:188, L116:183, L131:187; not in L210 | CORRECT | - |
| BETTER THAN A NOOP: 10 to 11 | 41 | L069:923, L099:906; not in L116, L131, L210 | CORRECT | - |
| MANIC RR CDUS: 12 to 15-17 | 42 | Not in L069 or L099; L116:1280, L131:1288, L210:1322 | CORRECT | - |
| ANY NEED FOR THIS: 15-17 only | 43 | L210:204 only; also absent from the Apollo 14 reconstruction and from Zerlina 56 | CORRECT | - |
| Apollo 9 | table | Colossus 249 (typed) has the first three rows. Reconstructed Sundance 306 (LM) has HELLO, GOODBYE, TRASHY and NOOP; leaving it out follows the post's rule | CORRECT to omit | - |
| Program-to-mission labels | table | Luminary 069 flew as LUM69 revision 2 and Luminary 131 as LM131 revision 1. Headers: one module differs in each case | CORRECT for this purpose | - |
| "No comment went into the rope" | 29 | Everything after `#` is a remark; the assembler gives it no memory word | CORRECT | - |
| "1,332 warnings on the program that landed" | 48 | Post 18 line 43: shared memory with two writers, 1,332; methods/13 lines 23, 27 | CORRECT | - |
| "because MIT stacked whole sections of working memory ... on purpose" | 48 | Post 18 line 52: "MIT laid whole sections of memory over one another on purpose" | CORRECT | - |
| Phone still, caption and alt text | 22-23 | Image opened. "54", "four voices", line 226 and the citation match. But the picture shows the old four-line intro, and prints `##` lines 220-224, 230 and 234-235, which the viewer footer says are left out | STALE | re-shoot the still |

### The viewer's method note, counts and pointers

| Claim | Source checked | Verdict | Suggested wording |
|---|---|---|---|
| "GitGalaxy extracted the comment stream from both Apollo 11 programs" | Brief (all 34 comment entries present in the stream, rerun today); how-this-was-made.md:63. I did not rerun it | CONSISTENT | - |
| "Claude organized the comments into the four groups, then searched the code for unique name assignments" | The data fit: 34 comments, 20 names. The order of work is the author's account | NOT CHECKABLE from files | - |
| "A script then validated the placement of each extraction against the source" | eggs_data.py asserts that the expected text is on the stated line for all 54 entries and stops if not. It does not assert the "also in" lines: three are searched for, the rest are only stored | CORRECT for the 54 entries; the pointers are not covered | none needed in the page; add an assert to the script |
| Footer: "Every quoted line was checked against the source when this page was built" | Same assert covers the lit lines. Quotations inside blurbs are not checked by the script; I read them all and they match | CORRECT for lit lines | - |
| 54; 22 / 8 / 13 / 11 | Recounted from eggs.json | CORRECT | - |
| The "also in" pointers | All opened; every one lands on the same label or comment. Egg 24's code differs after the label; egg 60's comment differs, and the blurb says so | CORRECT | - |
| Entries with no pointer | Searched for each in the other program. Egg 13's warning is also at Comanche055 FRESH_START_AND_RESTART.agc:483. MOONTHIS (egg 34) is in both, and its blurb says so | One OMISSION (egg 13) | add the pointer |

### The 54 blurbs, each read against its line and nearby code

| Egg | Claim | Source | Verdict | Suggested wording |
|---|---|---|---|---|
| 8, 9 | "The automatic burn entry, P40AUTO" | BURN_BABY_BURN:911-919, "SUBROUTINE TO CHECK PGNCS CONTROL AND AUTO STABILIZATION MODES"; P70-P71:331, "VERIFY THAT THE PANEL SWITCHES / ARE PROPERLY SET". It starts no burn | WRONG | "P40AUTO, which checks the crew's switches before a burn, greets ..." |
| 38 | "each time he takes or gives back the throttle or attitude control" | LLGE:140-142: appearance *or disappearance* of the manual throttle; only *appearance* of attitude hold, and not in P67 | WRONG in part | "each time he takes or gives back the throttle, or takes attitude control, during the descent, ..." |
| 35 | "Moon gone? Moon go? Readers disagree." | No source for any such disagreement. R30:301-314: the code branches to MOONGON for the Moon and EARTHGON for the Earth | UNSUPPORTED | "A label in the orbit-parameter display, R30: go here for the Moon. Its twin for the Earth is EARTHGON." |
| 34 | MOONTHIS means "this vehicle is orbiting the Moon" | FLAGWORD_ASSIGNMENTS:857-858, "PERMANENT LM STATE IN LUNAR SPHERE" / "IN EARTH SPHERE" | IMPRECISE | "this vehicle is in the Moon's sphere of influence" |
| 63 | "tell the crew how to fix it" | RCS_FAILURE_MONITOR:55-56 says what will cure the error; it is not addressed to the crew | IMPRECISE | "and say what would fix it" |
| 23 | "Flushes everything out and restarts the program" | FRESH_START:290-350: a software restart; active groups are resumed from the phase tables | IMPRECISE | "Forces a software restart." |
| 28 | "Why it purrs is lost to history" | Called from GOPERF4 and GOPERF4R (DISPLAY_INTERFACE:829, 899); the name may come from "PERF" and "4". That is my guess, not a source | UNSUPPORTED (minor) | "Nobody wrote down why it purrs." |
| 71 | "wrote the landing's ignition code" | Header line 62: used by P12, P40, P42, P61, P63, so ascent and other burns too | IMPRECISE (minor) | "wrote the lunar module's ignition code" |
| 27 | "a quick 'do this in a moment'" | WAITLIST:83-86: same as WAITLIST but saves a word | IMPRECISE (minor) | optional |
| 1 | Montague's catchphrase, then the Watts riots | Wikipedia, "Magnificent Montague" (secondary): catch-phrase "became the rallying cry of the 1965 Watts riots" | CORRECT (secondary) | - |
| 16 | Blair-Smith wrote the assembler; another routine credited to him | Virtual AGC yaYUL page: "Hugh Blair-Smith (YUL's author)"; FINDCDUW:667 | CORRECT | - |
| 20 | 1201/1202 go to BAILOUT in Comanche, BAILOUT1 in Luminary; POODOO 17 lines down | C055 EXECUTIVE:152, 211; L099 EXECUTIVE:151, 212; ALARM_AND_ABORT:138, 155, 194 | CORRECT | - |
| 52 | Act 4, Scene 7 | MIT Shakespeare, 2 Henry VI 4.7, Cade's speech has the lines; L099 PINBALL:226-232 | CORRECT | - |
| 2, 5, 6, 7, 10-15, 17-19, 21, 22, 24-26, 29-33, 53-62, 64-70 | each blurb | the lit line and its neighbors | CORRECT, or plainly comment and not a claim of fact | - |

## 2. Must-fix

1. **The flight-record table, line 29 and rows 1-3.** "Earliest" is false for the first three rows. All three comments are in Sunburst 120, typed from a printout, which flew on Apollo 5; Shakespeare is also in Solarium 055 (Apollo 4 and 6).
   Smallest fix, line 29: "This table follows a few of them through the nine crewed-mission programs, Apollo 8 to 17, that were typed from original printouts. The first three are older: all three were already in Apollo 5's program."
   Change the headers to "Earliest of the nine" and "Latest of the nine".
   Or keep "earliest" and point those rows at Apollo 5: Sunburst120 PINBALL#L161, RESTART_TABLES_AND_RESTARTS_ROUTINE#L702, WAITLIST#L296. Shakespeare would then need Solarium 055.
2. **Eggs 8 and 9.** P40AUTO is a switch check, not "the automatic burn entry".
3. **Egg 38.** Giving back attitude control does not switch the program.
4. **Egg 35.** "Readers disagree" has no source.
5. **Sources.** Delete the Mozart and Eliot items' "used by the post" ambiguity by labelling them as the viewer's (list below). Shorten the "as shown in the viewer" item, since the table cites eight other programs.
6. **Phone still.** Re-shoot: old intro text, and modern `##` notes shown.

Should fix: eggs 34, 63, 23, 71; the egg 13 pointer.

## 3. Sources list, ready to paste

Checked item by item:

- Glossary and methods links: both files exist. Keep.
- Apollo 11 programs item: INCOMPLETE. The table also cites Colossus 237, Artemis 072 and Luminary 069, 116, 131, 210.
- Shakespeare: CORRECT. Used by the viewer (egg 52) and named in the table. Attribution and the transcriber's note both check out.
- Eliot: CORRECT (1925, wording). Used only by the viewer (egg 21).
- Mozart and Da Ponte: CORRECT (premiere 29 October 1787). Used only by the viewer (egg 69), and the link to the variable names is the viewer's "probably".

```
- Terms used across the series: [glossary](methods/glossary.md); how the series measures and quotes: [methods](methods/index.md).
- Apollo flight programs, Virtual AGC transcriptions ([virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca, the series source). The viewer shows Apollo 11's Luminary 099 and Comanche 055; the table links each listing it names.
- William Shakespeare, *Henry VI, Part 2*, Act 4, Scene 7 (Cade to Lord Say). The program's own attribution says Act 2, Scene 4; Virtual AGC's transcriber notes the correction in the file.
- In the viewer: T. S. Eliot, "The Hollow Men" (1925): "This is the way the world ends / Not with a bang but a whimper."
- In the viewer: W. A. Mozart and L. Da Ponte, *Don Giovanni* (1787): Donna Elvira and Zerlina.
```

## 4. Not confirmed

- That GitGalaxy's stream is where the comments were first found, and the order of Claude's steps: author's account only.
- The transcriptions against the page scans. I searched the typed text, not the images. Files were often started from a neighboring version, so a comment could in principle be carried over by mistake; Virtual AGC records proofing passes on them.
- Montague and *Don Giovanni*: checked on Wikipedia only. Eliot's wording likewise.
- Eyles's own account of BURN, BABY, BURN: the page I fetched (Tales) names BURNBABY but not Montague.
