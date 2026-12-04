# Sample sort of unconfirmed flags (registration "Scoring")

Sorted by hand, 2026-12-04. The samples are the ones listed in `RESULTS.md` (flags outside the key, sorted by file
and line, then `random.Random(1969).sample`, up to 20 per check). File:line references are to Luminary099
(Virtual AGC b2608ca). Categories: **real** = real hazard (a sequence that breaks can be named); **harmless** =
harmless by design (reason given); **can't tell** = the reading did not settle it.

## Tallies

| check | sampled | of unconfirmed | real hazard | harmless by design | can't tell |
|---|---|---|---|---|---|
| C1 | 20 | 53 | 0 | 20 | 0 |
| C2a | 5 | 5 | 0 | 5 | 0 |
| C2b | 20 | 21 | 1 | 19 | 0 |
| C3 | 20 | 1269 | 0 | 14 | 6 |

The one real hazard (C2b, `-2CADR ZOOM`) is the LNY-64 mechanism itself, flagged in RESTART_TABLES.agc; the key
cites only BURN,_BABY,_BURN lines for LNY-64, so by the registered rule it counts as unconfirmed, not as a catch.

## C1: code aliases (20 of 53)

All 20 are a second name for one entry point, used as written; none is passed to KILLTASK, a restart table or any
other place where the two names would be compared as different addresses, which is what made `ZOOM = P40ZOOMA` bite.

| # | flag | sort | reason |
|---|---|---|---|
| 1 | P40-P47:627 ACADN85 = P41TABLE +2 | harmless | P41TABLE+2 is the data word `2CADR CALCN85` (BURN 113-116); ACADN85 is loaded with DCA (P40-P47 184). A data pointer, not a second entry name; the checker sees code only because the base label is a TCF. |
| 2 | T4RUPT:1331 DAPT4S = GPMATRIX | harmless | GPMATRIX is commented "SINGLE ENTRY POINT" (T4RUPT 1335); DAPT4S is the T4RUPT dispatcher's name for it. |
| 3 | DISPLAY_INTERFACE:1421 GOXDSPF = GOMARKF | harmless | Extended-verb display entries share the mark-display routines by design (block of aliases 1419-1423). |
| 4 | DISPLAY_INTERFACE:1420 GOXDSPR = GOMARKR | harmless | Same block as #3. |
| 5 | TAGS:336 ATOPOTH = ATOPCSM | harmless | "Rope-specific assigns" (TAGS 333) mapping generic "other vehicle" names to CSM routines; one meaning. |
| 6 | ASCENT_GUIDANCE:432 SETXFLAG = CHECKYAW | harmless | Old entry name kept for the routine that follows two lines later (434). |
| 7 | LUNAR_AND_SOLAR_EPHEMERIDES:113 LUNPOS = LSPOS | harmless | Lunar position entry is the shared Sun/Moon routine (115); one entry, two caller names. |
| 8 | EXTENDED_VERBS:150 TERMEXTV = ENDEXT | harmless | Termination name for the extended-verb end routine (148 uses ENDEXT directly); same entry. |
| 9 | BURN:192 P63SPOT = P41SPOT | harmless | Comment on 192: "IN P63 CLOKTASK ALREADY GOING"; P63 deliberately joins P41's path in the BURN table. |
| 10 | T4RUPT:1086 GLOCKOK = RESUME | harmless | Exit name for "gimbal lock OK" branches (636-656) that end the interrupt; RESUME is the common exit. |
| 11 | TIME_OF_FREE_FALL:664 TCDANZIG = ENDT(X) | harmless | Names the word `TC DANZIG` (662) for RTB use (TFF 279, 423); deliberate reuse of one instruction. |
| 12 | DISPLAY_INTERFACE:1406 GOAGIN = PINBRNCH | harmless | Second name for the pinball branch return (1033); one entry. |
| 13 | TAGS:335 ATOPTHIS = ATOPLEM | harmless | As #5, "this vehicle" = LM in this rope. |
| 14 | PHASE_TABLE_MAINTENANCE:67 TCQ = Q+2 +1 | harmless | Points at the word `TC 2` (INTERPRETER 759-760), i.e. a `TC Q` return used as a BZF target (EXTENDED_VERBS 163, 287, 542); deliberate. |
| 15 | SERVICER:390 OUTGOAVE = AVERTRN | harmless | Exit name for the Average-G return sequence (387-388). |
| 16 | DISPLAY_INTERFACE:1419 GOXDSP = GOMARK | harmless | As #3. |
| 17 | R60,R62:576 R62DISP = R62FLASH | harmless | Entry name for the display routine two lines on (578). |
| 18 | DISPLAY_INTERFACE:1422 GOXDSPFR = GOMARKFR | harmless | As #3. |
| 19 | EXTENDED_VERBS:152 ENDEXTVB = ENDEXT | harmless | As #8. |
| 20 | DISPLAY_INTERFACE:1456 LINUS = BLANKET | harmless | LINUS (priority-display bit setting, R60,R62 182) is the BLANKET routine (481); documented use at DISPLAY_INTERFACE 63, 375. |

