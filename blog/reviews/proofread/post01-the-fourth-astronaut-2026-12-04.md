# The Fourth Astronaut: proofread (2026-12-04)

File: `blog/06-the-fourth-astronaut.md`. One pass, fresh reader. 8 corrections. The prose was already clean; most changes are consistency.

Checks after editing: `check_quotes.py` 19 verified, 0 failed (same as before). `sentence_stats.py` before 210 sentences, mean 16.0, grade 7.6, nom% 1.7, th/it 0.37; after 210, 16.0, 7.6, 1.7, 0.36 (no worse). Links: none lost. Numbers: only "3" and "6" left as digits, because they are now spelled "three" and "six" (same values).

## Corrections made

### Typos
None found.

### Grammar
- L465, tense slip and repeated phrase: "with program alarms 1202 and 1201 on the way down. … On the way down the landing radar measured the real height above the surface, and the computer blended the radar's readings" -> "… The landing radar measures the real height above the surface, and the computer blends the radar's readings". The flight walk is in the present tense; "on the way down" was in two sentences in a row.

### Punctuation
- L510: a doubled blank line before "After eight days" reduced to one.

### Consistency
- L93: "about 3 times … about 6 times" -> "about three times … about six times", to match "almost three times" in the opening (L26), the same comparison.
- L440: "While the rocket's last stage coasts" -> "While the third stage coasts". The sentence before calls it "the Saturn's third stage"; a second name for the same stage reads like a different object.

### Clarity (acronyms never expanded in the post)
- L440: "The push toward the Moon (TLI):" -> "The push toward the Moon:"
- L461: "Into lunar orbit (LOI):" -> "Into lunar orbit:"
- L492: "Heading home (TEI):" -> "Heading home:"

Each acronym appeared once, unexpanded (the glossary that expands them is in an HTML comment, not on the page). I first expanded them ("trans-lunar injection, TLI"), which added three jargon nouns and nudged the sentence stats worse, so I cut them instead: the plain label already says what the phase is. If the owner wants the NASA names on the page, expand them rather than restore the bare acronyms.

### Slop clusters
None found. The opening questions and the closing "let go" line are listed in the checklist as owner calls already made; left alone.

## Left alone, for the owner

- L261: the listing's assembly stamp is given as "16:27 on 14 July 1969", in 24-hour time with no zone. Everywhere else the post uses "9:32 AM" style in US Eastern. If the stamp is Cambridge local time (EDT), "4:27 PM" would match the series; I did not change it because the zone is not stated.
- L440: the paragraph switches tense ("fires", then "coasted … could have steered", then "coasts"). The past conditional is deliberate (the crew did not use it), so I left it, but the paragraph still has two "While … coast(s)" sentences close together. Cutting "Comanche 055 describes it below." plus the paraphrase after it would leave the code block to speak; not done because it is a structural choice.
- L496: "1,000 feet per second" while the coast corrections use "ft/s" (L457, L494). Both are readable; not changed.
- L134: "Apollo 11 actually flew four digital computers." "Actually" is clutter by the lexicon, but here it marks the turn from "two computers" to four; kept.
- L486: the EDITOR comment refers to a "best part of reading the source" line that is no longer in the text (L484 reads "Comments like this were written for the colleague at the next desk."). The comment may be stale.
- Note: while I worked, `blog/11-two-spacecraft-one-program.md` also showed changes in `git diff`; they are not mine (another session, presumably).

## Reader test

1. How small was the computer, in terms I know? Yes: section 1, the emoji comparison, the kilobyte squares and the log chart.
2. Who built it and wrote its programs? Yes: section 2 (MIT, Raytheon, Hamilton) and section 5 (the rope weavers).
3. How did the crew tell it what to do? Yes: section 6 (verbs, nouns, V99/PRO) and the fold-out picker.
4. What was it doing at each moment of the flight? Yes: section 7, twelve numbered phases with program numbers.
5. How could programs that small fly to the Moon, and what if the computer was wrong or failed? Partly. The four tricks list (section 1) answers "how small"; on failure, the post mentions the AGS backup and Houston's tracking (section 3) and points to posts 7 to 9, but does not itself say what happened when the computer restarted (the alarms are deferred to Program Alarm). That is the outline's choice (one home per fact); reported, not added.

## Content notes

- L107: "about 40,000 additions a second (one every 23.4 microseconds)". 1 ÷ 23.4 µs is about 42,700; "about 40,000" is a fair rounding, flagged only so the owner knows it rounds down.
- L463: DOI at 101:36:14 is "about an hour and a half" after undocking at 100:12:00; the gap is 1 h 24 min. Fine as "about", noted.
- Nothing else looked off. Facts, numbers, quotes and links unchanged.
