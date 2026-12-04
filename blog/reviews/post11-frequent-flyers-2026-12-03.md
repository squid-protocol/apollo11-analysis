# Post 11, "Frequent Flyers": three reviewer personas (2026-12-03)

Draft reviewed: `blog/07-frequent-flyers.md` at integrate-2026-12-03 8274c9f. Three independent reviews. Applied the same night; see the post's "Before publishing" list.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Reads the opening and the "frequent flyers" idea; skims from "Code that changed spacecraft"; quits at "Can we trust the numbers?". Loves CALCTFF "never knew which body", 91-93% already flown, airline miles, the code that landed six times, the moving rendezvous code. |
| Expert | Every number and mission-to-program mapping checked passes; four statements are contradicted by the repo's own data (P32-P33 87 vs 87, FLESHPOT as new, "changes per flight were small", the Rankin logic). |
| HN AI-skeptic | Headline numbers "change meaning under you" (97.5% kept vs 4,680 lines "only on Apollo 11"); Rankin framing too generous; about 25 colons, 11 device-openers. Respects the pinned quotes, hollow dots, wrong-partner control, Tindall and "that part is our evidence". |

## Definite errors (verified before fixing)

1. **P32-P33 "87% vs 87%" mixes measures.** Inside routines (851 lines): Sundance 85%, Luminary 069 87%, Luminary 099 91%. The "925 lines" denominator was whole-program. On equal terms the file is closer to Apollo 11's LM, and its Virtual AGC file was "Adapted from the Luminary131/ file" (header line 11).
2. **FLESHPOT is not new landing work.** Luminary 069 computes XNB in interpretive `CALCSMSC` (P51-P53.agc:946); Luminary 099's `CALCSMSC` hands off to `FLESHPOT` (POWERED_FLIGHT_SUBROUTINES.agc:318-320). A rewrite of an existing job.
3. **"After that, the changes per flight were small."** Only true of the CM line. Rankin Table 1: LUMINARY 1 (Apollo 10) 10,560 new words, LUMINARY 1A (Apollo 11) 2,310, COLOSSUS 2 2,035.
4. **"The stable-orbit file was the first to go."** Luminary 116 also lacks the Lambert aimpoint (P31) file; both went together.

## Imprecise (expert + HN)

- Rankin argument: "would come out below his" assumes a 1:1 ratio, but lines and words differ. Reframed as a size limit. Comanche 045 is circular (rebuilt from Apollo 11), so it is excluded; the range stays 0.97-1.37 over 215-2,310 words. Luminary 069 (0.97, the one below) was typed from Luminary 099 files; say so. The check stops at Apollo 14.
- "New to the command module" / "took over": Colossus 237 already has "LOG SECTION - P32-P35, P72-P75" (P34-P35 file :22), "RENDEZVOUS GUIDANCE STORAGE" for P32-P35 (ERASABLE_ASSIGNMENTS:3879), and `S33/34.1`. So CSI/CDH is absent, not the whole idea; this fits Tindall's "back".
- PCR 681: 7 Jan 1969 on the revised pages; another page reads 10-4-68.
- 4,680 "only on Apollo 11" vs 97.5% kept: the trip rule drops a whole routine if any line changed. Say so up front.
- "8 trips": mostly in one spacecraft, not always.
- "13% of its code" mixes inside-routine lines with whole-program totals; say which.
- Sundance's 77%: an upper bound, not "rough".
- `CALCTFF` "small": 165 code lines.
- "identical computers, one team": same design; separate CM and LM groups at MIT.
- Checksums are a strong, not perfect, sign.
- "sixteen times … in both spacecraft": Apollo 8 had no LM; explain 16 = 8 CM + 8 LM trips, minus none (Apollo 14 CM lost, Apollo 8 CM counted).

## Reading experience (general reader)

- Define routine and word; the draft box scares readers off before the story; "sixteen" unexplained until late; program code names pile up; too many tables; the Apollo 10 revision-2 aside; legal-brief citations; the 1,700 px viewer.

## Voice (HN)

- Subtitle "recycled, not rewritten"; "It is tempting… It wasn't."; roadmap paragraph; "closest thing to a flight log"; "The program names tell the family story:"; "So what was new…?"; "new… but not new"; "steady, then a rework"; "grew by editing, not by adding"; "The peaks tell the story:"; "a craft and seven months apart"; "Two smaller checks."; the second 81% (links) next to this post's 81%.

## Owner calls kept

- The Rankin line "below Rankin once, by 3% (Luminary 069)" stays, now with Comanche 045 excluded (range unchanged) and the words-vs-lines caveat.
- The CALCTFF kicker ("never knew which body") stays: the general reader's favourite line, though HN would cut it.
