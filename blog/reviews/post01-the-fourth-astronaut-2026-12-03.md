# Post 1, "The Fourth Astronaut": three reviewer personas (2026-12-03)

Draft reviewed: `blog/06-the-fourth-astronaut.md` at integrate-2026-12-03 08eb368. The three reviews were run independently (none saw the others or the outline). APPLIED 2026-12-03 (see the post's Before publishing list); owner calls took the middle path.

## Verdicts

| Persona | Verdict |
|---|---|
| General reader (40s, not a programmer, phone) | Reads sections 1-5 happily; skims from the verb/noun tables; likely leaves during the 12-step flight walk. Would share it for the emoji, the rope weavers, the Shakespeare joke, "NOW LOOK WHERE YOU ENDED UP". |
| Expert (Mindell / Eyles / Tomayko / ALSJ level) | Not yet. All 20 quotes spot-checked pass; hardware figures and mission times right. Two definite errors (P72-P75, course corrections) plus loose wording. |
| Hacker News AI-skeptic | Opening reads like LinkedIn and the emoji stat looks rigged; "past section 1 there's real work here … cut the first 100 lines". |

## Definite errors (expert; verify each before fixing)

1. **P72-P75 are not "Columbia flying down to fetch Eagle".** In Comanche they are passive-vehicle targeting: the CM computes the LM's burns as a cross-check. A rescue would have used P32-P35 with P40/P41. Source: Comanche055 `P34-P35,_P74-P75.agc:127-131` ("P34 IF THIS VEHICLE IS ACTIVE VEHICLE. / P74 IF THIS VEHICLE IS PASSIVE VEHICLE."). Three places: walk item 8, the "two quirks" paragraph, the phase table.
2. **Course corrections.** Outbound: only MCC-2 flew (SPS, about 20.9 ft/s, about 26:45), so "corrections" is singular. Inbound: MCC-5 (about 4.8 ft/s) was an RCS burn, so P41, not P40. Source: Mission Report Table 3-I (page to confirm).
3. **"Decimal point placed by hand"** should be **binary point** (AGC scaling is powers of two).
4. **"The programs that flew the real one"** (HN reviewer): the AGC flew the spacecraft; the Saturn V was flown by IBM's LVDC, as the post's own diagram says.

## Imprecise or misleading (expert + HN)

- "the AGC sat under the floor of the lower equipment bay": it was *in* the lower equipment bay (Tomayko p. 34).
- "Every job that couldn't finish in time could be restarted from a saved checkpoint": restart protection is per restart group, through phase tables, after a restart. It is not every job, and lateness does not trigger it.
- Undocking then "P40 runs the burn that starts the descent": DOI was at 101:36:14, about 1.5 h later.
- "Below about 25,000 feet the landing radar starts measuring": that is the code comment (SERVICER.agc:663-664). Aldrin read ΔH earlier, and the crew had to accept radar data. Attribute it to the comment, or reconcile with ALSJ.
- 73,728 bytes counts the parity bit (data about 69 KB). Words are usually called 15-bit. Say once that the comparison counts parity.
- "no operating system as we know it": the Executive and Waitlist are a small real-time OS. Say "no files, no disk, no text".
- "the only thing standing between three humans and the void": contradicted by the post itself (four computers, AGS, ground navigation, crew).
- DSKY widget: COMP ACTY means the Executive is running a job, so it should not blink as a monitor-verb effect; on a load it is the verb and noun *digits* that flash, not lights.
- "second-largest file": Virtual AGC files are listing log sections; say so.
- Phone photo and phone memory bars: the old phone-vs-Apollo trope, unsourced. Cut them.

## Omissions (expert)

- **What it was made of** (the subtitle promises it): integrated circuits, about 2,800 dual three-input NOR-gate flatpacks, the first major IC computer (Hall, *Journey to the Moon*; Mindell). Biggest gap.
- PGNCS: the AGC as one part of a system (IMU, optics/radar, CDUs).
- One worked DSKY exchange: flashing V/N means "your move"; PRO, V34, KEY REL (e.g. V99 flashing, PRO to ignite).
- The ground: most state vectors were uplinked from Houston (P27, UPLINK ACTY).
- One line on the crew cross-checking the AGS against the main computer.

## Reading experience (general reader)

- Undefined early: "word" (reads like a word in a sentence) and "KB". Parity detail feels like a class: move it to a footnote.
- "How did a Moon landing fit?" packs operating system, fixed point and decimal point into one breath. Use one plain line per trick.
- "At a glance" table: banks, octal and the cycle time mean nothing. Cut it or de-jargon it ("about 40,000 additions a second; your phone does billions").
- Verbs and nouns: three reference tables in a row read like a manual. Keep V16 N68, the flashing "please perform", and Shakespeare; move the rest to a "for the curious" box.
- Flight walk: 12 steps, a cloud of P-numbers, about 12 MET times, and code they cannot read, then a table repeating it all. Keep at most 3 snippets, each with a plain one-line translation above it, and keep either the steps or the table.

## Voice and AI-tells (HN)

- Paragraph openers: 3 rhetorical questions (lines 24, 103, 132), 6 colon setups, 4 "not X but Y".
- Phrases to cut or rewrite: "between three humans and the void", "an act of engineering, or an act of faith?" and its callback "So, engineering or faith?"; "Put plainly:" plus a bold bullet list; summary sentences ("Everything the spacecraft knew … passed through those few kilobytes"); teaser colons ("One trick made it fit: …"); announcing lines ("Here is the whole flight as a cartoon").
- Rhythm: nearly every sentence is a flat 8-15-word declarative, with no first-person voice except "MASS MESS". Add what surprised us and what was hard to read in the source.
- About 15 cross-links make it feel like a funnel. Keep about 4.
- Duplication: the 12-step walk plus the 12-row table; the LVDC point twice; "same machine, different programs" twice; "At a glance" repeats section 1.

## Where they agree

- Cut the duplication: steps *or* table; drop or shrink "At a glance".
- Fewer code blocks and reference tables in the middle; translate the code that stays.
- The opening needs work (general reader: lead with the punchline; HN: drop the faith/void framing and lead with a code quote).
- What works: core rope and its weavers, Pinball and the Shakespeare comment, "NOW LOOK WHERE YOU ENDED UP", "MASS MESS", line-linked quotes, the honest "we found no record the crew used it".

## Where they disagree (owner calls)

1. **Emoji opening.** General reader: it is the hook they would repeat at dinner. HN: bait, because it picks the one image of four that is bigger. Middle path: keep it, but put the caveat in the main text ("as a 3D picture; the emoji as text is 4 bytes"), fix "flew the real one", and drop the phone bars.
2. **Closing line** "the fourth astronaut's last act was to let go". General reader loved it; HN would cut it and end on the P67 quote.
3. **Owner's framing lines** ("act of engineering, or an act of faith?"). These were the owner's own words; HN calls them the biggest tell.

## Combined fix list (proposed order)

1. Fix the four definite errors (P72-P75, course corrections, binary point, "flew the real one").
2. Decide the opening (emoji with in-text caveat, or a code-quote cold open) and the framing lines.
3. Cut the duplication (steps or table; "At a glance"), and move the verb/noun reference tables into one "for the curious" box.
4. Thin the flight walk to 3 translated snippets.
5. Add the missing "what it was made of" paragraph (ICs, PGNCS) and one worked DSKY exchange.
6. Define word and KB early; move parity to a footnote; drop the phone bars.
7. Voice pass: remove rhetorical-question, colon-setup and "not X but Y" openers and summary sentences; add first-person observations; cut cross-links to about 4.
8. The smaller expert items (lower equipment bay, restart wording, DOI time, 25,000 ft radar, "operating system", widget lights, "log section").
