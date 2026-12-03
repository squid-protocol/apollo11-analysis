# apollo11-analysis

How alike are the two computers' programs that flew Apollo 11? Comanche055 (command module) vs Luminary099 (lunar module), measured routine by routine.

Exploratory analysis behind the article "Two Spacecraft, One Program"
(`article.md`, rendered as `article.html`).
Built with [GitGalaxy](https://github.com/squid-protocol/gitgalaxy) (AGC support: gitgalaxy#9972) and sfs, the structural fingerprint scanner.
The Apollo 11 source is the Virtual AGC transcription of Comanche055 and Luminary099 from [chrislgarry/Apollo-11](https://github.com/chrislgarry/Apollo-11) (public domain).

## What is here
- `article.md`, `article.html`, `figures/` : the article's local copy and its images.
- `twins/` : twin-layer study (DOOM-dna E22 method), `FINDING.md`, `twin_layers.csv`, summary JSON. `twins_v1_literals_offsets/` = the run before the literals fix.
- `file_pairs.json` : same-name file pairs plus the 11 renamed counterparts, with name and code overlap.
- `link_length_vs_random.json`, `sfs_*.json` : link-length test and sfs name-blind matches.
- `lineage/` : the lineage viewer (the twin viewer opened up to 15 programs, Apollo 8 to Skylab: any routine on the left, its closest match in any program on the right, aligned listings, and a flight strip of where it flew) and `flights.csv`, Moon trips per Apollo 11 routine; built by `tools/lineage_data.py` for blog 07.
- `memory/` : the Apollo 11 memory map: every read/write word of Luminary 099 and Comanche 055, the names on it (addresses checked against Virtual AGC's assembled listing), the code that uses each, and how many jobs took turns in it; built by `tools/erasable_map.py` for blog 08.
- `interpreter/` : the interpreter viewer: every line of Luminary 099 and Comanche 055 marked native, interpretive or data with its assembled words, and a decoder that splits an interpretive word into its two opcodes and links to the native routine that runs each; built by `tools/interpreter_census.py` for blog 09.
- `shared_code/` : how much code the command module and lunar module shared (about half, mission by mission), and the rendezvous code the CM took over from the LM.
- `rankin_check/` : our counts checked against MIT's own 1972 per-release change counts (Rankin's thesis); they agree.
- `earlier_missions/` : how much of Apollo 11's code was already written by Apollo 8, 9 and 10 (the backward half of `later_missions/`), with a chart of Apollo 11's code from Apollo 8 to Skylab.
- `later_missions/` : how much of Apollo 11's code flew again in Apollo 12-17, Skylab and ASTP, routine by routine (line survival + the layer method); `FINDING.md`, per-routine CSVs, `survival.svg`.
- `viewer/` : twin viewer (`index.html` + `data.json`; serve the folder over HTTP, e.g. `python3 -m http.server`, since it fetches `data.json`).
- `eggs/` : Easter-egg viewer (`index.html` is self-contained; `eggs.json`, `template.html`).
- `tools/` : every script.

## Rebuild (inputs are git-ignored)
1. Sources: copy `Comanche055/` and `Luminary099/` from chrislgarry/Apollo-11 into `src_Comanche055/` and `src_Luminary099/`.
2. Scans: run GitGalaxy (galaxyscope) on each program into `scan_<prog>/`. Set `SFS_SRC` to the sfs `src/` directory for the scripts that use sfs.
3. Then, in order (paths are this folder):
   - `python3 tools/sfs_match.py ...` (sfs pairs; see its docstring)
   - `python3 -I tools/twin_layers.py . twins` (needs numpy and sfs)
   - `python3 tools/pair_files.py . file_pairs.json`
   - `python3 tools/viewer_data.py . viewer/data.json`
   - `python3 -I tools/emulator_data.py .` (emulator: excerpts -> `emulator/index.html`)
   - `python3 tools/eggs_data.py . eggs/eggs.json`, then inline it: replace `__DATA__` in `eggs/template.html` -> `eggs/index.html`
   - `python3 tools/link_length.py`, `tools/render_graphs.py` (figures), `tools/chart_gen.py`
   - local twin viewer: inline `viewer/data.json` into `viewer/index.html` as `window.TWIN_DATA` -> `viewer/viewer_local.html`
4. Article HTML: `pandoc article.md -s --embed-resources --css tools/article.css -o article.html`

All numbers in the article and viewers are from scans at engine d8f2a8175d (pre-merge of gitgalaxy#9977); re-run on the merged engine is open.

## Mini articles

- [Mathematics Against the Clock](math-against-the-clock.md): how the AGC computed orbits with fixed-point scales, short approximations, iteration budgets, a two-second beat, and math that pauses before every interpretive instruction. Every code fact is quoted with file and line.
- [AGC scheduler emulator](emulator/index.html): the computer's two-second beat, job priorities, 8 core sets and 5 VAC areas, with a real Kepler solve (KEPLOOP's bracketed secant, 28-bit fixed point) running in slices between higher-priority jobs. Raise the load until SERVICER copies pile up and the computer raises 1201 and restarts. Every element links to its source line. Self-contained; rebuild with `python3 -I tools/emulator_data.py .` (verifies all 56 quoted excerpts, then builds both emulator pages from `emulator/template.html`).
- [Program alarm: the Apollo 11 landing, replayed](emulator/landing.html): the same scheduler model run through the last eight minutes of the descent on the mission clock: the rendezvous radar's 13.36% cycle drain, Aldrin's Verb 16 Noun 68 display, P64 and P66, with the model's own alarms listed beside the five real ones (Mission Report Table 5-I; Eyles, "Tales from the Lunar Module Guidance Computer"). The model is never told when to alarm; it times all five within about 12 seconds but reports them as 1201 where the flight mostly had 1202.

## Apollo 12

[`apollo12/FINDING.md`](apollo12/FINDING.md): do the Apollo 11 twins survive into Apollo 12 (Comanche067 and Luminary116, from Virtual AGC)? Name-blind sfs pairs, routine by routine: 542 of the 572 full twins sfs pairs in Apollo 11 are paired again in Apollo 12, and 629 of the 691 full twins have unchanged code in both programs. Comanche067 is a reconstruction (names and comments inherited from Comanche055), so only code-level results count on the CM side. Tools: `tools/sfs_pairs.py`, `tools/apollo12_twins.py`.

## Blog drafts (planned for gitgalaxy.io)

Article shells with prose, facts, data and the interactives: see [`blog/`](blog/README.md). Numbering: 01 is the symmetry article (`article.md`), 02 is Mathematics Against the Clock, then: Rebuild with `python3 -I tools/build_blog.py .`

- [Math in Slices](blog/03-math-in-slices.md): how the AGC shared one processor, what 1201 and 1202 mean, Kepler math in slices, and the priority-versus-timetable design choice. Interactive: the scheduler emulator.
- [Program Alarm](blog/04-program-alarm.md): the Apollo 11 landing second by second, with the landing replay.

## License

The analysis, scripts, viewers and write-up in this repository are licensed under the
[PolyForm Noncommercial License 1.0.0](LICENSE).

Required Notice: Copyright Joe Esquibel (https://github.com/squid-protocol/apollo11-analysis)

The Apollo 11 flight software excerpts shown in the viewers and article (Comanche055 and Luminary099, via the
Virtual AGC project and chrislgarry/Apollo-11) are in the public domain and are not covered by this license.
This project is not affiliated with or endorsed by NASA or MIT.
