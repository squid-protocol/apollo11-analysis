# The Bugs That Flew to the Moon: sentence review (2026-12-04)

Draft: `blog/17-the-bugs-that-flew.md` at commit 26d78e0. Reviewed under `blog/reviews/sentence-reviewer.md`. Prose only (no tables, code, comments, "Before publishing" or "Sources").

## Measurements

```
file                            sent  mean  med   >30   >40  max  ease grade pass  nom% hedg th/it par/s tell
blog/17-the-bugs-that-flew.md    137  14.6   13    5%    1%   48    71   7.1   13   2.6   18     2  0.09    0
```

The leanest post in the series so far. Mean 14.6 and 5% over 30 words both sit inside the aim; grade 7.1 is below the series band, which suits a story told through memos. The 48-word maximum is a tool artifact: L140-144 is a bulleted link list the tool merged into one "sentence". Only four real sentences pass 35 words (L26, L103 twice, L138). Hedges (18) are mostly "could", "about" and "probably", and they are honest. The problems here are not length; they are four or five house-style tells, most of them clustered in the opening and in the new section "Would today's tools have caught them?", and one paragraph (L134) that ends that section on a lesson.

## Pass 1: vivid or murky

### Best five

1. **L20** "The line could, in the wrong second, leave the lunar module descending with its engine at low thrust and its landing guidance switched off." One line of code, a moment on the clock, a spacecraft in danger. After "It looks like bookkeeping." it lands hard.
2. **L53** "He added, "The slightest mistake makes havoc."" A person, his own words, and 16 keystrokes the reader has just seen. No adjective could do this.
3. **L66** "The first restart came with the first 1202 alarm at 102:38:22, five minutes after the window had closed." The near miss told with a clock, not a claim.
4. **L83** "Under "Description of run" the form says, "Flight of Apollo 11"." The form's own words make the reader feel the bug happened for real.
5. **L130** "We read a random 65 of them ourselves. One was a real hazard, the known `ZOOM` restart entry. Fifty-eight were harmless by design. The other six we could not settle from the code alone." Four short sentences that count down; the reader sees the triage.

Also protect L111 "Each fault was fenced in." and L105 "The question mark is in the memo."

### Murkiest ten

1. **L134** "So modern tooling would not have made the job smaller. It would have changed it. ... The other 21 still needed what found them in 1969: tests, simulators and outside reviewers."
   Rewrite: "On this evidence, four of the 25 flown faults would probably have been stopped at the desk, at the price of 1,416 flags to read. The other 21 were found in 1969 by tests, simulators and outside reviewers. The [methods page](methods/13-the-bugs-that-flew.md) gives the rules, the counts and every flag."
   Reason: "would not have made X. It would have changed it." is "not X but Y" split over two sentences, and it repeats L132's "different work". The colon reveal at the end turns a count into a moral. With both cut, the section ends on numbers and a pointer, which is the house style.
2. **L16** "What this post adds is the match: each report tied to the exact lines in the program that flew."
   Rewrite: "This post adds the match, tying each report to the exact lines in the program that flew."
   Reason: a pseudo-cleft and a colon setup in the first paragraph a reader sees.
3. **L22** "That lets us do something rare for software this old: read each bug report next to the lines it describes."
   Rewrite: "That lets us read each bug report next to the lines it describes, which is rare for software this old."
   Reason: colon setup; the concrete action should come first.
4. **L130** "The bigger result is the workload. The checks raised 1,416 flags, and each would need an engineer to read it and decide."
   Rewrite: "The checks also raised 1,416 flags, and each would need an engineer to read it and decide."
   Reason: "The bigger result is" announces a point instead of making it; the number does the work.
5. **L103** "MIT's answer had already been delivered at the flight software readiness review: "No change in the deadband ... Apollo 11.""
   Rewrite: put it before the memo sentence and give it an actor: "MIT had already given its answer at the flight software readiness review: "..." Eyles's memo of the test results is dated 16 July 1969, the day Apollo 11 launched."
   Reason: the passive hides who answered, and "had already" after a launch-day date makes the reader stop and sort the order of events.
6. **L85** "During the flight, the stored vector's time had been loaded on the pad as the largest number the computer could hold."
   Rewrite: "For Apollo 11, the stored vector's time had been loaded on the pad as the largest number the computer could hold."
   Reason: "During the flight" and "on the pad" pull against each other. The reader also needs to see why that forces a backwards step; if the author agrees, the next sentence could say the largest number is a time far in the future (check with the fact reviewer before adding).
