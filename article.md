---
title: "Two Spacecraft, One Program: the Symmetry of Apollo 11's Flight Software"
subtitle: "Draft framework · 2026-12-02"
---

> **Superseded draft, kept as source material.** This is not part of the published series; its material now lives in posts 10 ([Two Spacecraft, One Program](blog/11-two-spacecraft-one-program.md)) and 8 ([The Only Way Home](blog/13-the-only-way-home.md)). The series and its reading order: [README.md](blog/README.md).

## Thesis

Apollo 11 flew two computers running two programs: Comanche055 in the command module and Luminary099 in the lunar module. They read as two programs, but measured routine by routine they are one shared operating system with two different mission layers on top. Between the routines both programs contain, 81% of the call and jump links are identical.

**Read the pairs yourself:** the [twin viewer](viewer/index.html) puts any routine from one program beside its twin in the other, with the measurements first and both source listings below.

**The people in the code:** the [Easter egg viewer](eggs/index.html) clicks through 51 famous lines, jokes, funny routine names and lines where the weight of the job comes through (the commander taking over the landing, P68 landing confirmation, the 4,869.9 kg that must lift off the Moon; and BURN, BABY, BURN; the real 1202 alarm entry; OFF TO SEE THE WIZARD; ENEMA, KLEENEX, WHIMPER, CURTAINS), each shown in the source with its line highlighted. Many are in both spacecraft: the two teams shared the jokes along with the code.

**What "symmetry" means in this article** (a working definition to keep or sharpen):

1. **Same parts:** the same routines exist in both programs, under the same names.
2. **Same wiring:** those routines call and jump to each other the same way.
3. **Same proportions:** matching files are the same size, routine for routine.

**Hook options:**

- Two spacecraft, two crews, two computers, and underneath, one piece of software.
- The PINBALL display code: 242 routines in one spacecraft, 243 in the other.
- A software engineer's reading of the Apollo source as a product line, decades before the term existed.

**Why it matters:** the symmetry is a design choice (one team, one interpreter, one executive), and the asymmetries show exactly where each vehicle's job differed.

## The artifact: Apollo 11 (1969), assembly

