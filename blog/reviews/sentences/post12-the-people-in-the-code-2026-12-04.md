# The People in the Code: sentence review (2026-12-04)

Draft: `blog/10-the-people-in-the-code.md`. Reviewed under `blog/reviews/sentence-reviewer.md`. Prose only: the viewer, comments, "Before publishing" and "Sources" are out of scope.

## Measurements

```
file                                sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/10-the-people-in-the-code.md     45  14.0   10    9%    2%   41    69   7.2   10   1.3    7     1  0.13    0
```

The plainest post in the series: mean 14.0, median 10, grade 7.2, 9% over 30, one sentence over 40 (L20, 41). It already meets every aim. The median is low because the "Four voices" section quotes fragments as sentences, which is right for this post. Only three flags: the draft banner (L16), the Garter sentence (L20) and the closing sentence (L50, a passive with an "It was" opener). The weak spot is not length; it is the ending.

## Pass 1: vivid or murky

### Best five

1. L20 "A few files away, in the code that lands the spacecraft, a programmer marked a call "TEMPORARY, I HOPE HOPE HOPE". It flew to the Moon." A person, a place in the code, then a four-word landing.
2. L28 "The restart code empties the computer with routines called ENEMA, KLEENEX and MR.KLEAN, and drops back to the idle program, P00, through GOTOPOOH." The joke is shown, never explained.
3. L30 "The crew talked to this computer in verbs and nouns." A short line that makes the Shakespeare quote land without comment.
4. L34 "And, addressed to the astronaut over the display of the landing site, "NOW LOOK WHERE YOU ENDED UP"." The reader pictures the screen and the voice at once.
5. L32 "The plan for sharing the computer's 2,048 words of working memory is full of hunches: "THESE PROBABLY CAN SHARE MID-COURSE VARIABLES."" A number with scale, and a human hedge in 1969 capitals.

### Murkiest ten

The post is short; eight sentences need work, and two more are listed as minor.

1. **L22** "They are not in a credits file. They are in the comments and the names, in the margins of the code that had to work."
   Rewrite: "You find them in the comments and the names, in the margins of the code that had to work."
   Reason: a "not X. Y." pair (house-style tell); the first sentence adds nothing the second does not.
2. **L50** "That tells you something about how the work was done."
   Rewrite: cut.
   Reason: tells the reader there is a lesson instead of showing it; the next sentence does the showing.
3. **L50** "It was serious, and it was done by people who were tired, unsure, proud and funny, and who wrote that down next to the code that had to work."
   Rewrite: "The work was serious, and the people who did it were tired, unsure, proud and funny, and wrote that down next to the code that had to work."
   Reason: "It was ... it was done by" hides the people behind two pronouns and a passive, in the one sentence that is about them.
4. **L52** "The machine is often described as cold arithmetic in a box."
   Rewrite: cut, and end on the next line, or on one of the EDITOR alternatives (see Tells).
   Reason: a passive with no one doing the describing, set up only to be knocked down.
5. **L20** "Its header carries the motto of the Order of the Garter, "HONI SOIT QUI MAL Y PENSE", the authors' names ("(NOTA BENE) IS MAINTAINED BY ADLER AND EYLES"), and a Latin warning to anyone tempted to touch it: "NOLI SE TANGERE"."
   Rewrite: "The file's header carries the motto of the Order of the Garter, "HONI SOIT QUI MAL Y PENSE", and the authors' names: "(NOTA BENE) IS MAINTAINED BY ADLER AND EYLES". It also carries a Latin warning to anyone tempted to touch it: "NOLI SE TANGERE"."
   Reason: "Its" could be the table of contents or the program; three quotes with nested brackets in one sentence.
6. **L16** "Every quote below is copied from Luminary 099 (lunar module) or Comanche 055 (command module), the programs that flew on Apollo 11, and every egg in the viewer opens on its line in the source."
   Rewrite: "Every quote below comes from Luminary 099 (lunar module) or Comanche 055 (command module), the programs that flew on Apollo 11. Every easter egg in the viewer opens on its line in the source."
   Reason: two claims joined by "and"; "egg" is used before the reader knows what it means.
7. **L30** "The keyboard-and-display code opens with Shakespeare, attributed "THROUGH THE COURTESY OF THE AUTHORS": "IT WILL BE PROVED TO THY FACE THAT THOU HAST MEN ABOUT THEE THAT USUALLY TALK OF A NOUN AND A VERB"."
   Rewrite: "The keyboard-and-display code opens with Shakespeare: "IT WILL BE PROVED TO THY FACE THAT THOU HAST MEN ABOUT THEE THAT USUALLY TALK OF A NOUN AND A VERB". The credit line reads "THROUGH THE COURTESY OF THE AUTHORS"."
   Reason: two quotes back to back, joined by a colon; the joke of the credit line gets lost.
