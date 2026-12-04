# Study numbers after the Virtual AGC re-run (2026-12-03)

All studies were re-run on Virtual AGC b2608ca, with GitGalaxy fbe02c1647 and definition-A code lines. Branch `vagc-tools`, head fe57e8e: tools, data, README and every FINDING.md. Drafts were **not** edited; apply these numbers when writing each post. Line references are to the drafts as they stand on blog-10-people. The outlines already carry the checkpoint rule, the 116 alarm calls and Apollo 8 at 91%.

## Settled reconciliations

- **CM-LM shared code lines: 51.4% (CM) / 52.3% (LM).** The rule in one sentence: each file gets one partner file in the other craft (the file holding most of its routines' successors; else the same-named file; else a file holding at least a quarter of its distinct code lines). The two files' lines are aligned in order (Python difflib). Then any routine not fully matched is also aligned with its successor routine wherever that sits, and the larger count is kept.
  - Same-named files with an exact alignment give 17,920 lines (45.0% / 44.8%), which is exactly the blind recount.
  - Most of the gap is renamed, split or merged files: +2,086 / +2,677 lines (P32-P33/P32-P35 +804, ANGLFIND +395, IMU test files, SERVICER207, STAR_TABLES, FLAGWORD).
  - The successor pass adds +736 / +536. difflib finds slightly less than an exact alignment (-195 / -178).
  - Post 10 should state the rule; "about half" is safe under every rule.
- **Checkpoints:** Luminary 099 has 120 `TC PHASCHNG` + 10 `TC 2PHSCHNG` + 1 `TC PHSCHNGA` = **131 in 21 files** (140 with 9 `TC FASTCHNG`).
  - The old tool counted `TCF NEWPHASE`, a landing-guidance jump, instead of PHSCHNGA. It also missed one PHASCHNG spelled with a stray space.
  - Comanche 055 on the same rule: 109 + 29 + 0 = **138** (147 with 9 `TC NEWPHASE`, a real phase-table entry in Comanche). Draft 03's "111" matches no rule.
- **Alarm calls:** **116 from outside ALARM_AND_ABORT.agc, 68 of them lamp-and-carry-on** (119 / 69 including the 3 internal calls :178, :185, :189).
  - The old 115 missed WAITLIST.agc:575 `TC POODOO1`, so "give up the program" goes from 9 to **10**.
  - The ladder is now 68, 7, 8, 10, 22, 1.
- **COMFAIL:** 44 code lines = 31 instructions + 13 address/constant words (outlines and drafts fixed).

## Post 10 (article.md); full table in post10-virtual-agc-before-after.md

| Number | Old -> new | Where |
|---|---|---|
| Routines | 1,532/1,463 -> 1,533/1,460 | article.md:79 |
| Lines inside routines | 38,575/39,220 -> 38,579/39,301 | :80 |
| Links | 3,868/3,964 -> 3,869/3,960 | :81 |
| Links only in Luminary | 225 -> 227 | :85 |
| Figure 4 files | 47 -> 48 | :89; part4:33 |
| Renamed counterparts | eleven -> nine (the RT8/RTB claim is false) | :95, :97, :381 |
| Files without a partner | 32/37 -> 29/35 | :97 |
| Layers | comments 89/96/75 -> 90/96/76; placement 80/90/60 -> 85/96/63; code text 76/88/54 -> 76/88/53 | :286-290 |
| Kinds | full 691 -> 690; annotated 104 -> 106; re-coded 57 -> 56 | :295-298 |
| R60CSM layers | 6 -> 5 | :304 |
| Name-blind matcher | 1,169 of 1,463 -> 1,164 of 1,460; 85% (694/820) -> 86% (694/809) | :315 |
| Reverse matcher | 1,166 of 1,532 -> 1,162 of 1,533 | :316 |
| Link-length ratio | 0.24-0.35 -> 0.25-0.35; z 24-42 -> 24-40 | :323-332, :378 |
| STCALL | 254/207 -> 246/200 as an instruction; CONIC 13/2 -> 12/1 | :184 |
| Apollo 12 closer | 542 (95%) -> 540 (94%); 629 of 691 -> 645 of 690; changed in both 21 -> 14 | part4:91 |

## Post 11 (blog/07-frequent-flyers.md)

| Number | Old -> new | Where |
|---|---|---|
| Apollo 8 CM | 92% -> **91%** (91.3%) | 07:30, :43, :65, :71 |
| Apollo 9 CM | 92% (91.9%) | 07:71 |
| Comanche 045 | 99.6% -> 99.3% | 07:71 |
| Apollo 10 LM | 93% (93.2%) | 07:44, :72 |
| LM Apollo 15-17 | 91% -> 90.5% | 07:30, :45, :89 |
| CM Apollo 15-17 | 83% -> 81% | 07:46, :89 |
| Skylab | 69% -> 68% | 07:46, :90 |
| CM-LM by mission | 53/55, 54/55, 54/54, 53/54, 53/53, 48/49 -> 51/54, 52/54, 51/52, 51/52, 51/52, 46/47 | 07:104-109 |
| Shared half | 99-100% -> 98-100%; Pinball 98% -> 96.5%; conic/orbit 96-98% -> 95-97%; rendezvous 91-93% -> 87-93% | 07:113 |
| Other half | 0-19% -> 0-21% | 07:114 |
| Rankin agreement | 0.97-1.37x -> 1.19-1.68x on definition A (still 0.97-1.37x inside routines). OWNER: which to print | 07:49, :162 |
| 16 Moon trips | 10,640 lines (16%) -> 13% of all code lines | 07:129 |
| 8 Moon trips | chart 14% -> 12% | blog/img/07-moontrips.svg (re-run `tools/moontrips_chart.py`) |
| Landings | "1,848 routines touched down all six times" -> LM only: 1,170 of 1,460 routines (20,286 lines) | 07:134 |
| Run-length check | 0.3-5 -> 0.1-6 points | 07:164 |

## Post 7 (blog/05-when-to-give-up.md)

| Number | Old -> new | Where |
|---|---|---|
| Alarm calls | 115 -> 116 | 05:516, :526, :533, :624 |
| Give-up places | 9 -> 10 | 05:528 |
| Code lines | 38,675 -> 40,039 (definition A) | 05:607 |
| Failure files | 137/861/467/294/72/133 -> 155/885/555/319/78/138; subtotal 1,964 (5.1%) -> 2,130 (5.3%); with self-test 2,313 (6.0%) -> 2,485 (6.2%) | 05:609-619 |
| Total share | 6.4-7.3% -> 6.6-7.4% (still about 1 line in 15) | 05:624 |
| P70-P71 | "319 vs 294" no longer applies (both 319) | 05:626 |
| Quiz shares | restart machinery 3.4% -> 3.6%; alarm routines 0.9% -> 1.0% | 05:589-596 |

## Still open

- `figures/4_file_overlap.png` is not made by any repo tool; its data is updated, the picture is not.
- P32-P33 transfer "85% / 87%" (07:116) are counts inside routines; on definition A, P32-P33 to Luminary 099 is 87%, not 91%.
