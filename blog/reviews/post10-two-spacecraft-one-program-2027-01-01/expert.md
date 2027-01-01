# Post 10, "Two Spacecraft, One Program": domain-expert review (2027-01-01, commit 5ad3f0a)

Hats: AGC historian; software-engineering researcher (clone-and-own, product lines, binary diffing). Source: virtualagc b2608ca; scans `rescan-fbe02c`, re-run with the draft's own `tools/fig_sameness.py`.

## 1. Verdict

The measurements hold: every count in Figures 1, 2 and 4 that I recomputed came out the same. The story wrapped round them does not always hold: the draft explains the sameness by a common ancestor and steady divergence, which its sister post and its own study contradict, and the new rescue and "what a shared base buys" passages claim more than their evidence shows.

## 2. Errors

### Definite, most serious first

1. **"A common ancestor explains the sameness"; "From that common base the two lines grew apart flight by flight."** Both are contradicted by our own work.
   - *Rendezvous code crossed over after the split.* Apollo 9's command module program (Colossus 249) has no P32-P33 file; Sundance, the Apollo 9 lunar module program, does. `shared_code/FINDING.md` and `07-frequent-flyers.md` (lines 51-62) both say that P32-P33 reached the command module later, already mostly present in the lunar module. This draft lists P32-P35 as 87-93% shared, with no word of it.
   - *The share did not fall flight by flight.* `shared_code/FINDING.md`: 51.3%, 51.6%, 51.4%, 50.6%, 50.6% from Apollo 9 to 13, and a drop to 45.8% only on Apollo 15-17.
   - **Fix:** "A common ancestor explains much of the sameness, and some code crossed later: the P32 and P33 rendezvous programs were in the lunar module first (Frequent Flyers). The share then held near half from Apollo 9 to Apollo 13." Also limit "The record says the common routines came first" to the operating system; R-700's list has no rendezvous or orbit math.

2. **"Each craft's own work is in whole files the other does not have: 21 ... and 26."** Most of it is not. Only 197 of the 566 command-module-only routines (35%) and 180 of the 493 lunar-module-only ones (37%) sit in those files. The rest are in files that have a counterpart: P20-P25 alone holds 78 and 141, and P40-P47, P51-P53 and EXTENDED_VERBS hold many more. (Counted from `file_pairs.json` and the scans.) Group 1's own P20-P25 example says the same. **Fix:** "About a third of each craft's own routines are in whole files the other does not have; the rest sit inside files both have."

3. **"NASA's rules for the flight counted on that"** ("that" = *Columbia* carrying the same rendezvous programs). Rule 16-7 is in Section 16, "CSM SPS": it is about the service module's main engine. Part B reads "THESE PHASES WILL BE TERMINATED FOR CONFIRMED LOSS OF SPS REDUNDANCY. IN ADDITION, THE LUNAR STAY PHASE WILL BE TERMINATED FOR LOSS OF LM RESCUE CAPABILITY." The quote is exact, but it shows that rescue was required, not that software was being counted on. **Fix:** "NASA's rules for the command module's main engine required that the rescue stay possible: ..."

4. **"*Columbia* carried the same rendezvous programs."** True of targeting (P32-P35, 87-93%), false of rendezvous navigation: P20-P25 shares 2% of its names and 10% of the command module's lines, as the draft says later. **Fix:** "carried nearly the same programs for planning those burns".

5. **"the command module uses different ones"** (group 3). The lunar module uses the command module's doors too. `*SMNB*` and `*NBSM*` are used 13 times in Luminary 099 (e.g. P20-P25 lines 2189, 2572, 2637; P51-P53 lines 1657, 1776; SERVICER lines 1251, 1713, 1720). So "the two spacecraft differ in when they recompute the sines" is also too strong: the lunar module does both. **Fix:** "Both use one pair of doors; the lunar module also uses three more, in ten places, that the command module never touches."

6. **"382 agree on nothing but shape"** (Figure 4 fold). They agree on no layer, and body shape is one of the layers. In `twins/twin_layers.csv`, body shape is "changed" for 286 of the 380 rows that keep nothing. The methods page has it right ("keep no layer at all"). **Fix:** "382 agree on none of the layers we checked".

7. **"autopilots, jet selection and automatic maneuvers share 0-21%."** `RCS-CSM_DAP_EXECUTIVE_PROGRAMS` shares 9 of 38 lines, 24%. **Fix:** "0-24%", or "almost all under 21%".

### Imprecise

8. **"the parts that touch each vehicle's own hardware and flight plan"** as the reason the guidance platform's wiring changed (81%). Of its 23 differing inside links, 11 start in `IMU_CALIBRATION_AND_ALIGNMENT`, which is platform test and calibration code, and 11 in P51-P53. The gyroscope platform itself is not the vehicle-specific item; the optics are. This is a WHY the data does not give. Say where the differences are: "platform testing and star alignment".

