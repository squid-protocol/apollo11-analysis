# Post 6, "Landing on the Moon during a Memory Flush": publisher review (2026-12-22, commit f675d22)

## 1. Decision: run with changes

The three acts, the spare-time chart and the replay make this the strongest entry point in the series, and the new ending gives it an author. Two problems block it. The new causal sentence in the opening is wrong, and the title hides the famous thing the post explains. Both are short fixes. I would not send it back for restructuring.

## 2. Headline and dek: keep the joke, change the wording

**Against "Program Alarm".** The old title was accurate and was Armstrong's own phrase, but flat, and a cold reader could not tell it was about a Moon landing. The new one has the Moon, a situation and a voice. I prefer its direction.

**Is it accurate?** Better than it looks. Eyles says the restart "flushed the Executive queue", a phrase the post quotes in Act two. But the body never says "memory flush", so the title's own term is never explained. Two risks: some readers will hear plumbing, and "a memory flush" sounds like one event when there were five. "Memory overflow" in the dek is looser. The code says "EXECUTIVE OVERFLOW", and the root cause was stolen *time*; the slots ran out as a result.

**Against the sibling.** "Travel tips! How to visit the Moon when your memory budget says no!" is also a Moon trip with a memory joke, and this dek ("stop your lunar visit") reuses its travel voice. In a list, posts 3 and 6 look like one article published twice. Post 3 is about sharing memory; this post is about running out of time while landing. Give post 3 the travel gag and give this one the alarm.

**For search.** People look for "1202 alarm" and "Apollo 11 program alarm". My search for the alarm returned Discover, MIT News, the Smithsonian and NASA pages with "1202" or "1201" in the title or URL. A search for "memory flush" with the landing found no page using the phrase. Neither the title nor the dek contains "Apollo 11", "1202" or "alarm". The build appends "Apollo 11, read from its code" to the page title, which helps, but the dek becomes the search description, so at present that description is only a joke.

**Alternatives, best first:**

1. **"Error 1202: Please Continue Landing on the Moon"** / "Apollo 11's computer ran out of room five times on the way down. Why did it keep flying?" ("Error" is ours; the crew said "alarm".)
2. **"How to Land on the Moon While Your Computer Restarts Five Times"** / "Apollo 11's 1202 alarms, and why nobody turned around"
3. **"1202 Alarm! Landing on the Moon during a Memory Flush"** / "Apollo 11's computer ran out of room five times on the way down. Why did it keep flying?"

If the owner wants the current title untouched, keep it and use the dek from option 3. That is the smallest acceptable change: the title carries the joke, and the dek carries the search terms and the question. Then add "flush" once to the opening (section 3).

## 3. The opening

The first paragraph earns the click. Keep it, with one check: "said, flatly". The ALSJ transcript marks that line "With the slightest touch of urgency". Cut "flatly".

The third paragraph must be fixed:

> "During lunar descent, two things filled all the slots: the angle counters of a radar with no part in the descent, and a flaw in an interface document."

The counters filled no slots. They stole time, and unfinished navigation passes filled the slots. The counters and the document flaw are also one cause, not two, and Aldrin's display, the trigger in Act one, is missing. The body tells it correctly. Suggested:

> "The computer had more work waiting than it had slots to keep it in. A radar with no part in the descent was stealing about 13% of its time, because of a flaw in an interface document. Unfinished work piled up until the slots were full. [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md) sets out why that can happen on this computer at all."

In the next paragraph, "Each time it flushed its queue of jobs" would pay off the title.

"Whether one should call off the landing was left to the people in Houston" is stiff, and slightly too clean. The Mission Report (§13.1) says it was decided before flight that bailout-type alarms like these would not by themselves stop the descent. Try: "Whether to keep landing was still a call for people, and it fell to a 26-year-old in Houston."

The sign-off question is good. "The week before launch" is a clear, fair test, and it holds back the radar, which nobody had counted on. Keep it.

## 4. Length and structure

