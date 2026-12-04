# General reader review: "Would We Build It Differently Today?"

Persona: 40s, curious about space, not a programmer, on a phone. Commit f7cdb0f.

## Where I was hooked

The opening works. "Give a flight-software team today the brief MIT had in the 1960s" is a great question, and I wanted the answer. Two passages stayed with me. One is the Pathfinder story, a real Mars lander resetting because of the "modern" design. The other is "Apollo's lunar module did that in 1969, during the landing, five times." Both turned abstract ideas into events.

## Where I got lost or bored

- The first scheduling section is dense: "compared priorities to see whether a flag 'SHOULD BE SET TO SIGNAL A SWITCH'". I didn't know what flag, what switch, or why it is shouting at me. The capital-letter code quotes read like noise on a phone.
- "Locks brought a failure Apollo's cooperative design could not have, priority inversion." I followed the Pathfinder story only on the second read. "Priority inheritance" was never explained.
- "EIGHT SETS OF 12 REGISTERS EACH" and "VAC areas". Here I just skimmed.
- "1,332 flags from a simple check of where such clashes could be." I couldn't tell whether 1,332 is a lot, or whether those are bugs.
- The heading says "Hand-placed decimal points", but the text says "binary points". Which is it?
- "The two layers that survived hardware's arrival tell the same story from the other side." I reread this and still didn't know which two layers, or what "other side" means.
- "LNY-64" means nothing to me. The throttle bug alone is enough.

## Jargon I didn't know

Preemption (I guessed from context), real-time operating system, rate-monotonic analysis, priority inversion and inheritance, locks, watchdog timer (the name helped), overlay, VAC area, core set, registers, interpreter ("imaginary vector machine" lost me), fixed point/floating point, memory banks, "address field", IEEE 754, "crash-only software" (I liked this one), and independent verification and validation. Each needs half a sentence.

## The table

It helped. It is the part I would screenshot. The "Verdict" column is the payoff. On a phone, three columns of long text wrap badly. Shorter cells would make it work ("Held up", "Retired by hardware", "Stale").

## Did the takeaway land?

Mostly yes. "The architecture mostly held up, hardware removed the limits, and the hard problems moved" came through clearly, because each section ends with the same kind of verdict. The language section is the most convincing: 4 of 25 faults is a number I can hold. The "moved elsewhere" half felt more asserted. "Verification now costs more than computing" is stated with no example or figure. Pathfinder is the only concrete case of a new bottleneck. One more modern example (a recent mission software failure) would make it feel proven rather than declared.

## Top 5 fixes, ranked

1. Define the six or so key terms in plain words the first time they appear: preemption, real-time operating system, priority inversion, watchdog, interpreter, fixed point. A glossary link isn't enough on a phone.
2. Back "the hard problems moved" with one more concrete modern example and a figure for "verification now costs more".
3. Cut or paraphrase the all-caps code quotes in the scheduling and slots sections. Keep the line links for experts.
4. Fix the confusing spots: "decimal" versus "binary" points, "the two layers that survived", what 1,332 flags means, and drop "LNY-64".
5. Shorten the table cells so it reads on a phone. Consider moving it up, or adding a one-line summary of it near the top.
