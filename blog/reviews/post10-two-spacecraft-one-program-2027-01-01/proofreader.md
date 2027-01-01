# Two Spacecraft, One Program: proofread (2027-01-01)

Draft `blog/11-two-spacecraft-one-program.md` at 5ad3f0a. Review only; nothing edited. Line numbers are the .md file's.

## Objective fixes

Grammar, punctuation, spelling

1. L38 (owner's paragraph; grammar only): "what is unique between them suggests unique functionality" -> "what is unique **to each** suggests unique functionality". Things are shared *between* two programs but unique *to* one; the paragraph's last clause already says "unique to each craft".
2. L36: "(see ... for the machine), and gave them very different jobs" -> "(see ... for the machine) and gave them very different jobs". No comma inside a compound predicate.
3. L232: "funnelling" -> "funneling" (American spelling).
4. L152: "share 0-21% of their code lines with the lunar module" -> "with the lunar module's" (compare L148).
5. `img/11-whole-map.svg`, desc: "In the middle, are the routines only that program has" -> "In the middle are the routines only that program has". Edit it in `tools/fig_sameness.py`, which draws the figure.
6. L99, Figure 3 caption: add the closing period. Figures 1, 2 and 4 have one.

Wrong reference

7. L103: "Most of the files near the top belong to the operating system. There, 19 files share 90% or more" -> "**Of the 48 files, 19** share 90% or more of their routine names, among them the Executive ...". "There" points at the operating system, but the 19 are all files in the chart, including P21, P76 and Stable Orbit. See content note 1 for the sentence before it.

Consistency

8. L122 (three times): "shared layer" -> "shared core", the term defined at L55 and used everywhere else.
9. L331: "Columbia's 1,533 and ... Eagle's 1,460" -> "*Columbia*'s ... *Eagle*'s". Ship names are italic in the rest of the body, including L339. (Captions are consistently roman; leave them.)

People, organizations and acronyms not introduced

10. L83: "Houston read Collins the burn times" -> "Houston read **Michael Collins, alone in *Columbia*,** the burn times". First mention of Collins; the post never says who he is.
11. L70: "The grouping is ours, not MIT's." First mention of MIT in the open text (L64 is in a fold), and the post never says that MIT wrote the programs. -> "ours, not that of MIT, **whose Instrumentation Laboratory wrote both programs**" (Frequent Flyers L94-100 says so).
12. L32: "the Virtual AGC transcription" -> add a gloss at first use, such as "the Virtual AGC **project's** transcription **of the Apollo Guidance Computer code**". AGC is never expanded.
13. L83: "LM" appears only inside the capitals quotation. Add "(LM is the lunar module)" after it; do not change the quotation.
14. L411, still's caption: "DOI" is never expanded -> "(descent orbit insertion, DOI)".

## Judgment calls

- L38, "hold it against a close relative": can briefly read as holding a grudge; "hold it up against" cannot. "And what is unique" opens with a conjunction, and "unique" comes three times in two sentences. Owner's wording: the owner's call.
- L74 and L103: "the Executive", "the Waitlist" and "Pinball" appear in the table before the glosses at L103-105. The table descriptions mostly carry them.
- L93: "where the two programs part, and most of them run between the parts": two senses of "part" in one sentence. "Differ" would fix it.
- L103: program numbers (P20-P25, P38-P39) are never explained. Half a clause would do: "P numbers are the programs the crew could call up".
- L105: "Of its 2,460 lines" follows a sentence naming two versions of the file. Say whose lines: by L95-97, the command module's.
- L112: "these files are almost entirely also in the lunar module's" is hard to parse, and 87-93% (P32-P35) stretches "almost entirely". Perhaps "most or nearly all of each of these files is also in the lunar module's".
- L143: "85 routines in one program and 146 in the other": name them (85 command module, 146 lunar module, as Figure 3 shows).
- L176: "could turn five times faster than" -> "five times as fast as": 10 against 2 is five times as fast.
- L137 and L339 both say "what made each spacecraft itself". One could go.
- Figures 2 and 4: three words for one thing. The text and captions say "only that program has"; the figures say "unique" and "only in" or "only here". Clear enough as it stands.
- No cluster of AI-writing tells found.

## Figures against text and captions

- Both new SVGs were rendered and read. Their words are legible and spelled correctly, apart from fix 5.
- Figures 2 and 4: every count and percentage agrees across the text, caption, drawing, title/desc and table. The sums check: eight parts = 967; 1,861 + 209 + 227 = 2,297 (81%); 1,194 + 667 = 1,861; 1,344 + 953 = 2,297; 1,861 + 2,008 = 3,869; 1,861 + 2,099 = 3,960.
- L339's "about nine in ten" is right: 1,799 of 2,008 and 1,872 of 2,099 are 90% and 89%. The remainders, 209 and 227, are Figure 2's red links.
- Figure 1 agrees with its caption.

## Reader test

1. How much do the two programs share? Yes: L55-59.
2. What does the shared part do? Yes: L70-83.
3. What is unique to each spacecraft? Yes: L141, and the four groups.
4. Who wrote the programs? Not stated (fix 11).
5. Why did MIT build them this way? L388 says openly that the code cannot say; L390-396 give the effects.

## Content notes (flagged, not changed)

1. **L103, "Most of the files near the top belong to the operating system."** By the post's own definition (L83: the first four table rows) and the file lists in `shared_code/core_parts.json`, I count 9 of the 19 files at 90% or more: self-check, Executive, Pinball noun tables, restarts, single-precision subroutines, interpreter, Pinball, Waitlist, phase table maintenance. That is just under half. "About half" would be safe.
2. **L279 and L396, "Someone went through the command module's code between Apollo 9 and Apollo 10".** The evidence is Comanche 045 (L284, L286). Frequent Flyers L138 says that program "is a reconstruction built from the Apollo 11 program", so its `STCALL` lines may come from Comanche 055. This post does not mention the reconstruction. The safe span is between Apollo 9 and Apollo 11, unless other evidence exists.
3. **L124, "the two lines grew apart flight by flight".** Frequent Flyers L94 says the shared share held at 51-54% from Apollo 9 to Apollo 13 and fell to 46-47% only for Apollo 15-17. The two posts disagree, and this sentence links to that one.
4. **L403, "The comment is wrong twice."** True in *Eagle*'s program (eleven registers, seven sets). In *Columbia*'s, seven sets is right, so the comment is wrong once there.
5. L450: the post-landing ALSJ source now supports only an EDITOR comment (L107), which comes out before publishing.
6. L440 (checklist) says the subtitle "now says 'about half their code'"; it no longer does.

## Checks

- `check_quotes.py`: 20 quotes/blocks verified, 0 failed.
- Internal links: all target files exist. Link text for posts 04, 06, 07, 09 and 10 matches their titles. All five routine names in the viewer links are in `viewer/data.json`; the viewer itself was not opened.
- Track label "2 of 4" and the Next link agree with the README's reading order.
- Not checked: external links, and quotations from outside the code (mission rule 16-7, R-700).

## Proposed "Before publishing" line

`- [ ] 2027-01-01 proofread (blog/reviews/post10-two-spacecraft-one-program-2027-01-01/proofreader.md): 14 objective fixes proposed; content notes on "most of the files near the top", the Comanche 045 reconstruction and "grew apart flight by flight" to settle.`
