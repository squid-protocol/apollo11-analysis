# General reader: "Two Spacecraft, One Program" (commit 5ad3f0a)

Reading as a teacher in my 40s, on my phone, who knows the documentaries and has never programmed.

## 1. Verdict

I would finish it, but I would skim from "Same entry, a vehicle-specific body" until "What a shared base buys". I might share it with a space-loving friend for the rescue fact and the last paragraph, not for the percentages.

## 2. Where I got lost or bored

- **Too many percentages for one idea.** In the body, "how alike" is two-thirds, about half, 81%, 97%, 90%, 89%, 89% again (inside parts), 70%, then 48% and 47%. The bracket "(The 81% above is lower because it counts both programs' unique links together: 1,861 of 2,297.)" is where I gave up checking.
- **"wired almost the same way"**, then a baseline where 19 in 100 differ instead of 3. That sounds like six times more different, so "almost the same" felt odd. Tell me how to feel about 81%.
- **"Same entry, a vehicle-specific body"** and **"reached differently"**: these headings are for programmers. The turning speeds under the first one are easy and interesting, but the heading hides them.
- **Group 3, the "doors".** I understood the image but not why it matters to an astronaut. Most boring part.
- **Group 4, the `STCALL` code.** It is outside a fold. I skipped both blocks. The sentence after them was enough.
- **"The whole programs, drawn"** comes after the viewer, which felt like the end. I had to scroll back to remember Figure 2.

**Terms I didn't know:** conics, integration, interpreter (explained only as a "vector-math language"), thrust-vector control, telemetry, uplink, S-band, gimbal lock, Kepler's equation, powered flight, "verbs and nouns" (never explained here), P20-P25 and the other P-numbers, `LOCSKIRT`, and "commit b2608ca" in the first box.

## 3. The moments that worked

- *Columbia* could come and get *Eagle*, and Houston read Collins the rescue burn times two hours before landing. Best moment in the post. It is buried in the middle of a long paragraph after a table.
- "The first four rows are an operating system: something to schedule the work, something to recover when it goes wrong..." Now I understood the table.
- The lunar module could turn five times faster.
- "A crewman who could work the computer in one spacecraft could work it in the other."
- "Only *Columbia*'s came home."

## 4. The opening

Clear, not gripping. Two ships, two jobs, three questions: I knew what I was getting. But "what is unique between them suggests unique functionality" is stiff and says little. The draft box with a commit number is a cold first line. The rescue fact would hook me.

## 5. Code, tables and figures

- **Figure 1 (circles):** understood at once. Best figure.
- **Figure 2 (core map, new):** I understood the message in a few seconds: lots of green, little red. The headings "Same wiring: 90%" and "Unique wiring: 10%" do the work. Problems:
  - The two green drawings look identical, because they are. I spent time hunting for a difference. Say "a and c are the same on purpose" or draw it once.
  - Dot colors clash with line colors. "Orbit math" dots are green and "Restarts and alarms" dots are red, so I first thought they meant "same" and "unique".
  - I could not see "most of them run between the parts, not inside them". Lines inside a cluster are hidden under the dots.
  - On a phone, four panels with small grey labels means sideways scrolling or squinting.
- **Figure 3 (48 bars):** I read the title and the top and bottom, and skipped the middle. Names like "T4RUPT Program" and "Rtb Op Codes" mean nothing to me. The white background beside dark figures is jarring. Also, the text says "Most of the files near the top belong to the operating system", but by my count of the 19 blue bars only about 8 are on your list; the others are orbit, alignment, telemetry and small mission files. Please check that.
- **Figure 4 (whole map, new):** understood, and the better picture of the two. The white middle is "what makes each ship itself", which is the whole post in one image. But both middles look like similar white blobs, and nothing says what is in them. Label them: re-entry and autopilots on one side, landing and ascent on the other. The thick red band to "Jobs and timers" is the most striking thing there and the text never explains it.
- **Tables:** the eight-part table is good, but four columns are tight on a phone. The size table I skimmed.
- **Code:** skipped all of it. Folds are right for it. The viewer is not for me on a phone; 1,100 pixels tall is a lot to scroll past.

## 6. Length

I would have stopped at group 3. "What a shared base buys" is the payoff, and it comes after the doors, the code, the viewer, another map and a counting section.

## 7. Claims asserted rather than shown

- "A fault understood in one computer's operating system was understood in the other's." Sensible, but no example of it happening.
- "A crewman who could work the computer in one spacecraft could work it in the other." Same: did an astronaut say so?
- The title says "One Program", but about half the code is different. The subtitle does not settle that.
- "What an Apollo spacecraft could do" is strong: landing and re-entry were also things Apollo spacecraft could do.

## 8. Top 5 fixes

1. **Move the rescue story up**, into the opening or its own short section.
2. **Keep three similarity numbers in the body** (two-thirds of routines, half the code, nine in ten links or 81%, not both). Put the rest in a fold.
3. **Fold the group 4 code and shrink group 3 to two sentences.** Retitle groups 2 to 4 in plain words, such as "Same job, different turning speeds".
4. **Put Figure 4 right after the differences, before the viewer**, label its middle with the real jobs, and explain the red band to "Jobs and timers".
5. **Fix Figure 2's colors** (no green or red dots), and say that a and c are meant to match. Check the "near the top" sentence under Figure 3.
