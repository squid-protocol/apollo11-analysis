---
title: "Frequent Flyers"
subtitle: "Apollo's software was recycled, not rewritten: how much of Apollo 11's code flew before and after it, what the two spacecraft shared, and the routines that went to the Moon sixteen times"
---

<!--
DRAFT SHELL for gitgalaxy.io (blog article 07). Planning copy, kept in the repo.
Owner brief (2026-12-03): a post about code recycling and the functions that went to the Moon multiple times; a draft
with notes; an interactive twin comparison: load any function from any era and find its matches across the
spacecraft programs.
Every number here comes from the repo's studies, run on 15 programs from Virtual AGC (commit b2608ca):
  later_missions/FINDING.md   Apollo 11 -> Apollo 12-17, Skylab, ASTP
  earlier_missions/FINDING.md Apollo 8-10 -> Apollo 11
  shared_code/FINDING.md      command module vs lunar module, mission by mission
  rankin_check/FINDING.md     our counts vs MIT's own 1972 per-release counts
  lineage/flights.csv         Moon trips per Apollo 11 routine (tools/lineage_data.py)
Generated pieces: lineage/index.html + lineage/data.js (tools/lineage_data.py); img/07-moontrips.svg
(tools/moontrips_chart.py); img/07-lineage.svg and img/07-rankin.svg are copies of the study charts.
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
Lit search 2026-12-03 (about ten web searches, not Scholar or the books): no earlier per-routine measurement found.
Do not say "first" in public until a proper search is done (see Before publishing). <!-- OWNER (fact-check 2026-12-03): keep "not that we found", no "first". Nearest work to cite: Rankin 1972; Derek Jones, Shape of Code, 9 Feb 2025; AGC-Bench preprint (Akash Raj, 2026; routine-level verbatim checks in Comanche055/Luminary099; reports the chrislgarry copy differs from Virtual AGC in 40 of 145 shared files; URL unverified). Mindell and Sunburst and Luminary not searched. -->
-->

> **Draft.** Numbers come from comparing the surviving source code of 15 Apollo Guidance Computer programs, routine by routine, with GitGalaxy and the structural-fingerprint method used in our earlier posts. Six of the 15 sources are reconstructions; each number below says when it rests on one. Read "Can we trust the numbers?" before quoting any of them.

## The code that kept flying

Apollo 11's computers ran two programs: Comanche 055 in the command module and Luminary 099 in the lunar module. It is tempting to think of them as written for Apollo 11, the way a rocket stage is built for one flight and thrown away. They weren't. Most of that code had already flown, and most of it would fly again.

When Apollo 8 left for the Moon in December 1968, its command module computer already held **92%** of the code lines that would fly in Apollo 11's command module seven months later. When Apollo 15, 16 and 17 landed in 1971 and 1972, **91%** of Apollo 11's lunar module code was still on board. `CALCTFF`, a routine that computes the time of free fall (how long until the spacecraft falls to a given radius), went to the Moon **sixteen times**: on every lunar mission we can check, in both spacecraft, with every one of its code lines on board. Its comments explain why it could travel so well:

> THE TFF SUBROUTINES MAY BE USED IN EITHER EARTH OR MOON CENTERED COORDINATES. THE TFF ROUTINES NEVER
> KNOW WHICH ORIGIN APPLIES. IT IS THE USER WHO KNOWS, …
>
> [Luminary 099, TIME_OF_FREE_FALL.agc, lines 38-39](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TIME_OF_FREE_FALL.agc#L38-L39)

This post is about that recycling: how much code carried over, what changed, what the two spacecraft shared, and which routines were the frequent flyers. At the end you can load any routine from any of the 15 programs and read it side by side with its match in any other.

### At a glance

| | |
|---|---|
| Apollo 11 command module code already in Apollo 8's program (Dec 1968) | **92%** |
| Apollo 11 lunar module code already in Apollo 10's program (May 1969) | **93%** |
| Apollo 11 lunar module code still in Apollo 15-17's program | **91%** |
| Apollo 11 command module code still in Apollo 15-17's program | **83%** (69% on Skylab) |
| Code lines the two spacecraft shared, every mission from Apollo 9 to 13 | **about 54%** |
| Apollo 11 routines that went to the Moon on all 16 trips we can check | **893** (16% of the code) |
| Our counts vs MIT's own 1972 records of what changed | agree within 0.97-1.37x |

## 1. Recycling was the plan

MIT's Instrumentation Laboratory did not write a program per mission. It kept two growing programs, one per spacecraft, and released a new revision for each flight. Each release was "previous assemblies … modified and augmented with new programs to meet these requirements", in the words of Daniel Rankin's 1972 MIT thesis (p. 36), which counted the work release by release.

Rankin's table is the closest thing to a flight log for the software. From the first release (ECLIPSE, December 1963) through Sundance for Apollo 9, the lab coded about **143,000** new words, yet each release held at most about 40,000. Code was written, tested, replaced and written again. After that, the changes per flight were small: 110 new words from Colossus 2 (Apollo 10) to Colossus 2A (Apollo 11), 215 to Apollo 12, 34 to Apollo 13.

The program names tell the family story:

- **Command module:** Colossus (Apollo 8, 9), then Colossus 2, called Comanche (Apollo 10 to 13, and 14, whose source is lost), then Colossus 3, called Artemis (Apollo 15-17), then Skylark (Skylab and Apollo-Soyuz).
- **Lunar module:** Sundance (Apollo 9), then Luminary (Apollo 10 to 17).

<!-- EDITOR: family-tree names and dates: Rankin Table 1 and Figure 6 (pp. 33-35); Virtual AGC Colossus/Luminary pages.
Consider redrawing Rankin's Figure 6 family tree as a simple diagram. -->

## 2. Before Apollo 11: 92% already written

![Share of Apollo 11's code present in each mission's program, Apollo 8 to Skylab](img/07-lineage.svg)

Read the chart from the middle. Apollo 11 is 100% by definition. To the left is how much of its code was already in the earlier programs; to the right, how much was still in the later ones.

- **Command module:** Colossus 237 (Apollo 8) already holds 92% of Apollo 11's code lines, and Colossus 249 (Apollo 9) holds 92%. Comanche 045 (Apollo 10) holds 99.6%, but it is a reconstruction built from the Apollo 11 program, so that number is close to 100% by construction.
- **Lunar module:** Luminary 069 (Apollo 10) holds 93%. (Strictly, Apollo 10 flew LUM69 revision 2, which added a new lunar gravity model and changed 2 of the 36 memory banks; its source does not survive, so we compare revision 0, the listing that does. [Virtual AGC](https://www.ibiblio.org/apollo/Luminary.html); [Luminary Memo #75](https://www.ibiblio.org/apollo/Documents/LUM75_text.pdf).) Sundance (Apollo 9) holds 78%, but its source is an unconfirmed reconstruction (hollow dot).

So what was new for the first landing? The last 7-8% was mostly the landing itself and a rendezvous upgrade:

- In the lunar module, a third of the landing guidance equations (340 lines), the trim-gimbal control of the descent engine, and `FLESHPOT`, a 108-line routine that Apollo 10's program does not have. In its own words, it "COMPUTES THE BODY-STABLE MEMBER TRANSFORMATION MATRIX (COMMONLY CALLED XNB)": the rotation between the spacecraft's body and the guidance platform ([POWERED_FLIGHT_SUBROUTINES.agc, line 315](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L315)).
- In the command module, the CSI/CDH rendezvous programs P32 and P33, which the Apollo 8 and 9 programs lack entirely, and about half of the thrust-vector-control autopilot.

<!-- EDITOR: Luminary 069 may compute XNB elsewhere under another name (FLESHPOT is absent, not necessarily the job).
Check with the viewer before saying "new capability"; as written we only say the routine is new. -->

## 3. After Apollo 11: steady, then a rework

| Mission | Lunar module code from Apollo 11 | Command module code from Apollo 11 |
|---|---|---|
| Apollo 12 | 97.4% | 99.3%\* |
| Apollo 13 | 97.0% | 99.1%\* |
| Apollo 14 | 92.8%\* | source lost |
| Apollo 15-17 | 91.1% | 82.7% |
| Skylab, Apollo-Soyuz | (no lunar module) | 69.2%\* |

\* reconstruction: the code matches the flown memory's checksums, but labels and comments were copied from a neighbouring version.

The lunar module changed by editing in place: by Apollo 15-17, 80% of Apollo 11's lunar module routines keep every line and only 23 of 1,460 keep none. Most of the change sits in rendezvous (P20-P25), the landing displays and `SERVICER`, and the stable-orbit programs P38/P39, which were removed.

The command module changed more. For the J missions, Artemis reworked rendezvous, engine burns (P40-P47), star alignment (P51-P53) and sextant marking. Half of Apollo 11's command module routines still keep every line, but 88 keep none. Skylark, for Earth-orbit missions to Skylab and the Soyuz docking, dropped lunar programs and keeps 69%.

## 4. Two spacecraft, one half

The two computers were identical, and one team wrote both programs. How much code did they share?

| Mission | Command module lines also in the lunar module program | Lunar module lines also in the command module program |
|---|---|---|
| Apollo 9 | 53% | 55% |
| Apollo 10 | 54% | 55% |
| Apollo 11 | 54% | 54% |
| Apollo 12 | 53% | 54% |
| Apollo 13 | 53% | 53% |
| Apollo 15-17 | 48% | 49% |

About half, flight after flight, until the J missions pulled the two apart.

- **The shared half** is the computer's operating system and its mathematics: the interpreter, the executive and restart logic (99-100% the same in both), Pinball, the keyboard-and-display program from our previous post (98%), conic and orbit routines (96-98%), and rendezvous targeting (91-93%).
- **The other half flies a particular vehicle:** the command module's autopilots, re-entry and engine-burn programs share 0-19% with the lunar module; the lunar module's landing programs are the mirror image.

One block of code crossed between the craft. The command module's P32-P33 rendezvous programs, new to its program by Apollo 10/11, were already in the lunar module: 85% of their lines are in Sundance (Apollo 9, released October 1968) and 87% in Luminary 069 (March 1969), while neither Apollo 8 nor Apollo 9's command module has them. Rankin dates the first command module release that does to April 1969. The command module took over the lunar module's rendezvous code. The paperwork fits: in April 1968 NASA's Bill Tindall pushed "to get the capability back into the command module computer program to compute CSI and CDH rendezvous maneuver targeting" <!-- UNVERIFIED (fact-check 2026-12-03): the start of this quote is confirmed; the tail "to compute CSI and CDH ..." was not seen verbatim; check it on the scan. --> ([memo 68-PA-T-89](https://diggingapollo.com/documents/docid-74/)), and the Colossus 2 guidance specification adds the CSI/CDH targeting under change request PCR 681, dated 7 January 1969 ([R-577, section 5.4](https://www.ibiblio.org/apollo/Documents/R-577-Colossus2-Martin-5.4.pdf)). Neither says the code was copied from the lunar module; that part is our evidence. <!-- EDITOR: Tindall's "back" suggests an earlier CM program had some version of this targeting; ask Virtual AGC for the PCR 681 text. -->

<!-- EDITOR: the LM-to-CM direction rests on source matches + Rankin's release dates. Look for the PCR/memo that
moved it (Virtual AGC document library, Colossus 2 change list) and cite it, or keep "the evidence says". -->

## 5. The frequent flyers

Count a routine's trips the way an airline counts miles: every time a computer carrying all of the routine's code lines went to the Moon. Apollo 8, 10, 11, 12, 13, 15, 16 and 17 each took a command module to the Moon; Apollo 10 through 17 each took a lunar module. That is 16 trips we can check (Apollo 14's command module program is lost, so that 17th trip can't be checked).

![Apollo 11 code lines by number of Moon trips](img/07-moontrips.svg)

The peaks tell the story:

- **16 trips: 10,640 lines (16%).** These routines flew on every trip, in both spacecraft, from Apollo 8 to Apollo 17. Among them: the interpreter's arithmetic (`ROUND`, `UNIT`), the conic-orbit solver `GETX`, orbital integration (`DIFEQ+2`), rendezvous targeting (`S33/34.1`, 200 lines) and `CALCTFF`.
- **8 trips: 9,580 lines.** Code that flew every trip in its own spacecraft only. Most of it belongs to the lunar module.
- **5 trips (command module):** code that flew Apollo 8, 10, 11, 12 and 13 and was then reworked for Artemis.
- **1 trip (lunar module):** code that changed right after Apollo 11. Apollo 11's lunar module program was a one-off in its details, even though it was 97% the same as the next.

The lunar module also landed six times (Apollo 11, 12, 14, 15, 16, 17). **1,848** of Apollo 11's routines touched down all six times.

<!-- EDITOR: "8 trips" can also be a mix (e.g. 5 CM + 3 LM); the label is the common case. The full per-routine list is
lineage/flights.csv (columns flights, moon_trips, lm_landings). -->

## 6. Try it: any routine, any mission, side by side

This is the twin viewer from our first post, opened up to all 15 programs. Load a routine from any program on the left and pick any other program on the right: the viewer finds the closest routine there and lines the two listings up row by row, giving each run of matching lines its own colour on both sides. The panel's flight strip shows the routine's match in every program at once, laid out by mission; click a tile to put that program on the right.

<iframe src="../lineage/index.html#Luminary099/CALCTFF@Colossus237" style="width:100%;height:1700px;border:1px solid #ddd;border-radius:6px" title="Apollo routine lineage viewer: any routine, any mission, side by side"></iframe>

[Open the viewer in its own tab](../lineage/index.html). Things to try:

- [`CALCTFF`, Apollo 11 lunar module vs Apollo 8 command module](../lineage/index.html#Luminary099/CALCTFF@Colossus237): the same code, a craft and seven months apart.
- [`CSINEXT3` vs Sundance's `CSI/B2`](../lineage/index.html#Comanche055/CSINEXT3@Sundance306ish): the command module's rendezvous code, found in the lunar module first.
- [`FLESHPOT` vs Apollo 10](../lineage/index.html#Luminary099/FLESHPOT@Luminary069): not there yet; then on every landing after.
- [`CONCAUL` vs Artemis](../lineage/index.html#Comanche055/CONCAUL@Artemis072): flew Apollo 8 to 13, gone by Apollo 15.
- [`STARTP66`, Apollo 15-17 vs Apollo 11](../lineage/index.html#Luminary210/STARTP66@Luminary099): a J-mission addition.

<!-- EDITOR: the viewer is lineage/index.html, styled after viewer/index.html (post 01). Links take the form
#Program/ROUTINE@OtherProgram[/ROUTINE]; names with "/" are URL-encoded (S33%2F34.1). -->

## 7. Can we trust the numbers?

![Our counts vs MIT's own 1972 counts](img/07-rankin.svg)

Three things could make these numbers wrong.

1. **Transcription.** Volunteers typed these programs back in from printouts, and they often started each file from a neighbouring version's file and edited it to match the scan. A difference they missed would make two versions look more alike than they were. The check: Rankin's 1972 thesis records how many words changed in each release, straight from MIT's records. Our count of Apollo 11 lines missing from each program agrees with his count of words changed, within 0.97 to 1.37 times, across changes from 110 to 2,310 words. If missed differences were inflating the similarity, our numbers would come out *below* his; they don't. The one exception is the Sundance reconstruction (0.58 times), which is why its 78% is shown as a hollow dot.
2. **Reconstructions.** Six of the 15 sources were rebuilt rather than transcribed. Five match the flown memory's checksums, so their code is right even though their comments were copied. Sundance is not confirmed.
3. **Chance.** Assembly code repeats short instructions everywhere. When we paired each file with the wrong partner on purpose, only about 1.5% of lines matched, and counting only runs of four or more identical lines changes the results by 0.3 to 5 points.

<!-- EDITOR: units differ (we count source lines, Rankin counts memory words; an interpretive line can pack two
operations into one word). Keep that sentence if a reader asks why ours runs a little high. -->

## Glossary

- **Routine:** a labelled block of code; here, GitGalaxy's split of the source into named pieces.
- **Code line:** a line of source with its comment removed, ignoring blank lines.
- **Release / revision:** one assembled version of a program, e.g. Luminary 099 is revision 99 of Luminary.
- **Reconstruction:** source rebuilt from a later or earlier version plus memos and memory dumps, checked against the checksums ("bugger words") of the flown memory.
- **J missions:** Apollo 15, 16 and 17, with longer stays on the Moon and the rover.

## Before publishing

- [ ] Literature check beyond the web: Google Scholar, *Digital Apollo* (Mindell), *Sunburst and Luminary* (Eyles), before saying anything like "first". Web/arXiv pass done 2026-12-03: nothing routine-level found (closest: Rankin's per-release counts; Derek Jones's 2025 re-analysis of them; arXiv 2506.11008 and 2201.08230, single-program).
- [x] Change request: likely PCR 681 (Colossus 2 GSOP R-577 §5.4, dated 7 Jan 1969) after Tindall's memo 68-PA-T-89 (30 Apr 1968); cited in section 4. The PCR text itself is not online; no document says the code came from the LM, so that stays evidence-based.
- [ ] Redraw Rankin's family tree (Figure 6) as our own diagram. Terms confirmed on DSpace: "reproduction or distribution in any format is prohibited without written permission", so link the thesis, never copy the figure.
- [x] Apollo 10 note confirmed (Virtual AGC Luminary page; Luminary Memo #75, 1 April 1969: the R-2 lunar potential model, "LUM69 (Rev. 2)") and added to section 2.
- [ ] Slim `lineage/data.js` (8.1 MB, 2.4 MB compressed) before it goes on gitgalaxy.io. Tried 2026-12-03: delta-packing lines against the previous release saved under 1% compressed (2,421 to 2,400 KB), so not worth it; next try is loading per program pair on demand, as the interpreter viewer now does.
- [ ] Reader test: can someone who has not read posts 01-06 follow sections 1-5?

## Sources

- Virtual AGC, source code of all 15 programs, commit b2608ca: <https://github.com/virtualagc/virtualagc>; program pages: [Colossus](https://www.ibiblio.org/apollo/Colossus.html), [Luminary](https://www.ibiblio.org/apollo/Luminary.html).
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972, Table 1 (pp. 34-35) and Figure 6 (p. 33): [DSpace](https://dspace.mit.edu/handle/1721.1/14107), [full text](https://ibiblio.org/apollo/hrst/archive/1728.pdf).
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Our studies in this repo: `later_missions/`, `earlier_missions/`, `shared_code/`, `rankin_check/`, and `lineage/` (the viewer and `flights.csv`).