## C2a: KILLTASK of a name never handed to the scheduler (5 of 5)

| # | flag | sort | reason |
|---|---|---|---|
| 1 | P20-P25:4312 KILLTASK DESLOOP +2 | harmless | `DESLOOP TC FIXDELAY / DEC 50` (2448-2449) puts DESLOOP+2 = STDESIG (2451) on the waitlist; the kill names exactly that address. FIXDELAY is not among the registration's scheduler calls, so the checker cannot see it. |
| 2 | P20-P25:2717 KILLTASK DESLOOP +2 | harmless | Same task as #1. |
| 3 | P20-P25:1008 KILLTASK STDESIG | harmless | Same address as #1 under its own label. |
| 4 | P20-P25:3218 KILLTASK DESLOOP +2 | harmless | Same as #1. |
| 5 | P20-P25:4390 KILLTASK DESLOOP +2 | harmless | Same as #1. |

## C2b: restart-table entries that are not scheduled names (20 of 21)

Restart tables name the place a group resumes after a restart. Most of these are restart-only re-entry points
(REDOx, R22RSTRT) or entries armed by a PHASCHNG next to a direct jump, which is the design: they need not be
scheduled names.

| # | flag | sort | reason |
|---|---|---|---|
| 1 | RESTART_TABLES:246 GOPOOFIX | harmless | Armed as 4.33SPOT before the jump (FRESH_START 651-657, SERVICER 430); restart re-entry for P00 selection. |
| 2 | RESTART_TABLES:174 -2CADR ZOOM | **real** | 3.3SPOT re-creates the throttle-up task at ZOOM = P40ZOOMA (BURN 596, 588-590), which only does PHASCHNG and TASKOVER. The P63 path armed at BURN 404-412 (`2CADR P63ZOOM`, `OCT 40033`) needs P63ZOOM (573-579: DXCH AVEGEXIT to landing guidance, FLATOUT). Sequence: P63 ignition, restart before ZOOMTIME, restart resumes at P40ZOOMA: no throttle-up, no landing guidance. This is LNY-64; gone in 116, which schedules and restarts `ZOOM` itself. |
| 3 | RESTART_TABLES:160 -2CADR REDO2.17 | harmless | Restart-only re-entry (BURN 343). |
| 4 | RESTART_TABLES:117 2CADR TASKOVER | harmless | Placeholder in the dummy 1.2SPOT example (RESTART_TABLES 111-117, comment "A DUMMY EXAMPLE"). |
| 5 | RESTART_TABLES:242 2CADR P71A | harmless | Abort program entry (P70-P71 114) reached by TCF from 95; restart resumes the job there. |
| 6 | RESTART_TABLES:196 2CADR GOABORT | harmless | Armed as 4.3SPOT (P70-P71 199) before the code reaches GOABORT (225). |
| 7 | RESTART_TABLES:281 -2CADR REDO5.5 | harmless | Restart-only re-entry (SERVICER 103). |
| 8 | RESTART_TABLES:238 2CADR P70A | harmless | As #5 (P70-P71 105, 111). |
| 9 | RESTART_TABLES:301 2CADR REDO6.7 | harmless | Restart-only re-entry; "GROUP 6 RESTARTS AT REDO6.7" (P40-P47 277, 290). |
| 10 | RESTART_TABLES:263 -2CADR REREADAC | harmless | Restart re-entry of the PIPA read task (SERVICER 605); armed at SERVICER 80, P40-P47 402/532/597. |
| 11 | RESTART_TABLES:277 -2CADR REREADAC | harmless | As #10. |
| 12 | RESTART_TABLES:297 2CADR TIMEDIDR | harmless | Protects the TIME1/TIME2 update in P27 (comment RESTART_TABLES 294-296; UPDATE_PROGRAM 394). |
| 13 | RESTART_TABLES:267 -2CADR REREADAC | harmless | As #10. |
| 14 | RESTART_TABLES:200 -2CADR ULLAGOFF | harmless | ULLAGOFF (BURN 542) is the continuation after `TC FIXDELAY / DEC 50` (539-540); the restart entry re-creates that task. FIXDELAY is outside the registration's list. |
| 15 | RESTART_TABLES:250 2CADR GOPOODOO | harmless | Armed as 4.35SPOT (ALARM_AND_ABORT 163) right before GOPOODOO (167). |
| 16 | RESTART_TABLES:286 -2CADR BIBIBIAS | harmless | Restart re-entry for the PIPA bias pass (SERVICER 58). |
| 17 | RESTART_TABLES:190 -2CADR REDO4.2 | harmless | Restart re-entry, "4.2SPOT RESTARTS IMMEDIATELY AT REDO4.2" (BURN 335, 348). |
| 18 | RESTART_TABLES:152 2CADR RELINUS | harmless | Restores priority after a priority display on restart (R60,R62 186). |
| 19 | RESTART_TABLES:156 2CADR R22RSTRT | harmless | "IF A RESTART OCCURS WHILE READING RADAR" (P20-P25 794); restart-only entry. |
| 20 | RESTART_TABLES:113 2CADR ENDOFJOB | harmless | Dummy 1.2SPOT example (RESTART_TABLES 111-113). |

