# Post 8, "The Only Way Home": four reviewer personas (2026-12-04)

Draft reviewed: `blog/13-the-only-way-home.md` at integrate-2026-12-03 3e98755 (first draft, never reviewed). Four independent reviews: general reader, expert, HN AI-skeptic, publisher. Applied the same day.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Finishes by skimming the middle. Loves the Safire opening, "the computer cannot see the engine", "PLEASE ENABLE ENGINE", the bookend ending. Lost by "31 instructions" undefined until late, file names in sentences, the flag hunt, the Verb 97 routing detail, jargon (T2, SLEW, dead band). |
| Expert | Code work solid: COMFAIL 31/44, DVMON, Verb 97 routing, every Eastern time checks. The framing is contradicted by source and transcripts: the guidance had a backup on the way up (AGS), the crew (not touchdown) switched the aborts off, COMFAIL is not ascent-specific. |
| HN AI-skeptic | "COMFAIL isn't MIT's plan for the Safire scenario; it's the generic engine-fail routine." Table compares a file with a routine. About ten paragraphs end on a moral closer; "In plain words" three times. |
| Publisher | Run with edits; strongest story so far. Apollo in the dek; thesis in the first 100 words; cut to about 2,800 words; "post 5 again" mis-points; bridge to post 7's engine claim; six fact-check holds. |

## Definite errors (each verified before fixing)

1. **R10/R11 does not read the switches after P68.** It exits when SERVICER is off (P70-P71.agc:41-44); selecting P68 via Verb 37 stops SERVICER (FRESH_START_AND_RESTART.agc:798-804).
2. **"Landing switches the exit off."** The crew did, by selecting P68 a few minutes after touchdown; "Stay for T1" came at 102:47:09 while the aborts were live.
3. **The liftoff-mass constant is a seed**, loaded by P12INIT (P12.agc:186-188) and replaced by measured values each pass (ASCENT_GUIDANCE.agc:63-73). Paragraph moved to the methods comment.
4. **"post 5 again"** pointed at the wrong post.
5. **"That simplicity was the engine's only backup"** contradicted the doubled-parts sentence before it; both cut (the doubling claim was about Apollo engines in general).

## Imprecise

- No guidance backup on ascent: Armstrong, "get off (the Moon) on either PGNS or AGS without comm"; AGS-to-PGNS align at 102:50:59.
- ABORT STAGE still had a part: Houston asks "abort stage, reset" at 124:31:44.
- COMFAIL shared by P12, P40, P42, P63 and the abort table.
- "Nobody read" → "never delivered".
- Priority 25 does not pre-empt; "next in line ahead of".
- "Holds the spacecraft still" → stops it turning.
- Table 319 / 44 / 2 not like for like: dropped from the body.
- Mission Report page numbers for Table 3-I uncertain: dropped from the text.

## Applied

Apollo in the subtitle; thesis and "instruction" defined in the second paragraph; COMFAIL framed as the shared routine and the ascent's only software answer; AGS backup and the crew's P68 selection added; flag hunt, mass seed, radar paragraph and size table moved to the METHODS comment; "In plain words" and moral closers removed; exercise kept but plainer; bridge to post 7 (COMFAIL2 commands the engine off only after the crew's answer); Armstrong's open-loop quote gives the worst case. Body about 2,250 words plus two folded code listings.

## Owner calls

1. Title: keep "The Only Way Home" (Apollo now in the subtitle) or "31 Instructions for the Worst Day".
2. Safire bookend kept (publisher wants it; HN calls it a textbook move).
