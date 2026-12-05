---
title: "Travel tips! How to visit the Moon when your memory budget says no!"
subtitle: "Learn how the travel-maxxers at the MIT Instrumentation Lab triple-book their working memory to visit the most exclusive destination hot spots."
---

<!--
Title: owner review 2026-12-05 retitled it (was "Two Thousand Words, Many Tenants"; the post list called it "Two Kilobytes, Many Tenants") and asked for an intro on the travel hook.
DRAFT for gitgalaxy.io: series post 3 (Part 1, "The Machine"), file 08. Series frame: blog/outlines/series-frame-2026-12-05.md. Planning copy, kept in the repo.
Revised 2026-12-04 after four reviews (blog/reviews/post03-many-tenants-2026-12-04.md) and the owner's outline edits
(blog/outlines/part1-the-machine.md, "Post 3").
Owner brief (2026-12-03): build a draft for idea 1 of the post list ("Two Kilobytes, Many Tenants": sharing a tiny
working memory; interactive = a memory map of who owns each cell).
Every number comes from tools/erasable_map.py (memory/summary.json), run on Luminary 099 and Comanche 055 from
Virtual AGC (commit b2608ca), with routine spans from the GitGalaxy scans in later_missions/.
Address check: tools/erasable_map.py <sym> memory <listing dir> compares every address with Virtual AGC's assembled
(yaYUL) listing, saved from https://www.ibiblio.org/apollo/listings/<prog>/ERASABLE_ASSIGNMENTS.agc.html: 0 mismatches.
Generated pieces: memory/index.html + memory/data.js (tools/erasable_map.py); img/08-tenants.svg (tools/memory_chart.py).
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
Line numbers are lines of the Virtual AGC transcription files (ERASABLE_ASSIGNMENTS.agc unless named).
METHODS PAGE (moved out of the body):
- At-a-glance (memory/summary.json): 2,048 words each; names 1,520 / 1,550 (a name can span several words; constants
  excluded); words used by name 1,737 / 1,694; shared by 2+ tenants 623 (35.9%) / 722 (42.6%), of used words (of all
  2,048: 30% / 35%); mean tenants per used word 1.61 / 1.65; most tenants in one word 5 (5 words LM, 17 CM); 3+ tenants
  348 / 283. Addresses vs the yaYUL listing: 1,464 / 1,475 compared, 0 differ.
- Per-bank mean tenants per used word (LM / CM): E0 1.08/1.32; E1 1.00/1.00; E2 1.05/1.27; E3 1.03/1.03; E4 1.93/1.23;
  E5 2.21/2.18; E6 1.20/2.13; E7 2.70/2.37.
- Tenant estimate, errors: too high where the same data has two names joined by EQUALS rather than = and used in
  different files (R(CSM) EQUALS R-OTHER); too low where two variables share a source file (merged), and in run-time
  areas reached by position (VAC areas, core sets, push-down list inside each VAC area). The overcount is at most about
  one point (the 20 / 35 shared words whose tenants come from one section); the undercount is not measured.
- PRM check: CM 1 of 99 PRM names on a shared word (THETAD); LM 26 of 77, read by hand: 3 our error (R-OTHER/R(CSM),
  V-OTHER/V(CSM), MODECADR/OPTCADR), 23 real planned overlays (4 the throttle over the rendezvous section; 19 the
  landing-display storage in OVERLAY NUMBER 4 IN EBANK 7, line 2502, overlaid by overlays 0-3 and 5).
- Section check (consistency, not validation): tenants from different sections for 96.8% (LM) / 95.2% (CM) of shared words.
- Excluded from the map: names with no listed address (constants, end markers), I/O channel names, flag-bit numbers.
- E1 also holds the restart phase tables (PHASE1-6, -PHASE1-6 from line 478), SINCDU/COSCDU and DSPCOUNT.
- /AFC/ is two words (B(2)) starting at NORMEX (B(1)PRM, line 2178).
- E5,1610 (CM) tenants: W (P20-P25, measurement incorporation, integration); DVLOS/DELTAR/TINTSOI (P34-P35, P38-P39,
  nouns); IT (TPI search); STARSAV1 (line 2502, P51-P53); UP1 (P32-P33).