7. **L115** "The checks run on a desktop machine, cost the flight computer nothing, and would work on Apollo 11's hardware unchanged. So we tried three, written down before we ran them, on the program that flew:"
   Rewrite: "The checks run on a desktop machine and cost the flight computer nothing. We wrote down three before running any of them, then ran them on the program that flew:"
   Reason: checks that run on a desktop do not "work on Apollo 11's hardware"; the phrase probably means the flown program would need no change, and should say so or go. "three, written down before we ran them" reads as if the checks themselves were written down.
8. **L132** "Whether two programs could ever run at the same time is written in mission plans and crew procedures, and the code does not say."
   Rewrite: "The code does not say which programs could ever run at the same time. Mission plans and crew procedures do."
   Reason: a nine-word noun clause as subject; the point arrives last.
9. **L132** "That would be useful work, and it would be different work from what MIT did, which was testing, simulating and reading listings."
   Rewrite: "That would be useful work, and different from MIT's: testing, simulating and reading listings."
   or, without the colon: "That would be useful work. MIT's work was testing, simulating and reading listings."
   Reason: "would be ... would be ... which was" stacks three verbs of being; the second version also avoids a soft "not X but Y".
10. **L97** "The report records the cost as time: stop the integration with Verb 96, select P00, and send the uplink again."
    Rewrite: "The report records the cost in time, spent stopping the integration with Verb 96, selecting P00 and sending the uplink again."
    Reason: colon setup; the imperatives also read as instructions to the reader.

Smaller tells of the same kind: **L79** "Its avoidance procedure was simple: wait at least 12 seconds before keying PROCEED." Try "Its avoidance procedure was to wait at least 12 seconds before keying PROCEED." ("simple" tells the reader what to think.) **L70** "gives the cause in two words: "Programmer Error."" Try a comma: "gives the cause in two words, "Programmer Error"." The beat survives.

### Missed awe

- **L103.** "Eyles's memo of the results is dated 16 July 1969, the day Apollo 11 launched" sits in the middle of a seven-sentence paragraph. Engineers were still writing up test results on the morning the crew left. Give it its own short sentence at the paragraph's end, before Armstrong: "Eyles dated his memo of the test results 16 July 1969. Apollo 11 launched that day."
- **L132.** "MIT gave the same words to programs that would never run at the same time, on purpose, hundreds of times." The striking fact (2,048 words, shared hundreds of times, deliberately) trails off in two tacked-on asides. Try: "With only 2,048 words of erasable memory, MIT deliberately gave the same words, hundreds of times over, to programs that would never run at the same time."
- **L111.** "The flight never produced those conditions, apart from the uplink in LNY-89." That is the near-miss of the whole post, and it closes a paragraph after a list of conditions. Consider leading the paragraph's second half with it: "The flight produced only one of those conditions, the uplink in LNY-89." (Same fact, stated positively.)

### Score

**4 of 5.** Most sections open on a concrete line of code, a dated memo or a mission clock, and the quoted 1969 voices carry the awe; it loses a point for the new tooling section, which drifts into abstract talk of "workload" and "different work".

## Pass 2: clarity and sentence quality

### Long sentences

- **L26** (36 words) "The form asked the questions a flight controller would ask: what goes wrong, ... or wait." **Keep.** It reads as one breath, and the colon introduces a true list, not a reveal.
- **L103** (37 words) "TRW reported that a late change of landing site, or a spike of noise in the landing radar, in the last minute of the approach phase could rock the lunar module side to side in roll (LNY-79)."
  Split: "TRW reported a danger in the last minute of the approach phase (LNY-79). A late change of landing site, or a spike of noise in the landing radar, could rock the lunar module side to side in roll." Subject and verb no longer sit 25 words apart.
- **L103** (37 words, passive) MIT's answer sentence. See Murkiest 5; the quote earns its length once the actor is named.
- **L138** (39 words) "It shows the flown lines lit in amber, ... and what happened on the day."
  Split: "It shows the flown lines lit in amber, Apollo 12's fix in green, and the 1969 report that recorded it. Each entry also says what could go wrong, when, how likely the documents thought it was, and what happened on the day."
- **L140-144** (48 words) Tool artifact from the bulleted list. **Keep.**

### Stumbles

