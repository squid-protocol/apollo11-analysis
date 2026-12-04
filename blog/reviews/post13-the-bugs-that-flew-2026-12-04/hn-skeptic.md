# HN AI-skeptic review: "Would today's tools have caught them?" (commit 26d78e0)

Persona: a static-analysis veteran (Coverity, clang-tidy, Infer, model checkers) hunting overclaims on HN. I re-ran `tools/modern_checks.py` on Virtual AGC b2608ca, and the flags and score files match the committed ones byte for byte. The study is careful; the post claims more than it shows.

## Attacks

**1. Strawman.** C1 and C2 match text patterns. C3 checks for overlapping memory but cannot tell which programs run at the same time. None of the three follows control flow, data flow or timing. The methods page admits this; the post's heading and close do not. The post itself calls the 21 missed faults logic and timing faults. Those are what model checkers, abstract interpreters and timing analysis are built for, and none of them was tried. All 0 of 21 shows is that three pattern checks, written for four known bugs, found nothing else.

**2. The 1,416 figure is inflated.** C3 contributes 1,332 flags, and each one is a pair of names. The pairs involve 786 names and 752 cells, and they form **87 connected clusters**. In **236** pairs, one name is defined directly from the other (`TRAPEDQ = TRAPEDP +1`, an element of its own 6-word array), and 156 of those are plain renames. A team would suppress those on day one. Five of the 6 C2a flags come from the checker's scheduler list leaving out `FIXDELAY`, so they are checker bugs. A fair count is about 87 memory clusters plus about 80 C1 and C2 flags.

**3. The 58 of 65 "harmless" sample.** The sample was capped at 20 flags per check and then pooled without weights. C3 makes up 94% of the unconfirmed flags but only 20 of the 65 sampled. Within C3 the counts and 95% exact intervals are:

- harmless 14/20 (46-88%)
- undecided 6/20 (12-54%)
- real 0/20 (upper bound 17%)

That upper bound means up to about 210 real hazards among the 1,269 unconfirmed C3 flags cannot be ruled out. Weighted to the population, about 72% of flags are harmless, not 89%, and about 380 are undecided. One unblinded reader, the author.

**4. The amendment is disclosed but one-sided.** It is dated and keeps the registered numbers. It strikes all 9 held-out "catches" as coincidences. It also adds a designed-for catch, C2b `-2CADR ZOOM`, which the registered rule scored 0 of 2. The post's table shows "the same 2" for the cancel/restart check. Its registered score is 1 of 2, and the post never says the other came from reading the results after the run.

**5. "In Apollo 12's program those flags are gone."** This holds for ZOOM. For the memory check, 18 of the 35 designed-for C3 flags stay in Apollo 12's program (LNY-66: 8 of 20; LNY-74: 10 of 15). Only the defining pairs go.

**6. Timing.** The registration was committed at 15:00:50. The 552-line checker, both runs, 65 line-cited verdicts and the amendment were committed at 15:13:28. Git proves the order of the commits, not that the checker did not exist when the registration was written.

## Code spot-check (flags-Luminary099.json)

- C1 `ATOPOTH = ATOPCSM` (TAGS 336): correct. ATOPCSM is `STQ RTB` code at INTEGRATION_INITIALIZATION 341.
- C1 `NORRGMON = DAPT4S` (T4RUPT 1363): correct. The alias chain resolves through DAPT4S to the code label GPMATRIX (1335).
- C3 `TRAPEDP / TRAPEDQ` (ERASABLE 1735-1736): this flag meets the rule as written but is not a real conflict. TRAPEDQ is an element of TRAPEDP's array, and both are written in the same two files.

**A bug that changes the counts:** `modern_checks.py:360` uses `any(x != y for x in fa for y in fb)`. Names written by the *same* two files count as "two owners". 159 flags share a writer file. Requiring disjoint writer sets leaves 1,173. Smaller issues:

- EQUALS aliases default to one word unless a comment gives a size, under-counting some overlaps.
- The missing FIXDELAY inflates the C2a and C2b counts.

## The top HN comment

> "Three regex checks, two of them designed around the bug they already knew about, and the conclusion is that 'modern tooling' wouldn't have helped. 1,332 of the 1,416 'flags' are name pairs from one overlap rule, about 236 of them an array element paired with its own base. The 89%-harmless figure pools a stratified sample in which 94% of the flags got 20 of 65 slots. No abstract interpretation, no model checker, no timing analysis, and the 21 misses are exactly the class those tools target. And the 'pre-registered' checker landed 13 minutes after the registration, with 65 hand verdicts. Nice archaeology, unsupported headline."

## Changes that defuse it

1. Retitle the section "Would three simple checks have caught them?". Scope the conclusion to those three checks, and add one sentence saying that model checking and timing analysis were not tried.
2. Lead with "87 memory-overlap clusters (1,332 name pairs, about 236 of them an array element paired with its own base)", not with 1,416.
3. Give the sample per check: "of 20 memory flags read, 14 harmless, 6 undecided, none real; a few hundred real ones are not ruled out."
4. Mark the ZOOM restart-table catch as "found on reading after the run". Narrow "flags are gone" to the ZOOM alias and the defining memory pairs.
5. In Amendment 2, fix the owner test and add FIXDELAY, both labelled as changes made after registration, and report the counts before and after.