- E7,1702 (LM): UT/VGTIG (P40-P47), RLMSRCH (P20-P25), MX/E2, P21BASER (P21), TRAKLATV (B(1)PRM, line 2589).
- Code interlocks: TESTXACT (EXTENDED_VERBS.agc:129-134); CHKPOOH at :836, :1011, :1089, :1232; P63 clears P25FLAG and
  RNDVZFLG (THE_LUNAR_LANDING.agc:78-79); ascent clears RENDWFLG "W MATRIX VALID" (ASCENT_GUIDANCE.agc:58). P57 writes
  TLAND on the surface ("JAM ALIGN TIME IN TLAND FOR OPTION 4", P51-P53.agc:265).
- Margin quotes moved to post 12: lines 1071, 1249, 1907, 1973.
- Luminary 099 printout stamp 14 July 1969: post 1 owns it.
-->

<p class="track">The machine · 3 of 5</p>

> **Draft.** Post 3. Code quotes come from Luminary 099 (the lunar module's program) and Comanche 055 (the command module's), Virtual AGC transcription, commit b2608ca, and link to their lines. "Tenant" is our word, not the programmers'; the methods notes say how we counted.

Here is a travel hack for the truly broke. Book one hotel room for three guests whose stays never overlap. Each guest has the room to themselves, nobody ever meets, and the bill covers one room instead of three. The programmers at MIT's Instrumentation Laboratory ran Apollo 11's working memory like that hotel room, booking the same words to different jobs at different times. They planned every booking before launch and kept the ledger in the margins of the code.

In the lunar module's computer, one word of working memory had three names. To the rendezvous navigation it was the first word of `W`, a block of 162 words recording how unsure the computer was about where the other spacecraft was. To the landing program it was `TLAND`, the planned time of touchdown. To the factory test programs it was `AZIMUTH`. Nobody minded, because the three never needed the word at the same time, and the programmers wrote that down beside it. More than a third of the working memory that Apollo 11's code names was shared this way. Some shared words had two guests, and the busiest had five.

The landing time's line in the memory-assignment file:

```
TLAND           EQUALS  W               # I(2)  NOMINAL TIME OF LANDING
```

<small>[ERASABLE_ASSIGNMENTS.agc, line 1359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1359) (Luminary 099)</small>

Eleven lines above it, the same file calls `W` "ESSENTIALLY UNSHARABLE" ([line 1348](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1348)). It is shared anyway.

<details class="curious">
<summary>For the curious: how three jobs fit one word</summary>

Follow the word the assembler calls E5,1400: bank E5, address 1400 (octal), the first word of the bank.

**1. How big is `W`?** The file reserves it like this ([lines 1348-1351](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1348-L1351)):

```
# W-MATRIX.  ESSENTIALLY UNSHARABLE.            (162D)

W               ERASE   +161D
ENDW            EQUALS  W +162D
```

`ERASE +161D` means "this word and 161 more", 162 in all. The matrix is 9 by 9, and each entry is a double-precision number of two words: 9 × 9 × 2 = 162. Bank E5 holds 256 words, addresses 1400 to 1777, so `W` alone fills 162 of them, 1400 to 1641. `ENDW`, the next free word, is 1642.

**2. Who else is at 1400?** The landing's targets, loaded on the launch pad ([lines 1353-1359](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1353-L1359)):

```
# ******* OVERLAY NUMBER 1 IN EBANK 5 *******

#               W-MATRIX PADLOADS               (128D)

# PLEASE RETAIN THE ORDER OF TLAND THRU JAPFG

TLAND           EQUALS  W               # I(2)  NOMINAL TIME OF LANDING
```

