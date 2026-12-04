# Two Thousand Words, Many Tenants: proofread (2026-12-04)

File: `blog/08-many-tenants.md`. One pass, fresh reader. 5 corrections.

Checks after editing: `check_quotes.py` 18 verified, 0 failed (same as before). `sentence_stats.py` identical before and after (122 sentences, mean 15.4, ease 62, grade 8.4, nom% 2.3). No link lost. The number check flags "1969" only because "March 1969" is now "March 1969," (the token picked up the comma; the value is unchanged).

## Corrections made

### Typos
None found.

### Grammar
- L115, misplaced modifier: "Most of the bank holds the five *VAC areas*, scratch spaces that the computer's job scheduler lends to jobs while they run, along with the restart tables." -> "Most of the bank holds the restart tables and the five *VAC areas*, scratch spaces that the computer's job scheduler lends to jobs while they run." As written, "along with the restart tables" attached to what the scheduler lends.
- L123, idiom (American English): "did not catch everything first time" -> "did not catch everything the first time".

### Punctuation
- L123: "In March 1969 rendezvous runs hit" -> "In March 1969, rendezvous runs hit". Without the comma, "1969 rendezvous runs" reads as one noun phrase.
- L125: "… comprehensive retesting." (p. 69)" -> "… (p. 69)." Every other quotation in the post closes with the citation and then a period (for example L60, L99, L117).

### Consistency
- L121: "a second one lights the OPERATOR ERROR lamp" -> "a second one lights the OPR ERR (operator error) lamp". Post 1 names this DSKY light "OPR ERR (operator error)"; the source comment at EXTENDED_VERBS.agc:130 says only "OPERATOR LIGHT", so "OPERATOR ERROR" in capitals read like a label that does not exist.

### Clarity
None beyond the above.

### Slop clusters
- L171-173 ("They kept the rules next to the names. PRM, TMP, …: the conditions sat …" / "Who else is using this word, and when? The Apollo programmers wrote the answers in the margins."): a colon setup, a rhetorical-question pivot and a closing moral within about 110 words. That is a borderline cluster. Not changed: the checklist already holds the owner's call on the "What it teaches" lessons (kept per outline; the HN review would cut them). Listed below.

## Left alone, for the owner

- "What it teaches" (L167-173): see the slop note above. If the owner trims, the question-and-answer pair at the end of L173 is the part that reads most like a template.
- L103: "Names used in the same source file … count as one tenant. The source files are large, so where two variables share a file we merge them." The second sentence restates the first and adds only "the files are large". A cut would be fine; kept because it is the stated reason for a method choice.
- "VAC area" is never expanded in this post (it is "vector accumulator" area). The brief's series term list includes "VAC area" as a name, and L115 defines it by function, so I did not expand it.
- L111: "The lab's own estimate was higher" introduces Rankin's MIT thesis. A master's thesis is not quite the lab's estimate; the checklist says "MIT's own" was already corrected once, so this wording may be deliberate.

## Reader test

1. How much working memory was there, and why was it so tight? Yes: "A very small house" (2,048 words, 4 KB, eight banks).
2. How could one word hold more than one thing? Yes: the opening (TLAND / W / AZIMUTH) and "The house rules" (EQUALS vs =, PRM / TMP).
3. How much of the memory was shared? Yes: "Who lives where" (36% and 43% of used words) and the chart.
4. Did sharing ever go wrong? Yes: "Two kinds of sharing" (anomaly reports LNY-44, -66, -81; the known conflict Apollo 11 flew with) and the Luminary 163 review.
5. How did they know two jobs would never collide? Partly. The post gives the mechanisms (phase plan, tags, a few code interlocks, review and simulation) but says itself that the rule for word E5,1610 was not traced (L139). That is stated honestly; reported, not added.

## Content notes

- L50: "More than a third of the working memory in Apollo 11's two computers was shared this way." The measured shares are 36% (LM) and 43% (CM) of words *used by name*; of all 2,048 words they are 30% and 35% (header comment). So "more than a third of the working memory" holds for the command module but not for the lunar module if "working memory" means all of it. Suggest "of the working memory the code names", or leave if the owner reads it as used memory. Not changed.
- L105: "About one used word in five or six had three or more" checks out (348 / 1,737 = 20%; 283 / 1,694 = 17%).
- L117: 1.9 to 2.7 tenants per used word for E4, E5, E7 matches the header (1.93, 2.21, 2.70).
- L145: "Thirteen lines later" checks (2176 + 13 = 2189).
