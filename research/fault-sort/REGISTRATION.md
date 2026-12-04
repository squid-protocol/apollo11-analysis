# Which modern technique would have caught each flown fault? (registration)

Registered 2026-12-04, before either reader saw a fault for this study. Changes after this point go in a dated
amendment below, never in place. Asked for by the owner after post 15's review (HN-skeptic and expert reviews,
blog/reviews/post15-would-we-build-it-differently-2026-12-04/), which found the post's "five or six" guess
unmeasured.

## Question

Post 14 tested three simple text checks. Post 15 asks a wider question: if the flown program had been built with
today's languages and verification tools, which of its known faults would those tools have caught before flight,
and which would still need a person who knows what the program is supposed to do?

## Answer key (fixed now)

The same 25 rows as the modern-checks study: research/fixes-after-apollo11/catalogue-099-116.md, section "Faults in
the flown Apollo 11 program, confirmed in code". Rows 18 and 19 are not coding faults; results are given with and
without them.

## Categories (fixed now)

Each reader gives every row ONE primary category: the cheapest technique on this ladder that would, applied in the
standard way by a team that did NOT know about the fault, reject the code or report a warning pointing at the fault.

- **L, language.** A compiled, typed language with structured control flow and the compiler's default checks (for
  example Ada, or C with a strict compiler). Catches it only if the faulty code could not be written, or would not
  compile, or the compiler warns by default.
- **A, analyzer or contracts.** Generic static analysis or contracts that need no knowledge of this fault: data flow
  (read before write, two owners of one variable, unused or unreachable code), range and unit checks on declared
  types, SPARK-style flow contracts. A contract counts only if it states a generic property of the interface, not
  the fault's specific condition.
- **M, model checking.** Exhaustive exploration of orderings, restarts and modes against GENERIC properties only:
  no deadlock, every restart resumes at a valid point with the state it needs, an alarm or loop can be stopped,
  no two concurrent activities write one variable, every displayed request is answered. A property written to
  describe this fault's specific behavior does not count.
- **R, requirements.** Needs someone who knows the intended behavior: a review against the spec, a test written from
  the spec, or a simulation that happens to exercise the case. Modern tools make this easier but cannot find it on
  their own.
- **D, design choice.** Not a defect a tool or a spec check could flag; the behavior was chosen (row 19 is expected
  here, but readers decide).

Each reader also records, per row:
- **hw**: Y if the fault could not have arisen on a modern flight computer simply because memory or hardware is
  abundant or different (for example two programs no longer need to share cells), N otherwise.
- **confidence**: high, medium or low.
- **reason**: one sentence naming the specific code or behavior that the technique would flag.

## Procedure (fixed now)

- Two readers, A and B, separate Claude agents with the same brief, launched at the same time, each without access to
  the other's output, to post 14/15 text, or to the post 15 reviews (which contain one reviewer's guesses).
- Each reads the catalogue paragraph and the cited Luminary 099 lines (Virtual AGC b2608ca), and may read any other
  source file. Output: research/fault-sort/reader-A.json and reader-B.json.
- Scoring: tools/fault_sort_score.py, written and committed with this registration. It reports per reader the count
  per category, the cumulative counts (L; L+A; L+A+M), the hw count; between readers the raw agreement and Cohen's
  kappa on the primary category; and the AGREED counts (rows where both readers chose the same category).
- Headline numbers: the cumulative counts where both readers agree (a lower bound), with each reader's own total
  alongside (the range). Disagreements are reported row by row and NOT resolved by a third reading in the headline.

## Bias, stated now

- Both readers are the same model family, the one that drafted the post, and the post's thesis predicts few L/A
  catches. A reader from a different model would be more independent; it is offered as a follow-up.
- The readers know the faults were found and fixed, so hindsight favors "a tool would have flagged this". The
  "team that did NOT know about the fault" rule is meant to push against that.
- The 25 rows are faults that got past MIT's testing; faults that testing caught are not in the key.
