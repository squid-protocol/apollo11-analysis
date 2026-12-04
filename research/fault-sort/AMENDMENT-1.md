# Amendment 1 (2026-12-04, before any reader returned): a third reader from a different model

The owner asked for a Gemini reader at once, addressing the bias the registration named (both readers are the model
family that drafted the post). At the time of this amendment research/fault-sort/ held only REGISTRATION.md: no
reader output existed.

- **Reader C**: Gemini 4 Neon (High) through the `agy` CLI in read-only plan mode, same brief as A and B
  (absolute paths; same exclusions, including the other readers' files). It prints its JSON; the orchestrator saves
  it verbatim as reader-C.json (brief: kept with the run output in reader-C.out).
- **Scoring**: tools/fault_sort_score.py now also scores C when reader-C.json exists: each reader's counts, pairwise
  agreement and kappa (A-B, A-C, B-C), and the counts where all three agree. The A-B numbers are computed exactly as
  registered and stay the registered headline lower bound; the all-three agreement is reported alongside, and the
  cross-model pairs (A-C, B-C) are the test of whether a same-family pair agrees more than a mixed one.
