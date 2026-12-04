# Post 3, "Two Thousand Words, Many Tenants": four reviewer personas (2026-12-04)

Draft reviewed: `blog/08-many-tenants.md` (pre-recut draft; the owner's outline edits were not yet applied). Four independent reviews; applied the same day with the outline edits.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader | Would finish by skipping to the end. Lost by "E5,1400" in line one, the stats table, the tenant definition, the Rankin argument, the bank and five-tenant tables, the trust section, wrong post numbers. Loved "you don't run a rendezvous while you land", the all-caps comments, the pre-flight bug reports, "nothing would sound", the margins, the 14 July stamp. |
| Expert | Every number recomputed and every quote matches. But the central story breaks in places: E5,1610's tenants are four rendezvous items in the same phase, kept apart by W's 6x6/9x9 use; the flight code itself enforces several exclusions (TESTXACT, CHKPOOH, P63 terminating P20/P25, RENDWFLG); TLAND is a pad load; LNY-44's symptom was a 1201, so not "nothing would sound"; most names carry no tag; landing-display overlay is 4, not 3. |
| HN AI-skeptic | Listing diff and anomaly reports earn respect; "the flight bore that out" contradicts LNY-81 (filed against Luminary 99 itself). Tenant count is a file-level heuristic with a one-sided error bound; 1201 vs 1202 blurred; 4 KB counts parity; core is non-volatile; union/ownership analogy wrong, Keil C51 overlaying is the real analogue; 12 same-rhythm declaratives, 9 bold labels, metaphor family. |
| Publisher | Run with edits once the outline edits are in; about 2,200 words; stakes-first hook; LNY-81 is the payoff; "MIT's own" wrong; soften E5,1610; per-bank figure or fix the "shaded" wording; house-style line links; screenshot for phones. |

## Verified and fixed

1. TLAND: first of "W-MATRIX PADLOADS (128D)" (Luminary :1353-1357) over W, "ESSENTIALLY UNSHARABLE" (:1348). Hook rewritten.
2. E5,1610: Comanche :2471 ("USED TO CONVERT W TO 6X6") and :2782 ("P32,P33 STORAGE OVERLAYING 9X9 W-MATRIX LOCATIONS"). Section rewritten; phase claim dropped; tracing left open.
3. Interlocks: TESTXACT (EXTENDED_VERBS :129-134), SYSTEST "DEMAND POO" (:1232), P63 "TERMINATE P20 IF IT IS RUNNING" (THE_LUNAR_LANDING :78-79), RENDWFLG cleared in ascent (ASCENT_GUIDANCE :58).
4. "Nothing would sound" -> no alarm names the cause; symptoms show up later (LNY-44: 1201).
5. LNY-81 against Luminary rev 99: "Mission effect: None", "Work around in LUMINARY 1A. Fix in LUMINARY 1B." Added as payoff. "Ascent simulation" and "crew workaround" not in the report; not used.
6. "MIT's own" -> lab forms, several filed by NASA engineers.
7. Overlay number 4 in EBANK 7 (:2502), not 3; E7 overlays 0-5; E4 "RESERVED FOR PAD LOADED AND UNSHARABLE ERASE" (:1010).
8. TRAKLATV B(1)PRM (:2589); /AFC/ is B(2) starting at NORMEX (:2178, :2189).
9. Most names untagged (77 PRM + 152 TMP of 1,520).
10. 4 KB "counting parity"; core keeps its contents.
11. Analogies: FORTRAN COMMON/EQUIVALENCE and Keil 8051 linker overlaying.

## Owner calls

1. Keep the three lessons (outline) as plain paragraphs, or cut (HN)?
2. Publish tools/erasable_map.py with a command line.
