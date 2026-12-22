# HN AI-skeptic: post 6, "Landing on the Moon during a Memory Flush" (f675d22)

Checked against `tales.txt` (Eyles), Mission Report pp. 5-13, 13-1, 16-12/13, the methods page and the script in `emulator/landing.html`. I read the emulator's code; I did not run it. "Must" = I'd be right to tear it apart. "Should" and "could" are weaker.

## 1. The top comment I'd write

> Good primary-source work under a bad headline. Nothing was "flushed" from memory in the sense any programmer will read it, and the root cause was stolen CPU time, which the article itself explains well. The NORRGMON fix (one CCS that both tests the switch and makes the output bit) is the part I hadn't seen. But the simulator "matches the timing of the alarms well" only until you open the fold, and the ending asks whether you'd fly with a 10% margin when the flight's problem was that an unknown 13% drain had already eaten it.

It does add something: the margin-versus-drain arithmetic, the 1201-versus-1202 inference, NORRGMON, and an admitted model failure.

## 2. Title and subtitle

- **Must: "Memory Flush".** To HN this means caches, buffers or wiping RAM. The restart freed the job slots and working areas; the navigation state survived, which is why the landing continued. Eyles does write that the restart "flushed the Executive queue", so "flush" has a source, but its object is the queue. The flush was also the cure, and the title makes it sound like the trouble.
- **Should: "memory overflow".** Partly defensible: the Mission Report (p. 16-12/13) says the Executive allocates erasable storage and alarms when "all locations are assigned". But readers will hear buffer overflow or out-of-memory, and the cause was time. The code's own term is "EXECUTIVE OVERFLOW".
- Keep the joke, fix the noun. Title: "Landing on the Moon with an Overloaded Computer" or "Landing on the Moon between Restarts". Subtitle: "Don't let small things, like an executive overflow, stop your lunar visit".

## 3. Method and numbers

**Must: the opening names the wrong two things.** "Two things filled all the slots: the angle counters of a radar ..., and a flaw in an interface document." Those are one fault, cause and effect, and neither fills a slot. Unfinished navigation passes filled the slots. The other contributor, in braking, was Aldrin's display. Try: "During the descent, a radar with no part in it was stealing the computer's time, because of a flaw in an interface document. Navigation could not finish its work on time, and the unfinished passes filled the slots."

**Must: "one number we tuned to the flight" undersells the tuning.** The methods page and `landing.html` show more:
- Work per pass is hand-set for every phase (`LOAD`, line 531). P66's 18% is, in the page's own words, "a guess, since Eyles gives no figure". So "none comes after P66" is close to built in.
- Interrupt, restart and display costs are assumed.
- Keystrokes and phase changes are fed in on the mission clock. The first two model alarms follow scripted Noun 68 entries (38:02 and 38:47, both marked approximate) by 16 and 11 seconds. The third comes 7 seconds after the scripted return to automatic guidance at 42:03.
- The page admits that one point of spare time separates no alarms from constant alarms. That sensitivity belongs in the fold.

**Must: the visible sentence oversells.** "It matches the timing of the alarms well" sits in the body; the tuning is folded away. The last three model alarms are 30 seconds apart each time; the flight's gaps were 25 and 15. Suggested body text: "With one load adjusted to fit the flight and several others assumed, its alarms fall within about 12 seconds of the real ones, but it calls them all 1201, where the flight had four 1202s." The fold's "The model did not predict the alarms" is excellent. Best upgrade: publish a small sweep of spare time and keying time.

**Must: "half a breath away from shouting".** It did shout, five times. That is the article. The previous "in effect shouting" was right.

**Must: the closing question mixes up two margins.** The opening puts you a week before launch. Then you'd know of roughly 15%, 13% and 10%-or-less spare, and not of the drain, although LM-3 testing had documented the fault. The ending judges with hindsight ("after reading this story"). Also, 10% was the figure with an optional display up, or in P64, and in flight the drain exceeded it. Say which question is being answered. The voice and the doubt can stay.

**Should: "Today, a 10% safety margin on compute is considered bad."** No source, and "considered" by whom? Embedded people will answer with rate-monotonic bounds, worst-case versus average load, and soft versus hard deadlines. "Safety margin" is also the wrong term; it is spare processor time. NASA publishes flight-software margin guidance (GSFC-STD-1000, rule 3.07; the NASA Software Engineering Handbook, 9.14). A search summary gave 30% average CPU margin at flight, but I did not open the table, so check before citing. Otherwise make it the owner's view: "I would not expect a 10% margin to pass review today." The two quoted "statements" have no source and look like real quotations; paraphrase them.

**Should: "They knew the limits of their hardware, and they planned for the day it reached them."** Too neat. Eyles says restart protection was "primarily motivated by the possibility of hardware glitches" and "synergistically" shed load. In P64 it "could not shed load". The better evidence is his line that they "had tried to make our programs fast enough to preserve some margin against TLOSS from an unknown source". Quote that: it is true, less known, and supports the owner's admiration.

**Should: "Whether one should call off the landing was left to the people in Houston."** The Mission Report (p. 13-1) says it had been decided before flight that bailout-type alarms "would not prevent continuing the flight". Houston judged whether the conditions held. The same paragraph says "1202 overloads", but the program handled 1201 the same way.

Checks out: Table 5-I times, high gate at 7,400 feet, 6.4 kpps, both ascent checklist changes and their quotation, the crew rest period, and Eyles's margins.

## 4. AI tells

| Phrase | Tell | Plainer |
|---|---|---|
| "Keep one question in mind as you read." | essay-prompt signpost | Cut it; start at "Suppose it is the week before launch". |
| "This is engineering that uses the hardware right up to its limits, and it is why..." | summary sentence, inflated | "They used nearly all of the computer they had, and that impresses me." |
| "but the program did. The programmers had settled it long before. So *Eagle* kept flying, and landed." | three short closing beats, a moral | "The program already had its answer, and *Eagle* landed." |
| "But the MIT Instrumentation Laboratory had prepared for this." | dramatic turn | Lead with the Eyles quotation. |
| "What went wrong in the system" | generic heading | "A radar with nothing to do" was better and more human. |
| "Picture two clocks ticking" | explainer imperative | Tolerable; keep one. |

Counts: five passages open with an imperative (Keep, Picture, and three Follow), and the folds use 13 numbered question labels ("How fast did they count?"). The question labels are the strongest machine rhythm left. Turn half into statements. "That is intense" and "during a landing!?" read as a person. Leave them.

## 5. What earns respect

Code linked to a pinned commit, all codes wrong and said so, Eyles's estimates labelled as estimates, the myths fold, Aldrin's diagnosis from the cockpit, and Garman's account cited to page.

## 6. What to cut

"Keep one question in mind as you read", the invented review-board quotations, and one of the last paragraph's two statements that the program was ready. Nothing technical needs to go.

## 7. Top five fixes

1. Replace "Memory Flush" and "memory overflow" in the title and subtitle.
2. Correct the "two things filled all the slots" sentence.
3. State the emulator's tuning in the visible paragraph, and correct "one number".
4. Fix the ending: the computer did shout, and 10% was not what was left.
5. Source or personalize the claim about today's margins, and swap the tidy MIT praise for Eyles's "unknown source" line.