9. **"The parts were carried over nearly whole. What changed more was how each spacecraft plugged them together."** The 89% and 70% are right, but they compare different mixes. Pinball supplies 524 of the 1,344 inside links; rendezvous routines make 265 of the 953 between-part links. Give the inside rates the between-part mix of callers and 89% becomes about 83%. By calling part, outside is lower in seven of eight (rendezvous 71% inside, 55% outside; platform 81% and 65%), but orbit math runs the other way (86%, 93%). So the effect is real but smaller. Also, 52 of the 286 differing between-part links go to bank-switching helpers (`BANKCALL`, `POSTJUMP` and kin): how code reaches another memory bank, not what it works with. "Nearly whole" does not fit rendezvous at 71%. Soften to "The joins changed more than the parts."

10. **"A crewman who could work the computer in one spacecraft could work it in the other."** The grammar and keys, yes. But the noun tables share 344 of 563 lines (61%) and the extended verbs 360 of 734 (49%), and the mission programs differ. Use: "did not have to learn a second keyboard or grammar, only different programs and some different verbs and nouns". The 96.5% is Pinball's main file, not all of Pinball.

11. **"Houston read Collins the burn times for a rescue."** Correct (100:49:29; landing was about 1 h 56 min later), but placed after a rule on the lunar stay it reads as a rescue from the surface. Duke read a phasing burn and two intercept times "for PDI less than 10" and "greater than 10" (minutes): an abort during descent. Add "if the descent had to be abandoned".

12. **The baseline sentence, "3 links in 100 ... 19 in 100".** The 97% covers nearly a whole program, the 81% only the shared core. The methods page has the like-for-like figure: 99.0%. Put that in the post; it strengthens the point.

13. **"about nine in ten start or end at a routine in the middle."** Arithmetic is right, but a link touching an unshared routine can never be shared, so this mostly restates Figure 1. Do not present it as a finding.

14. **`P40BLNKR` and `P41BLANK` "are another pair".** They are three-line stubs that blank the display. Code text is the only layer kept. Drop them or say so.

15. **"The comment is wrong twice"** (fold). Only in the lunar module. "Seven" is right in the command module, and Sundance also loads 6 for seven sets, so that half was true when written there and went stale in Luminary. Only "eleven" is a mistake both carry.

16. **Figure colors.** Red links share a hue with the "Restarts and alarms" dots, and green links with "Orbit math". Recolor those two groups.

## 3. Could not verify

- That nobody has measured this before; Mindell and Eyles are still unsearched, as the draft's note admits.
- That the April 16, 1969 edition was the one in force at flight. The draft does name the edition in its sources; keep it.
- "A fault understood in one ... was understood in the other's": plausible, but no anomaly report or memo is cited. Mark it as inference.
- Rankin's thesis and the Derek Jones comment: not opened.

## 4. Spot checks

| Item | Result |
|---|---|
| 1,533 / 1,460 / 967; 3,869 / 3,960; 1,861 / 209 / 227 | pass, recomputed |
| Inside 1,194 of 1,344; between 667 of 953; middle 1,799 and 1,872 | pass, recomputed |
| Figures 2 and 4: 90/10, 89/11, 48/52, 47/53 | pass; denominators are labelled |
| Kepler `STCALL` listings; Colossus 249 and Comanche 045 history | pass |
| `STCALL` 12 and 1 in the conic file | pass |
| LOCSKIRT entries; 2 and 10 deg/s menus | pass |
| `TRNSPSPD`, both versions, back to Colossus 237 and Sundance | pass |
| Executive comment, `COREINC`, both memory maps | pass |
| Ten uses of the three lunar module doors | pass |
| "the command module uses different ones" | **fail** (error 5) |
| R-700 quote, p. 148 | pass |
| Rule 16-7 wording / its use | pass / **fail** (error 3) |
| Rescue PAD at 100:49:29 | pass, needs context |
| Undocking 100:12:00 = 1:44 PM EDT | pass |
| `R60CSM`/`R60LEM`, five of six layers | pass |
| P20-P25: 85 and 146 routines | pass |
| Per-file line shares | pass, except 0-21% |
| Retread quote | pass; Virtual AGC says it also marks the Block I to Block II change |

## 5. Omissions

- One sentence on P32-P33 crossing from lunar module to command module, with a link to Frequent Flyers. It is the best evidence that the two programs were still exchanging code.
- The platform row includes ground test code, not only flight alignment.
- The effect of `STCALL`: it folds a store and a `GOTO` into one instruction. The draft can state that without claiming why it was done.

## 6. Strongest counterarguments

1. **"One program" overclaims: half the lines and a third of the routines differ.** Concede in a sentence; the accurate term is two products cloned from a shared base.
2. **A shared name is not shared code.** Partly conceded already (51% against two-thirds). "Shared core" still leans on names: 45 pairs share nothing else. Move that number out of the fold.
3. **The benefits are inferred from similarity.** No document cited shows that MIT or the crews gained them. Concede: title it "What a shared base could buy", or cite one case of a fix carried across.

## 7. Top five fixes

1. Replace the common-ancestor and "grew apart flight by flight" story; add the P32-P33 crossing (1).
2. Correct "whole files": about a third, not all (2).
3. Rewrite the rescue sentences: engine rule, nearly the same targeting programs, descent-abort times (3, 4, 11).
4. Correct the doors passage (5) and the 382 (6).
5. Soften "plugged them together", the hardware reason and the crewman claim (8, 9, 10).