and the factory test programs ([lines 1595-1599](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1595-L1599)):

```
# SYSTEM TEST ERASABLES.  CAN OVERLAY W MATRIX. (127D)

# ******* OVERLAY NUMBER 0 IN EBANK 5 *******

AZIMUTH         EQUALS  W               # 2
```

`EQUALS W` gives each name the same address as `W`. Run through Virtual AGC's assembler, all three come out at E5,1400. The padload block runs 128 words, 1400 to 1577, inside the matrix.

**3. When does each tenant own the word?** On our reading: the pad loads `TLAND` and the landing uses it until touchdown; the rendezvous builds `W` there only after that. For the test programs the heading itself gives the rule: they may overlay the matrix.

</details>

## A very small hotel

Everything in the computer that changed during a flight lived in 2,048 words of *erasable* memory: where the spacecraft was, how fast it was going, which program was running, what the crew had typed. That is about 4 KB counting each word's parity bit. The memory was magnetic core, which keeps its contents with the power off. The computer's restart design relied on it.

The erasable memory came in eight banks of 256 words, E0 to E7.[^banks]

[^banks]: Banks E0 to E2 could always be reached; for E3 to E7 the code had to select the bank first. The interpretive language of [A Computer Inside the Computer](09-computer-inside.md) did that selecting for the programmer; native code did it by hand.

There was nowhere near enough room to give every variable its own word for the whole flight. The lunar module program names 1,520 things in erasable memory, many of them several words long.

## The house rules

The memory-assignment file opens with a page of conventions. One separates two kinds of second name:

```
#       EQUALS  OFTEN IMPLIES THE SHARING OF REGISTERS (DIFFERENT NAMES
#               AND DIFFERENT DATA).  EXAMPLE.
...
#       =       MEANS THAT MULTIPLE NAMES HAVE BEEN GIVEN TO THE SAME DATA.
#               (THIS IS LOGICAL EQUIVALENCE, NOT SHARING)  EXAMPLE.
```

<small>[ERASABLE_ASSIGNMENTS.agc, lines 57-63](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L57-L63)</small>

So `TLAND EQUALS W` puts different data on the matrix's first word. A second convention lets a variable carry a tag saying whether it may be shared:

```
#                       PRM     MEANS THAT THE REGISTER IS PERMANENT,  IE. IT
#                               IS USED DURING THE ENTIRE MISSION FOR ONE
#                               PURPOSE AND CANNOT BE SHARED.
#                       TMP     MEANS THAT THE REGISTER IS USED TEMPORARILY OR
#                               IS A SCRATCH REGISTER FOR THE ROUTINE TO WHICH
#                               IT IS ASSIGNED. ...                           THUS
#                               IT MAY BE SHARED WITHANY OTHER ROUTINE WHICH
#                               IS NOT ACTIVE IN PARALLEL.
```

<small>[ERASABLE_ASSIGNMENTS.agc, lines 82-92](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L82-L92) ("WITHANY" [sic])</small>

The last line is the safety rule: share only with code that never runs at the same time. Most names carry no tag at all; the section headings carry the rest of the rules.

Here is one. The alignment programs keep their storage in a block named `GSAV`. The landing radar's velocity readings are laid on the same words, under a heading that says when that is safe: "CAN OVERLAY GSAV WITH CARE, USED DURING POWERED DESCENT ONLY." ([line 1157](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1157)).

<details class="method">
<summary>How we counted: how often the rules are written down</summary>

**1. How many names carry a tag?** The lunar module file tags 77 PRM and 152 TMP of its 1,520 names, the command module file 99 PRM and 356 TMP of its 1,550.

**2. Does `GSAV` have other tenants?** Yes. The heading just above the radar's says "KALCMANU STORAGE. CAN OVERLAY GSAV." ([line 1147](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1147)).

