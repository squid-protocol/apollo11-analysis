---
title: "The People in the Code"
subtitle: "What did the programmers leave of themselves in code that had to work?"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 10; series post 12). Planning copy, kept in the repo.
Frame: blog/outlines/series-frame-2026-12-05.md (trial branch series-frame-trial); this post serves the "people" thread.
Owner brief (2026-12-03): an interactive piece; highlight the humanity: programmers leaving their personality
(childish joke, grandiose quote, apparent stream of consciousness, snark) in the very core of the project.
The viewer IS the post: keep the prose short around it. The "weight of it" eggs and the 1201/1202 entries moved out
(to posts 1, 6 and 8; their egg numbers are retired, see MOVED in tools/eggs_data.py). Never renumber eggs: links use #egg-N.
Rebuild the viewer: python3 -I tools/eggs_data.py <dir with src_*> eggs/eggs.json, then replace __DATA__ in eggs/template.html -> eggs/index.html.
Conventions: AGC quotes copied exactly from the Virtual AGC transcription (typos kept, [sic]) with their lines; "EDITOR" notes come out before publishing.
-->

<p class="track">The record · 4 of 4</p>

> **Draft.** Every quote below comes from Luminary 099 (lunar module) or Comanche 055 (command module), the programs that flew on Apollo 11. Every easter egg in the viewer opens on its line in the source.

## Written by people

Adler and Eyles signed the code that lights the lunar module's engine. Its header says so, "(NOTA BENE) IS MAINTAINED BY ADLER AND EYLES", and adds the motto of the Order of the Garter, "HONI SOIT QUI MAL Y PENSE". It also carries a Latin warning to anyone tempted to touch it, "NOLI SE TANGERE" [sic], a garbled "touch me not". The program's table of contents lists that code as "BURN, BABY, BURN". A few files away, in the code that lands the spacecraft, a programmer marked a call "TEMPORARY, I HOPE HOPE HOPE". It flew to the Moon.

The Apollo flight programs were tested in simulation before every flight and then woven by hand into rope memory that could not be changed after launch. And they are full of people. You find them in the comments and the names, in the margins of the code that had to work. A few signed their work, as Adler and Eyles did. Everything else they left falls into four voices.

## Four voices

**Childish jokes.** The restart code empties the computer with routines called ENEMA, KLEENEX and MR.KLEAN, and drops back to the idle program, P00, through GOTOPOOH. The engine-burn program says "HELLO THERE." when you enter it and "GOODBYE.  COME AGAIN SOON." when you leave. Two counters in the landing's approach phase, P64, are named [ELVIRA and ZERLINA](../eggs/index.html#egg-69), probably after the women Don Giovanni chases in Mozart's opera. <!-- UNVERIFIED (fact-check 2026-12-03): no source names Mozart; keep "probably". Eyles's LUMINARY Memo #139 names an offline revision "ZERLINA revision 3", so the name was used beyond these counters. -->

