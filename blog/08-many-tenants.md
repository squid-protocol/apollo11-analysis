---
title: "Two Thousand Words, Many Tenants"
subtitle: "Apollo 11's computers had 2,048 words of working memory. The programmers made it go round by letting jobs take turns in the same words, planned on paper and written into the source. A map of who lived where, and what it teaches about designing for scarcity"
---

<!--
Title: the post list called this "Two Kilobytes, Many Tenants"; 2,048 sixteen-bit words is 4 KB, so the title says words.
DRAFT SHELL for gitgalaxy.io (blog article 08). Planning copy, kept in the repo.
Owner brief (2026-12-03): build a draft for idea 1 of the post list ("Two Kilobytes, Many Tenants": sharing a tiny
working memory; interactive = a memory map of who owns each cell).
Every number comes from tools/erasable_map.py (memory/summary.json), run on Luminary 099 and Comanche 055 from
Virtual AGC (commit b2608ca), with routine spans from the GitGalaxy scans in later_missions/.
Address check: tools/erasable_map.py <sym> memory <listing dir> compares every address with Virtual AGC's assembled
(yaYUL) listing, saved from https://www.ibiblio.org/apollo/listings/<prog>/ERASABLE_ASSIGNMENTS.agc.html: 0 mismatches.
Generated pieces: memory/index.html + memory/data.js (tools/erasable_map.py); img/08-tenants.svg (tools/memory_chart.py).
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
Line numbers are lines of the Virtual AGC transcription files (ERASABLE_ASSIGNMENTS.agc unless named).
-->

> **Draft.** The numbers come from reading the memory-assignment file of both Apollo 11 programs, checking every address against Virtual AGC's assembled listing, and finding every line of code that uses each name. "Tenant" is our estimate, not the programmers' word; section 7 says how good it is.

## One word, three jobs

In the lunar module's computer, read/write memory word E5,1400 had three names.

To the rendezvous navigation code it was the first word of `W`, a 162-word matrix that tracks how uncertain the computer is about where the other spacecraft is. To the landing program, P63, it was `TLAND`, the planned time of landing:

```
TLAND		EQUALS	W		# I(2)	NOMINAL TIME OF LANDING
```

(Luminary 099, `ERASABLE_ASSIGNMENTS.agc`, line 1359.) And to the ground test programs that check the inertial platform it was `AZIMUTH`, in a section headed "SYSTEM TEST ERASABLES. CAN OVERLAY W MATRIX." (line 1595).

Three jobs, one word, no conflict, because the three never needed it at the same time. You don't run a rendezvous while you land, and you don't run factory tests in lunar orbit. The programmers knew that and wrote it down. This post is about how much of Apollo 11's working memory was shared this way, how they kept it safe, and why the same idea still matters.

### At a glance

| | Lunar module (Luminary 099) | Command module (Comanche 055) |
|---|---|---|
| Read/write words | 2,048 | 2,048 |
| Names given to them | 1,520 | 1,550 |
| Words some code uses by name | 1,737 | 1,694 |
| ... of which shared by 2 or more jobs ("tenants") | **623 (36%)** | **722 (43%)** |
| Average tenants per used word | 1.61 | 1.65 |
| Most tenants in one word | 5 (5 words) | 5 (17 words) |
| Our addresses vs Virtual AGC's assembled listing | 1,464 compared, 0 differ | 1,475 compared, 0 differ |

![How many jobs took turns in each word of read/write memory](img/08-tenants.svg)

## 1. A very small house

The Apollo Guidance Computer had two kinds of memory. Its programs lived in 36,864 words of *fixed* memory, wires woven through magnetic cores, which could not change in flight. Everything that did change (where the spacecraft was, how fast it was going, which program was running, what the astronauts had typed) lived in 2,048 words of *erasable* memory. A word was 15 bits plus a parity bit. In today's terms that is about 4 kilobytes (2,048 sixteen-bit words) for all the working data of a spacecraft that navigated to the Moon and landed on it.

