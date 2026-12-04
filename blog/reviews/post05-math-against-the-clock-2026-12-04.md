# Post 5, "Math Against the Clock": four reviewer personas (2026-12-04)

Draft reviewed: `blog/16-math-against-the-clock.md` at 458293f (first draft). Four independent reviews; applied the same day.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Would read about half, skim, jump to the 1202. Loved the stopwatch-and-guarantee line, the plain "What it answers" column, Eyles's "took turns", the 20-or-5 finding, the restart. Lost by the opening code block, the deep-dive asides (XKFPNEW, 70 ms, R30 typo, stall areas, checkpoint split), ten routine names, the 1,400 px iframe. |
| Expert | Quotes, lines, arithmetic and counts almost all right. Central framing breaks on its own source: the 20-try (4.3 s) Lambert runs only with the beat off; with it on, 5 tries. Plus: SOLNSW is not read by the caller; the emulator's orbit job is not R30's math; "seven was never the LM's" is wrong (Sundance has 7 sets). |
| HN AI-skeptic | Primary-source work earns respect. Hook mixes CPU seconds with wall-clock; Waitlist is software; "always ran the highest" contradicts cooperative yield; DAP runs above every job; strong epigram cadence (pseudo-clefts, antitheses, short punchy openers); thesis stated three times. |
| Publisher | Run with edits, about 2,500 words; open on the 1202; five-try cap as the climax; post 5 owns the mechanism, post 6 the day; receipt figure is the hero; link plus still image, not iframe; BOFF second read blocks scheduling. |

## Definite errors (verified in source)

1. Hook "one calculation could need twice the beat it had to share": SETITCTR (ORBITAL_INTEGRATION.agc:866-874) gives 20 only when AVEGFLAG is off. Reframed: 4.3 s is computing time with the beat off; with it on, 5 tries, 1.2 s.
2. AVEGFLAG-on caller named: S40.9, PRIO10 via FINDVAC (P40-P47.agc:524-528), every 4 s (:1124-1126), enters at HAVEGUES with a guess (:1155-1169).
3. "The caller decides": SUFFCHEK sets SOLNSW and still computes (CONIC_SUBROUTINES.agc:1536-1546); SOLNSW is tested only inside CONIC_SUBROUTINES.
4. Emulator orbit job called R30's Kepler solve: R30's V82GON1 does not call Kepler. Labelled a stand-in.
5. "Seven was never the lunar module's number": Sundance306ish NO.CORES DEC 6 (seven sets). Box moved to METHODS with the corrected history.
6. "A hardware timer kept the list": the Waitlist is in memory; the counter raises the interrupt.
7. "Displays and keystrokes sat above flying the spacecraft": the autopilot runs in interrupts above every job; now "keystrokes ranked above navigation and guidance".
8. Lambert "plans the burn that brings it back up": it aims rendezvous burns; ascent is P12.
9. Boxcar quote joined two sentences without an ellipsis; "not deterministic" sentence completed with "a priori".

## Imprecise (fixed)

- Interpreter yields once per instruction word (DANZIG skips the test with an op code left over, INTERPRETER.agc:88-93); R30.agc:294-296 cited as programmers relying on it.
- A job also gives way by sleeping. "Navigation was the biggest job, so ranked low" cut (unsourced).
- Conic rule quote dropped "(EXCEPT KEPLER)"; body now quotes Kepler's own warning only.
- Restart now says what survives (memory, state vector, flags, interrupts). FINDVAC asks for a VAC area first.
- "Seven minutes above the Moon" -> "before touchdown".
- Thesis restatements cut; pseudo-clefts and antithesis openers rewritten.

## Moved to METHODS

XKFPNEW [sic]; the 70 ms nudge; basic-code NEWJOB count and the WITHOLD [sic]; the SEVEN SETS comment; the checkpoint three-way split; the Aldrin display-loss line (Program Alarm owns the day).

## Owner calls

1. Headline: keep "Math Against the Clock" or the publisher's "Twenty Tries, Two Seconds".
2. Emulator: link plus still image (publisher) or iframe.
3. Post 6 trims its mechanism paragraph to a link here.
