# The People in the Code: proofread (2027-01-01, commit cf58b3d)

Review only; nothing edited. Blurb fixes belong in `tools/eggs_data.py` (then rebuild `eggs.json` and `index.html`). M = `blog/10-the-people-in-the-code.md`, T = `eggs/template.html`.

## Objective fixes

### Left behind by today's cuts

1. **M20, alt text:** "sorted into four voices" -> "sorted into four groups". "Voice" is no longer used anywhere a reader can see.
2. **M20, the picture itself (`blog/img/10-eggs-still.png`) is out of date.** It shows the old intro ("... Pick a voice and click through; each egg opens the 1969 source with the line lit up"), has no method note, and prints the `##` modern notes that the viewer now hides. It is the only view of the viewer embedded for phone readers. Retake it from the current page. The alt text needs no change beyond item 1.
3. **M29, "rope" is never explained in this post.** "No comment went into the rope" -> "No comment went into the rope, the woven memory that flew". This is the one undefined term in the draft that stops a lay reader.
4. **T80, method note, "the four groups":** nothing has introduced them yet. "into the four groups" -> "into four groups".
5. **T80, "unique name assignments":** wrong word. A routine or variable name is normally unique; the 20 name entries were chosen because they are odd. "searched the code for unique name assignments" -> "searched the code for unusual names".
6. **Egg 19, BURNBABY:** "BURNBABY is also the name of a routine" -> "BURNBABY is the name of a routine". "Also" points back to egg 1, which now comes 18 entries later in the list.

### Terms and consistency

7. **"Comanche" is used bare in eggs 20, 26, 34 and 60**, and on those pages nothing says it is the command module's program. The location line glosses only the first program: "Luminary 099 (lunar module) ... also in Comanche 055". One code change fixes every entry: in `show()`, `esc(NAME[e.also.program] || e.also.program)` -> `esc(prog(e.also.program))`, which prints "Comanche 055 (command module)". Egg 34 has no "also in" line, so there: "in Comanche it is CMOONFLG" -> "in Comanche, the command module's program, it is CMOONFLG".
8. **Egg 16:** "the AGC's assembler" -> "the computer's assembler". AGC is not expanded in the viewer or the draft's prose.
9. **Egg 21:** "T.S. Eliot" -> "T. S. Eliot", to match Sources (M55).
10. **T6 and T84:** the browser-tab title says "Easter Eggs" and the list label "Easter eggs", but the draft (M20, M21, M24) says "easter-egg viewer". The capital is standard: "Easter-egg viewer". The lowercase form is also in the README table and `how-this-was-made.md`, so change all or none.

No spelling errors, doubled words, unbalanced brackets or agreement errors found in the draft, footer, buttons or 54 blurbs. The unclosed parenthesis in egg 54 is the source's own and is explained.

## Judgment calls (owner)

1. **"Egg" has lost its introduction.** The viewer says "EGG 52", "Jump to an egg" and "No egg 3", but its visible text never says "Easter egg"; on a desktop the phrase appears only in the link under the viewer. Most readers will guess. Smallest fix: summary line "How these were found" -> "How these Easter eggs were found".
2. **"Claude" is not identified** (T80). "Claude, an AI model, organized ..." would do it, at three words. This is an identification, not the deleted disclaimer.
3. **"Organized the comments into four groups"** reads as if every comment in both programs was sorted. The viewer shows 34. "Claude picked comments and sorted them into four groups" is accurate and no longer; see Content note 1.
4. **"Validated the placement of each extraction"** (T80): "checked the file and line of each entry against the source" says the same thing concretely, and covers the 20 names, which were not extracted from the comment stream.
5. **Eggs 8 and 9 repeat each other.** Both give P40AUTO, the greeting and the 21 lines. Egg 9 could be only "Twenty-one lines after the greeting, P40AUTO sees its caller out like a shopkeeper."
6. **Egg 10:** "Comments addressed straight to the astronaut. This one sits on ..." is a plural fragment introducing a single entry. "A comment addressed straight to the astronaut. It sits on ..." is smoother.
7. **Egg 69:** "'HAS ZERLINA REACHED ZERO YET?' Nobody wrote down why." The quotation interrupts, so "why" seems to refer to it. Cut the quotation, or introduce it with "One comment asks:" and move it after "why".
8. **Footer (T103)** repeats the `##` explanation already printed under each affected excerpt, and the source check already in the method note. Either sentence can go.
9. **Table (M38, M42):** "KLUMPP" and "MANIC RR CDUS" are unexplained, and neither is in the viewer. Dropping the two rows is the cheapest cure; otherwise identify Klumpp and the RR (rendezvous radar) CDUs.
10. **M27 and M29:** the heading says the joke "flew", and the next line says no comment did. It works if the contradiction is deliberate; item 3's gloss helps.

## Links

- **All internal links resolve:** the viewer with `#egg-52`, the still image, post 18, glossary, methods index, and the viewer footer's link back. Checked in both the `.md` and the built `.html`. No page in `blog/` outside reviews, and no viewer page, links to a retired egg number.
- Link text matches the target's title for post 18 and, in the footer, for this post.
- The methods link (M52) works, but the index row for this post says "none yet" (`blog/methods/index.md:44`).
- All 21 GitHub line links in the table were checked against the local source at b2608ca: each lands on the comment named. I did not open GitHub or the live site.
- `eggs/index.html` matches the template. Quote checker: 11 verified, 0 failed.

## Reader test

1. What am I looking at? **Mostly.** The intro sentence and the buttons say it; "egg" is left to be guessed (Judgment 1).
2. Who wrote these? **Partly.** Adler, Eyles and Blair-Smith are named in eggs 16 and 71. The draft names MIT only in the "Next" blurb.
3. How were they found and checked? **Yes,** in the method note, subject to fixes 4 and 5.
4. Did the jokes go to the Moon? **Yes,** M29, once "rope" is glossed.
5. What are Luminary and Comanche? **Partly.** Luminary is glossed in the location line; Comanche only on eggs 15, 18 and 33 (fix 7). The table's Colossus and Artemis are not glossed, though its Apollo numbers carry the meaning.

## Content notes (flagged, not changed)

1. **Method note versus the facts:** 34 of 54 entries are comments. Claude sorted a selection, not all the comments, and the four groups also hold the 20 names. Judgment 3 covers it.
2. **Egg 35, MOONGON:** "Readers disagree" has no source in the piece. Cutting those two words leaves the joke intact.
3. **Egg 29, OCCULT:** the blurb says the name is the ordinary astronomer's word, which undercuts its place under "Childish jokes".
4. **Sources (M53)** names only the two Apollo 11 programs, but the table also cites Colossus 237, Artemis 072 and Luminary 069, 116, 131 and 210. They are linked in place, so nothing is unsourced.

## Before publishing (proposed line)

- [ ] 2027-01-01 proofread: alt text "voices" -> "groups"; phone still retaken from the current viewer; "rope" glossed; method note "four groups" and "unusual names"; Comanche glossed in the location line; all internal links resolve.
