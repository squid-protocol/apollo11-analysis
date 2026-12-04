# Blog drafts (planned for gitgalaxy.io)

Article shells: prose, facts, factoids, data tables and the interactive pages, kept here while the pieces are planned. Each draft ends with a "Before publishing" checklist; `<!-- EDITOR -->` comments are notes for us and come out before publishing.

| # | Draft | Story | Interactive |
|---|---|---|---|
| 01 | [Two Spacecraft, One Program](../article.md) | How alike the command module and lunar module programs are, routine by routine (lives at the repo root) | [twin viewer](../viewer/index.html) |
| 02 | [Mathematics Against the Clock](../math-against-the-clock.md) | Fixed-point scales, short approximations, iteration budgets and the two-second beat (lives at the repo root) | none |
| 03 | [Math in Slices](03-math-in-slices.md) | How the AGC shared one processor: priorities, the 2-second beat, job slots, Kepler math in slices, what 1201 and 1202 mean, the restart, and the priority-versus-timetable design choice | [scheduler emulator](../emulator/index.html) |
| 04 | [Program Alarm](04-program-alarm.md) | The Apollo 11 landing second by second: the radar switch and the power flaw, Noun 68, the five alarms, the restarts, P64 to P66, model versus flight | [landing replay](../emulator/landing.html) |
| 05 | [When to Give Up](05-when-to-give-up.md) | The worst cases the lunar module computer was written to face, in mission order (overload, guidance with no answer, overflow mid-burn, abort, ascent-engine failure, a missed thruster failure, damaged checkpoints, the impossible, giving up), each told plainly and then shown in the code that flew; the alarm ladder; a reader exercise on deciding failures and dividing a team's time | none (quiz in the page) |
| 06 | [The Fourth Astronaut](06-the-fourth-astronaut.md) | A field guide for the general reader: where Apollo 11's four computers sat, how the AGC worked (sensors, scheduler, interpreter, outputs), core rope, Pinball and the verb/noun grammar (real pairs from the code, the combinations Pinball refused), and how small 72 KB is; the mission as a cartoon with the program each computer ran | mission GIF (`tools/mission_gif.py`), verb/noun picker (`tools/verbnoun_data.py`) |
| 07 | [Frequent Flyers](07-frequent-flyers.md) | Code recycling across Apollo: how much of Apollo 11's code flew on Apollo 8-10 and 12-17 (and Skylab), what the two spacecraft shared, code that crossed from the LM to the CM, the routines that went to the Moon 16 times, and a check against MIT's 1972 release counts | [lineage viewer](../lineage/index.html) (`tools/lineage_data.py`), Moon-trips chart (`tools/moontrips_chart.py`) |
| 08 | [Two Thousand Words, Many Tenants](08-many-tenants.md) | How Apollo 11 shared 2,048 words of working memory: a map of every word's tenants (names checked against the assembled listing), the programmers' sharing rules (PRM/TMP, EQUALS vs =), run-time lending vs planned overlays, and the people in the margin comments | [memory map](../memory/index.html) (`tools/erasable_map.py`), tenants chart (`tools/memory_chart.py`) |
| 09 | [A Computer Inside the Computer](09-computer-inside.md) | The interpreter: why a third of Apollo 11's code is written for an imaginary vector machine, how two opcodes fit in one word (decoded and checked on all 9,171 interpretive words), what it cost in time, a bracketed estimate of the memory it saved, and where each language lives | [interpreter viewer](../interpreter/index.html) (`tools/interpreter_census.py`), languages chart (`tools/interpreter_chart.py`) |
| 10 | [The People in the Code](10-the-people-in-the-code.md) | Interactive-first series closer (planned post 12): the programmers' personality in the flight code, in four voices (childish jokes, grand quotes, thinking out loud, snark); short prose around the viewer; jokes shared across both spacecraft | [easter-egg viewer](../eggs/index.html) (`tools/eggs_data.py`: 52 eggs by voice; the 'weight of it' eggs moved to posts 1, 6 and 8, numbers retired) |
| 11 | [Two Spacecraft, One Program](11-two-spacecraft-one-program.md) | Planned post 10, drafted from 01 (article.md, which stays for the material other posts take): the command module and lunar module programs as one shared system with two mission layers; 81% of links vs about half of code lines, and why both are true; the four kinds of difference; renamed twins | [twin viewer](../viewer/index.html); per-file chart `figures/4_file_overlap.png` (`tools/fig4_png.py`) |

**How we measured** (methods pages, one per post, plus the series-wide rules): [methods/index.md](methods/index.md). Counting rules, model settings and checks go there, not in the posts.

**Series plan and detailed outlines** (12 posts in 4 parts, one home per fact, decisions pending): [outlines/README.md](outlines/README.md).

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
```

Drafts with a template in `blog/src/` (05) are generated: edit the template, then run fill_snippets before build_blog.

The HTML pages embed the emulator by relative iframe, so open them from a checkout (or serve the repo folder with `python3 -m http.server`).

The data table in "Math in Slices" (presets, 120 simulated seconds each) and the model-versus-flight table in "Program Alarm" come from headless runs of the emulator pages. Re-run them if the emulator changes.
