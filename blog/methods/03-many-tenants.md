---
title: "How we measured: Travel tips! How to visit the Moon when your memory budget says no!"
subtitle: "Methods for post 3: the memory map, how tenants are counted, and the checks"
---

> **Draft.** Methods for [Travel tips! How to visit the Moon when your memory budget says no!](../08-many-tenants.md). Series-wide rules are on [How we measured](index.md). Line numbers are lines of ERASABLE_ASSIGNMENTS.agc unless another file is named.

## Where the numbers come from

Every number in the post comes from `tools/erasable_map.py`, which writes `memory/summary.json`. It reads Luminary 099 and Comanche 055 at Virtual AGC commit b2608ca, works out the address of every name in working (erasable) memory the way the assembler does, and takes each routine's span from the GitGalaxy scans in `later_missions/`. A *tenant* of a word is a name at that address used by code in a different place.

**Address check.** The script compares every address with Virtual AGC's assembled listing of ERASABLE_ASSIGNMENTS.agc (`https://www.ibiblio.org/apollo/listings/<program>/ERASABLE_ASSIGNMENTS.agc.html`). 1,464 addresses compared in Luminary 099 and 1,475 in Comanche 055; none differ.

## At a glance

| | Luminary 099 (LM) | Comanche 055 (CM) |
|---|---|---|
| Working memory | 2,048 words | 2,048 words |
| Names (a name can span several words; constants excluded) | 1,520 | 1,550 |
| Words used by name | 1,737 | 1,694 |
| Words shared by two or more tenants, of used words | 623 (35.9%) | 722 (42.6%) |
| Same, of all 2,048 words | 30% | 35% |
| Mean tenants per used word | 1.61 | 1.65 |
| Most tenants in one word | 5 (5 words) | 5 (17 words) |
| Words with 3 or more tenants | 348 | 283 |

## Tenants per used word, by bank

| Bank | E0 | E1 | E2 | E3 | E4 | E5 | E6 | E7 |
|---|---|---|---|---|---|---|---|---|
| LM | 1.08 | 1.00 | 1.05 | 1.03 | 1.93 | 2.21 | 1.20 | 2.70 |
| CM | 1.32 | 1.00 | 1.27 | 1.03 | 1.23 | 2.18 | 2.13 | 2.37 |

E1 also holds the restart phase tables (PHASE1-6 and -PHASE1-6, from line 478), SINCDU/COSCDU and DSPCOUNT.

## Where the tenant count is wrong

- **Too high** where the same data has two names joined by `EQUALS` rather than `=` and the two names are used in different files (for example `R(CSM) EQUALS R-OTHER`). The overcount is at most about one point: the 20 (LM) and 35 (CM) shared words whose tenants all come from one section.
- **Too low** where two variables are used in the same source file (they merge into one tenant), and in run-time areas reached by position rather than by name: the VAC areas, the core sets, and the push-down list inside each VAC area. The undercount is not measured.

**Section check** (consistency, not validation): for 96.8% (LM) and 95.2% (CM) of shared words, the tenants come from different sections of the program.

## Permanent words that are shared

Names marked PRM are meant to keep their value. In the command module 1 of 99 PRM names sits on a shared word (THETAD). In the lunar module 26 of 77 do. We read all 26 by hand:

- 3 are our error: R-OTHER/R(CSM), V-OTHER/V(CSM) and MODECADR/OPTCADR are one datum under two names.
- 23 are real planned overlays: 4 are the throttle over the rendezvous section, and 19 are the landing-display storage in "OVERLAY NUMBER 4 IN EBANK 7" (line 2502), overlaid by overlays 0-3 and 5.

`/AFC/` is two words, B(2), starting at NORMEX, which is B(1)PRM (line 2178).

## The two crowded words in the post

- **E5,1610 (CM):** W (P20-P25, measurement incorporation, integration); DVLOS, DELTAR and TINTSOI (P34-P35, P38-P39, nouns); IT (the TPI search); STARSAV1 (line 2502, P51-P53); UP1 (P32-P33).
- **E7,1702 (LM):** UT and VGTIG (P40-P47), RLMSRCH (P20-P25), MX and E2, P21BASER (P21), TRAKLATV (B(1)PRM, line 2589).

## Code that keeps tenants apart

- TESTXACT ([EXTENDED_VERBS.agc, lines 129-134](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/EXTENDED_VERBS.agc#L129-L134)).
- CHKPOOH, called at EXTENDED_VERBS.agc lines 836, 1011, 1089 and 1232.
- P63 clears P25FLAG and RNDVZFLG ([THE_LUNAR_LANDING.agc, lines 78-79](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/THE_LUNAR_LANDING.agc#L78-L79)).
- The ascent clears RENDWFLG, the flag that says the W matrix is valid ([ASCENT_GUIDANCE.agc, line 58](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/ASCENT_GUIDANCE.agc#L58)).
- On the surface, P57 writes TLAND: "JAM ALIGN TIME IN TLAND FOR OPTION 4" ([P51-P53.agc, line 265](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/P51-P53.agc#L265)).

## Left out of the map

Names with no listed address (constants, end markers), I/O channel names and flag-bit numbers.

## Generated pieces

- `memory/index.html` and `memory/data.js` (`tools/erasable_map.py`)
- `img/08-tenants.svg` (`tools/memory_chart.py`)