**Grand quotes.** The keyboard-and-display code [quotes Shakespeare](../eggs/index.html#egg-52): "IT WILL BE PROVED TO THY FACE THAT THOU HAST MEN ABOUT THEE THAT USUALLY TALK OF A NOUN AND A VERB". The crew talked to this computer in verbs and nouns. The credit line reads "THROUGH THE COURTESY OF THE AUTHORS". Its citation, "HENRY 6, ACT 2, SCENE 4", is off by two acts: the line is from Act 4, Scene 7 of *Henry VI, Part 2*.

The abort path passes through WHIMPER, as in T. S. Eliot's "not with a bang but a whimper", and the routine that watches the commander's hands during the landing explains itself with "THE PHILOSOPHY OF GUILDENSTERN". That philosophy is the rule for handing the landing between computer and commander when he moves the throttle or attitude switch. The routine's first two lines are labeled GUILDEN and STERN, one of Hamlet's courtiers split in two.

**Thinking out loud.** Some comments read as if typed mid-thought. "6,5, AND LAST BUT NOT LEAST (PERHAPS NOT / IN IMPORTANCE ANYWAY. BIT 4" never closes its parenthesis. "HOPEFULLY ?GUIDSUB DID NOT / CLOBBER RATT1 AND VATT1". "BETTER THAN A NOOP, PERHAPS". The plan for sharing the computer's 2,048 words of working memory is full of hunches: "THESE PROBABLY CAN SHARE MID-COURSE VARIABLES."

**Snark.** ["THIS MAY LOOK BAD BUT LET:S SEE YOU DO / BETTER IN TIME OR NUMBERR [sic] OF LOCATIONS"](../eggs/index.html#egg-64). A section header for the landing guidance's helpers: "TRASHY LITTLE SUBROUTINES". A gain in the landing guidance labeled "NUMERO MYSTERIOSO". And, addressed to the astronaut over the display of the landing site, "NOW LOOK WHERE YOU ENDED UP".

## Read them yourself

[GitGalaxy](https://github.com/squid-protocol/gitgalaxy), the code scanner behind this series, reads a program's comments as a stream of their own, apart from the code. The candidates for this list came out of that stream, for both programs. Each one that made the list was then checked on its line in the source.

<figure class="narrow-only">
<a href="../eggs/index.html#egg-52"><img src="img/10-eggs-still.png" alt="The easter-egg viewer open on egg 52, Shakespeare on nouns and verbs: a list of 54 eggs sorted into four voices on the left, and on the right the lunar module's keyboard-and-display code with line 226, 'THE FOLLOWING QUOTATION IS PROVIDED THROUGH THE COURTESY OF THE AUTHORS', lit, above the quotation and its 'HENRY 6, ACT 2, SCENE 4' citation."></a>
<figcaption>The easter-egg viewer, open on the Shakespeare egg. <a href="../eggs/index.html#egg-52">Open the viewer full screen</a> to click through all 54.</figcaption>
</figure>

<iframe class="wide-only" src="../eggs/index.html" title="The people in the Apollo 11 code: easter-egg viewer" style="width:100%;height:1300px;border:1px solid #ccc;border-radius:8px"></iframe>

[Open the viewer full screen](../eggs/index.html). Pick a voice, click through, or press "Surprise me". Each egg shows the lines around it, so you can see what the joke sits next to.

## How long a joke flew

No comment went into the rope, but the comments stayed in the listings, release after release. So each one has a flight record. We looked for the lines above in every surviving program, from Apollo 8's to the last. Six of the fifteen survive only as reconstructions, whose comments were copied from a neighboring version. The record below counts only the nine typed from original printouts: four for the command module and five for the lunar module.

| Comment | Earliest listing that has it | Latest listing that has it |
|---|---|---|
| Shakespeare on nouns and verbs | Apollo 8, command module ([Colossus 237](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L177)) | Apollo 15-17, both spacecraft ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L184)) |
| "THIS MAY LOOK BAD BUT LET:S SEE YOU DO" | Apollo 8, command module ([Colossus 237](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/RESTARTS_ROUTINE.agc#L288)) | Apollo 15-17, both spacecraft ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/RESTARTS_ROUTINE.agc#L293)) |
| "NO ROOM IN THE INN" | Apollo 8, command module ([Colossus 237](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/WAITLIST.agc#L326)) | Apollo 15-17, both spacecraft ([Artemis 072](https://github.com/virtualagc/virtualagc/blob/b2608ca/Artemis072/WAITLIST.agc#L338)) |
| "HELLO THERE." and "GOODBYE.  COME AGAIN SOON." | Apollo 10 ([Luminary 069](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L881-L902)) | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/BURN,_BABY,_BURN_--_MASTER_IGNITION_ROUTINE.agc#L923-L949)) |
| "TRASHY LITTLE SUBROUTINES" | Apollo 10 ([Luminary 069](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1224)) | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1608)) |
| "KLUMPP SAYS GIVE UP AFTER EIGHT PASSES" | Apollo 10 ([Luminary 069](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1200)) | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L1582)) |
| "NUMERO MYSTERIOSO" | Apollo 11 ([Luminary 099](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L676)) | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L721)) |
| "TEMPORARY, I HOPE HOPE HOPE" | Apollo 10 ([Luminary 069](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L173-L174)) | Apollo 13 ([Luminary 131](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary131/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L187-L188)) |
| "BETTER THAN A NOOP, PERHAPS" | Apollo 10 ([Luminary 069](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/SERVICER.agc#L923)) | Apollo 11 ([Luminary 099](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/SERVICER.agc#L906)) |
| "MANIC RR CDUS" | Apollo 12 ([Luminary 116](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary116/T4RUPT_PROGRAM.agc#L1280)) | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/T4RUPT_PROGRAM.agc#L1322)) |

The oldest are the ones in the shared system code. The Shakespeare passage, the dare in the restart code and "NO ROOM IN THE INN" are in Apollo 8's command module listing, from 1968, and in the last listings of both spacecraft. They are in every one of the nine.

The lunar module's jokes are in its earliest typed listing, Apollo 10's, where the ignition routine already says hello and goodbye. One arrived for the first landing. Apollo 10's listing has neither "NUMERO MYSTERIOSO" nor the gain it labels. Apollo 11's has both, and so does the program that flew Apollo 17.

Two of the doubts were shorter-lived. "BETTER THAN A NOOP, PERHAPS" is gone from Apollo 12's listing. "TEMPORARY, I HOPE HOPE HOPE" lasted four listings; the last section follows it.

The alarms of Apollo 11 left a comment of their own. "MANIC RR CDUS" first appears in Apollo 12's listing, in the fix for the radar counters that had stolen the computer's time during the landing ([Program Alarm](04-program-alarm.md)), and it stays.

The last lunar module program added a new one. Beside a line in the landing guidance that sets a phase number, [Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L204) asks: "***DOES ANYONE SEE ANY NEED FOR THIS?***" It is in no earlier listing.

## Shared along with the code

Many of these lines flew in both spacecraft. The Shakespeare passage, MR.KLEAN, "HUGH BLAIR-SMITH WARNS US", the apology "SORRY." and the dare in the restart code all appear in the command module's program as well as the lunar module's. The two spacecraft shared most of their system code (see [Two Spacecraft, One Program](11-two-spacecraft-one-program.md)), and the jokes came with it.

## Signed and unsigned

None of this was needed to fly, and none of it went into the rope; the assembler dropped every comment before the wires were woven. In a program where every word had an owner and every bit a price, the margins were the one place with no budget. The programmers spent that freedom on their names, their reading, their doubts and their tempers. Eyles, who signed the ignition code with Adler, also owned up to its "stupid coding" in a memo of June 1969 ([The Bugs That Flew to the Moon](17-the-bugs-that-flew.md)).

The unsigned "TEMPORARY, I HOPE HOPE HOPE" sits on a call to `STOPRATE`, which tells the autopilot to stop turning the spacecraft as the landing enters its final, vertical phase ([Luminary 099, landing guidance equations, lines 187-188](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L187-L188)). The call and its comment are already in the surviving listing of Apollo 10's program, and still there in the one released for Apollo 13. Apollo 14's program, rebuilt by Virtual AGC to match its flown memory, no longer makes the call.

---

**Next:** [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md)\
One automatic check raises 1,332 warnings on the program that landed, because MIT stacked whole sections of working memory on top of one another on purpose.

## Before publishing

- [x] 2026-12-05 text-dump pass: "Grand quotes" split (Shakespeare; then Eliot and Guildenstern), the Guildenstern rule described without program numbers (checked against LUNAR_LANDING_GUIDANCE_EQUATIONS 140-142); Eyles's memo clause moved into "Signed and unsigned"; STOPRATE described in plain words (checked against DAP_INTERFACE_SUBROUTINES 129-141).
- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: "NOLI SE TANGERE" marked [sic] with a gloss (the source spells it so); one clause ties the file to Eyles's "stupid coding" memo in The Bugs That Flew; GUILDEN/STERN explained (the two labels and the P66/P67 rule checked in the landing guidance file); Shakespeare's mis-cited act and scene moved into the text; "the rest" sentence clarified; closing recap triplet and the replayed Adler-and-Eyles sentence cut, now ends on the life of the "TEMPORARY" call (comment and call present in Luminary 069, 099, 116 and 131; call absent from the checksum-matched Luminary 178 reconstruction); footer no longer quotes 14's opening or says "the series turns" (hooks 14's middle, the 1,332 memory warnings); rejected: none.
- [x] 2026-12-05 three-track pass: opens on the people (Adler and Eyles signing the ignition code, header quotes rechecked against Luminary099 BURN, BABY, BURN lines 73-81; the table-of-contents title moved after them); closing keeps the no-budget margins, Adler and Eyles and the unsigned "HOPE HOPE HOPE" line, and now lands the record track's question once in its own words; teaser to Would Modern Tooling written (the alias check flagging ZOOM).
- [x] 2026-12-04 proofread (blog/reviews/proofread/post12-the-people-in-the-code-2026-12-04.md): 1 correction; "bracket" to American "parenthesis"; every quoted comment found in the source by hand; closing lines left for the owner.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post12-the-people-in-the-code-2026-12-04.md): dropped the "woven into the rope" claim for comments, cut the "credits file" and "cold arithmetic" setups and "That tells you something", split the Garter and Shakespeare sentences, "easter egg" named, Two Spacecraft link fixed.

- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): dek is the post's question; BURN, BABY, BURN opening kept (12 owns it); Adler and Eyles carried from the opening to the close; "Why it matters" moral and the placeholder closing line cut; ends on the unsigned "HOPE HOPE HOPE" programmer, then the Next footer to post 13.
- [x] Pick the deep-linked eggs (EDITOR note above) and link them.
- [x] 2026-12-05 figure added: img/10-eggs-still.png (the egg viewer open on egg 52, Shakespeare; shown on phones and in print in place of the iframe); prose links eggs 52, 64 and 69.
- [ ] ELVIRA and ZERLINA: the Don Giovanni reading is ours ("probably"). Look for an MIT recollection that names the source before saying more.
- [ ] WHIMPER and Eliot: same; keep "as in", not "named after", unless a source says so.
- [x] Source settled (owner, 2026-12-03): Virtual AGC b2608ca. The viewer was rebuilt from it and every egg re-verified; post 08's line numbers already match.
- [ ] Decide which "both programs" examples to name; the viewer's "also in" line lists every one.

## Sources

- Terms used across the series: [glossary](methods/glossary.md); how the series measures and quotes: [methods](methods/index.md).
- Apollo 11 flight programs Luminary 099 and Comanche 055, Virtual AGC transcription ([virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca, the series source), as shown in the viewer with file and line.
- William Shakespeare, *Henry VI, Part 2*, Act 4, Scene 7 (Cade to Lord Say). The program's own attribution says Act 2, Scene 4; Virtual AGC's transcriber notes the correction in the file.
- T. S. Eliot, "The Hollow Men" (1925): "This is the way the world ends / Not with a bang but a whimper."
- W. A. Mozart and L. Da Ponte, *Don Giovanni* (1787): Donna Elvira and Zerlina.
