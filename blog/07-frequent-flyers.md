---
title: "Frequent Flyers"
subtitle: "How much of Apollo 11's software was written for Apollo 11?"
---

<!--
DRAFT SHELL for gitgalaxy.io: Post 11 (file name 07 kept). Planning copy, kept in the repo.
Outline: blog/outlines/part4-the-code-as-a-record.md, "Post 11". Rewritten to it 2026-12-03 (beats A-H); retold as a
mystery to the series frame 2026-12-05 (blog/outlines/series-frame-2026-12-05.md; arc from the publisher's review).
Every number here comes from the repo's studies, run on 15 programs from Virtual AGC (commit b2608ca),
engine fbe02c1647, code-line definition A:
  earlier_missions/FINDING.md Apollo 8-10 -> Apollo 11
  later_missions/FINDING.md   Apollo 11 -> Apollo 12-17, Skylab, ASTP
  shared_code/FINDING.md      command module vs lunar module, mission by mission
  rankin_check/FINDING.md     our counts vs MIT's own 1972 per-release counts
  lineage/flights.csv         Moon trips per Apollo 11 routine (tools/lineage_data.py)
Generated pieces: lineage/index.html + lineage/data.js (tools/lineage_data.py); img/07-moontrips.svg
(tools/moontrips_chart.py); img/07-lineage.svg is a copy of earlier_missions/lineage.svg (definition A);
img/07-rankin.svg is the lines-inside-routines version of the Rankin chart (the owner's choice for the post).
Owns (one home per fact): recycling across missions, what was new for Apollo 11, what changed after it, the CM-LM
sharing trend, the LM-to-CM P32-P33 crossing, Moon trips, the Rankin check, Rankin's 143,000 words.
Moved out: what the two craft shared in Apollo 11 and the 81%-vs-half explanation (post 10, article.md); the
full CM-LM table, transcription/reconstruction/chance detail and the glossary (the "How we measured" page).
Conventions as in the other drafts: "EDITOR" notes are for us and come out before publishing.
DECIDED (owner 2026-12-03): keep "not that we found", never "first"; cite Rankin 1972, Derek Jones (Shape of Code, 9 Feb 2025) and AGC-Bench (Raj, 2026; URL to verify; it reports the chrislgarry copy differs from Virtual AGC in 40 of 145 shared files).
DECIDED (owner 2026-12-03 late): the Rankin check prints the lines-inside-routines ratio, 0.97-1.37x; the whole-program 1.19-1.68x goes in a footnote and on the methods page.
-->

<p class="track">The record · 3 of 4</p>

> **Draft.** Numbers come from comparing the surviving source code of 15 Apollo Guidance Computer programs, routine by routine, with GitGalaxy. Six of the 15 sources are reconstructions; each number below says when it rests on one, and "Can we trust the numbers?" near the end says how far to rely on them.

<div class="scroll-x">

![Apollo 8 to Skylab, the program each computer flew. Command module: Colossus 237 (Apollo 8), Colossus 249 (Apollo 9), Comanche 045 (Apollo 10), Comanche 055 (Apollo 11, marked), Comanche 067 (Apollo 12), Comanche 072 (Apollo 13), lost (Apollo 14), Artemis 072 (Apollo 15-17), Skylark 048 (Skylab 2-4 and Apollo-Soyuz). Lunar module: Sundance (Apollo 9), Luminary 069, 099, 116, 131, 178 (Apollo 10-14), Luminary 210 (Apollo 15-17). Reconstructions are starred.](img/stills/mission-strip.png)

</div>

## A room with no code

When Apollo 8 left for the Moon in December 1968, its command module program kept a room for code it did not have. Its rendezvous file is headed "LOG SECTION - P32-P35, P72-P75" ([Colossus 237, P34-P35,_P74-P75.agc, line 22](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/P34-P35,_P74-P75.agc#L22)). Its memory map sets aside "RENDEZVOUS GUIDANCE STORAGE" for P32 to P35 ([line 3879](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ERASABLE_ASSIGNMENTS.agc#L3879)), and its alarm list names an alarm for P32 ([ASSEMBLY_AND_OPERATION_INFORMATION.agc, line 885](https://github.com/virtualagc/virtualagc/blob/b2608ca/Colossus237/ASSEMBLY_AND_OPERATION_INFORMATION.agc#L885)). P32 and P33 plan two of the engine burns in a rendezvous chase (the CSI and CDH burns), and their code is nowhere in it.

The missing code would turn up in the other spacecraft first. Most of the rest was already in place. The same Apollo 8 program held **91%** of the code lines that would fly in Apollo 11's command module seven months later.

Apollo 11's two computers ran Comanche 055 in the command module and Luminary 099 in the lunar module. We followed each of their *routines*, the named blocks of code that each do one job, through the 15 programs that survive, from Apollo 8 to Skylab.

## Code that changed spacecraft

The command module's P32 and P33 are not in the surviving Apollo 8 and 9 command module programs. Of their 851 code lines inside routines, 832 are missing from Apollo 9's program, and the Apollo 8 and 9 programs have no such file. The code was in the lunar module, and more of those lines appeared there with each release. Of those lines, 85% are in Sundance, Apollo 9's lunar module program (October 1968), 87% in Luminary 069 (Apollo 10's, March 1969) and 91% in Luminary 099. Rankin dates the first command module release that has the code, Colossus 2, to April 1969.

The paperwork fits, but does not say "copied". In April 1968 NASA's Bill Tindall wrote that he had been pushing "to get the capability back into the command module computer program" for the CSI and CDH rendezvous targeting <!-- UNVERIFIED (fact-check 2026-12-03): only this start of the quote is confirmed; the draft's longer tail "to compute CSI and CDH rendezvous maneuver targeting" was not seen verbatim. Check it on the scan before quoting more. --> ([memo 68-PA-T-89](https://diggingapollo.com/documents/docid-74/)). The Colossus 2 guidance specification adds the CSI/CDH targeting under change request PCR 681 ([R-577, section 5.4](https://www.ibiblio.org/apollo/Documents/R-577-Colossus2-Martin-5.4.pdf)). Its revised pages are dated 7 January 1969; one reads 4 October 1968. Tindall's "back" fits the place Apollo 8's program kept for P32 and P33. Neither document says the code came from the lunar module. That comes from our comparison of the code.

A typing shortcut is the other possible explanation. The Virtual AGC volunteers started their copy of this command module file from a later lunar module file, Luminary 131; their note at the top of it says so. As a shortcut might, the file matches Apollo 11's lunar module a little better than Apollo 10's. But a shortcut can't explain the dates. Apollo 8's and 9's command module programs have no CSI/CDH code at all, while a lunar module program of October 1968 already does.

<!-- EDITOR: ask Virtual AGC for the
PCR 681 text. The LM-to-CM direction rests on source matches + Rankin's release dates; a memo naming the transfer would
make it firm. Optional: a two-line sparkline instead of the table (outline ¶15). -->

One block crossing over is the exception. The two computers were the same design, and both programs came from the same MIT laboratory. About half of each program's code lines are also in the other's: 51-54% from Apollo 9 to Apollo 13. The share fell to 46-47% when the J missions (Apollo 15-17, with longer stays on the Moon and the rover) pulled the two apart. [Two Spacecraft, One Program](11-two-spacecraft-one-program.md) explains why the links between routines match far more often than that. <!-- METHODS PAGE: the mission-by-mission table, with reconstruction flags (Apollo 9 LM Sundance, Apollo 10 CM Comanche 045, Apollo 12 and 13 CM): Apollo 9 51/54, Apollo 10 52/54, Apollo 11 51/52, Apollo 12 51/52, Apollo 13 51/52, Apollo 15-17 46/47 (CM lines also in LM / LM lines also in CM). -->

## Recycling was the plan

From its first release (ECLIPSE, December 1963) through Sundance for Apollo 9, MIT's Instrumentation Laboratory coded about **143,000** new words for programs that each held at most about 40,000. Most of that code was replaced before Apollo 9. The count is from Table 1 of Daniel Rankin's 1972 MIT thesis, which counted the work release by release. His unit is the *word*, one cell of the computer's memory. Most code lines assemble into one word, though the interpreter's lines can pack two operations into one.

The lab kept two growing programs, one per spacecraft, and released a new revision for each flight. Each release was "previous assemblies … modified and augmented with new programs to meet these requirements", in Rankin's words (p. 36). After Apollo 9 the changes shrank, more slowly for the lunar module, whose landing software was still being finished: 10,560 new words for Apollo 10 and 2,310 for Apollo 11. The command module line added 2,035 words for Apollo 10. For Apollo 11 it added only 110; for Apollo 12, 215; for Apollo 13, 34.

<details class="curious">
<summary>For the curious: the release names, in order</summary>

The releases, in order:

- **Command module:** Colossus (Apollo 8, 9), then Colossus 2, called Comanche (Apollo 10 to 13, and 14, whose source is lost), then Colossus 3, called Artemis (Apollo 15-17), then Skylark (Skylab and Apollo-Soyuz).
- **Lunar module:** Sundance (Apollo 9), then Luminary (Apollo 10 to 17).

</details>

<!-- EDITOR: figure owed: our own redrawn family tree of release names (two lines of releases). Rankin's Figure 6
(p. 33) may not be copied; link the thesis. Names and dates: Rankin Table 1 (pp. 34-35); Virtual AGC Colossus/Luminary pages. -->

## Before Apollo 11: 91% already written

<div class="scroll-x">

![Share of Apollo 11's code present in each mission's program, Apollo 8 to Skylab](img/07-lineage.svg)

</div>

Read the chart from the middle. Apollo 11 is 100% by definition. To the left is how much of its code was already in the earlier programs; to the right, how much was still in the later ones.

- **Command module:** Colossus 237 (Apollo 8) already holds 91% of Apollo 11's code lines, and Colossus 249 (Apollo 9) holds 92%. Comanche 045 (Apollo 10) holds 99.3%, but it is a reconstruction built from the Apollo 11 program, so that number is close to 100% by construction.
- **Lunar module:** Luminary 069 (Apollo 10), two months before Apollo 11, holds 93%.[^lum69] Sundance (Apollo 9) holds 77%, but its source is an unconfirmed reconstruction that borrowed from later versions (the hollow dot). Read that 77% as an upper bound.

[^lum69]: Strictly, Apollo 10 flew LUM69 revision 2, which added a new lunar gravity model and changed 2 of the 36 memory banks. Its source does not survive, so we compare revision 0, the listing that does ([Virtual AGC](https://www.ibiblio.org/apollo/Luminary.html); [Luminary Memo #75](https://www.ibiblio.org/apollo/Documents/LUM75_text.pdf)).

The rest arrived at different times in the two spacecraft (counts of code lines inside routines):

- In the lunar module, the last 7% was new since Apollo 10's program two months earlier. Most of it was the landing itself: about a third of the landing guidance equations (340 new lines) and the trim-gimbal control of the descent engine (131). Some new code rewrote old jobs. `FLESHPOT` (108 lines) "COMPUTES THE BODY-STABLE MEMBER TRANSFORMATION MATRIX (COMMONLY CALLED XNB)", the rotation between the spacecraft's body and the guidance platform ([POWERED_FLIGHT_SUBROUTINES.agc, line 315](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/POWERED_FLIGHT_SUBROUTINES.agc#L315)). Apollo 10's program did the same job in the interpreter's language, in `CALCSMSC` ([Luminary 069, P51-P53.agc, line 946](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary069/P51-P53.agc#L946)); in Apollo 11's, `CALCSMSC` just hands over to `FLESHPOT`.
- In the command module, the 8-9% missing from Apollo 8's and 9's programs went in almost entirely with Apollo 10's: Rankin counts 2,035 new words for Apollo 10 and only 110 for Apollo 11. It was mostly the rendezvous programs P32 and P33 from the opening, and about half of the thrust-vector-control autopilot, the one that steers the main engine during a burn.

## After Apollo 11

| Mission | Lunar module code from Apollo 11 | Command module code from Apollo 11 |
|---|---|---|
| Apollo 12 | 97.5% | 99.3%\* |
| Apollo 13 | 97.0% | 99.1%\* |
| Apollo 14 | 92.5%\* | source lost |
| Apollo 15-17 | 90.5% | 81.2% |
| Skylab, Apollo-Soyuz | (no lunar module) | 68.3%\* |

\* reconstruction: the code matches the flown memory's checksums, but labels and comments were copied from a neighboring version.

Apollo 14's command module program is the one lunar program we can't read. Rankin's table says it changed 1,692 words from Apollo 13's, but no copy of its source survives.

The lunar module changed by editing in place. By Apollo 15-17, 80% of Apollo 11's lunar module routines keep every line, and only 23 of 1,460 keep none. Most of the change sits in rendezvous (P20-P25), the landing displays and `SERVICER`, the routine that runs navigation and guidance every two seconds during a burn. Two things were removed outright: the Lambert aimpoint program P31 and the stable-orbit rendezvous programs. Both were already gone from Luminary 116, which flew Apollo 12 four months after Apollo 11. The stable-orbit file's Apollo 11 header names them by their two numbers, P38 for this craft doing the chasing and P78 for the other craft doing it:

> STABLE ORBIT RENDEZVOUS PROGRAMS (P38 AND P78)
>
> [Luminary 099, STABLE_ORBIT_-_P38-P39.agc, line 46](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/STABLE_ORBIT_-_P38-P39.agc#L46)

The command module changed more. For the J missions, Artemis reworked rendezvous, engine burns (P40-P47), star alignment (P51-P53) and sextant marking. It dropped the search for the most fuel-efficient final rendezvous approach (`TPI_SEARCH`). Half of Apollo 11's command module routines still keep every line, but 88 keep none. Skylark, for the Earth-orbit missions to Skylab and the Soyuz docking, dropped lunar programs and kept 68%.

Later programs grew mostly by editing. Only 24 routines in the Apollo 15-17 lunar module (213 lines) and 56 in the command module (669 lines) have no Apollo 11 counterpart at all, and these are lower bounds.

## The frequent flyers

Count a routine's trips the way an airline counts miles: every time a computer carrying all of the routine's code lines went to the Moon. The rule is strict. If even one line of a routine changed in a program, that program's trip does not count for it, so a big routine loses trips more easily than a small one. Apollo 8, 10, 11, 12, 13, 15, 16 and 17 each took a command module to the Moon; Apollo 10 through 17 each took a lunar module. That is 16 trips we can check (Apollo 14's command module program is lost, so that 17th trip can't be checked).

<div class="scroll-x">

![Apollo 11 code lines by number of Moon trips](img/07-moontrips.svg)

</div>

- **16 trips:** about 450 routines in each spacecraft's program, about 5,300 code lines in each (13% of each program's code lines). They are mostly the same routines in both craft. These flew on every trip from Apollo 8 to Apollo 17. Among them: the interpreter's arithmetic (`ROUND`, `UNIT`), the conic-orbit solver `GETX`, orbital integration (`DIFEQ+2`), rendezvous targeting (`S33/34.1`, 200 lines) and `CALCTFF`. Only one program has a different `CALCTFF`: the reconstructed Apollo 9 lunar module program, which never left Earth orbit.
- **8 trips:** 12% of the code, mostly routines that flew on every trip of one spacecraft and on none of the other's. Nearly three-quarters of it belongs to the lunar module.
- **5 trips (command module):** code that flew Apollo 8, 10, 11, 12 and 13 and was then reworked for Artemis. At 8,230 lines it is the command module's biggest block.
- **1 trip (lunar module):** 4,680 lines in routines that flew whole only on Apollo 11: in every later program, something in each of them changed. That is how Apollo 11's lunar module program can be 97% the same as the next, line by line, and still have routines of its own.

The lunar module also landed six times (Apollo 11, 12, 14, 15, 16 and 17). **1,170** of Apollo 11's 1,460 lunar module routines (20,286 code lines) touched down all six times.

<!-- EDITOR: "8 trips" can also be a mix (e.g. 5 CM + 3 LM); the label is the common case. Routines and lines in this
section are counted inside routines, one row per routine per program (lineage/flights.csv: columns moon_trips,
lm_landings); the 13% and 12% are of all code lines (definition A), as the chart's labels are. -->

## Try it: any routine, any mission, side by side

This is the twin viewer from [Two Spacecraft, One Program](11-two-spacecraft-one-program.md), opened up to all 15 programs. Load a routine from any program on the left and pick any other program on the right: the viewer finds the closest routine there and lines the two listings up row by row. Each run of matching lines gets its own color on both sides. The panel's flight strip shows the routine's match in every program at once, laid out by mission; click a tile to put that program on the right.

<iframe src="../lineage/index.html#Luminary099/CALCTFF@Colossus237" style="width:100%;height:1200px;border:1px solid #ddd;border-radius:6px" title="Apollo routine lineage viewer: any routine, any mission, side by side"></iframe>

[Open the viewer in its own tab](../lineage/index.html). Things to try:

- [`CSINEXT3` vs Sundance's `CSI/B2`](../lineage/index.html#Comanche055/CSINEXT3@Sundance306ish): the command module's rendezvous code, found in the lunar module first.
- [`CALCTFF`, Apollo 11 lunar module vs Apollo 8 command module](../lineage/index.html#Luminary099/CALCTFF@Colossus237): the same code, in the other spacecraft, seven months earlier.
- [`FLESHPOT` vs Apollo 10](../lineage/index.html#Luminary099/FLESHPOT@Luminary069): new in Apollo 11; Apollo 10 did the same job in `CALCSMSC`.
- [`CONCAUL` vs Artemis](../lineage/index.html#Comanche055/CONCAUL@Artemis072): part of that rendezvous search; flew Apollo 8 to 13, gone by Apollo 15.
- [`STARTP66`, Apollo 15-17 vs Apollo 11](../lineage/index.html#Luminary210/STARTP66@Luminary099): the start of P66, the hand-flown last phase of the landing, reworked for the J missions ([Program Alarm](04-program-alarm.md) tells the P66 story).

<!-- EDITOR: the viewer is lineage/index.html, styled after viewer/index.html (post 10). Links take the form
#Program/ROUTINE@OtherProgram[/ROUTINE]; names with "/" are URL-encoded (S33%2F34.1). -->

## How we counted

<details class="curious">
<summary>For the curious: what counts as a code line</summary>

A *code line* is a line of source that is not blank and not only a comment. We pair each Apollo 11 file with its counterpart in the program being compared and line the two up in order. A line counts as present if it is found there (the same method as in [Two Spacecraft, One Program](11-two-spacecraft-one-program.md)). Shares of a whole program count every such line: Apollo 11's command module program has 39,787 and its lunar module program 40,039. Where we work routine by routine (which routines kept every line, the P32-P33 file, the Moon trips, the Rankin check), we count only the code lines inside routines. Those cover about 85% of each program, and we say so each time.


</details>
## Can we trust the numbers?

<div class="scroll-x">

![Our counts vs MIT's own 1972 counts, log scale. For the eight programs checked, our count of Apollo 11 code lines inside routines missing from each program runs 0.97 to 1.37 times Rankin's count of words added or changed. Comanche 045 and Sundance are drawn grey and left out.](img/07-rankin.svg)

</div>

The main worry is transcription. Volunteers typed these programs back in from printouts, and they often started each file from a neighboring version's file and edited it to match the scan. A difference they missed would make two versions look more alike than they were.

<details class="curious">
<summary>For the curious: checking against MIT's own counts</summary>

So we checked against MIT's own records. Rankin's 1972 thesis records how many words were added or changed in each release; we count the Apollo 11 code lines (inside routines) missing from each program. The two are different units, so we expect the same size, not the same number. They are the same size. Ours runs 0.97 to 1.37 times his, across changes from 215 to 2,310 words.[^whole] His changes are a few percent of each program, so a difference the typists missed can add only a few points of similarity. Only one of our counts comes out below his, by 3%: Luminary 069, whose transcription was started from Luminary 099's files, the one place where a missed difference would show. We leave out Comanche 045, which was rebuilt from Apollo 11's program and so cannot test anything, and the Sundance reconstruction (0.58 times), which is why its 77% is a hollow dot. The check stops at Apollo 14: it cannot vouch for the Apollo 15-17 or Skylab figures.

Six of the 15 sources were rebuilt rather than transcribed. Five match the flown memory's bank checksums. That is a strong sign their code is right, though not a perfect one; their comments were copied. Assembly code repeats short instructions everywhere, so some matches could be chance. To measure that, we paired each file with the wrong partner on purpose: only about 1.5% of lines matched. Counting only runs of four or more identical lines moves the results by 0.1 to 6 points.

We found no earlier routine-by-routine measure of Apollo's code reuse; [Two Spacecraft, One Program](11-two-spacecraft-one-program.md#has-anyone-measured-this-before) lists the nearest work.

</details>

The full method, every check and the reconstructions table are on [this post's methods page](methods/11-frequent-flyers.md).

[^whole]: Counting every code line in the program instead, ours is 1.19 to 1.68 times Rankin's (Comanche 045, left out above, is 2.68). Whole-program lines include erasable assignments, which name working-memory cells and hold no words of the program's fixed memory, so they run high. The [methods page](methods/11-frequent-flyers.md) gives both.

## The most frequent flyer

`CALCTFF` computes the time of free fall: how long until a spacecraft coasting on its orbit reaches a given distance from the body it circles. It went to the Moon 16 times, with every one of its code lines on board. It flew in the command module on Apollo 8, 10, 11, 12, 13 and 15 to 17, and in the lunar module on Apollo 10 to 17. That is every Moon trip whose program survives. Its comment says why it traveled so well:

> THE TFF SUBROUTINES MAY BE USED IN EITHER EARTH OR MOON CENTERED COORDINATES. THE TFF ROUTINES NEVER
> KNOW WHICH ORIGIN APPLIES. IT IS THE USER WHO KNOWS, AND WHO SUPPLIES  RONE, VONE, AND 1/SQRT(MU) AT THE
> APPROPRIATE SCALE LEVEL FOR THE PROPER PRIMARY BODY.
>
> [Luminary 099, TIME_OF_FREE_FALL.agc, lines 38-40](https://github.com/virtualagc/virtualagc/blob/b2608ca/Luminary099/TIME_OF_FREE_FALL.agc#L38-L40)

It never knew which body it was falling toward, so it never needed changing.

---

**Next:** [The People in the Code](10-the-people-in-the-code.md)\
Two counters in the landing code are named, probably, for two women in a Mozart opera.

## Before publishing

- [x] 2026-12-05 series+article review (blog/reviews/series-tracks-2026-12-05/) applied: "The last 7-9%, new for the first landing" corrected per spacecraft (lunar module: 7% new since Luminary 069; command module: the 8-9% missing from Apollo 8-9 went in almost entirely with Apollo 10's release, Rankin 2,035 vs 110 words; P32/P33 no longer called new for the first landing); the four 91%s untangled (Apollo 15-17 sentence cut from the opening, P32-P33 shares now "of those lines", the shortcut paragraph's numbers cut); CSI/CDH glossed; J missions defined at first use; rare/common antithesis and the rhetorical question cut; "that part is our evidence" rewritten; "Recycling was the plan" now leads with the 143,000 words; trip counts moved ahead of the method sections, CALCTFF kept as the coda under its own heading; prior-work paragraph cut to one sentence + link to Two Spacecraft; "8 trips" bullet rewritten; footer hooks 13's middle (ELVIRA and ZERLINA) instead of its first voice paragraph word for word; rejected: none. Rankin chart vs text: the text (Comanche 045 and Sundance left out) is right; the chart is the figures fixer's.
- [x] 2026-12-05 three-track pass: opens on a moment (Apollo 8 leaving for the Moon with an empty room), and the trip back to Sundance and its 85% now waits for "Code that changed spacecraft" (the "inside routines" basis and the Apollo 9 gloss moved there with it), so it no longer echoes Two Spacecraft's opening; "This post traces…" cut; closing ends on CALCTFF's owner-kept line, the 7-9% recap cut (the number stays in "Before Apollo 11"); teaser to The People in the Code written.
- [x] 2026-12-05 series frame applied (blog/outlines/series-frame-2026-12-05.md): dek is the frame question; retold as a mystery (Apollo 8's empty room for P32-P33, opening quotes and lines rechecked against Colossus 237; the crossing and Tindall's "back"; recycling was the plan; CALCTFF as the coda); "How we count lines" moved to "How we counted" near the end; ending answers the dek; Next footer to The People in the Code; mission-strip figure owed (EDITOR note). Later 2026-12-05: mission strip added (tools/mission_gif.py --stills); footer now to The Bugs That Flew (post 12 moved to the end).
- [x] 2026-12-04 proofread (blog/reviews/proofread/post11-frequent-flyers-2026-12-04.md): 5 corrections; AGC-Bench sentence fragment, wrong "its", "sixteen" as numerals, next-post link title-cased.
- [x] 2026-12-04 sentence pass applied (blog/reviews/sentences/post11-frequent-flyers-2026-12-04.md): split the longest sentences (P32-P33 evidence, Tindall/PCR 681, Virtual AGC shortcut, prior work), fixed the garbled Rankin-check sentence, active voice in "How we count lines", added the bridge before the wrong-partner test.

- [x] "First": owner decision 2026-12-03: keep "not that we found", never "first"; nearest work cited (Rankin, Jones, AGC-Bench). A search of Google Scholar, *Digital Apollo* (Mindell) and *Sunburst and Luminary* (Eyles) is still undone.
- [ ] AGC-Bench: find and verify the URL and author (preprint not fully read), then add it to Sources.
- [ ] Tindall memo 68-PA-T-89: check the rest of the quoted sentence on the scan; only its start is confirmed.
- [x] Change request: likely PCR 681 (Colossus 2 GSOP R-577 §5.4, dated 7 Jan 1969) after Tindall's memo; cited. The PCR text itself is not online; no document says the code came from the LM, so that stays evidence-based.
- [ ] Redraw Rankin's family tree (Figure 6) as our own diagram. Terms confirmed on DSpace: "reproduction or distribution in any format is prohibited without written permission", so link the thesis, never copy the figure.
- [ ] `img/07-rankin.svg`: its axis reads "Apollo 11 code lines not present"; add "inside routines" when `tools/rankin_check.py` can draw that version (the study's own chart now plots whole-program lines).
- [x] Apollo 10 note confirmed (Virtual AGC Luminary page; Luminary Memo #75, 1 April 1969) and added.
- [ ] Slim `lineage/data.js` (8.1 MB, 2.4 MB compressed) before it goes on gitgalaxy.io; next try is loading per program pair on demand, as the interpreter viewer now does.
- [x] 2026-12-04: methods page written (blog/methods/11-frequent-flyers.md) with the CM-LM table, the program sources, the controls and the Rankin table. [ ] Glossary still to move there.
- [ ] Reader test: can someone who has not read the earlier posts follow it?
- [x] Review pass 2026-12-03 (`reviews/post11-frequent-flyers-2026-12-03.md`) applied, each error checked: P32-P33 on one basis (inside routines 85/87/91 of 851; file adapted from Luminary131); FLESHPOT is a rewrite of Luminary 069's CALCSMSC (P51-P53:946); Rankin LM changes (10,560, 2,310) added; P31 and P38/P39 dropped together in Luminary 116; Colossus 237 already reserved P32-P35 (log section :22, erasable :3879); PCR 681 dates; trip rule stated; Rankin check reframed as a size limit, Comanche 045 excluded (range unchanged 0.97-1.37, now 215-2,310 words), Luminary 069 provenance, stops at Apollo 14; Sundance an upper bound; at-a-glance table, roadmap and CM-LM table moved out; device openers cut.
- [ ] Owner calls kept: "below Rankin once, by 3% (Luminary 069)" (still true with Comanche 045 excluded); the CALCTFF line "never knew which body" (HN would cut it).

## Sources

- How we measured: [methods for this post](methods/11-frequent-flyers.md), and [the rules for the whole series](methods/index.md); terms are in the [glossary](methods/glossary.md).
- Virtual AGC, source code of all 15 programs, commit b2608ca: <https://github.com/virtualagc/virtualagc>; program pages: [Colossus](https://www.ibiblio.org/apollo/Colossus.html), [Luminary](https://www.ibiblio.org/apollo/Luminary.html).
- Daniel A. Rankin, *A model of the cost of software development for the Apollo spacecraft computer*, MIT Sloan School M.S. thesis, 1972, Table 1 (pp. 34-35), Figure 6 (p. 33), quote p. 36: [DSpace](https://dspace.mit.edu/handle/1721.1/14107), [full text](https://ibiblio.org/apollo/hrst/archive/1728.pdf).
- G. W. Cherry, Luminary Memo #75, 1 April 1969: <https://www.ibiblio.org/apollo/Documents/LUM75_text.pdf>.
- H. W. Tindall Jr., memo 68-PA-T-89, 30 April 1968: <https://diggingapollo.com/documents/docid-74/>.
- MIT Instrumentation Laboratory, R-577, Colossus 2 guidance system operations plan, section 5.4: <https://www.ibiblio.org/apollo/Documents/R-577-Colossus2-Martin-5.4.pdf>.
- Derek Jones, "Apollo guidance computer software development process", *The Shape of Code*, 9 February 2025: <https://shape-of-code.com/2025/02/09/apollo-guidance-computer-software-development-process/>.
- Akash Raj, "AGC-Bench", preprint, 2026 (URL not yet verified).
- Our studies in this repo: `earlier_missions/`, `later_missions/`, `shared_code/`, `rankin_check/`, and `lineage/` (the viewer and `flights.csv`).
