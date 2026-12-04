# Would today's checks have caught Apollo 11's flown bugs? (registration)

Registered 2026-12-04, before any checker was written or run. Changes after this point go in a dated amendment
below, never in place.

## Question

MIT's memos record faults in the program Apollo 11's lunar module flew (Luminary 099 rev. 1) that were fixed by
Apollo 12 (Luminary 116). Modern teams catch whole classes of fault with build-time checks that cost nothing at run
time, so they would fit on the 1969 hardware unchanged. For three such checks: how many of the known flown faults
would each have flagged, and how many other flags would the team have had to read?

## Answer key (fixed now)

The 25 rows of `research/fixes-after-apollo11/catalogue-099-116.md`, section "Faults in the flown Apollo 11 program,
confirmed in code", with their Luminary 099 line ranges as written there. Two rows are not coding faults (row 19,
the P64 deadband, a design choice; row 18, P68 jets, a missing mode setting): scores are given with and without them.

## Source

Virtual AGC commit b2608ca, `Luminary099/*.agc`; the same checks also run on `Luminary116/*.agc` as a control.
Erasable addresses come from `tools/erasable_map.py`'s resolver (0 mismatches against yaYUL's listing for 099).

## The checks (fixed now)

- **C1, code aliases.** Flag every `NAME = OTHER` or `NAME EQUALS OTHER` outside the erasable and constant
  definitions, where OTHER is a label of executable code. One name for two entry points is what modern linters flag.
- **C2, tasks that are never scheduled.** Collect the names handed to the scheduler: the CADR/2CADR operand after
  `TC WAITLIST`, `TC TWIDDLE`, `TC LONGCALL`, `TC FINDVAC`, `TC NOVAC`, `TC SPVAC`, and `CA`/`CAF` + `TC JOBWAKE`-style
  calls only if they name a CADR. (a) Flag each `KILLTASK` whose target, after alias resolution, is not the address of
  a scheduled name. (b) Flag each restart-table entry (`2CADR`/`-2CADR` in RESTART_TABLES.agc) whose target, after
  alias resolution, is not the address of a scheduled name. Reported separately.
- **C3, shared memory written by two owners.** For every pair of erasable names whose cells overlap, flag the pair
  if each name is written (TS, XCH, DXCH, LXCH, INCR, ADS, DAS, AUG, DIM; interpretive STORE, STODL,
  STOVL, STCALL, STQ, SSP) by code in a different source file from the other. A write is a line whose store
  operand is the name, with or without `+n`.
- **Not attempted:** number scaling and overflow (the scale factors live only in comments) and program-mode guards.

## Bias, stated now

C1 and C2 were designed knowing LNY-63/64 (`ZOOM = P40ZOOMA`); C3 was designed knowing LNY-66 and LNY-74. Catching
those four shows only that the check is built right. The fair test is the other 21 rows, and the cost is the number
of flags outside the key.

## Scoring (fixed now)

- A key row is caught when a flag's line falls within its 099 range +-2 lines, or for C3 when either flagged name is
  defined or written within that range.
- Every flag outside the key is "unconfirmed". Read a random sample of up to 20 per check (Python `random.Random(1969)`)
  and sort each into: real hazard, harmless by design (e.g. a documented overlay of programs that never run together),
  or can't tell. Report the counts.
- Control: run on Luminary 116. A caught fault whose flag disappears in 116 supports the catch; a flag that stays is
  reported.
- Report: per check, caught (designed-for / held-out), flags, sample sort. Every number in the write-up comes from
  the script's output file.
