# Methods: The Bugs That Flew to the Moon

Back to [the post](../17-the-bugs-that-flew.md) · [series methods](index.md) · [glossary](glossary.md)

## The bug list

- **Source.** LUMINARY memos #87-#108 and MIT/IL Software Anomaly Reports LNY-58 to LNY-92 (ibiblio), matched by hand to Virtual AGC commit b2608ca: Luminary 099 (Apollo 11) and Luminary 116 (Apollo 12).
- **Catalogue.** Every memo item between revisions 100 and 116, its kind and its code lines: [catalogue-099-116.md](../../research/fixes-after-apollo11/catalogue-099-116.md). 37 items are repairs; for 23 of them (25 rows, since two items each repair two anomalies) the code repaired is in the flown program.
- **Quotes.** Report quotes were read from the page images, since the text layers are OCR; memo quotes come from the text copies.
- **The viewer.** `tools/bugs_data.py` builds `bugs/index.html` from `bugs/spec.json` and fails if any highlighted range lacks its stated text.

## The modern-checks study

- **Registration.** [REGISTRATION.md](../../research/modern-checks/REGISTRATION.md), committed (7a253dc) before any checker was written. The answer key is the 25 catalogue rows.
- **Checks.** `tools/modern_checks.py`:
  - C1 flags code labels defined as another code label.
  - C2a flags KILLTASK targets that, after aliases are followed, are no scheduled task.
  - C2b does the same for restart-table entries.
  - C3 flags pairs of overlapping erasable names each written in a different source file. Addresses come from `tools/erasable_map.py`, which matches yaYUL's listing for all 1,464 symbols compared.
- **Results.** [RESULTS.md](../../research/modern-checks/RESULTS.md), generated from the flag files. In the flown program: C1 57 flags, C2a 6, C2b 21, C3 1,332; 1,416 in all. Luminary 116: 57, 5, 21, 1,313.
- **Reading.** The registered rule credits a flag within 2 lines of a fault. Read one by one ([Amendment 1](../../research/modern-checks/AMENDMENT-1.md)), every held-out "catch" was a flag that only sat near a fault, so the post reports 0 of 21. LNY-64's restart-table cause was flagged by C2b but falls outside the key's line range; the post counts it as found, as the amendment does.
- **Sample.** 65 flags outside the key, up to 20 per check, drawn with `random.Random(1969)` and read by hand ([sample-sort.md](../../research/modern-checks/sample-sort.md)): 1 real hazard, 58 harmless by design, 6 undecided.
- **Limits.**
  - Writes through index registers or subroutines are not seen.
  - Two interpretive store operands were unresolved, and four rely on a guess about the push-down list.
  - Scaling and overflow were not checked, since the scale factors live only in comments.
  - Three checks are not "modern tooling" in general; a model checker or a timing analysis might find more, at a cost we did not measure.
