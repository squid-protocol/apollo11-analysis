# Publisher review: The People in the Code (cf58b3d)

## 1. Decision: run with changes

The viewer is the best thing in the package: real jokes, real lines, one click from the source. Cutting the essay was right. Three fixes are needed first: the phone picture shows the old viewer, the one paragraph of prose left opens on a term the page does not explain, and egg 1 needs a source.

## 2. Headline and dek: keep both

"The People in the Code" is warm and clear. The dek asks a question the viewer answers at once.

On desktop, though, the viewer repeats the headline in larger type about 100 pixels below it ("The people in the Apollo 11 code"). Hide the `h1` when embedded, and keep the one-sentence intro.

For social cards: "Please Crank the Silly Thing Around" or "Trashy Little Subroutines".

## 3. The first 100 words

The dek and the single sentence "The software that landed on the Moon was written by people, and they left themselves in it" earn the click. No rewrite.

The first egg is the weak part. The viewer opens on Shakespeare (egg 52), which post 1 already quotes, in both its versions. **Open on egg 64**, "THIS MAY LOOK BAD BUT LET:S SEE YOU DO BETTER", or egg 11, "PLEASE CRANK THE SILLY THING AROUND". Either is funny without help, and it is a one-constant change (`FIRST = 52`).

## 4. Length and structure

The length is right. Keep the order: viewer, table, next, sources. Add no prose.

**The table: 11 rows to 8 or 9.**
- "MANIC RR CDUS" (first seen on Apollo 12) and "DOES ANYONE SEE ANY NEED FOR THIS?" (Apollo 15-17) are not in Apollo 11's code or in the viewer. Cut both.
- "HELLO THERE", "TRASHY" and "KLUMPP" have the same answer, Apollo 10 to Apollo 15-17. KLUMPP is not in the viewer either, so it is the one to lose.

**The viewer:** "Childish jokes" is the largest group (22) and comes first in the list, but it holds the weakest entries. OCCULT's own note says the name "is the astronomer's word for that", so it is not a joke by our own account. HACK's note gives no joke either. I would drop both; egg numbers stay, but the total of 54 changes wherever it appears.

## 5. Visuals and interactives

**Phone picture: must be retaken.** `img/10-eggs-still.png` dates from 5 December and no longer matches the viewer:
- It shows the old four-line intro that was cut today, and no method section.
- It is in the light theme on a black page.
- It shows the modern `##` notes, with raw HTML tags, that the viewer now leaves out.
- It is a desktop layout shrunk to phone width, so the code, the point of the picture, cannot be read.

Take it at phone width instead: one egg, its note and the lit line. Update the alt text to match.

**Phone links:** the caption link and the boxed "Open the easter-egg viewer on its own page" go to the same viewer, one directly under the other. Keep the box and make the caption plain text. "Read all 54" would be a better label.

**Desktop frame:** at 1,300 pixels it leaves an empty area under the Previous and Next buttons, and it pushes "How long a joke flew" well below the first screen. Try about 1,100.

## 6. Standalone and series fit

It stands alone, and it is the easiest entry point in the series for a cold reader. Do not merge it. The table sits close to "Frequent Flyers", which owns code carried between missions, but following jokes is a fresh use of that idea.

The GitGalaxy plug is the right size: one link.

## 7. Rights, legal and fact-check readiness

Rights risk looks low: the quotations are all short.

- **Missing source:** egg 1 says "Burn, baby, burn" was DJ Magnificent Montague's catchphrase and became the slogan of the 1965 Watts riots. That is the most sensitive outside claim on the page, and Sources has nothing for it. Add one.
- **Named people:** the notes credit Hugh Blair-Smith with the assembler, and Peter Adler and Don Eyles with the ignition code. Sources should support both.
- **Quotes:** the checker passes on the post, 11 verified and 0 failed. I did not check the viewer's notes line by line.

## 8. Line edits

1. "No comment went into the rope" → "No comment flew". "Rope" is not explained on this page.
2. "so each one has a flight record" → "so each one can be traced". Otherwise it contradicts the sentence's own opening.
3. Heading "How long a joke flew" → "How long a joke lasted", for the same reason.
4. "Claude organized the comments into the four groups" → "Claude sorted the best of them into four groups". Only 34 comments are shown, not the whole stream.
5. "searched the code for unique name assignments" → "searched the code for odd routine and variable names". The current wording is jargon, and it hides where 20 of the 54 came from.
6. "validated the placement of each extraction against the source" → "checked each line against the source".
7. Table, "both spacecraft": each row links only one listing. Link both, or drop the phrase.

## 9. Still open before I would schedule it

**Must do:** the new phone picture, line edits 1-3, and a source for egg 1. The rest is worth doing but would not hold the post. Dropping OCCULT and HACK is the owner's call.
