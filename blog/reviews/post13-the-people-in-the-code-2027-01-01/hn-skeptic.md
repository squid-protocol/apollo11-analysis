# HN skeptic: The People in the Code (cf58b3d)

Checked against Virtual AGC b2608ca. Programs missing from the local checkout were read on GitHub at the same commit.

## 1. The top comment I'd write

> Nice viewer, and every joke opens on its real line, which most "look at the funny Apollo comments" posts never manage. But the joke-history table is wrong: it says the Shakespeare quote first appears in the Apollo 8 program. It is in Solarium 055, which flew on Apollo 4 in 1967. Several blurbs explain a name by guessing when the answer is a few lines away. And how do you write up "PLEASE CRANK THE SILLY THING AROUND" and not mention the punchline, "SEE IF HE'S LYING"?

The history table is what this adds to the usual retelling, so its error matters most.

## 2. Method and numbers

**The table's premise is false.** "The nine surviving programs that were typed from original printouts" leaves out earlier ones in the same repo at the same commit:

- Shakespeare: [Solarium 055](https://github.com/virtualagc/virtualagc/blob/b2608ca/Solarium055/PINBALL_GAME__BUTTONS_AND_LIGHTS.agc#L31) (Apollo 4 and 6), Aurora 12, Sunburst 37, Sunburst 120 (Apollo 5).
- "NO ROOM IN THE INN": Aurora 12 (line 221), [Sunburst 120](https://github.com/virtualagc/virtualagc/blob/b2608ca/Sunburst120/WAITLIST.agc#L296) (Apollo 5).
- "THIS MAY LOOK BAD": [Sunburst 120](https://github.com/virtualagc/virtualagc/blob/b2608ca/Sunburst120/RESTART_TABLES_AND_RESTARTS_ROUTINE.agc#L702) (Apollo 5).

So all three "Apollo 8" cells are wrong. Best fix: correct them. Smallest fix: "nine programs, Apollo 8 to 17," in place of "the nine surviving programs".

**The method note.** The voice is right: short, names the tools, no throat-clearing. The GitGalaxy plug is fine: one linked noun doing a stated job, no adjectives. "Claude" will draw a sneer, but naming it beats being caught. The problem is accuracy:

- "Claude organized the comments into the four groups" says all the comments were sorted. About 55,000 lines across the two programs carry one; 34 are shown. The choosing is missing, and it is the first thing I would ask about.
- "Unique name assignments" reads as a technical term and is not one. BAILOUT and ENEMA are in both programs.
- "Validated the placement of each extraction" is inflated. `eggs_data.py` asserts that a string is on a line. It does not check the blurbs.

Same three sentences, made true:

> GitGalaxy extracted the comment stream from both Apollo 11 programs. Claude picked out comments for the four groups, then searched the code for odd names. A script then checked that each quoted line is where we say it is.

**Blurbs the source contradicts or does not support.**

| Egg | Says | Source |
|---|---|---|
| 28 PURRS4 | "Why it purrs is lost to history" | Called by GOPERF4 and GOPERF4R; loads PERF4MSK. Looks like a pun on PERF4. Cut the sentence or say that. |
| 35 MOONGON | "Moon gone? Moon go? Readers disagree." | Its twin EARTHGON is the next branch: "IF SET - MOON, IF RESET - EARTH". Which readers? Say: "Its twin is EARTHGON." |
| 32 BACKHAND | "like a tennis rally" | No tennis in the source. The code reaches it through HANDADR, in the hand-controller path. Cut the simile. |
| 30 PITFALL | "rather not fall into on the way down" | The header above it is "REDESIGNATOR TRAP". That is the joke, and the blurb misses it. |
| 38 Guildenstern | "takes or gives back the throttle or attitude control" | True of the throttle. For attitude hold the comment says "APPEARANCE" only. |
| 26 SLEEPIE | "A wait loop" | Stores a count, tests TORQNDX, then branches or ends the job. No loop at the label. |
| 11 Silly thing | stops at "AROUND" | Three lines on: "SEE IF HE'S LYING". It is already in the excerpt; quote it. |
| 69 ELVIRA | "Nobody wrote down why" | Unprovable. Cut it. |

**Padding.** OCCULT is filed under Childish jokes, and its blurb says it is the astronomer's ordinary word. MOONTHIS and HACK have no joke stated either.

## 3. AI tells

Few: the post has one paragraph of prose and no closing lesson. Worst first:

- "written by people, and they left themselves in it": greeting-card line, and it repeats the title. Plainer: "The Apollo 11 programmers left jokes, quotations and doubts in the code."
- Blurb closers that reach for a smile: "like a shopkeeper", "like a tennis rally", "like a doctor's notes", "A variable that moved house". Four is a tic. Keep the shopkeeper.
- "The question gets two question marks" (58): narrates the highlighted line.
- "so each one has a flight record": cute, and it contradicts "No comment went into the rope" in the same sentence. Say "so each one can be dated".
- Eggs 8 and 9 tell the same 21-line joke twice. Drop it from 8.

Many blurbs open with a verbless label ("A routine..."). That suits captions; leave it.

## 4. What earns respect

- File, line and GitHub link on every entry, with modern `##` notes removed and the gap disclosed.
- Typos kept, and catching the programmers' wrong Shakespeare citation.
- CURTAINS, "milder than its name": correct.

## 5. What to cut

The invented similes, the unprovable lines in 28 and 69, OCCULT, and the repeat in egg 8. The phone picture is stale: it shows the old long intro and the `##` notes the viewer now hides. Retake it.

## 6. Top five fixes

1. Correct the table's three "Apollo 8" cells and "nine surviving programs".
2. Method note: "picked out", "odd names", "checked that each quoted line is where we say".
3. Fix eggs 28, 35, 32, 30, 38 and 26 from the source.
4. Add "SEE IF HE'S LYING" to egg 11.
5. Retake the phone still; drop OCCULT.
