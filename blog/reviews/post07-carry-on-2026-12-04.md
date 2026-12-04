# Post 7, "Carry On": four reviewer personas (2026-12-04)

Draft reviewed: `blog/12-carry-on.md` at integrate-2026-12-03 20af761 (first draft, never reviewed). Four independent reviews: the three used for posts 1, 10 and 11, plus a publisher (features editor). Applied the same day; see the post's "Before publishing" list.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Gets halfway, skims, jumps to the ending. Loves 1406 (same failure, two answers), KLUMPP, "NO ROOM IN THE INN", the RCS "slowly" hole, the engine ending. Lost by the capitals legend, four definitions in one breath, code inside sentences, the quiz before any context, and "five answers" vs six rungs. |
| Expert | Headline numbers re-run and confirmed (116; 68/7/8/10/22/1; 2,130/2,485; 6.6-7.4%); about 30 quotes pass. WHIMPER mislabelled, "wipe working memory" wrong, closing engine claim true only at the instant of the failure. |
| HN AI-skeptic | "Cut the sermon and fix the taxonomy, and this is one of the better AGC write-ups." Ladder counted by routine, not behaviour (58/14 really); paragraph-closing restatements; "Questions to sit with"; decimal on an estimate. |
| Publisher | Run with edits. Retitle for search; open on 1406; cut to about 3,600 words; build the ladder figure; six fact-check holds. |

## Definite errors (each verified against the source before fixing)

1. **WHIMPER is not a give-up rung.** It is the software restart (ALARM_AND_ABORT.agc:149-154); its one outside caller, SERVIDLE (SERVICER.agc:435), is reached only from POODOO's SERVICER branch (:179-182).
2. **A fresh start does not wipe working memory.** DOFSTRT1 clears the phase tables, resets DAP, jets and flag words from SWINIT, and keeps REFSMFLG, SURFFLAG, CMOONFLG, LMOONFLG, APSFLAG (FRESH_START_AND_RESTART.agc:158-184).
3. **Five answers vs six rungs.** The draft's list of five already included the wipe.
4. **"Five more times" to the Moon.** Luminary 116, 131, 178, 210 flew Apollo 12-17: six more trips, five more landings.
5. **"Four lines apart."** 1406POO :1422, 1406ALM :1424.
6. **"A handful" of marked codes.** 26 of 86.

## Imprecise (expert + HN + publisher)

- Closing engine claim: SWINIT+5 = 0 clears FLAGWRD5 (ENGONFLG, FLAGWORD_ASSIGNMENTS:615/657), so after a mid-burn fresh start a later hardware restart commands the engine off (:277-287). Stated in the post.
- Ladder by routine vs by behaviour: 68 lamp calls = 58 carry on + 7 ask + 2 give up + 1 fresh start. Table now by behaviour.
- Subtitle "almost always": 58 of 116 is half.
- Restart "resumes each one": only protected (restart-group) work resumes.
- 1204 "only a mistake can cause": usually.
- "Flies on no new command": STOPRATE is itself a command.
- "QUITE REMOTE, BUT NOT IMPOSSIBLE" cut off its "UNLESS..." qualifier.
- 6.6-7.4% rests on a two-lines-per-call estimate: printed as roughly 7%.
- Quiz answer 11 cited code 2000, never explained (item dropped).
- Thruster lamps and isolation switches: now cited to the monitor's own header (RCS_FAILURE_MONITOR.agc:39-41).

## Not taken

- Publisher: two link labels "swapped". They follow the series' current file mapping (EDITOR note at the top).

## Applied

Opens on KLUMPP and 1406; five answers stated once; quiz cut to 8 plain items with answers right after; ladder table by behaviour; code inside sentences mostly paraphrased (3 code blocks); give-up table, trap breakdown and 100-point exercise moved to the METHODS comment; "Questions to sit with" cut; failure share as "roughly 7%" with the table folded; closing qualified. Body about 3,050 words (from about 3,100 readable / 5,200 with lists).

## Owner calls

1. Title: keep "Carry On" or a search title.
2. Closing engine paragraph as qualified.
