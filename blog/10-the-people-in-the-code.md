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

<figure class="narrow-only">
<a href="../eggs/index.html#egg-52"><img src="img/10-eggs-still.png" alt="The easter-egg viewer open on egg 52, Shakespeare on nouns and verbs: a list of 54 eggs sorted into four voices on the left, and on the right the lunar module's keyboard-and-display code with line 226, 'THE FOLLOWING QUOTATION IS PROVIDED THROUGH THE COURTESY OF THE AUTHORS', lit, above the quotation and its 'HENRY 6, ACT 2, SCENE 4' citation."></a>
<figcaption>The easter-egg viewer, open on the Shakespeare egg. <a href="../eggs/index.html#egg-52">Open the viewer full screen</a> to click through all 54.</figcaption>
</figure>

<iframe class="wide-only" src="../eggs/index.html" title="The people in the Apollo 11 code: easter-egg viewer" style="width:100%;height:1300px;border:1px solid #ccc;border-radius:8px"></iframe>

Pick a voice, click through, or press "Surprise me". Each egg shows the lines around it, so you can see what the joke sits next to.

The comments were found with [GitGalaxy](https://github.com/squid-protocol/gitgalaxy), my code scanner. It extracts a program's comments as a stream of their own, apart from the code. Claude then sorted them into the four voices and searched the code for unusual routine and variable names.

## How long a joke flew

No comment went into the rope, but the comments stayed in the listings, release after release, so each one has a flight record. This table follows a few of them through the nine surviving programs that were typed from original printouts.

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
| "DOES ANYONE SEE ANY NEED FOR THIS?" | Apollo 15-17 ([Luminary 210](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary210/LUNAR_LANDING_GUIDANCE_EQUATIONS.agc#L204)) | the same listing |

---

**Next:** [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md)\
One automatic check raises 1,332 warnings on the program that landed, because MIT stacked whole sections of working memory on top of one another on purpose.

## Sources

- Terms used across the series: [glossary](methods/glossary.md); how the series measures and quotes: [methods](methods/index.md).
- Apollo 11 flight programs Luminary 099 and Comanche 055, Virtual AGC transcription ([virtualagc/virtualagc](https://github.com/virtualagc/virtualagc), commit b2608ca, the series source), as shown in the viewer with file and line.
- William Shakespeare, *Henry VI, Part 2*, Act 4, Scene 7 (Cade to Lord Say). The program's own attribution says Act 2, Scene 4; Virtual AGC's transcriber notes the correction in the file.
- T. S. Eliot, "The Hollow Men" (1925): "This is the way the world ends / Not with a bang but a whimper."
- W. A. Mozart and L. Da Ponte, *Don Giovanni* (1787): Donna Elvira and Zerlina.
