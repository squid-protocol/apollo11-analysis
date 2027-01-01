# HN AI-skeptic: post 10, "Two Spacecraft, One Program" (5ad3f0a)

Checked by importing `tools/fig_sameness.py` read-only on `sym-vagc` (reproduces 1,533 / 1,460, 967, 1,861 / 2,297, 1,194 / 1,344, 667 / 953).

## 1. The top comment I'd write

> Nice: someone finally counted the overlap between Comanche and Luminary, with a release-to-release baseline and the counting rules shown. But the big new claim, that the parts were "carried over nearly whole" and only the plumbing between them changed, doesn't hold. Links between files differ more than links within files however you group the files. Shuffle the files among the eight boxes and you get nearly the same gap. Their own JSON also has only 40% of the "rendezvous and burns" code lines in both programs. And the title still says One Program over a picture that says 52% unique.

It does add something beyond the usual Apollo retelling. The count and the 97% baseline are new to me.

## 2. AI tells

The prose is mostly plain. What I'd flag:

| Phrase | Tell | Plainer |
|---|---|---|
| "The parts were carried over nearly whole. What changed more was how each spacecraft plugged them together." | pseudo-cleft, summary flourish (and wrong, see 3) | "Links inside a part match more often (89%) than links between parts (70%)." |
| "The middle is what made each spacecraft itself" | grand gloss on a dot cloud | "The middle holds the landing, re-entry and autopilot routines." Check that first. |
| "The differences say what made each spacecraft itself." | same line, used earlier | cut one |
| "And what is unique between them suggests unique functionality." | says nothing; "unique between" is muddled | "What only one has should be its own job." |
| "how much is shared, what does the shared part do, and what is unique to each craft?" | tidy triplet of questions | "We counted what is shared, then read what is not." |
| "One thing to learn." / "One thing to troubleshoot." / "The price is two copies." | slogan headings, management lesson | plain sentences |
| "A fault understood in one computer's operating system was understood in the other's." | aphorism, no source | cite a case or cut |
| "That core is what an Apollo spacecraft could do." | closing thesis, repeats the subtitle | end on "Only *Columbia*'s came home." |
| "Same code, reached differently" / "Same algorithm, different wording" | matched X/Y headings | name the routine: "`STCALL` and `STORE`/`GOTO`" |

Openers, hand count of the unfolded prose (approximate): about 10 are short topic or verdict sentences ("The code lines agree.", "This group is the biggest", "The last group is the smallest."), about 7 introduce a figure or table, about 4 are bold slogans. None is a rhetorical question. The verdict openers are the rhythm people will notice.

## 3. Method and numbers

**The percentages are arithmetically right.** 81% = 1,861 / 2,297; 90% = / 2,070; 89% = / 2,088; 48% = / 3,869; 47% = / 3,960. The caption states its denominator and the text explains 81 against 90. Good. Problems with use:

- **Three denominators, one baseline.** The 97% baseline is a union figure. A reader will set it beside Figure 2's 90%. On Figure 2's measure, Luminary 099 / 116 is 98.5% and 98.0% (3,785 / 3,841 and / 3,862). Give it in the caption.
- **48% / 47% is mostly set by the routine counts.** Any link touching a one-program routine is "unique" by definition. So "about nine in ten start or end at a routine in the middle" is not a finding about wiring. Say so. The interesting number is missing: of *Columbia*'s 1,799 such links, 1,110 run from a middle routine out to the shared core (*Eagle*: 1,115 of 1,872). Mission code leaning on the common core is a better story, and it is measured.
- **"Unique" wiring** includes the same handoff under a renamed or re-split label. The methods page admits ENEMA is a boundary effect; ENEMA alone supplies 8 of *Columbia*'s 209 red links. One sentence is owed near Figure 2.

**"Carried over nearly whole" should go.**

- *Null test.* The gap is 89% − 70% = 18.8 points. I shuffled the files among the eight parts 1,000 times: mean gap 17.6, and 23.5% of shuffles matched or beat the real one. Plain same-file against cross-file links give 91% and 71%. The effect is file locality, not these parts.
- *Cross-file links only:* 77% inside a part, 70% between. Much smaller.
- *Code lines in `core_parts.json`* also in the lunar module: rendezvous and burns 40%, guidance platform 56%, restarts 64%, jobs 76%. Those are whole files, not only shared routines, but they are not "nearly whole". The table's own link column has 71% and 81%.
- The claim returns in "What a shared base buys" ("the joins between parts changed more than the parts"). Fix both.

**Is the octagon misleading?** Not dishonest: it is hand-grouped, the text says so, the figure says positions are for reading only, and both programs get identical positions. But:

- Identical positions are imposed, so "the outside is the same in both drawings" is true by construction. Say "we put them in the same places".
- It hides the better-matched links. 1,194 of the 1,861 green links (64%) are inside a part, where dots cover most of them. The eye sees mainly the 667 between parts.
- Strokes are unequal. Figure 2 draws red at width 1.0, opacity 0.7 and green at 0.8, 0.5. In Figure 4 red is painted over green. Equalise them or disclose it.
- Parts follow the command module's files. By the lunar module's files, 69 of the 967 would land in another part. Disclose it.
- Red/green is the classic colour-blind failure. Figure 2 survives because its panels are separate; Figure 4 mixes both in one panel.
- Figure 4 repeats Figure 1 with more ink. Two fans of 1,861 and about 2,000 lines are still a hairball.

**What commenters will pounce on.** `BANKCALL` and `POSTJUMP` are bank-switching trampolines and `INTPRET` enters the interpreter; they are among the commonest link targets, so many "links" are plumbing. I expected this to inflate 81%. It doesn't: without the trampolines and `INTPRET` it is 82% (1,686 / 2,052). Publish that. Also, the recount's 45% in-order line share is in the fold while 51.4% is the headline. That is acceptable, because the rule table shows both.

**Thesis.** "What they share is what an Apollo spacecraft could do" is assumed. Shared code can also be shared because of common ancestry, and section 3 shows helper entries carried but never used. That is a counterexample in the post itself.

## 4. What earns respect

- The release-to-release baseline, and a table showing the answer move from 45% to 64% by rule.
- A recount written without the product, with scripts.
- "We first read this as two teams' habits," then the evidence against it. Best paragraph here.
- Line-pinned quotes, "We found no record of why", and never claiming "first".

## 5. What to cut

- "Carried over nearly whole" and its echo.
- Figure 4, or shrink it to one sentence with the 1,110 / 1,115 counts.
- The slogan headings in "What a shared base buys".
- One of the two "made each spacecraft itself" lines.

## 6. Top 5 fixes, ranked

1. Remove the "parts whole, plugged together differently" claim in both places, or report the shuffle beside it.
2. Say links to one-program routines are unique by definition; replace "nine in ten" with the middle-to-core counts.
3. Put the same-measure baseline (98%) next to Figure 2's 90% / 89%.
4. Equalise red and green strokes, change the colour pair in Figure 4, and say 64% of green links are hidden inside the clusters.
5. Title: "One Program" against 52% unique links and half the code lines. "Two Spacecraft, One Core" is what the data support.