**3. Can a heading forbid sharing?** Yes. In the command module's file: "CONIC INTEGRATION STORAGE. -MAY NOT SHARE WITH SERVICER-" ([Comanche 055, line 2365](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L2365)).

</details>

## Who lives where

<details class="method">
<summary>How we counted: who shared each word</summary>

We worked out the address of every name the way the assembler does, and checked each one against Virtual AGC's assembled listing; all agree. Then we found every line of code in the rest of each program that uses each name. When code in different source files uses names on the same word, we call each file's group of names a *tenant*. Our grouping is coarse. Names used in the same source file, or declared the same data with `=`, count as one tenant. The methods notes say whether each shortcut makes our counts too high or too low.

</details>

By that measure, two or more tenants shared 623 of the 1,737 words the lunar module's code uses by name (36%), and 722 of the command module's 1,694 (43%). About one used word in five or six had three or more.

<div class="scroll-x">

![How many jobs took turns in each word of erasable memory](img/08-tenants.svg)

</div>

<!-- EDITOR: the chart shows bank E1 nearly white; label it "lent at run time" (HN review: its words are the most heavily shared, by jobs the source does not name). -->

<details class="method">
<summary>How we counted: MIT's own estimate</summary>

The lab's own estimate was higher. Daniel Rankin's 1972 MIT thesis on the cost of the Apollo software says "Each eraseable location is used for an average of 6 to 7 different variables during the course of exercising all of the programs in the assembly. This is possible since many of the programs are specific to certain mission phases" ([Rankin](https://dspace.mit.edu/handle/1721.1/14107), p. 37; "eraseable" as printed). He gives no method. Ours counts only words the source names, which leaves out the memory every job borrows in turn.


</details>
## Two kinds of sharing

Bank E1 looks almost empty on our map, with 78 of its 256 words used by name, each by one tenant. Most of the bank holds the restart tables and the five *VAC areas*, scratch spaces that the computer's job scheduler lends to jobs while they run. Nobody names a VAC-area word; a job just gets one. Space lent this way ran out during the Apollo 11 landing, and [Program Alarm](04-program-alarm.md) tells how.

In some banks, whole sections, called *overlays*, are laid on top of each other, because the programmers had worked out that their owners never run together. The file numbers them: "******* OVERLAY NUMBER 1 IN EBANK 5 *******" ([line 1353](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1353)).

<details class="curious">
<summary>For the curious: the crowded banks</summary>

**1. Which banks are crowded?** E4, E5 and E7, with 1.9 to 2.7 tenants per used word in the lunar module.

**2. How many overlays share one bank?** Overlays 0 to 3 sit on the same 256 words of E5, and overlays 0 to 5 in E7.

**3. What about E4?** It has no numbered overlays. Its header says it "IS, FOR THE MOST PART RESERVED FOR PAD LOADED AND UNSHARABLE ERASE." ([line 1010](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L1010)), and its sharing comes from a few sections laid over others by name.

</details>

The two kinds fail differently. When the scheduler runs out of areas to lend, it raises an alarm and restarts. When two overlaid tenants run at once, no alarm names the cause; one overwrites the other, and the trouble shows up later, somewhere else.

The flight code itself enforced some of the planned exclusions.[^systest] The extended verbs, the crew's commands for occasional jobs, run one at a time; a second one lights the OPR ERR (operator error) lamp ([EXTENDED_VERBS.agc, lines 129-134](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXTENDED_VERBS.agc#L129-L134)). The landing program shuts down rendezvous navigation as it starts, "TERMINATE P20 IF IT IS RUNNING" ([THE_LUNAR_LANDING.agc, lines 78-79](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L78-L79)). People checked the rest of the plan, in review and in simulation.

[^systest]: Another: the system tests refuse to start unless the computer is idling in program 00: `SYSTEST TC CHKPOOH # DEMAND POO` ([line 1232](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXTENDED_VERBS.agc#L1232)).

Review and simulation did not catch everything the first time. Software anomaly reports, filed on the lab's forms (several of them by NASA engineers), record overlay clashes found in simulation. In March 1969, in simulated rendezvous runs, the scratch memory of two routines, R65 and MIDTOAVE, clashed. The symptom was a 1201 alarm, and the fix was to stop them sharing ([LNY-44](https://www.ibiblio.org/apollo/Documents/LNY-44.pdf)).

<details class="curious">
<summary>For the curious: two clashes found in simulation</summary>

**1. What did the March report say?** "An erasable conflict between R65 and MIDTOAVE", with the symptom "1201 Alarm, possibly followed by other anomalous behavior"; the fix was "Unshare R65 and MIDTOAVE erasables" ([LNY-44](https://www.ibiblio.org/apollo/Documents/LNY-44.pdf)).

**2. Was there another?** In May: "Indeterminate Program behavior occurs when R04 or R77 is run simultaneously with P25", cause "Erasable overlay" ([LNY-66](https://www.ibiblio.org/apollo/Documents/LNY-66.pdf)).

</details>

In June 1969 Jack Garman of NASA, who appears in [Program Alarm](04-program-alarm.md), logged one against Luminary revision 99, the program Apollo 11 would fly: "Sharing of erasables between the radar reposition task ... and Noun 73" ([LNY-81](https://www.ibiblio.org/apollo/Documents/LNY-81.pdf)). The report gives the mission effect as "None", and the disposition as "Work around in LUMINARY 1A. Fix in LUMINARY 1B." Apollo 11 flew with a known overlay conflict and a way of working around it, and the fix waited for the next version. Rankin put the cost of all this plainly: "It is a major task to assure that no unforeseen conflicts arise from such intensive usage. Even minor changes in coding dictate comprehensive retesting." (p. 69).

## Five tenants in one word

In the command module, word E5,1610 had five tenants:

| Tenant | Name on this word |
|---|---|
| The rendezvous uncertainty matrix | `W` (word 137 of 162) |
| A display used when closing on the other spacecraft | `DVLOS` |
| The search for the moment to start closing in | `IT` |
| A saved star sighting, kept in case of a restart | `STARSAV1` |
| Planning the burns that set up the rendezvous | `UP1` |

Four of the five belong to rendezvous, the same phase of the flight, so phase alone does not keep them apart. The file shows another dividing line: `W` is not always its full size, and which tenant may use the word depends on how the matrix is being used at the time. We have not traced that rule through every program.

<details class="curious">
<summary>For the curious: how the file shows W changing size</summary>

**1. What does the command module's file say about `W`?** It names two places inside the matrix and one region at its end ([Comanche 055, lines 2465-2472](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L2465-L2472)):

```
# W-MATRIX STORAGE.                     (162D)

W               EQUALS  2400            # B(162)
9X9LOC1         EQUALS  2444
9X9LOC2         EQUALS  2532

EMATRIX         =       W       +120D   # B(42E USED TO CONVERT W TO 6X6
END-W           EQUALS  W       +162D   # **NEXT AVAILABLE LOC AFTER W MATRIX**
```

**2. Where are they?** Erasable address 2400 is the first word of bank E5, so `W` runs from E5,1400. `9X9LOC1` at 2444 is 36 words in (44 octal); `9X9LOC2` at 2532 is 90 words in (132 octal). `EMATRIX`, 42 words "USED TO CONVERT W TO 6X6", is the last 42: words 120 to 161, and 120 + 42 = 162.

**3. What is the arithmetic of the two sizes?** A 9-by-9 matrix of two-word numbers is 162 words; a 6-by-6 one is 6 × 6 × 2 = 72.

**4. Who moves in?** The rendezvous burn programs P32 and P33 put 26 words on the two named places ([Comanche 055, lines 2782-2787](https://github.com/virtualagc/virtualagc/blob/b2608ca/Comanche055/ERASABLE_ASSIGNMENTS.agc#L2782-L2787)):

```
# P32,P33 STORAGE OVERLAYING 9X9 W-MATRIX LOCATIONS     (26D)
DELVEET1        EQUALS  9X9LOC1         # I(6) DELV FOR CSI
RACT2           EQUALS  DELVEET1 +6     # I(6) POS. ACTIVE VEH. AT CDH TIME
VACT2           EQUALS  9X9LOC2         # I(6) VEL. ACTIVE VEH. AT CDH TIME
RACT1           EQUALS  VACT2   +6      # I(6) POS. ACTIVE VEH. AT CSI TIME
T1TOT2          EQUALS  RACT1   +6      # I(2) TCDH - TCSI
```

That is 6 + 6 words at `9X9LOC1` and 6 + 6 + 2 at `9X9LOC2`: the 26 of the heading.

**5. And the five-tenant word?** E5,1610 is 210 octal, 136 words, past the start of `W`: the 137th word, inside `EMATRIX`. So the word whose tenant depends on how the matrix is being used sits in the region set aside for converting it.

</details>

<!-- EDITOR: deep link to the map at this word: ../memory/index.html#Comanche055/E5,1610 -->

## When "permanent" meant "for this phase"

The lunar module section headed "P32-P35, P72-P75 STORAGE. -PERMANENT-" ([line 2176](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L2176)) holds a return address tagged PRM. Thirteen lines later the throttle code moves in on top of it, with a two-word variable that starts on the permanent word:

```
/AFC/           EQUALS  NORMEX          # B(2)TMP THROTTLE
```

<small>[ERASABLE_ASSIGNMENTS.agc, line 2189](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L2189)</small>

Rendezvous and powered descent never run together, so "permanent" here meant permanent for that phase of the flight. The same happens across a whole overlay. A flag for the landing displays, `TRAKLATV`, is tagged PRM, and four other tenants share its word. In the lunar module, 23 names tagged "cannot be shared" sit on shared words, every one by an overlay the file plans. The file keeps track of the clash by name: "CANNOT SHARE WITH L.A.D." ([line 2405](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ERASABLE_ASSIGNMENTS.agc#L2405)), L.A.D. being the landing displays.

The plan also reached into code far from the assignment file. In the orbit math: "DO NOT DISTURB THE ORDER OF THESE CDS, OVERLAYS HAVE BEEN MADE." ([CONIC_SUBROUTINES.agc, line 1078](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/CONIC_SUBROUTINES.agc#L1078)). A "CD" was a punched card, one line of source.

The arrangement stayed fragile. In May 1970 a TRW review of a later revision, Luminary 163, found that a pad-loaded constant, `TOOFEW`, had come to share the throttle's word, which made one alarm unreliable. The review reported "several erasable memory conflicts which prejudice the operational capability of the program" ([Norton, TRW](https://www.ibiblio.org/apollo/Documents/norton_700523_lum163_emem_conflicts.pdf)). The file's margins hold more of these negotiations; [The People in the Code](10-the-people-in-the-code.md) collects them.

## Try it

<!-- EDITOR: on phones, a screenshot linking to the map instead of the iframe (publisher review). Needs ../memory/ deployed next to the article. -->

<iframe src="../memory/index.html#Comanche055/E5,1610" title="Apollo 11 memory map" width="100%" height="1150" style="border:0"></iframe>

In the [memory map](../memory/index.html#Comanche055/E5,1610), pick any word to see its tenants, the source line that put each one there, and the code that uses it. Switch between the two computers, or search for a name. [The three-name word from the opening](../memory/index.html#Luminary099/E5,1400) is a good place to start.

## The ledger

Sharing a word between two jobs requires knowing they never run together. The Apollo programmers could know it because a mission was a fixed sequence of phases, each with its own programs, and the memory plan is that sequence written in addresses.

Later tools took over some of the checking. Programming languages gained ways to put two variables on the same storage on purpose (FORTRAN's `COMMON` and `EQUIVALENCE` statements). Tools that build programs for small chips can work out which functions can never run at the same time and lay their variables over each other automatically (Keil's linker for the 8051 chip does this from the call tree).

The Apollo programmers had no such tool. They wrote the rules beside the names (PRM, TMP, "MAY NOT SHARE WITH SERVICER", "DO NOT DISTURB THE ORDER"), in the one file everyone had to edit.

---

**Next:** [Every Bit Had a Price](15-every-bit-had-a-price.md)\
One of the lunar module's clocks counted from midnight on the 1 July before launch, so it needed three words of memory instead of two.

## Before publishing

- [x] 2026-12-04 proofread (blog/reviews/proofread/post03-many-tenants-2026-12-04.md): 5 corrections; misplaced "along with the restart tables" moved, OPR ERR named as in post 1, "the first time", two punctuation fixes.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post03-many-tenants-2026-12-04.md): long sentences split, tenant definition and counts reworded, E1's link to the 1201/1202 alarms moved up, passives and colon setups cut; the E5,1610 rule sentence kept (W's size is not the whole rule in the source).
- [x] 2026-12-04 review fixes, each checked in source: TLAND is a pad load (W-MATRIX PADLOADS, :1353-1357) over a W the file calls ESSENTIALLY UNSHARABLE (:1348); E5,1610 is four rendezvous tenants kept apart by W's size (Comanche :2471, :2782), not by phase; flight-code interlocks added (TESTXACT, CHKPOOH, P63 terminating P20/P25); "nothing would sound" corrected (LNY-44's symptom was a 1201); "label on each variable" corrected (most names carry no tag); 1201 vs 1202 left to post 5; landing-display overlay is number 4, not 3; E4 described from its own header; TRAKLATV PRM noted; /AFC/ two words; "MIT's own" corrected; LNY-81 against Luminary 99 added as the payoff ("ascent simulation" not confirmed, dropped); 4 KB "counting parity"; core keeps its contents; Rankin [sic] confirmed (fact-check line 25); union/ownership analogy replaced by COMMON/EQUIVALENCE and Keil 8051 overlaying; margin quotes moved to post 12; trust section and table to METHODS; links by title.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): the question "How did everything that changed in flight fit in 2,048 words?" posed in the opening (owner's title, subtitle and hotel hook kept); "one used word in five or six" now told once, with the counts in "Who lives where"; "A very small house" renamed "A very small hotel", "What it teaches" renamed "The ledger"; ending answers the question with the margin ledger, then the Next footer to Every Bit Had a Price; the "Memory was one budget..." hand-off and "Part 3 of 12" removed.
- [x] 2026-12-05 three-track pass: the re-asked question ("How did everything that changed in flight fit in 2,048 words?") cut from the hotel opening; closing (the ledger in the one file everyone edited) kept; Next teaser now the position comment from post 04 (SERVICER.agc:1065) instead of a paraphrase of its subtitle.
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: E1 paragraph reordered (VAC areas before the alarms) and its pointer moved from Math Against the Clock to Program Alarm, which owns the landing alarms; tenant definition rewritten and its repeat cut; overlays sentence, "not another name" and "could answer that" reworded; TRW 48-word sentence split; closing rule list in parentheses; Next teaser no longer previews 04's opening position comment (now the three-word clock from 04's middle). Rejected: none. Not done: E1 chart label and phone still (figure work); the "W's" curly quote is a render issue, not in the .md.
- [x] 2026-12-05 text-dump pass: the opening's pad-load reasoning, the tag counts and heading quotes, the crowded-bank counts, LNY-66 and the 9X9/6X6 quotes moved into step-by-step folds; GSAV kept as the one main-text example; LNY-44 told in plain words; bank selection and CHKPOOH moved to footnotes; the FORTRAN/Keil paragraph reworded in plain words.
- [x] 2026-12-05 technical folds: 'three jobs, one word' shows W's ERASE (1348-1351), the padload and system-test headings, 9×9×2 = 162 and the assembler's E5,1400 for W, TLAND and AZIMUTH; 'W changing size' shows Comanche's 9X9LOC1/9X9LOC2/EMATRIX (2465-2472) and the 26 P32/P33 words (2782-2787), with E5,1610 = word 137, inside EMATRIX. Rule counts, tenant method and Rankin folds relabelled How we counted. Listings tab-expanded.
- [ ] Owner call: the three lessons are kept (outline) but rewritten as plain paragraphs; the HN review would cut them.
- [ ] Trace W's 6x6 / 9x9 use through P20, P32-P35 to say exactly when E5,1610's tenants may use the word (the text says we have not).
- [ ] Publish tools/erasable_map.py with the post, with one command line (HN review).
- [ ] Figure: label bank E1 on img/08-tenants.svg; optional per-bank strip; screenshot fallback for the map on phones.

- [x] Memory sizes cited: MIT R-700 Vol. III, Table 2-I, p. 27.
- [x] Overlay clashes: several caught in test (LNY-44, -66, -74, -81; Norton/TRW on Luminary 163), none found in flight; written into sections 4 and 6. Titles-only leads not read: LNY-20 "V85 Erasable Conflict", L-1D-08.
- [x] Section 5 no longer claims the five E5,1610 tenants are in different phases (expert review).
- [x] Rankin's "6 to 7 different variables" per erasable location confirmed (thesis pp. 37 and 69) and quoted in section 3, with the difference from our measure explained.
- [ ] Reader test: can someone who has not read posts 1-2 follow the first four sections?

## Sources

- How we measured: [methods for this post](methods/03-many-tenants.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Daniel A. Rankin, [*A model of the cost of software development for the Apollo spacecraft computer*](https://dspace.mit.edu/handle/1721.1/14107), M.S. thesis, MIT, 1972, pp. 37 and 69.
- Software anomaly reports (MIT/IL forms; LNY-44 filed by R. Force and LNY-81 by J. Garman, both NASA) [LNY-44](https://www.ibiblio.org/apollo/Documents/LNY-44.pdf), [LNY-66](https://www.ibiblio.org/apollo/Documents/LNY-66.pdf), [LNY-81](https://www.ibiblio.org/apollo/Documents/LNY-81.pdf) (1969); R. Norton, TRW, ["Erasable Memory Conflicts in Luminary 163"](https://www.ibiblio.org/apollo/Documents/norton_700523_lum163_emem_conflicts.pdf) (23 May 1970).
- MIT Draper Laboratory, [R-700 Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), Table 2-I.

- Luminary 099 and Comanche 055 source, Virtual AGC transcriptions (commit b2608ca): `ERASABLE_ASSIGNMENTS.agc` and the rest of each program. Assembled listings: [Luminary 099](https://www.ibiblio.org/apollo/listings/Luminary099/ERASABLE_ASSIGNMENTS.agc.html), [Comanche 055](https://www.ibiblio.org/apollo/listings/Comanche055/ERASABLE_ASSIGNMENTS.agc.html).
- [Virtual AGC project](https://www.ibiblio.org/apollo/).
- This repo: `tools/erasable_map.py` (addresses, the listing check, tenants), `memory/summary.json`, `tools/memory_chart.py`.
- Companion posts: [The Fourth Astronaut](06-the-fourth-astronaut.md), [A Computer Inside the Computer](09-computer-inside.md), [Every Bit Had a Price](15-every-bit-had-a-price.md), [Math Against the Clock](16-math-against-the-clock.md), [Program Alarm](04-program-alarm.md), [The People in the Code](10-the-people-in-the-code.md).