(Figures: MIT's [R-700, Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), Table 2-I.)

The erasable memory came in eight banks of 256 words, E0 to E7. Banks E0 to E2 could always be reached; E3 to E7 were "switched": the code had to select the bank before touching it, a little like having to walk to another floor.

There was nowhere near enough room to give every variable its own word for the whole flight. The lunar module program names 1,520 things in erasable memory, many of them several words long. So the programmers did what anyone does in a small flat: they made rooms do double duty.

## 2. The house rules

The memory-assignment file opens with a page of conventions. Two lines carry the whole system. The first separates two kinds of second name:

```
#	EQUALS	OFTEN IMPLIES THE SHARING OF REGISTERS (DIFFERENT NAMES
#		AND DIFFERENT DATA).  EXAMPLE.
...
#	=	MEANS THAT MULTIPLE NAMES HAVE BEEN GIVEN TO THE SAME DATA.
#		(THIS IS LOGICAL EQUIVALENCE, NOT SHARING)  EXAMPLE.
```

(lines 57-63). So `TLAND EQUALS W` is a tenancy agreement, not a nickname.

The second is a label on each variable saying whether it may be shared at all:

```
#			PRM	MEANS THAT THE REGISTER IS PERMANENT,  IE. IT
#				IS USED DURING THE ENTIRE MISSION FOR ONE
#				PURPOSE AND CANNOT BE SHARED.
#			TMP	MEANS THAT THE REGISTER IS USED TEMPORARILY OR
#				IS A SCRATCH REGISTER FOR THE ROUTINE TO WHICH
#				IT IS ASSIGNED. ...                           THUS
#				IT MAY BE SHARED WITHANY OTHER ROUTINE WHICH
#				IS NOT ACTIVE IN PARALLEL.
```

(lines 82-92). The last line is the entire safety rule: share only with code that never runs at the same time. Everything else in the file is bookkeeping that makes the rule checkable. The lunar module file tags 77 names PRM and 152 TMP; the command module file, 99 and 356.

Under the conventions come the sections, each a small agreement with its terms written in the heading: "KALCMANU STORAGE. CAN OVERLAY GSAV." (Luminary 099, `ERASABLE_ASSIGNMENTS.agc`, line 1147). "CONIC INTEGRATION STORAGE. -MAY NOT SHARE WITH SERVICER-" (Comanche 055, line 2365). "R31(V83) STORAGE. -SHARES WITH INTEGRATION STORAGE-" (Luminary 099, `ERASABLE_ASSIGNMENTS.agc`, line 1092).

## 3. Who lives where

To draw the map we did what the assembler did: read the file, worked out the address of every name, and checked our answers against Virtual AGC's assembled listing. Every address the listing prints agrees with ours, 1,464 in the lunar module and 1,475 in the command module. Then we found every line of code in the rest of the program that uses each name.

A word's *tenants* are the groups of names on it that are used by different code. If one source file uses two names, or the programmers declared them the same data with `=`, we count them as one tenant; names that no file uses together count as separate tenants. Word E5,1400 in the lunar module has three: `W` (used in rendezvous navigation), `TLAND` (landing and alignment), `AZIMUTH` (system tests).

By that measure **36%** of the used words in the lunar module, and **43%** in the command module, were shared by two or more jobs. About one used word in five or six had three or more tenants (348 in the lunar module, 283 in the command module).

The lab's own estimate was higher. Rankin's 1972 thesis on the Apollo software says "Each eraseable location is used for an average of 6 to 7 different variables during the course of exercising all of the programs in the assembly. This is possible since many of the programs are specific to certain mission phases" ([Rankin](https://dspace.mit.edu/handle/1721.1/14107), p. 37). He gives no method. Our count is lower because it is stricter: we count only names the source gives a word, grouped into tenants, and leave out the VAC areas, core sets and push-down list that every job borrows in turn, which are where a single word sees the most different variables.

## 4. Two kinds of sharing

The map is not evenly shaded, and the pattern shows two different ideas at work.

**Lent at run time.** Bank E1 is almost white: 78 of its 256 words are used by name, each by one tenant. That is because E1 holds the five VAC areas, 44-word work spaces that the Executive, the computer's job scheduler, hands out to jobs while it runs, together with the core sets in bank E0. Nobody names a VAC area word; a job just gets one. This is the sharing that ran out during the Apollo 11 landing: when too many jobs asked at once, there was no free area left, and the computer raised the 1201 and 1202 alarms. Post 03 shows that at work.

**Planned on paper.** Banks E4, E5 and E7 are the dark ones: on average 1.9 to 2.7 tenants per used word in the lunar module. These are the overlays: whole sections laid on top of each other because the programmers had worked out that their owners never run at once. The headings say so: "******* OVERLAY NUMBER 1 IN EBANK 5 *******" (line 1353), with overlays 0 to 3 stacked on the same 256 words of bank E5.

| Bank | Lunar module: mean tenants per used word | Command module |
|---|---|---|
| E0 (special registers, core sets) | 1.08 | 1.32 |
| E1 (VAC areas) | 1.00 | 1.00 |
| E2 (holds the state vectors) | 1.05 | 1.27 |
| E3 | 1.03 | 1.03 |
| E4 | 1.93 | 1.23 |
| E5 (overlays 0-3, or 0-4) | 2.21 | 2.18 |
| E6 | 1.20 | 2.13 |
| E7 | 2.70 | 2.37 |

The two ideas fail differently. Lending is checked by the machine: if nothing is free, the computer says so, loudly, with an alarm and a restart. Planning is checked by people: if two tenants ever did run at once, nothing would sound. One would quietly overwrite the other. That is why the planned half carries so much writing.

That is not hypothetical. MIT's own software anomaly reports <!-- OWNER (fact-check 2026-12-03): "MIT's own" is loose: LNY-44 was filed by NASA staff (Robert Force, MSC/FCSD) on an MIT/IL form, LNY-81 by Garman (NASA). --> record overlay clashes caught in simulation before flight. In March 1969, rendezvous runs on the lunar module simulator hit "An erasable conflict between R65 and MIDTOAVE", with the symptom "1201 Alarm, possibly followed by other anomalous behavior"; the fix was "Unshare R65 and MIDTOAVE erasables" ([LNY-44](https://www.ibiblio.org/apollo/Documents/LNY-44.pdf)). In May 1969: "Indeterminate Program behavior occurs when R04 or R77 is run simultaneously with P25", cause "Erasable overlay" ([LNY-66](https://www.ibiblio.org/apollo/Documents/LNY-66.pdf)). In June 1969 Jack Garman, of the 1202 call in post 04, logged one from an ascent simulation: "Sharing of erasables between the radar reposition task ... and Noun 73" ([LNY-81](https://www.ibiblio.org/apollo/Documents/LNY-81.pdf)). <!-- OWNER (fact-check 2026-12-03): LNY-81 was raised against LUMINARY rev. 99 itself ("Mission effect: None"; "Work around in LUMINARY 1A. Fix in LUMINARY 1B."), so Apollo 11 flew with this known conflict and a crew workaround. Worth saying? --> We found none reported in flight. Rankin, who studied the lab's process in 1972, put the cost plainly: "It is a major task to assure that no unforeseen conflicts arise from such intensive usage. Even minor changes in coding dictate comprehensive retesting." (p. 69)

## 5. Five tenants in one word

The busiest words show how far the planning went. In the command module, word E5,1610 had five tenants, each from a different part of the flight:

| Tenant | Name on this word | Used by |
|---|---|---|
| Rendezvous navigation matrix | `W` (word 137 of 162) | P20-P25, measurement incorporation, orbital integration |
| Terminal-phase targeting display | `DVLOS`, also `DELTAR`, `TINTSOI` | P34-P35, P38-P39, the noun tables |
| Rendezvous search | `IT` | TPI search |
| Star-sighting restart save | `STARSAV1`, "RESTART STAR SAVE." | P51-P53 alignment |
| Coelliptic rendezvous | `UP1` | P32-P33 |

In the lunar module, word E7,1702 was the thrust direction for an engine burn (`UT`, P40-P47), a position vector in the rendezvous radar search (`RLMSRCH`, P20-P25), part of the ground-tracking program (`P21BASER`, P21), a value used when setting up the abort guidance computer and orbit integration (`E2`), and a landing display flag (`TRAKLATV`).

Read those lists the way the programmers did: could any two of these ever be running at the same moment? The answer had to be no, every time, for every word, and every new routine had to fit the plan.

## 6. People in the margins

The assignment file is a technical document, and also a record of people negotiating with each other over a few words of space. The comments are careful, and sometimes openly unsure:

- "THESE PROBABLY CAN SHARE MID-COURSE VARIABLES." (line 1071)
- "(POSSIBLY RINIT & VINIT CAN OVERLAY DELVEET1 & 2 ABOVE)" (line 1249)
- "CAN OVERLAY GSAV WITH CARE, USED DURING POWERED DESCENT ONLY." (line 1157)
- "E  EQUALS DAPTREG6  # TIME SHARE WITH VERROR" (line 1907)
- "AM ... THIS WAS ONCE IN E5 OVERLAYING OGC" (line 1973): a variable that moved house, and a note so the next person knows.
- In the orbit-math code itself, far from the assignments: "DO NOT DISTURB THE ORDER OF THESE CDS, OVERLAYS HAVE BEEN MADE." (`CONIC_SUBROUTINES.agc`, line 1078 in Luminary 099, line 1083 in Comanche 055). A "CD" was a punched card, one line of source.

Even "permanent" turned out to be negotiable. The lunar module section headed "P32-P35, P72-P75 STORAGE. -PERMANENT-" (line 2176) holds return addresses tagged PRM. Thirteen lines later, the throttle code moves in on top of them:

```
/AFC/		EQUALS	NORMEX		# B(2)TMP THROTTLE
```

(line 2189). Rendezvous programs and powered descent never run together, so "permanent" here meant permanent *for that phase of the flight*. The tags were a tool for reasoning, used by people who knew when to bend them.

The file treats the two as never overlapping, and the flight bore that out. But the arrangement was fragile: in May 1970 a TRW review of a later program revision (Luminary 163) found that a pad-loaded constant, `TOOFEW`, had come to share this same word (E7,1464) with the throttle's `/AFC/`, making one alarm unreliable, and reported "several erasable memory conflicts which prejudice the operational capability of the program" ([Norton, TRW](https://www.ibiblio.org/apollo/Documents/norton_700523_lum163_emem_conflicts.pdf)).

## 7. Try it

Pick any word to see its tenants, the source line that put each one there, and the code that uses it. Switch between the two computers, or search for a name.

<iframe src="../memory/index.html#Comanche055/E5,1610" title="Apollo 11 memory map" width="100%" height="1150" style="border:0"></iframe>

<!-- EDITOR: the iframe needs ../memory/ deployed next to the article on gitgalaxy.io. Hash links: #Program/NAME or #Program/E5,1610 (or a 4-digit octal address for banks E0-E2). -->

## 8. Can we trust the numbers?

**Addresses: yes.** We worked out every address ourselves and compared all 1,464 (lunar module) and 1,475 (command module) that the assembled listing prints. None differ. The names the listing prints no address for (constants, end markers) are left off the map, and so are I/O channel names (`CHAN14`, `DSALMOUT`, ...) and flag-bit numbers (`FREEFLAG = 012D`), which share their numbers with low memory addresses but are not memory.

**Tenants: an estimate, wrong in both directions.**

- *Too high* when the same data has two names joined with `EQUALS` rather than `=`, used in different files. `R(CSM) EQUALS R-OTHER` in the lunar module is one such pair: both are the command module's position, and we count two tenants.
- *Too low* when two different variables happen to be used in the same file: we merge them into one tenant.
- *Too low* in the areas lent out at run time (VAC areas, core sets, the push-down list), which code reaches by position rather than by name.

Two checks:

- **The programmers' own "do not share" tags.** In the command module, only 1 of the 99 names tagged PRM ("cannot be shared") lands on a word we count as shared. In the lunar module, 26 of 77 do, and we read all 26. Three are our error: two names for one piece of data (`R-OTHER` and `R(CSM)`, `V-OTHER` and `V(CSM)`) or one record (`MODECADR` and `OPTCADR`). The other 23 are real overlays, planned in the file: four are the throttle on top of the rendezvous section (section 6), and nineteen are the landing-display storage, which sits in "OVERLAY NUMBER 3 IN EBANK 7" with the rendezvous and burn storage of overlays 0 to 2 laid over it. The file tracks that clash by name: "CANNOT SHARE WITH L.A.D." (line 2405, L.A.D. = landing analog displays). So in the lunar module "permanent" meant permanent within its overlay.
- **The file's own sections.** For a word to be a planned overlay, its tenants should come from different sections of the assignment file. They do for 96.8% of the lunar module's shared words and 95.2% of the command module's. The rest (20 and 35 words) are the likeliest places where we split one tenant in two, so the true shares could be up to about one point lower.

**Sources.** Both programs come from Virtual AGC's transcriptions of the original printouts. Luminary 099's printout is stamped 14 July 1969, two days before launch.

## 9. What it teaches

**Scarcity forces you to know your program's timeline.** You can only share a word between two jobs if you know they never run together. The Apollo programmers could answer that for every word because the mission was a fixed sequence of phases (launch, coast, burns, landing, rendezvous), each with its own programs. The memory plan is that timeline, written in addresses.

**Write down the contract next to the thing it protects.** PRM, TMP, "MAY NOT SHARE WITH SERVICER", "DO NOT DISTURB THE ORDER": the rules that kept the overlays safe sit right beside the names, in the one file everyone had to edit. Nobody had to find a separate design document to learn who else lived in a word.

**Let the machine check what it can, and say plainly what it can't.** The run-time half of the sharing was checked by the computer itself, with alarms. The planned half could not be, so it was checked by review and recorded in comments. Today's tools fill some of that gap: memory arenas freed per phase, `union` types, linkers that lay out overlays, and type systems that track ownership. The question they answer is the same one in the comments: who else is using this, and when?

## Glossary

- **Erasable memory:** the AGC's read/write memory, 2,048 words. Today we'd say RAM.
- **Fixed memory:** the AGC's program memory, woven core rope; could not change in flight.
- **Word:** one memory location, 15 bits plus parity.
- **Bank (E0-E7):** a block of 256 erasable words. E3-E7 had to be selected before use.
- **Overlay:** a section of variables placed on the same words as another section whose owners never run at the same time.
- **Tenant:** our term: a group of names on one word that are used by the same code, separate from names used by other code.
- **VAC area, core set:** work spaces the Executive lends to jobs while they run (post 03).
- **PRM / TMP:** the programmers' tags: permanent (never shared) or temporary (may be shared with anything not running at the same time).

## Before publishing

- [x] Memory sizes cited: MIT R-700 Vol. III, Table 2-I, p. 27.
- [x] Overlay clashes: several caught in test (LNY-44, -66, -74, -81; Norton/TRW on Luminary 163), none found in flight; written into sections 4 and 6. Titles-only leads not read: LNY-20 "V85 Erasable Conflict", L-1D-08.
- [ ] Section 5 (the five E5,1610 tenants never active together): confirm against a program-phase table. Section 6 now says "the file treats them as never overlapping" and cites the Luminary 163 clash in that word.
- [x] Rankin's "6 to 7 different variables" per erasable location confirmed (thesis pp. 37 and 69) and quoted in section 3, with the difference from our measure explained.
- [ ] Reader test: can someone who has not read posts 01-07 follow sections 1-4?

## Sources

- Daniel A. Rankin, [*A model of the cost of software development for the Apollo spacecraft computer*](https://dspace.mit.edu/handle/1721.1/14107), M.S. thesis, MIT, 1972, pp. 37 and 69.
- MIT/IL software anomaly reports [LNY-44](https://www.ibiblio.org/apollo/Documents/LNY-44.pdf), [LNY-66](https://www.ibiblio.org/apollo/Documents/LNY-66.pdf), [LNY-81](https://www.ibiblio.org/apollo/Documents/LNY-81.pdf) (1969); R. Norton, TRW, ["Erasable Memory Conflicts in Luminary 163"](https://www.ibiblio.org/apollo/Documents/norton_700523_lum163_emem_conflicts.pdf) (23 May 1970).
- MIT Draper Laboratory, [R-700 Vol. III](https://ibiblio.org/apollo/Documents/R-700-Volume-3-2nd-copy.pdf), Table 2-I.

- Luminary 099 and Comanche 055 source, Virtual AGC transcriptions (commit b2608ca): `ERASABLE_ASSIGNMENTS.agc` and the rest of each program. Assembled listings: [Luminary 099](https://www.ibiblio.org/apollo/listings/Luminary099/ERASABLE_ASSIGNMENTS.agc.html), [Comanche 055](https://www.ibiblio.org/apollo/listings/Comanche055/ERASABLE_ASSIGNMENTS.agc.html).
- [Virtual AGC project](https://www.ibiblio.org/apollo/).
- This repo: `tools/erasable_map.py` (addresses, the listing check, tenants), `memory/summary.json`, `tools/memory_chart.py`.
- Earlier posts: [03 Math in Slices](03-math-in-slices.md) (the Executive, VAC areas, 1201/1202).
