---
title: "How we measured: The Bugs That Flew to the Moon"
subtitle: "Methods for posts 13, 14 and 15: the bug catalogue, the viewer, the three-checks study and the fault sort"
---

> **Draft.** Methods for [The Bugs That Flew to the Moon](../17-the-bugs-that-flew.md) and [Would Modern Tooling Have Helped the Apollo 11 Project?](../18-would-modern-tooling-have-helped.md). Series-wide rules are on [How we measured](index.md); terms are in the [glossary](glossary.md).

## The bug list

- **Source.** LUMINARY memos #80-#108 and MIT/IL Software Anomaly Reports LNY-58 to LNY-92 (ibiblio), matched by hand to Virtual AGC commit b2608ca: Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12).
- **Catalogue.** Every memo item between revisions 100 and 116, its kind and its code lines: [catalogue-099-116.md](../../research/fixes-after-apollo11/catalogue-099-116.md). By our classification, 37 items are repairs. For 23 of them the code repaired is in the flown program; two of those each repair two anomalies, so the flown program holds 25 faults fixed by Apollo 12.
- **Quotes.** Anomaly-report quotes were read from the page images, since the text layers are OCR. Memo quotes come from the text copies.
- **The viewer.** `tools/bugs_data.py` builds `bugs/index.html` from `bugs/spec.json` (14 bugs) and fails if any highlighted range lacks its stated text.

## The three-checks study

- **Registration.** [REGISTRATION.md](../../research/modern-checks/REGISTRATION.md), committed (7a253dc) before any checker was written. The answer key is the 25 catalogue rows.
- **Checks.** `tools/modern_checks.py`:
  - C1 flags code labels defined as another code label.
  - C2a flags KILLTASK targets that, after aliases are followed, are no scheduled task.
  - C2b does the same for restart-table entries.
  - C3 flags pairs of overlapping erasable names each written in a different source file. Addresses come from `tools/erasable_map.py`, which matches yaYUL's listing for all 1,464 symbols compared.
- **Registered results.** [RESULTS.md](../../research/modern-checks/RESULTS.md), generated from the flag files, which list every flag. In the flown program: C1 57 flags, C2a 6, C2b 21, C3 1,332; 1,416 in all. Luminary 116: 57, 5, 21, 1,313. Registered scores: C1 4 of 25 rows, C2a 1, C2b 0, C3 9.
- **Amendment 1, reading the catches.** The registered rule credits a flag within 2 lines of a fault. Read one by one ([AMENDMENT-1.md](../../research/modern-checks/AMENDMENT-1.md)), every held-out "catch" was a flag that only sat near a fault, so the post reports 0 of 21. C2b's flag on `-2CADR ZOOM`, LNY-64's mechanism, falls outside the key's line range and was credited on reading; the post's table says so.
- **Amendment 2, after team review** ([AMENDMENT-2.md](../../research/modern-checks/AMENDMENT-2.md), `tools/modern_checks_amend2.py`):
  - `FIXDELAY` is a scheduler call the registration omitted; counting it removes 5 of the 6 C2a flags. The post's figures (22 task flags, 1,411 flags) use this correction.
  - The 1,332 C3 pairs fall into 87 groups of names, so the flags come to about 166 questions (57 + 1 + 21 + 87).
  - A stricter owner test (no file writing both names) cuts C3 to 1,173 but drops VEC1/VMOON, LNY-74's defining pair; dropping derived names fails the same way. Neither is used.
  - LNY-81, a memory clash, was missed: one name, `TANG`, written by a radar routine and loaded by the crew through Noun 73. C3 compares two names, and keyboard loads go through PINBALL's indirect addressing.
- **Sample.** 65 flags outside the key, up to 20 per check, drawn with `random.Random(1969)` and read by one unblinded reader ([sample-sort.md](../../research/modern-checks/sample-sort.md)): C1 0 real / 20 harmless; C2a 0 / 5; C2b 1 / 19; C3 0 / 14 with 6 undecided. Weighted by each check's flags, about 72% are harmless by design. With 0 hazards in 20 C3 draws, up to about 17% of C3 flags could still be real (exact 95% bound).
- **Limits.**
  - Writes through index registers, subroutines or the keyboard are not seen.
  - Two interpretive store operands were unresolved.
  - Scaling and overflow were not checked, since the scale factors live only in comments.
  - Three simple checks are not "modern tooling" in general; model checkers and timing analysis target the logic and timing faults these missed, at a cost we did not measure.

## The fault sort (post 15)

- **Question.** For each of the same 25 flown faults, which is the cheapest modern technique that would have caught it before flight, applied by a team that did not know about the fault: a modern *language* (the code could not be written or would not compile), a generic *analyzer* or contract, *model checking* against generic properties (every restart resumes with the state it needs, every alarm can be stopped, every displayed request can be answered, no two activities write one variable), only a review or test written from the *spec*, or a *design choice* no check would flag. Each reader also marked whether modern hardware alone would remove the fault.
- **Registered first.** The categories, procedure and scorer were committed before any reader ran ([registration](https://github.com/squid-protocol/apollo11-analysis/blob/main/research/fault-sort/REGISTRATION.md)); a third reader from a different model was added by a dated [amendment](https://github.com/squid-protocol/apollo11-analysis/blob/main/research/fault-sort/AMENDMENT-1.md), also before any results.
- **Readers.** Two Claude agents and one Gemini agent (Gemini 4 Neon, High), each alone, each reading the catalogue and the cited Luminary 099 lines, none shown the others' answers, the posts or the reviews.
- **Agreement.** The two Claude readers agree on 22 of 25 faults (Cohen's kappa 0.83). Gemini agrees with them on 24 and 23 (kappa 0.94 and 0.89), so the agreement is not a same-model effect. All three agree on the same 22.
- **Result.** Where all three agree: language 3, analyzer 3, model checking 5, spec 10, design choice 1, so tools reach 11 of 25. Each split fault has a two-of-three majority; counting those, tools reach 13 of 25 (language 4, analyzer 4, model checking 5) and 11 need someone who knows the intended behavior. All three readers say modern hardware alone removes 3 faults (two memory overlays and PCR 848); two of three say 5. Full tables: [results](https://github.com/squid-protocol/apollo11-analysis/blob/main/research/fault-sort/RESULTS.md).
- **Limits.** The readers know the faults were found, so hindsight favors the tools. The 25 are faults that got past MIT's testing. "Within reach" of model checking assumes the team writes a model of the design.
