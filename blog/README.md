# Apollo 11, read from its code (blog drafts for gitgalaxy.io)

A 16-post series (an introduction, three tracks of four or five posts, and a closing pair) of popular-science articles about the software that flew Apollo 11, each built on the 1969 source code itself. Every code quotation is copied from the Virtual AGC transcription and linked to its line, and every number has a methods page saying how it was counted. The rest of this repository is the research behind the posts.

Status as of 2026-12-05: all 16 pieces drafted and reviewed (four reviewer personas each, a sentence pass, a proofread, a blind A/B check), fact-checked against the source, and framed as one series (two rounds of framing review, blog/reviews/series-framing-2026-12-05*); owner calls still open. Gate status per post: [STATUS.md](STATUS.md). Plan: [PLAN-publication-2026-12-04.md](PLAN-publication-2026-12-04.md).

## The series, in reading order

| # | Post | File | In one line | Interactive |
|---|---|---|---|---|
| 0 | [Taking Apart the Software That Landed on the Moon](00-introduction.md) | `00-introduction.md` | The teardown and its three tracks, each with its own question: the machine (what the hardware refused, and what they built), the flight (what the computer decided, and what it handed back), the record (how the code was made, reused, fixed and signed). Frame: [outlines/series-frame-2026-12-05.md](outlines/series-frame-2026-12-05.md). | |
| | **The machine** | | | |
| 1 | [The Fourth Astronaut](06-the-fourth-astronaut.md) (full field guide) | `06-the-fourth-astronaut.md` | Apollo 11 was flown by a 72 KB computer that you talked to in verbs and nouns. | mission GIF, verb/noun picker |
| 1s | [The Fourth Astronaut, short version](06-the-fourth-astronaut-short.md) | `06-the-fourth-astronaut-short.md` | The same story at series length; facts and quotes come from the full version. | |
| 2 | [A Computer Inside the Computer](09-computer-inside.md) | `09-computer-inside.md` | About a third of Apollo 11's code was written for an imaginary vector machine, to save memory. | [interpreter viewer](../interpreter/index.html) |
| 3 | [Travel tips! How to visit the Moon when your memory budget says no!](08-many-tenants.md) | `08-many-tenants.md` | All the working data of a Moon landing fit in 2,048 words, because jobs took turns in the same words. | [memory map](../memory/index.html) |
| 4 | [Every Bit Had a Price](15-every-bit-had-a-price.md) | `15-every-bit-had-a-price.md` | The computer couldn't move a decimal point; its programmers fixed every one by hand. | |
| 5 | [How Apollo 11's Computer Budgeted Its Time](16-math-against-the-clock.md) | `16-math-against-the-clock.md` | Steering on a two-second beat: what each calculation cost, and what to throw away when time ran out. | [scheduler emulator](../emulator/index.html) |
| | **The flight** | | | |
| 6 | [Landing on the Moon during a Memory Flush](04-program-alarm.md) | `04-program-alarm.md` | The plan for a computer that runs out of room, and the landing that needed it five times. | [landing replay](../emulator/landing.html) |
| 7 | [Carry On](12-carry-on.md) | `12-carry-on.md` | For every failure they could foresee, the programmers decided in advance what the computer would do. | |
| 8 | [The Only Way Home](13-the-only-way-home.md) | `13-the-only-way-home.md` | One engine had to lift two men off the Moon; 31 instructions for the moment it failed. | |
| 9 | ["Never Would Happen"](14-never-would-happen.md) | `14-never-would-happen.md` | An astronaut was never supposed to call up the launch-pad program in flight. On Apollo 8, one did. | |
| | **The record** | | | |
| 10 | [The Bugs That Flew to the Moon](17-the-bugs-that-flew.md) | `17-the-bugs-that-flew.md` | MIT's own bug reports, matched to the lines Apollo 11 flew; one caused the landing alarms and one showed up in flight. Draft; placement is the owner's call. | [bug viewer](../bugs/index.html) |
| 11 | [Two Spacecraft, One Program](11-two-spacecraft-one-program.md) | `11-two-spacecraft-one-program.md` | Two spacecraft, two programs, one shared operating system and about half their code. | [twin viewer](../viewer/index.html) |
| 12 | [Frequent Flyers](07-frequent-flyers.md) | `07-frequent-flyers.md` | Most of Apollo 11's code had flown before and flew again: every routine across 15 programs. | [lineage viewer](../lineage/index.html) |
| 13 | [The People in the Code](10-the-people-in-the-code.md) | `10-the-people-in-the-code.md` | The programmers left themselves in the code: jokes, grand quotes, half-typed thoughts. | [easter-egg viewer](../eggs/index.html) |
| | **Judged today** | | | |
| 14 | [Would Modern Tooling Have Helped the Apollo 11 Project?](18-would-modern-tooling-have-helped.md) | `18-would-modern-tooling-have-helped.md` | Three simple modern checks on the code that flew: 4 of 25 known faults caught, 1,411 flags (about 166 decisions) to settle. Draft. | none |
| 15 | [Does the Apollo 11 Architecture Stand Up to Modern-Day Standards?](19-would-we-build-it-differently.md) | `19-would-we-build-it-differently.md` | Apollo 11's architecture through a modern lens: scheduling, slots, checkpoints and load shedding held up; hardware retired the rest. Draft, not yet reviewed. | none |

File numbers are the order the drafts were started in, not the reading order; the reading order is above (and in `tools/proof.sh`). Post 12 keeps its number but is read last, as the epilogue (2026-12-05 trial).

**How we measured:** [methods/index.md](methods/index.md), one page per post plus the series rules and a [glossary](methods/glossary.md). Counting rules, model settings and checks go there, not in the posts.

**Reviews:** `reviews/` (four personas per post), `reviews/sentences/`, `reviews/proofread/`, `reviews/blind/`. Briefs: `reviews/sentence-reviewer.md`, `reviews/proofread-brief.md`.

**Series plan and detailed outlines:** [outlines/README.md](outlines/README.md).

## Superseded drafts (kept as source material, not part of the series)

| Draft | Where its material went |
|---|---|
| [`../article.md`](../article.md) (Two Spacecraft, One Program, first version) | post 10; "Leaving the Moon" to post 8 |
| [`../math-against-the-clock.md`](../math-against-the-clock.md) (Mathematics Against the Clock) | fixed point and precision to post 4; timing to post 5 |
| [`outdated/03-math-in-slices.md`](outdated/03-math-in-slices.md) (Math in Slices) | post 5; its emulator tables to the post 5 methods page |
| [`outdated/05-when-to-give-up.md`](outdated/05-when-to-give-up.md) (When to Give Up) | posts 7, 8 and 9 (the Safire memo opens post 8) |

## Rules for these drafts

- Source: the Virtual AGC transcription, [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit **b2608ca**. File names and line numbers are that commit's; links use `https://github.com/virtualagc/virtualagc/blob/b2608ca/<Program>/<file>#L<a>-L<b>`.
- AGC quotes are copied exactly from that transcription (typos kept, marked [sic]) and linked to their lines. Lines starting `##` are the transcribers' notes (page numbers and the like), not 1969 text: never quote them as AGC. Code blocks copied line for line from a range (fill_snippets, the emulator excerpts) keep any `## Page` line that falls inside the range, as the file has it.
- Anything not from the code names its source (Mission Report, Eyles, ALSJ). Model numbers are labelled as model output.
- Times are given as mission elapsed time (MET) and US Eastern (EDT in July 1969). Range zero: 13:32:00 GMT, 16 July 1969 (Mission Report), so MET 102:00:00 is 3:32:00 PM EDT on 20 July.

## Rebuild

```
python3 -I tools/emulator_data.py . <virtualagc checkout>   # emulator/index.html and emulator/landing.html
python3 -I tools/fill_snippets.py . <virtualagc checkout>/Luminary099   # blog/src/NN-*.md templates -> blog/NN-*.md (code blocks copied from the AGC source)
python3 -I tools/build_blog.py .        # blog/NN-*.md and blog/methods/*.md -> .html (needs pandoc)
python3 -I tools/fig4_png.py .          # figures/4_file_overlap.png from figures/4_file_overlap_chart.json (matplotlib)
python3 -I tools/mission_gif.py .       # blog/img/06-mission.gif + .mp4 (Pillow; ffmpeg for the mp4)
python3 -I tools/verbnoun_data.py . <virtualagc checkout>/Luminary099   # blog/img/06-verbnoun.js
python3 -I tools/lineage_data.py <dir with scan_*/src_* of 15 programs> .   # lineage/data.js, flights.csv/json
python3 -I tools/moontrips_chart.py .   # blog/img/07-moontrips.svg
python3 -I tools/erasable_map.py ../sym-later memory <listing dir>   # memory/data.js, memory/summary.json (blog 08)
python3 -I tools/memory_chart.py .      # blog/img/08-tenants.svg
python3 -I tools/interpreter_census.py ../sym-later <listing dir> <opcode table> interpreter   # interpreter/data.js, summary.json (blog 09)
python3 -I tools/interpreter_chart.py .   # blog/img/09-languages.svg
python3 -I tools/alarm_ladder.py .      # the counts in "When to Give Up" (add --sites for every alarm call)
python3 -I tools/eggs_data.py ../sym eggs/eggs.json   # needs the src_* transcriptions; then replace __DATA__ in eggs/template.html -> eggs/index.html
python3 -I tools/bugs_data.py <virtualagc checkout> .   # bugs/spec.json -> bugs/bugs.json + bugs/index.html (asserts every highlighted line)
```

Drafts with a template in `blog/src/` (05) are generated: edit the template, then run fill_snippets before build_blog.

The HTML pages embed the emulator by relative iframe, so open them from a checkout (or serve the repo folder with `python3 -m http.server`).

The data table in "Math in Slices" (presets, 120 simulated seconds each) and the model-versus-flight table in "Program Alarm" come from headless runs of the emulator pages. Re-run them if the emulator changes.
