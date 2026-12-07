# HN skeptic review: "My Closing Thoughts, in the Margins" (20-closing-thoughts.md, c3b0cdc)

Read against proof texts 02, 03, 04, 06, 07, 08, 10, 13, 15 and how-this-was-made.md.

## 1. The top comment I'd write

> The series is good because it quotes line numbers. This last post is the one where the author is supposed to talk, and about a hundred words of it sound like him: the race car, "sheer will and stubbornness", "we've shielded ourselves from the math". The rest is an LLM tidying those into seven headed sections with a bow. Also, a signed, dated anomaly report for each known bug is the cautious NASA, not the opposite of it. I'd rather read the hundred words and his actual answer to "would you have signed off".

It is a recap with a bow. The post says so itself ("It adds no new facts"), and the one new thing it could say, the sign-off verdict, is still an empty OWNER note.

## 2. AI tells

**Paragraph openers** (12 prose paragraphs): 3 short flat topic sentences in the last three sections ("Some things look the same." / "The code told me what was decided." / "Apollo 11 landed nearly sixty years ago."); 3 "This ..." verdicts ("This teardown showed me", "This was a show of", "This post is"); 1 expectation-then-reveal ("I expected ... What I found"); 1 generality ("Programming has changed a lot"); 1 anecdote; 2 plain facts; 1 question. Only the "Twenty-five faults" paragraph opens on something concrete mid-post.

| Phrase | Tell | Plainer |
|---|---|---|
| "It flew to the Moon. The comment did not." | Two-beat antithesis for a drum hit. Post 13 already used "It flew to the Moon." on the same line, so it is also a reused punchline. | "The call flew; the comment stayed in the listing, because the assembler dropped comments." |
| "so the hope stayed behind on paper" | Cute button on a paragraph that had already ended. | Cut. |
| "Most of what I learned in this teardown came from those margins. This post is my own note in them." | Thesis sentence plus title callback. Also untrue of a series built on counts and scans. "Margin" appears five times in 620 words. | Cut both, or: "The comments are where I kept ending up." |
| "how impressively difficult it was to get this spacecraft to do anything, let alone go to the Moon" | "let alone" inflation bolted onto the owner's phrase. | "This teardown showed me how impressively difficult all of it was. Hurdle after hurdle." |
| Heading "Hurdle after hurdle" then "It was hurdle after hurdle."; heading "Red-lining a race car" then the same words 15 words later | The owner's phrase is spent as a heading, then repeated. | Drop the headings; let the phrases land once, in a sentence. |
| The five bullets | Each is **Bold label.** + one sentence + link: a slide. Five matching shapes, and it is the post-by-post recap the outline forbade. | Two sentences of prose with the two hurdles that surprised him most. |
| "I expected the cautious NASA we have come to know. What I found was more like" | Setup-reveal pseudo-cleft. It also changes his word: the notes say "come to expect". | "I expected the cautious NASA we've come to expect. This was red-lining a race car." |
| "It was not carelessness, because the limits were written down too." | "Not X" rebuttal of an objection nobody raised; the drafter hedging the owner's image back to safety. | Cut. If he believes it: "They wrote the limits down, too." |
| "The computer was allowed to give up on its own work and never on the engine" | Aphorism symmetry. | "Out of tries before ignition, it quit. With the engine lit, it lit a lamp and tried again." |
| "Floating-point hardware, libraries and languages"; "the fixed-point numbers, the memory booked three times over, the program woven into wire"; "Eyles's memos, Margaret Hamilton's account, the crew's own words" | Three triplets in 150 words, one after a colon. | Name one or two each time. |
| "I did not appreciate that until I watched people work without them" | A feeling invented for the author. He read listings; he watched nobody. | His words, or cut. |
| "We still deal with time the way they did, and we still recover the way they did, and both demand the same architecture." | Anaphora built from a loose, human note. His version ("how we deal with time and recovery and the architecture that requires") is better because it is not polished. | "Some things look the same: how we deal with time, how we recover, and the architecture that takes." |
| "Work is ranked by priority. Memory is owned before flight. A watchdog forces a restart..." | Staccato three-beat list. | One sentence. |
| "No new language has made any of that easy." | Mic-drop closer; flattens post 15's hedged version. | Cut or keep post 15's wording. |
| "The code told me what was decided. It rarely told me why." | What/why antithesis; the stock LLM closing-reflection move. | "The code rarely says why." |
| "which is why I kept going back to the margins" | Summary callback. | Cut. |
| Headings "What changed / What stayed / What the code could not tell me" | Parallel "What" trio; seven headings for 620 words, one of them over two sentences. | No headings, or two. |

## 3. Method and numbers

Sourced and matching the earlier posts: 99% (post 02), Eyles's 13% (06, correctly called an estimate), 25 faults (10), the four quoted comments.

Problems:
- **"booked two and three times over"** (and "three times over" again later). Post 03 measured 623 of 1,737 words shared by two or more tenants, and 1.9 to 2.7 tenants per used word in three banks. That is about a third of the words, not all working memory.
- **"Twenty-five faults flew"** drops post 10's "by our count", and "known" replaces "reported".
- **"The hardware could not multiply two vectors, so..."** No CPU of the era did, and posts 02 and 15 say the interpreter existed to save memory. It is also the only bullet with no link.
- **"Hardware retired ... fixed-point"** drops post 15's "except on small chips". Everyone on HN who writes Cortex-M0, DSP or FPGA code will reply.
- **"We still deal with time the way they did."** Post 15's table says "Yes, and expanded" three times and "No" for hand-kept restart tables. The closing rounds all of that to "the same". The Executive ran jobs cooperatively; modern RTOSes preempt. "Memory is owned before flight" is true of flight code, not of "we".
- **The race-car thesis is assumed, and the post's own evidence argues against it**: a numbered anomaly form for every bug, a written cap on retries, designed-in restarts, a computer that asks permission. That is thin margins with careful engineering. Commenters will also say: every flight program ships with a list of known, dispositioned anomalies; and "cautious NASA" is the post-Challenger agency, whereas the 1968 one sent Apollo 8 to the Moon on the first crewed Saturn V. No baseline is given for 25.
- "A good programmer in 1969 had to be part mathematician": not measured anywhere in the series.

## 4. What earns respect

Line-level links to a pinned commit. "By Don Eyles's estimate." The plain admission that it adds no facts. The AI disclosure link. And the owner's own lines, especially carrying forward "I am not sure I would have signed off", which is the most human sentence in fifteen posts.

## 5. What to cut

The bullet list; all headings but perhaps one; the margin frame at both ends; "It was not carelessness"; "No new language has made any of that easy"; "I watched people work"; the first sentence of "Sixty more years".

## 6. The closing question

As written, a cop-out, and a mild cheat: "What stayed" already answers it (time and recovery) two sections earlier, so the question is rhetorical and reads like "let me know in the comments". It becomes honest if he puts one sentence of his own guess before or after it, with what would prove him wrong. It is his question; he should be the first to answer it.

## 7. Top 5 fixes, ranked

1. Owner writes the sign-off sentence and his own guess for sixty years. Those are the only new content available.
2. Collapse to about 350 words with no headings and no bullets: his phrases, in his order, joined as plainly as possible. Restore "come to expect" and his loose "time and recovery" sentence.
3. Square the race car with the evidence: say outright that the margins were red-lined and the paperwork was not, and say which NASA he was expecting.
4. Fix the overstated claims: "two and three times over", "by our count", "except on small chips", "the way they did", the vector bullet.
5. Delete the drafter's antitheses and invented feelings: "The comment did not", "not carelessness", "what was decided / why", "watched people work".