- **Source:** [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), the Virtual AGC project. Every quote, file name and line number here is from commit [b2608ca](https://github.com/virtualagc/virtualagc/tree/b2608ca).
- **Status:** the grandmother of embedded systems.
- **Why it matters:** the code that defined software engineering.
- **Who:** Margaret Hamilton and the MIT Instrumentation Laboratory.

**Historical significance.**

- **The machine:** the code was written for the Apollo Guidance Computer (AGC), which had about 4 KB of RAM and 72 KB of ROM.
- **The team:** Margaret Hamilton's leadership and vision drove her team to build a system so thorough and robust that it permanently changed how people see the role of software in a project.
- **The term:** the project is often called the birthplace of software engineering. Hamilton used the term to insist the work was as serious, and as large, as any other engineering on Apollo.
- **The question:** when 72 KB of code is the only thing standing between three humans and the void, is programming an act of engineering or an act of faith? Would you go to space armed with less data than a single phone photo?

**Preservation.** The Virtual AGC project transcribed the original scanned printouts from the MIT Instrumentation Laboratory by hand, so this code survived into the modern era. The complete assembly source for both the command module and the lunar module is now preserved and publicly accessible.

**Audio artifacts:**

- **BBC World Service, *13 Minutes to the Moon*, season 1, episode 5: "The fourth astronaut"** (2019; [bbc.com/audio/play/w3csz4dn](https://www.bbc.com/audio/play/w3csz4dn)). The story of the Apollo Guidance Computer, the "fourth astronaut". The BBC credits Ramon Alonso, Elaine Denniston, Charlie Duke, Don Eyles, Eldon Hall, Margaret Hamilton and Dan Lickly.
- **Science Friday, "The Women Who Brought Us Apollo 11"** (22 July 2016, about 12 minutes; [sciencefriday.com](https://www.sciencefriday.com/segments/the-women-who-brought-us-apollo-11/)). Ira Flatow talks with Nathalia Holt, author of *Rise of the Rocket Girls*, about the women behind Apollo, including Hamilton and the 1201/1202 alarms. Hamilton is not interviewed, and the segment does not tell the P01 story.
  - The P01 story: her daughter Lauren, then four, playing with the command module simulator, selected the pre-launch program P01 in mid-flight and crashed it. Sources: MIT News (7 Oct 2026), MIT Technology Review (2019), Hamilton's 2001 talk (see [When to Give Up](blog/outdated/05-when-to-give-up.md)).

**Fact-check notes before publishing:**

- **Memory:** 2,048 words of erasable memory and 36,864 words of fixed rope, at 16 bits per word including parity. That is about 4 KB and 72 KB.
- **"Less than one emoji":** an emoji is 4 bytes, so 72 KB is about 18,000 emoji. The comparison works with a photo, as written above.
- **"Coined the term":** "software engineering" was in print by 1966–68 (Oettinger 1966; the 1968 NATO conference). The safe claim is that Hamilton championed and popularised it. That is how she tells it, and how NASA and MIT describe it.
- **The daughter's bug:** the fix was at first ruled out because "astronauts would never make that mistake". Then Jim Lovell did, on Apollo 8, wiping navigation data, and Hamilton's team wrote the procedure to recover it. <!-- OWNER (fact-check 2026-12-03, PARTLY CONFIRMED): MIT News 2026 confirms the navigation data vanished; the AFJ shows the realignment procedure read up by the ground (Collins as CAPCOM). No source found says Hamilton's team wrote it. Suggested: drop that clause unless sourced. -->
- **Episode details (checked 2026-12-03):** the BBC episode credits above are from bbc.co.uk/programmes/w3csz4dn (no Jack Garman). Radiolab's "Mixtapes to the Moon" (24 May 2024) is about cassette tapes, not Apollo, and does not mention 400,000 people, so it is dropped.
- **"400,000 people"** is the commonly cited total Apollo workforce. NASA: "About 400,000 men and women worked on Apollo" ([nasa.gov, We Hack the Moon](https://www.nasa.gov/specials/apollo50th/wehackthemoon.html)).

**How this frames our findings:** Hamilton's team built one shared core (executive, waitlist, interpreter, restart protection, the display system) that both spacecraft flew on. The symmetry we measure is that discipline, visible in the code itself.

## How we measured it

Every number here comes from GitGalaxy scans (engine fbe02c1647) of the Virtual AGC transcription of the Apollo 11 source ([virtualagc/virtualagc](https://github.com/virtualagc/virtualagc/tree/b2608ca), commit b2608ca), checked against independent hand readings of every file. <!-- NUMBERS: re-run (the proofing counts below were graded against mirror scans) -->

- **The scanner:** GitGalaxy's AGC assembly parser. It reads routines, calls (`TC`, interpretive `CALL`/`STCALL`, `BANKCALL`-style dispatch) and jumps (`TCF`, `GOTO`, branches).
- **What counts as a routine:** a label that something calls or stores as an address. A label that is only jumped to is a local label inside the routine above it. Code that no routine owns, such as the interrupt vectors, gets its own per-file unit.
- **Proofing:** 39 blind "answer keys" written by readers who never saw the scanner's output, covering all of Comanche and Luminary. The latest scan agrees on 8,860 of 8,861 calls and 5,826 of 5,838 jumps.
- **The remaining disagreements are known:** computed jumps whose target is set at run time, and routines a reader inferred from a comment alone.

**For the article:** one short paragraph on method, plus a methods note or footnote with the evidence counts. Readers who want the detail can follow a link to the proofing write-up.

## The shared skeleton

The operating-system layer is nearly identical in both spacecraft: the same routines, wired the same way, at the same size.

| Measure | Comanche055 (command module) | Luminary099 (lunar module) |
| --- | --- | --- |
| Routines | 1,532 | 1,463 |
| Lines inside routines | 38,575 | 39,220 |
| Call and jump links | 3,868 | 3,964 |
| Source files | 85 | 89 |

- **Same parts:** 967 routine names appear in both programs.
- **Same wiring:** between those shared routines, 1,861 links are identical, 209 exist only in Comanche and 225 only in Luminary (81% the same).
- **Same proportions:** PINBALL (the keyboard and display code) has 242 vs 243 routines, 2,387 vs 2,385 lines, and links to 15 other files in each program.
- **Identical, routine for routine:** EXECUTIVE, the self-check, restarts, stable orbit, time of free fall and latitude/longitude. WAITLIST, the INTERPRETER and IMU mode switching are 94–96% the same.

<!-- NUMBERS: re-run (file count 47 -> 48 on Virtual AGC per sym-vagc/BEFORE_AFTER.md; PNG not yet re-rendered) -->
![Figure 4. Routine names shared per file (GitGalaxy scans of Virtual AGC b2608ca, engine fbe02c1647; 47 files with routines in both programs)](figures/4_file_overlap.png)

The system layer sits at the top (EXECUTIVE, WAITLIST, INTERPRETER, PINBALL); the mission programs (P20–P25, P30–P37, P40–P47) sit at the bottom.

**Story beat:** the systems layer was a shared product. Each spacecraft's team built its mission on top of the same executive, waitlist, interpreter and display system.

### Renamed files: eleven counterparts the name match missed

<!-- NUMBERS: re-run (counterpart count, unpaired-file counts, "Four ... two" and "22 ... 26" below; INTERPRETIVE_CONSTANTS and RTB_OP_CODES rows removed: same name in both programs on Virtual AGC) -->

The per-file comparison first paired files only by identical names, which leaves 32 Comanche files and 37 Luminary files without a partner. Matching the unpaired files on their code (4-token shingles, comments left out) and reading each candidate finds eleven counterparts. "Code" below is the share of code shingles the two files have in common; "names" is the share of routine names.

| Comanche055 | Luminary099 | Relation | Code | Names |
| --- | --- | --- | ---: | ---: |
| P32–P33, P72–P73 | P32–P35, P72–P75 | renamed | 0.64 | 0.66 |
| ANGLFIND | ATTITUDE_MANEUVER_ROUTINE | renamed | 0.53 | 0.90 |
| STAR_TABLES | CONTROLLED_CONSTANTS | contained: 98% of the star tables sit inside | 0.34 | no routines |
| IMU_CALIBRATION_AND_ALIGNMENT | IMU_PERFORMANCE_TESTS_2 + IMU_PERFORMANCE_TESTS_4 | one file split in two | 0.19 + 0.16 (67%, 70% contained) | 0.26, 0.12 |
| S_BAND_ANTENNA_FOR_CM | S_BAND_ANTENNA_FOR_LM | same role, rewritten | 0.08 | 1.00 |
| CSM_GEOMETRY | LEM_GEOMETRY | same role, rewritten | 0.06 | 0.15 |
| SERVICER207 | SERVICER | same role, rewritten | 0.06 | 0.26 |
| SXTMARK (sextant) | AOTMARK (alignment telescope) | same role, rewritten | 0.04 | 0.07 |

- Four files were renamed with their code intact, and two more were reorganised (one absorbed, one split). Paired properly, they join the shared skeleton, not the asymmetry.
- Four pairs do the same job for a different vehicle and were rewritten. They belong with the vehicle-specific code, now with a named partner.
- The RCS digital autopilot is **not** a counterpart of Luminary's DAPIDLER (code 0.06 on generic boilerplate only). After pairing, 22 Comanche files and 26 Luminary files have no counterpart: re-entry, thrust-vector control and the CSM autopilot on one side, landing, ascent, throttle and the LM autopilot on the other.

The routine pairs can be read side by side, GitGalaxy and sfs facts first, in the [twin viewer](viewer/index.html).

## Where the symmetry breaks, and why

Every asymmetry the scan shows traces to a real difference in the source. There are four kinds, each a possible sub-section with one source excerpt.

1. **Different missions, different code.** The mission programs were written separately for each vehicle. P20–P25 (rendezvous) shares only 2% of its labels across the two programs; P30–P37, P40–P47 (burns) and P51–P53 (alignment) are also low. Each vehicle also has its own files: Comanche's re-entry and thrust-vector control, Luminary's landing guidance (`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE`, `THE_LUNAR_LANDING`) and its throttle and ascent code.
<!-- CORRECTED in post 10 (review 2026-12-03): the CM reaches the same transform through *SMNB* (CSM_GEOMETRY:103, P20-P25:1642, P40-P47:1613/1742, S-BAND_ANTENNA_FOR_CM:73), *NBSM* (R31:108) and TRG*NBSM; only CDU*SMNB/TRG*SMNB/CDU*NBSM go unused. Do not reuse "idle" from here. -->
2. **Same code, used differently.** POWERED_FLIGHT_SUBROUTINES is 83% the same source in both programs. But only the lunar module's landing, alignment and rendezvous code calls the coordinate-conversion helpers (`CDU*NBSM`, `CDU*SMNB`, `TRG*SMNB`), so they are routines in Luminary and idle code in Comanche.
3. **Same entry, a vehicle-specific body.** GIMBAL_LOCK_AVOIDANCE gives the attitude-maneuver code the same entry, `LOCSKIRT`, in both programs, and both bodies compute the maneuver rates (`WCALC`).
   - **Comanche:** `LOCSKIRT` is `WCALC`. It also rotates the rates into the command module's control axes (`QUADROT`, a 7.25° offset) and adds an attitude-error bias "to prevent overshoot".
   - **Luminary:** `LOCSKIRT` is `NOGIMLOC`, one extra instruction that sets `CALCMAN3` ("no final roll") and then falls into its own `WCALC`, which has no axis rotation and no bias.
   - **Different rate menus:** Comanche offers 0.05, 0.2, 0.5 and 2°/s; Luminary offers 0.2, 0.5, 2 and 10°/s.
   - **Despite the header "DETECTING GIMBAL LOCK",** neither file contains a gimbal-lock check in this release.
   - One interface, two vehicle-tuned behaviours. The per-file chart's 0% for this file is a naming effect: the shared code sits under a different entry label in each program.
4. **Same algorithm, different coding style.** CONIC_SUBROUTINES has identical labels in both programs, but Comanche has 6 more routines. Its programmers used `STCALL` ("store, then call") as a one-word shortcut for "store, then jump"; Luminary's wrote `STORE` then `GOTO`. Comanche uses `STCALL` 254 times, Luminary 207.


**Source excerpts** (from Virtual AGC b2608ca; `…` marks trimmed lines):

GIMBAL_LOCK_AVOIDANCE, Comanche055 ([`GIMBAL_LOCK_AVOIDANCE.agc`, lines 41-65](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/GIMBAL_LOCK_AVOIDANCE.agc#L41-L65)):

```
# DETECTING GIMBAL LOCK
LOCSKIRT	EQUALS	WCALC
WCALC		LXC,1	DLOAD*
			RATEINDX
			ARATE,1
		SR4	CALL		# COMPUTE THE INCREMENTAL ROTATION MATRIX
			DELCOMP
…
		MXV
			QUADROT
…
		STORE	BIASTEMP	# ATTITUDE ERROR BIAS TO PREVENT OVERSHOOT
```

GIMBAL_LOCK_AVOIDANCE, Luminary099 ([`GIMBAL_LOCK_AVOIDANCE.agc`, lines 40-49](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/GIMBAL_LOCK_AVOIDANCE.agc#L40-L49); a blank line trimmed):

```
# DETECTING GIMBAL LOCK
LOCSKIRT	EQUALS	NOGIMLOC
NOGIMLOC	SET
			CALCMAN3
WCALC		LXC,1	DLOAD*
			RATEINDX	# CHOOSE THE DESIRED MANEUVER RATE
			ARATE,1		# FROM A LIST OF FOUR
		SR4	CALL		# COMPUTE THE INCREMENTAL ROTATION MATRIX
			DELCOMP
```

CONIC_SUBROUTINES (Kepler iteration), Comanche055 then Luminary099, the same spot ([Comanche lines 801-804](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/CONIC_SUBROUTINES.agc#L801-L804), [Luminary lines 812-817](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L812-L817)):

```
		STCALL	T
			BRNCHCTR
NEGTOVFL	STCALL	XMIN
			CMNTOVFL
```

```
		STORE	T
		GOTO
			BRNCHCTR
NEGTOVFL	STORE	XMIN
		GOTO
			CMNTOVFL
```

The same store-then-continue written two ways: Comanche's `STCALL` also leaves a return point, Luminary's `GOTO` does not. At 11 places in this file Comanche writes `STCALL` where Luminary writes `STORE` + `GOTO` (Comanche's file has 13 `STCALL`s in all, Luminary's 2).

**Story beat:** the differences are where the jobs differed (landing vs re-entry), plus a few fingerprints of two teams' habits. <!-- CORRECTED in post 10: STCALL vs STORE/GOTO is a CM-line rewrite (Colossus 249 STORE/GOTO at CONIC:844-849; Comanche 045 STCALL at 776-779), not two teams. -->

## Leaving the Moon: how long is the unhappy path?

The way down had an exit. If anything went wrong in the descent, the crew could press ABORT or ABORT STAGE, and two whole programs, P70 and P71 (439 lines, 319 of them instructions), flew them back to orbit. Once the lunar module was down, the code switched that exit off: landing confirmation sets the on-the-surface flag and clears LETABORT, the "abort programs allowed" flag (Luminary099 [`THE_LUNAR_LANDING.agc`, lines 303-305](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L303-L305)). From the surface there was nothing to abort to.

The ascent engine was the way home, and there was no second one. Its backup was its design: pressure-fed, with propellants that ignite on contact, and no pumps (NASA MSC, *Apollo Spacecraft Liquid Primary Propulsion Systems*, Working Paper No. 1195, 1966, pp. 2-3: "The engines are pressure-fed to eliminate complexities associated with pump fed engines."). The guidance had a backup computer (the Abort Guidance System); the engine did not.

So what does the software plan for if that engine fails on the way up? Count the lines:

- **Ascent guidance's own failure handling: two lines.** [`ASCENT_GUIDANCE.agc`, lines 371-372](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASCENT_GUIDANCE.agc#L371-L372), "BYPASS DISPLAYS IF ENGINE FAILURE IS … INDICATED." (one comment, split across two instructions)
- **The thrust check (DVMON, in [`SERVICER.agc`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L271), from line 271), shared by every burn:** about 41 instructions. P12, the liftoff program, arms it ([`P12.agc:62`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P12.agc#L62), "INITIALIZE DVMON"). On each pass it compares the speed actually gained with a threshold. After two weak passes, it starts COMFAIL.
- **COMFAIL, the engine-failure routine ([`BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc`, lines 604-654](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L604-L654)): 44 lines of code, 31 of them instructions (the other 13 are address and constant words), with five entry points (COMFAIL and COMFAIL1 to COMFAIL4).**

**Before you read it, a question for you.** You have 44 lines of code (31 instructions). The engine is the only way off the Moon, and the computer has just seen it lose thrust. What would you write?

Here is what MIT wrote (one page-break marker the transcribers added, `## Page 743`, left out):

```
COMFAIL		TC	UPFLAG		# (15)
		ADRES	IDLEFLAG
		TC	UPFLAG		# SET FLAG TO SUPPRESS CONFLICTING DISPLAY
		ADRES	FLUNDISP
		CAF	FOUR		# RESET DVMON
		TS	DVCNTR
		CCS	PHASE6		# CLOCKTASK ACTIVE?
		TCF	+3		# YES
		TC	BANKCALL	# OTHERWISE, START IT UP
		CADR	STCLOK1
 +3		CS	VB97DEX
		TS	DISPDEX
		TC	PHASCHNG	# TURN OFF GROUP 4.
		OCT	00004
		TCF	ENDOFJOB

COMFAIL1	INDEX	WHICH
		TCF	2

COMFAIL3	CA	Z		# (15)	KILL CLOKTASK USING Z
		TCF	+2

COMFAIL4	CS	CNTDNDEX
		TS	DISPDEX

		TC	DOWNFLAG	# RECONNECT DV MONITOR
		ADRES	IDLEFLAG
		TC	DOWNFLAG	# PERMIT GUIDANCE LOOP DISPLAYS
		ADRES	FLUNDISP
		TCF	ENDOFJOB

COMFAIL2	TC	PHASCHNG	# KILL ZOOM RESTART PROTECTION
		OCT	00003

		INHINT
		TC	KILLTASK	# KILL ZOOM, IN CASE IT'S STILL TO COME
		CADR	ZOOM
		TC	IBNKCALL	# COMMAND ENGINE OFF
		CADR	ENGINOF4
		TC	UPFLAG		# SET THE DRIFT BIT FOR THE DAP.
		ADRES	DRIFTDFL
		TC	INVFLAG		# USE OTHER RCS SYSTEM
		ADRES	AORBTFLG
		TC	UPFLAG		# TURN ON ULLAGE
		ADRES	ULLAGFLG
		CAF	BIT1
		INHINT
		TC	TWIDDLE
		ADRES	TIG-5
		TCF	ENDOFJOB
```

In plain words:

1. Stop the thrust check from firing again, and stop the guidance displays so they don't talk over what comes next.
2. Flash Verb 97 to the crew, "PERFORM ENGINE FAIL PROCEDURE" ([`ASSEMBLY_AND_OPERATION_INFORMATION.agc:276`](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L276)). The computer does not decide. It asks.
3. The crew has three answers:
   - **Terminate:** end the burn program.
   - **Proceed:** a false alarm, so carry on: reconnect the thrust check and give the displays back.
   - **Enter (COMFAIL2):** it really failed. The computer commands the engine off, lets the autopilot drift, switches to the other set of thruster jets, fires the small ullage thrusters that settle the propellant, and starts the ignition countdown again from five seconds before ignition (TIG-5).

That is the whole plan: notice quickly, get out of the way, ask the humans, and offer to try lighting it once more. Software cannot fix an engine. The rest of the plan was in the hardware's simplicity and in the crew.

## In which layers are the twins twins?

A shared name is only one kind of evidence. Following the layer method from the DOOM-dna study, each of the 967 shared-name routine pairs was checked layer by layer:

- **Code text:** the instructions themselves, comments excluded.
- **Body shape:** a structural fingerprint of size and branching.
- **Comments.**
- **Literals:** the numbers in a routine's data words (`DEC`, `2DEC`, `OCT` and kin). The AGC assembler has no strings, and address offsets such as `TC Q +2` are not literals. Most routines have no data words, so this layer can be measured for only 221 of the 967 name pairs.
- **Data touched:** the variables a routine reads and writes.
- **Wiring:** its callers and callees.
- **Placement:** its file and neighbouring routines.

A layer counts as kept only when the pair beats both random pairs and every other routine in the partner's file. Exploratory, not registered. Details: `twins/FINDING.md`.

| Layer kept (of pairs where it can be measured) | All 967 | System files (642) | Mission and guidance (325) |
| --- | --- | --- | --- |
| Wiring | 95% | 97% | 91% |
| Data touched | 91% | 97% | 80% |
| Comments | 89% | 96% | 75% |
| Body shape | 83% | 91% | 70% |
| Placement | 80% | 90% | 60% |
| Code text | 76% | 88% | 54% |
| Literals (data-word constants; 221 pairs have any) | 73% | 88% | 58% |

| Kind of pair | All | System files | Mission and guidance |
| --- | --- | --- | --- |
| Full twin (code text and/or shape kept) | 691 (71%) | 528 (82%) | 163 (50%) |
| Edited twin (one of text/shape kept) | 70 (7%) | 30 (5%) | 40 (12%) |
| Annotated namesake (same comments, code rewritten) | 104 (11%) | 51 (8%) | 53 (16%) |
| Re-coded namesake (only wiring/data/constants kept) | 57 (6%) | 20 (3%) | 37 (11%) |
| Namesake (name only) | 45 (5%) | 13 (2%) | 32 (10%) |

- **The system layer is twins all the way down:** 82% full twins, against 50% in the mission code.
- **Comments outlive code,** as in the DOOM ports: nothing forces a comment to change, so it travels as the spec. Example: `TRNSPSPD`, which transposes a matrix on the pushdown list. Comanche does it in interpretive code; Luminary rewrote it in basic machine code. Both keep the same comment.
- **Wiring is the most stable layer:** 95% of call links survive between routines both programs have.
- **Renamed twins exist** that a name comparison misses. Examples: `R60CSM` ↔ `R60LEM` (the attitude maneuver, renamed per vehicle, 6 layers kept <!-- NUMBERS: re-run (5 on both sources per BEFORE_AFTER) -->), `R62DISP` ↔ `R62FLASH`, `P40BLNKR` ↔ `P41BLANK`.
- **The layer check also screens the name-blind matcher:** 81% of its renamed guesses keep no layer and are likely wrong.
- **Story beat:** a twin is not one fact but a profile. The two spacecraft share routines in layers, and the layers peel off in a fixed order as the jobs diverge: code text first, then constants, then shape, then comments, with wiring last.

## Figures

The main exhibit is the two call graphs side by side, drawn three ways. Every dot is a routine and every line a call or jump. Blue dots are routines both programs have; orange dots exist in only one. Grey lines are links both programs have; orange lines exist in only one.

**What the pictures show:**

- **Raw, each program laid out on its own:** two dense hairballs that don't obviously look alike. A force layout lands the same structure in a different place each time, so raw pictures hide the symmetry rather than show it.
- **Aligned by structure alone:** the matcher (sfs) never sees routine names. It still pairs 1,169 of Luminary's 1,463 routines with Comanche routines, and 85% of the pairs it makes can be checked by name and come out right (694 of 820). Placed on Comanche's layout, Luminary takes on Comanche's shape: the shared system layer (blue dots, grey lines) lands in the same regions, and the orange mission code sits in the dense middle of both.
- **The reverse direction matches almost the same number (1,166 of 1,532)**, so the alignment does not favour one side.
- **Caution, and the check that answers it:** pinning matched routines to their partners' spots makes the two pictures look alike by construction. The test is whether each program's links stay short on the other's layout.
  - **The measure:** take every link whose two ends are both matched, and measure it between the partners' positions on the other program's layout.
  - **The control:** the same matched routines pinned to the same positions, shuffled at random, 1,000 times.

| Aligned layout | Links measured | Mean length, real partners | Mean length, random pinning | Real / random |
| --- | --- | --- | --- | --- |
| Luminary on Comanche, matched by structure (sfs) | 3,288 | 0.128 | 0.363 | 0.35 |
| Comanche on Luminary, matched by structure (sfs) | 3,055 | 0.124 | 0.378 | 0.33 |
| Luminary on Comanche, matched by name | 2,072 | 0.102 | 0.418 | 0.24 |
| Comanche on Luminary, matched by name | 2,055 | 0.110 | 0.443 | 0.25 |

Lengths are in units of the picture's width.

- **Real links are a quarter to a third as long as random ones.** No random draw came close: the shortest of 1,000 shuffles was 0.34 to 0.42, and the real pinning is 24 to 42 standard deviations shorter.
- **For scale:** each program's own links average 0.093 (Comanche) and 0.100 (Luminary). So a transplanted link is only about 1.1 to 1.4 times as long as a native one.
- **Fair to the matcher:** sfs pairs up neighbours of already-matched routines, so with sfs, short links are partly built in. Name matching never looks at the call graph and gives the stronger result (0.24), so the effect is not an artefact of the matcher.
- **Reading:** the call graphs really do line up. A program's wiring drawn on its twin's map stays almost as tidy as on its own. Data: `link_length_vs_random.json`.

![Figure 1. Raw: each program laid out on its own](figures/1_raw.png)

![Figure 2a. Luminary placed on Comanche's layout, matched by structure only (sfs, name-blind)](figures/2_luminary_on_comanche_sfs.png)

![Figure 3a. Comanche placed on Luminary's layout, matched by structure only (sfs, name-blind)](figures/3_comanche_on_luminary_sfs.png)

![Figure 2b (methods cross-check). Luminary on Comanche's layout, matched by routine name](figures/2_luminary_on_comanche_name.png)

![Figure 3b (methods cross-check). Comanche on Luminary's layout, matched by routine name](figures/3_comanche_on_luminary_name.png)

| Figure | What it shows | Status |
| --- | --- | --- |
| 1. Raw layouts | Each program laid out on its own by the machine. Similarity has to show up unprompted. | Rendered |
| 2. Luminary aligned to Comanche | Matched routines placed where their partners sit in Comanche, so matches line up and differences stand out. | Rendered: by structure and by name |
| 3. Comanche aligned to Luminary | The same in reverse, to check that the alignment isn't favouring one side. | Rendered: by structure and by name |
| 4. Per-file overlap chart | How much of each shared file matches, system files against mission files. | Done (above) |
| 5. Source excerpts | `STCALL` vs `STORE`/`GOTO` in CONIC, and `LOCSKIRT` in both programs. | To pull |

**Recommendation for the article:** lead with the raw pair ("two programs that look nothing alike"), then reveal the structure-matched alignment ("a matcher that never reads names puts them on top of each other"). The name-matched versions belong in a methods note as the cross-check.

## Corrections and caveats

Three numbers published earlier from older scans are wrong and must not be reused:

| Claim | Published | Now (Virtual AGC b2608ca, engine fbe02c1647) |
| --- | --- | --- |
| PINBALL links | 16 | 15 other files, in both programs |
| FALTON callers | 20 | 14 in Comanche, 10 in Luminary |
| R60CALL size | 212 lines | 46 lines, Comanche only (inside P20–P25); Luminary's counterpart `R60LEM` is 24 lines |

**Caveats to state in the article:**

- Routine counts depend on two rules decided on 2026-12-02. Code outside any routine becomes a per-file unit; a stored "come back here" address is a local label, not a routine.
- One known exception: Comanche's `PREDICT3` (a re-entry phase address) is counted as a local label, though the readers call it a routine.
- `STCALL` style inflates Comanche's routine count slightly (CONIC: +6).
- The source is a hand transcription of printed listings (Virtual AGC). Lines starting `##` are the transcribers' notes (page breaks and the like), not 1969 code; quotes here leave them out.
- The engine fixes behind these numbers are merged (PR #9977) and in GitGalaxy main fbe02c1647, the engine used for the Virtual AGC scans.

## Before publication

- [x] Gemini second readings of P20–P25, CONIC, landing guidance, T4RUPT/KEYRUPT and restarts (done 3:35 PM: all 1,823 calls and 1,233 jumps agree; no new defect)
- [x] Render the call-graph figures, raw and aligned in both directions
- [x] Draw the per-file overlap chart
- [x] Measure link length on the aligned layouts against randomly pinned layouts (real links 0.24 to 0.35 of random)
- [ ] <!-- NUMBERS: re-run --> Re-run the numbers on the merged engine (fixes merged in PR #9977 on Dec 2; figures here are from the pre-merge engine d8f2a8175d)
- [x] Pull the source excerpts and check what `WCALC` and `NOGIMLOC` do (both compute maneuver rates; `NOGIMLOC` first sets "no final roll")
- [x] <!-- NUMBERS: re-run --> Pair the renamed counterpart files properly in the comparison (11 counterparts: 4 renamed, 1 absorbed, 1 split, 4 rewritten for the other vehicle)
- [ ] Decide on the headline symmetry measure: shared links (81%) or shared routine names (48% overall, 94–100% in the system files)

**Open questions:**

- Is "one operating system, two mission layers" historically right? Check MIT Instrumentation Lab history for a shared-code process between the CM and LM teams.
- How far back does the shared layer go? Comparing earlier Colossus and Luminary releases would show whether the two programs converged or diverged over time.

## History and prior work (research pass, 2026-12-02; check each source before citing)

**Is "one operating system, two mission layers" historically right? Largely yes.**

- **MIT's own final report** (R-700, "MIT's Role in Project Apollo", Vol. I, J. A. Hand, ed., October 1971, §10.1, p. 148) says the 1964–67 test ropes each "contained various interface routines common to all": INTERPRETER, EXECUTIVE, WAITLIST, phase table maintenance, fresh start and restart, T4RUPT with DSKY servicing, IMU turn-on, failure monitor, optics servicing, IMU mode switching, optics marking, extended verbs, uplink and downlink, alarm and abort, inflight alignment, PINBALL and AGC self-check. Most of that list is the system layer the scan finds 90–100% shared. The ropes were built to support prelaunch checkout, so the match is with the layer's ancestors, not with Comanche and Luminary themselves.
  <!-- DECIDED (owner 2026-12-03): full list restored and "almost exactly" softened to "most of". -->
  - **Caveat:** the report describes the test ropes (AURORA for the LM, SUNDIAL for the CM), not Comanche and Luminary directly.
- **The lunar module line grew out of command module code.** Retread marks the switch "from writing CM code to writing LM code" (Virtual AGC, Luminary page).
- **Code kept flowing between the two lines.** The Virtual AGC project rebuilt Comanche 55 partly from Luminary 131 files and calls the overlap "high". No source found gives a figure for how much was shared.
- **Process:** a Software Configuration Control Board controlled on-board software changes from 1967 (NASA, "Computers in Spaceflight"). No source found describes how a shared-code change was carried from one line to the other.
- **A review of Eyles' *Sunburst and Luminary*** says the hardware, basic operating system and navigation support were "identical", with mission software customised per vehicle. That is the reviewer's wording; the book itself is not yet checked. <!-- UNVERIFIED (fact-check 2026-12-03): the review could not be identified (Ganssle's review URL redirects to his home page). Name the review or cut. -->

**Has anyone measured this symmetry before? Not that we found.** <!-- DECIDED (owner 2026-12-03): keep "not that we found", never "first"; cite Rankin 1972, Derek Jones (Shape of Code, 9 Feb 2025) and AGC-Bench (Raj, 2026; URL to verify) as the nearest work. -->

- Virtual AGC notes the overlap but publishes no comparison.
- JUXT (2026) found a bug present in both programs, using a specification language, and says no static analysis of the flight code had been published. <!-- UNVERIFIED (fact-check 2026-12-03): seen only as a citation in the AGC-Bench preprint; read the JUXT post before citing. -->
- Otherwise there are descriptive overviews (Averill, arXiv 2022, unread), line counts, and GitGalaxy's own earlier teardown, which listed the two programs side by side without matching routines across them.

**Novelty: the application is new, the methods are not.** Cite them as:

- **Binary diffing:** call-graph match propagation, BinDiff (Flake 2004; Dullien and Rolles 2005).
- **Origin analysis:** for renamed counterparts (Godfrey and Zou, IEEE TSE 2005).
- **Clone-and-own product-line studies** (Dubinsky et al., CSMR 2013).
- **Network alignment:** edge correctness (Kuchaiev et al. 2010) is the published cousin of our real-versus-random link test.

**Unverified, still to check:** O'Brien's and Mindell's books, Rubin and Chechik / ECCO, MAGNA S³, and Averill's paper. Do not cite the dev.to "undocumented bug" post: it has no sources and placeholder links.