## C3: shared erasable written by two owners (20 of 1269)

Line numbers in the "names" column are ERASABLE_ASSIGNMENTS definitions; write sites are from `flags-Luminary099.json`.

| # | names | sort | reason |
|---|---|---|---|
| 1 | ABVEL (2435) / VACT1 (2200) | harmless | ABVEL is "SERVICER STORAGE" written only under Average-G (SERVICER 1073, 1329; BURN 253); VACT1 is P32 CSI targeting storage written and read inside P32 (P32-P35 742, 788, 1198). Targeting runs in coast and ends before the burn program runs SERVICER. |
| 2 | /LAND/ (1341) / VINIT (1252) | harmless | /LAND/ belongs to "SERVICER FOR LUNAR ASCENT AND DESCENT" (P12 245, landing/ascent guidance); VINIT is INITVEL storage for P34/P35, Lambert and S40.1 (P40-P47 541, 705, 770). Rendezvous targeting and burns are not run during powered descent or ascent. |
| 3 | DELVEET1 (1175) / TBUP (1305) | harmless | P32 targeting storage vs ascent guidance temp (P12 195, P70-P71 259, ASCENT 82); targeting and powered ascent/abort never run together. |
| 4 | CODE (284) / DXCRIT (377) | harmless | Both name VBUF+2, a shared temp. DXCRIT lives only inside ROOTPSRS (LLGE 1282-1358), basic code with no job switch, so the pinball job that writes CODE (PINBALL 561) cannot run in between. |
| 5 | SAVLEMV (2349) / VEX (2310) | can't tell | LRS24.1 (RR lock-on search, P20-P25 4250-4269) is overlaid on S40.1/ASTEER/P40 storage (ERASABLE 2275-2349; the header says "CAN SHARE WITH P30'S", not P40). VEX is set at P40-P47 151 and read by SERVICER 213/223 in the burn. A hazard needs R24 search running during a P40-series burn; not settled by this reading. |
| 6 | EDOTR (1744) / RRATEDIF (1746) | harmless | RRATEDIF EQUALS EDOTR, "DELETE WHEN NO. OF REFERENCES = 0": the same R-axis rate error under an old name, written by the two halves of the DAP (P-AXIS 1054, Q,R-AXES 315). |
| 7 | BASEOTV (1100) / HPERX (1086) | harmless | V83 (R31 100) vs V82 (R30 442) storage; both are extended verbs and only one extended verb can be active. |
| 8 | RANGE (1113) / RTHETA (1115) | harmless | RANGE is ERASE +17D, the whole 18-word V83 block; RTHETA is a field inside it. Same data, written by R31 and by P34-P35's display path. |
| 9 | RONE (1116) / RPASS36 (1223) | harmless | Header 1221: "R36 ... STORAGE (OVERLAYS V83)"; R36 (V90), V82, V83 and V89 are all extended verbs, mutually exclusive. |
| 10 | SS (2296) / UYVECT (2344) | can't tell | Same overlay as #5: ASTEER (P40-P47 1207) vs R24 search (P20-P25 4294-4353). |
| 11 | LOSDESRD (2342) / P21VEL (2497) | can't tell | R24 search storage vs P21's Noun 91 temp (P21 157). Depends on whether P21 can be selected while P20's search runs; not settled. |
| 12 | MY (2379) / P21VEL (2497) | can't tell | LRS22.3 (P20 radar data, P20-P25 3823) vs P21 Noun 91 temp; same open question as #11. |
| 13 | DELVEET2 (1176) / HBEAMNB (1291) | harmless | Documented: "SECOND DPS GUIDANCE (LUNAR LANDING) (OVERLAY P32-35, INITVEL)" (ERASABLE 1287). |
| 14 | ALTSAVE (2596) / P21VEL (2497) | harmless | ALTSAVE is landing-analog display storage written by R10 (LANDING_ANALOG 109-144), which runs only under SERVICER in powered flight; P21 is a coasting/surface program. |
| 15 | DIFEQCNT (910) / XPREV (1523) | harmless | XPREV EQUALS XKEP: the conic Kepler routine uses the integration block's own XKEP word (last two of the 44 words) as its x guess; one quantity. |
| 16 | DXERROR (1759) / DZERROR (1761) | harmless | DZERROR = DXERROR +4, an element of the same 6-word DAP error vector, written by the P-axis and Q,R-axis halves of the DAP. |
| 17 | NIGNLOOP (2559) / VGVECT (2638) | harmless | NIGNLOOP is the P63 ignition-algorithm loop counter (THE_LUNAR_LANDING 102, 141), in the block's declared overlay (2556); VGVECT is ascent guidance (ASCENT 146, 154). The ignition algorithm is finished before descent begins, so before any abort to ascent guidance. |
| 18 | TDESIRED (1526) / TEMPVAR (1582) | can't tell | Conic-routine temp (P34-P35 1174) vs R22 measurement-incorporation temp (MEASUREMENT_INCORPORATION 124-137, interpretive code that can be switched out). A hazard needs P20's incorporation job and a P34 conic computation to interleave in that window; not settled. |
| 19 | ATTCADR (728) / ATTPRIO (729) | harmless | ATTPRIO = ATTCADR +2, the third word of the 3-word KALCMANU caller record (B(3)); one structure written by its owners (IMU_MODE_SWITCHING 864-872, KALCMANU 225, FRESH_START 569). |
| 20 | LANDLONG (1452) / RTNTR (1545) | harmless | LANDLONG is held across the P57 N89 display (P51-P53 292-308); RTNTR = RTNLAMB is the conic return written by TIMERAD (CONIC 1606, called only from P32, P32-P35 260) and LAMBERT (P34/P35/S40.x targeting). None of those can run during P57. |

