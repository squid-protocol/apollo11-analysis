# Post 15 review: HN AI-skeptic persona (2026-12-04)

Post: `blog/19-would-we-build-it-differently.md` at f7cdb0f, checked against post 14, its Amendment 2 and the fault catalogue.

## The top comment

> The draft's own header gives it away: the owner's "expected answer" is written down first, and then every section comes out "held up". That isn't a test. "Priorities, static allocation, restart on fault, shed load" describes every real-time system since 1965. Of course a 1969 one matches. The question is whether a modern team would do anything *drastically* different, and the post never looks at the places where they did:
>
> - **Redundancy.** The LGC was single-string. The Shuttle flew four voting computers plus a separately written backup. Not mentioned.
> - **Partitioning.** The 1202s happened because the radar's CDUs stole memory cycles from everything else (PCR 848 is in their own catalogue). ARINC 653-style time and space partitioning exists so one function cannot starve another. A different answer to the exact failure the post celebrates.
> - **Model-checking the mode logic.** Holzmann is cited for Power of Ten, but not for SPIN, his model checker. NASA Ames model-checked Deep Space 1's Remote Agent in 1997 and found races; a race of the same kind deadlocked it in flight in 1999.
>
> Then the "4 of 25" line. Post 14 ran three text-pattern checks, designed knowing the four answers, and says outright it did not try model checkers or timing analysis and did not check scaling or overflow. Post 15 turns that into "the classes a type system or memory-safe language would also close". Those are different claims. Go through the catalogue:
>
> - LNY-66 and LNY-74 are deliberate `EQUALS` overlays. Rust doesn't close those; plenty of memory closes them. The post files overlays under "retired by hardware" *and* under "a language closes them". Count them once.
> - LNY-71 is interpretive code jumping into a basic instruction. Any compiled language makes that impossible. That one isn't in the four.
> - LNY-81 is a shared-cell clash the check missed. SPARK `Global` contracts would show both writers.
> - LNY-58 (a test that branches the wrong way), LNY-61 (restart loses an index register), LNY-68, LNY-72, LNY-73, LNY-90 (display, verb and restart interactions): these are what a model of the mode and restart logic catches.
>
> On a quick read, maybe 5-6 faults are closed by a language and another 6-10 are plausible for a model checker. But "the faults that flew were mostly the kind that survive any language" was never tested. The 21 weren't sorted against any tool except grep.
>
> Modern examples: one, Pathfinder, and it's the one that suits the thesis. Ariane 5 (Ada, an unprotected float-to-int overflow, the handler turned off to save CPU, so the "hardware ended the cycles fight" story fails), Mars Climate Orbiter (units, which a units type closes), Schiaparelli (a saturated IMU reading trusted), Starliner OFT (wrong clock source, gaps in end-to-end tests), Spirit's flash-filesystem reset loop in 2004 (dynamic resources, in a post praising "no dynamic allocation"), Beresheet, Hakuto-R. Some *support* the post; count them. And Ingenuity flew Linux on a phone chip.
>
> Also: "millions of times more memory" is wrong. A RAD750's 128 MB against about 4 KB of erasable is tens of thousands.
>
> I liked posts 13 and 14. This one reads like an essay with the conclusion stapled on first.

## What is fair, and what would defuse it

The comment is mostly right. The thesis is **assumed, not tested**. The 4-of-25 claim is a **category error**: three text checks are not "a language". The overlay faults are **counted twice**. There is **one modern example, picked because it fits**. "Millions" is **wrong**. Weaker: its "5-6 plus 6-10" is also one reader guessing, and several counter-examples (Beresheet, Hakuto-R, Schiaparelli) back the post.

Changes, smallest first:

1. **Remove the bridge from three checks to "a language".** Replace "Those are the classes a type system or a memory-safe language would also close" with: "Post 14 tested three text checks, not a language, a model checker or timing analysis. Read by hand, a typed language with task handles would also close LNY-71 [and list others]; the overlay clashes are better credited to memory, not language."
2. **Sort all 25 faults by tool, with two readers.** Columns: types or compilation; contracts or data-flow; model checking of mode and restart logic; nothing automatic. Report both tallies and disagreements. The thesis can lose this test.
3. **Write down the test for "drastically different" before scoring.** Pick 5-6 real architectures (Shuttle PASS/BFS, cFS, F Prime/Ingenuity, Dragon, an ARINC 653 avionics stack). Score each Apollo practice present, absent or replaced, including what Apollo *lacked* (redundancy, partitioning, model checking, autocode) as table rows. Expect at least two to read "Different".
4. **Widen the failure set.** Add a short table: Ariane 5, Mars Climate Orbiter, Spirit, Schiaparelli, Starliner OFT, Beresheet, plus successes such as MSL and Ingenuity. For each, name the fault class and whether it is Apollo-like.
5. **Fix the quantities.** Name a computer (RAD750: about 128 MB, some 30,000 times Apollo's erasable; about 200 MHz) and drop "millions" and "thousands".
6. **Name the prior in the body:** "We expected 'mostly the same'; here is where that held and where it failed."
7. **Retitle the verdict column** "Still used", not "Held up".