- **23 versus 25.** L28 says the code for 23 of the 37 repairs is in the flown program; L22 says "about two dozen"; the table and L134 say "4 of 25" and "the other 21". A reader who did the sum at L28 will stop here. Either bridge the two counts in a clause at L119 or L128 (for example, faults versus repairs) or make them match; this is for the fact reviewer, not a wording change.
- **L85-87.** No bridge from "the largest number the computer could hold" to "That meant integrating backwards." The non-computer reader needs to know the stored time was in the future. See Murkiest 6.
- **L103.** Chronology (test memo dated launch day, answer "already" given) needs a second read. See Murkiest 5. "The change came in the next program" could also say which: "in Apollo 12's program" (L28 already established that revision 116 flew Apollo 12).
- **L115.** "would work on Apollo 11's hardware unchanged" is unclear. See Murkiest 7.
- **L117-119.** The list changes grammar: two noun phrases, then a full sentence followed by a second sentence. Make the third match: "**Two parts of the program writing the same memory under different names**, behind two of the flown faults."
- **L118** "where `ZOOM` led" is cryptic on first reading. Try "the mistake that let the `ZOOM` cancel miss."
- **L109** "Crews in NASA and Grumman simulators often saw one fault" reads at first as "often saw a single fault". Try "Crews in NASA and Grumman simulators kept running into one fault, ..." if "often" refers to how often they saw it.

### Rhythm

- Healthy overall: the mean is low, but long and short sentences alternate. L49's "The first three ... The next two ... The last three" is deliberate parallelism and works.
- **L128** ends three short sentences in a row ("That part works." / "It is also the easy part, ..." / "A pattern in the text cannot show them.") with the same flat, verdict-like shape. "A pattern in the text cannot show them." edges toward a lesson; "No pattern in the text marks them." keeps it a fact about the code.
- **L128-134** paragraph openers are fine individually, but the section moves from "That part works" to "The bigger result" to "So modern tooling", three announcing phrases in a short span. Fixes 1 and 4 above remove two of them.

### Tells

Must go:
- L16 pseudo-cleft plus colon setup ("What this post adds is the match: ...").
- L22 colon setup ("something rare for software this old: ...").
- L134 "would not have made the job smaller. It would have changed it." ("not X but Y" across two sentences).
- L134 "still needed what found them in 1969: tests, simulators and outside reviewers." (colon reveal and closing moral).
- L130 "The bigger result is the workload." (announcing setup).
- L97 "records the cost as time: ..." and L79 "was simple: ..." (colon setups).

Borderline: L70 "in two words: "Programmer Error."" (use a comma); L132 "different work from what MIT did" (soft "not X but Y").

Logical punctuation (American spelling is clean throughout): commas and periods sit inside quotation marks where the quoted source probably does not have them. Check L70 ""Questionable Items in LUMINARY 97 Listing."" and ""Programmer Error.""; L97 ""Fix for 1B,""; L105 "during Ascent,"", ""is considered highly improbable,"" and ""It also existed in Luminary 1A,"". Move each mark outside unless it is in the 1969 text. Full quoted sentences (L53, L55, L103) are correct as they stand.

### Score

**4 of 5.** Short sentences, defined terms and a clear chain from code to memo to the day make this one of the easiest posts in the series to follow; it loses a point for the 23-versus-25 count gap and the colon-and-cleft tells that frame the opening and the tooling section.

## Top five changes, in order

1. **L134:** cut "So modern tooling would not have made the job smaller. It would have changed it." and rewrite "The other 21 still needed what found them in 1969: ..." as "The other 21 were found in 1969 by tests, simulators and outside reviewers." The section then ends on counts and the methods link, not a moral.
2. **L16 and L22:** remove the pseudo-cleft and colon setup from the first two paragraphs ("This post adds the match, tying each report to ..."; "That lets us read each bug report next to the lines it describes, which is rare for software this old.").
3. **L115-119 and L130:** clarify "would work on Apollo 11's hardware unchanged", rewrite "So we tried three, written down before we ran them", make the third list item match the first two, and cut "The bigger result is the workload."
4. **L103:** split the TRW sentence, name MIT as the actor of the readiness-review answer and put it before the launch-day test memo, and give "the day Apollo 11 launched" its own sentence.
5. **23 versus 25** (L28 against L126 and L134): bridge or reconcile the counts (fact reviewer), and add the missing bridge at L85 so readers see why an uplink forced integrating backwards.
