# apollo11-analysis

**Apollo 11, read from its code.** A 12-post series of popular-science articles about the software that flew Apollo 11, and the research behind it. The articles are in [`blog/`](blog/README.md), in reading order, each with a methods page; this repository is their laboratory: every number in them is rebuilt by a script here, and every code quotation is checked against the 1969 source.

It began as one question, still answered in post 10: how alike are the two computers' programs that flew Apollo 11? Comanche055 (command module) vs Luminary099 (lunar module), measured routine by routine. The first version of that article (`article.md`) is kept as source material.

Built with [GitGalaxy](https://github.com/squid-protocol/gitgalaxy) (AGC support: gitgalaxy#9972) and sfs, its structural-fingerprint matcher (kept in a separate source tree; see step 2 below).
The source of every program (Apollo 11's Comanche055 and Luminary099 and the 13 others, Apollo 8 to Skylab) is the Virtual AGC transcription, [virtualagc/virtualagc](https://github.com/virtualagc/virtualagc) at commit `b2608ca` (public domain).

## What is here
- `article.md`, `article.html`, `figures/` : the article's local copy and its images.
- `twins/` : twin-layer study (DOOM-dna E22 method), `FINDING.md`, `twin_layers.csv`, summary JSON. `twins_v1_literals_offsets/` = the run before the literals fix.
- `file_pairs.json` : same-name file pairs plus the 9 renamed counterparts, with name and code overlap.
- `link_length_vs_random.json`, `sfs_*.json` : link-length test and sfs name-blind matches.
- `lineage/` : the lineage viewer (the twin viewer opened up to 15 programs, Apollo 8 to Skylab: any routine on the left, its closest match in any program on the right, aligned listings, and a flight strip of where it flew) and `flights.csv`, Moon trips per Apollo 11 routine; built by `tools/lineage_data.py` for blog 07.
- `memory/` : the Apollo 11 memory map: every read/write word of Luminary 099 and Comanche 055, the names on it (addresses checked against Virtual AGC's assembled listing), the code that uses each, and how many tenants took turns in it; built by `tools/erasable_map.py` for blog 08.
- `interpreter/` : the interpreter viewer: every line of Luminary 099 and Comanche 055 marked native, interpretive or data with its assembled words, and a decoder that splits an interpretive word into its two opcodes and links to the native routine that runs each; built by `tools/interpreter_census.py` for blog 09.
- `shared_code/` : how much code the command module and lunar module shared (about half, mission by mission), and the rendezvous code the CM took over from the LM.
- `rankin_check/` : our counts checked against MIT's own 1972 per-release change counts (Rankin's thesis); they agree.
- `earlier_missions/` : how much of Apollo 11's code was already written by Apollo 8, 9 and 10 (the backward half of `later_missions/`), with a chart of Apollo 11's code from Apollo 8 to Skylab.
- `later_missions/` : how much of Apollo 11's code flew again in Apollo 12-17, Skylab and ASTP, routine by routine (line survival + the layer method); `FINDING.md`, per-routine CSVs, `survival.svg`.
- `viewer/` : twin viewer (`index.html` + `data.json`; serve the folder over HTTP, e.g. `python3 -m http.server`, since it fetches `data.json`).
- `eggs/` : Easter-egg viewer (`index.html` is self-contained; `eggs.json`, `template.html`).
- `tools/` : every script.

## Rebuild (inputs are git-ignored)

**Code line.** Every whole-program line count in this repo uses one definition (`tools/code_lines.py`): a source line
that is not blank and not only a comment, over every `.agc` file except Virtual AGC's non-program files
`HeaderTemplate.agc`, `MAIN.agc` and `CONTRACT_AND_APPROVALS.agc`. Apollo 11: Luminary099 40,039 lines, Comanche055
39,787. Routine-by-routine tables count "code lines inside routines" (GalaxyScope routine spans; LM 33,967 of 40,039,
85%) and say so. File names are compared after `code_lines.file_key` (case and runs of `-`, `_`, `,` folded); a tool
that names a file stops if the name matches no file, or more than one.

1. Sources: Virtual AGC `b2608ca`, one folder per program outside any git repository (GalaxyScope lists files through
   git): `src_<prog>/<prog>/*.agc`. Link (or copy) each `src_<prog>` into this folder.
2. Scans: GitGalaxy main `fbe02c1647` (includes the AGC merge, gitgalaxy#9977), one scan per program into `scan_<prog>/`:
   `GITGALAXY_DISABLE_GIT_HISTORY=1 PYTHONPATH=<engine> python -c "import sys; sys.argv=['galaxyscope','src_<prog>','--output','<repo>/scan_<prog>']; from gitgalaxy.galaxyscope import main; main()"`.
   Set `SFS_SRC` to the sfs `src/` directory (popan `957cce2`) for the scripts that use sfs (they also need numpy, scipy).
3. Apollo 11 CM/LM (paths are this folder):
   - sfs pairs, the one method: `SFS_ALIGN=1 python tools/sfs_pairs.py . Comanche055 Luminary099 sfs_Comanche055_to_Luminary099.json`, and the reverse direction.
     (`tools/sfs_match.py` needs a local sfs edit, `include_matches`, that is in no sfs commit; it is kept only to document how the first pairs were made.)
   - `python -I tools/twin_layers.py . twins` (writes `twins/`; same script as `twins/twin_layers.py`)
   - `python3 -I tools/pair_files.py . file_pairs.json`
   - `python3 -I tools/combine_dbs.py combined.db scan_Comanche055/*master.db scan_Luminary099/*master.db`, then
     `python3 -I tools/sym_files.py combined.db sym_files_rows.json` (whole-program symmetry numbers) and
     `python3 -I tools/chart_gen.py sym_files_rows.json figures/4_file_overlap_chart.json` (Figure 4 chart data; the PNG is drawn by hand from it)
   - `python3 -I tools/viewer_data.py . viewer/data.json`; local twin viewer: inline `viewer/data.json` into `viewer/index.html` as `window.TWIN_DATA` -> `viewer/viewer_local.html`
   - `python3 tools/link_length.py .` and `python3 tools/render_graphs.py . figures` (figures 1-3; numpy and Pillow)
   - `python3 -I tools/emulator_data.py .` (emulator: excerpts -> `emulator/index.html`)
   - `python3 tools/eggs_data.py . eggs/eggs.json`, then inline it: replace `__DATA__` in `eggs/template.html` -> `eggs/index.html`
4. Lineages (`later_missions/`, `earlier_missions/`) and CM/LM sharing (`shared_code/`): per comparison, `tools/sfs_pairs.py`
   (`SFS_ALIGN=1`), `tools/lineage_layers.py`, `tools/line_survival.py`; then `tools/later_missions_report.py`,
   `tools/earlier_missions_report.py`, `tools/shared_code_report.py`, `tools/rankin_check.py`. Commands in each `FINDING.md`.
5. Apollo 12 twins: four `tools/sfs_pairs.py` runs into `apollo12/`, then `python3 -I tools/apollo12_twins.py . .` (see `apollo12/FINDING.md`).
6. Lineage viewer and Moon trips: `python3 -I tools/lineage_data.py . .`, then `python3 -I tools/moontrips_chart.py .`.
   Post 5's failure count: `python3 -I tools/alarm_ladder.py .`.
7. Article HTML: `pandoc article.md -s --embed-resources --css tools/article.css -o article.html`

The studies' numbers (`twins/`, `apollo12/`, `earlier_missions/`, `later_missions/`, `shared_code/`, `rankin_check/`,
`lineage/`, `file_pairs.json`, `sfs_*.json`, `link_length_vs_random.json`, `viewer/data.json`) are from Virtual AGC
`b2608ca` scanned at engine `fbe02c1647`, re-run 2026-12-03. For all 15 programs these scans are identical in routines,
spans, links and body shapes to the earlier scans at engine d8f2a8175d.

## Mini articles

- [Mathematics Against the Clock](math-against-the-clock.md): how the AGC computed orbits with fixed-point scales, short approximations, iteration budgets, a two-second beat, and math that pauses before every interpretive instruction. Every code fact is quoted with file and line.
- [AGC scheduler emulator](emulator/index.html): the computer's two-second beat, job priorities, 8 core sets and 5 VAC areas, with a real Kepler solve (KEPLOOP's bracketed secant, 28-bit fixed point) running in slices between higher-priority jobs. Raise the load until SERVICER copies pile up and the computer raises 1201 and restarts. Every element links to its source line. Self-contained; rebuild with `python3 -I tools/emulator_data.py .` (verifies all 56 quoted excerpts, then builds both emulator pages from `emulator/template.html`).
- [Program alarm: the Apollo 11 landing, replayed](emulator/landing.html): the same scheduler model run through the last eight minutes of the descent on the mission clock: the rendezvous radar's 13.36% cycle drain, Aldrin's Verb 16 Noun 68 display, P64 and P66, with the model's own alarms listed beside the five real ones (Mission Report Table 5-I; Eyles, "Tales from the Lunar Module Guidance Computer"). The model is never told when to alarm; it times all five within about 12 seconds but reports them as 1201 where the flight mostly had 1202.

## Apollo 12

[`apollo12/FINDING.md`](apollo12/FINDING.md): do the Apollo 11 twins survive into Apollo 12 (Comanche067 and Luminary116, from Virtual AGC)? Name-blind sfs pairs, routine by routine: 542 of the 572 full twins sfs pairs in Apollo 11 are paired again in Apollo 12, and 629 of the 691 full twins have unchanged code in both programs. Comanche067 is a reconstruction (names and comments inherited from Comanche055), so only code-level results count on the CM side. Tools: `tools/sfs_pairs.py`, `tools/apollo12_twins.py`.

## Blog drafts (planned for gitgalaxy.io)

Article shells with prose, facts, data and the interactives: see [`blog/`](blog/README.md). Numbering: 01 is the symmetry article (`article.md`), 02 is Mathematics Against the Clock, then: Rebuild with `python3 -I tools/build_blog.py .`

- [Math in Slices](blog/outdated/03-math-in-slices.md): how the AGC shared one processor, what 1201 and 1202 mean, Kepler math in slices, and the priority-versus-timetable design choice. Interactive: the scheduler emulator.
- [Landing on the Moon during a Memory Flush](blog/04-program-alarm.md): the plan for a computer that runs out of room, and the Apollo 11 landing that needed it, with the landing replay.

## License

The analysis, scripts, viewers and write-up in this repository are licensed under the
[PolyForm Noncommercial License 1.0.0](LICENSE).

Required Notice: Copyright Joe Esquibel (https://github.com/squid-protocol/apollo11-analysis)

The Apollo 11 flight software excerpts shown in the viewers and article (Comanche055 and Luminary099, via the
Virtual AGC project and chrislgarry/Apollo-11) are in the public domain and are not covered by this license.
This project is not affiliated with or endorsed by NASA or MIT.