## Held-out catches, read (not part of the registered sort)

The registered rule counts a row as caught when a flag lands in its line range. Reading the held-out catches:

- C1 row 11 (LNY-67): `IMUFIN20 = IMUFINE` (IMU_MODE_SWITCHING 854) sits one line above the KALCMANU test; it has
  nothing to do with the alarm class. Line-rule coincidence; the flag also stays in 116.
- C1 row 24 (PCR 848): `NORRGMON EQUALS DAPT4S` (T4RUPT 1363) is the exit that, in 099, skips straight to the DAP
  when the RR is not under LGC control; 116 replaces it with code that sends the RR CDU zero bit, so the flag goes.
  The flag lands on the faulty spot, but says nothing about the missing action; a reviewer would not find PCR 848 from
  it. `ENDDAPT4 = RESUME` (1364) is also within +-2 and stays in 116.
- C3 rows 2, 7, 12, 14, 19, 21: caught because some flagged name is written inside the row's range (e.g. AVEGEXIT
  at BURN 575 in P63ZOOM; EDOTSQ in TJET_LAW 157-160; FLPASS0 in LLGE 81-83). None of these faults is a memory
  overlap; all flags stay in 116. Coincidences of the write rule.
- C3 row 22 (LNY-81): `MODEA EQUALS TANG` with TANG written at P20-P25 2609-2622. The fault is TANG itself being
  used by both the Noun 73 load (through pinball) and the designate routines, which the pair rule cannot see (same
  name, and the crew load is not a store instruction). Right variable, wrong partner; the flag stays in 116.