About 2,200 words outside folds, tables and code. That is right; do not add a section. The order works.

- The heading "What went wrong in the system" is generic. "A radar with nothing to do" was better. If the owner wants the plain sense: "What went wrong: a radar with nothing to do".
- The high-gate opening is a clear improvement. Its facts match Eyles.
- "Myths, checked" is a fold a casual reader will miss, and it is the most shareable part. Unfold it if anything is unfolded.

**Afterward.** Much better: it now has stakes (*Eagle* still had to get off the Moon) and a timeline. The Mission Report supports the rest-period timing and both changes. "The lasting fix was in the software, and it was too late for Apollo 11" is the best new line. One gap: the section turns from the Apollo 12 fix to "Today, a 10% safety margin" with only a fold between them. Put a small heading there, such as "Would I have signed off?", so the owner's verdict is visible on a phone and answers the opening.

**The ending.** Keep the verdict, "That is intense", and the last paragraph's turn. Three repairs:

- "half a breath away from shouting ... I am going to restart" contradicts the post. It did restart, five times. Say "their computer was in effect shouting", or "shouted, five times,".
- "A 10% safety margin" appears twice, and the stolen 13% that exceeded it is absent. The reader needs that to feel the verdict: "A 10% safety margin, with 13% going missing, during a landing!?"
- "They knew the limits of their hardware, and they planned for the day it reached them" is good but now too generous alone. The post has said the radar fault was found on LM-3 and "never corrected". The cut sentence ("The radar's drain was in nobody's plan for the landing, but a computer out of room was a known case") held that tension. Restore it in short form.

"So *Eagle* kept flying, and landed." is the right last line.

## 5. Visuals, interactives and pull quotes

The spare-time chart is the key image and deserves the share card. There is none yet: `site_bundle.py` looks in `blog/img/share/`, which does not exist in this checkout, so a shared link may carry no picture. The replay as a tappable still is right for phones. The opening still is weaker: its caption repeats its alt text, with two program names and three program numbers before the reader has met Armstrong. Cut the visible caption to one line.

Pull quotes: "the problem fixed itself." (Eyles); "I am not sure I would have signed off on Apollo 11."

## 6. Standalone and series fit

It stands alone. No merge or split. Posts 5 and 6 now divide cleanly into mechanism and day. The introduction sends non-programmers here first under the link text "Program Alarm", so that sentence must work with the new title.

## 7. Rights, legal and fact-check readiness

Low risk. Quotations are short and attributed, the photograph is credited as public domain, and no Eyles figures are copied. The thumbs-up and "too scared" story about Larson is properly pinned to Eyles. The Garman source still carries an UNVERIFIED comment, while the checklist says it was checked on 2026-12-04: reconcile them.

## 8. Line edits, in order

1. "two things filled all the slots" -> rewrite as in section 3. **Must.**
2. "half a breath away from shouting" -> "in effect shouting". **Must.**
3. Dek -> name Apollo 11 and the alarms. **Must.**
4. "said, flatly" -> "said". **Must**, unless a source is found.
5. "than it had slots to keep it" -> "slots to keep it in".
6. "Whether one should call off the landing was left to the people in Houston" -> as in section 3.
7. "A 10% safety margin, during a landing!?" -> add the 13%.
8. "They knew the limits" -> restore the unplanned radar.
9. "This is engineering that uses the hardware right up to its limits, and it is why the Apollo missions impress me so much." -> "They used the hardware right up to its limits, and that is why the Apollo missions impress me so much."

## 9. Still open before scheduling

**Blocks publication:**

- The four "must" edits above.
- Owner's choice of title and dek.
- Rebuild the HTML. The checked-in page still shows the old title, dek and opening.
- Carry the title through: the introduction (two links), the README, STATUS, the methods page and index, the replay page's back link, the bug viewer, and the sibling posts that name "Program Alarm".

**Does not block:** the headings, unfolding the myths, the still's caption. The file name can stay `04-program-alarm`: it keeps the URL stable and holds the search phrase the new title dropped.