8. **L46** ""HUGH BLAIR-SMITH WARNS US", the apology "SORRY.", the Shakespeare passage, MR.KLEAN and the dare in the restart code all appear in the command module's program as well as the lunar module's."
   Rewrite: "The Shakespeare passage, MR.KLEAN, "HUGH BLAIR-SMITH WARNS US", the apology "SORRY." and the dare in the restart code all appear in the command module's program as well as the lunar module's."
   Reason: the list opens with two items the reader has never met; lead with the ones they have. (See Stumbles on "the dare".)
9. Minor, **L22** "The Apollo flight programs were tested in simulation before every flight and then woven by hand into rope memory that could not be changed after launch." Passive, but the actor does not matter; keep.
10. Minor, **L30** "...explains itself by "THE PHILOSOPHY OF GUILDENSTERN"." "explains itself with" reads more naturally.

### Missed awe

- **L22.** "woven by hand into rope memory that could not be changed after launch" is the strongest physical fact in the post, and it sits in a passive sentence before the turn ("And they are full of people."). Keep the two sentences adjacent and short so the contrast lands: the permanent, hand-woven machine, then the people in it. (Be careful with what was woven; see Stumbles.)
- **L46** "and the jokes came with it" is good, but the striking point (a joke written for one spacecraft also flew in the other) is behind a five-item list. Put the short claim first: "Many of these lines flew in both spacecraft." Then the list.

### Score

**4 of 5.** The four voices are almost all concrete, quoted and placed in the code; the frame around them (L22, L50-L52) tells the reader what to feel instead of showing one more thing.

## Pass 2: clarity and sentence quality

### Long sentences

- **L16** (35): split; see murky 6.
- **L20** (41): split; see murky 5.
- **L50** (29, flagged for passive and opener): see murky 3.

### Stumbles

- **"egg"** (L16, L40) is never defined in the prose; only the iframe title says "easter-egg". "Easter egg" once, at first use, is enough.
- **L46** "the dare in the restart code": the reader met "LET:S SEE YOU DO / BETTER" under Snark (L34) with no location given. Either say there that it is in the restart code, or here call it "the "LET:S SEE YOU DO BETTER" dare".
- **L46** "HUGH BLAIR-SMITH WARNS US" and "SORRY." appear nowhere earlier in the post, so they read as callbacks to nothing.
- **L46** links to `../article.md` while post 11 links Two Spacecraft as `11-two-spacecraft-one-program.md`. Not a sentence issue and not changed here; flag for the link check.
- **L50** "It survived review, was woven into the rope, and went to the Moon anyway." Comments and a table of contents do not assemble into memory words, so most of "this" was never woven into the rope. A sentence editor cannot settle it; pass it to the fact check. A safer wording keeps the flight and drops the weaving: "It survived review and went to the Moon anyway."
- **L34** "A gain in the landing guidance" uses "gain" without a gloss. A lay reader does not know it is a tuning number; gloss only if the source supports it.

### Rhythm

- L32: three quoted fragments in a row ("HOPEFULLY ...", "BETTER THAN A NOOP, PERHAPS") is deliberate and works; it reads as the voice it describes.
- L50: "None ... It survived ... That tells you ... It was serious ..." four short openers in a row, three of them pronouns. Cutting murky 2 and fixing murky 3 breaks the run.
- The four "voice" paragraphs all open with a bold label then "The ..." or a quote; that is a fine pattern for a catalogue.

### Tells

- **L22** "They are not in a credits file. They are in ..." ("not X, Y"). See murky 1.
- **L48-L52**, the "Why it matters" section, is a TED-talk lesson at the end: a heading that announces significance, "That tells you something", and a closing line built on a set-up stereotype ("often described as cold arithmetic"). The EDITOR note already lists better endings. From a sentence view, ending on a fact is stronger: "TEMPORARY, I HOPE HOPE HOPE" (it flew), or the "(SLOWLY)" note to the crew. A plain heading ("Why it survived", or none) also helps.
- **L24** "We sorted what they left into four voices." Fine; it is a signpost, not a colon setup.

### Score

**4 of 5.** Short, plain and easy to follow; three undefined callbacks (egg, the dare, Blair-Smith) and the generic close are the only places a reader stalls.

## Top five changes, in order

1. L50-L52: cut "That tells you something..." and "often described as cold arithmetic", make the people the subject, and end on a fact from the code.
2. L22: drop "They are not in a credits file." (not-X-but-Y tell).
3. L50: pass "was woven into the rope" to the fact check (comments were not in the rope); the safe version drops the weaving.
4. L46: lead with things the reader has met, and name "the dare" so it connects to L34.
5. L16/L20: split both long sentences; say "easter egg" once; make "Its header" "The file's header".
