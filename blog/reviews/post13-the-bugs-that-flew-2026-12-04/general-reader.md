# Review: "The Bugs That Flew to the Moon", general reader

Persona: 40s, likes space, not a programmer, on a phone. Commit 26d78e0.

## Where I was hooked

The opening works: a file called "BURN, BABY, BURN", a memo starting "Due to some stupid coding", and a line that could leave the LM descending with its guidance off. The best moments are human: the 16 keystrokes, "The slightest mistake makes havoc", "command the LM to thrust downwards". "On the day, the window passed quietly" was a great payoff. LNY-89, filed while Apollo 11 flew home, is the most memorable story.

## Where I got lost or bored

- The code blocks scroll sideways on a phone and `DCA LUNLANAD` means nothing to me. The sentence after each saved me.
- "For this phase, the restart table resumed a task called `ZOOM`." Read it three times. What is a phase, and what is a restart table?
- "the stored vector's time had been loaded on the pad as the largest number the computer could hold... That meant integrating backwards." Lost me: why the largest number? What is "integrating"?
- `MODREG` and "Verb 96": too much. I only needed "it only checked whether the computer was idle".
- LNY-63 vs LNY-64: by the end I'd mixed them up.

## Jargon I didn't know

P00, P27, P40, P63, P66 (only P27 is explained), restart, erasable memory, deadband ("No change in the deadband" means nothing to me), state vector (explained well), "Luminary 1A" / "Fix for 1B" (I thought it was revision 99?), "flags", "declaration, overlay by overlay".

## Title

Not clickbait. The subtitle promises what the post delivers, and "None of these bugs touched the landing" keeps it honest.

## "Would today's tools have caught them?"

Mostly yes: three checks found the four bugs they were built for and missed the other 21. The 65-flag sample (1 real, 58 harmless, 6 unclear) was the clearest part. The memory point landed: MIT shared memory on purpose and the code doesn't say so.

What tripped me:
- Numbers don't match. Earlier: "about two dozen" and "23 of them". Here: "4 of 25". Which is it?
- "Flags" is never defined. Say "warnings a person has to check".
- 1,416 means nothing to me without a scale. Is that a week of work? A year?
- "the radar-test and alignment clashes" are never introduced; inside references.
- "would not have made the job smaller": smaller than what? How big was MIT's job?

## Takeaway

Mostly: Apollo flew with known bugs that were written down and worked around, not ignored. The tools section adds a second one (checks catch the easy bugs and bury you in warnings); no closing sentence ties them together.

## Top 5 fixes, ranked

1. **Make the counts agree** (23 vs 25 vs "about two dozen"), or explain the difference in one clause.
2. **Explain the program numbers once**, in plain words: "P63, the landing-approach program; P40, an engine burn; P00, idle". Also explain or cut "deadband", "erasable", "1A/1B".
3. **Simplify the restart and backwards-navigation paragraphs**, e.g. "after a hiccup the computer resumed from a bookmark, and this bookmark pointed at the last three lines". Cut `MODREG` and Verb 96.
4. **In the tools section**, define "flag" and give 1,416 a human scale (hours or weeks of an engineer's time). Introduce the two memory clashes, or drop their names.
5. **Add a closing sentence that ties it together**, and add a one-line plain caption above each code block so a phone reader can skip the code with confidence.
