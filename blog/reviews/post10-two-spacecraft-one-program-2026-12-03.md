# Post 10, "Two Spacecraft, One Program": three reviewer personas (2026-12-03)

Draft reviewed: `blog/11-two-spacecraft-one-program.md` at integrate-2026-12-03 ca4385b. Three independent reviews (none saw the others). Applied the same night; see the post's "Before publishing" list.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Finishes sections 1-2, gives up at "Two hairballs" or the first code block. Would share a shorter version: the opening, the stale "SEVEN SETS" comment, the turning-speed menu, code carried but unused. |
| Expert | Not yet. Every number and quote checked matches the repo and b2608ca, but three interpretive stories are contradicted by the source, and the 87-93% robustness claim compares different denominators. |
| Hacker News AI-skeptic | "The title says 'One Program'. The body says 51% of lines are shared." Respects the pinned quotes, side-by-sides and blind recount; hates the "Two X, one Y" formula, the recaps, and GitGalaxy as the subject of sentences. |

## Definite errors (expert; each verified against the source before fixing)

1. **"Idle in one" is false.** Comanche calls the same transform through other entries: `*SMNB*` (CSM_GEOMETRY:103, P20-P25:1642, P40-P47:1613/1742, S-BAND_ANTENNA_FOR_CM:73), `*NBSM*` (R31:108) and `TRG*NBSM` (IMU_CALIBRATION_AND_ALIGNMENT:1369, POWERED_FLIGHT_SUBROUTINES:173). Only the `CDU*SMNB`/`TRG*SMNB`/`CDU*NBSM` entries go unused in the CM.
2. **STCALL is not "two teams' habits".** Colossus 249 (Apollo 9 CM) has `STORE T / GOTO / BRNCHCTR` at the same spot (CONIC_SUBROUTINES:844-849); Comanche 045 (Apollo 10 CM) first has `STCALL` (776-779). Program-wide (non-comment lines): Colossus 249 206, Comanche 045 244, Comanche 055 245, Luminary 099 200. This was a rewrite inside the CM line.
3. **"SEVEN SETS OF ELEVEN REGISTERS" misread.** Both programs have 12 registers per set (`COREINC DEC 12`, EXECUTIVE CM:322, LM:323). The CM has seven sets (`NO.CORES DEC 6`); the LM has eight (`DEC 7`; ERASABLE_ASSIGNMENTS:395 "EIGHT SETS OF 12 REGISTERS EACH"). Sundance has the same comment with `DEC 6`. So "eleven" is stale in both, inherited from the common past.
4. **87-93% is not like-for-like with 81%.** 81% = identical / union. Recount on union: 79.3-85.2% across six rules (analyse.out). "Every rule we tried" = two routine rules. "Original assembler" is wrong: yaYUL is Virtual AGC's reimplementation, and it checked word counts, not links.
5. **"Checked against hand readings of every file"**: graded on the older mirror (own EDITOR note), so false for this data.

## Imprecise (expert)

- Link-length ratio for the maps shown (Figures 3-4, name-blind) is 0.35/0.347; 0.25 is the name-matched maps, not shown. The shuffle null is weak, because the matcher pairs by call structure.
- Of the 470 name-blind pairs with different names, 382 are "structural guess (no layer agrees)".
- "restarts, 98%" is RESTARTS_ROUTINE only; FRESH_START_AND_RESTART and RESTART_TABLES are much lower.
- Pinball "the same program": true for the main file; the noun tables differ more.
- Four of the nine renamed-file pairs pair by role, not code.
- "Comments carried as the specification" is a conjecture, and the 90% counts ties.
- "two identical computers": the LM also carried the AGS.
- ENEMA 78 vs 3 lines is a routine-boundary artifact.

## Omissions (expert)

- Why they share code: the family tree (Colossus then Comanche; Sundance then Luminary; common system layer).
- A baseline for 81% (identical links between two releases of the same line).
- Selection effect: same-name links only; renamed routines and `EQUALS` aliases fall out.

## Reading experience (general reader)

- Define "routine" and "link" in plain words where they first appear.
- "How alike? Two numbers, two questions" is the wall; cut it to a few sentences.
- Hairballs: one picture, two plain sentences.
- Code blocks: keep few, with plain readings.
- Pull up the human details; collapse the renamed-files list; the 1,500 px viewer is a long phone scroll.

## Voice (HN)

- "Two X, one Y" formula four times; 3 rhetorical openers; "So:" and "In plain words:" recaps; kickers ("Same specification, rewritten underneath.", "idle in one"); "History agrees."; "Every difference traces to a real difference in the source."; "Ninety-six and a half per cent".
- Two different 81% figures (links; powered-flight file lines).
- The 48% name share and the wrong-partner control (1.1-1.5%) are hidden in HTML comments: put them in a small table.

## Owner calls

1. **Title** "Two Spacecraft, One Program". HN says it overclaims; it is the series' name for the post. Kept; subtitle now says "share an operating system and about half their code".

## Applied (middle path)

All definite errors fixed; definitions up front; one counting table with the controls; hairballs cut to two figures and one paragraph; renamed list shortened; formula headings, recaps and kickers removed; GitGalaxy introduced once as our scanner; lineage paragraph added; viewer height reduced.
