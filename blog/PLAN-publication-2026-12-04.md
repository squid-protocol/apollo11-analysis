# From drafts to a publication: plan (2026-12-04)

Response to the outside assessment of 2026-12-04 (standalone appeal, technical revelation, evidence; "don't let the presentation get ahead of the evidence"; Program Alarm as flagship).

## What the assessment got right, and what it read from stale files

| Point | Status on 2026-12-04 |
|---|---|
| "Ten numbered pieces", "When to Give Up", "Math in Slices" as current | Stale: `blog/README.md` and the top README still described the old drafts. Fixed by step 1. |
| Numbers from engine d8f2a8175d need re-running | Done 2026-12-03: re-run at engine fbe02c1647, identical routines, spans, links and shapes (README). |
| The emoji comparison must be about an image file | Already explicit in post 1 (4 bytes as text, 210,440 bytes as the PNG). |
| The interpreter must not read as a second processor | Already explicit in post 2 ("about 2,000 words of real machine code that pretends to be a different computer"). |
| Readable without the interactives | Already true: every iframe sits in a "try it" section after the argument. Phone fallbacks still owed (EDITOR notes). |
| Standardize vocabulary | Open: step 3. |
| Watch length | Open: post 1 is about 6,800 reader words. Owner 2026-12-04: keep it as is and add a separate shorter article (step 4). |
| A clear ending with one memorable discovery | Open: step 5. |
| Traceability as editorial identity | Mostly in place (quote checker, methods pages); make it visible and gated (step 2). |
| Visual breathing room | Open: posts 4-7 have no figures. Flagship first (step 6). |

## Steps

1. **Public face.** `blog/README.md` becomes the series index: 12 posts in four parts, in reading order, with status, interactive and methods page; superseded drafts listed separately and bannered. Top README describes the publication, with the repository as its laboratory.
2. **Publication gate.** `tools/pub_gate.py` checks, per post: quotes pass, methods page linked, glossary linked, open "Before publishing" items, owed figures, words. Writes `blog/STATUS.md`. A post publishes when its gate is clean and its owner calls are made.
3. **One vocabulary.** `blog/methods/glossary.md`: one definition per term used across the series (interpreter, interpretive and native code, erasable and rope memory, core set, VAC area, restart, Executive, Waitlist, SERVICER, DSKY, verb/noun, P-number, MET, LM/CM, LGC/CMC). Every post links it; first uses in each post checked against it.
4. **A short Fourth Astronaut.** `blog/06-the-fourth-astronaut-short.md`, about 2,500 to 3,000 words, the same story and quotes at series length; the long version stays unchanged as the full field guide.
5. **Endings.** Each post ends on one discovery, then the bridge. Posts with an open owner call on the ending (4, 7, 8, 9, 12; 3's lessons) get a proposal, not an edit.
6. **Flagship figure.** Program Alarm's spare-time strip: spare time against the 13% drain along the mission clock, with the five alarms and the two Noun 68 keyings. Static SVG from cited numbers only (Eyles's margins, Mission Report times).
7. **Launch order** (proposal): Program Alarm first, then Math Against the Clock and Two Thousand Words, Many Tenants; the rest of the series in reading order once each passes its gate.

## Progress (2026-12-04)

1. Done: series index in `blog/README.md`, new top README opening, superseded drafts bannered (`article.md`, `math-against-the-clock.md`, `03-math-in-slices.md`, `05-when-to-give-up.md`).
2. Done: `tools/pub_gate.py` writes `blog/STATUS.md`. All posts pass quotes, methods and glossary; none is ready yet, because each still has open "Before publishing" items (owner calls, figures, phone fallbacks).
3. Done: `blog/methods/glossary.md`, linked from every post and the methods index. Its definitions use the posts' own wording.
4. Done: `blog/06-the-fourth-astronaut-short.md`, about 2,500 words. The full version is unchanged apart from its glossary link.
5. Partly done: posts 10 and 11 ended on methods and now close on a finding, followed by the bridge (post 10 had no bridge to post 11). The endings of posts 4, 7, 8, 9 and 12, and post 3's lessons, are still owner calls (see STATUS.md).
6. Done: Program Alarm's spare-time figure, `blog/img/04-spare-time.svg`, built by `tools/fig_spare_time.py` from cited numbers only. Its caption says the levels are Eyles's bounds.
7. Proposal stands: launch with Program Alarm.
