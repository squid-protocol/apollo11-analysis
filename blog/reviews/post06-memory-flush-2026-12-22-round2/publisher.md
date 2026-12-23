# Publisher review, round 2: "Landing on the Moon during a Memory Flush" (f14d1dd)

## 1. Decision
**Run with changes.** The restructure worked: plan, cause, test, verdict is a real story, and putting the plan before the alarms gives a familiar story a fresh angle. Two claims at the center of the new material go further than their sources (section 7), and the piece is still about 450 words too long. Fix the claims before publication. The cuts are one short editing session.

## 2. Headline and dek
Keep both. The title pays off in step 2 ("Flush"), and the dek's question is answered in the last paragraph. Note that the post says every stored number survived, so what was flushed was the queue. The opening's "flushed its queue of jobs" makes that clear early enough.

Alternatives, only if the owner reopens it: "The Plan for a Full Computer"; "What Apollo 11's Computer Did When It Ran Out of Room".

## 3. The first 100 words
They earn the click: a voice, a code, an altitude, one line of source. No rewrite. The lead-in is now fast enough in the opening (about 250 words to the first heading, excluding the draft note) and still slow after it. The landing section begins about 1,120 words in, just past halfway. With the cuts below it begins at about 930.

## 4. Structure
**Does one idea carry?** Mostly.
- Title, dek, opening, plan section and the P63/P64/P66 subheads all serve it. "The plan works / buys time / Armstrong takes the load off" is the best structural change in the draft.
- It drops in "What filled the slots", where the electrical cause gets 120 words in one paragraph and the plan vanishes. End that section on the plan: the slots are full, so step 1 fires.
- It drops again in "Watch it happen" and "Afterward", which sit between the climax and the verdict. Shorten both. Keep their order.
- The last paragraph returns to the idea and to the cockpit. Good ending.

**Is the plan section in the right place?** Yes: after the hook, before the cause. At about 530 words it is some 100 too long. The list and the two halves (machine, people) are right. The modern-software paragraph and Chaos Monkey are the detours.

**Cut list, in priority order.** My count of the reading path is about 2,210 words (no folds, code, footnotes or alt text; captions and draft note included). Savings are approximate and taken from the caller's 2,270.

| # | Cut | Saves |
|---|---|---|
| 1 | "Picture two clocks" paragraph: keep the mismatch, the 13%, and "never corrected". Move "frequency locked" / "phase synchronized" into the counters fold (the myths fold already repeats it). Cut the Eyles "With a 10% margin" quotation, which restates the sentences around it. | 85 |
| 2 | "Watch it happen" and both figure captions. The replay caption and the paragraph both explain the 1201 mismatch, and the fold does it a third time: say it once in the body. Spare-time caption: keep the first two sentences and "Levels are Eyles's estimates." | 90 |
| 3 | "Afterward": cut the second ascent switch (telemetry altitude figures), and give the Apollo 12 fix one sentence. Post 13 (17-the-bugs-that-flew) also tells PCR 848. | 65 |
| 4 | Draft note: cut to one sentence on times and sources, and move the rest to the methods page. | 50 |
| 5 | Ending, paragraph 1: cut "Even on a good day ... I am going to restart." It repeats the opening, and it blurs the point that a normal day did not overflow. Then: "On 20 July the radar took about 13% on top, and the computer ran out of room five times." Owner's voice, so owner's call. | 45 |
| 6 | "Today the slots might be a pool of threads ..." Post 5 owns this comparison (its 503 page and load shedding), and the opening already says every computer can run out of room. | 42 |
| 7 | Four steps: merge "Say so" into "Notice", since the alarm code is recorded before the flush, and trim "however far along it was". Three steps are easier to remember. | 35 |
| 8 | Bales paragraph: cut Larson's thumbs-up and "too scared", which rest on Eyles alone and add a fourth name. | 30 |
| 9 | Chaos Monkey sentence and its source entry. Keep the Cambridge button, which is the better story. | 25 |

**Total: about 467, giving about 1,800.** Items 1-4 alone reach about 1,980. In reserve: heart rate and its footnote (15), and the question paragraph trimmed to two sentences (20).

**Do not cut:** the four-line cold open, Garman's "unknown problem", the list under the glass, Aldrin "in the dark", "could not shed load", "I am on the fence".

