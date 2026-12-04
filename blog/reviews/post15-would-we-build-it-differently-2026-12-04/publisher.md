# Publisher review: post 15, "Would We Build It Differently Today?" (19-would-we-build-it-differently.md, f7cdb0f)

Persona: publisher/editor, technical-history features outlet. 2026-12-04.

## Verdict: run with changes

The thesis is there and mostly stated plainly. Four practices held up, four were retired by hardware, a language closes a minority of faults. What the draft does not yet deliver is the *sobering* half: that no compact new language or algorithm would have solved these problems, and that hardware moved the bottleneck rather than removing it. That claim is scattered in asides, softened ("the evidence from this one program points one way"), and left exposed to counterexamples the draft itself supplies. It reads as a survey; it should argue.

## Title, subtitle, opening

Two consecutive "Would ...?" headlines read as a tic, and a question signals a hedge. Use a declarative title that carries the thesis, e.g. "Faster Chips, Same Problems" or "Hardware Moved the Bottleneck". The subtitle is good until "somewhere else"; name where: "to deadlines, recovery and checking."

"Hand the brief to a modern team" is a sound conceit, but its third paragraph is a list. The strongest scene you have is buried in section two: in 1997 a modern spacecraft on Mars kept rebooting from a scheduling fault, and recovered the way Apollo 11 did in 1969. Open on Pathfinder, then hand over the brief.

## Structure, overlap, merge

- The "Priority scheduling" opener re-explains tasks, jobs and the Executive that post 5 (file 16) already teaches; one sentence and a link will do. Post 5's "Timetable or priority" section raises the question this post should answer and does not: Laning rejected the boxcar (cyclic) executive, yet much modern certified avionics deliberately uses time-partitioned, cyclic scheduling because it is easier to verify. It is the best "would we build it differently" case here, and it supports the thesis: the same trade, made the same two ways.
- "Would a modern language change it?" repeats post 14 nearly word for word ("a display that overwrote another, a step left out, or a guard that asked the wrong question" appears in both). The overlay paragraph repeats the 1,332 flags. Cut both to a sentence plus link.
- Do not merge 14 and 15. Post 14 is a registered measurement with a narrow claim; post 15 is an essay. Keep 15 as the series closer, leaning on 14 by link.

## Ending

The post ends on a summary table, and the paragraph above it drifts toward a moral ("mostly the kind that survive any language"). Move the table up, to after the opening or before "Where the bottleneck went". End on a concrete fact: the Pathfinder fix (one flag switched on from Earth) or the displays the 1202 restart did not bring back.

## Length and line edits

About 1,900 body words; the cuts above bring it near 1,600. Colon setup in "the same shape: interrupts at the top"; "with locks instead of with care" is a good line but brushes the "not X but Y" rule. "Verification now costs more than computing" is the thesis's key claim and has no source; it needs one (NASA's 2009 flight-software complexity study, or code-size growth from Apollo to a named modern vehicle).

## Top 6 changes, ranked

1. **Confront the counterexamples to the thesis in one section.** Rate-monotonic analysis (1973), forced preemption with locks, and IEEE 754 are new theory and standards. Say plainly why none removed a bottleneck: RMA proves a schedule but cannot choose what to drop, locks brought priority inversion, floating point is hardware. Then state the sobering conclusion once, unhedged.
2. **Source the moved bottleneck.** Give a number for software growth and verification cost, so "the hard problems moved" is evidence, not assertion.
3. **Add the boxcar question.** Laning's priority choice against modern cyclic and time-partitioned scheduling, in about 150 words, linked to post 5.
4. **Cut the repetition with posts 5 and 14.** Scheduling mechanics, the 131 checkpoints and the fault-class sentence become a line and a link each.
5. **Declarative title and a Pathfinder cold open;** subtitle names where the bottleneck went.
6. **Move the table up and end on a concrete scene;** fix the colon setup and the moral-adjacent penultimate paragraph.
