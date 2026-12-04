# Amendment 2 (2026-12-04, after team review): recounts and a weighted sample

The registered run and its numbers (RESULTS.md, 7a253dc rules) stand unchanged. Review (blog/reviews/post13-the-bugs-
that-flew-2026-12-04/hn-skeptic.md and expert.md) found two checker gaps and a sampling weakness. This amendment
recounts with `tools/modern_checks_amend2.py` (output: amend2.json); every number below comes from that file or from
sample-sort.md.

## 1. FIXDELAY is a scheduler call (checker gap, corrected)

`TC FIXDELAY` + a delay word makes the running task wait and resume at the next label (P20-P25: `DESLOOP TC FIXDELAY /
DEC 50 / STDESIG ...`). The registration listed scheduler calls and omitted it. Counting its targets as scheduled,
C2a falls from 6 flags to 1 in Luminary 099: the `KILLTASK ZOOM` of LNY-63. Total flags: 1,416 -> 1,411.

## 2. "Two owners" read more strictly (reported, not adopted)

The registered test flags a pair when any file writing one name differs from any file writing the other, so two names
written by the same two files count. Requiring disjoint writer files cuts C3 from 1,332 to 1,173 (total 1,252). But it
also drops VEC1/VMOON, the defining pair of LNY-74: P51-P53 writes both names, and the clash is with LOCSAM in
LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES, which also writes VMOON. Dropping pairs where one name is defined from the
other (TRAPEDQ = TRAPEDP +1) fails the same way: VEC1 and VMOON are written in that form too, as are MIT's deliberate
overlays. Every noise rule we tried also removed a real fault. The write-up uses the registered owner test.

## 2b. A memory clash the check cannot see

LNY-81 (row 22), Jack Garman's report, is a memory-sharing fault: Noun 73's desired radar angles and the radar
designate/reposition routines use the same cells, `TANG`. C3 compares two names, and the crew's load goes through
PINBALL's indirect addressing (`ECADR TANG`, PINBALL_NOUN_TABLES 764-765), so the clash is invisible to it. The flag
the registered rule credited to row 22 (`MODEA`/`TANG`, MODEA EQUALS TANG) is not this clash. Amendment 1's sentence
"none of those faults is a memory overlap" is corrected: one is, and it was missed.

## 3. Flags vs questions

C3 flags name pairs. The 1,332 registered pairs fall into 87 connected groups of names; one engineer could settle a
group at a time. With FIXDELAY corrected, the flown program yields 1,411 flags that reduce to 166 questions
(C1 57 + C2a 1 + C2b 21 + 87 groups). The groups are uneven; the largest hold 88, 69 and 69 names.

## 4. The sample, per check and weighted

| check | unconfirmed flags | sampled | real hazard | harmless by design | can't tell |
|---|---|---|---|---|---|
| C1 | 53 | 20 | 0 | 20 | 0 |
| C2a | 5 | 5 | 0 | 5 | 0 |
| C2b | 21 | 20 | 1 | 19 | 0 |
| C3 | 1,269 | 20 | 0 | 14 | 6 |

The pooled "58 of 65 harmless" over-weights the small checks. Weighted by each check's unconfirmed flags, about 72%
are harmless by design (C3's 14/20 dominates; a 95% Wilson interval for that share is about 48-85%). With 0 real
hazards in 20 C3 draws, the exact upper 95% bound for C3's hazard rate is about 17%, so the sample cannot rule out
up to about 210 real clashes among the 1,269 C3 flags, nor confirm any. All 65 verdicts were made by one unblinded reader.

## 5. Credits restated

- C2b's flag on `-2CADR ZOOM` (RESTART_TABLES 174), the mechanism of LNY-64, was credited on reading (Amendment 1); the
  registered score for C2b is 0. The write-up says so.
- "Gone in Apollo 12" holds for the flags that pinpoint each designed-for fault (ZOOM alias, KILLTASK ZOOM, -2CADR ZOOM,
  LMPOS/RTST*, VEC1/VMOON), not for every flag credited to those rows.
- Methods correction: no push-down-list guesses occur in the write-form counts; the earlier methods sentence saying
  four did is withdrawn.
