# Publisher/editor review: "The Bugs That Flew to the Moon" (post 13)

Reviewed at commit 26d78e0, as the publisher of a technical-history features outlet.

## Verdict: run with changes

For a general tech reader, this is the most commissionable post in the series. It has a villain line, a memo with a voice, primary documents, and a bug that really happened in flight. The changes are about focus, plus one set of numbers that don't agree.

## Title and subtitle

The title is not clickbait. It makes a literal claim that the post proves. The "space people" feel comes from the subtitle: "Here is the 1969 code, line by line" promises a code walk, and a code walk is what scares off general readers. Keep the title. Make the subtitle the finding: *"Apollo 11 launched with about two dozen known software faults. MIT had written each one down, with a workaround for the crew. One showed up in flight."*

## Opening and pacing

The `ZOOM` opening works. The middle sags. "One line, two bugs" comes straight after a long case on the same line, so the reader has to track `P40ZOOM`/`P40ZOOMA`/`ZOOM` twice. "The one that showed up" is the best scene, and it comes too late.

## The tools section

It does not belong here. It turns history into a tool evaluation, with a table, a sampling result and a caveat the post has to give itself ("we designed the checks knowing those four bugs"). It also contains the headline engineers would share: **"three modern checks caught 4 of 25 flown faults, at the cost of 1,416 flags."** That deserves its own post. As a coda here it buries both stories.

## Closing

The post ends three times: at "Each fault was fenced in..." (close to a moral), at "So modern tooling would not have made the job smaller. It would have changed it" (a closing moral, against house rule), and at the viewer. Keep one ending, and make it a fact.

## Length, overlap, facts

At about 2,000 words of body, the post is the right length for a feature without the tools section and too long with it. Overlap: Many Tenants already tells the "flew with a known overlay conflict" story (LNY-81, -44, -66) and the "shared on purpose" point the tools section repeats.

Counts disagree: "about two dozen", "23" of 37 repairs, "4 of 25" and "the other 21", and 13 bugs in the viewer. The viewer header says "1969 or 1970", but the post says 1969. Reconcile these, or explain the difference in one clause, before it runs.

## Packaging

The viewer is the post's visual argument: the flown lines in amber beside Apollo 12's fix in green. Right now it comes after the end; it should come near the top. The still is legible but crops mid-code. Crop it to the card plus the first highlighted lines. The link list skips bug 4 and only bug 4. Link all of them or just the viewer.

## Top 6 changes, ranked

1. **Move "Would today's tools have caught them?" to its own post** (working title "Would a Linter Have Saved Apollo 11?"). Leave two sentences and a link here.
2. **Reconcile 23 / 25 / 21 / 13 / "two dozen"** across the post and the viewer, and fix "1969 or 1970".
3. **Replace the subtitle** with the finding above, and drop "line by line".
4. **Reorder:** fold "One line, two bugs" into the ZOOM section as a short coda ("The same line hid a second fault..."), then go straight to LNY-89. The order becomes ZOOM, flight bug, known-and-left-in, who found them.
5. **End on a fact.** Close on Apollo 12's `# NO BACKWARDS INTEGRATION / # WHEN IN POO` fix, or on LNY-79 and Armstrong taking over in P66. Cut "Each fault was fenced in" to one factual sentence. Delete "It would have changed it."
6. **Promote the viewer.** Put the recropped still and link right after "How a bug was written down", captioned "Every bug: the line that flew, and its fix". Reduce the closing list to one line, and replace the overlay overlap with a link to Many Tenants.