## 5. Visuals, interactives, pull quotes
- The spare-time chart is the key figure and is well placed. On a phone it scrolls sideways, so the caption must work alone. A shorter one will.
- The DSKY photo interrupts the turn from Aldrin to the cause. Move it up beside the "lit a warning lamp" step.
- Pull quote: "I was very much in the dark." Second choice: "the problem fixed itself."
- Ten folds and tables are a lot for the post non-programmers meet first. The NORRGMON fold is the least related to the story: move it to post 13 or the methods page.

## 6. Standalone and series fit
It stands alone. No merge or split.
- **Post 5** overlaps in "Overflow: when the queue fills" and "Load shedding": slots, checkpoints, what survives, the pile-up. A short retelling is necessary here because the introduction sends readers past post 5. The modern comparison is the only true duplicate (cut 6).
- **Date mismatch with post 5.** It says each checkpoint was a decision "made years before the landing". This post says the request came "about a year before Apollo 11", which is Eyles's date. Correct post 5.
- **Post 7** has "Decided months ahead", the same idea applied to every alarm. That is a good handoff, not a repeat. It gives alarms 1201 and 1202 one sentence and points here.

## 7. Rights, legal, fact-check readiness
Rights are fine: short attributed quotations, a public-domain photo, our own chart. Two claims **block publication**:

1. **"Nobody had told the two men in the cockpit."** The source is Aldrin alone, speaking for himself and hedged: "as best I can recall ... I was not made aware of that" (ALSJ). He also recalls "some training" in a simulation where "some things similar to this had come up". Nothing cited covers Armstrong. This is the hook's strongest line and is stated as fact about both men. "Nobody in the cockpit knew what a 1202 was" and the matching line in the last paragraph have the same problem. Suggested: "Buzz Aldrin said later that nobody had told him." Attribute the other two or cite a source for Armstrong. The later passage should carry "as best I can recall".
2. **"Nobody had ever tested an overload" against the post's own footnote.** Garman says overload was never tested "that I know of". The footnote says the rehearsal alarm was, by Kranz's account, a 1201, which is an overload alarm. An attentive reader will see a contradiction. Suggested addition: a simulated alarm tests the people, and a truly full computer is what Garman says nobody had tried. Mark that as our reading.

Related, not blocking: the post calls it a plan for running out of room, then says it was built for the unknown. Both are true, because the code wires a full set of slots to the general restart. Say so in one sentence at the top of "It was built for the unknown", or a skeptic will say the thesis was fitted afterward.

I checked the Eyles, Garman and Aldrin quotations I relied on against the downloaded texts, and their wording matches. I did not recheck the Mission Report.

## 8. Line edits
1. "For Apollo 11, the programmers ... had decided, and a team in Houston had studied their answer. Nobody had told the two men in the cockpit." → "... had studied their answer. Buzz Aldrin said later that nobody had told him."
2. "By Buzz Aldrin's account, the list never reached the crew." → "As best Buzz Aldrin could recall, nobody told him which alarms were a Go."
3. "The cause was a radar with no part in the landing." Keep. It is the best section opener here.
4. "Within a few beats every slot was taken." → add "Step one: the computer noticed." This ties the cause back to the plan.
5. "This time there was no display to drop. Everything still running was essential" → "This time there was no display to drop, and what remained was essential".
6. "The emulator is not perfect. We set its workload by hand to Eyles's figures and tuned one number to the flight, so it matches the timing of the alarms well, but it calls them all 1201, where the flight had four 1202s." → "We set its workload by hand and tuned one number to the flight. It matches the timing of the alarms well but calls all five 1201."
7. "Then Aldrin keyed in Verb 16 Noun 68, his own check on the landing radar, a display that compared ..." → "Then Aldrin called up a display, Verb 16 Noun 68, that compared ..."

## 9. Still open before scheduling
- **Blocking:** the two claims in section 7. Also remove the draft note's "Draft" label, the HTML comments and the "Before publishing" list, and retarget the `.md` links.
- **Owner's calls:** cut 5 (the owner's own paragraph), cut 8 (Larson), and the unticked subtitle item, which the new subtitle has overtaken.
- **Should do:** cuts 1-4, and the post 5 date.
